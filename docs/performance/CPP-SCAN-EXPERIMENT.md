# MM-0.2.4 — isolated C++/ASM experiment

C++17 implements the same bounded scan-v1 UTF-8/byte/LF contract as the
Rust experiment. Optional Linux x86-64 SysV assembly counts LF bytes only,
after C++ has validated the input. It is not a full parser, does not require
AVX2 and is disabled by default. Other platforms use scalar C++ or receive
an explicit unavailable status for a forced ASM request.

Run CMake and CTest with MM_ENABLE_ASM OFF or ON on a supported runner.
CI tests scalar, assembler parity and sanitized scalar code. This is a
candidate experiment; it does not satisfy the full pipeline performance
gate, authorize a native backend, or claim ASM is faster.
