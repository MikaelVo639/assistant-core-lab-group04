"""Lab 8 Homework H1: 5 edge-case tests for `parse_credits`."""

import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_h1_parse_credits_empty_input():
    with pytest.raises(InvalidRequest):
        parse_credits("")


def test_h1_parse_credits_zero():
    assert parse_credits("tuition for 0 credits") == (0, 0)


def test_h1_parse_credits_very_large_value():
    assert parse_credits("tuition for 999999999 credits") == (999999999, 0)


def test_h1_parse_credits_vietnamese_text():
    assert parse_credits("tính học phí 18 tín chỉ") == (18, 0)


def test_h1_parse_credits_wrong_type():
    with pytest.raises(TypeError):
        parse_credits(None)  # type: ignore[arg-type]
