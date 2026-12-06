import streamlit as st
from google import genai
from google.genai import types

# ---------- Page setup ----------
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")
st.title("🤖 Gemini Chatbot")
st.caption("A beginner-friendly chatbot built with Streamlit + Google Gemini API")

MODEL_NAME = "gemini-3.5-flash-lite"

# ---------- Get API key ----------
# On Streamlit Cloud: set GEMINI_API_KEY in app Secrets.
# Locally: put it in .streamlit/secrets.toml, or type it in the sidebar.
api_key = st.secrets.get("GEMINI_API_KEY", None)

with st.sidebar:
    st.header("Settings")
    if not api_key:
        api_key = st.text_input("Gemini API Key", type="password",
                                help="Get a free key at https://aistudio.google.com/apikey")
    system_prompt = st.text_area(
        "Bot personality",
        value="You are a friendly, helpful assistant. Keep answers clear and simple.",
    )
    temperature = st.slider("Creativity", 0.0, 2.0, 0.7, 0.1)
    if st.button("🗑️ Clear chat"):
        st.session_state.messages = []
        st.rerun()

if not api_key:
    st.info("Please add your Gemini API key in the sidebar to start chatting.")
    st.stop()

client = genai.Client(api_key=api_key)

# ---------- Chat history ----------
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"/"assistant", "content": str}

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- Handle new message ----------
if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini uses the role "model" instead of "assistant"
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["content"])],
        )
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        try:
            def stream_reply():
                for chunk in client.models.generate_content_stream(
                    model=MODEL_NAME,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=temperature,
                    ),
                ):
                    if chunk.text:
                        yield chunk.text

            reply = st.write_stream(stream_reply())
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.error(f"Something went wrong: {e}")
