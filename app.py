from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

print("=== Prompt Experimenter ===\n")

# Choose assistant style
print("Choose assistant style:")
print("1. Helpful Assistant")
print("2. Strict Teacher")
print("3. Funny Teacher")
print("4. Coding Mentor")

style_choice = input("\nEnter choice (1-4): ")

# System prompt selection
if style_choice == "1":
    system_prompt = "You are a helpful assistant."

elif style_choice == "2":
    system_prompt = (
        "You are a strict teacher. "
        "Be clear, disciplined, and educational."
    )

elif style_choice == "3":
    system_prompt = (
        "You are a funny teacher. "
        "Use humor and simple examples."
    )

elif style_choice == "4":
    system_prompt = (
        "You are a coding mentor. "
        "Explain clearly and guide step by step."
    )

else:
    system_prompt = "You are a helpful assistant."

# Temperature
temperature = float(
    input("\nEnter temperature (0.0 to 1.0): ")
)

# Max tokens
max_tokens = int(
    input("\nEnter max tokens (50 to 500): ")
)

print("\nType 'exit' to quit.\n")

# Chat loop
while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("\nGoodbye!")
        break

    # API call
    response = client.chat.completions.create(
        model="deepseek/deepseek-chat-v3-0324",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True
    )

    print("\nAI: ", end="")

    full_reply = ""

    # Streaming response
    for chunk in response:

        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)
            full_reply += content

    print("\n")