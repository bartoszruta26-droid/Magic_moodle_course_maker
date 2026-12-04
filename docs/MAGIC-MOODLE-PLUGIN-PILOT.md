# Magic Moodle Course Maker Plugin: pilot and release gates

The private ChatGPT plugin is an orchestration skill package, not an MCP server. Its versioned source is in `plugins/magic-moodle-course-maker-plugin/`. Execution is supplied by the existing Python core, authorized GitHub integration and a suitable local/remote executor. No Moodle secrets belong in Git or chat.

## Offline preparation

From a verified checkout of the implementation branch, use a fresh destination outside the source:

```bash
python -m magic_moodle.draft_pipeline /path/to/source/course.md /path/to/new-output \
  --short-name MM-PILOT-001 --category-id 2 \
  --source-sha FULL_40_CHARACTER_SOURCE_SHA \
  --gift /path/to/approved/questions.gift --resource /path/to/fixture.txt
```

Category 2 is an example, not a verified target. Source SHA is an explicit provenance label; independently check the source checkout and file digests. The process never calls Moodle. Inspect the hidden course, import report, warnings, course JSON, question XML and plan before authorization. A blocked report is not ready to deploy. JSON and question XML are not MBZ. The importer currently recognizes only its documented heading pattern, not the naturopathy and catechesis outlines.

## Route selection

- MBZ: use Moodle's native backup/restore on an isolated compatible environment. PR #117 confirms Page with one attached file, not a full course. PR #101's hand-built archive is not a validated Moodle backup. Extend the round-trip to Book + Resource + Quiz first.
- Browser: use the Moodle Restore workflow, not an import into an existing course. Human handles authentication, CAPTCHA and 2FA. Inspect archive hash, target test category, unique shortname, no user data, and hidden visibility before final confirmation. After restore independently read the new course ID and check content and visibility. Do not retry a final click until outcome is known.
- REST: discover the actual account's functions using core_webservice_get_site_info before writes. The standard upload endpoint only stages a file; it does not restore a course. The repo's Book, Resource and Quiz adapters require the existing local_magicmoodle service. Do not install it or expand permissions as a fallback. The older Aria plugin forbids assuming nonstandard functions. If unavailable, choose MBZ/browser.

## Acceptance checklist for one synthetic hidden course

- New isolated category, unique shortname MM-PILOT-001 and one newly created course ID, visible=0; verify as teacher and confirm ordinary student cannot access.
- Book: two chapters, exact sentinel text, formatted table, explicit HTTPS link, image with alt text, diagram rendered as static SVG/PNG fallback. Compare expected text and linked file digests.
- Resource: fixture.txt containing known bytes; verify download SHA-256, filename and MIME type.
- Quiz: two named questions with explicit approved GIFT, two question slots; max grade 10, pass grade 6, two attempts, expected correct/incorrect and partial-credit grades checked against Moodle.
- Restore/export: inspect actual Moodle backup structure and perform restore into a NEW hidden course in an isolated environment; do not overwrite existing course. Check logs and artifact hashes.
- Retry after successful response: same course ID and activity IDs, no new quiz slots, questions, chapters or files. Simulate server success followed by response loss before local manifest write; either recover by authoritative readback or stop and reconcile manually. Do not blindly retry without mapping.
- Keep course hidden, no real learners or grades, no production deployment, merge or publication without separate approval.

## Known open work

Parser adapters for naturopathy and catechesis; authoritative stable source IDs; safe media rendering and link resolution; native MBZ builder; browser state machine; secure REST connection; server-side reconciliation after lost response; complete pilot on matching Moodle version. The current pipeline prepares only and requires a separate authorized deployment. 

## Scoped course preparation

The importer now recognizes medical headings, catechesis chapter/subchapter headings, and the naturopathy module catalogue with detailed topic lists. Undeveloped naturopathy modules are reported as missing outlines, not completed content. Use repeated `--module N` to select a distinct part, with a unique shortname; the report records selected and omitted modules. The complete outline remains in `course.md`, separately from the compact Moodle description. The REST planner supports at most 52 teaching modules per draft. A partial scope is not a full-course release.

## Isolated full MBZ integration gate

The feature branch runs a Moodle 4.1 native backup/restore test for a hidden synthetic course using the existing companion adapters **only inside disposable CI**. The fixture checks two Book chapters, embedded file bytes, a separate Resource, two Quiz slots and grade metadata; it repeats creation with returned mappings before backup to test identity preservation. It does not test a browser session, a student attempt, or any production Moodle. Treat the gate as unverified until a successful CI log on the exact commit records `MBZ_ROUNDTRIP_VERIFIED`.
