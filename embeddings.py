from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")

def load_faqs(file_path):
    """
    Load FAQ lines from a text file
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def create_embeddings(texts):
    """
    Create vector embeddings for FAQ texts
    """
    return model.encode(texts)

def find_best_match(question, faq_texts, faq_embeddings):
    """
    Find most relevant FAQ using cosine similarity
    """
    question_embedding = model.encode([question])
    similarities = cosine_similarity(question_embedding, faq_embeddings)[0]
    best_index = np.argmax(similarities)
    return faq_texts[best_index]
