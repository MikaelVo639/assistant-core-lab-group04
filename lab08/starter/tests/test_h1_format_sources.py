import pytest

from ui.logic import format_sources


def test_empty_sources():
    assert format_sources([]) == ""


def test_zero_in_source_identifier():
    assert format_sources([{"id": "S#0", "title": "Index"}]) == "Sources: S#0 — Index"


def test_large_source_list_keeps_order():
    sources = [{"id": f"S#{i}", "title": "Handbook"} for i in range(1000)]
    citations = format_sources(sources).removeprefix("Sources: ").split("; ")
    assert len(citations) == 1000
    assert citations[0] == "S#0 — Handbook"
    assert citations[-1] == "S#999 — Handbook"


def test_vietnamese_source_title_is_preserved():
    assert format_sources([{"id": "S#1", "title": "Đăng ký luận văn"}]) == "Sources: S#1 — Đăng ký luận văn"


def test_wrong_source_container_type_is_rejected():
    with pytest.raises(TypeError):
        format_sources("")
