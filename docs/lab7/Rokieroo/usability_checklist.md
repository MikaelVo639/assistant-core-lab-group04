# Lab 7 — Usability checklist (tick before your user test)

Checked on `main` with `LLM_PROVIDER=stub`, API on 8000 and `streamlit run ui/app.py` on 8501 (Part D.4).

- [x] The first screen says what the assistant can do, with example questions
- [x] Empty or too-long input shows a friendly message (not a crash) — spaces only shows "Please type a question."; over 2000 characters is covered by `validate_input` in `tests/test_ui.py`
- [x] While waiting, the user sees "Thinking…" — `st.spinner("Thinking…")` in `ui/app.py`; the stub answers too fast to see it
- [x] Every answer from documents shows its sources — thesis example shows `Sources: H26#5.3 — 5.3 Thesis registration`
- [x] "I don't know" answers tell the user who can help (escalation) — off-topic question shows the Training Office, room I.101 note
- [x] If the backend is down, the page says so clearly — API stopped: "Cannot reach the assistant. Is the backend running?", no status code
- [x] Each answer has 👍 / 👎, and clicking gives a "thanks" message — 👎 replaces the buttons with "✓ Feedback submitted"
- [x] The page says it is an AI assistant — sidebar: "This is an AI assistant. Check important decisions with the Training Office."
- [x] Text is readable (size, contrast); buttons have clear labels
- [ ] Works on a phone-width window — not checked yet

Notes from the D.4 run:

- "Can I bring my cat to the final exam?" is answered from 7.2 Exam absence instead of escalating (weak retrieval match).
- With the API stopped, the warning appears only after about 10–15 seconds.

## Two-minute hallway test (Part E.3)

- Tester (other team): TODO (Dat)
- One surprise: TODO (Dat)
