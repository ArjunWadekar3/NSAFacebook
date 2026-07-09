import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

KNOWLEDGE_FILE = "knowledge/cpr_hospital.txt"

with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
    text = f.read()

# -----------------------------
# Chunking
# -----------------------------
chunk_size = 400
overlap = 80

chunks = []

start = 0

while start < len(text):

    end = start + chunk_size

    chunk = text[start:end]

    chunks.append(chunk)

    start += chunk_size - overlap

print(f"Total Chunks : {len(chunks)}")

# -----------------------------
# Create Embeddings
# -----------------------------
embeddings = model.encode(
    chunks,
    convert_to_numpy=True
)

embeddings = embeddings.astype("float32")

# -----------------------------
# Create FAISS Index
# -----------------------------
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

# -----------------------------
# Save
# -----------------------------
os.makedirs("database", exist_ok=True)

faiss.write_index(
    index,
    "database/index.faiss"
)

with open(
    "database/chunks.pkl",
    "wb"
) as f:

    pickle.dump(
        chunks,
        f
    )

print("Knowledge Base Created Successfully!")