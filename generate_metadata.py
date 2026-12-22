"""Generate YouTube title options, description, and tags with Claude.

Usage:
  python generate_metadata.py "I tried free AI video generation"

Saves output/metadata.json — edit it, then upload_video.py uses it.
"""

import argparse
import json
import sys
from pathlib import Path

from claude_client import ask_claude, log
from metadata_parse import parse_metadata_json

PROMPT = """You are a YouTube growth expert. For a video about "{topic}", return ONLY valid JSON (no markdown fences) with exactly these keys:
- "titles": list of 10 title options, each under 60 characters, varied styles (curiosity, number, how-to, bold claim). No clickbait lies.
- "description": a ready-to-paste description: 2-line hook, what the viewer learns, timestamps placeholder lines, and 3-5 hashtags at the end.
- "tags": list of 15 search tags, lowercase, no '#' symbol.
- "category_id": YouTube category id as a string ("22" People & Blogs, "27" Education, "28" Science & Technology, "24" Entertainment). Pick the best fit."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--out", default="output/metadata.json")
    args = parser.parse_args()

    log.info("Asking Claude for metadata on: %s", args.topic)
    text = ask_claude(PROMPT.format(topic=args.topic), max_tokens=2000)
    try:
        metadata = parse_metadata_json(text)
    except (ValueError, json.JSONDecodeError) as exc:
        sys.exit(f"Could not parse Claude's reply ({exc}). Just run it again.")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {out}")
    print(f"Top title: {metadata['titles'][0]}")


if __name__ == "__main__":
    main()
