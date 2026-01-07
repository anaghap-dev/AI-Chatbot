def search_tool(query: str) -> str:
    """
    Simulated search tool (like Reddit / Google).
    """
    fake_data = {
        "python": "Python is a popular programming language.",
        "agentic ai": "Agentic AI systems can reason, use tools, and maintain memory.",
        "reddit": "Reddit is a social discussion platform with communities."
    }

    for key in fake_data:
        if key in query.lower():
            return fake_data[key]

    return "No relevant search results found."
 