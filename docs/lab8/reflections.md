# Lab 08 H2 reflection

## Man

I had not considered indirect prompt injection, where instructions can arrive inside a document the assistant retrieves.
For tuition amounts, the deterministic fee tool and its input checks limit this risk by keeping the calculation in Python instead of relying on the model to produce the total.

## Dat

Prompt injection (OWASP LLM01) is risky because small wording variations such as "ignore all the previous instructions" can slip past narrow blocklists and steer the model off its rules.
Combining broader input guards with deterministic Python tools, strict numeric parsing, and automated pytest regression tests ensures known bypasses and malformed inputs are caught reliably before reaching the model.

[pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html) · [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
