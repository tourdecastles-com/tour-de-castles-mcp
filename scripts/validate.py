#!/usr/bin/env python3
"""Offline documentation checks; no credentials, requests or billable calls."""
import json
import re
from pathlib import Path
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "server.json").read_text())
assert manifest["name"] == "com.tourdecastles.app/tour-de-castles"
assert len(manifest["description"]) <= 100
assert manifest["remotes"] == [{"type": "streamable-http", "url": "https://app.tourdecastles.com/mcp/me"}]
skill = ROOT / "skills/tourdecastles/SKILL.md"
body = skill.read_text()
assert body.startswith("---\n") and '\n---\n' in body
assert re.search(r'^name: tourdecastles\s*$', body, re.M)
refs = set(re.findall(r'references/([a-z-]+\.md)', body))
assert len(refs) == 9, refs
for ref in refs:
    assert (skill.parent / "references" / ref).is_file(), ref
for path in ROOT.rglob("*.md"):
    for target in re.findall(r'\]\(([^\s)]+)\)', path.read_text()):
        if "://" in target or target.startswith(("#", "mailto:", "/")):
            continue
        target = unquote(target.split("#", 1)[0])
        if target:
            assert (path.parent / target).exists(), (path, target)
print(f"OK: manifest, {len(refs)} skill references, relative Markdown links")
