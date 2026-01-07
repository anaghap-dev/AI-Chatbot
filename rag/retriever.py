from sentence_transformers import SentenceTransformer
import faiss

# Load model and index
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("vector_store/index.faiss")

# Load original texts
with open("data/notes.txt", "r", encoding="utf-8") as f:
    texts = f.readlines()

def retrieve(query, k=2):
    query_embedding = model.encode([query])
    _, indices = index.search(query_embedding, k)
    return [texts[i] for i in indices[0]]
