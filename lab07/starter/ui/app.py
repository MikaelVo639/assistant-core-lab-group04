"""Streamlit chat UI.   Run:  streamlit run ui/app.py      (the API must be running on port 8000)

The UI never imports assistant_core: it only talks to the backend through the HTTP API.
"""

from __future__ import annotations

import os
import sys
import uuid
from pathlib import Path
from typing import Any

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so "import ui..." works under streamlit

from ui.api_client import AssistantClient
from ui.logic import (
    EXAMPLES,
    WELCOME,
    format_source_items,
    format_sources,
    sources_label,
    status_note,
    validate_input,
)


def _init_session_state() -> None:
    """Ensure chat history, session id, and rated request ids exist in session_state."""
    if "session_id" not in st.session_state:
        st.session_state.session_id = uuid.uuid4().hex[:12]
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "assistant", "content": WELCOME}]
    if "rated" not in st.session_state:
        st.session_state.rated = set()


def _submit_feedback(client: AssistantClient, request_id: str, rating: int, thanks: str) -> None:
    """Submit thumbs-up/down feedback before Streamlit redraws the chat history."""
    if client.send_feedback(request_id, rating):
        st.session_state.rated.add(request_id)
        st.toast(thanks)
    else:
        st.toast("Could not save your feedback. Please try again.")


def _render_sidebar() -> None:
    """Render example prompts and the AI-assistant disclaimer in the sidebar."""
    with st.sidebar:
        st.subheader("Try an example")
        for example in EXAMPLES:
            if st.button(example, use_container_width=True):
                st.session_state.pending = example
        st.caption("This is an AI assistant. Check important decisions with the Training Office.")


def _render_sources(message: dict[str, Any]) -> None:
    """Display document sources in an accessible, scannable expander."""
    source_items = message.get("source_items")
    if source_items:
        with st.expander(sources_label(len(source_items)), expanded=True):
            for item in source_items:
                st.markdown(f"- {item}")
        return
    if message.get("sources"):
        st.caption(message["sources"])


def _render_feedback_controls(client: AssistantClient, index: int, request_id: str) -> None:
    """Render thumbs-up/down buttons for an unrated answer, or a confirmation caption."""
    if request_id in st.session_state.rated:
        st.caption("✓ Feedback submitted")
        return
    col_up, col_down, _ = st.columns([1, 1, 6])
    col_up.button(
        "👍",
        key=f"up{index}",
        help="Mark this answer as helpful",
        on_click=_submit_feedback,
        args=(client, request_id, 1, "Thanks for your feedback!"),
    )
    col_down.button(
        "👎",
        key=f"down{index}",
        help="Report this answer as not helpful",
        on_click=_submit_feedback,
        args=(client, request_id, -1, "Thanks — we will look at this answer."),
    )


def _render_history(client: AssistantClient) -> None:
    """Render all messages in the current conversation."""
    for index, message in enumerate(st.session_state.messages):
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            _render_sources(message)
            if message.get("note"):
                st.info(message["note"])
            request_id = message.get("request_id")
            if request_id:
                _render_feedback_controls(client, index, request_id)


def _handle_question(client: AssistantClient, question: str) -> None:
    """Validate and send a user question to the API, appending the reply to history."""
    problem = validate_input(question)
    if problem:
        st.warning(problem)
        return
    st.session_state.messages.append({"role": "user", "content": question})
    with st.spinner("Thinking…"):
        result = client.ask(question, st.session_state.session_id)
    if result.ok:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result.answer,
                "sources": format_sources(result.sources),
                "source_items": format_source_items(result.sources),
                "note": status_note(result),
                "request_id": result.request_id,
            }
        )
    else:
        st.session_state.messages.append({"role": "assistant", "content": f"⚠️ {result.error}"})
    st.rerun()


def main() -> None:
    st.set_page_config(page_title="FIT Study Assistant", page_icon="🎓")
    client = AssistantClient(os.getenv("ASSISTANT_API_URL", "http://127.0.0.1:8000"))
    _init_session_state()

    st.title("🎓 FIT Study Assistant")
    if not client.healthy():
        st.error(
            "The assistant backend is not reachable. Start it with: uvicorn assistant_api.main:create_app --factory"
        )

    _render_sidebar()
    _render_history(client)

    question = st.chat_input("Ask about fees, offices or the handbook…") or st.session_state.pop("pending", None)
    if question:
        _handle_question(client, question)


main()
