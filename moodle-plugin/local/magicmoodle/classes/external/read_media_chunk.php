<?php
namespace local_magicmoodle\external;
defined('MOODLE_INTERNAL') || die();
require_once($CFG->libdir . '/externallib.php');

/** Read one bounded chunk of a course-owned learning attachment, never user files. */
class read_media_chunk extends \external_api {
    public static function execute_parameters() {
        return new \external_function_parameters([
            'courseid' => new \external_value(PARAM_INT, 'Course ID'),
            'cmid' => new \external_value(PARAM_INT, 'Activity ID'),
            'chapterid' => new \external_value(PARAM_INT, 'Book chapter ID or zero'),
            'filepath' => new \external_value(PARAM_RAW, 'Moodle virtual path'),
            'filename' => new \external_value(PARAM_RAW, 'File name'),
            'sha1' => new \external_value(PARAM_ALPHANUMEXT, 'Expected content hash'),
            'offset' => new \external_value(PARAM_INT, 'Byte offset'),
            'length' => new \external_value(PARAM_INT, 'Maximum bytes, up to 512 KiB'),
        ]);
    }

    public static function execute($courseid, $cmid, $chapterid, $filepath, $filename, $sha1, $offset, $length) {
        global $DB;
        $p = self::validate_parameters(self::execute_parameters(),
            compact('courseid', 'cmid', 'chapterid', 'filepath', 'filename', 'sha1', 'offset', 'length'));
        if ($p['offset'] < 0 || $p['length'] < 1 || $p['length'] > 524288
                || !preg_match('/^[a-f0-9]{40}$/D', $p['sha1'])
                || !preg_match('#^/(?:[^/]+/)*$#D', $p['filepath'])
                || strpos($p['filepath'], '\\') !== false
                || preg_match('#/(?:\.|\.\.)/#', $p['filepath'])
                || $p['filename'] === '' || in_array($p['filename'], ['.', '..'], true)
                || strpbrk($p['filename'], "/\\") !== false
                || preg_match('/[\x00-\x1f\x7f]/', $p['filepath'] . $p['filename'])) {
            throw new \invalid_parameter_exception('Invalid media chunk identity or range.');
        }
        $course = get_course($p['courseid']);
        $context = \context_course::instance($course->id);
        self::validate_context($context);
        require_capability('moodle/course:manageactivities', $context);
        $cm = get_fast_modinfo($course)->get_cm($p['cmid']);
        $modulecontext = \context_module::instance($cm->id);
        self::validate_context($modulecontext);
        require_capability('moodle/course:manageactivities', $modulecontext);
        if (!empty($cm->deletioninprogress)) {
            throw new \invalid_parameter_exception('Activity is being deleted.');
        }
        $itemid = 0;
        switch ($cm->modname) {
            case 'book':
                require_capability('mod/book:edit', $modulecontext);
                $DB->get_record('book_chapters', ['id' => $p['chapterid'], 'bookid' => $cm->instance], 'id', MUST_EXIST);
                $itemid = $p['chapterid'];
                $area = 'chapter';
                break;
            case 'page': case 'resource':
                $area = 'content';
                break;
            case 'label':
                $area = 'intro';
                break;
            default:
                throw new \invalid_parameter_exception('Unsupported learning attachment area.');
        }
        if ($cm->modname !== 'book' && $p['chapterid'] !== 0) {
            throw new \invalid_parameter_exception('Unexpected chapter ID.');
        }
        $file = get_file_storage()->get_file($modulecontext->id, 'mod_' . $cm->modname,
            $area, $itemid, $p['filepath'], $p['filename']);
        if (!$file || $file->is_directory() || $file->is_external_file()
                || $file->get_contenthash() !== $p['sha1'] || $p['offset'] > $file->get_filesize()) {
            throw new \invalid_parameter_exception('Attachment missing, external or changed; read snapshot again.');
        }
        $total = (int)$file->get_filesize();
        $want = min($p['length'], $total - $p['offset']);
        $handle = $file->get_content_file_handle();
        try {
            if (fseek($handle, $p['offset']) !== 0) {
                throw new \moodle_exception('invalidfile', 'error');
            }
            $data = '';
            while (strlen($data) < $want) {
                $part = fread($handle, $want - strlen($data));
                if ($part === false || $part === '') {
                    throw new \moodle_exception('invalidfile', 'error');
                }
                $data .= $part;
            }
        } finally {
            fclose($handle);
        }
        return ['sha1' => $file->get_contenthash(), 'total' => $total, 'offset' => $p['offset'],
            'data' => base64_encode($data), 'eof' => $p['offset'] + strlen($data) === $total];
    }

    public static function execute_returns() {
        return new \external_single_structure([
            'sha1' => new \external_value(PARAM_ALPHANUMEXT, 'Content hash'),
            'total' => new \external_value(PARAM_INT, 'Full size'),
            'offset' => new \external_value(PARAM_INT, 'Chunk start'),
            'data' => new \external_value(PARAM_RAW, 'Base64 bytes'),
            'eof' => new \external_value(PARAM_BOOL, 'Last chunk'),
        ]);
    }
}
