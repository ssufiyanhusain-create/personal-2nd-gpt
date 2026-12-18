import streamlit as st
from ollama import Client

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="C-GPT | Sufiyan AI",
    page_icon="🤖",
    layout="wide"
)

# =========================================================
# OLLAMA
# =========================================================

client = Client(host="http://localhost:11434")

MODEL_NAME = "deepseek-r1:1.5b"

# =========================================================
# CUSTOM DESIGN
# =========================================================

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background: #0b1120;
    }

    /* Hide default Streamlit menu */
    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        background: transparent;
    }

    /* Main title */
    .title {
        text-align: center;
        margin-top: 20px;
        margin-bottom: 5px;
    }

    .title h1 {
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 5px;
        background: linear-gradient(
            90deg,
            #8b5cf6,
            #3b82f6,
            #06b6d4
        );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 15px;
        margin-bottom: 30px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #070b14;
        border-right: 1px solid #1e293b;
    }

    .sidebar-title {
        font-size: 25px;
        font-weight: 700;
        color: white;
        margin-bottom: 3px;
    }

    .sidebar-text {
        color: #64748b;
        font-size: 13px;
        margin-bottom: 25px;
    }

    .model-card {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 20px;
    }

    .model-card-title {
        color: #e2e8f0;
        font-size: 13px;
        font-weight: 600;
    }

    .model-card-name {
        color: #38bdf8;
        font-size: 13px;
        margin-top: 5px;
    }

    .online {
        color: #22c55e;
        font-size: 12px;
        margin-top: 7px;
    }

    /* Buttons */
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        border: 1px solid #334155;
        background: #111827;
        color: #e2e8f0;
        font-weight: 600;
    }

    .stButton > button:hover {
        border-color: #6366f1;
        color: white;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 14px;
        margin-bottom: 12px;
        padding: 8px;
    }

    /* Chat input */
    [data-testid="stChatInput"] {
        border-radius: 14px;
    }

    /* Welcome box */
    .welcome {
        text-align: center;
        padding: 70px 20px 40px 20px;
    }

    .welcome-icon {
        font-size: 65px;
        margin-bottom: 10px;
    }

    .welcome h2 {
        color: #f8fafc;
        font-size: 28px;
        margin-bottom: 8px;
    }

    .welcome p {
        color: #94a3b8;
        font-size: 15px;
    }

    /* Suggestion cards */
    .suggestions {
        display: flex;
        justify-content: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-top: 20px;
    }

    .suggestion {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 12px 18px;
        color: #cbd5e1;
        font-size: 13px;
    }

    /* Footer */
    .my-footer {
        text-align: center;
        color: #475569;
        font-size: 12px;
        margin-top: 35px;
        margin-bottom: 10px;
    }

</style>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🤖 C-GPT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-text">Personal AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="model-card">
            <div class="model-card-title">🧠 AI MODEL</div>
            <div class="model-card-name">{MODEL_NAME}</div>
            <div class="online">● Ollama Online</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### ✨ Features")

    st.markdown("""
    - 💬 AI Chat
    - 🐍 Python Help
    - 🗄️ SQL Help
    - 📊 Data Analytics
    - 💻 Coding Assistance
    - 📚 Learning Support
    """)

    st.divider()

    st.caption("🔒 Runs locally using Ollama")
    st.caption("Created by SAYYED SUFIYANHUSAIN")

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
    <div class="title">
        <h1>✦ C-GPT</h1>
    </div>

    <div class="subtitle">
        Your Personal Local AI Assistant
    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# WELCOME SCREEN
# =========================================================


# =========================================================
# CHAT INPUT
# =========================================================

prompt = st.chat_input(
    "Message C-GPT..."
)

# =========================================================
# GENERATE RESPONSE
# =========================================================

if prompt:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("C-GPT is thinking..."):

            try:

                response = client.chat(
                    model=MODEL_NAME,
                    messages=st.session_state.messages
                )

                answer = response["message"]["content"]

                st.markdown(answer)

                # Save AI response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as error:

                st.error(
                    "❌ Could not connect to Ollama."
                )

                st.code(str(error))

# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="my-footer">
        C-GPT • Powered by Ollama + DeepSeek • Local AI
    </div>
    """,
    unsafe_allow_html=True
)