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
