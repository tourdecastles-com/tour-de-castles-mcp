#!/usr/bin/env python3
"""Build complete host-specific installation archives from one canonical source."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
README = """# Tour de Castles
Travel planning in Spain and Portugal with public evidence and an authorized Personal MCP connector. Installation does not grant authorization or spending consent. See the [integration guide](https://tourdecastles.com/for-agents/), [pricing](https://tourdecastles.com/pricing/) and [publisher repository](https://github.com/tourdecastles-com/tour-de-castles-mcp). The hosted remote service is separate from the MIT-licensed package.
"""

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def cursor_config():
    portable = json.loads((ROOT / "plugin.json").read_text())
    remote = json.loads((ROOT / "mcp.json").read_text())["mcpServers"]
    if len(remote) != 1 or portable["name"] not in remote:
        raise ValueError("Expected exactly one canonical connector")
    endpoint = remote[portable["name"]]
    if set(endpoint) != {"type", "url"} or endpoint["type"] != "streamable-http":
        raise ValueError("Unexpected portable connector contract")
    shared = {key: portable[key] for key in ("name", "version", "description", "homepage",
                                           "repository", "license", "keywords")}
    manifest = {
        **shared, "displayName": "Tour de Castles",
        "author": {"name": portable["author"]["name"]},
        "logo": "assets/logo.png", "category": "productivity",
        "tags": ["travel", "mcp", "heritage", "itinerary", "spain", "portugal"],
        "skills": "./skills/", "mcpServers": "./mcp.cursor.json",
    }
    return manifest, {"mcpServers": {portable["name"]: {"type": "http", "url": endpoint["url"]}}}

def build(out):
    out = out.resolve()
    if out == ROOT or ROOT in out.parents:
        raise ValueError("Build outside the source checkout")
    if out.exists() and any(out.iterdir()):
        raise ValueError("Use a new empty output directory")
    out.mkdir(parents=True, exist_ok=True)
    source_skill = ROOT / "skills" / "tourdecastles"
    inputs = [source_skill, ROOT / "assets", ROOT / "LICENSE.md",
              ROOT / "plugin.json", ROOT / "mcp.json"]
    for entry in inputs:
        if entry.is_symlink() or (entry.is_dir() and any(p.is_symlink() for p in entry.rglob("*"))):
            raise ValueError(f"Unexpected symlink in source: {entry.name}")
    inventory = {}
    for format_name in ("portable", "cursor"):
        target = out / format_name
        target.mkdir()
        shutil.copytree(source_skill, target / "skills" / source_skill.name)
        shutil.copy2(ROOT / "LICENSE.md", target)
        (target / "README.md").write_text(README, encoding="utf-8")
        if format_name == "portable":
            for name in ("plugin.json", "mcp.json"):
                shutil.copy2(ROOT / name, target)
        else:
            (target / ".cursor-plugin").mkdir()
            manifest, remote = cursor_config()
            (target / ".cursor-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
            (target / "mcp.cursor.json").write_text(json.dumps(remote, indent=2) + "\n")
            shutil.copytree(ROOT / "assets", target / "assets")
        files = sorted(p for p in target.rglob("*") if p.is_file())
        if any(p.is_symlink() for p in target.rglob("*")):
            raise ValueError("Unexpected symlink in package")
        archive = out / f"tour-de-castles-{format_name}.zip"
        with ZipFile(archive, "w") as z:
            for path in files:
                info = ZipInfo(path.relative_to(target).as_posix(), (1980, 1, 1, 0, 0, 0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, path.read_bytes())
        with ZipFile(archive) as z:
            if z.testzip() is not None or len(z.namelist()) != len(files):
                raise ValueError("Invalid archive")
            if any(z.read(p.relative_to(target).as_posix()) != p.read_bytes() for p in files):
                raise ValueError("Archive differs from scanned package")
        inventory[format_name] = {"archive_sha256": digest(archive),
                                  "files": {p.relative_to(target).as_posix(): digest(p) for p in files}}
    (out / "package-inventory.json").write_text(json.dumps(inventory, indent=2) + "\n")
    return inventory

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    for name, info in build(args.out).items():
        print(f"{name}: {len(info['files'])} files, archive SHA-256 {info['archive_sha256']}")
