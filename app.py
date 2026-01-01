import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env file.")
    exit()

genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')
chat = model.start_chat(history=[])

print("--- AI Chatbot Initialized (Type 'exit' to stop) ---")

while True:
    user_input = input("\nYou: ")
  
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Goodbye!")
        break

    try:
    
        response = chat.send_message(user_input)

        print(f"AI: {response.text}")

    except Exception as e:
        print(f"Error: {e}")