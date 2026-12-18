"""Output formatting: Markdown and JSON for checklist data."""

from __future__ import annotations

from .checklists import Checklist


def export_markdown(checklist: Checklist) -> str:
    """Export a checklist as Markdown string."""
    return checklist.to_markdown()


def export_json(checklist: Checklist) -> str:
    """Export a checklist as JSON string."""
    import json
    return json.dumps(checklist.to_json(), indent=2, ensure_ascii=False)


def save_markdown(checklist: Checklist, path: str) -> None:
    """Save checklist Markdown to a file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(export_markdown(checklist))


def save_json(checklist: Checklist, path: str) -> None:
    """Save checklist JSON to a file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(export_json(checklist))