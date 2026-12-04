<?php
defined('MOODLE_INTERNAL') || die();

use local_magicmoodle\external\create_assignment;
use local_magicmoodle\external\create_book;
use local_magicmoodle\external\create_glossary;
use local_magicmoodle\external\create_quiz;
use local_magicmoodle\external\create_resource;

/**
 * Integration tests for in-place synchronization against a real Moodle 4.1 database.
 *
 * @package    local_magicmoodle
 * @category   test
 */
final class local_magicmoodle_sync_external_test extends advanced_testcase {
    protected function setUp(): void {
        parent::setUp();
        $this->resetAfterTest();
        $this->setAdminUser();
    }

    /**
     * Create a course with a section available to module endpoints.
     *
     * @return stdClass
     */
    private function create_sync_course(): stdClass {
        return $this->getDataGenerator()->create_course(['numsections' => 2]);
    }

    public function test_book_chapter_sync_preserves_chapter_and_module_ids(): void {
        global $DB;

        $course = $this->create_sync_course();
        $chapters = [
            ['sourceid' => 'chapter-intro', 'title' => 'Start', 'content' => '<p>Pierwsza treść</p>', 'subchapter' => false],
            ['sourceid' => 'chapter-main', 'title' => 'Rozdział główny', 'content' => '<p>Druga treść</p>', 'subchapter' => false],
        ];

        $created = create_book::execute(
            $course->id, 1, 'Podręcznik', $chapters, [], 1, 'it-book-001'
        );
        $this->assertTrue($created['created']);
        $this->assertCount(2, $created['chapterids']);

        $updatedchapters = [
            ['sourceid' => 'chapter-intro', 'title' => 'Wprowadzenie', 'content' => '<p>Treść po zmianie</p>', 'subchapter' => false],
            ['sourceid' => 'chapter-main', 'title' => 'Rozdział główny', 'content' => '<p>Druga treść</p>', 'subchapter' => false],
        ];
        $updated = create_book::execute(
            $course->id, 1, 'Podręcznik po zmianie', $updatedchapters, $created['chapterids'], 1, 'it-book-001'
        );

        $this->assertFalse($updated['created']);
        $this->assertTrue($updated['updated']);
        $this->assertSame($created['cmid'], $updated['cmid']);
        $this->assertSame($created['instanceid'], $updated['instanceid']);
        $this->assertSame($created['chapterids'], $updated['chapterids']);
        $this->assertSame(2, $updated['chapters_updated']);

        $chapter = $DB->get_record('book_chapters', ['id' => $created['chapterids'][0]['chapterid']], '*', MUST_EXIST);
        $this->assertSame('Wprowadzenie', $chapter->title);
        $this->assertSame('<p>Treść po zmianie</p>', $chapter->content);
    }

    public function test_book_update_rolls_back_all_chapters_after_mid_operation_database_failure(): void {
        global $DB;

        if ($DB->get_dbfamily() !== 'mysql') {
            $this->markTestSkipped('The rollback fault-injection test requires MySQL/MariaDB triggers.');
        }

        $course = $this->create_sync_course();
        $oldasset = 'old chapter asset';
        $newasset = 'replacement chapter asset';
        $chapters = [
            [
                'sourceid' => 'chapter-one',
                'title' => 'Pierwszy',
                'content' => '<p>Stara 1</p>',
                'subchapter' => false,
                'files' => [[
                    'filepath' => '/assets/',
                    'filename' => 'old.txt',
                    'contentbase64' => base64_encode($oldasset),
                ]],
            ],
            ['sourceid' => 'chapter-two', 'title' => 'Drugi', 'content' => '<p>Stara 2</p>', 'subchapter' => false],
        ];
        $created = create_book::execute(
            $course->id, 1, 'Książka rollback', $chapters, [], 1, 'it-book-rollback'
        );

        $prefix = $DB->get_prefix();
        $table = $prefix . 'book_chapters';
        $trigger = 'local_mm_book_rollback_test';
        $DB->execute("DROP TRIGGER IF EXISTS {$trigger}");
        // Moodle's database abstraction rejects multi-statement SQL. Use a
        // single-statement trigger; the NOT NULL constraint raises an error
        // only when the second chapter receives the sentinel title.
        $DB->execute(
            "CREATE TRIGGER {$trigger} BEFORE UPDATE ON {$table} FOR EACH ROW "
            . "SET NEW.title = IF(NEW.title = 'FAIL_ROLLBACK', NULL, NEW.title)"
        );

        try {
            $changed = [
                [
                    'sourceid' => 'chapter-one',
                    'title' => 'Pierwszy po zmianie',
                    'content' => '<p>Nowa 1</p>',
                    'subchapter' => false,
                    'files' => [[
                        'filepath' => '/assets/',
                        'filename' => 'new.txt',
                        'contentbase64' => base64_encode($newasset),
                    ]],
                ],
                ['sourceid' => 'chapter-two', 'title' => 'FAIL_ROLLBACK', 'content' => '<p>Nowa 2</p>', 'subchapter' => false],
            ];
            try {
                create_book::execute(
                    $course->id, 1, 'Książka rollback', $changed, $created['chapterids'], 1, 'it-book-rollback'
                );
                $this->fail('Expected the injected database failure to abort the transaction.');
            } catch (\Throwable $exception) {
                $this->assertStringContainsString('cannot be null', strtolower($exception->getMessage()));
            }
        } finally {
            $DB->execute("DROP TRIGGER IF EXISTS {$trigger}");
        }

        $first = $DB->get_record('book_chapters', ['id' => $created['chapterids'][0]['chapterid']], '*', MUST_EXIST);
        $second = $DB->get_record('book_chapters', ['id' => $created['chapterids'][1]['chapterid']], '*', MUST_EXIST);
        $this->assertSame('Pierwszy', $first->title);
        $this->assertSame('<p>Stara 1</p>', $first->content);
        $this->assertSame('Drugi', $second->title);
        $this->assertSame('<p>Stara 2</p>', $second->content);

        $context = context_module::instance($created['cmid']);
        $fs = get_file_storage();
        $chapterid = $created['chapterids'][0]['chapterid'];
        $oldfile = $fs->get_file($context->id, 'mod_book', 'chapter', $chapterid, '/assets/', 'old.txt');
        $newfile = $fs->get_file($context->id, 'mod_book', 'chapter', $chapterid, '/assets/', 'new.txt');
        $this->assertNotFalse($oldfile);
        $this->assertSame($oldasset, $oldfile->get_content());
        $this->assertFalse($newfile);
    }

    public function test_glossary_sync_preserves_entry_ids_and_updates_terms(): void {
        global $DB;

        $course = $this->create_sync_course();
        $entries = [
            ['sourceid' => 'term-one', 'term' => 'Masaż', 'definition' => '<p>Definicja pierwsza</p>'],
            ['sourceid' => 'term-two', 'term' => 'Rehabilitacja', 'definition' => '<p>Definicja druga</p>'],
        ];
        $created = create_glossary::execute(
            $course->id, 1, 'Słownik', '<p>Opis</p>', $entries, [], 'it-glossary-001'
        );
        $this->assertTrue($created['created']);
        $this->assertCount(2, $created['entryids']);

        $updated = create_glossary::execute(
            $course->id,
            1,
            'Słownik po zmianie',
            '<p>Nowy opis</p>',
            [
                ['sourceid' => 'term-one', 'term' => 'Masaż leczniczy', 'definition' => '<p>Nowa definicja</p>'],
                ['sourceid' => 'term-two', 'term' => 'Rehabilitacja', 'definition' => '<p>Definicja druga</p>'],
            ],
            $created['entryids'],
            'it-glossary-001'
        );

        $this->assertFalse($updated['created']);
        $this->assertTrue($updated['updated']);
        $this->assertSame($created['cmid'], $updated['cmid']);
        $this->assertSame($created['instanceid'], $updated['instanceid']);
        $this->assertSame($created['entryids'], $updated['entryids']);
        $this->assertSame(2, $updated['entries_updated']);

        $entry = $DB->get_record('glossary_entries', ['id' => $created['entryids'][0]['entryid']], '*', MUST_EXIST);
        $this->assertSame('Masaż leczniczy', $entry->concept);
        $this->assertSame('<p>Nowa definicja</p>', $entry->definition);
    }

    public function test_assignment_sync_preserves_instance_and_existing_submission_records(): void {
        global $DB;

        $course = $this->create_sync_course();
        $created = create_assignment::execute(
            $course->id, 1, 'Zadanie', '<p>Opis</p>', 0, 0, 0, 100, 'both',
            3, 10485760, false, false, false,
            ['name', 'intro', 'duedate', 'grade'], 'it-assignment-001'
        );
        $this->assertTrue($created['created']);

        $updated = create_assignment::execute(
            $course->id, 1, 'Zadanie po zmianie', '<p>Nowy opis</p>', 0, 2000000000, 0, 100, 'both',
            3, 10485760, false, false, false,
            ['name', 'intro', 'duedate', 'grade'], 'it-assignment-001'
        );
        $this->assertFalse($updated['created']);
        $this->assertTrue($updated['updated']);
        $this->assertSame($created['cmid'], $updated['cmid']);
        $this->assertSame($created['instanceid'], $updated['instanceid']);

        $assignment = $DB->get_record('assign', ['id' => $created['instanceid']], '*', MUST_EXIST);
        $this->assertSame('Zadanie po zmianie', $assignment->name);
        $this->assertSame(2000000000, (int)$assignment->duedate);
        $this->assertSame(0, $DB->count_records('assign_submission', ['assignment' => $assignment->id]));
    }

    public function test_resource_sync_replaces_only_the_manifest_managed_file(): void {
        global $DB, $USER;

        $course = $this->create_sync_course();
        $firstcontent = 'pierwsza wersja pliku';
        $created = create_resource::execute(
            $course->id, 1, 'Dokument', 'source.txt', base64_encode($firstcontent), '',
            '', '', ['name', 'file'], 'it-resource-001'
        );
        $this->assertTrue($created['created']);

        $context = context_module::instance($created['cmid']);
        $fs = get_file_storage();
        $fs->create_file_from_string([
            'contextid' => $context->id,
            'component' => 'mod_resource',
            'filearea' => 'content',
            'itemid' => 0,
            'filepath' => '/',
            'filename' => 'manual-extra.txt',
            'userid' => $USER->id,
        ], 'plik ręczny');

        $secondcontent = 'druga wersja pliku';
        $updated = create_resource::execute(
            $course->id, 1, 'Dokument po zmianie', 'source.txt', base64_encode($secondcontent), '',
            'source.txt', $created['sha256'], ['name', 'file'], 'it-resource-001'
        );
        $this->assertFalse($updated['created']);
        $this->assertTrue($updated['updated']);
        $this->assertSame($created['cmid'], $updated['cmid']);
        $this->assertSame($created['instanceid'], $updated['instanceid']);

        $managed = $fs->get_file($context->id, 'mod_resource', 'content', 0, '/', 'source.txt');
        $manual = $fs->get_file($context->id, 'mod_resource', 'content', 0, '/', 'manual-extra.txt');
        $this->assertNotFalse($managed);
        $this->assertNotFalse($manual);
        $this->assertSame($secondcontent, $managed->get_content());
        $this->assertSame('plik ręczny', $manual->get_content());
    }

    public function test_quiz_settings_sync_preserves_question_slots_and_attempts(): void {
        global $DB;

        $course = $this->create_sync_course();
        $gift = "::sync-question:: Czy synchronizacja zachowuje pytania? {TRUE}";
        $created = create_quiz::execute(
            $course->id, 1, 'Quiz', '<p>Opis</p>', $gift, 0, 2, 10, 0,
            true, 1, false, 'grade', 1, '', ['name', 'intro'], 'it-quiz-001'
        );
        $this->assertTrue($created['created']);
        $slotsbefore = $DB->get_records('quiz_slots', ['quizid' => $created['instanceid']], 'slot ASC');
        $student = $this->getDataGenerator()->create_and_enrol($course, 'student');
        $this->setUser($student);
        $quizgenerator = $this->getDataGenerator()->get_plugin_generator('mod_quiz');
        $attempt = $quizgenerator->create_attempt($created['instanceid'], $student->id);
        $this->assertNotEmpty($attempt->id);
        $this->assertSame((int)$student->id, (int)$attempt->userid);
        $this->assertSame(0, (int)$attempt->preview);
        $this->setAdminUser();

        $updated = create_quiz::execute(
            $course->id, 1, 'Quiz po zmianie', '<p>Nowy opis</p>', $gift, 600, 2, 10, 0,
            false, 1, false, 'grade', 1, $created['giftsha256'], ['name', 'intro', 'timelimit', 'shuffleanswers'],
            'it-quiz-001'
        );
        $this->assertFalse($updated['created']);
        $this->assertTrue($updated['updated']);
        $this->assertSame($created['cmid'], $updated['cmid']);
        $this->assertSame($created['instanceid'], $updated['instanceid']);
        $slotidsafter = array_keys($DB->get_records('quiz_slots', ['quizid' => $created['instanceid']], 'slot ASC'));
        $this->assertSame(array_keys($slotsbefore), $slotidsafter);
        $this->assertSame(1, $DB->count_records('quiz_attempts', ['quiz' => $created['instanceid'], 'preview' => 0]));
    }

    public function test_book_chapter_assets_are_replaced_and_same_path_is_supported(): void {
        $course = $this->create_sync_course();
        $firstbytes = "old binary \x00 content";
        $created = create_book::execute(
            $course->id,
            1,
            'Book assets',
            [[
                'sourceid' => 'chapter-assets',
                'title' => 'Assets',
                'content' => '<p><img src="@@PLUGINFILE@@/assets/image.bin"></p>',
                'subchapter' => false,
                'files' => [[
                    'filepath' => '/assets/',
                    'filename' => 'image.bin',
                    'contentbase64' => base64_encode($firstbytes),
                ]],
            ]],
            [],
            1,
            'it-book-assets-same-path'
        );

        $context = context_module::instance($created['cmid']);
        $chapterid = $created['chapterids'][0]['chapterid'];
        $fs = get_file_storage();
        $oldfile = $fs->get_file($context->id, 'mod_book', 'chapter', $chapterid, '/assets/', 'image.bin');
        $this->assertNotFalse($oldfile);
        $this->assertSame($firstbytes, $oldfile->get_content());

        $secondbytes = "new binary \x00 content";
        $updated = create_book::execute(
            $course->id,
            1,
            'Book assets',
            [[
                'sourceid' => 'chapter-assets',
                'title' => 'Assets updated',
                'content' => '<p><img src="@@PLUGINFILE@@/assets/image.bin"></p>',
                'subchapter' => false,
                'files' => [[
                    'filepath' => '/assets/',
                    'filename' => 'image.bin',
                    'contentbase64' => base64_encode($secondbytes),
                ]],
            ]],
            $created['chapterids'],
            1,
            'it-book-assets-same-path'
        );

        $this->assertSame($created['chapterids'], $updated['chapterids']);
        $replacement = $fs->get_file($context->id, 'mod_book', 'chapter', $chapterid, '/assets/', 'image.bin');
        $this->assertNotFalse($replacement);
        $this->assertSame($secondbytes, $replacement->get_content());
    }


    public function test_snapshot_and_revision_bound_book_update_append(): void {
        $course = $this->create_sync_course();
        $book = create_book::execute($course->id, 1, 'Book', [
            ['sourceid' => 'old', 'title' => 'Old', 'content' => '<p>Original</p>', 'subchapter' => false],
        ], [], 1, 'test-book');
        $read = function() use ($course) {
            $snapshot = \local_magicmoodle\external\course_snapshot::execute($course->id);
            return json_decode($snapshot['snapshot'], true)['activities'][0];
        };
        $before = $read();
        $operation = ['action' => 'edit-chapter', 'cmid' => $book['cmid'], 'revision' => $before['revision'],
            'chapterid' => $book['chapterids'][0]['chapterid'], 'title' => 'Updated', 'html' => '<p>New</p>'];
        $updated = \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($operation));
        $this->assertSame($operation['chapterid'], $updated['chapterid']);
        $after = $read();
        $this->assertSame('Updated', $after['chapters'][0]['title']);
        $this->assertNotSame($before['revision'], $after['revision']);
        try {
            \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($operation));
            $this->fail('Stale revision must fail.');
        } catch (\invalid_parameter_exception $e) {
            $this->assertStringContainsString('revision', $e->getMessage());
        }
        $append = ['action' => 'append-chapter', 'cmid' => $book['cmid'], 'revision' => $after['revision'],
            'title' => 'Additional', 'html' => '<p>More</p>'];
        $result = \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($append));
        $this->assertCount(2, $read()['chapters']);
        $this->assertNotSame($updated['chapterid'], $result['chapterid']);
    }

    public function test_guarded_add_and_edit_page_never_adopts_duplicate(): void {
        $course = $this->create_sync_course();
        $add = ['action' => 'add-basic', 'cmid' => 0, 'section' => 1, 'type' => 'page',
            'name' => 'New material', 'idnumber' => 'mm-test-page', 'html' => '<p>First</p>'];
        $created = \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($add));
        $snap = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $before = $snap['activities'][0];
        $this->assertSame($created['cmid'], $before['cmid']);
        try {
            \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode([
                'action' => 'edit-basic', 'cmid' => $created['cmid'], 'revision' => $before['revision'],
            ]));
            $this->fail('Missing HTML must not clear existing content.');
        } catch (\invalid_parameter_exception $e) {
            $this->assertStringContainsString('Explicit html', $e->getMessage());
        }
        $unchanged = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertSame('<p>First</p>', $unchanged['activities'][0]['html']);
        $this->assertSame($before['revision'], $unchanged['activities'][0]['revision']);
        $updated = \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode([
            'action' => 'edit-basic', 'cmid' => $created['cmid'], 'revision' => $before['revision'], 'html' => '<p>Second</p>',
        ]));
        $this->assertSame($created['cmid'], $updated['cmid']);
        $after = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertSame('<p>Second</p>', $after['activities'][0]['html']);
        $this->assertNotSame($before['revision'], $after['activities'][0]['revision']);
        try {
            \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode([
                'action' => 'edit-basic', 'cmid' => $created['cmid'], 'revision' => $before['revision'],
                'html' => '<p>Stale overwrite</p>',
            ]));
            $this->fail('A second writer with the old revision must not overwrite the first writer.');
        } catch (\invalid_parameter_exception $e) {
            $this->assertStringContainsString('revision', $e->getMessage());
        }
        $latest = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertSame('<p>Second</p>', $latest['activities'][0]['html']);
        $this->assertSame($after['activities'][0]['revision'], $latest['activities'][0]['revision']);
        $this->expectException(\invalid_parameter_exception::class);
        \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($add));
    }
    public function test_chunk_read_pins_file_identity_and_bounds(): void {
        $course = $this->create_sync_course();
        $bytes = "binary\0example";
        $resource = create_resource::execute($course->id, 1, 'File', 'sample.bin', base64_encode($bytes));
        $hash = sha1($bytes);
        $first = \local_magicmoodle\external\read_media_chunk::execute($course->id, $resource['cmid'], 0, '/', 'sample.bin', $hash, 0, 5);
        $last = \local_magicmoodle\external\read_media_chunk::execute($course->id, $resource['cmid'], 0, '/', 'sample.bin', $hash, 5, 20);
        $this->assertSame($bytes, base64_decode($first['data']) . base64_decode($last['data']));
        $this->assertFalse($first['eof']);
        $this->assertTrue($last['eof']);
        $this->assertSame(strlen($bytes), $last['total']);
        $this->expectException(\invalid_parameter_exception::class);
        \local_magicmoodle\external\read_media_chunk::execute($course->id, $resource['cmid'], 0, '/', 'sample.bin', str_repeat('0', 40), 0, 5);
    }
    public function test_snapshot_cursor_pages_preserve_activity_identity(): void {
        $course = $this->create_sync_course();
        $first = create_resource::execute($course->id, 1, 'First', 'first.bin', base64_encode('one'));
        $second = create_resource::execute($course->id, 1, 'Second', 'second.bin', base64_encode('two'));
        $page1 = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id, 0, 1)['snapshot'], true);
        $this->assertCount(1, $page1['activities']);
        $this->assertSame((int)$first['cmid'], $page1['next_aftercmid']);
        $page2 = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id, $page1['next_aftercmid'], 1)['snapshot'], true);
        $this->assertCount(1, $page2['activities']);
        $this->assertSame((int)$second['cmid'], $page2['activities'][0]['cmid']);
        $this->assertNull($page2['next_aftercmid']);
        $this->assertSame($page1['site_sha256'], $page2['site_sha256']);
    }

    public function test_snapshot_and_edits_require_course_manageactivities(): void {
        $course = $this->create_sync_course();
        $student = $this->getDataGenerator()->create_and_enrol($course, 'student');
        $this->setUser($student);
        $context = context_course::instance($course->id);
        $this->assertFalse(has_capability('moodle/course:manageactivities', $context));
        $operation = ['action' => 'add-basic', 'section' => 1, 'type' => 'page',
            'name' => 'Forbidden', 'idnumber' => 'mm-forbidden', 'html' => '<p>Forbidden</p>'];
        foreach ([
            function() use ($course) {
                \local_magicmoodle\external\course_snapshot::execute($course->id);
            },
            function() use ($course, $operation) {
                \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode($operation));
            },
        ] as $call) {
            try {
                $call();
                $this->fail('Student must not access the authoring endpoint.');
            } catch (required_capability_exception $e) {
                $this->assertInstanceOf(required_capability_exception::class, $e);
            }
        }
        $this->setAdminUser();
        $snapshot = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertEmpty($snapshot['activities']);
    }

    public function test_editingteacher_snapshot_respects_module_capability(): void {
        global $DB;
        $course = $this->create_sync_course();
        $teacher = $this->getDataGenerator()->create_and_enrol($course, 'editingteacher');
        $created = \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode([
            'action' => 'add-basic', 'section' => 1, 'type' => 'page',
            'name' => 'Protected page', 'idnumber' => 'mm-role-test', 'html' => '<p>Protected</p>',
        ]));
        $this->setUser($teacher);
        $context = context_course::instance($course->id);
        $modulecontext = context_module::instance($created['cmid']);
        $this->assertTrue(has_capability('moodle/course:manageactivities', $context));
        $snapshot = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertSame($created['cmid'], $snapshot['activities'][0]['cmid']);
        $this->setAdminUser();
        $roleid = $DB->get_field('role', 'id', ['shortname' => 'editingteacher'], MUST_EXIST);
        assign_capability('moodle/course:manageactivities', CAP_PROHIBIT, $roleid, $modulecontext->id, true);
        $this->setUser($teacher);
        $this->assertTrue(has_capability('moodle/course:manageactivities', $context));
        $this->assertFalse(has_capability('moodle/course:manageactivities', $modulecontext));
        $this->expectException(required_capability_exception::class);
        \local_magicmoodle\external\course_snapshot::execute($course->id);
    }

    public function test_native_gift_attempts_grade_zero_half_full_and_numeric_range(): void {
        global $DB;
        $course = $this->create_sync_course();
        $gift = "::single:: Choose one. {=Correct ~Wrong}\n\n"
            . "::multi:: Choose two. {~%50%Alpha ~%50%Beta ~%-50%Gamma}\n\n"
            . "::range:: Choose a number. {#12..20}";
        $created = create_quiz::execute(
            $course->id, 1, 'Native GIFT scoring', '<p>Scoring fixture</p>', $gift, 0, 3, 100, 0,
            false, 1, false, 'grade', 3, '', ['name'], 'it-native-gift-scoring'
        );
        $this->assertSame(3, $created['questioncount']);
        $quizgenerator = $this->getDataGenerator()->get_plugin_generator('mod_quiz');
        $cases = [
            [[1 => 'Wrong', 2 => 'Gamma', 3 => '21'], [0.0, 0.0, 0.0]],
            [[1 => 'Correct', 2 => 'Alpha', 3 => '12'], [1.0, 0.5, 1.0]],
            [[1 => 'Correct', 2 => 'Alpha; Beta', 3 => '20'], [1.0, 1.0, 1.0]],
            [[1 => 'Wrong', 2 => 'Beta', 3 => '11'], [0.0, 0.5, 0.0]],
            [[1 => 'Correct', 2 => 'Alpha; Gamma', 3 => '16'], [1.0, 0.0, 1.0]],
            [[1 => 'Correct', 2 => 'Alpha; Beta; Gamma', 3 => '15'], [1.0, 0.5, 1.0]],
        ];
        foreach ($cases as [$responses, $expected]) {
            $this->setAdminUser();
            $student = $this->getDataGenerator()->create_and_enrol($course, 'student');
            $this->setUser($student);
            $attempt = $quizgenerator->create_attempt($created['instanceid'], $student->id);
            $quizgenerator->submit_responses($attempt->id, $responses, false, true);
            $finished = $DB->get_record('quiz_attempts', ['id' => $attempt->id], '*', MUST_EXIST);
            $this->assertSame(quiz_attempt::FINISHED, $finished->state);
            $this->assertSame(0, (int)$finished->preview);
            $attemptobj = quiz_attempt::create($attempt->id);
            foreach ($expected as $i => $fraction) {
                $this->assertEqualsWithDelta($fraction,
                    (float)$attemptobj->get_question_attempt($i + 1)->get_fraction(), 0.00001);
            }
            $this->assertEqualsWithDelta(array_sum($expected), (float)$finished->sumgrades, 0.00001);
            $grade = $DB->get_field('quiz_grades', 'grade',
                ['quiz' => $created['instanceid'], 'userid' => $student->id], MUST_EXIST);
            $this->assertEqualsWithDelta(100 * array_sum($expected) / 3, (float)$grade, 0.0001);
        }
    }

    public function test_book_reordering_preserves_mapped_chapter_ids(): void {
        global $DB;
        $course = $this->create_sync_course();
        $chapters = [
            ['sourceid' => 'stable-a', 'title' => 'A', 'content' => '<p>A</p>', 'subchapter' => false],
            ['sourceid' => 'stable-b', 'title' => 'B', 'content' => '<p>B</p>', 'subchapter' => false],
        ];
        $first = create_book::execute($course->id, 1, 'Book', $chapters, [], 1, 'it-reorder-book');
        $chapters[0]['title'] = 'Renamed A';
        $second = create_book::execute($course->id, 1, 'Renamed book', array_reverse($chapters),
            $first['chapterids'], 1, 'it-reorder-book');
        $this->assertSame($first['cmid'], $second['cmid']);
        $this->assertSame($first['instanceid'], $second['instanceid']);
        $old = array_column($first['chapterids'], 'chapterid', 'sourceid');
        $new = array_column($second['chapterids'], 'chapterid', 'sourceid');
        ksort($old);
        ksort($new);
        $this->assertSame($old, $new);
        $this->assertSame(2, $DB->count_records('book_chapters', ['bookid' => $first['instanceid']]));
        $this->assertEquals(1, $DB->get_field('book_chapters', 'pagenum', ['id' => $old['stable-b']]));
        $this->assertEquals(2, $DB->get_field('book_chapters', 'pagenum', ['id' => $old['stable-a']]));
    }

    public function test_legacy_page_idnumber_migration_and_ambiguous_match(): void {
        global $DB;
        $course = $this->create_sync_course();
        $api = \local_magicmoodle\external\create_activity::class;
        $first = $api::execute($course->id, 1, 'page', 'Legacy page', '<p>Legacy</p>');
        $migrated = $api::execute($course->id, 1, 'page', 'Legacy page', '<p>Migrated</p>', '', 'mm-migrated');
        $this->assertSame($first['cmid'], $migrated['cmid']);
        $this->assertSame($first['instanceid'], $migrated['instanceid']);
        $this->assertSame('mm-migrated', $DB->get_field('course_modules', 'idnumber', ['id' => $first['cmid']]));
        $renamed = $api::execute($course->id, 1, 'page', 'Renamed page', '<p>Renamed</p>', '', 'mm-migrated');
        $this->assertSame($first['cmid'], $renamed['cmid']);
        $this->getDataGenerator()->create_module('page', [
            'course' => $course->id, 'section' => 1, 'name' => 'Renamed page',
            'content' => '<p>Other page</p>', 'contentformat' => FORMAT_HTML,
        ]);
        rebuild_course_cache($course->id, true);
        try {
            $api::execute($course->id, 1, 'page', 'Renamed page', '<p>Must not overwrite</p>', '', 'mm-migrated');
            $this->fail('Ambiguous legacy name must not select an arbitrary activity.');
        } catch (\invalid_parameter_exception $e) {
            $this->assertStringContainsString('Ambiguous activity identity', $e->getMessage());
        }
        $this->assertSame('<p>Renamed</p>', $DB->get_field('page', 'content', ['id' => $first['instanceid']]));
        $this->assertSame(2, $DB->count_records('page', ['course' => $course->id]));
    }

    public function test_restricted_teacher_cannot_edit_protected_page(): void {
        global $DB;
        $course = $this->create_sync_course();
        $teacher = $this->getDataGenerator()->create_and_enrol($course, 'editingteacher');
        $api = \local_magicmoodle\external\edit_course_content::class;
        $created = $api::execute($course->id, json_encode([
            'action' => 'add-basic', 'section' => 1, 'type' => 'page',
            'name' => 'Protected', 'idnumber' => 'mm-protected-edit', 'html' => '<p>Original</p>',
        ]));
        $snapshot = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $before = $snapshot['activities'][0];
        $roleid = $DB->get_field('role', 'id', ['shortname' => 'editingteacher'], MUST_EXIST);
        $modulecontext = context_module::instance($created['cmid']);
        assign_capability('moodle/course:manageactivities', CAP_PROHIBIT, $roleid, $modulecontext->id, true);
        $this->setUser($teacher);
        $this->assertTrue(has_capability('moodle/course:manageactivities', context_course::instance($course->id)));
        $this->assertFalse(has_capability('moodle/course:manageactivities', $modulecontext));
        try {
            $api::execute($course->id, json_encode([
                'action' => 'edit-basic', 'cmid' => $created['cmid'],
                'revision' => $before['revision'], 'html' => '<p>Forbidden</p>',
            ]));
            $this->fail('Module-level prohibition must block writes.');
        } catch (required_capability_exception $e) {
            $this->assertInstanceOf(required_capability_exception::class, $e);
        }
        $this->setAdminUser();
        $after = json_decode(\local_magicmoodle\external\course_snapshot::execute($course->id)['snapshot'], true);
        $this->assertSame($before, $after['activities'][0]);
    }

    public function test_teacher_cannot_add_page_without_addinstance_capability(): void {
        global $DB;
        $course = $this->create_sync_course();
        $teacher = $this->getDataGenerator()->create_and_enrol($course, 'editingteacher');
        $context = context_course::instance($course->id);
        $roleid = $DB->get_field('role', 'id', ['shortname' => 'editingteacher'], MUST_EXIST);
        assign_capability('mod/page:addinstance', CAP_PROHIBIT, $roleid, $context->id, true);
        $this->setUser($teacher);
        $this->assertTrue(has_capability('moodle/course:manageactivities', $context));
        $this->assertFalse(has_capability('mod/page:addinstance', $context));
        try {
            \local_magicmoodle\external\edit_course_content::execute($course->id, json_encode([
                'action' => 'add-basic', 'section' => 1, 'type' => 'page',
                'name' => 'Forbidden', 'idnumber' => 'mm-prohibited-add', 'html' => '<p>Forbidden</p>',
            ]));
            $this->fail('Missing addinstance capability must block creation.');
        } catch (required_capability_exception $e) {
            $this->assertInstanceOf(required_capability_exception::class, $e);
        }
        $this->setAdminUser();
        $this->assertSame(0, $DB->count_records('page', ['course' => $course->id]));
    }

    public function test_legacy_basic_api_respects_module_and_creation_capabilities(): void {
        global $DB;
        $course = $this->create_sync_course();
        $api = \local_magicmoodle\external\create_activity::class;
        $created = $api::execute($course->id, 1, 'page', 'Protected legacy', '<p>Original</p>');
        $teacher = $this->getDataGenerator()->create_and_enrol($course, 'editingteacher');
        $roleid = $DB->get_field('role', 'id', ['shortname' => 'editingteacher'], MUST_EXIST);
        assign_capability('moodle/course:manageactivities', CAP_PROHIBIT, $roleid,
            context_module::instance($created['cmid'])->id, true);
        assign_capability('mod/page:addinstance', CAP_PROHIBIT, $roleid,
            context_course::instance($course->id)->id, true);
        $this->setUser($teacher);
        foreach (['Protected legacy', 'Forbidden new page'] as $name) {
            try {
                $api::execute($course->id, 1, 'page', $name, '<p>Forbidden</p>');
                $this->fail('Legacy endpoint must enforce the same capabilities.');
            } catch (required_capability_exception $e) {
                $this->assertInstanceOf(required_capability_exception::class, $e);
            }
        }
        $this->setAdminUser();
        $this->assertSame(1, $DB->count_records('page', ['course' => $course->id]));
        $this->assertSame('<p>Original</p>', $DB->get_field('page', 'content', ['id' => $created['instanceid']]));
    }
}
