<?php
// A question-bank XML is not a native course backup.
fwrite(STDERR, "Unsupported: Moodle XML is not a course MBZ. Use native Moodle backup/restore.\n");
exit(2);
