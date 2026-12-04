"""Experimental native GIFT brace scanner; production parser is unchanged."""
from __future__ import annotations

from pathlib import Path
import struct
import subprocess

from . import gift

MAX_FRAME = 8 * 1024 * 1024
MAX_FRAGMENTS = 100_000
MISSING = 0xffffffff


class NativeScanError(RuntimeError):
    pass


def encode_frame(fragments):
    if len(fragments) > MAX_FRAGMENTS:
        raise NativeScanError("Too many fragments.")
    frame = bytearray(b"MMG1" + struct.pack("<I", len(fragments)))
    encoded = []
    for fragment in fragments:
        data = fragment.encode("utf-8", errors="strict")
        if len(frame) + 4 + len(data) > MAX_FRAME:
            raise NativeScanError("Frame exceeds the experimental limit.")
        frame.extend(struct.pack("<I", len(data)))
        frame.extend(data)
        encoded.append(data)
    return bytes(frame), encoded


def decode_frame(response, fragments):
    count = len(fragments)
    if len(response) != 8 + count * 8 or response[:8] != b"MMR1" + struct.pack("<I", count):
        raise NativeScanError("Invalid native response shape.")
    offsets = []
    for data, (opening, closing) in zip(fragments, struct.iter_unpack("<II", response[8:])):
        if opening == closing == MISSING:
            offsets.append(None)
            continue
        if not (opening < closing < len(data)) or data[opening] != 123 or data[closing] != 125:
            raise NativeScanError("Invalid native brace offsets.")
        # ASCII brace offsets are Unicode boundaries if the input was valid UTF-8.
        offsets.append((len(data[:opening].decode("utf-8")), len(data[:closing].decode("utf-8"))))
    return offsets


def scan_native(binary: Path, fragments):
    """Execute only an explicitly selected, trusted experimental binary."""
    frame, encoded = encode_frame(fragments)
    try:
        result = subprocess.run([str(binary.resolve(strict=True))], input=frame,
                                capture_output=True, check=True, timeout=30)
    except (OSError, subprocess.SubprocessError) as exc:
        raise NativeScanError("Experimental native scanner failed.") from exc
    return decode_frame(result.stdout, encoded)


def parse_experimental(source: str, binary: Path, *, source_name: str = "<memory>"):
    return parse_using(source, lambda fragments: scan_native(binary, fragments), source_name=source_name)


def parse_using(source: str, scanner, *, source_name: str = "<memory>"):
    source = gift._strip_comments(source)
    matches = list(gift._HEADER.finditer(source))
    if not matches:
        # Keep the canonical empty/invalid-input behavior.
        return gift.parse_gift(source, source_name=source_name)
    fragments = [source[m.end():matches[i + 1].start() if i + 1 < len(matches) else len(source)]
                 for i, m in enumerate(matches)]
    offsets = scanner(fragments)
    extracted = []
    line, cursor = 1, 0
    for match, fragment, offset in zip(matches, fragments, offsets):
        line += source.count("\n", cursor, match.start())
        cursor = match.start()
        if offset is None:
            raise gift.GiftParseError(f"Linia {line}: pytanie '{match.group(1)}' nie ma zamkniętego bloku odpowiedzi.")
        opening, closing = offset
        prefix = fragment[:opening].strip()
        body = fragment[opening + 1:closing].strip()
        suffix = fragment[closing + 1:].strip()
        if suffix and not suffix.startswith("//"):
            prefix, body = fragment.strip(), "__CLOZE__"
        extracted.append((match.group(1).strip(), prefix, line, body))
    # Preserve the reference's extraction-before-parsing error precedence.
    questions = [gift._parse_one(name or f"question-{i + 1}", text, body, line)
                 for i, (name, text, line, body) in enumerate(extracted)]
    return gift.QuestionBank(tuple(questions), source_name)


class NativeLibrary:
    """Explicit, trusted experimental shared library; never auto-load from PATH."""
    def __init__(self, path: Path):
        import ctypes
        self._ctypes = ctypes
        self._library = ctypes.CDLL(str(path.resolve(strict=True)))
        self._call = self._library.mm_gift_scan_v1
        self._call.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t]
        self._call.restype = ctypes.c_int64

    def scan(self, fragments):
        frame, encoded = encode_frame(fragments)
        c = self._ctypes
        input_buffer = c.create_string_buffer(frame, len(frame))
        capacity = 8 + 8 * len(encoded)
        output_buffer = c.create_string_buffer(capacity)
        length = self._call(input_buffer, len(frame), output_buffer, capacity)
        if length != capacity:
            raise NativeScanError(f"Native C ABI failed: status {length}.")
        return decode_frame(output_buffer.raw, encoded)

    def parse(self, source, *, source_name="<memory>"):
        return parse_using(source, self.scan, source_name=source_name)
