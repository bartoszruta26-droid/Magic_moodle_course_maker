import pytest
from magic_moodle.compiler_cache import verify_cache


def test_cache_requires_misses_hits_and_invalidation():
    cold = {"cache_miss": 3}
    warm = {"cache_miss": 3, "direct_cache_hit": 3}
    verify_cache(cold, warm, {"cache_miss": 6})
    with pytest.raises(ValueError):
        verify_cache(cold, cold, {"cache_miss": 6})
    with pytest.raises(ValueError):
        verify_cache(cold, warm, {"cache_miss": 3})
