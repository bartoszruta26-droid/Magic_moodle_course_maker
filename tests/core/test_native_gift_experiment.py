import struct
import pytest
from magic_moodle.native_gift_experiment import encode_frame, decode_frame, NativeScanError


def test_protocol_unicode_offsets():
    frame, parts = encode_frame(["żółć{}", "{", ""])
    assert frame.startswith(b"MMG1" + struct.pack("<I", 3))
    response = b"MMR1" + struct.pack("<IIIIIII", 3, 8, 9, 0xffffffff, 0xffffffff, 0xffffffff, 0xffffffff)
    assert decode_frame(response, parts) == [(4, 5), None, None]


@pytest.mark.parametrize("response", [b"", b"MMR1" + struct.pack("<III", 1, 1, 0),
    b"MMR1" + struct.pack("<III", 1, 0xffffffff, 1)])
def test_invalid_response_rejected(response):
    with pytest.raises(NativeScanError):
        decode_frame(response, [b"{}"])


def test_frame_limit():
    with pytest.raises(NativeScanError, match="limit"):
        encode_frame(["x" * (8 * 1024 * 1024)])
