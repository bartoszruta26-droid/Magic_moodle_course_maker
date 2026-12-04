# Native course backup: full and compact

Run on the authorized Moodle server with the proper OS account and a private destination outside the web root and Git. No credentials in Git/chat. Both profiles exclude user data. A full backup retains all course content Moodle supports; it is not a site/database backup. Compact omits entire standalone Resource activities containing media larger than 50 MiB by default; records CM ID, file names, sizes and hashes. Large embedded Book/Page, H5P, folder or course-context media blocks compact rather than silently deleting or editing original material. A separate derivative course/media strategy is required in that case.

```bash
MOODLE_ROOT=/path/to/moodle php scripts/moodle/course_backup.php --courseid=123 --destination=/private/new/full --profile=full
MOODLE_ROOT=/path/to/moodle php scripts/moodle/course_backup.php --courseid=123 --destination=/private/new/compact --profile=compact --threshold-bytes=52428800
python -m magic_moodle.backup_inspect /private/new/compact
```

IDs/paths are examples. A native archive and SHA-256 manifest are created; inspect before use. Native metadata and file list are checked without extraction. A compact archive is intentionally incomplete and needs excluded original resources separately for full recovery. Restore verification remains separate. GitHub CI uses only disposable synthetic courses. No REST function for native backup is assumed, and no server addon installation is requested.

Compact manifest records the section number and every file in an omitted Resource content area, including smaller companion files. This is a recovery inventory, not an automatic restore of the omitted activity or its settings.
