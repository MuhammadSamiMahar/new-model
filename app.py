import uuid

import streamlit as st
from google.genai import errors, types

from model import ask

st.set_page_config(page_title="SmartPower Advisor", page_icon="⚡")
st.markdown("""<style>
.hero{background:linear-gradient(120deg,#073B3A,#0F6B5C);color:#fff;padding:1.4rem 1.6rem;
      border-radius:14px;border-bottom:6px solid #FFC43D;margin-bottom:1rem}
.hero h2{color:#fff;margin:0;padding:0}
.hero p{margin:.3rem 0 0;opacity:.9}
.stButton button{border-radius:10px}
[data-testid="stChatMessage"]{border:1px solid rgba(128,128,128,.25);border-radius:12px;padding:.8rem}
</style>
<div class="hero"><h2>⚡ SmartPower Advisor</h2>
<p>Understand your K-Electric bill, cut your units and plan your solar.</p></div>""",
            unsafe_allow_html=True)


@st.cache_resource
def chat_store():
    return {}  # history stays after reload, until the app restarts


def empty_chat():
    return {"title": "New chat", "history": [], "messages": []}


if "sid" not in st.query_params:
    st.query_params["sid"] = uuid.uuid4().hex
user = chat_store().setdefault(st.query_params["sid"], {"chats": {}, "current": None})
chats = user["chats"]
if user["current"] not in chats:
    user["current"] = uuid.uuid4().hex
    chats[user["current"]] = empty_chat()


def start_chat():
    if chats[user["current"]]["messages"]:  # do not pile up empty chats
        user["current"] = uuid.uuid4().hex
        chats[user["current"]] = empty_chat()


def open_chat(cid):
    user["current"] = cid


def delete_chat():
    chats.pop(user["current"], None)


with st.sidebar:
    st.button("➕ New chat", on_click=start_chat, type="primary", use_container_width=True)
    st.subheader("Chat history")
    saved = [(cid, c) for cid, c in reversed(list(chats.items())) if c["messages"]]
    if not saved:
        st.caption("Your chats will appear here.")
    for cid, c in saved:
        mark = "🟢" if cid == user["current"] else "💬"
        st.button(f"{mark} {c['title']}", key=cid, on_click=open_chat, args=(cid,),
                  use_container_width=True)
    if chats[user["current"]]["messages"]:
        st.button("🗑️ Delete this chat", on_click=delete_chat, use_container_width=True)
    st.divider()
    st.caption("Figures are estimates. Uploaded files are sent to Google Gemini.")

chat = chats[user["current"]]
clicked = None
welcome = st.empty()
if not chat["messages"]:
    with welcome.container():
        st.markdown("**Try one of these, or attach your bill below:**")
        examples = ["I used 320 units. How can I lower my bill?",
                    "What solar size do I need for 450 units?",
                    "What is the difference between protected and unprotected?"]
        for example in examples:
            if st.button(example, use_container_width=True):
                clicked = example

def show(role, text, files=()):
    with st.chat_message(role):
        for name, kind, data in files:
            if kind.startswith("image/"):
                st.image(data, caption=name, width=320)
            else:
                st.download_button(f"📄 {name}", data, name, kind, key=uuid.uuid4().hex)
        st.markdown(text)


for item in chat["messages"]:
    show(*item)

message = st.chat_input("Ask a question or attach your bill", accept_file=True,
                        file_type=["jpg", "jpeg", "png", "pdf"])
if message or clicked:
    welcome.empty()
    files = message.files if message else []
    question = clicked or message.text or "Analyze this bill."
    parts = [types.Part.from_text(text=question)]
    for f in files:
        parts.append(types.Part.from_bytes(data=f.getvalue(), mime_type=f.type))

    attached = [(f.name, f.type, f.getvalue()) for f in files]
    show("user", question, attached)
    try:
        with st.spinner("Preparing your answer..."):
            answer, chat["history"] = ask(parts, chat["history"], st.secrets["GEMINI_API_KEY"])
    except errors.APIError as e:
        if e.code == 429:
            st.error("API quota reached. Please try again later.")
        else:
            st.error(f"No answer from the model ({e.code}). Please send your question again.")
    else:
        if not chat["messages"]:
            chat["title"] = question[:30]
        chat["messages"] += [("user", question, attached), ("assistant", answer)]
        st.rerun()  # refresh the sidebar history
