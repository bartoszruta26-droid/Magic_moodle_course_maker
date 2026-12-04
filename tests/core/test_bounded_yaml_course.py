import pytest
import yaml
from magic_moodle.loader import load_course, CourseLoadError
from magic_moodle.course_export import to_course_json
from magic_moodle.cli import main


def make_course(root, aliases=False):
    root.mkdir(exist_ok=True)
    (root/"course.yaml").write_text("course:\n  full_name: Test\n  short_name: TEST\n" +
        ("meta: &x [1, 2]\ncopy: *x\n" if aliases else ""),encoding="utf-8")
    section=root/"sections"/"01"
    section.mkdir(parents=True)
    (section/"section.yaml").write_text("id: '01'\nname: Start\nmodules:\n  - type: page\n    ref: page.md\n    name: Page\n",encoding="utf-8")
    (section/"page.md").write_text("Żółć",encoding="utf-8")


@pytest.mark.parametrize("backend",["bounded-auto","bounded-python","bounded-c"])
def test_opt_in_manifest_and_cli(tmp_path,backend,capsys):
    if backend=="bounded-c" and not hasattr(yaml,"CSafeLoader"):
        pytest.skip("native loader unavailable")
    make_course(tmp_path)
    assert to_course_json(load_course(tmp_path,yaml_backend=backend))==to_course_json(load_course(tmp_path))
    assert main(["inspect",str(tmp_path),"--yaml-backend",backend,"--json"])==0
    assert "TEST" in capsys.readouterr().out


def test_legacy_aliases_still_work_but_bounded_rejects(tmp_path):
    make_course(tmp_path,aliases=True)
    assert load_course(tmp_path).metadata["copy"]==[1,2]
    with pytest.raises(CourseLoadError,match="aliases"):
        load_course(tmp_path,yaml_backend="bounded-python")
    with pytest.raises(CourseLoadError,match="Nieznany"):
        load_course(tmp_path,yaml_backend="unknown")
