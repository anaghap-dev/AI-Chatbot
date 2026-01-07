import requests

def reddit_search(query, limit=5):
    url = f"https://www.reddit.com/search.json?q={query}&limit={limit}"
    headers = {
        "User-Agent": "agentic-ai-bot/1.0"
    }

    res = requests.get(url, headers=headers, timeout=10)
    data = res.json()

    results = []
    for item in data["data"]["children"]:
        results.append(item["data"]["title"])

    return results
