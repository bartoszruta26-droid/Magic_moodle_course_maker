from pathlib import Path
from xml.etree import ElementTree as ET
import json
import pytest
from jinja2 import Environment, FileSystemLoader, StrictUndefined, UndefinedError

ROOT = Path(__file__).resolve().parents[2] / "templates"

@pytest.mark.parametrize("filename", ["course", "section", "question"])
def test_schema_has_required_fields(filename):
    schema = json.loads((ROOT / "schemas" / (filename + ".schema.json")).read_text())
    assert schema["type"] == "object"
    assert set(schema["required"]) <= set(schema["properties"])

def test_question_xml_fragments_escape_text():
    env = Environment(loader=FileSystemLoader(ROOT / "moodle-xml"), undefined=StrictUndefined)
    for kind in ("multichoice", "shortanswer", "truefalse"):
        fragment = env.get_template("question-types/" + kind + ".xml.j2").render(
            name="A & B", text="<p>Question</p>", single=True, correct=True,
            answers=[{"text": "A < B", "fraction": 100}, {"text": "B", "fraction": 0}])
        root = ET.fromstring(fragment)
        assert root.get("type") == kind
        assert root.findtext("name/text") == "A & B"

def test_native_backup_template_fails_closed():
    env = Environment(loader=FileSystemLoader(ROOT / "moodle-xml"), undefined=StrictUndefined)
    with pytest.raises(UndefinedError):
        env.get_template("course-backup.xml.j2").render()
