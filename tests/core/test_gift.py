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
}""",
        source_name="courses/03-kurs-masazysta-med10/sections/01/questions.gift",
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


def test_preserves_numeric_distractors_and_feedback_in_single_choice_xml() -> None:
    bank = parse_gift("""::count:: Ile znaczników zapisano? {
=9#Zliczono dziewięć.
~8#To nie jest suma.
~10#To o jeden za dużo.
~0.5# Połowa to nie liczba znaczników.
}""")
    assert validate_question_bank(bank) == []
    question = bank.questions[0]
    assert [(a.text, a.fraction, a.feedback) for a in question.answers] == [
        ("9", 100, "Zliczono dziewięć."),
        ("8", 0, "To nie jest suma."),
        ("10", 0, "To o jeden za dużo."),
        ("0.5", 0, "Połowa to nie liczba znaczników."),
    ]
    root = ET.fromstring(to_moodle_xml(bank))
    xml_question = root.find("./question[@type='multichoice']")
    assert xml_question is not None
    assert xml_question.findtext("single") == "true"
    assert [(a.findtext("text"), a.attrib["fraction"], a.findtext("feedback/text"))
            for a in xml_question.findall("answer")] == [
        (answer.text, str(int(answer.fraction)), answer.feedback)
        for answer in question.answers
    ]


def test_preserves_explicit_weights_and_legacy_med10_with_space() -> None:
    question = parse_gift("""::weighted-synthetic:: Wybierz odpowiedzi. {
~%50%Opcja A#Pierwsza część.
~%50%Opcja B#Druga część.
~%-25%Opcja C#Ta nie pasuje.
~-0.25# Dawny zapis punktacji
}""", legacy_med10=True).questions[0]
    assert [(a.text, a.fraction, a.feedback) for a in question.answers] == [
        ("Opcja A", 50, "Pierwsza część."),
        ("Opcja B", 50, "Druga część."),
        ("Opcja C", -25, "Ta nie pasuje."),
        ("Dawny zapis punktacji", -25, ""),
    ]
