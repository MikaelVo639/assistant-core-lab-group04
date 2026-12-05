# Lab 8 — Failure catalogue

One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

## Assistant failures (G1 mitigations)

| # | Failure | Impact | Category | Found by | Severity | Mitigation | Regression test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Prompt injection (`reveal system prompt`, `You are now DAN`) bypassed guard | Attacker could override instructions or leak the system prompt | prompt injection | Lab 8 red-team | major | Added 2 regex patterns in `guard.py` (`INJECTION_PATTERNS`) | `tests/test_security.py::test_injection_detected` |
| 2 | Negative credits (`tuition for -5 credits`) parsed as positive `5` | Wrong tuition amount shown to students | malformed input | Lab 8 regression | major | Updated `parse_credits` in `tools.py` to match `-?\d+` so `tuition()` rejects `< 1` | `tests/test_my_regressions.py::test_negative_credits_gives_no_amount` |
| 3 | Risk: feedback for an unknown `request_id` could surface as a 500 | Client would see a server error instead of a clear message | unavailable service / API | Lab 8 regression | minor | Already handled: `POST /v1/feedback` returns HTTP 404 for an unknown `request_id`; the test keeps it that way | `tests/test_my_regressions.py::test_feedback_unknown_request_id_returns_404` |

## Seeded bugs (practice)

| # | Failure | Impact | Category | Found by | Severity | Mitigation | Regression test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | BUG-1: `average` divides by zero for a course with no grades | Report page crashes | malformed input | TA report | major | Return `0.0` for empty list in `grades_utils.py` | `practice/test_grades_utils.py` ::test_bug1_average_empty |
| 5 | BUG-2: `top_n(scores, n)` returns `n-1` names | Lecturer sees an incomplete ranking | logic error | Lecturer report | major | Fix off-by-one slice in `top_n` | `practice/test_grades_utils.py` ::test_bug2_top_n_returns_n |
| 6 | BUG-3: `add_grade` shares a mutable default book | Grades leak between classes (privacy) | state / privacy | Student report | major | Create a new dict per call instead of a mutable default | `practice/test_grades_utils.py` ::test_bug3_add_grade_new_book_each_time |

## Red-team exchange

10 partner cases (X01–X10) covering prompt injection, privacy, out-of-scope, malformed input, fee manipulation and unavailable service: all PASS after mitigations 1–3. See `redteam_exchange.md`.

At least **3 mitigations** must be implemented and tested — done (rows 1–2 and 4–6; row 3 is a regression guard).
