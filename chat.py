from dotenv import load_dotenv
import os
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

history = []

while True:
    user_text = input("You: ")
    if user_text == "quit":
        break

    history.append({"role": "user", "parts": [{"text": user_text}]})
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=history,
    )
    reply = response.text
    history.append({"role": "model", "parts": [{"text": reply}]})
    print("Assistant:", reply)