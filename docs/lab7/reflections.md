# Lab 7 reflections

## Minh

I used the Feedback + Control idea of acknowledging explicit feedback by showing a confirmation only after the API saves the rating. From Errors + Graceful Failure, I would add a retry action that keeps the student's original question when the assistant is temporarily unavailable.

[Feedback + Control](https://pair.withgoogle.com/guidebook-v2/chapter/feedback-controls/) · [Errors + Graceful Failure](https://pair.withgoogle.com/guidebook-v2/chapter/errors-failing/)

## Thang

Following the Google PAIR Guidebook on *Feedback + Control* and *Errors + Graceful Failure*, we implemented explicit fallback escalation to the Training Office (room I.101) and clear status notes whenever retrieval confidence is insufficient or the LLM is degraded, preventing silent failures or hallucinations. In the future, I would add inline feedback control allowing users to edit or steer the query context directly and receive guided suggestions when their question falls outside the indexed student handbook.

## Thinh

Following the Google PAIR Guidebook principles on *Errors + Graceful Failure* and *Feedback + Control*, the UI translates backend failures, empty inputs, and low-confidence abstentions into plain-language guidance (`Training Office, room I.101`) and surfaces immediate persistent `✓ Feedback recorded` confirmation only when `👍`/`👎` delivery succeeds. Next, I would add an optional one-click query refinement or feedback comment box after `👎` votes and abstentions so users can clarify what was missing or steer the next retrieval directly.

## Dang

From *Feedback + Control*, I applied immediate, non-intrusive feedback controls (`👍`/`👎` buttons with a persistent `✓ Feedback recorded` confirmation) so users know their rating was captured without cluttering the chat. From *Errors + Graceful Failure*, I would add a retry button next to backend-unreachable warnings so users can recover in one click instead of retyping their question.

## Man

I used graceful failure in L2 by explaining when the assistant cannot answer from the official documents and directing students to the Training Office in room I.101.
I would add an optional reason after a thumbs-down so students can tell us whether an answer was incorrect, incomplete, or hard to understand.

## Dat

From *Errors + Graceful Failure*, I used plain-language escalation notes (directing unanswered questions to the Training Office, room I.101) and replaced raw HTTP errors with a clear backend-unreachable message. From *Feedback + Control*, I would add a shorter health-check timeout with a one-click retry action so students do not wait 10–15 seconds to learn the backend is down and can resend their question without retyping.
