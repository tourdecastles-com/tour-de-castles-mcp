"""Canonical source locations used by validation, evaluation and distribution."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "tourdecastles"
SKILL_FILE = SKILL_DIR / "SKILL.md"

def skill_file(source=ROOT):
    return source / SKILL_FILE.relative_to(ROOT)
