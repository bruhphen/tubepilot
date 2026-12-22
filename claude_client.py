"""Shared Claude helper for TubePilot scripts.

One place for: API key checks with friendly errors, logging, and
turning API failures into messages a beginner can act on.
"""

import logging
import os
import sys

from anthropic import Anthropic, APIError, AuthenticationError
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger("tubepilot")

MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5")


def ask_claude(prompt: str, max_tokens: int = 4000) -> str:
    """Send one prompt to Claude and return the text reply."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key.startswith("sk-ant-..."):
        sys.exit(
            "ANTHROPIC_API_KEY is not set.\n"
            "1. Copy .env.example to .env\n"
            "2. Paste your key from https://console.anthropic.com into .env\n"
            "3. Run the command again."
        )
    client = Anthropic(api_key=api_key)
    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
    except AuthenticationError:
        sys.exit("Claude rejected the API key. Check ANTHROPIC_API_KEY in .env.")
    except APIError as exc:
        sys.exit(f"Claude API error: {exc}\nCheck your balance at console.anthropic.com.")
    return "".join(b.text for b in response.content if b.type == "text")
