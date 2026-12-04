# MM-0.6.0-1.1 — media manifest v1

The JSON schema and Python validator describe stable media ID, topic,
source SHA, provider, relative path, declared MIME, size, content hash,
license, rights observation, review evidence, alternative text and
transcript/captions. Metadata verification is independent of generation.
`verify_manifest(root, manifest)` additionally streams bytes through
SHA-256 and rejects path traversal, symlinks, duplicate IDs and path
collisions. No provider calls, network transfer, installation or Moodle
writes occur. Declared MIME and caller-provided rights/review evidence
are not independently authenticated. A validated file is not automatic
publication approval. Format decoding and external rights review are
separate gates. The implementation is an independent ready task; version
0.6.0 is not released.
