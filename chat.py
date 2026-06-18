import anthropic
import os

with open(os.path.join(os.path.dirname(__file__), "API_Key.env")) as f:
    api_key = f.read().strip()

client = anthropic.Anthropic(api_key=api_key)

MODEL = "claude-haiku-4-5"

SYSTEM_PROMPT = "You are a helpful assistant. Be concise and clear."


def separator(char="=", width=72):
    print(char * width)


def chat():
    messages = []  # grows with each turn: [{"role": ..., "content": ...}, ...]
    total_input = 0
    total_output = 0

    separator()
    print("  MULTI-TURN CHAT  |  Model:", MODEL)
    print("  Type 'quit' or 'exit' to end the session.")
    separator()
    print()

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            break

        # Append user turn to history
        messages.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model=MODEL,
            max_tokens=512,
            system=SYSTEM_PROMPT,
            messages=messages,
        )

        assistant_text = response.content[0].text

        # Append assistant turn so the next call includes full context
        messages.append({"role": "assistant", "content": assistant_text})

        total_input += response.usage.input_tokens
        total_output += response.usage.output_tokens

        print(f"\nClaude: {assistant_text}\n")

    separator()
    print(f"  Session ended  |  Turns: {len(messages) // 2}")
    print(f"  Total input tokens:  {total_input}")
    print(f"  Total output tokens: {total_output}")
    separator()


if __name__ == "__main__":
    chat()
