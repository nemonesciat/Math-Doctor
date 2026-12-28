"""Basic distribution hygiene, not a substitute for manual review."""
import json, re, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent

class Distribution(unittest.TestCase):
    def test_links(self):
        for p in ROOT.glob("*.md"):
            for href in re.findall(r"\]\(([^)#]+)\)",p.read_text(encoding="utf8")):
                if ":" not in href:
                    self.assertTrue((ROOT/href).is_file(),(p.name,href))

    def test_portable_evidence(self):
        for p in ROOT.glob("*.jsonl"):
            if p.name.startswith("rerun"):continue
            for n,line in enumerate(p.read_text(encoding="utf8").splitlines()):
                self.assertIsInstance(json.loads(line),dict)
                if re.search(r"(?i)([a-z]:[\\/]+users[\\/]|/home/|github_pat_|bearer [a-z0-9]{16,}|-----BEGIN .*PRIVATE KEY)",line):
                    self.fail(f"Review {p.name} row {n+1} for local identifiers")

    def test_inventory(self):
        tools=json.loads((ROOT/"tools.json").read_text(encoding="utf8"))
        readme=(ROOT/"README.md").read_text(encoding="utf8")
        for tool in tools:
            self.assertIn("| "+tool["name"]+" |",readme)
        self.assertEqual(len({tool["name"] for tool in tools}),9)
