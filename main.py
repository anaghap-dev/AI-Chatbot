from llm.gemini import GeminiLLM

llm = GeminiLLM()

print("Gemini Chatbot (type exit to quit)")

while True:
    user = input("You: ")
    if user.lower() in ("exit", "quit"):
        break

    reply = llm.generate(user)
    print("Bot:", reply)
