
import streamlit as st
from main import load_faqs, build_index, get_answer

st.set_page_config(
    page_title="FAQ Knowledge Assistant",
    page_icon="F",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------- THEME & UI ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap');

:root {
    --bg: #FAF7F5;
    --surface: #FFFCFB;
    --surface-soft: #F7EEEF;
    --border: #EADDE0;
    --text: #463940;
    --muted: #88757E;
    --accent: #DDB6C2;
    --accent-dark: #805D6B;
    --plum: #59424B;
}

/* Main app */
.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

html, body, [class*="st-"] {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 900px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #F3EAE9;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--plum);
    font-family: 'Lora', serif;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: #65535B;
    line-height: 1.7;
}

/* Typography */
h1, h2, h3 {
    color: var(--plum);
}

h2, h3 {
    font-family: 'Lora', serif;
}

p {
    line-height: 1.7;
}

/* Hero */
.hero-card {
    position: relative;
    overflow: hidden;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 34px 32px;
    margin-bottom: 28px;
    box-shadow: 0 8px 30px rgba(89, 66, 75, 0.04);
}

.hero-card::after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    right: -65px;
    top: -75px;
    border-radius: 50%;
    background: #F5E7EA;
    opacity: 0.65;
}

.hero-top {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    position: relative;
    z-index: 1;
}

.brand-mark {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 38px;
    height: 38px;
    border-radius: 12px;
    background: var(--plum);
    color: white;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -1px;
}

.brand-name {
    color: var(--plum);
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 0.2px;
}

.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #F5E7EA;
    color: var(--accent-dark);
    border: 1px solid #EAD3DA;
    padding: 6px 11px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    margin-bottom: 13px;
}

.status-dot {
    width: 6px;
    height: 6px;
    background: #9A7181;
    border-radius: 50%;
}

.hero-title {
    font-family: 'Lora', serif;
    color: var(--plum);
    font-size: clamp(30px, 5vw, 43px);
    line-height: 1.2;
    font-weight: 600;
    letter-spacing: -1px;
    margin-bottom: 12px;
    position: relative;
    z-index: 1;
}

.hero-subtitle {
    color: var(--muted);
    font-size: 15px;
    line-height: 1.8;
    max-width: 560px;
    position: relative;
    z-index: 1;
}

/* Welcome section */
.section-eyebrow {
    color: var(--accent-dark);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.welcome-heading {
    font-family: 'Lora', serif;
    color: var(--plum);
    font-size: 24px;
    font-weight: 600;
    margin-bottom: 5px;
}

.welcome-description {
    color: var(--muted);
    font-size: 14px;
    margin-bottom: 20px;
}

/* Suggestion buttons */
div.stButton > button {
    background: var(--surface);
    color: var(--plum);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 13px 15px;
    min-height: 52px;
    font-size: 13px;
    font-weight: 600;
    text-align: left;
    transition: all 0.18s ease;
    box-shadow: 0 3px 12px rgba(89, 66, 75, 0.025);
}

div.stButton > button:hover {
    background: #F7EAED;
    color: var(--plum);
    border-color: #DDB6C2;
    transform: translateY(-1px);
}

div.stButton > button:focus {
    border-color: var(--accent-dark);
    box-shadow: 0 0 0 2px rgba(128, 93, 107, 0.12);
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 15px 16px;
    margin-bottom: 14px;
    box-shadow: 0 4px 14px rgba(89, 66, 75, 0.025);
}

div[data-testid="stChatMessage"] p {
    color: var(--text);
    font-size: 14px;
    line-height: 1.8;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #E4D1D7;
    border-radius: 18px;
    background: var(--surface);
    box-shadow: 0 5px 20px rgba(89, 66, 75, 0.04);
}

[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #A18D95;
}

/* Sidebar information card */
.sidebar-card {
    background: rgba(255, 252, 251, 0.75);
    border: 1px solid #EADDE0;
    border-radius: 16px;
    padding: 16px;
    margin: 10px 0 18px 0;
}

.sidebar-label {
    color: #9A7D89;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.sidebar-value {
    color: var(--plum);
    font-size: 24px;
    font-weight: 700;
}

.sidebar-caption {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
}

/* Divider and footer */
hr {
    border-color: var(--border);
}

.footer {
    text-align: center;
    color: #A18D95;
    font-size: 11px;
    line-height: 1.8;
    padding-top: 28px;
}

/* Mobile */
@media (max-width: 640px) {
    .block-container {
        padding-top: 1.2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero-card {
        padding: 25px 21px;
        border-radius: 20px;
    }

    .hero-title {
        font-size: 31px;
    }

    .hero-subtitle {
        font-size: 13px;
    }

    div[data-testid="stChatMessage"] {
        padding: 12px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------- CHAT HISTORY ----------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------- DATA ----------
faqs = load_faqs()
vectorizer, question_vectors = build_index(faqs)


# ---------- SIDEBAR ----------
with st.sidebar:

    st.markdown("""
    <div class="hero-top">
        <div class="brand-mark">F</div>
        <div class="brand-name">FAQ Assistant</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "Your knowledge companion for Artificial Intelligence, "
        "Machine Learning, Python and technology."
    )

    st.divider()

    st.markdown("### About the project")

    st.markdown("""
    <div class="sidebar-caption">
        An NLP-powered FAQ assistant that uses text preprocessing,
        TF-IDF vectorization and cosine similarity to find
        relevant answers from a curated knowledge base.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-card">
        <div class="sidebar-label">Knowledge base</div>
        <div class="sidebar-value">{len(faqs)}</div>
        <div class="sidebar-caption">Available questions and answers</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Conversation")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("pending_question", None)
        st.rerun()

    st.divider()

    st.caption("A simple NLP-powered FAQ chatbot")


# ---------- HERO HEADER ----------
st.html("""
<div class="hero-card">
    <div class="hero-top">
        <div class="brand-mark">F</div>
        <div class="brand-name">FAQ KNOWLEDGE ASSISTANT</div>
    </div>

    <div class="status-badge">
        <span class="status-dot"></span>
        AI-powered knowledge assistant
    </div>

    <div class="hero-title">Ask. Explore. Learn.</div>

    <div class="hero-subtitle">
        Find clear answers to your questions about AI, Python,
        machine learning and technology — all in one place.
    </div>
</div>
""")


# ---------- WELCOME SCREEN ----------
if not st.session_state.messages:

    st.html("""
    <div class="section-eyebrow">GET STARTED</div>
    <div class="welcome-heading">
        What would you like to know?
    </div>
    <div class="welcome-description">
        Select a suggested question or ask something of your own.
    </div>
    """)

    suggestions = [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is NLP?",
        "What is Python?"
    ]

    col1, col2 = st.columns(2)

    for i, question in enumerate(suggestions):

        column = col1 if i % 2 == 0 else col2

        with column:

            if st.button(
                question,
                key=f"suggestion_{i}",
                use_container_width=True
            ):
                st.session_state.pending_question = question
                st.rerun()


# ---------- CHAT HISTORY DISPLAY ----------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# ---------- USER INPUT ----------
user_question = st.chat_input(
    "Ask a question about AI, Python or technology..."
)

pending_question = st.session_state.get("pending_question")


# ---------- PROCESS QUESTION ----------
if user_question or pending_question:

    question = user_question if user_question else pending_question

    st.session_state.pop("pending_question", None)

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display user question
    with st.chat_message("user"):
        st.write(question)

    # Generate answer using existing NLP logic
    with st.spinner("Finding the best answer..."):

        answer = get_answer(
            question,
            faqs,
            vectorizer,
            question_vectors
        )

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    # Display assistant response
    with st.chat_message("assistant"):
        st.write(answer)

    st.rerun()


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    FAQ Knowledge Assistant<br>
    Built with Python, Streamlit and NLP
</div>
""", unsafe_allow_html=True)
