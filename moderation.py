def is_safe(text):
    banned_words = [
        "hate", "kill", "bomb", "terror", "abuse", "sex", "violence"
    ]
    text_lower = text.lower()
    return not any(word in text_lower for word in banned_words)
