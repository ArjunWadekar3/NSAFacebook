import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# -----------------------------
# Resolve paths relative to THIS file, not the current working
# directory, so it works no matter where you launch app.py from.
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(BASE_DIR, "database", "index.faiss")
CHUNKS_PATH = os.path.join(BASE_DIR, "database", "chunks.pkl")

# -----------------------------
# Load Embedding Model
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Load FAISS Index
# -----------------------------
index = faiss.read_index(INDEX_PATH)

# -----------------------------
# Load Chunks
# -----------------------------
with open(CHUNKS_PATH, "rb") as f:
    chunks = pickle.load(f)

# Cosine-similarity threshold (0 = unrelated, 1 = identical).
# Must match the index type built by build_database.py (IndexFlatIP + normalized vectors).
SIMILARITY_THRESHOLD = 0.30


def search(query, top_k=3):

    # Generate embedding
    embedding = model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    # Normalize so inner product == cosine similarity
    faiss.normalize_L2(embedding)

    # Search
    scores, indices = index.search(embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        # Higher score = more similar. Drop weak matches only.
        if score < SIMILARITY_THRESHOLD:
            continue

        results.append(chunks[idx])

    if len(results) == 0:
        return ""

    return "\n\n".join(results)


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    while True:

        q = input("Question : ")

        if q.lower() == "exit":
            break

        print()
        print(search(q))
        print("-" * 70)
