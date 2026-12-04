from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from magic_moodle.gift import GiftParseError, parse_gift, validate_question_bank
from magic_moodle.moodle_xml import to_moodle_xml


def test_parses_multiple_choice_single_and_multi_select() -> None:
    bank = parse_gift(
        """::single:: Wybierz jedną odpowiedź. {
=Poprawna
~Błędna
~%0%Także błędna
}
::multi:: Wybierz dwie odpowiedzi. {
~%50%Pierwsza
~%50%Druga
~%-50%Trzecia
}"""
    )
    assert bank.by_type() == {"multichoice": 2}
    assert [a.fraction for a in bank.questions[1].answers] == [50, 50, -50]
    assert validate_question_bank(bank) == []


def test_parses_true_false_and_feedback() -> None:
    bank = parse_gift("::tf:: Zdanie jest prawdziwe. {TRUE#Dobra odpowiedź.}")
    question = bank.questions[0]
    assert question.qtype == "truefalse"
    assert question.answers[0].fraction == 100
    assert question.general_feedback == "Dobra odpowiedź."


def test_parses_shortanswer_and_repository_pipe_syntax() -> None:
    bank = parse_gift(
        """::standard:: Kto? {=Jan =Jan Paweł II}
::repo:: Wymień pojęcia. {SHORTANSWER:~#ergonomia | higiena pracy | bezpieczeństwo}"""
    )
    assert bank.questions[0].qtype == "shortanswer"
    assert [a.text for a in bank.questions[0].answers] == ["Jan", "Jan Paweł II"]
    assert [a.text for a in bank.questions[1].answers] == [
        "ergonomia", "higiena pracy", "bezpieczeństwo"
    ]
    assert validate_question_bank(bank) == []


def test_parses_numerical_question_with_tolerance() -> None:
    question = parse_gift("::number:: Ile? {#12.5:0.25}").questions[0]
    assert question.qtype == "numerical"
    assert question.answers[0].text == "12.5"
    assert question.tolerance == 0.25


def test_parses_matching_question() -> None:
    question = parse_gift(
        """::pairs:: Połącz pojęcia. {
=Serce -> Narząd
=Płuco -> Narząd
=Wątroba -> Narząd
}"""
    ).questions[0]
    assert question.qtype == "matching"
    assert len(question.pairs) == 3


def test_parses_essay_and_description() -> None:
    bank = parse_gift(
        """::essay:: Omów zagadnienie. {#MANUAL}
::info:: Przeczytaj tekst przed kolejnym pytaniem. {}"""
    )
    assert [q.qtype for q in bank.questions] == ["essay", "description"]


def test_reports_malformed_question_without_closing_brace() -> None:
    with pytest.raises(GiftParseError, match="nie ma zamkniętego bloku"):
        parse_gift("::broken:: Pytanie {=odpowiedź")


def test_validates_duplicate_names_and_missing_correct_answer() -> None:
    bank = parse_gift(
        """::same:: Pytanie A. {~Błędna ~Także błędna}
::same:: Pytanie B. {=Poprawna ~Błędna}"""
    )
    errors = validate_question_bank(bank)
    assert any("brak poprawnej odpowiedzi" in error for error in errors)
    assert any("powtórzona nazwa" in error for error in errors)


def test_exports_moodle_xml_for_supported_question_types() -> None:
    bank = parse_gift(
        """::mc:: Wybierz. {=Tak ~Nie}
::tf:: Prawda? {TRUE}
::sa:: Odpowiedz. {=Jan}
::num:: Wynik. {#2:0.1}
::match:: Dopasuj. {
=A -> 1
=B -> 2
}
::essay:: Opisz. {#MANUAL}
::desc:: Informacja. {}"""
    )
    xml = to_moodle_xml(bank, category="$course$/MED.10")
    root = ET.fromstring(xml)
    questions = root.findall("question")
    assert len(questions) == 8  # kategoria + siedem pytań
    assert [node.attrib["type"] for node in questions[1:]] == [
        "multichoice", "truefalse", "shortanswer", "numerical",
        "matching", "essay", "description"
    ]
    numerical_answer = questions[4].find("answer")
    assert numerical_answer is not None
    assert numerical_answer.findtext("tolerance") == "0.1"


def test_xml_escapes_question_text_and_answer_content() -> None:
    bank = parse_gift("::html:: Czy 2 < 3? {=Tak & oczywiście ~Nie}")
    root = ET.fromstring(to_moodle_xml(bank))
    assert "2 < 3" in root.findtext(".//questiontext/text")
    assert "Tak & oczywiście" in root.findtext(".//answer/text")


def test_loads_real_med10_question_bank() -> None:
    from pathlib import Path

    from magic_moodle.question_bank import load_question_bank

    repository = Path(__file__).resolve().parents[2]
    bank = load_question_bank(repository / "courses" / "03-kurs-masazysta-med10" / "question-bank")
    assert len(bank.questions) > 20
    assert {"essay", "matching", "multichoice", "shortanswer", "truefalse"} <= set(bank.by_type())
    xml = to_moodle_xml(bank, category="$course$/MED.10")
    assert len(ET.fromstring(xml).findall("question")) == len(bank.questions) + 1


def test_parses_legacy_med10_matching_layout() -> None:
    bank = parse_gift(
        """::legacy-match:: Połącz elementy. {
=Moduł A
=Moduł B
=Moduł C
-=Temat A
-=Temat B
-=Temat C
}"""
    )
    question = bank.questions[0]
    assert question.qtype == "matching"
    assert [(pair.question, pair.answer) for pair in question.pairs] == [
        ("Moduł A", "Temat A"), ("Moduł B", "Temat B"), ("Moduł C", "Temat C")
    ]


def test_recognizes_embedded_missingword_question() -> None:
    question = parse_gift(
        '::cloze:: "Poznacie {=prawdę ~wolność ~mądrość}, a prawda was wyzwoli."'
    ).questions[0]
    assert question.qtype == "multianswer"
    assert "{=prawdę" in question.text


def test_moodle_xml_converts_gift_cloze_to_embedded_answer_syntax() -> None:
    bank = parse_gift(
        '::cloze:: "Poznacie {=prawdę ~%0%wolność}, a prawda was wyzwoli."'
    )
    root = ET.fromstring(to_moodle_xml(bank))
    question = root.findall("question")[1]
    assert question.attrib["type"] == "multianswer"
    question_text = question.findtext("./questiontext/text")
    assert "{1:MULTICHOICE:=prawdę~%0%wolność}" in question_text


def test_all_med10_quiz_gift_files_parse_and_validate() -> None:
    from pathlib import Path

    repository = Path(__file__).resolve().parents[2]
    course = repository / "courses" / "03-kurs-masazysta-med10"
    files = sorted(course.glob("sections/**/questions.gift"))
    assert files
    total = 0
    for path in files:
        bank = parse_gift(path.read_text(encoding="utf-8"), source_name=str(path))
        errors = validate_question_bank(bank)
        assert not errors, "\\n".join(errors)
        total += len(bank.questions)
    assert total > 100


def test_parses_legacy_med10_weighted_distractor() -> None:
    question = parse_gift(
        """::weighted:: Wybierz odpowiedź. {
=Poprawna
~0.5# Częściowo punktowana odpowiedź
~ Zwykły dystraktor
}"""
    ).questions[0]
    assert question.qtype == "multichoice"
    assert question.answers[1].text == "Częściowo punktowana odpowiedź"
    assert question.answers[1].fraction == 50



def test_question_bank_rejects_oversized_gift_file(tmp_path):
    from magic_moodle.question_bank import load_question_bank

    source = tmp_path / "large.gift"
    source.write_text("x" * (5 * 1024 * 1024 + 1), encoding="utf-8")
    with pytest.raises(GiftParseError, match="przekracza limit 5 MiB"):
        load_question_bank(source)


def test_question_bank_rejects_symlinked_gift_outside_directory(tmp_path):
    from magic_moodle.question_bank import load_question_bank

    bankdir = tmp_path / "bank"
    bankdir.mkdir()
    outside = tmp_path / "outside.gift"
    outside.write_text("::q:: Pytanie? {=Tak ~Nie}", encoding="utf-8")
    try:
        (bankdir / "linked.gift").symlink_to(outside)
    except OSError:
        pytest.skip("System plików nie pozwala tworzyć dowiązań symbolicznych.")
    with pytest.raises(GiftParseError, match="wychodzi poza katalog banku"):
        load_question_bank(bankdir)



def test_moodle_xml_rejects_xml_10_control_characters():
    bank = parse_gift("::control:: Invalid" + chr(1) + " character? {=Yes ~No}")
    with pytest.raises(ValueError, match="XML 1.0"):
        to_moodle_xml(bank)


def test_moodle_xml_rejects_invalid_category():
    bank = parse_gift("::q:: Question? {=Yes ~No}")
    with pytest.raises(ValueError, match="Kategoria Moodle XML"):
        to_moodle_xml(bank, category="")


@pytest.mark.parametrize("body", ["TRUEISH", "FALSELY", "#12oops", "#12:1..2", "#12:-1"])
def test_gift_rejects_malformed_boolean_and_numeric_answers(body):
    with pytest.raises(GiftParseError):
        parse_gift("::bad:: Test? {" + body + "}")


def test_numeric_answer_retains_feedback():
    question = parse_gift("::num:: Test? {#12.5:0.25#Good}").questions[0]
    assert question.answers[0].feedback == "Good"
    assert question.tolerance == 0.25

def test_legacy_numerical_interval_preserves_bounds():
    question = parse_gift("::range:: Ile? {=12..20}").questions[0]
    assert float(question.answers[0].text) == 16
    assert question.tolerance == 4

def test_reversed_legacy_numerical_interval_rejected():
    with pytest.raises(GiftParseError):
        parse_gift("::range:: Ile? {=20..12}")


@pytest.mark.parametrize("separator", ["\n", "\n\n", "\r\n", "\n \t\n"])
def test_incremental_source_line_matches_original_prefix_count(separator):
    import re
    source = separator + separator.join(
        f"::q{i}:: Żółć {i} {{=Tak ~Nie}}" for i in range(80)
    )
    starts = [match.start() for match in re.finditer(r"(?m)^\s*::([^\n]*?)::", source)]
    assert [q.source_line for q in parse_gift(source).questions] == [
        source.count("\n", 0, start) + 1 for start in starts
    ]


def test_incremental_source_line_preserves_late_parse_error():
    import re
    source = "\n\n".join(f"::q{i}:: Pytanie {{=Tak ~Nie}}" for i in range(80))
    source += "\n\n::broken:: Pytanie {=Tak"
    start = list(re.finditer(r"(?m)^\s*::([^\n]*?)::", source))[-1].start()
    expected = source.count("\n", 0, start) + 1
    with pytest.raises(GiftParseError, match=rf"Linia {expected}: pytanie 'broken'"):
        parse_gift(source)


@pytest.mark.parametrize("body", ["=%" + "9" * 400 + "%Tak ~Nie", "~" + "9" * 400 + "#Tak =Nie"])
def test_rejects_nonfinite_answer_weights(body):
    with pytest.raises(GiftParseError, match="punktacj"):
        parse_gift("::bad:: Test? {" + body + "}")


def test_validates_out_of_range_shortanswer_weights():
    bank = parse_gift("::bad:: Test? {SHORTANSWER: =%150%Tak}")
    assert any("100" in error for error in validate_question_bank(bank))
