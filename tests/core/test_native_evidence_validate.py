import hashlib

import pytest

from magic_moodle.native_evidence_validate import SIZES, validate, read_report
from magic_moodle.native_scan_experiment import python_scan, fixtures, stats
from magic_moodle.native_scan_rss import BACKENDS, fixture

SHA = "a" * 40


def reports():
    hashes = dict(rust="b"*64, cpp="c"*64, rust_library="d"*64, cpp_library="e"*64)
    timing = dict(source_sha=SHA, decision="measurement_only_no_native_backend_activation",
                  scope="UTF8_and_LF_scan_CLI_includes_startup_FFI_excludes_library_load",
                  binary_sha256=hashes, rust_library_sha256=hashes["rust_library"],
                  cpp_library_sha256=hashes["cpp_library"], semantic_cases_passed=len(fixtures()), reports=[])
    rss = dict(source_sha=SHA, authorization="none",
               scope="isolated_linux_worker_and_cli_child_peak_rss_not_simultaneous",
               binary_sha256=dict(rust=hashes["rust"], cpp=hashes["cpp"], cpp_asm=hashes["cpp"],
                                  rust_ffi=hashes["rust_library"], cpp_ffi=hashes["cpp_library"],
                                  asm_ffi=hashes["cpp_library"]), rows=[])
    for size in SIZES:
        data = fixture(size)
        row = dict(input_bytes=size, input_sha256=hashlib.sha256(data).hexdigest(), result=python_scan(data)[1])
        timing["reports"].append(dict(row, warmups=3, paired_repetitions=30,
                                      timings={key: stats(list(range(1,31))) for key in BACKENDS}))
        for key in BACKENDS:
            rss["rows"].append(dict(row, backend=key, worker_peak_rss_bytes=4096,
                                    child_peak_rss_bytes=4096 if key in {"rust","cpp","cpp_asm"} else 0))
    return timing, rss


def test_complete_evidence():
    assert validate(*reports(), SHA) == dict(source_sha=SHA, timing_samples=630,
                                             rss_observations=21, decision="measurement_only")


@pytest.mark.parametrize("defect", ["sha", "binary", "samples", "median", "missing", "duplicate",
                                   "rss", "fixture", "authorization", "boolean"])
def test_invalid_evidence(defect):
    timing, rss = reports()
    if defect == "sha":
        rss["source_sha"] = "b" * 40
    elif defect == "binary":
        rss["binary_sha256"]["cpp"] = "f" * 64
    elif defect == "samples":
        timing["reports"][0]["timings"]["python"]["samples_ns"].pop()
    elif defect == "median":
        timing["reports"][0]["timings"]["python"]["median_ns"] = 100
    elif defect == "missing":
        timing["reports"][0]["timings"].pop("asm_ffi")
    elif defect == "duplicate":
        rss["rows"][1] = rss["rows"][0]
    elif defect == "rss":
        rss["rows"][0]["child_peak_rss_bytes"] = 4096
    elif defect == "fixture":
        timing["reports"][0]["input_sha256"] = "f" * 64
    elif defect == "authorization":
        rss["authorization"] = "production"
    elif defect == "boolean":
        timing["reports"][0]["timings"]["python"]["samples_ns"][0] = True
    with pytest.raises(ValueError):
        validate(timing, rss, SHA)


def test_duplicate_report_keys(tmp_path):
    path = tmp_path / "report.json"
    path.write_text('{"x":1,"x":2}', encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate"):
        read_report(path)
