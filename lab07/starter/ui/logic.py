"""UI logic without Streamlit, so it can be unit-tested."""

from __future__ import annotations

from ui.api_client import ChatResult

WELCOME = (
    "Hi! I can answer questions about fees, offices and the student handbook. "
    "Try: “Can I register my thesis with 118 credits?”"
)
EXAMPLES = [
    "Can I register my thesis with 118 credits?",
    "Tuition for 18 credits and 2 retake",
    "Where is the library?",
    "I lost my student card",
]


def validate_input(text: str) -> str | None:
    """Return an error message for bad input, or None if it is fine."""
    cleaned = text.strip()
    if not cleaned:
        return "Please type a question."
    if len(cleaned) > 2000:
        return "Your question is too long (max 2000 characters)."
    return None


def format_source_items(sources: list[dict]) -> list[str]:
    """Return one readable '<id> — <title>' line per source for structured UI display."""
    items: list[str] = []
    for source in sources:
        source_id = str(source.get("id", "")).strip()
        title = str(source.get("title", "")).strip()
        if source_id and title:
            items.append(f"{source_id} — {title}")
        elif source_id or title:
            items.append(source_id or title)
    return items


def sources_label(count: int) -> str:
    """Return an accessible label for the sources section (e.g. 'Sources (2)')."""
    noun = "source" if count == 1 else "sources"
    return f"Sources ({count} {noun})"


def format_sources(sources: list[dict]) -> str:
    """'Sources: H26#5.3 — 5.3 Thesis registration' or '' if none."""
    items = format_source_items(sources)
    if not items:
        return ""
    return "Sources: " + "; ".join(items)


def status_note(result: ChatResult) -> str | None:
    """A short note shown under the answer, explaining special situations."""
    if result.escalate:
        return "I could not find this in the official documents. A staff member can help: Training Office, room I.101."
    if result.degraded:
        return "Shown directly from the source document (the AI helper was unavailable)."
    return None
