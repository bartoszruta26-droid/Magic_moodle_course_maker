import pytest
import yaml
from magic_moodle.bounded_yaml import load_bounded_mapping, YAMLPolicyError, MAX_DEPTH


@pytest.mark.parametrize("backend", ["python", "auto", "c"])
def test_mapping_and_security(backend):
    if backend == "c" and not hasattr(yaml, "CSafeLoader"):
        pytest.skip("native safe loader unavailable")
    assert load_bounded_mapping("name: Żółć\nitems: [1, 2]", backend=backend) == {"name": "Żółć", "items": [1, 2]}
    for source in ("a: !!python/object/apply:os.system ['echo unsafe']", "a: &a [*a]",
                   "a: &a [1]\nb: *a", "a: " + "[" * (MAX_DEPTH + 1) + "0" + "]" * (MAX_DEPTH + 1),
                   "a: [1", "[1, 2]", "a: 1\n---\nb: 2"):
        with pytest.raises(YAMLPolicyError):
            load_bounded_mapping(source, backend=backend)


def test_native_forced_and_auto_fallback(monkeypatch):
    monkeypatch.delattr(yaml, "CSafeLoader", raising=False)
    assert load_bounded_mapping("x: 1") == {"x": 1}
    with pytest.raises(YAMLPolicyError, match="unavailable"):
        load_bounded_mapping("x: 1", backend="c")
