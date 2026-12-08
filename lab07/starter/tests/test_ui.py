import httpx
from streamlit.testing.v1 import AppTest
from ui.api_client import AssistantClient, ChatResult
from ui.logic import (
    format_source_items,
    format_sources,
    sources_label,
    status_note,
    validate_input,
)

OK = {
    "answer": "Room B.201",
    "intent": "office",
    "sources": [{"id": "S26#1", "title": "1 Library borrowing"}],
    "degraded": False,
    "escalate": False,
    "path": "deterministic",
    "request_id": "abc123",
}


def client_with(handler) -> AssistantClient:
    return AssistantClient("http://api.test", transport=httpx.MockTransport(handler))


def test_ask_ok():
    r = client_with(lambda req: httpx.Response(200, json=OK)).ask("where is the library", "s1")
    assert r.ok and r.answer == "Room B.201" and r.request_id == "abc123"


def test_ask_backend_down():
    def boom(req):
        raise httpx.ConnectError("refused", request=req)

    r = client_with(boom).ask("hi", "s1")
    assert not r.ok and "backend" in r.error


def test_ask_validation_and_server_errors():
    assert "type a question" in client_with(lambda req: httpx.Response(422)).ask("", "s").error
    assert "error 500" in client_with(lambda req: httpx.Response(500)).ask("x", "s").error


def test_feedback():
    assert client_with(lambda req: httpx.Response(201, json={})).send_feedback("abc123", 1)


def test_validate_input():
    assert validate_input("   ") == "Please type a question."
    assert validate_input("x" * 2001).startswith("Your question is too long")
    assert validate_input("hello") is None


def test_format_sources():
    assert format_sources([]) == ""
    assert format_sources(OK["sources"]) == "Sources: S26#1 — 1 Library borrowing"


def test_format_source_items_and_label():
    assert format_source_items([]) == []
    assert format_source_items(OK["sources"]) == ["S26#1 — 1 Library borrowing"]
    multi = [
        {"id": "H26#5.3", "title": "5.3 Thesis registration"},
        {"id": "F26#2", "title": "2 Tuition rates"},
    ]
    assert format_source_items(multi) == [
        "H26#5.3 — 5.3 Thesis registration",
        "F26#2 — 2 Tuition rates",
    ]
    assert sources_label(1) == "Sources (1 source)"
    assert sources_label(2) == "Sources (2 sources)"


def test_status_note():
    assert "Training Office" in status_note(ChatResult(ok=True, escalate=True))
    assert "source document" in status_note(ChatResult(ok=True, degraded=True))
    assert status_note(ChatResult(ok=True)) is None


def test_app_renders_sources_and_submits_feedback(monkeypatch):
    monkeypatch.setattr(AssistantClient, "healthy", lambda self: True)
    votes: list[tuple[str, int]] = []

    def record_vote(self, request_id: str, rating: int, comment: str | None = None) -> bool:
        votes.append((request_id, rating))
        return True

    monkeypatch.setattr(AssistantClient, "send_feedback", record_vote)
    app = AppTest.from_file("ui/app.py")
    app.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "You need 120 credits to register your thesis.",
            "source_items": ["H26#5.3 — 5.3 Thesis registration"],
            "request_id": "req-1",
        }
    ]
    app.run()
    assert not app.exception
    assert any("Sources (1 source)" in exp.label for exp in app.expander)

    app.button(key="down0").click().run()
    assert not app.exception
    assert votes == [("req-1", -1)]
    assert all(button.label not in ("👍", "👎") for button in app.button)
