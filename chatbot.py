import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
conversation_history = []

def chat(user_message):
    conversation_history.append({"role": "user", "parts": [{"text": user_message}]})
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=conversation_history
    )
    assistant_msg = response.text
    conversation_history.append({"role": "model", "parts": [{"text": assistant_msg}]})
    return assistant_msg

print("Chatbot démarré ! Tape 'quit' pour quitter.\n")
while True:
    user_input = input("Toi: ")
    if user_input.lower() == "quit":
        break
    print(f"Bot: {chat(user_input)}\n")