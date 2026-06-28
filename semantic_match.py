from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_score(job_description, candidate_text):

    jd_embedding = model.encode(
        job_description,
        convert_to_numpy=True
    )

    candidate_embedding = model.encode(
        candidate_text,
        convert_to_numpy=True
    )

    similarity = cosine_similarity(
        [jd_embedding],
        [candidate_embedding]
    )[0][0]

    return similarity * 100