# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | Written retake count produces an understated tuition total | Wrong answer | Lab08 tutorial BUG-7, reproduced locally | Major | Ask for digits when a written number from zero through ten appears before retake(s) | test_written_retake_count_asks_for_digits |
| 2 | Feedback buttons remain visible after a successful vote | UI | Lab07 browser checks, reproduced with Streamlit AppTest in Lab08 | Minor | Record successful votes in a callback before the chat redraws | test_feedback_buttons_disappear_after_vote |
| 3 | A server error shows its HTTP status and gives no next step | Unavailable service / UI | Lab08 local mock HTTP 500 | Minor | Use a plain retry message | test_server_error_offers_retry_without_status_code |

At least **3 mitigations** must be implemented and tested.
