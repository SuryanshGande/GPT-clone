"""Conversation logic, kept separate from the UI so it can be tested."""

SYSTEM_PROMPT = (
    "You are a helpful assistant. Answer clearly and directly. "
    "Use Markdown when it helps, and say so when you are unsure."
)
MAX_HISTORY_CHARS = 24_000


def trim_history(messages, max_chars=MAX_HISTORY_CHARS):
    """Return the newest messages that fit the budget.

    The latest message is always kept, and the result starts with a user turn.
    """
    kept, used = [], 0
    for message in reversed(messages):
        used += len(message["content"])
        if kept and used > max_chars:
            break
        kept.append(message)
    kept.reverse()
    while len(kept) > 1 and kept[0]["role"] != "user":
        kept.pop(0)
    return kept


def make_title(text, limit=32):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 3].rstrip() + "..."


def stream_reply(client, model, messages, instructions=SYSTEM_PROMPT):
    """Yield the reply piece by piece using the OpenAI Responses API."""
    events = client.responses.create(
        model=model,
        instructions=instructions,
        input=trim_history(messages),
        stream=True,
        store=False,
    )
    for event in events:
        if event.type == "response.output_text.delta":
            yield event.delta
        elif event.type in ("error", "response.failed"):
            raise RuntimeError("The model could not complete the reply.")
