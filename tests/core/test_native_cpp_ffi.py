import os
from pathlib import Path

import pytest

from magic_moodle.native_cpp_ffi import CppFFIScan
from magic_moodle.native_scan_experiment import compare, python_scan


def test_missing_library(tmp_path):
    with pytest.raises(FileNotFoundError):
        CppFFIScan(tmp_path / "missing.so")


def test_invalid_asm_flag(tmp_path):
    with pytest.raises(TypeError):
        CppFFIScan(tmp_path / "missing.so", asm=1)


def test_real_ffi():
    library = os.environ.get("MM_CPP_FFI")
    if not library:
        pytest.skip("Explicit native library not provided.")
    cpp = CppFFIScan(Path(library))
    asm = CppFFIScan(Path(library), asm=True)
    assert compare({"cpp_ffi": cpp, "asm_ffi": asm}) >= 100
    assert cpp(b"x\0\n") == python_scan(b"x\0\n")
    with pytest.raises(TypeError):
        cpp("not bytes")
