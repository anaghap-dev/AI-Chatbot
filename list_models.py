import os
from dotenv import load_dotenv
from google import genai

# 🔑 Load .env into environment
load_dotenv()

# Debug (temporary)
print("API KEY LOADED:", bool(os.getenv("GOOGLE_API_KEY")))

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

for model in client.models.list():
    print(model.name)
