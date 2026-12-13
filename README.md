# GPT Clone

A ChatGPT-style chat app built with Python, Streamlit and the OpenAI API.

## Features

- Streaming replies
- Multiple conversations with sidebar history (kept for the browser session)
- Context-aware answers: recent history is sent with each message and trimmed to a size limit
- Selectable model and editable system prompt

## Setup

Requires Python 3.10 or later and an OpenAI API key. API usage is billed by OpenAI.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # Windows: copy .env.example .env
    # add your key to .env
    streamlit run app.py

Run the tests with `pip install pytest` and then `pytest`.

## Structure

- `app.py`: interface and session state
- `chat.py`: history trimming and API streaming
- `tests/`: tests for `chat.py`

## Limitations

History is lost when the session ends, and trimming counts characters, not tokens.

Built with help from Claude, an AI model.
