"""Streamlit interface for the chat app."""
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from chat import SYSTEM_PROMPT, make_title, stream_reply

MODELS = ["gpt-6-luna", "gpt-6.2-sol", "gpt-6.3-astra"]

load_dotenv()
st.set_page_config(page_title="GPT Clone", page_icon="💬")


def new_chat():
    st.session_state.chats.append({"title": "New chat", "messages": []})
    st.session_state.current = len(st.session_state.chats) - 1


if "chats" not in st.session_state:
    st.session_state.chats = []
    new_chat()

with st.sidebar:
    st.title("GPT Clone")
    st.button("New chat", on_click=new_chat, use_container_width=True)
    model = st.selectbox("Model", MODELS)
    instructions = st.text_area("System prompt", SYSTEM_PROMPT)
    st.subheader("History")
    for index, item in reversed(list(enumerate(st.session_state.chats))):
        if st.button(item["title"], key=f"chat-{index}", use_container_width=True):
            st.session_state.current = index
            st.rerun()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.")
    st.stop()

chat = st.session_state.chats[st.session_state.current]
for message in chat["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask anything"):
    chat["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    try:
        with st.chat_message("assistant"):
            reply = st.write_stream(
                stream_reply(OpenAI(api_key=api_key), model, chat["messages"], instructions)
            )
    except (OpenAIError, RuntimeError) as error:
        chat["messages"].pop()
        st.error(f"Request failed: {error}")
    else:
        chat["messages"].append({"role": "assistant", "content": reply})
        if chat["title"] == "New chat":
            chat["title"] = make_title(prompt)
            st.rerun()
