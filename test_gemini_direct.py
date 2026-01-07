import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

response = client.models.generate_content(
    model="models/gemini-flash-latest",
    contents="Explain recursion like I am 10 years old"
)

print(response.text)
