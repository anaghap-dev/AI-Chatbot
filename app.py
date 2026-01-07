from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from google import genai

from memory import load_history, save_turn
from rag.retriever import retrieve

load_dotenv()

MODEL = "models/gemini-flash-latest"
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    history = load_history()

    # ---------- RAG ----------
    context_chunks = retrieve(user_input)

    if context_chunks:
        context = "\n".join(context_chunks)
        instruction = "Use the context to answer."
    else:
        context = "No relevant context found."
        instruction = "Answer using your general knowledge."

    prompt = f"""
You are a helpful assistant.

CHAT HISTORY:
{history}

CONTEXT:
{context}

INSTRUCTION:
{instruction}

USER QUESTION:
{user_input}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    answer = response.text.strip()

    save_turn(user_input, answer)

    return jsonify({"reply": answer})

if __name__ == "__main__":
    app.run(debug=True)
