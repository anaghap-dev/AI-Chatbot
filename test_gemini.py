from llm.gemini import get_llm

llm = get_llm()
response = llm.invoke("Explain recursion like I am 10")
print(response.content)
