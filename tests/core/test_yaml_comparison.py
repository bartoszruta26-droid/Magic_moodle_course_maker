import pytest
import yaml
from magic_moodle.yaml_comparison import cases, compare_semantics, outcome, paired


def test_safe_loader_rejects_python_object():
    source = "a: !!python/object/apply:os.system ['echo unsafe']"
    assert outcome(yaml.SafeLoader, source) == ("yaml_error", None)


def test_same_loader_reference():
    assert compare_semantics(yaml.SafeLoader, yaml.SafeLoader, cases()) == len(cases())


def test_invalid_sample_count():
    with pytest.raises(ValueError):
        paired(yaml.SafeLoader, yaml.SafeLoader, 100, repetitions=1)


def test_semantic_comparison_distinguishes_types_and_signed_zero():
    from magic_moodle.yaml_comparison import semantic_equal
    assert not semantic_equal({"x": True}, {"x": 1})
    assert not semantic_equal({"x": 1}, {"x": 1.0})
    assert not semantic_equal(-0.0, 0.0)
    assert semantic_equal(float("nan"), float("nan"))


def test_semantic_comparison_preserves_alias_and_cycle_topology():
    from magic_moodle.yaml_comparison import semantic_equal
    left, right = [], []
    left.append(left)
    right.append(right)
    assert semantic_equal(left, right)
    shared = [1]
    assert not semantic_equal([shared, shared], [[1], [1]])
    assert not semantic_equal(left, [[]])


def test_semantic_comparison_limits_work():
    from magic_moodle.yaml_comparison import semantic_equal
    with pytest.raises(ValueError, match="node budget"):
        semantic_equal([1, 2], [1, 2], max_nodes=1)


def test_native_safe_loader_differential_edge_cases():
    candidate = getattr(yaml, "CSafeLoader", None)
    if candidate is None:
        pytest.skip("Optional C safe loader unavailable")
    inputs = ["a: &self [*self]", "a: .nan\nb: -0.0", b"name: \xff",
              "a: &x [1, 2]\nb: *x"]
    assert compare_semantics(yaml.SafeLoader, candidate, inputs) == len(inputs)
