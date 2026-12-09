"""Bounded subprocess capture for explicitly selected native executables.

POSIX uses a temporary input file and drains both pipes with selectors.
Windows retains the legacy capture implementation with post-read validation.
This is resource control, not a sandbox for untrusted binaries.
"""
from __future__ import annotations

import os
import selectors
import signal
import subprocess
import tempfile
import time


def run_bounded(args, *, input=b"", timeout=30, limit=1024, check=False):
    if type(limit) is not int or not 1 <= limit <= 65536:
        raise ValueError("Invalid native output limit.")
    if type(timeout) not in (int, float) or not 0 < timeout <= 120:
        raise ValueError("Invalid native timeout.")
    if os.name != "posix":
        result = subprocess.run(args, input=input, capture_output=True, timeout=timeout)
        if max(len(result.stdout), len(result.stderr)) > limit:
            raise ValueError("Native output limit exceeded.")
        if check:
            result.check_returncode()
        return result

    deadline = time.monotonic() + timeout
    with tempfile.TemporaryFile() as source:
        source.write(input)
        source.seek(0)
        with subprocess.Popen(args, stdin=source, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, start_new_session=True) as process:
            buffers = {"stdout": bytearray(), "stderr": bytearray()}
            try:
                with selectors.DefaultSelector() as selector:
                    selector.register(process.stdout, selectors.EVENT_READ, "stdout")
                    selector.register(process.stderr, selectors.EVENT_READ, "stderr")
                    while selector.get_map():
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            raise subprocess.TimeoutExpired(args, timeout)
                        for key, _ in selector.select(remaining):
                            buf = buffers[key.data]
                            block = os.read(key.fd, limit + 1 - len(buf))
                            if not block:
                                selector.unregister(key.fileobj)
                                continue
                            buf.extend(block)
                            if len(buf) > limit:
                                raise ValueError("Native output limit exceeded.")
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(args, timeout)
                code = process.wait(timeout=remaining)
                result = subprocess.CompletedProcess(args, code, bytes(buffers["stdout"]),
                                                     bytes(buffers["stderr"]))
            except BaseException:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
                raise
            if check:
                result.check_returncode()
            return result
