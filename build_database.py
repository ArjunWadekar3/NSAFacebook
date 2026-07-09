import json
import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# -----------------------------
# Paths relative to this script, so it works from any working directory
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE_DIR, "knowledge", "cpr_hospital.json")
DB_DIR = os.path.join(BASE_DIR, "database")

# -----------------------------
# Load Embedding Model
# -----------------------------
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Load JSON Knowledge
# -----------------------------
if not os.path.exists(JSON_PATH):
    raise FileNotFoundError(
        f"Could not find {JSON_PATH}\n"
        f"Create a 'knowledge' folder next to build_database.py and place "
        f"cpr_hospital.json inside it."
    )

with open(JSON_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

chunks = []

# -----------------------------
# Hospital Info
# -----------------------------
hospital = data["hospital"]

chunks.append(
    f"""
Hospital Name:
{hospital['full_name']}

Hospital Type:
{hospital['type']}

Address:
{hospital['address']}

City:
{hospital['city']}

State:
{hospital['state']}

Country:
{hospital['country']}

Description:
{hospital['description']}
"""
)

# -----------------------------
# Services
# -----------------------------
chunks.append(

    "Hospital Services:\n"

    + "\n".join(data["services"])
)

# -----------------------------
# Departments
# -----------------------------
chunks.append(

    "Departments:\n"

    + "\n".join(data["departments"])
)

# -----------------------------
# Contact
# -----------------------------
contact = data["contact"]

chunks.append(
    f"""
Phone:
{contact['phone']}

Email:
{contact['email']}

Website:
{contact['website']}
"""
)

# -----------------------------
# Timings
# -----------------------------
timings = data["timings"]

chunks.append(
    f"""
Emergency:
{timings['emergency']}

OPD:
{timings['opd']}
"""
)

# -----------------------------
# FAQ
# -----------------------------
for faq in data["faq"]:

    chunks.append(
        f"""
Question:
{faq['question']}

Answer:
{faq['answer']}
"""
    )

print()

print("Chunks Created :", len(chunks))

# -----------------------------
# Generate Embeddings
# -----------------------------
print()

print("Generating Embeddings...")

embeddings = model.encode(
    chunks,
    convert_to_numpy=True,
    show_progress_bar=True
)

embeddings = embeddings.astype(np.float32)

# Normalize so we can use inner-product (cosine similarity) search.
# search.py expects this exact setup - keep both in sync.
faiss.normalize_L2(embeddings)

# -----------------------------
# Build FAISS (cosine similarity via normalized inner product)
# -----------------------------
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

# -----------------------------
# Save
# -----------------------------
os.makedirs(DB_DIR, exist_ok=True)

faiss.write_index(
    index,
    os.path.join(DB_DIR, "index.faiss")
)

with open(
    os.path.join(DB_DIR, "chunks.pkl"),
    "wb"
) as f:

    pickle.dump(chunks, f)

print()

print("Knowledge Base Created Successfully!")
print(f"Database saved in {DB_DIR}")
