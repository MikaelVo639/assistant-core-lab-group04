"""Lab 8 Homework H1 (Dat): 5 cases for the AI-assisted Lab 7 L2 function `status_note`."""

from ui.api_client import ChatResult
from ui.logic import status_note


def test_h1_status_note_normal_answer_has_no_note():
    assert status_note(ChatResult(ok=True, answer="Room B.201")) is None


def test_h1_status_note_escalation_names_office_and_room():
    note = status_note(ChatResult(ok=True, escalate=True))
    assert "Training Office" in note and "I.101" in note


def test_h1_status_note_degraded_says_shown_from_source():
    assert "shown directly from the source document" in status_note(ChatResult(ok=True, degraded=True)).lower()


def test_h1_status_note_escalation_wins_over_degraded():
    assert "I.101" in status_note(ChatResult(ok=True, escalate=True, degraded=True))


def test_h1_status_note_failed_request_has_no_note():
    assert status_note(ChatResult(ok=False, error="The assistant is not reachable right now.")) is None
