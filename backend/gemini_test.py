import os
from dotenv import load_dotenv
from google import genai

# Load variables from .env
load_dotenv()

# Get the API key
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Create a chat with Gemini
chat = client.chats.create(
    model="gemini-3.6-flash"
)

# Send a test question
response = chat.send_message(
    "Give me one simple Python interview question."
)

# Print Gemini's answer
print(response.text)