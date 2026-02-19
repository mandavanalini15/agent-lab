from openai import OpenAI
import os

# Set your API key
client = OpenAI(api_key="API_KEY")

# Take user input
user_input = input("You: ")

# Send to LLM
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": user_input}
    ]
)

# Print response
print("AI:", response.choices[0].message.content)
