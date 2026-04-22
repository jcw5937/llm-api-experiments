import anthropic
import os

with open(os.path.join(os.path.dirname(__file__), "API_Key.env")) as f:
    api_key = f.read().strip()

client = anthropic.Anthropic(api_key=api_key)

MODEL = "claude-haiku-4-5"   # most cost-effective model; swap to claude-opus-4-7 with more credits

# A shared system prompt — marked with cache_control so repeated requests
# can read it from cache rather than re-sending it as input tokens.
SYSTEM_PROMPT = """You are a knowledgeable AI assistant for a university AI course.
Answer questions clearly and concisely. When providing code examples, keep them brief.
Always be accurate."""

EXPERIMENTS = [
    {
        "label": "Factual / Definition",
        "prompt": "What is the difference between supervised and unsupervised machine learning?",
    },
    {
        "label": "Creative",
        "prompt": "Write a short haiku (3 lines) about training a neural network.",
    },
    {
        "label": "Reasoning",
        "prompt": (
            "I have a list of numbers: [3, 1, 4, 1, 5, 9, 2, 6]. "
            "What is the median? Show your work step by step."
        ),
    },
    {
        "label": "Coding",
        "prompt": (
            "Write a Python one-liner that returns the five most common words "
            "in a string called `text`, ignoring case."
        ),
    },
]


def separator(char="=", width=72):
    print(char * width)


def display_result(label, prompt, response):
    separator()
    print(f"  EXPERIMENT: {label}")
    separator("-")
    print(f"  PROMPT:\n  {prompt}\n")
    separator("-")
    print("  RESPONSE:")
    for block in response.content:
        if block.type == "text":
            # Indent each line of the response for readability
            for line in block.text.splitlines():
                print(f"  {line}")
    separator("-")
    u = response.usage
    cache_created = getattr(u, "cache_creation_input_tokens", 0) or 0
    cache_read    = getattr(u, "cache_read_input_tokens", 0) or 0
    print("  TOKEN USAGE & METADATA")
    print(f"    Model:                {response.model}")
    print(f"    Stop reason:          {response.stop_reason}")
    print(f"    Input tokens:         {u.input_tokens:>6}  (full-price, uncached)")
    print(f"    Cache write tokens:   {cache_created:>6}  (~1.25x cost, written this call)")
    print(f"    Cache read tokens:    {cache_read:>6}  (~0.10x cost, served from cache)")
    print(f"    Output tokens:        {u.output_tokens:>6}")
    total = u.input_tokens + cache_created + cache_read + u.output_tokens
    print(f"    Total tokens:         {total:>6}")
    separator()
    print()


def main():
    separator()
    print(f"  ANTHROPIC API EXPERIMENTS  |  HW4  |  Model: {MODEL}")
    separator()
    print()

    for i, exp in enumerate(EXPERIMENTS, 1):
        print(f"  Running experiment {i}/{len(EXPERIMENTS)}: {exp['label']} ...")

        response = client.messages.create(
            model=MODEL,
            max_tokens=512,
            temperature=0.0,  # deterministic output for testing; increase for more creativity
            # cache_control on the system prompt: the first call writes this
            # prefix to Anthropic's cache; subsequent calls read it at ~10% cost.
            system=[{
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }],
            messages=[{"role": "user", "content": exp["prompt"]}],
        )

        display_result(exp["label"], exp["prompt"], response)

    separator()
    print("  All experiments complete.")
    separator()


if __name__ == "__main__":
    main()
