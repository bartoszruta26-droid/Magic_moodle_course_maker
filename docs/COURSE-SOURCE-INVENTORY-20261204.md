# MM-0.3.0-1.1 — active course source inventory, 2026-12-04

Observed full commit IDs and course.md blob IDs, not inferred from main.
Nine course outlines were read. Four directory-structured courses are
not comparable to flat numbered Markdown. File presence is not
editorial/clinical completeness, review or import acceptance.

| Course directory | Observed ref / exact commit | course.md blob | Numbered files in root |
|---|---|---|---:|
| 01-prawda-i-natura | 8ed6c8a6fdd2678d8840d2287fc1f284d6197d6e | af7c7cd29346efcc8de0859557fce9e93a4a31f1 | n/a structured |
| 02-wiara-i-rozum | 8ed6c8a6fdd2678d8840d2287fc1f284d6197d6e | f309865b71e8ffce3e7ee6c26ebe1a50ddc873fd | n/a structured |
| 03-kurs-masazysta-med10 | 8ed6c8a6fdd2678d8840d2287fc1f284d6197d6e | 485392a8837e1481485dd3f362445596fbacbc46 | n/a structured |
| 03-kwalifikacyjny-kurs-zawodowy-naturopaty | 8ed6c8a6fdd2678d8840d2287fc1f284d6197d6e | 9d3e344e4c9374b02ca6cc3eb5cc6efd46a47056 | n/a structured |
| 04-badanie-endokrynologiczne | autopilot/badanie-endokrynologiczne / f2081deabff1892e43f33029c5ae96697ca7f049 | 81ed94cf8a41c711319ee114a09fced3563d3e0a | 80 |
| 05-badanie-neurologiczne | autopilot/neuro-modul-16 / ab616d830944c2a8056fe80e5182320239553a7c | 33eb7cb5e800eab093757758b5ad84c0bc3a5d95 | 155 |
| 06-badanie-pulmonologiczne | autopilot/badanie-pulmonologiczne / 2fbfb9348442e9ac317a0cabb27da890806db87b | f537b87548c69e402319b5c850fce5c80d3a3d88 | 19 |
| 07-czteroletni-kurs-naturopaty | autopilot/naturopatia-4-letni / ed8705099b2220ef170dfdc7955c1efaabc230bf | 539c665dc66bf88f8b700fc73ead3a172fc0d22f | 16 |
| kurs-katechetyczny | katecheza-0111-0201-20261201 / 019ec852a3d45cbc268b603a85f23455cae3ca48 | 8572613b1eed2203a9a183dd54cc790561603935 | 24 |

## Explicit numbered topic mapping from observed headings and root listing

| Course | Declared | Present | Missing |
|---|---:|---:|---:|
| Endocrinology | 156 | 80 | 76 |
| Neurology | 155 | 155 | 0 |
| Pulmonology | 120 | 19 | 101 |
| Four-year naturopathy, detailed module 1 | 20 | 16 | 4 |
| Catechesis (including chapter introductions) | 1500 | 24 | 1476 |

No duplicate numbered file identities, empty numbered source files or
orphan numbered source identities were found in the five observed flat
listings. Endocrinology next missing 8.3; pulmonology 3.2;
naturopathy 1.17–1.20, catalogue modules 2–120 have no detailed outline
in the checked course.md. Catechesis next missing 2.8. Neurology needs
content/quiz/media review rather than assuming acceptance from filenames.
Counts concern exact snapshots, not a claim that no other branch has
additional work. For structured courses run course_layout/audit_layout;
do not infer 0% completion from absent flat filenames.

The new read-only course_source_inventory helper reuses parse_outline
and reports missing/empty/orphan/duplicate IDs on each checked-out branch.
Run `python -m magic_moodle.course_source_inventory courses --output build/course-inventory.json`.
It verifies an optional source SHA against checkout and does not change
course content, checkpoint or schedules. Editorial standards and quality
assessment remain separate task MM-0.3.0-1.2.
