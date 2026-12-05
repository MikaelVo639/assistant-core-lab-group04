# AI use log

## 2026-10-31 - Lab 4 in-class assistance

- Tool: OpenAI Codex. User requested P1–P5 and T1–T4, excluding homework.
- Implemented the warm-up endpoints and four API tasks in the supplied standalone
  starter. Removed unused bonus limiter initialization without implementing bonus.
- Added separate Lab 4 CI, Windows setup instructions, curl output and a screenshot
  of a successful Swagger chat request in `docs/lab4/`.
- Verification: warm-up 5 passed; starter 23 passed, 1 bonus skipped; root Lab 3
  239 passed; Ruff checks pass. Students must review and understand the code.

## 2026-10-24 - Refactor assistance

- Tool: OpenAI Codex.
- Scope: the Lab 03 maintainable-service refactor, its tests, architecture and before/after worksheet.
- Imported the original refactor script and data, prepared the package, and retained deterministic characterisation tests.
- Integrated Thinh source history for models, errors, tools, router and CI without claiming it as original Minh work.
- Implemented OOP service orchestration, CLI composition, validated configuration, knowledge loading, deterministic responders and JSON logging.
- Added real-module tests and fixes for invalid credit counts, numeric overflow, malformed settings, safe errors and test isolation.
- The before/after worksheet uses measured AST/Ruff results; human reading times are explicitly unmeasured.
- Planning, assignments and contribution audits are stored outside this repository.
- Code and technical review were AI-assisted. Student manual inspection and human PR approvals have not been claimed as completed.

## 2026-10-24 - Update PR #1 from main

- Integrated Dang's merged PR #3 and retained its public knowledge interfaces and original tests.
- Kept the previous validation suite separately and added regressions for duplicate records, unreadable encoding,
  consistent punctuation-aware search scores, constructor keyword compatibility and reordered CSV columns.
- Retained the refactor-only scope and consolidated integration documentation without team task assignments.

## 2026-10-25 - Configuration review and final integration

- Tool: OpenAI Codex, including a separate AI code reviewer.
- Request: fix PR #1, review Dat's PR #6, correct the remaining refactor issues and merge the final team version.
- Reviewed PR #6 for validation, source precedence, API compatibility, secret-safe errors and environment nonmutation.
- Reproduced blank process variables discarding populated dotenv values in two failing tests, fixed the source
  overlay, then verified 156 tests and Ruff before the SHA-guarded merge of PR #6.
- Integrated Dat's immutable settings/source factory, Man's responders/logging, Thang's models/errors and
  Dang's knowledge API while retaining Minh's orchestration and numeric/search/CLI regressions.
- Preserved the existing suites in separate regression files. Updated test setup to construct new immutable
  settings and aligned presentation assertions with one response format; no failing behavior checks were removed.
- Restored contribution provenance from merged PR history and consolidated English refactor documentation.
- A fresh whole-branch AI review found slash fractions being interpreted as their denominator. Three real
  service tests failed before extending the fractional guard, then passed with the complete suite.
- Review and integration checks are AI-assisted. They do not establish student understanding or individual
  LMS submission; students must verify their own submissions and any pending manual-review statements.

## Contribution provenance retained from PR history

- Thinh's PR #2 contributed tools, routing, CI and the initial shared models/errors.
- Dang's PR #3 contributed the knowledge implementation, public helpers and its original 20 tests.
  Its AI-use entry records Antigravity assistance and author-reported API/manual adjustments.
- Dat's PR #6 contributed immutable configuration, configuration sources and the settings loader.
- Thang's PR #8 contributed model validation, documented named errors, service composition and tests.
  Its AI-use entry records OpenCode assistance and leaves student manual inspection pending.
- Minh's PR #1 contributed the integration, service/CLI, validation and regression fixes documented above.
- Man's responder/logging AI-use entry from PR #7 is restored below after being omitted in a later merge.

## 2026-10-25 - Responder and structured logging (@LePhanDucMan-pa)

- Tool: OpenAI Codex.
- Request: implement the assigned responder and logging modules after merging the latest `main`, following
  the Lab 03 and Git/GitHub tutorials and the repository's existing public contracts.
- Assistance: implemented the `Responder.explain()` protocol, deterministic template and stub responders,
  simulated `ProviderError`, application-scoped JSON logging to stderr, and focused unit tests.
- Privacy review: logs allow only intent, latency, session, and degraded metadata in addition to the standard
  level, logger, and event message; tests verify that unapproved question and API-key metadata is omitted.
- Integration review: retained the merged `knowledge.Rule` and `ProviderError` types, avoided edits to modules
  owned by teammates, and used the interface expected by the service integration guide.
- Verification: 75 tests passed; `ruff check .` and `ruff format --check .` both passed.
- Student manual review: @LePhanDucMan-pa must inspect the implementation, explain the fallback and logging
  behavior, and confirm all verification results before submission.

## 2026-12-02 - Lab 8 testing, debugging, guardrails, and H1 verification (@tranquyetthang27)

- Tool: Antigravity AI coding assistant.
- Scope: Lab 8 Step 1 (`#97`) — Part B seeded bugs in `lab08/practice/grades_utils.py`, Part D (G1) injection patterns in `lab08/starter/src/assistant_core/guard.py`, Part E regression tests in `lab08/starter/tests/test_my_regressions.py`, Part F red-team exchange (`cases_Thang.jsonl`, `cases_Dang.jsonl`, `redteam_exchange.md`, `X08` negative-credit mitigation in `tools.py`), and Lab 8 documentation in `docs/lab8/tranquyetthang27/`.
- H1 (testing a previously AI-generated function with 5+ cases): tested `ui.logic.format_sources` (from Lab 7) against 5 concrete inputs:
  1. `[]` -> `""` (PASS)
  2. `[{"id": "S26#1", "title": "1 Library borrowing"}]` -> `"Sources: S26#1 — 1 Library borrowing"` (PASS)
  3. Two sources (`H26#5.3`, `F26#1`) -> `"Sources: H26#5.3 — 5.3 Thesis; F26#1 — 1 Tuition"` (PASS)
  4. Single source (`A`, `Title A`) -> `"Sources: A — Title A"` (PASS)
  5. Three sources (`X1`, `X2`, `X3`) -> `"Sources: X1 — Doc 1; X2 — Doc 2; X3 — Doc 3"` (PASS)
- Verification: `lab08/practice` `pytest -q` (7 passed); `lab08/starter` `pytest -q` (66 passed); `redteam/run_redteam.py` (12/12 passed).

## 2026-12-02 - Lab 8 Homework (@hdang-207)

- **H1 (`parse_credits`):** Added 5 edge-case tests in `lab08/starter/tests/test_h1_parse_credits.py` (empty, zero, large int, Vietnamese, `None`) — 5 passed.
- **H2 (OWASP LLM01):** Indirect prompt injection via retrieved docs is mitigated by the `"answer only from sources"` prompt, grounding check, and deterministic fee code.

## Lab 08 H1 - Source formatter (@LePhanDucMan-pa)

- Earlier AI-assisted function: Lab07 L1, `format_sources` in PR #93. Lab08 ships the same formatter in its starter.
- Codex added five pytest cases for an empty list, a zero-valued source ID, 1,000 citations, a Vietnamese title, and an invalid string input.
- Before the fix, four passed and the wrong-type case failed because an empty string was silently treated as a list with no citations. The formatter now raises TypeError for non-list inputs.
- Verification: all 71 Lab08 starter tests passed, including the five H1 cases.

## 2026-12-05 - Lab 8 Part E regressions and H1 (@Rokieroo)

- Tool: Claude Code.
- Scope: Lab 8 Step 1 (`#95`) — three Part E regressions in `lab08/starter/tests/test_my_regressions.py` with fixes in
  `tools.py` (`parse_credits`) and `guard.py` (`INJECTION_PATTERNS`), recorded in `docs/lab8/Rokieroo/failure_catalogue.md`.
- Each regression test was run on the old code first and failed (3 failed), then passed after the fix.
- H1: tested the AI-assisted Lab 7 L2 function `ui.logic.status_note` with 5 cases in
  `lab08/starter/tests/test_h1_status_note.py` (normal → no note, escalate → Training Office I.101, degraded → source
  note, escalate + degraded → escalation wins, failed request → no note). All 5 passed on the existing code; no change needed.
- Verification: `lab08/practice` `pytest -q` (7 passed); `lab08/starter` `pytest -q` (91 passed); `redteam/run_redteam.py` (12/12 PASS).
