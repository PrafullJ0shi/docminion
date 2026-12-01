"""Read-only knowledge tools. Safe to unit-test without a model."""

from __future__ import annotations

from pathlib import Path

KNOWLEDGE = Path(__file__).resolve().parent.parent / "knowledge"


def list_docs() -> str:
    names = sorted(p.name for p in KNOWLEDGE.glob("*.md") if p.is_file())
    if not names:
        return "no documents"
    return "\n".join(names)


def read_doc(name: str) -> str:
    if not name or Path(name).name != name or not name.endswith(".md"):
        raise ValueError("name must be a *.md filename in the knowledge folder, without a path")
    path = (KNOWLEDGE / name).resolve()
    if path.parent != KNOWLEDGE.resolve() or not path.is_file():
        raise FileNotFoundError(f"unknown document: {name}")
    return path.read_text(encoding="utf-8")
