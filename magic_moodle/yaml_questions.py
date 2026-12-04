"""Read the documented YAML question-bank subset without changing grading semantics."""
from __future__ import annotations
import math
from pathlib import Path
import yaml
from .gift import Answer, Question, QuestionBank, validate_question_bank
from .script_tools import read_text

def _text(value, label, empty=False):
    if not isinstance(value, str) or (not empty and not value.strip()):
        raise ValueError(f"{label}: expected nonempty text.")
    return value

def load_yaml_bank(path: Path) -> QuestionBank:
    raw = yaml.safe_load(read_text(path, 2 * 1024 * 1024))
    if not isinstance(raw, dict):
        raise ValueError("Expected YAML question bank mapping.")
    root = raw.get("quiz_questions", raw)
    rows = root.get("questions") if isinstance(root, dict) else None
    if not isinstance(rows, list) or not rows or len(rows) > 5000:
        raise ValueError("Expected 1–5000 questions.")
    questions = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Question {index}: expected mapping.")
        name = _text(row.get("name", row.get("id")), "name")
        text = _text(row.get("text", row.get("questiontext")), "text")
        kind = row.get("type", row.get("qtype"))
        if kind not in {"multichoice", "truefalse", "shortanswer"}:
            raise ValueError(f"{name}: unsupported YAML question type {kind}.")
        general = _text(row.get("general_feedback", ""), "general_feedback", True)
        if kind == "truefalse":
            correct = row.get("answer", row.get("correct"))
            if type(correct) is not bool:
                raise ValueError(f"{name}: expected boolean answer.")
            answers = (Answer("true", 100.0 if correct else 0.0), Answer("false", 0.0 if correct else 100.0))
        else:
            values = row.get("answers")
            if not isinstance(values, list) or not values:
                raise ValueError(f"{name}: expected answer list.")
            parsed = []
            for value in values:
                if not isinstance(value, dict):
                    raise ValueError(f"{name}: expected answer mapping.")
                fraction = value.get("fraction")
                if type(fraction) not in (int, float) or not math.isfinite(fraction) or not -100 <= fraction <= 100:
                    raise ValueError(f"{name}: invalid percentage fraction.")
                parsed.append(Answer(_text(value.get("text"), "answer text"), float(fraction),
                                     _text(value.get("feedback", ""), "feedback", True)))
            answers = tuple(parsed)
            if kind == "multichoice" and not math.isclose(sum(a.fraction for a in answers if a.fraction > 0), 100.0, abs_tol=0.01):
                raise ValueError(f"{name}: positive fractions must sum to 100 for additive grading.")
            if kind == "shortanswer" and not any(a.fraction == 100 for a in answers):
                raise ValueError(f"{name}: shortanswer requires a full-credit alternative.")
        questions.append(Question(name, kind, text, answers, general_feedback=general, source_line=index))
    bank = QuestionBank(tuple(questions), str(path))
    errors = validate_question_bank(bank)
    if errors:
        raise ValueError("; ".join(errors))
    return bank

def to_gift(bank: QuestionBank) -> str:
    """Conservative subset: refuse fields that the existing parser cannot round-trip."""
    from .gift import parse_gift
    def safe(value):
        if any(c in value for c in "\\{}=~#:\r\n"):
            raise ValueError("Reserved GIFT syntax requires manual review; use direct XML export.")
        return value
    items = []
    for q in bank.questions:
        if q.general_feedback:
            raise ValueError("General feedback requires direct XML export.")
        head = "::" + safe(q.name) + ":: " + safe(q.text)
        if q.qtype == "truefalse":
            body = "TRUE" if q.answers[0].fraction == 100 else "FALSE"
        elif q.qtype in {"multichoice", "shortanswer"}:
            if q.qtype == "shortanswer" and any(a.fraction != 100 for a in q.answers):
                raise ValueError("Weighted shortanswer requires direct XML export.")
            body = "\n".join(("=" if a.fraction == 100 else "~" if a.fraction == 0 else f"~%{a.fraction:g}%")
                             + safe(a.text) + ("#" + safe(a.feedback) if a.feedback else "") for a in q.answers)
        else:
            raise ValueError("Unsupported GIFT export type.")
        items.append(head + " {\n" + body + "\n}\n")
    result = "\n".join(items)
    actual = parse_gift(result)
    if [(q.name, q.qtype, q.text, q.answers) for q in actual.questions] != [(q.name, q.qtype, q.text, q.answers) for q in bank.questions]:
        raise ValueError("GIFT round-trip mismatch; use direct XML export.")
    return result

def main() -> int:
    import argparse
    from .io_utils import atomic_write_text
    from .moodle_xml import to_moodle_xml
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=["gift", "xml"])
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--category", default="$course$/top")
    args = parser.parse_args()
    if args.output.exists() or args.output.is_symlink():
        parser.error("Choose a new output file.")
    try:
        bank = load_yaml_bank(args.source)
        result = to_gift(bank) if args.format == "gift" else to_moodle_xml(bank, category=args.category)
        atomic_write_text(args.output, result)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        parser.exit(2, f"{exc}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
