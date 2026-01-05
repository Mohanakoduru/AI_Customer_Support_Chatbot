import streamlit as st
from embeddings import load_faqs, create_embeddings, find_best_match
from chat import generate_answer
from moderation import is_safe

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Customer Support Bot",
    page_icon="💬",
    layout="centered"
)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- BACKGROUND + UI CSS ----------------
st.markdown("""
<style>
/* Fixed background image */
.stApp {
    background-image: url("https://images.unsplash.com/photo-1525182008055-f88b95ff7980");
    background-size: cover;
    background-attachment: fixed;
    background-position: center;
}

/* Dark overlay */
.overlay {
    background-color: rgba(15, 23, 42, 0.70);
    padding: 20px;
    border-radius: 20px;
    color: white;
}

/* Chat container */
.chat-container {
    max-height: 420px;
    overflow-y: auto;
    padding: 10px;
}

/* User bubble */
.chat-user {
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    color: white;
    padding: 12px 16px;
    border-radius: 16px 16px 4px 16px;
    margin: 10px 0 10px auto;
    max-width: 75%;
    width: fit-content;
    white-space: pre-wrap;
}

/* Bot bubble */
.chat-bot {
    background: #f9fafb;
    color: #111827;
    padding: 12px 16px;
    border-radius: 16px 16px 16px 4px;
    margin: 10px auto 10px 0;
    max-width: 75%;
    width: fit-content;
    box-shadow: 0 6px 20px rgba(0,0,0,0.18);
    white-space: pre-wrap;
}

/* Text area styling */
textarea {
    border-radius: 14px !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="overlay">
    <h2 style="text-align:center;">AI Customer Support Bot</h2>
    <p style="text-align:center; color:#e5e7eb;">
        Chat with your business knowledge instantly
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
faq_texts = load_faqs("data/faqs.txt")
faq_embeddings = create_embeddings(faq_texts)

# ---------------- CHAT DISPLAY ----------------
st.markdown("<div class='overlay chat-container'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"<div class='chat-user'>{msg['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div class='chat-bot'>{msg['content']}</div>",
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- INPUT FORM ----------------
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_area(
        "",
        placeholder="Type your message...\n",
        height=90
    )
    send = st.form_submit_button("Send")

# ---------------- HANDLE SEND ----------------
if send:
    user_input = user_input.strip()

    if not user_input:
        pass
    elif not is_safe(user_input):
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Unsafe content detected."
        })
    else:
        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Generate response
        context = find_best_match(user_input, faq_texts, faq_embeddings)
        answer = generate_answer(context, user_input)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    st.rerun()

# ---------------- FOOTER ----------------
st.markdown("""
<div style="text-align:center; margin-top:20px; color:#9ca3af;">
    Developed by @Mohan Koduru
</div>
""", unsafe_allow_html=True)