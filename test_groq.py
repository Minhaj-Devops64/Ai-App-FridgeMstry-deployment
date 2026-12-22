from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")
else:
    client = Groq(api_key=api_key)

    models = client.models.list()

    print("Groq API connected successfully!")

    for model in models.data:
        if "qwen" in model.id.lower():
            print("Available model:", model.id)
