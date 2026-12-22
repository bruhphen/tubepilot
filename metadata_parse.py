"""Pure helpers for parsing Claude's metadata JSON (unit-testable)."""

import json


def parse_metadata_json(text: str) -> dict:
    """Parse the JSON Claude returns, tolerating markdown code fences."""
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`").strip()
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    # If the model added chatter around the JSON, keep the outermost object.
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("No JSON object found in Claude's reply.")
    metadata = json.loads(cleaned[start : end + 1])

    if not metadata.get("titles"):
        raise ValueError("Metadata JSON has no 'titles' list.")
    metadata.setdefault("description", "")
    metadata.setdefault("tags", [])
    metadata.setdefault("category_id", "22")
    metadata.setdefault("privacy_status", "private")
    metadata.setdefault("publish_at", None)
    # YouTube limits: title 100 chars, tags total 500 chars.
    metadata["titles"] = [t[:100] for t in metadata["titles"]]
    return metadata
