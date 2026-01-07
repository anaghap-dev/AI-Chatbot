import os
from dotenv import load_dotenv
from google import genai

from memory import load_history, save_turn
from rag.retriever import retrieve

# ----------------- SETUP -----------------
load_dotenv()

MODEL = "models/gemini-flash-latest"
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ----------------- CHATBOT -----------------
def main():
    print("🤖 Gemini Chatbot with Memory + MCP + RAG")
    print("Type 'exit' to quit\n")

    history = load_history()

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        # -------- RAG RETRIEVAL --------
        context_chunks = retrieve(user_input)
        context = "\n".join(context_chunks) if context_chunks else "No relevant context found."

        # -------- PROMPT (FIXED LOGIC) --------
        prompt = f"""
You are a helpful AI assistant.

Use the CONTEXT below if it is relevant.
If the context is insufficient or empty, answer using your general knowledge.

CHAT HISTORY:
{history}

CONTEXT:
{context}

USER QUESTION:
{user_input}
"""

        # -------- GEMINI CALL --------
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        answer = response.text.strip()
        print(f"\nBot: {answer}\n")

        # -------- SAVE MEMORY --------
        save_turn(user_input, answer)
        history += f"User: {user_input}\nBot: {answer}\n"


if __name__ == "__main__":
    main()
