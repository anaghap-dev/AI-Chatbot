import json
import os

MEMORY_FILE = "chat_history.json"


def load_history():
    """Load previous chat history from file"""
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_turn(user, assistant):
    """Save one conversation turn"""
    history = load_history()

    history.append({
        "user": user,
        "assistant": assistant
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
