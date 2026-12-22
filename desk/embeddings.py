from functools import lru_cache

@lru_cache(maxsize=1)
def _model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def embed(text):
    return _model().encode(text, normalize_embeddings=True).tolist()

def similarity(a, b):  # vectors are unit length, so dot product = cosine
    return sum(x * y for x, y in zip(a, b))
