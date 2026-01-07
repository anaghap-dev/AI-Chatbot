from fastapi import FastAPI

app = FastAPI()

# Fake external knowledge (like Reddit / docs)
FAKE_KB = {
    "recursion": "Recursion is when a function calls itself to solve smaller parts of a problem.",
    "python": "Python is a high-level programming language known for simplicity.",
    "gemini": "Gemini is Google's family of AI models."
}

@app.get("/query")
def query_mcp(q: str):
    q = q.lower()
    for key in FAKE_KB:
        if key in q:
            return {
                "source": "mcp_server",
                "content": FAKE_KB[key]
            }

    return {
        "source": "mcp_server",
        "content": "No external info found."
    }
