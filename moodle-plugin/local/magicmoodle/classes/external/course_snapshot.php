<?php
namespace local_magicmoodle\external;
defined('MOODLE_INTERNAL') || die();
require_once($CFG->libdir . '/externallib.php');

class course_snapshot extends \external_api {
    public static function execute_parameters() {
        return new \external_function_parameters([
            'courseid' => new \external_value(PARAM_INT, 'Course ID'),
            'aftercmid' => new \external_value(PARAM_INT, 'Cursor', VALUE_DEFAULT, 0),
            'limit' => new \external_value(PARAM_INT, 'Maximum activities; zero uses legacy full snapshot', VALUE_DEFAULT, 0),
        ]);
    }

    private static function files($contextid, $component, $area, $itemid) {
        $files = [];
        foreach (get_file_storage()->get_area_files($contextid, $component, $area, $itemid, 'filepath, filename', false) as $file) {
            $files[] = ['filename' => $file->get_filename(), 'filepath' => $file->get_filepath(),
                'bytes' => $file->get_filesize(), 'sha1' => $file->get_contenthash()];
        }
        return $files;
    }

    public static function activity($cm) {
        global $DB;
        $modulecontext = \context_module::instance($cm->id);
        self::validate_context($modulecontext);
        require_capability('moodle/course:manageactivities', $modulecontext);
        $result = ['cmid' => (int)$cm->id, 'instance' => (int)$cm->instance, 'section' => (int)$cm->sectionnum,
            'type' => $cm->modname, 'name' => $cm->name, 'idnumber' => (string)$cm->idnumber,
            'visible' => (int)$cm->visible, 'editable' => false];
        if (in_array($cm->modname, ['page', 'label', 'url', 'book', 'resource', 'quiz'], true)) {
            $record = $DB->get_record($cm->modname, ['id' => $cm->instance], '*', MUST_EXIST);
            if ($cm->modname === 'page' || $cm->modname === 'label') {
                $page = $cm->modname === 'page';
                $result['html'] = $page ? $record->content : $record->intro;
                $result['contentformat'] = (int)($page ? $record->contentformat : $record->introformat);
                $result['files'] = self::files($modulecontext->id, $page ? 'mod_page' : 'mod_label',
                    $page ? 'content' : 'intro', 0);
                $result['editable'] = !$result['files'] && $result['contentformat'] === (int)FORMAT_HTML;
            } else if ($cm->modname === 'url') {
                $result['externalurl'] = $record->externalurl;
                $result['editable'] = true;
            } else if ($cm->modname === 'book') {
                require_capability('mod/book:edit', $modulecontext);
                $result['chapters'] = [];
                $result['bookrevision'] = (int)$record->revision;
                foreach ($DB->get_records('book_chapters', ['bookid' => $record->id], 'pagenum ASC, id ASC') as $chapter) {
                    $result['chapters'][] = ['chapterid' => (int)$chapter->id, 'title' => $chapter->title,
                        'html' => $chapter->content, 'contentformat' => (int)$chapter->contentformat,
                        'pagenum' => (int)$chapter->pagenum, 'subchapter' => (bool)$chapter->subchapter,
                        'hidden' => (bool)$chapter->hidden,
                        'files' => self::files($modulecontext->id, 'mod_book', 'chapter', $chapter->id)];
                }
                $result['editable'] = true;
            } else if ($cm->modname === 'resource') {
                $result['files'] = self::files($modulecontext->id, 'mod_resource', 'content', 0);
            } else {
                $result['quiz'] = ['grade' => (float)$record->grade, 'attempts' => (int)$record->attempts,
                    'slots' => $DB->count_records('quiz_slots', ['quizid' => $record->id])];
            }
        }
        $result['revision'] = hash('sha256', json_encode($result, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR));
        return $result;
    }

    public static function execute($courseid, $aftercmid = 0, $limit = 0) {
        global $DB, $CFG;
        $params = self::validate_parameters(self::execute_parameters(), ['courseid' => $courseid, 'aftercmid' => $aftercmid, 'limit' => $limit]);
        $aftercmid = $params['aftercmid'];
        $limit = $params['limit'];
        if ($aftercmid < 0 || $limit < 0 || $limit > 100 || (!$limit && $aftercmid)) {
            throw new \invalid_parameter_exception('Invalid snapshot page.');
        }
        $course = get_course($params['courseid']);
        $context = \context_course::instance($course->id);
        self::validate_context($context);
        require_capability('moodle/course:manageactivities', $context);
        $result = ['courseid' => (int)$course->id, 'shortname' => $course->shortname,
            'fullname' => $course->fullname, 'visible' => (int)$course->visible,
            'site_sha256' => hash('sha256', rtrim($CFG->wwwroot, '/')), 'sections' => [], 'activities' => []];
        foreach ($DB->get_records('course_sections', ['course' => $course->id], 'section ASC') as $section) {
            $result['sections'][] = ['id' => (int)$section->id, 'section' => (int)$section->section, 'name' => $section->name ?? ''];
        }
        $cms = get_fast_modinfo($course)->get_cms();
        ksort($cms, SORT_NUMERIC);
        $next = null;
        foreach ($cms as $cm) {
            if (!empty($cm->deletioninprogress) || $cm->id <= $aftercmid) { continue; }
            if ($limit && count($result['activities']) >= $limit) {
                $next = $result['activities'][count($result['activities']) - 1]['cmid'];
                break;
            }
            $result['activities'][] = self::activity($cm);
            if ($limit && strlen(json_encode($result, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR)) > 4 * 1024 * 1024) {
                array_pop($result['activities']);
                if (!$result['activities']) {
                    throw new \invalid_parameter_exception('A single activity exceeds snapshot page capacity.');
                }
                $next = $result['activities'][count($result['activities']) - 1]['cmid'];
                break;
            }
        }
        if ($limit) {
            $result['next_aftercmid'] = $next;
        }
        $json = json_encode($result, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        if (strlen($json) > 5 * 1024 * 1024) {
            throw new \invalid_parameter_exception('Snapshot exceeds 5 MiB; use native backup for large courses.');
        }
        return ['snapshot' => $json];
    }

    public static function execute_returns() {
        return new \external_single_structure(['snapshot' => new \external_value(PARAM_RAW, 'Course content JSON, no participant data')]);
    }
}
