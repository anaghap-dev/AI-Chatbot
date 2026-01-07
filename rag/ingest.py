from sentence_transformers import SentenceTransformer
import faiss
import os

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load knowledge file
with open("data/notes.txt", "r", encoding="utf-8") as f:
    texts = f.readlines()

# Create embeddings
embeddings = model.encode(texts)

# Create FAISS index
index = faiss.IndexFlatL2(len(embeddings[0]))
index.add(embeddings)

# Save index
os.makedirs("vector_store", exist_ok=True)
faiss.write_index(index, "vector_store/index.faiss")

print("✅ RAG index created successfully")
