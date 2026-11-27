
import streamlit as st
from main import load_faqs, build_index, get_answer

st.set_page_config(
    page_title="FAQ Assistant | CodeAlpha",
    page_icon="F",
    layout="centered"
)

# ---------- CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Lora:wght@500;600;700&display=swap');

html, body, [class*="st-"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #FAF7F5;
    color: #463940;
}

[data-testid="stSidebar"] {
    background-color: #F3EAE9;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: #65535B;
}

.hero-card {
    background-color: #FFFCFB;
    border: 1px solid #EADDE0;
    padding: 30px;
    border-radius: 22px;
    margin-bottom: 25px;
}

.hero-title {
    font-family: 'Lora', serif;
    color: #59424B;
    font-size: 36px;
    font-weight: 600;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #88757E;
    font-size: 15px;
    line-height: 1.7;
}

.status-badge {
    background-color: #F5E7EA;
    color: #805D6B;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    display: inline-block;
    margin-bottom: 14px;
}

div[data-testid="stChatMessage"] {
    background-color: #FFFCFB;
    border: 1px solid #EADDE0;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
}

.stChatInput textarea {
    background-color: #FFFCFB !important;
}

div.stButton > button {
    background-color: #E8C5CF;
    color: #59424B;
    border: 1px solid #DDB6C2;
    border-radius: 12px;
    padding: 10px 15px;
    font-weight: 600;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background-color: #DFB5C2;
    border-color: #D3A3B2;
    color: #49343D;
}

h1, h2, h3 {
    color: #59424B;
}

hr {
    border-color: #EADDE0;
}

.footer {
    text-align: center;
    color: #A18D95;
    font-size: 12px;
    padding-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# ---------- CHAT HISTORY INITIALIZATION ----------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------- DATA ----------
faqs = load_faqs()
vectorizer, question_vectors = build_index(faqs)


# ---------- SIDEBAR ----------
with st.sidebar:

    st.markdown("## FAQ Assistant")

    st.markdown(
        "Ask questions about Artificial Intelligence, "
        "Machine Learning, Python and technology."
    )

    st.divider()

    st.markdown("### About this project")

    st.write(
        "This chatbot uses NLP preprocessing and "
        "TF-IDF similarity matching to find relevant answers "
        "from its FAQ knowledge base."
    )

    st.divider()

    st.markdown("### Knowledge base")

    st.write(f"Available FAQs: {len(faqs)}")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("pending_question", None)
        st.rerun()


# ---------- HEADER ----------
st.markdown("""
<div class="hero-card">
    <div class="status-badge">FAQ Knowledge Assistant</div>
    <div class="hero-title">Ask. Explore. Learn.</div>
    <div class="hero-subtitle">
        Your simple assistant for questions about AI, Python,
        machine learning and technology.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------- WELCOME SCREEN / SUGGESTIONS ----------
if not st.session_state.messages:

    st.markdown("### Start a conversation")

    st.caption("Choose a question below, or write your own.")

    suggestions = [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is NLP?",
        "What is Python?",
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


# ---------- DISPLAY CHAT HISTORY ----------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# ---------- USER INPUT ----------
user_question = st.chat_input(
    "Ask about AI, Python or technology..."
)

pending_question = st.session_state.get("pending_question")


# ---------- PROCESS QUESTION ----------
if user_question or pending_question:

    question = (
        user_question
        if user_question
        else pending_question
    )

    st.session_state.pop("pending_question", None)

    # Save and display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate answer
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
    Built as part of the CodeAlpha AI Internship
</div>
""", unsafe_allow_html=True)
