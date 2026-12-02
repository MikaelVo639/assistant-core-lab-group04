"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from assistant_core.models import Message


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer


# def test_<your_bug_1>(...):
# def test_<your_bug_2>(...):
# def test_<your_bug_3>(...):

def test_written_retake_count_asks_for_digits(service):
    result = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "use digits" in result.answer
    assert "VND" not in result.answer


def test_feedback_buttons_disappear_after_vote(monkeypatch):
    from streamlit.testing.v1 import AppTest
    from ui.api_client import AssistantClient

    monkeypatch.setattr(AssistantClient, "healthy", lambda self: True)
    votes = []

    def record_vote(self, request_id, rating):
        votes.append((request_id, rating))
        return True

    monkeypatch.setattr(AssistantClient, "send_feedback", record_vote)
    app = AppTest.from_file("ui/app.py")
    app.session_state["messages"] = [
        {"role": "assistant", "content": "Example answer", "request_id": "example"}
    ]
    app.run()
    app.button(key="down0").click().run()

    assert not app.exception
    assert votes == [("example", -1)]
    assert all(button.label not in ("👍", "👎") for button in app.button)


def test_server_error_offers_retry_without_status_code():
    import httpx
    from ui.api_client import AssistantClient

    client = AssistantClient(transport=httpx.MockTransport(lambda request: httpx.Response(500)))
    result = client.ask("hello", "test-session")

    assert not result.ok
    assert "try again" in result.error.lower()
    assert "500" not in result.error
