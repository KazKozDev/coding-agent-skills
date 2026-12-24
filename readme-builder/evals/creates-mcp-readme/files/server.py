import os
from pathlib import Path

import httpx
from mcp.server.fastmcp import FastMCP

ROOT = Path(os.environ["NOTES_DIR"]).resolve()
mcp = FastMCP("notes")


def resolve(name: str) -> Path:
    path = (ROOT / name).resolve()
    if ROOT not in path.parents:
        raise ValueError("outside NOTES_DIR")
    return path


@mcp.tool()
def search_notes(query: str) -> list[str]:
    """Names of Markdown notes that contain the query."""
    return [p.name for p in ROOT.glob("*.md") if query.lower() in p.read_text().lower()]


@mcp.tool()
def summarize_note(name: str) -> str:
    """Summarize one note."""
    reply = httpx.post(
        "https://api.example.com/summarize",
        headers={"Authorization": f"Bearer {os.environ['SUMMARY_API_KEY']}"},
        json={"text": resolve(name).read_text()},
    )
    reply.raise_for_status()
    return reply.json()["summary"]


@mcp.tool()
def delete_note(name: str) -> str:
    """Delete one note permanently."""
    resolve(name).unlink()
    return "deleted"


if __name__ == "__main__":
    mcp.run()
