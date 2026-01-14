# To run this code you need to install the following dependencies:
# pip install google-genai

import base64
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()


def generate():
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    model = "gemini-2.5-flash-lite"
    
    print("Type 'quit' to exit the chat.")
    history = []
    while True:
        user_input = input("user : ")
        if user_input.lower() == "quit":
            break

        # Append user message to history
        history.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_input)],
            )
        )

        # Keep only the last 5 exchanges (10 messages)
        if len(history) > 10:
            history = history[-10:]

        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_budget=0,
            ),
        )

        print("bot : ", end="", flush=True)
        bot_response_text = ""
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=history,
            config=generate_content_config,
        ):
            print(chunk.text, end="")
            bot_response_text += chunk.text
        print("\n")

        # Append bot response to history
        history.append(
            types.Content(
                role="model",
                parts=[types.Part.from_text(text=bot_response_text)],
            )
        )

if __name__ == "__main__":
    generate()
