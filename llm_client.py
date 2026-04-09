import os
import json
from openai import OpenAI

# OpenRouter uses the OpenAI SDK — just swap base_url and api_key
def get_client() -> OpenAI:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENROUTER_API_KEY not set. "
            "Get your key at https://openrouter.ai and run:\n"
            "  export OPENROUTER_API_KEY=your_key_here"
        )
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

# Default model — easy to swap via env var
# DEFAULT_MODEL = os.environ.get("LLM_MODEL", "anthropic/claude-sonnet-4-5")
DEFAULT_MODEL = os.environ.get("LLM_MODEL", "openrouter/free")          # Router that picks free models automatically

def chat(system_prompt: str, user_prompt: str, json_mode: bool = False) -> str:
    """Single LLM call. Returns response text."""
    client = get_client()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    kwargs = {"model": DEFAULT_MODEL, "messages": messages, "max_tokens": 4000}
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    response = client.chat.completions.create(**kwargs)
    return response.choices[0].message.content

def parse_json_response(text: str) -> dict:
    """Safely parse JSON from LLM response, stripping markdown fences if present."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1])
    return json.loads(text)
