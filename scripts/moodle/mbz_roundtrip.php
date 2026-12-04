<?php
/** Disposable Moodle 4.1 integration fixture; never run against production. */
define('CLI_SCRIPT', true);
$root = getenv('MOODLE_ROOT');
if ($root !== '/tmp/moodle' || !is_file($root . '/config.php')) {
    fwrite(STDERR, "Fixture requires the isolated CI Moodle root.\n");
    exit(2);
}
require($root . '/config.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->libdir . '/gradelib.php');
if ($CFG->wwwroot !== 'http://localhost' || $CFG->dataroot !== '/tmp/moodledata') {
    throw new RuntimeException('Unexpected fixture environment.');
}
global $DB, $USER;
\core\session\manager::set_user(get_admin());
$mode = $argv[1] ?? '';
$sentinel = 'MBZ_PILOT_SENTINEL_2026';
$bytes = "MBZ fixture bytes\n";
$gift = "::pilot-one::Two plus two? {=4 ~5}\n\n::pilot-two::Choose A and B {~%50%A ~%50%B ~%0%C}\n";
function expect_fixture($condition, $message) {
    if (!$condition) {
        throw new RuntimeException($message);
    }
}
function get_fixture_module($courseid, $type) {
    global $DB;
    $rows = $DB->get_records_sql(
        "SELECT cm.* FROM {course_modules} cm JOIN {modules} m ON m.id = cm.module
         WHERE cm.course = :course AND m.name = :type AND cm.deletioninprogress = 0",
        ['course' => $courseid, 'type' => $type]
    );
    expect_fixture(count($rows) === 1, 'Expected exactly one ' . $type . ' module.');
    return reset($rows);
}
function verify_fixture($courseid, $sentinel, $bytes, $profile = 'original') {
    global $DB;
    $course = $DB->get_record('course', ['id' => $courseid], '*', MUST_EXIST);
    expect_fixture((int)$course->visible === 0, 'Fixture course must remain hidden.');
    $bookcm = get_fixture_module($courseid, 'book');
    $chapters = array_values($DB->get_records('book_chapters', ['bookid' => $bookcm->instance], 'pagenum ASC'));
    expect_fixture(count($chapters) === 2, 'Expected exactly two Book chapters.');
    expect_fixture(strpos($chapters[0]->content, $sentinel) !== false, 'Book text lost.');
    expect_fixture(strpos($chapters[1]->content, 'SECOND_CHAPTER') !== false, 'Second chapter lost.');
    $fs = get_file_storage();
    $embedded = $fs->get_file(context_module::instance($bookcm->id)->id,
        'mod_book', 'chapter', $chapters[0]->id, '/assets/', 'embedded.txt');
    expect_fixture($embedded && $embedded->get_content() === $bytes, 'Embedded file lost or changed.');
    $resources = $DB->get_records_sql(
        "SELECT cm.* FROM {course_modules} cm JOIN {modules} m ON m.id = cm.module
         WHERE cm.course = :course AND m.name = :type AND cm.deletioninprogress = 0",
        ['course' => $courseid, 'type' => 'resource']
    );
    expect_fixture(count($resources) === ($profile === 'full' ? 2 : 1), 'Unexpected Resource count.');
    $small = 0;
    $large = 0;
    foreach ($resources as $resource) {
        $contextid = context_module::instance($resource->id)->id;
        $file = $fs->get_file($contextid, 'mod_resource', 'content', 0, '/', 'fixture.txt');
        $media = $fs->get_file($contextid, 'mod_resource', 'content', 0, '/', 'large.mp3');
        expect_fixture((bool)$file !== (bool)$media, 'Unexpected Resource content.');
        if ($file) {
            expect_fixture($file->get_content() === $bytes, 'Resource bytes changed.');
            $small++;
        }
        if ($media) {
            expect_fixture($media->get_content() === str_repeat('A', 2048), 'Large media bytes changed.');
            $large++;
        }
    }
    expect_fixture($small === 1 && $large === ($profile === 'full' ? 1 : 0), 'Resource profile mismatch.');
    $quizcm = get_fixture_module($courseid, 'quiz');
    $quiz = $DB->get_record('quiz', ['id' => $quizcm->instance], '*', MUST_EXIST);
    expect_fixture($DB->count_records('quiz_slots', ['quizid' => $quiz->id]) === 2, 'Quiz slots lost or duplicated.');
    expect_fixture(abs((float)$quiz->grade - 10.0) < 0.0001 && (int)$quiz->attempts === 2, 'Quiz grading settings changed.');
    $grade = grade_item::fetch(['courseid' => $courseid, 'itemtype' => 'mod', 'itemmodule' => 'quiz',
        'iteminstance' => $quiz->id, 'itemnumber' => 0]);
    expect_fixture($grade && abs((float)$grade->gradepass - 6.0) < 0.0001, 'Quiz passing grade changed.');
    echo 'MBZ_ROUNDTRIP_VERIFIED courseid=' . $courseid . ' hidden=1 bookchapters=2 resource_sha256=' .
        hash('sha256', $bytes) . " quizslots=2 maxgrade=10 passgrade=6\n";
}
if ($mode === 'create') {
    $template = $DB->get_record('course', ['id' => SITEID], '*', MUST_EXIST);
    unset($template->id);
    $template->fullname = 'Hidden MBZ pilot fixture';
    $template->shortname = 'MM-PILOT-' . bin2hex(random_bytes(5));
    $template->idnumber = $template->shortname;
    $template->category = 1;
    $template->format = 'topics';
    $template->numsections = 1;
    $template->visible = 0;
    $course = create_course($template);
    course_create_sections_if_missing($course, [1]);
    $chapters = [
        ['sourceid' => 'pilot-a', 'title' => 'First', 'content' => '<p>' . $sentinel .
            '</p><p><a href="@@PLUGINFILE@@/assets/embedded.txt">File</a></p>', 'subchapter' => false,
            'files' => [['filepath' => '/assets/', 'filename' => 'embedded.txt', 'contentbase64' => base64_encode($bytes)]]],
        ['sourceid' => 'pilot-b', 'title' => 'Second', 'content' => '<p>SECOND_CHAPTER</p>', 'subchapter' => false],
    ];
    $book = \local_magicmoodle\external\create_book::execute($course->id, 1, 'Book', $chapters, [], 1, 'pilot-book');
    $resource = \local_magicmoodle\external\create_resource::execute($course->id, 1, 'Resource', 'fixture.txt',
        base64_encode($bytes), '', '', '', ['name', 'file'], 'pilot-file');
    $quiz = \local_magicmoodle\external\create_quiz::execute($course->id, 1, 'Quiz', '', $gift, 0, 2, 10, 60,
        false, 1, false, 'grade', 2, '', ['name', 'grade', 'passingpercent'], 'pilot-quiz');
    $bookretry = \local_magicmoodle\external\create_book::execute($course->id, 1, 'Book', $chapters,
        $book['chapterids'], 1, 'pilot-book');
    $resretry = \local_magicmoodle\external\create_resource::execute($course->id, 1, 'Resource', 'fixture.txt',
        base64_encode($bytes), '', 'fixture.txt', $resource['sha256'], ['name', 'file'], 'pilot-file');
    $quizretry = \local_magicmoodle\external\create_quiz::execute($course->id, 1, 'Quiz', '', $gift, 0, 2, 10, 60,
        false, 1, false, 'grade', 2, $quiz['giftsha256'], ['name', 'grade', 'passingpercent'], 'pilot-quiz');
    expect_fixture($book['cmid'] === $bookretry['cmid'] && $book['chapterids'] === $bookretry['chapterids'], 'Book retry identity changed.');
    expect_fixture($resource['cmid'] === $resretry['cmid'], 'Resource retry identity changed.');
    expect_fixture($quiz['cmid'] === $quizretry['cmid'], 'Quiz retry identity changed.');
    verify_fixture($course->id, $sentinel, $bytes);
    echo "MBZ_RETRY_VERIFIED\nMBZ_FIXTURE_COURSE_ID={$course->id}\n";
    exit(0);
}
if ($mode === 'add-media') {
    $courseid = (int)getenv('MBZ_COURSE_ID');
    expect_fixture($courseid > SITEID, 'Fixture course ID missing.');
    \local_magicmoodle\external\create_resource::execute($courseid, 1, 'Large synthetic audio', 'large.mp3',
        base64_encode(str_repeat('A', 2048)), '', '', '', ['name', 'file'], 'pilot-large-media');
    echo "MEDIA_FIXTURE_CREATED\n";
    exit(0);
}
if ($mode === 'verify') {
    $courseid = (int)getenv('MBZ_COURSE_ID');
    expect_fixture($courseid > SITEID, 'Restored course ID missing.');
    $profile = $argv[2] ?? 'original';
    expect_fixture(in_array($profile, ['original', 'full', 'compact'], true), 'Invalid fixture profile.');
    verify_fixture($courseid, $sentinel, $bytes, $profile);
    echo "MBZ_PROFILE_RESTORE_VERIFIED profile={$profile}\n";
    exit(0);
}
fwrite(STDERR, "Usage: php mbz_roundtrip.php create|add-media|verify [original|full|compact]\n");
exit(2);
