# Script audit — 2026-12-04

Scope: existing feature branch, offline Python/Bash/PHP tools; no production Moodle writes.

- REST: reject authentication-envelope overrides and ambiguous course identity; validate function inventory.
- Legacy page conversion: preserve original bytes and retain source pages where identity or content differs. Register book-01 even if the previous activity list becomes empty.
- Scaffold: handle empty course list, leading-zero directory numbers, exhausted two-digit range, invalid slug and occupied destination.
- GIFT: reject invalid boolean and hash-numeric syntax; preserve numeric feedback.
- Replaced three zero-byte compatibility entry points with calls into the tested Python core. XML-to-MBZ stub now explicitly fails because XML question bank is not a native course backup.
- Remaining empty files at initial audit: scripts/config.sh; converters/md_to_html.php, yaml_to_gift.php, yaml_to_moodle_xml.php; importers/import_course.php, moodle_api_client.php; utilities/link_checker.sh, slugify.sh; validators/validate_accessibility.sh, validate_ethics.sh, validate_links.sh, validate_media.sh, validate_yaml.sh. Do not use them as implemented features or successful checks. No automated claims of ethical/accessibility compliance.
- Pending: full legacy converter audit with course-scale fixtures, native grading attempts and REST interrupted-write reconciliation. The earlier native MBZ round trip succeeded on commit 91d01f916a25097880ede5dd171416e76e370924; see run 47348921244. Do not extrapolate to production.

## Follow-up
`source scripts/config.sh` sets local paths and nonsecret defaults. `php scripts/importers/import_course.php SOURCE DESTINATION` delegates to offline `import-md-course`; it does not publish. `php scripts/importers/moodle_api_client.php` is a read-only capability probe using private environment credentials. Accessibility and media checks are heuristics, ethics returns a manual-review checklist, not a pass. YAML conversions accept explicitly supported question types; direct XML handles text outside the conservative GIFT subset. No production service was contacted.

## Build and compatibility tools
All previously empty files under scripts now have implementations or explicit scoped entry points. `make builders` builds three POSIX launchers: course draft, quiz XML, and authorized native Moodle backup. The launchers delegate to the canonical engine and do not implement another archive format. Verify CI, especially the native backup round-trip, before release. Repository plugin package 0.2.0 is a release candidate; updating the hosted plugin is a separate step.
