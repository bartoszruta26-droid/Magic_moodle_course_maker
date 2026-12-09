import os
import subprocess
import sys

import pytest

from magic_moodle.native_process import run_bounded


@pytest.mark.skipif(os.name != "posix", reason="POSIX bounded transport")
@pytest.mark.parametrize("stream", ["stdout", "stderr"])
@pytest.mark.parametrize("limit", [1024, 4096])
def test_excess_output_is_rejected_during_capture(stream, limit):
    script = "import sys; sys." + stream + ".buffer.write(b'x' * 1000000)"
    with pytest.raises(ValueError, match="output limit"):
        run_bounded([sys.executable, "-c", script], timeout=5, limit=limit)


def test_valid_output_and_input():
    script = ("import sys; data = sys.stdin.buffer.read(); "
              "sys.stdout.buffer.write(str(len(data)).encode()); "
              "sys.stderr.buffer.write(b'x' * 1024)")
    result = run_bounded([sys.executable, "-c", script], input=b"x" * 1048576,
                         timeout=5, limit=1024)
    assert result.returncode == 0
    assert result.stdout == b"1048576"
    assert result.stderr == b"x" * 1024


def test_timeout():
    with pytest.raises(subprocess.TimeoutExpired):
        run_bounded([sys.executable, "-c", "import time; time.sleep(10)"], timeout=0.2)


def test_check_exit_code():
    with pytest.raises(subprocess.CalledProcessError) as error:
        run_bounded([sys.executable, "-c", "raise SystemExit(4)"], check=True, timeout=5)
    assert error.value.returncode == 4


@pytest.mark.parametrize("limit", [0, -1, True, 65537])
def test_invalid_limit(limit):
    with pytest.raises(ValueError, match="Invalid native output limit"):
        run_bounded([], limit=limit)
