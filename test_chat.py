from types import SimpleNamespace

from chat import make_title, stream_reply, trim_history


def msg(role, content):
    return {"role": role, "content": content}


def test_trim_keeps_newest_and_starts_with_user():
    history = [msg("user", "a" * 10), msg("assistant", "b" * 10), msg("user", "c" * 10)]
    assert trim_history(history, 25) == [history[2]]


def test_trim_always_keeps_latest_message():
    history = [msg("user", "x" * 100)]
    assert trim_history(history, 10) == history


def test_make_title():
    assert make_title("  hello \n world ") == "hello world"
    assert len(make_title("word " * 30)) <= 32


def test_stream_reply_yields_text_only():
    events = [
        SimpleNamespace(type="response.created"),
        SimpleNamespace(type="response.output_text.delta", delta="Hi"),
        SimpleNamespace(type="response.output_text.delta", delta=" there"),
    ]
    client = SimpleNamespace(responses=SimpleNamespace(create=lambda **_: events))
    assert "".join(stream_reply(client, "m", [msg("user", "hello")])) == "Hi there"
