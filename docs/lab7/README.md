# Lab 7 — End-to-End UI Verification Evidence (MVP v1)

End-to-end verification of the Lab 7 Streamlit UI (`lab07/starter/ui/app.py`) talking to the FastAPI backend (`lab07/starter/src/assistant_api/main.py`) strictly over HTTP (`ui/api_client.py`).

## Team usability checklist

- [x] The first screen says what the assistant can do, with example questions
- [x] Empty or too-long input shows a friendly message (not a crash)
- [x] While waiting, the user sees `"Thinking…"`
- [x] Every answer from documents shows its sources
- [x] "I don't know" answers tell the user who can help (escalation)
- [x] If the backend is down, the page says so clearly
- [x] Each answer has 👍 / 👎, and clicking gives a "thanks" message
- [x] The page says it is an AI assistant
- [x] Text is readable (size, contrast); buttons have clear labels and tooltips
- [x] Works on a phone-width window (`390×844`)

## Startup verification

Both servers start from `lab07/starter` using the documented README commands:

1. Backend API (port 8000): `uvicorn assistant_api.main:create_app --factory --reload --app-dir src` -> `GET /health` returns `200 {"status": "ok", ...}`.
2. Streamlit UI (port 8501): `streamlit run ui/app.py` -> opens at `http://localhost:8501`.

## Verified UI states (Part D.4 & Part A.1)

| State / Scenario | Input / Trigger | Observed UI & API Behaviour | Evidence |
|---|---|---|---|
| Welcome & sidebar examples | Open `http://localhost:8501` and click `"Can I register my thesis with 118 credits?"` | Welcome message lists capabilities; sidebar displays 4 one-click examples and the AI disclaimer; clicking an example sends the question. | `ui_answer_with_sources.png` |
| Normal answer with sources | `"Can I register my thesis with 118 credits?"` | Answer cites `5.3 Thesis registration` (120 credits, GPA ≥ 2.0) and displays `Sources (1 source)` expander with bullet `H26#5.3 — 5.3 Thesis registration`. | `ui_answer_with_sources.png` |
| Waiting state | While `client.ask(...)` is in flight | `st.spinner("Thinking…")` is shown until the HTTP response arrives. | Verified in `ui/app.py` & live run |
| Empty / too-long input | Whitespace-only or `>2000` characters | `validate_input()` returns `"Please type a question."` / `"Your question is too long (max 2000 characters)."` shown via `st.warning` without calling the API; API also returns HTTP 422 with friendly client copy. | Verified in `tests/test_ui.py` |
| Escalation ("I don't know") | `"Who won the 1998 FIFA World Cup?"` | API returns `path="abstain", escalate=True`; UI displays info banner `"I could not find this in the official documents. A staff member can help: Training Office, room I.101."` | `ui_escalation_note.png` |
| Degraded mode | `result.degraded = True` (AI helper unavailable) | `status_note()` returns `"Shown directly from the source document (the AI helper was unavailable)."` displayed in an info banner. | Verified in `tests/test_ui.py::test_status_note` |
| Feedback 👍 / 👎 toast | Click 👎 on an answer | Sends `POST /v1/feedback` (`rating=-1`, `201 Created`), displays toast `"Thanks — we will look at this answer."`, hides 👍/👎 buttons, and displays `"✓ Feedback submitted"`. | `ui_feedback_down_toast.png` |
| Rate limit (`429`) | API responds with HTTP 429 | `AssistantClient.ask()` maps `429` to `"Too many questions in a short time. Please wait a minute."` (no raw status code). | Verified in `ui/api_client.py` & state check |
| Backend stopped | Stop `uvicorn` and reload the UI | Red error banner `"The assistant backend is not reachable. Start it with: uvicorn assistant_api.main:create_app --factory"`; failed chat calls show `"Cannot reach the assistant. Is the backend running?"` | `ui_backend_down.png` |
| Phone-width layout | Viewport `390×844` | Sidebar collapses cleanly, chat bubbles and source expander wrap without horizontal overflow. | `ui_phone_width.png` |

## Screenshots

### Answer with structured sources
![Answer with sources](ui_answer_with_sources.png)

### Thumbs-down feedback toast and confirmation
![Feedback down toast](ui_feedback_down_toast.png)

### Escalation note for out-of-scope question
![Escalation note](ui_escalation_note.png)

### Backend unreachable banner
![Backend down](ui_backend_down.png)

### Phone-width layout (`390×844`)
![Phone width](ui_phone_width.png)

## Bonus

Implemented the **better sources display** bonus option in `lab07/starter/ui/logic.py` and `lab07/starter/ui/app.py`:

- Added pure, unit-tested helpers `format_source_items(sources)` and `sources_label(count)` in `ui/logic.py` while keeping `format_sources(sources)` intact for backwards compatibility.
- Updated `ui/app.py` to render document citations inside an accessible, expanded `st.expander("Sources (N source/sources)")` with one bullet per source (`<id> — <title>`) instead of a single cramped caption line, and added accessible tooltips (`help=...`) on the feedback buttons.
- Added unit tests in `lab07/starter/tests/test_ui.py` (`test_format_source_items_and_label`, `test_app_renders_sources_and_submits_feedback`) and verified all 51 starter tests, 4 practice tests, and Ruff checks pass.

Before (single caption line): see `tranquyetthang27/after_fix.png`.
After (structured expander with bulleted sources): see `ui_answer_with_sources.png` above.
