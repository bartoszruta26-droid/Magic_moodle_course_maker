import sys
import pytest
from magic_moodle.native_gift_memory import source_for, worker


def test_source_size_limit():
    with pytest.raises(ValueError):
        source_for(0)


@pytest.mark.skipif(sys.platform not in {"linux","darwin"}, reason="RSS units known only on Linux/macOS")
def test_reference_worker(tmp_path):
    path=tmp_path/"gift.txt"
    path.write_text(source_for(3),encoding="utf-8")
    result=worker(path)
    assert result["questions"]==3
    assert result["peak_rss_bytes"]>=result["preparse_peak_rss_bytes"]>0
    assert len(result["result_sha256"])==64
