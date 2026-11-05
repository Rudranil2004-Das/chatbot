
import streamlit as st
import os
from google import genai

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Gemini AI Assistant",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0b1020, #141b2d, #101827);
    color: #ffffff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    text-align: center;
    padding: 25px 15px;
    border-radius: 20px;
    background: linear-gradient(120deg, #182848, #243b55);
    border: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: white;
    margin-bottom: 5px;
}

.hero p {
    color: #b8c7e0;
    font-size: 15px;
}

div[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    border-radius: 15px;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg, #4776e6, #8e54e9);
    color: white;
    border: none;
    font-weight: 600;
    padding: 10px;
}

div.stButton > button:hover {
    border: 1px solid #ffffff;
    color: white;
}

[data-testid="stSidebar"] {
    background: #111827;
}

.status {
    color: #4ade80;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #8291a8;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# GEMINI CLIENT CONFIGURATION
# ---------------------------------

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error(
        "Gemini API key not found. "
        "Please configure GEMINI_API_KEY in your environment."
    )
    st.stop()

@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)

client = get_client(api_key)

MODEL = "gemini-flash-lite-latest"


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(model=MODEL)


# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.markdown("## ✨ Gemini AI")

    st.markdown(
        '<p class="status">● System Online</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### ⚙️ Settings")

    st.write("**AI Model**")
    st.code(MODEL)

    st.write("**Powered by**")
    st.write("Google Gemini API")

    st.divider()

    if st.button("＋ New Conversation"):
        st.session_state.messages = []
        st.session_state.chat = client.chats.create(model=MODEL)
        st.rerun()

    st.divider()

    st.markdown("### 💡 About")
    st.caption(
        "An intelligent conversational assistant "
        "built using Python, Streamlit and Google Gemini."
    )

    st.markdown("### 🛠️ Technology")
    st.caption("Python • Streamlit • Gemini SDK")


# ---------------------------------
# MAIN HEADER
# ---------------------------------

st.markdown("""
<div class="hero">
    <h1>✨ Gemini AI Assistant</h1>
    <p>Your intelligent companion. Ask anything, explore everything.</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# WELCOME SCREEN
# ---------------------------------

if not st.session_state.messages:

    st.markdown("### 👋 Welcome! What can I help you with?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("💻 **Programming**\n\nLearn Python, Java and more.")

    with col2:
        st.info("🧠 **Knowledge**\n\nExplore science and technology.")

    with col3:
        st.info("✍️ **Creativity**\n\nGenerate ideas and content.")


# ---------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="🧑‍💻" if message["role"] == "user" else "✨"
    ):
        st.markdown(message["content"])


# ---------------------------------
# USER INPUT
# ---------------------------------

prompt = st.chat_input("Message Gemini...")

if prompt:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    # Generate Gemini response
    with st.chat_message("assistant", avatar="✨"):

        with st.spinner("Gemini is thinking..."):

            try:

                response = st.session_state.chat.send_message(prompt)

                answer = response.text or "No text response was generated."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")

                st.caption(
                    "Check your internet connection, API quota "
                    "or Gemini server availability."
                )


# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("""
<div class="footer">
    Built with ❤️ using Python and Google Gemini
</div>
""", unsafe_allow_html=True)
