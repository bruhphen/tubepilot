"""Run with:  python -m unittest discover tests"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from metadata_parse import parse_metadata_json

SAMPLE = '{"titles": ["Hello"], "description": "d", "tags": ["ai"], "category_id": "28"}'


class TestParseMetadata(unittest.TestCase):
    def test_plain_json(self):
        meta = parse_metadata_json(SAMPLE)
        self.assertEqual(meta["titles"], ["Hello"])
        self.assertEqual(meta["privacy_status"], "private")

    def test_code_fenced_json(self):
        meta = parse_metadata_json(f"```json\n{SAMPLE}\n```")
        self.assertEqual(meta["category_id"], "28")

    def test_chatter_around_json(self):
        meta = parse_metadata_json(f"Here you go:\n{SAMPLE}\nHope it helps!")
        self.assertEqual(meta["tags"], ["ai"])

    def test_missing_titles_raises(self):
        with self.assertRaises(ValueError):
            parse_metadata_json('{"description": "no titles"}')

    def test_long_title_truncated(self):
        meta = parse_metadata_json('{"titles": ["' + "x" * 150 + '"]}')
        self.assertEqual(len(meta["titles"][0]), 100)


if __name__ == "__main__":
    unittest.main()
