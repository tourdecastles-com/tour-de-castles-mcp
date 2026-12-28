#!/usr/bin/env python3
"""Offline documentation checks; no credentials, requests or billable calls."""
import json
import re
from pathlib import Path
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[1]

# Preserve the complete public distribution when packaging or merging updates.
REQUIRED_FILES = {
    ".cursor-plugin/plugin.json",
    ".github/workflows/docs.yml",
    ".gitignore",
    "AGENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE.md",
    "README.md",
    "SECURITY.md",
    "assets/logo.png",
    "docs/authentication.md",
    "docs/examples.md",
    "docs/pricing.md",
    "docs/registry.md",
    "docs/tools.md",
    "mcp.cursor.json",
    "mcp.json",
    "plugin.json",
    "scripts/validate.py",
    "server.json",
    "skills/tourdecastles/LICENSE",
    "skills/tourdecastles/SKILL.md",
    "skills/tourdecastles/references/client-setup.md",
    "skills/tourdecastles/references/credits.md",
    "skills/tourdecastles/references/examples.md",
    "skills/tourdecastles/references/governance.md",
    "skills/tourdecastles/references/mcp-and-tools.md",
    "skills/tourdecastles/references/public-intent-api.md",
    "skills/tourdecastles/references/resources.md",
    "skills/tourdecastles/references/route-building.md",
    "skills/tourdecastles/references/route-package.md",
}
missing = sorted(path for path in REQUIRED_FILES if not (ROOT / path).is_file())
assert not missing, ("Missing public distribution files", missing)
readme = (ROOT / "README.md").read_text()
assert readme.startswith("# Tour de Castles")
for badge in (
    "glama.ai/mcp/connectors/com.tourdecastles.app/tour-de-castles/badges/score.svg",
    "allmcps.com/api/badge/tour-de-castles",
    "weverlabs.com/directory/",
    "toolindex.org/badges/tour-de-castles-ada3036e.svg",
    "toolradar.com/api/badge/tour-de-castles",
    "cdn.aidirectori.es/ai-tools/badges/dark-mode.png",
):
    assert badge in readme, ("Missing directory badge", badge)
manifest = json.loads((ROOT / "server.json").read_text())
assert manifest["name"] == "com.tourdecastles.app/tour-de-castles"
assert len(manifest["description"]) <= 100
assert manifest["remotes"] == [{"type": "streamable-http", "url": "https://app.tourdecastles.com/mcp/me"}]
plugin = json.loads((ROOT / "plugin.json").read_text())
schema_base = "https://agent-plugins.org/schemas/1.0.0/"
assert plugin["$schema"] == schema_base + "plugin.schema.json"
assert plugin["name"] == "tour-de-castles"
assert re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", plugin["name"])
assert re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"])
assert f"Agent Plugin v{plugin['version']}" in readme
assert isinstance(plugin["description"], str) and 0 < len(plugin["description"]) <= 1024
assert plugin["license"] == "MIT"
assert plugin["repository"] == manifest["repository"]["url"]
assert set(plugin) == {"$schema", "name", "version", "description", "author",
                       "homepage", "repository", "license", "keywords"}
assert set(plugin["author"]) == {"name", "email", "url"}
assert all(isinstance(value, str) for value in plugin["author"].values())
assert all(isinstance(keyword, str) for keyword in plugin["keywords"])
connector = json.loads((ROOT / "mcp.json").read_text())
# Exact equality ensures one remote server, matching the registry manifest,
# with no fixed headers, embedded credentials or unresolved placeholders.
assert connector == {"$schema": schema_base + "mcp.schema.json",
                     "mcpServers": {plugin["name"]: manifest["remotes"][0]}}
# The native Cursor/Grok Build manifest explicitly overrides default MCP
# discovery, so hosts use their own transport syntax without duplicate servers.
cursor = json.loads((ROOT / ".cursor-plugin/plugin.json").read_text())
shared = {key: plugin[key] for key in ("name", "version", "description", "homepage",
                                       "repository", "license", "keywords")}
assert cursor == {
    **shared,
    "displayName": "Tour de Castles",
    "author": {key: plugin["author"][key] for key in ("name", "email")},
    "logo": "assets/logo.png",
    "category": "productivity",
    "tags": ["travel", "mcp", "heritage", "itinerary", "spain", "portugal"],
    "skills": "./skills/",
    "mcpServers": "./mcp.cursor.json",
}
assert (ROOT / cursor["skills"]).is_dir()
assert (ROOT / cursor["mcpServers"]).is_file()
native_mcp = json.loads((ROOT / cursor["mcpServers"]).read_text())
assert native_mcp == {"mcpServers": {plugin["name"]: {
    "type": "http", "url": manifest["remotes"][0]["url"]}}}
logo = (ROOT / cursor["logo"]).read_bytes()
assert logo.startswith(b"\x89PNG\r\n\x1a\n") and logo[12:16] == b"IHDR"
width = int.from_bytes(logo[16:20], "big")
height = int.from_bytes(logo[20:24], "big")
assert width == height and width > 0
assert not (ROOT / ".cursor-plugin/marketplace.json").exists()
package_files = [
    path for path in ROOT.rglob("*")
    if path.is_file() and ".git" not in path.relative_to(ROOT).parts
    and "__pycache__" not in path.relative_to(ROOT).parts
]
assert len(package_files) <= 1000
assert sum(path.stat().st_size for path in package_files) <= 20_000_000
skill_files = [path for path in package_files if path.name == "SKILL.md"]
assert 1 <= len(skill_files) <= 32
skill = ROOT / "skills/tourdecastles/SKILL.md"
assert skill_files == [skill]
body = skill.read_text()
assert body.startswith("---\n") and '\n---\n' in body
assert re.search(r'^name: tourdecastles\s*$', body, re.M)
assert re.search(r'^description:\s*\S', body.split("---\n", 2)[1], re.M)
skill_version = re.search(r'^  version: "([\d.]+)"$', body, re.M)
assert skill_version and f"Agent Skill v{skill_version.group(1)}" in readme
# The ChatGPT listing is a user-facing installation URL, never an MCP remote.
chatgpt_listing = "https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47"
for path in ("README.md", "AGENTS.md", "skills/tourdecastles/SKILL.md",
             "skills/tourdecastles/references/client-setup.md",
             "skills/tourdecastles/references/resources.md",
             "skills/tourdecastles/references/mcp-and-tools.md"):
    assert chatgpt_listing in (ROOT / path).read_text(), ("Missing ChatGPT listing", path)
assert manifest["remotes"][0]["url"] != chatgpt_listing
refs = set(re.findall(r'references/([a-z-]+\.md)', body))
# Guard the decision-policy regression without implying live connector success.
assert "## 2a. Discover the connected tool before choosing the workflow" in body
assert "does not prohibit documented" in body
assert "Last admission\nis distinct from closing time" in body
assert "without explicit approval" in body
# W10: execution evidence and next-action guards remain explicit.
for marker in (
    "## 2b. Execute, or report that execution is unavailable",
    "Tour de Castles API not called in this session",
    "catalogue\nnot queried",
    "https://app.tourdecastles.com/connect",
    "do not imply one-click installation",
):
    assert marker in body, ("Missing W10 execution rule", marker)
# Preserve input-safety rules and the payment boundary across releases.
for marker in (
    "Never\n  compose IDs",
    "empty search is a valid no-match result",
    "`arrive_by`, never both",
    "never with `castles_within_reach`",
    "`draft_plan_id` and `option`",
    "`build_route` first",
    "Never construct a candidate",
):
    assert marker in body, ("Missing input-safety rule", marker)
credit_doc = (skill.parent / "references/credits.md").read_text()
assert "planning tools do not charge via `accept_credits`" in credit_doc
assert "confirmation_required" in credit_doc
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
print(f"OK: registry and both plugin formats, one remote MCP per format, {len(refs)} skill references, relative Markdown links, package limits ({len(package_files)} files)")
