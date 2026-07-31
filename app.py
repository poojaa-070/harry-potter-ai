import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Harry Potter AI",
    page_icon="🪄",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(to bottom,#0f172a,#1e293b);
}

h1{
    text-align:center;
    color:#FFD700;
}

.chat-title{
    text-align:center;
    font-size:20px;
    color:white;
    margin-bottom:25px;
}

[data-testid="stChatMessage"]{
    border-radius:15px;
    padding:12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    st.error("OPENROUTER_API_KEY not found in .env")
    st.stop()

# -----------------------------
# OpenRouter Client
# -----------------------------
client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

# -----------------------------
# Load Knowledge Base
# -----------------------------
try:
    with open("knowledge.txt", "r", encoding="utf-8") as f:
        knowledge = f.read()
except FileNotFoundError:
    st.error("knowledge.txt not found.")
    st.stop()

# -----------------------------
# Prompt
# -----------------------------
SYSTEM_PROMPT = f"""
You are the Official Harry Potter AI Assistant.

Use ONLY the information below.

{knowledge}

Rules:

1. Answer ONLY from the knowledge.
2. Never invent information.
3. If unavailable reply exactly:
"I'm sorry, I couldn't find that information in the Harry Potter knowledge base."
4. Keep answers short.
"""

# -----------------------------
# Header
# -----------------------------
st.title("🪄 Harry Potter AI")

st.markdown(
    "<div class='chat-title'>Ask anything about Harry Potter</div>",
    unsafe_allow_html=True
)

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# User Input
# -----------------------------
prompt = st.chat_input("Ask a question...")

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = client.chat.completions.create(

                    model="openai/gpt-4.1-mini",

                    messages=[
                        {
                            "role":"system",
                            "content":SYSTEM_PROMPT
                        }
                    ] + st.session_state.messages,

                    temperature=0.2,
                    max_tokens=250

                )

                answer = response.choices[0].message.content

            except Exception as e:

                answer = f"Error:\n\n{e}"

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.header("🧙 Harry Potter AI")

    st.write("""
This chatbot answers only from the provided Harry Potter knowledge base.
""")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.write("Made with ❤️ using")
    st.write("- Streamlit")
    st.write("- OpenRouter")
    st.write("- GPT-4.1 Mini")