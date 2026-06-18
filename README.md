# LLM API Experiments

A collection of Python scripts exploring the Anthropic Claude API — from batch prompt experiments to interactive multi-turn conversations.

## What It Does

Runs four experiments against Claude, each testing a different capability:

| Experiment | Prompt Type | Description |
|---|---|---|
| 1 | Factual / Definition | Explains supervised vs. unsupervised ML |
| 2 | Creative | Generates a haiku about neural network training |
| 3 | Reasoning | Computes the median of a list with step-by-step work |
| 4 | Coding | Writes a Python one-liner for finding top-5 words in a string |

Each experiment prints the prompt, Claude's response, and a token usage breakdown.

## Key Concepts Explored

- **Anthropic Messages API** — sending system prompts and user messages
- **Prompt caching** — the system prompt uses `cache_control: ephemeral`, so the first call writes it to Anthropic's cache and subsequent calls read it at ~10% of normal input cost
- **Token usage tracking** — reports input, output, cache write, and cache read tokens per call
- **Deterministic output** — `temperature=0.0` for reproducible results
- **Multi-turn conversations** — maintains a growing message history so Claude retains context across the full session

## Setup

1. Clone the repo
2. Install the Anthropic SDK:
   ```
   pip install anthropic
   ```
3. Add your API key to `API_Key.env`:
   ```
   your-anthropic-api-key-here
   ```

## Usage

**Run the batch experiments:**
```
python hw4_api.py
```

**Start an interactive chat session:**
```
python chat.py
```
Type messages and press Enter to chat. Claude retains the full conversation history across turns. Type `quit` or `exit` to end the session and see a token usage summary.

## Model

Defaults to `claude-haiku-4-5` (most cost-effective). To use a more capable model, change the `MODEL` variable in either script.

## Notes

- `API_Key.env` is gitignored — never commit your API key
- `max_tokens` is set to 512 per response
