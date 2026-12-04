<?php
namespace local_magicmoodle\external;
defined('MOODLE_INTERNAL') || die();
require_once($CFG->libdir . '/externallib.php');
require_once($CFG->dirroot . '/mod/book/locallib.php');

class edit_course_content extends \external_api {
    public static function execute_parameters() {
        return new \external_function_parameters([
            'courseid' => new \external_value(PARAM_INT, 'Course ID'),
            'operation' => new \external_value(PARAM_RAW, 'One explicit revision-bound operation in JSON'),
        ]);
    }

    public static function execute($courseid, $operation) {
        global $DB;
        $params = self::validate_parameters(self::execute_parameters(), ['courseid' => $courseid, 'operation' => $operation]);
        if (strlen($params['operation']) > 1024 * 1024) {
            throw new \invalid_parameter_exception('Operation exceeds 1 MiB.');
        }
        $op = json_decode($params['operation'], true, 16, JSON_THROW_ON_ERROR);
        if (!is_array($op) || !in_array($op['action'] ?? '', ['edit-basic', 'add-basic', 'edit-chapter', 'append-chapter'], true)) {
            throw new \invalid_parameter_exception('Unsupported edit operation.');
        }
        $course = get_course($params['courseid']);
        $context = \context_course::instance($course->id);
        self::validate_context($context);
        require_capability('moodle/course:manageactivities', $context);
        $action = $op['action'];
        $cmid = $op['cmid'] ?? 0;
        $revision = $op['revision'] ?? '';
        if (!is_int($cmid) || $cmid < 0 || !is_string($revision)
                || ($action !== 'add-basic' && ($cmid < 1 || !preg_match('/^[a-f0-9]{64}$/D', $revision)))) {
            throw new \invalid_parameter_exception('Explicit activity and expected revision are required.');
        }
        $html = $op['html'] ?? '';
        if (!is_string($html) || strlen($html) > 512 * 1024) {
            throw new \invalid_parameter_exception('Invalid or oversized HTML.');
        }
        if ($action === 'add-basic' || $action === 'edit-basic') {
            if ($action === 'add-basic') {
                if ($cmid !== 0 || !is_int($op['section'] ?? null) || !is_string($op['name'] ?? null)
                        || !is_string($op['idnumber'] ?? null)
                        || !preg_match('/^mm-[a-zA-Z0-9_-]{1,90}$/D', $op['idnumber'])
                        || !in_array($op['type'] ?? '', ['page','label','url'], true)) {
                    throw new \invalid_parameter_exception('New material requires section, type, name and unique mm- idnumber.');
                }
                $target = ['section' => $op['section'], 'name' => $op['name'], 'idnumber' => $op['idnumber'], 'type' => $op['type']];
            } else {
                $target = course_snapshot::activity(get_fast_modinfo($course)->get_cm($cmid));
                if (!$target['editable'] || !in_array($target['type'], ['page','label','url'], true)) {
                    throw new \invalid_parameter_exception('This activity is not a supported editable basic material.');
                }
            }
            $field = $target['type'] === 'url' ? 'externalurl' : 'html';
            if (!array_key_exists($field, $op) || !is_string($op[$field])) {
                throw new \invalid_parameter_exception('Explicit ' . $field . ' string required; omitted content cannot clear an activity.');
            }
            $result = create_activity::execute_guarded($course->id, $target['section'], $target['type'],
                $target['name'], $html, $op['externalurl'] ?? '', $target['idnumber'], ['cmid' => $cmid, 'revision' => $revision]);
            return ['cmid' => $result['cmid'], 'chapterid' => 0, 'action' => $action];
        }
        if (!array_key_exists('html', $op) || !is_string($op['html'])) {
            throw new \invalid_parameter_exception('Explicit html string required; omitted content cannot clear a chapter.');
        }
        $lockkey = 'activity_' . hash('sha256', $course->id . '|book');
        $lock = \core\lock\lock_config::get_lock_factory('local_magicmoodle')->get_lock($lockkey, 30);
        if (!$lock) { throw new \moodle_exception('locktimeout', 'error'); }
        try {
            $cm = get_fast_modinfo($course)->get_cm($cmid);
            $actual = course_snapshot::activity($cm);
            if ($cm->modname !== 'book' || $actual['revision'] !== $revision) {
                throw new \invalid_parameter_exception('Book revision or identity changed; read again.');
            }
            $modulecontext = \context_module::instance($cm->id);
            require_capability('mod/book:edit', $modulecontext);
            $book = $DB->get_record('book', ['id' => $cm->instance], '*', MUST_EXIST);
            $title = $op['title'] ?? null;
            if (!is_string($title) || trim($title) === '' || \core_text::strlen($title) > 255) {
                throw new \invalid_parameter_exception('Valid chapter title required.');
            }
            $safehtml = clean_text($html, FORMAT_HTML);
            $transaction = $DB->start_delegated_transaction();
            try {
                if ($action === 'edit-chapter') {
                    if (!is_int($op['chapterid'] ?? null) || $op['chapterid'] < 1) {
                        throw new \invalid_parameter_exception('Existing chapter ID required.');
                    }
                    $chapter = $DB->get_record('book_chapters', ['id' => $op['chapterid'], 'bookid' => $book->id], '*', MUST_EXIST);
                    if ((int)$chapter->contentformat !== (int)FORMAT_HTML) {
                        throw new \invalid_parameter_exception('Non-HTML chapter requires manual conversion.');
                    }
                    $chapter->title = trim($title);
                    $chapter->content = $safehtml;
                    $chapter->timemodified = time();
                    // No File API mutation: embedded files, tags, order and chapter ID are preserved.
                    $DB->update_record('book_chapters', $chapter);
                    \mod_book\event\chapter_updated::create_from_chapter($book, $modulecontext, $chapter)->trigger();
                } else {
                    $max = (int)$DB->get_field_sql('SELECT MAX(pagenum) FROM {book_chapters} WHERE bookid = ?', [$book->id]);
                    $chapter = (object)['bookid' => $book->id, 'pagenum' => $max + 1, 'subchapter' => 0,
                        'title' => trim($title), 'content' => $safehtml, 'contentformat' => FORMAT_HTML,
                        'hidden' => 0, 'timecreated' => time(), 'timemodified' => time(), 'importsrc' => ''];
                    $chapter->id = $DB->insert_record('book_chapters', $chapter);
                    \mod_book\event\chapter_created::create_from_chapter($book, $modulecontext, $chapter)->trigger();
                }
                $DB->set_field('book', 'revision', $book->revision + 1, ['id' => $book->id]);
                $transaction->allow_commit();
            } catch (\Throwable $exception) {
                $transaction->rollback($exception);
                throw $exception;
            }
            rebuild_course_cache($course->id, true);
            return ['cmid' => (int)$cm->id, 'chapterid' => (int)$chapter->id, 'action' => $action];
        } finally {
            $lock->release();
        }
    }

    public static function execute_returns() {
        return new \external_single_structure([
            'cmid' => new \external_value(PARAM_INT, 'Activity ID'),
            'chapterid' => new \external_value(PARAM_INT, 'Chapter ID, or zero'),
            'action' => new \external_value(PARAM_TEXT, 'Applied operation'),
        ]);
    }
}
