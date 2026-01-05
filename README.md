# AI Customer Support Bot

A modern AI-powered customer support chatbot that answers business FAQs using
semantic search and a WhatsApp-style chat interface.

---

## 🚀 Features

- 💬 WhatsApp-style chat UI (user & bot bubbles)
- ⌨️ Enter = Send, Shift + Enter = New line
- 🧠 Semantic search using local embeddings (no paid APIs)
- ⚡ Fast LLM responses via Groq (free tier)
- 🛡️ Basic content moderation
- 🎨 Modern UI with fixed background and transparent overlay
- 🔄 Chat auto-clears when app is closed or refreshed
- 🏢 Works for any business (restaurant, shop, service, etc.)

---

## 🧩 Tech Stack

- Python
- Streamlit
- sentence-transformers (local embeddings)
- Groq API (LLaMA 3.1)
- scikit-learn
- HTML + CSS (custom UI styling)

---

## 📁 Project Structure

```text
ai_customer_support_bot/
│
├── app.py                 # Streamlit app (UI + chat logic)
├── chat.py                # LLM response generation (Groq)
├── embeddings.py          # Semantic search logic
├── moderation.py          # Input safety checks
├── data/
│   └── faqs.txt           # Business knowledge base
├── requirements.txt
├── .env                   # API keys (not committed)
└── README.md
