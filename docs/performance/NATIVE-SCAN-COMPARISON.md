# MM-0.2.3 / 0.2.4 — cross-language scan-v1 experiment

Run the native-cross-language workflow. The Python bytes reference,
Rust, C++ and optional SysV assembler path implement the same UTF-8
validation, byte count and LF count contract. 131 deterministic fixtures
include Unicode, invalid byte sequences, empty input and the size limit.
Measurements use three warmups and thirty rotations at 1 KiB, 1 MiB and
8 MiB. Native times include process startup, pipe transfer and JSON
decoding, not just kernel time. This is relevant to a potential CLI
adapter, not an FFI-only timing or complete GIFT parser. RSS, full course
pipeline, FFI, and architecture portability remain required separately.
No automatic fallback or production backend is installed or selected.
