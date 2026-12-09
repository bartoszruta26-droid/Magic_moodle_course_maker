# MM-0.2.3-1.1 — experimental Rust kernel workspace

The dependency-free workspace pins Rust 1.85.1 and Cargo.lock. It is an
experimental preparation of the ABI boundary, not a production backend
or completed milestone. Run `cargo test --locked` in native/rust.

CLI contract scan-v1: read at most 16 MiB of UTF-8 bytes from stdin;
return JSON with abi=1, byte count and LF count. Error codes: 2 invalid
argument, 3 I/O, 4 size limit, 5 invalid UTF-8. It does not interpret GIFT
questions, alter parsing or replace Course IR. No unsafe Rust and no FFI
pointer ownership. The Python production path remains unchanged.
A real paired comparison and roadmap acceptance gate are required before
selecting it. Only x86_64 Linux is tested by this workflow.
