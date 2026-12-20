
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load model once when this module is imported
_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    return _model


def calculate_similarity(resume_text, job_description):
    """
    Calculate semantic similarity using
    Sentence Transformer embeddings.
    """

    resume_text = str(resume_text or "")
    job_description = str(job_description or "")

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    model = get_model()

    # Generate embeddings
    embeddings = model.encode([
        resume_text,
        job_description
    ])

    # Compare the two embeddings
    similarity = cosine_similarity(
        embeddings[0:1],
        embeddings[1:2]
    )[0][0]

    # Convert to percentage-like score
    return round(float(similarity) * 100, 2)


if __name__ == "__main__":

    resume = """
    Python developer with machine learning
    and predictive modeling experience.
    """

    job_description = """
    AI engineer required for building
    predictive models using Python.
    """

    print(
        "Semantic Similarity:",
        calculate_similarity(resume, job_description),
        "%"
    )
