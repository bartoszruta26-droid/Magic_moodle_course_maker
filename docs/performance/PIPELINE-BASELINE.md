# Offline draft pipeline baseline — MM-0.2.2-1.1 / 1.3

Measure the real offline prepare_draft path, including Markdown import,
GIFT parsing and validation, Course IR, resource copy, XML export and the
publish-plan JSON. The fixture has one Book, one Resource and one Quiz;
10, 100 and 250 questions respect the existing pilot limit. Each worker
records first call, three warmups, 30 measured repetitions, wall/CPU time,
peak RSS and verified repeatable artifact hashes. No network or Moodle
writes occur; no MBZ is generated. Filesystem cold cache is uncontrolled.
This is a baseline for later paired native comparisons, not a native
GO/NO-GO result or production end-to-end throughput claim.
