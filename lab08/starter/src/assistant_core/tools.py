"""Deterministic tools: exact, testable, never delegated to an LLM."""

from __future__ import annotations

import json
import re

from pydantic import BaseModel, Field, ValidationError

from assistant_core.errors import InvalidRequest

_WRITTEN_RETAKE_RE = re.compile(
    r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten)\s+retakes?\b",
    flags=re.IGNORECASE,
)
_DECIMAL_OR_GROUPED_NUMBER_RE = re.compile(r"\d[.,]\d")
_RETAKE_RE = re.compile(r"(-?\d+)\s*retake", flags=re.IGNORECASE)
_CREDITS_RE = re.compile(r"(-?\d+)\s*credits?\b", flags=re.IGNORECASE)
_INTEGER_RE = re.compile(r"-?\d+")


def parse_credits(text: str) -> tuple[int, int]:
    """Extract (credits, retake_credits) from text like 'fee for 18 credits and 2 retake'."""
    if _WRITTEN_RETAKE_RE.search(text):
        raise InvalidRequest("Please use digits for the number of retake credits.")
    if _DECIMAL_OR_GROUPED_NUMBER_RE.search(text):
        raise InvalidRequest("Please give the number of credits as a whole number, e.g. 18.")

    retake_match = _RETAKE_RE.search(text)
    retake_n = int(retake_match.group(1)) if retake_match else 0

    credit_match = _CREDITS_RE.search(text)
    if credit_match:  # prefer the number next to 'credits' over e.g. 'semester 2'
        return int(credit_match.group(1)), retake_n

    numbers = [int(n) for n in _INTEGER_RE.findall(text)]
    if retake_match:
        numbers.remove(retake_n)
    if not numbers:
        raise InvalidRequest("How many credits?")
    return numbers[0], retake_n


def tuition(credits: int, retake: int, rate: int, retake_multiplier: float, max_credits: int) -> int:
    if not 1 <= credits <= max_credits:
        raise InvalidRequest(f"Credits must be between 1 and {max_credits}.")
    if retake < 0:
        raise InvalidRequest("Retake credits cannot be negative.")
    if retake > max_credits:
        raise InvalidRequest(f"Retake credits cannot exceed {max_credits}.")
    return int(credits * rate + retake * rate * retake_multiplier)


# ---------------------------------------------------------------- Lab 6: tool calling
# An LLM may ask for a tool with JSON like {"tool": "calc_fee", "args": {"credits": 18, "retake": 2}}.
# We never trust the arguments: they are validated with a schema, then a deterministic function runs.


class FeeArgs(BaseModel):
    credits: int = Field(ge=1, le=30)
    retake: int = Field(default=0, ge=0, le=30)


TOOL_SPECS = {
    "calc_fee": {
        "description": "Compute tuition in VND for a number of credits and retake credits.",
        "parameters": FeeArgs.model_json_schema(),
    },
}


def run_tool_call(raw: str, rate: int, retake_multiplier: float, max_credits: int) -> str | None:
    """Return the tool result as text, or None if `raw` is not a tool call. Raises InvalidRequest on bad args."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict) or "tool" not in data:
        return None
    if data["tool"] != "calc_fee":
        raise InvalidRequest(f"unknown tool {data['tool']!r}")
    try:
        args = FeeArgs.model_validate(data.get("args", {}))
    except ValidationError as exc:
        raise InvalidRequest("invalid tool arguments") from exc
    total = tuition(args.credits, args.retake, rate, retake_multiplier, max_credits)
    return f"Your tuition is {total:,} VND."
