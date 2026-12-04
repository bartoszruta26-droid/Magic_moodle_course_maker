# MM-0.4.0-1.2/1.3 — offline H5P candidate validation

`magic_moodle.h5p_package.inspect(path)` checks an actual local .h5p ZIP.
It verifies bounded archive/member sizes, path safety, duplicate and case
collisions, regular file types, CRC/streamed lengths, strict UTF-8 JSON,
mainLibrary and declared dependency versions. Bundled library.json
metadata are distinguished from dependencies that must be resolved on
the target. No extraction, JavaScript execution, installation, upload or
Moodle write occurs. A package passing this preliminary contract is not
necessarily playable. Transitive semantics, supported libraries, licenses,
content-specific validation and real Moodle runtime acceptance remain open.
This candidate can be reviewed while previous milestone gates remain open;
it is not a release or activation of H5P support.
