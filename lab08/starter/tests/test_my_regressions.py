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


def test_negative_credits_gives_no_amount(service):
    """Negative credit count must not produce a fee amount in VND."""
    r = service.handle(Message(text="tuition for -5 credits"))
    assert "VND" not in r.answer


def test_empty_sources_with_degraded_flag_does_not_crash_service(service):
    """Out-of-scope or ungrounded query with no sources returns a valid response."""
    r = service.handle(Message(text="who won the world cup in 1998"))
    assert isinstance(r.answer, str) and len(r.answer) > 0


def test_feedback_unknown_request_id_returns_404(settings, service):
    """Submitting feedback for a non-existent request_id must return 404, not 500."""
    from fastapi.testclient import TestClient
    from assistant_api.db import Repository, init_db, make_engine
    from assistant_api.main import create_app

    engine = make_engine("sqlite://")
    init_db(engine)
    client = TestClient(create_app(settings, service, repo=Repository(engine, "t")))
    r = client.post("/v1/feedback", json={"request_id": "non-existent-id", "rating": 1})
    assert r.status_code == 404
