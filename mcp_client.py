import requests

def fetch_from_mcp(user_query: str) -> str:
    try:
        response = requests.get(
            "http://127.0.0.1:8000/query",
            params={"q": user_query},
            timeout=3
        )
        data = response.json()
        return data["content"]
    except Exception:
        return ""
