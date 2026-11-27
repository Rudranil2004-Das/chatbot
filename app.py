
import os
import streamlit as st
import html
from google import genai

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="NEXUS AI | Intelligent Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-flash-lite-latest"
)


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080B16;
    --panel: #101629;
    --panel2: #151D33;
    --purple: #8B5CF6;
    --cyan: #45D9E8;
    --text: #F4F5FF;
    --muted: #8994B0;
    --border: rgba(160,170,220,0.13);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% -15%, #252052 0%, transparent 45%),
        radial-gradient(ellipse at 100% 60%, #102C45 0%, transparent 40%),
        #080B16;
    color: var(--text);
}

.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1224, #10172A);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: #E8EAFA;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: white;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 1px;
    color: white;
}

.brand span {
    color: #A78BFA;
}

.brand-icon {
    display: inline-flex;
    width: 38px;
    height: 38px;
    background: linear-gradient(135deg,#8B5CF6,#36CFE5);
    border-radius: 12px;
    justify-content: center;
    align-items: center;
    margin-right: 8px;
    color: white;
}

.sidebar-caption {
    font-size: 10px;
    color: #8290B2;
    letter-spacing: 2px;
    margin: 5px 0 25px 47px;
}

.status-pill {
    display: inline-block;
    background: rgba(52,211,153,0.10);
    border: 1px solid rgba(52,211,153,0.22);
    color: #6EE7B7;
    border-radius: 30px;
    padding: 7px 12px;
    font-size: 11px;
    font-weight: 700;
}

.sidebar-heading {
    font-size: 10px;
    font-weight: 800;
    color: #74809F;
    letter-spacing: 2px;
    margin: 25px 0 12px;
}

.sidebar-card {
    background: rgba(255,255,255,0.045);
    border: 1px solid var(--border);
    padding: 15px;
    border-radius: 13px;
    margin-top: 10px;
}

.sidebar-card p {
    color: #98A5C0;
    font-size: 11px;
    line-height: 1.8;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 20%, rgba(139,92,246,.35), transparent 30%),
        linear-gradient(120deg,#171B36,#171D3C 55%,#122B43);
    border: 1px solid rgba(167,139,250,.22);
    border-radius: 24px;
    padding: 39px 42px;
    margin-bottom: 28px;
}

.hero:after {
    content: "✦";
    position: absolute;
    right: 70px;
    top: -90px;
    font-size: 320px;
    color: rgba(255,255,255,.035);
}

.hero-label {
    color: #AFA3FF;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.5px;
}

.hero h1 {
    color: white !important;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(34px,5vw,49px) !important;
    font-weight: 700 !important;
    line-height: 1.15;
    margin: 18px 0 12px;
}

.hero h1 span {
    background: linear-gradient(90deg,#B49AFF,#54DDEB);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #A8B1CD;
    font-size: 13px;
    line-height: 1.8;
    max-width: 540px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.12);
    padding: 8px 13px;
    border-radius: 30px;
    color: #D9D4FF;
    font-size: 10px;
    font-weight: 700;
    margin-top: 8px;
}

/* SECTION TITLES */

.section-label {
    color: #8792B2;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.section-title {
    color: #F5F5FF;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 23px;
    font-weight: 700;
}

.section-description {
    color: #8490AD;
    font-size: 12px;
    line-height: 1.8;
}

/* FEATURE CARDS */

.feature-card {
    background: linear-gradient(145deg,#141C32,#101729);
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 22px;
    min-height: 155px;
    transition: .2s;
}

.feature-card:hover {
    border-color: rgba(139,92,246,.5);
}

.feature-icon {
    font-size: 24px;
    margin-bottom: 15px;
}

.feature-title {
    color: #F1F2FF;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 7px;
}

.feature-text {
    color: #8995B0;
    font-size: 11px;
    line-height: 1.7;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: rgba(20,27,49,.88);
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 17px;
    margin-bottom: 13px;
}

[data-testid="stChatInput"] {
    background: #141B30;
    border: 1px solid rgba(167,139,250,.28);
    border-radius: 16px;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #8B5CF6;
    box-shadow: 0 0 18px rgba(139,92,246,.13);
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(100deg,#7654E9,#426BE7);
    color: white;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 11px;
    min-height: 43px;
    font-weight: 700;
    transition: .2s;
}

.stButton > button:hover {
    background: linear-gradient(100deg,#906AFF,#527FF5);
    color: white;
    border-color: #A78BFA;
    box-shadow: 0 5px 20px rgba(124,92,246,.2);
}

/* SIDEBAR BUTTONS */

[data-testid="stSidebar"] .stButton > button {
    background: #202A45;
    border: 1px solid #35415F;
}

/* INFO BOXES */

div[data-testid="stAlert"] {
    background: rgba(139,92,246,.09);
    border: 1px solid rgba(139,92,246,.22);
    border-radius: 13px;
    color: #D8D5FF;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #131B30;
    color: white;
    border: 1px solid #303B5A;
    border-radius: 10px;
}

/* DIVIDER */

hr {
    border-color: var(--border);
}

/* FOOTER */

.footer {
    text-align: center;
    border-top: 1px solid var(--border);
    padding-top: 25px;
    margin-top: 55px;
    color: #66728F;
    font-size: 11px;
}

.footer span {
    color: #A78BFA;
    font-weight: 800;
}

/* RESPONSIVE */

@media(max-width:700px) {
    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 25px;
    }

    .hero:after {
        right: -100px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. HTML HELPER
# ==========================================================

def render_html(content):
    content = "\n".join(
        line.lstrip() for line in content.splitlines()
    )
    st.markdown(content, unsafe_allow_html=True)


# ==========================================================
# 4. GEMINI CLIENT
# ==========================================================

api_key = (
    os.getenv("GOOGLE_API_KEY")
    or os.getenv("GEMINI_API_KEY")
)

if not api_key:
    st.error(
        "Gemini API key not found. Configure GOOGLE_API_KEY "
        "or GEMINI_API_KEY in your .env file."
    )
    st.stop()


@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)


client = get_client(api_key)


# ==========================================================
# 5. SESSION STATE
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model=MODEL
    )


# ==========================================================
# 6. SIDEBAR
# ==========================================================

with st.sidebar:

    render_html("""
    <div class="brand">
        <span class="brand-icon">✦</span>NEXUS<span>AI</span>
    </div>

    <div class="sidebar-caption">
        INTELLIGENCE REIMAGINED
    </div>

    <div class="status-pill">
        ● SYSTEM ONLINE
    </div>

    <div class="sidebar-heading">
        MODEL CONFIGURATION
    </div>
    """)

    st.markdown("**Active AI Model**")
    st.code(MODEL, language="text")

    st.caption("Powered by Google Gemini API")

    st.divider()

    if st.button(
        "＋  Start New Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.session_state.chat = client.chats.create(
            model=MODEL
        )

        st.rerun()

    st.divider()

    render_html("""
    <div class="sidebar-heading">
        ABOUT NEXUS
    </div>

    <div class="sidebar-card">

        <div style="font-size:20px;margin-bottom:10px;">
            ✨
        </div>

        <div style="
            color:white;
            font-size:13px;
            font-weight:700;
            margin-bottom:8px;
        ">
            Your AI thinking partner.
        </div>

        <p>
            A conversational AI workspace designed
            for programming, learning, research,
            creativity and everyday problem solving.
        </p>

    </div>

    <div class="sidebar-heading">
        TECHNOLOGY STACK
    </div>

    <div class="sidebar-card">
        <p>
            🐍 Python<br>
            ⚡ Streamlit<br>
            ✨ Google Gemini SDK<br>
            🧠 Generative AI
        </p>
    </div>
    """)


# ==========================================================
# 7. HERO
# ==========================================================

render_html("""
<div class="hero">

    <div class="hero-label">
        ✦ YOUR PERSONAL INTELLIGENCE SPACE
    </div>

    <h1>
        Think bigger.<br>
        <span>Ask anything.</span>
    </h1>

    <p>
        Meet your intelligent AI companion. Explore ideas,
        solve complex problems, write code, learn new skills
        and turn your imagination into reality.
    </p>

    <div class="hero-tag">
        POWERED BY GOOGLE GEMINI
    </div>

</div>
""")


# ==========================================================
# 8. WELCOME SCREEN
# ==========================================================

if not st.session_state.messages:

    render_html("""
    <div class="section-label">
        GET STARTED
    </div>

    <div class="section-title">
        What would you like to explore?
    </div>

    <div class="section-description">
        Choose a starting point or write your own message below.
    </div>

    <br>
    """)

    col1, col2, col3 = st.columns(3)

    features = [
        (
            col1,
            "💻",
            "Code & Development",
            "Debug code, build projects, understand programming concepts."
        ),
        (
            col2,
            "🧠",
            "Learn & Discover",
            "Explore technology, science, mathematics and new ideas."
        ),
        (
            col3,
            "✍️",
            "Create & Imagine",
            "Write content, brainstorm ideas and build something original."
        )
    ]

    for col, icon, title, description in features:

        with col:

            render_html(f"""
            <div class="feature-card">

                <div class="feature-icon">
                    {icon}
                </div>

                <div class="feature-title">
                    {title}
                </div>

                <div class="feature-text">
                    {description}
                </div>

            </div>
            """)

    st.write("")

    p1, p2, p3 = st.columns(3)

    with p1:
        if st.button(
            "Explain Python decorators",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Explain Python decorators with practical examples."
            )
            st.rerun()

    with p2:
        if st.button(
            "Build a project idea",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Suggest an impressive practical AI project."
            )
            st.rerun()

    with p3:
        if st.button(
            "Explore AI technology",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Explain the latest developments in AI technology."
            )
            st.rerun()


# ==========================================================
# 9. CHAT HISTORY
# ==========================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="🧑‍💻" if message["role"] == "user" else "✨"
    ):

        st.markdown(message["content"])


# ==========================================================
# 10. CHAT INPUT
# ==========================================================

prompt = st.chat_input(
    "Message Nexus AI... Ask anything."
)

if "pending_prompt" in st.session_state:

    prompt = st.session_state.pop("pending_prompt")


if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message(
        "user",
        avatar="🧑‍💻"
    ):

        st.markdown(prompt)

    with st.chat_message(
        "assistant",
        avatar="✨"
    ):

        with st.spinner("Nexus is thinking..."):

            try:

                response = st.session_state.chat.send_message(
                    prompt
                )

                answer = (
                    response.text
                    or "No text response was generated."
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )

                st.caption(
                    "Check your internet connection, "
                    "Gemini API quota or model availability."
                )


# ==========================================================
# 11. FOOTER
# ==========================================================

render_html("""
<div class="footer">

    BUILT WITH <span>♥</span> USING PYTHON & GOOGLE GEMINI

    <br><br>

    NEXUS AI · YOUR INTELLIGENCE WORKSPACE

</div>
""")
