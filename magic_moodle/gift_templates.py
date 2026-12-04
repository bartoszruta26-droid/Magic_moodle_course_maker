"""Render and validate the repository GIFT templates."""
import math
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from .gift import parse_gift, validate_question_bank

def gift_escape(value: str) -> str:
    if not isinstance(value, str) or "\n" in value or "\r" in value:
        raise ValueError("GIFT fields must be single-line text.")
    # Reject syntax that the local parser cannot reliably round-trip.
    if any(c in value for c in "\\{}=~#:"):
        raise ValueError("Reserved GIFT syntax requires manual review.")
    return value

def render_question(template_dir: Path, kind: str, **fields) -> str:
    if kind not in {"multichoice", "truefalse"}:
        raise ValueError("Unsupported GIFT template.")
    if kind == "multichoice":
        answers = fields.get("answers")
        if not isinstance(answers, list) or len(answers) < 2:
            raise ValueError("At least two answers required.")
        for a in answers:
            if not isinstance(a, dict) or type(a.get("fraction")) not in (int, float) or not math.isfinite(a["fraction"]) or not -100 <= a["fraction"] <= 100:
                raise ValueError("Invalid answer fraction.")
        if not math.isclose(sum(a["fraction"] for a in answers if a["fraction"] > 0), 100.0, abs_tol=0.01):
            raise ValueError("Positive fractions must sum to 100.")
        fields["answers"] = [{"feedback": "", **a} for a in answers]
    else:
        if type(fields.get("correct")) is not bool:
            raise ValueError("Boolean correct value required.")
        fields.setdefault("feedback", "")
    env = Environment(loader=FileSystemLoader(template_dir), undefined=StrictUndefined, autoescape=False,
                      keep_trailing_newline=True)
    env.filters["gift_escape"] = gift_escape
    result = env.get_template(kind + ".gift.j2").render(**fields)
    bank = parse_gift(result)
    if len(bank.questions) != 1 or validate_question_bank(bank):
        raise ValueError("Generated GIFT did not pass validation.")
    return result
