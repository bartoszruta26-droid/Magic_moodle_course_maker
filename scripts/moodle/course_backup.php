<?php
/** Native Moodle course backup, CLI only. Run as the authorized Moodle OS administrator. */
define('CLI_SCRIPT', true);
umask(0077);
$root = getenv('MOODLE_ROOT');
if (!$root || !is_file($root . '/config.php')) {
    fwrite(STDERR, "Set MOODLE_ROOT to an authorized Moodle installation.\n");
    exit(2);
}
require($root . '/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->dirroot . '/backup/util/includes/backup_includes.php');
require_once($CFG->dirroot . '/course/lib.php');

list($options, $unknown) = cli_get_params([
    'courseid' => '', 'destination' => '', 'profile' => 'full',
    'threshold-bytes' => '52428800', 'help' => false,
], ['h' => 'help']);
if ($options['help']) {
    echo "Usage: php course_backup.php --courseid=ID --destination=/new/private/directory --profile=full|compact [--threshold-bytes=52428800]\n";
    exit(0);
}
if ($unknown || !ctype_digit((string)$options['courseid']) || (int)$options['courseid'] <= SITEID
        || !ctype_digit((string)$options['threshold-bytes']) || (int)$options['threshold-bytes'] < 1
        || !in_array($options['profile'], ['full', 'compact'], true)) {
    cli_error('Invalid course, profile or threshold.');
}
$destination = rtrim($options['destination'], '/');
$parent = realpath(dirname($destination));
if ($destination === '' || $destination[0] !== '/' || !$parent || !is_dir($parent)
        || is_link($destination) || file_exists($destination)) {
    cli_error('Destination must be a new absolute directory under an existing private parent.');
}
$course = get_course((int)$options['courseid']);
$admin = get_admin();
if (!$admin) { cli_error('No Moodle administrator account.'); }
\core\session\manager::set_user($admin);
$context = context_course::instance($course->id);
require_capability('moodle/backup:backupcourse', $context);
$threshold = (int)$options['threshold-bytes'];
$profile = $options['profile'];
$excluded = [];
$largefiles = function($contextid) use ($DB, $threshold) {
    $rows = $DB->get_records_select('files', 'contextid = ? AND filesize > ? AND filename <> ?',
        [$contextid, $threshold, '.'], 'id ASC', 'id,filename,filesize,mimetype,contenthash');
    return array_values(array_filter($rows, function($row) {
        return preg_match('#^(audio|video|image)/#i', (string)$row->mimetype)
            || preg_match('/\.(mp4|m4v|mov|webm|mkv|avi|mp3|wav|flac|ogg|m4a|jpg|jpeg|png|tiff|webp)$/i', $row->filename);
    }));
};
if ($profile === 'compact') {
    // Omit whole standalone Resource activities, never remove files from live course.
    // Embedded media in other contexts needs a reviewed derivative course; fail closed.
    if ($largefiles($context->id)) {
        cli_error('Large course-context media detected. Compact backup requires explicit review.');
    }
    foreach (get_fast_modinfo($course)->get_cms() as $cm) {
        $files = $largefiles(context_module::instance($cm->id)->id);
        if (!$files) { continue; }
        if ($cm->modname !== 'resource') {
            cli_error('Large embedded or non-Resource media in CM ' . $cm->id . '; compact backup stopped.');
        }
        // The entire Resource is omitted, so record all content files, not just large ones.
        $allfiles = get_file_storage()->get_area_files(context_module::instance($cm->id)->id,
            'mod_resource', 'content', 0, 'filepath, filename', false);
        $excluded[$cm->id] = ['cmid' => $cm->id, 'name' => $cm->name, 'section' => (int)$cm->sectionnum,
            'files' => array_values(array_map(function($f) {
                return ['filename' => $f->get_filename(), 'filepath' => $f->get_filepath(),
                    'bytes' => (int)$f->get_filesize(), 'sha1' => $f->get_contenthash()];
            }, $allfiles))];
    }
}
if (!mkdir($destination, 0700)) { cli_error('Cannot reserve destination directory.'); }
$filename = 'course-' . $course->id . '-' . $profile . '.mbz';
$bc = null;
try {
    $bc = new backup_controller(backup::TYPE_1COURSE, $course->id, backup::FORMAT_MOODLE,
        backup::INTERACTIVE_YES, backup::MODE_GENERAL, $admin->id);
    $plan = $bc->get_plan();
    $users = $plan->get_setting('users');
    if ($users->get_value()) { $users->set_value(false); }
    if ($users->get_value()) { throw new RuntimeException('Cannot disable user data.'); }
    foreach ($excluded as $cmid => $entry) {
        $setting = $plan->get_setting('resource_' . $cmid . '_included');
        if ($setting->get_value()) { $setting->set_value(false); }
        if ($setting->get_value()) { throw new RuntimeException('Cannot exclude requested Resource.'); }
    }
    $plan->get_setting('filename')->set_value($filename);
    $bc->finish_ui();
    if ($users->get_value()) { throw new RuntimeException('User data unexpectedly enabled.'); }
    foreach ($excluded as $cmid => $entry) {
        if ($plan->get_setting('resource_' . $cmid . '_included')->get_value()) {
            throw new RuntimeException('Resource exclusion unexpectedly reset.');
        }
    }
    $bc->execute_plan();
    $results = $bc->get_results();
    $file = $results['backup_destination'] ?? null;
    $temporary = $destination . '/backup.partial';
    if (!$file || !$file->copy_content_to($temporary) || sha1_file($temporary) !== $file->get_contenthash()) {
        throw new RuntimeException('Native backup copy or integrity check failed.');
    }
    $manifest = [
        'format' => 'magic-moodle-native-backup-v1', 'courseid' => (int)$course->id,
        'profile' => $profile, 'users' => false, 'threshold_bytes' => $threshold,
        'site_sha256' => hash('sha256', rtrim($CFG->wwwroot, '/')),
        'archive' => $filename, 'sha256' => hash_file('sha256', $temporary),
        'bytes' => filesize($temporary), 'excluded_resources' => array_values($excluded),
        'status' => 'native_created', 'restore_verified' => false,
    ];
    if (!rename($temporary, $destination . '/' . $filename)) {
        throw new RuntimeException('Cannot finalize archive.');
    }
    $json = json_encode($manifest, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
    if (file_put_contents($destination . '/manifest.json.partial', $json . "\n") !== strlen($json) + 1
            || !rename($destination . '/manifest.json.partial', $destination . '/manifest.json')) {
        throw new RuntimeException('Cannot finalize backup manifest.');
    }
    $file->delete();
    echo 'NATIVE_BACKUP_CREATED ' . $profile . ' excluded=' . count($excluded) . ' sha256=' . $manifest['sha256'] . "\n";
} catch (\Throwable $e) {
    fwrite(STDERR, "Native backup failed; incomplete output is not approved: " . $e->getMessage() . "\n");
    exit(2);
} finally {
    if ($bc) { $bc->destroy(); }
}
