# Read and update existing Moodle courses

Read with standard core_course_get_contents if available (inventory only), or with new companion service local_magicmoodle_course_snapshot (raw HTML, section and activity IDs, Book chapters, attachment metadata, quiz slot count; no participant data, not a full download). Server version 0.1.18 is required for new functions; install/authorize only with separate administrator approval. No server deployment by this repository change.

```bash
python -m magic_moodle.remote_courses read 123 /private/new/snapshot.json
python -m magic_moodle.remote_courses edit /private/new/snapshot.json /private/operation.json --markdown /private/edited.md --backup /private/full --result /private/new/plan.json
# After human review and full backup, repeat with --apply and a new result path.
```

Examples: edit-chapter with cmid, revision from snapshot, chapterid, title, html; append-chapter with cmid, revision, title, html; edit-basic with cmid, revision and html (or externalurl for URL); add-basic with section, type page/label/url, name, unique mm- idnumber, html or externalurl. One explicit operation at a time. Existing chapter IDs and embedded files are preserved; append is guarded by Book revision. Page/Label with attached files are not editable by this endpoint. Quiz question/attempt history, Resource bytes, activity moves/deletions and full file downloads are out of scope. New files can be uploaded by existing Resource adapter only under its separate manifest and authorization workflow. Native Moodle editor concurrency is not covered by the plugin lock; use a maintenance window, read again, and do not retry after an unknown write outcome. Full backup must be for the same site/course, without users. No automatic apply or production writes in CI.

The CLI reserves a private `.pending` journal before a write, and removes it only after saving the verified readback result. If it remains, reconcile the original operation with the server manually; do not bypass by changing the result path. The client now checks exact returned HTML or URL for supported edits, in addition to the revision. Moodle sanitization may change the HTML; a mismatch requires manual reconciliation, not automatic retry.

Snapshots use bounded cursor pages; one activity exceeding the page byte limit still requires a separate export. Pages do not constitute a transaction; use a maintenance window. Compare two snapshots offline with `python -m magic_moodle.snapshot_diff old.json new.json diff.json`. `media_inventory` lists attachment metadata and verifies explicitly selected local files; it does not download or upload them.

## Download an explicitly selected attachment (companion 0.1.19)

```bash
python -m magic_moodle.media_transfer /private/snapshot.json /private/file.bin --cmid 42 --filename file.bin
# If interrupted, repeat the same command with --resume.
```
For a Book use `--chapterid` and `--filepath` from the snapshot. Only Page, Label, Book and Resource learning attachments are exposed. A verified full SHA-1 and local SHA-256 are reported; partial transfers stay private. No upload or server write occurs. Stale lock or digest mismatch requires manual review; do not delete the journal blindly. Remote/external repository files are not supported.

Offline deduplicated cache plan: `python -m magic_moodle.media_plan snapshot.json /private/cache /private/plan.json`. Each unique content hash is verified locally or marked missing/conflicting, with all source references. It does not automatically download or delete files.

Edits require an explicit `html` string (or `externalurl` for URL activities). Missing content is rejected before the write; intentionally empty HTML must be supplied as an empty string.


Client recovery hardening (0.2.1 candidate): snapshot pages must contain
strictly increasing integer activity IDs and fit the requested page size.
Dry-run checks explicit new activity identities, conflicting IDs and Book
chapter actions against the snapshot; Moodle still enforces the final
authorization and transactional checks. A successful edit requires the
same server identity before and after the write, the expected activity
type and a valid readback revision for existing activities. Result files
are published exclusively: if another process creates the destination,
the existing file is preserved and an applied edit retains its pending
journal for manual reconciliation. These checks do not replace a real
Moodle integration test or authorize production writes.
