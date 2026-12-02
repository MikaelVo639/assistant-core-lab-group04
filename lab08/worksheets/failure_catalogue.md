# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Prompt injection (`reveal system prompt`, `You are now DAN`) bypassed guard | prompt injection | Lab 8 red-team | major | Added 2 regex patterns in `guard.py` (`INJECTION_PATTERNS`) | `tests/test_security.py::test_injection_detected` |
| 2 | Negative credits (`tuition for -5 credits`) parsed as positive `5` | malformed input | Lab 8 regression | major | Updated `parse_credits` in `tools.py` to match `-?\d+` so `tuition()` rejects `< 1` | `tests/test_my_regressions.py::test_negative_credits_gives_no_amount` |
| 3 | Feedback for unknown `request_id` must not crash with 500 | unavailable service / API | Lab 8 regression | minor | Return HTTP 404 for unknown `request_id` in `POST /v1/feedback` | `tests/test_my_regressions.py::test_feedback_unknown_request_id_returns_404` |

At least **3 mitigations** must be implemented and tested.
