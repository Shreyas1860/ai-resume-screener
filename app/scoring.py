# app/scoring.py
"""
Text representation and scoring utilities.
Provides TF-IDF baseline and SBERT-based embedding scoring.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List
import numpy as np

# You may change the model name for accuracy vs speed tradeoff
# Note: sentence-transformers will download the model on first run
try:
    from sentence_transformers import SentenceTransformer
    EMBED_MODEL = SentenceTransformer("all-MiniLM-L6-v2")
except Exception:
    EMBED_MODEL = None

def tfidf_rank(resumes_texts: List[str], job_text: str):
    """
    Fit TF-IDF on resumes + job text, return cosine similarity between each resume and the job.
    Returns a numpy array of scores aligned with resumes_texts.
    """
    vect = TfidfVectorizer(stop_words="english", ngram_range=(1,2), max_df=0.85)
    corpus = [t if t is not None else "" for t in resumes_texts] + [job_text or ""]
    X = vect.fit_transform(corpus)
    resume_vecs = X[:-1]
    job_vec = X[-1]
    scores = cosine_similarity(resume_vecs, job_vec.reshape(1, -1)).flatten()
    return scores

def embed_rank(resumes_texts: List[str], job_text: str):
    """
    Compute SBERT embeddings and return cosine similarity scores.
    Requires sentence-transformers; raises if model not available.
    """
    if EMBED_MODEL is None:
        raise RuntimeError("SentenceTransformer model not loaded. Install sentence-transformers.")
    texts = [t if t is not None else "" for t in resumes_texts] + [job_text or ""]
    emb = EMBED_MODEL.encode(texts, show_progress_bar=False, convert_to_numpy=True)
    resume_embs = emb[:-1]
    job_emb = emb[-1].reshape(1, -1)
    scores = cosine_similarity(resume_embs, job_emb).flatten()
    return scores

def skill_overlap_score(required_skills: List[str], candidate_skills: List[str]):
    """
    Fraction of required skills present in candidate (0.0 - 1.0).
    If no required_skills provided, returns 0.0.
    """
    if not required_skills:
        return 0.0
    req = {s.lower() for s in required_skills}
    cand = {s.lower() for s in (candidate_skills or [])}
    if not req:
        return 0.0
    return len(req & cand) / len(req)

def combined_score(text_score: float, skill_score: float, w_text: float = 0.7, w_skill: float = 0.3):
    return float(w_text * text_score + w_skill * skill_score)
