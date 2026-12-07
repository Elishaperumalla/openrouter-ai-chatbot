
import os
from dotenv import load_dotenv
from openrouter import OpenRouter

# Load environment variables
load_dotenv() 

API_KEY = os.getenv("OPENROUTER_API_KEY")
 
if not API_KEY:
    raise ValueError("OpenRouter API key not found!")

# Initialize OpenRouter
client = OpenRouter(api_key=API_KEY)

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. "
                   "Answer clearly and politely."
    }
]

print("=" * 45)
print("       MY AI CHATBOT")
print("=" * 45)
print("Type 'exit' to quit.\n")

try:
    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            response = client.chat.send(
                model="openai/gpt-4o-mini",
                messages=messages
            )

            bot_reply = response.choices[0].message.content

            print(f"\nBot: {bot_reply}\n")

            messages.append({
                "role": "assistant",
                "content": bot_reply
            })

        except Exception as e:
            print(f"Error: {e}\n")
            messages.pop()

finally:
    client.close()
