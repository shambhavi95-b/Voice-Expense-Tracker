from google import genai
from dotenv import load_dotenv
import os

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

print("Connecting to Gemini...")

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Say hello in one sentence."
)

print("SUCCESS!")
print(response.text)