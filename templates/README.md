# Template contract

The JSON schemas describe minimal local structure, not the full Moodle server contract. The two GIFT templates are rendered through `magic_moodle.gift_templates.render_question` with strict variables, rejection of reserved syntax and validation. The three XML question fragments are examples; canonical export remains `magic_moodle.moodle_xml`, which uses ElementTree. Page, Quiz and Section preview XML is diagnostic only; it is not an MBZ module. The course-backup template intentionally fails in a strict environment. Use the native backup controller, never fabricate a backup from XML. Do not equate template coverage with verified restore.

Run `python -m pytest -q` and the Moodle integration workflow before deployment.
