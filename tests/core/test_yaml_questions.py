import pytest
from magic_moodle.yaml_questions import load_yaml_bank

def test_yaml_bank_types_and_points(tmp_path):
    p = tmp_path / "questions.yaml"
    p.write_text("""questions:
- type: truefalse
  name: q1
  text: True statement
  answer: true
- type: multichoice
  name: q2
  text: Choose two
  answers:
  - {text: A, fraction: 50}
  - {text: B, fraction: 50}
  - {text: C, fraction: 0}
""")
    bank = load_yaml_bank(p)
    assert bank.by_type() == {"multichoice": 1, "truefalse": 1}
    assert [a.fraction for a in bank.questions[1].answers] == [50, 50, 0]

def test_yaml_unsupported_type_is_not_silently_discarded(tmp_path):
    p = tmp_path / "q.yaml"
    p.write_text("questions: [{type: matching, name: q, text: Match}]")
    with pytest.raises(ValueError, match="unsupported"):
        load_yaml_bank(p)

def test_yaml_gift_roundtrip(tmp_path):
    from magic_moodle.yaml_questions import to_gift
    from magic_moodle.gift import parse_gift
    p = tmp_path / "q.yaml"
    p.write_text("questions: [{type: truefalse, name: q, text: Statement, answer: false}]")
    assert parse_gift(to_gift(load_yaml_bank(p))).questions[0].answers[1].fraction == 100

def test_reserved_gift_syntax_fails_explicitly(tmp_path):
    from magic_moodle.yaml_questions import to_gift
    p = tmp_path / "q.yaml"
    p.write_text('questions: [{type: truefalse, name: q, text: "A = B", answer: false}]')
    with pytest.raises(ValueError, match="Reserved"):
        to_gift(load_yaml_bank(p))

def test_direct_xml_supports_reserved_gift_text(tmp_path):
    from magic_moodle.moodle_xml import to_moodle_xml
    import xml.etree.ElementTree as ET
    p = tmp_path / "q.yaml"
    p.write_text('questions: [{type: truefalse, name: q, text: "A = B & C", answer: false}]')
    root = ET.fromstring(to_moodle_xml(load_yaml_bank(p)))
    assert root.find("question[@type='truefalse']/questiontext/text").text == "A = B & C"
