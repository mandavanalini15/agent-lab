import os
import sys
from openai import OpenAI, APIError, RateLimitError

# Set your API key - recommendation: use os.getenv("OPENAI_API_KEY") for security
client = OpenAI(api_key="API_KEY")

def start_chat():
    # 1. Added System Prompt
    messages = [
        {"role": "system", "content": "You are a helpful and witty AI assistant."}
    ]

    print("--- AI Chat Initialized (Type 'quit' or 'exit' to stop) ---")

    # 2. Added Loop
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ["quit", "exit"]:
                print("Goodbye!")
                break
            
            if not user_input:
                continue

            messages.append({"role": "user", "content": user_input})

            # 3. Added Streaming and Error Handling
            print("AI: ", end="", flush=True)
            
            stream = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                stream=True  # Enables streaming
            )

            full_response = ""
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_response += content

            # Save the AI's response to memory for the next turn
            messages.append({"role": "assistant", "content": full_response})
            print() 

        except RateLimitError:
            print("\n[ERROR]: Quota exceeded or rate limit hit. Check your OpenAI billing/credits.")
            break
        except APIError as e:
            print(f"\n[ERROR]: An OpenAI API error occurred: {e}")
            break
        except KeyboardInterrupt:
            print("\nSession ended by user.")
            break
        except Exception as e:
            print(f"\n[ERROR]: An unexpected error occurred: {e}")
            break

if __name__ == "__main__":
    start_chat()