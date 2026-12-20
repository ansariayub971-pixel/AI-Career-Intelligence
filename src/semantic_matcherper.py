"""Lightweight semantic-like text overlap. No model download at application startup.

This score is intentionally treated as supporting evidence, not a probability
that a candidate will be hired.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_semantic_similarity(resume_text, job_description):
    resume_text = str(resume_text or "").strip()
    job_description = str(job_description or "").strip()
    if not resume_text or not job_description:
        return 0.0
    try:
        matrix = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True).fit_transform([resume_text, job_description])
        # Cosine similarity can overstate fit for generic wording; damp it.
        raw = float(cosine_similarity(matrix[0:1], matrix[1:2])[0, 0]) * 100
        return round(min(100.0, raw), 2)
    except ValueError:
        return 0.0
