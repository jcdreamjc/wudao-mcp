"""Prevent drift between the public landing page, readme and server metadata."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


class CatalogTests(unittest.TestCase):
    def test_router_preserves_default_and_documents_both_wrappers(self):
        for path in ("README.md", "llms.txt", "index.html", "skills/wudao-stock-data/SKILL.md"):
            content = (ROOT / path).read_text(encoding="utf-8")
            self.assertIn("?profile=router", content)
            self.assertIn("discover_tools", content)
            self.assertIn("call_tool", content)
            self.assertIn("?profile=review_lite", content)
        metadata = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["remotes"][0]["url"], "https://stock.quicktiny.cn/api/mcp")

    def test_tool_names_and_write_counts(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8").split("## Tools")[1].split("\n## ")[0]
        names = re.findall(r"^- `([a-z_]+)`:", readme, re.M)
        html = (ROOT / "index.html").read_text(encoding="utf-8").split('<div class="tools">')[1].split("REST fallback")[0]
        page_names = re.findall(r"<code[^>]*>([a-z_]+)</code>", html)
        self.assertCountEqual(names, page_names)
        self.assertEqual(len(names), len(set(names)))
        counts = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))["_meta"]["io.modelcontextprotocol.registry/publisher-provided"]
        self.assertEqual(len(names), counts["readOnlyToolCount"] + counts["writeToolCount"])
        self.assertEqual(readme.count("(writes)"), counts["writeToolCount"])
        self.assertEqual(counts["readOnly"], counts["writeToolCount"] == 0)
