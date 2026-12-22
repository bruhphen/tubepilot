"""Generate a YouTube script with Claude.

Usage:
  python generate_script.py "5 free AI tools nobody talks about"
  python generate_script.py "free AI video" --shorts
  python generate_script.py "my topic" --minutes 8 --tone funny

Saves the script to output/script.md
"""

import argparse
from pathlib import Path

from claude_client import ask_claude, log


def build_prompt(topic: str, minutes: int, tone: str, shorts: bool) -> str:
    if shorts:
        length = (
            "a YouTube Shorts script that can be spoken in under 55 seconds "
            "(about 130 words). Structure: 2-second hook, the payoff, "
            "one-line call to action."
        )
    else:
        length = (
            f"a YouTube video script of about {minutes} minutes spoken "
            f"(roughly {minutes * 140} words). Structure: strong 15-second "
            "hook, intro, 3-5 clear sections with scene/visual directions "
            "in [brackets], recap, and a call to action."
        )
    return (
        f"Write {length}\n"
        f"Topic: {topic}\n"
        f"Tone: {tone}. Simple, clear English. Short sentences that are "
        "easy to speak on camera. No fluff, no 'in today's video we will "
        "explore'. Output clean markdown only."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--minutes", type=int, default=5, help="Target length")
    parser.add_argument("--tone", default="energetic and friendly")
    parser.add_argument("--shorts", action="store_true", help="Shorts script")
    parser.add_argument("--out", default="output/script.md")
    args = parser.parse_args()

    log.info("Asking Claude for a script on: %s", args.topic)
    script = ask_claude(
        build_prompt(args.topic, args.minutes, args.tone, args.shorts), max_tokens=4000
    )

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(script, encoding="utf-8")
    print(f"Saved {out} ({len(script.split())} words)")


if __name__ == "__main__":
    main()
