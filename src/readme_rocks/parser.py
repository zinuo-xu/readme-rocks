"""Markdown AST analyzer for README files."""

from typing import Any

from markdown_it import MarkdownIt
from markdown_it.token import Token


def parse_markdown(content: str) -> tuple[list[Token], MarkdownIt]:
    """Parse markdown content into token AST.

    Args:
        content: Raw markdown string.

    Returns:
        Tuple of (tokens list, MarkdownIt instance).
    """
    md = MarkdownIt("commonmark", {"html": True, "breaks": False, "linkify": False})
    # Enable tables
    md.enable("table")
    tokens = md.parse(content)
    return tokens, md


def extract_titles(tokens: list[Token]) -> list[str]:
    """Extract all H1 titles from the AST."""
    titles: list[str] = []
    for token in tokens:
        if token.type == "inline":
            continue
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h1":
            if i + 1 < len(tokens) and tokens[i + 1].type == "inline":
                titles.append(tokens[i + 1].content.strip())
    return titles


def extract_description(tokens: list[Token]) -> str | None:
    """Extract the paragraph immediately after the first H1 title."""
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h1":
            # Look for the next paragraph after the heading
            for j in range(i + 1, min(i + 5, len(tokens))):
                if tokens[j].type == "inline" and not tokens[j].content.startswith("#"):
                    content = tokens[j].content.strip()
                    if content:
                        return content
            return None
    return None


def extract_code_blocks(tokens: list[Token]) -> list[dict[str, Any]]:
    """Extract code blocks with their language and content."""
    blocks: list[dict[str, Any]] = []
    for i, token in enumerate(tokens):
        if token.type == "fence":
            blocks.append({
                "language": token.info.strip() if token.info else "",
                "content": token.content,
                "position": i,
            })
        elif token.type == "code_block":
            blocks.append({
                "language": "",
                "content": token.content,
                "position": i,
            })
    return blocks


def extract_sections(tokens: list[Token]) -> list[dict[str, Any]]:
    """Extract document sections based on headings."""
    sections: list[dict[str, Any]] = []
    current_section: dict[str, Any] = {
        "title": "preamble",
        "level": 0,
        "start": 0,
        "end": 0,
        "tokens": [],
    }

    for i, token in enumerate(tokens):
        if token.type == "heading_open":
            # Finalize previous section
            if current_section:
                current_section["end"] = i
                current_section["tokens"] = tokens[current_section["start"]:i]

            level = int(token.tag[1])
            title = ""
            if i + 1 < len(tokens) and tokens[i + 1].type == "inline":
                title = tokens[i + 1].content.strip()
            current_section = {
                "title": title,
                "level": level,
                "start": i,
                "end": len(tokens),
                "tokens": [],
            }
            sections.append(current_section)
        elif token.type == "inline" and token.content.strip() and not sections:
            # Content before any heading
            current_section["tokens"].append(token)

    if current_section:
        current_section["end"] = len(tokens)
        current_section["tokens"] = tokens[current_section["start"]:]

    return sections


def has_toc(tokens: list[Token]) -> bool:
    """Detect if the README has a table of contents."""
    list_started = False
    list_items = 0
    found_heading_ref = False

    for token in tokens:
        if token.type == "bullet_list_open" or token.type == "ordered_list_open":
            list_started = True
            list_items = 0
        elif token.type == "list_item_open":
            list_items += 1
        elif token.type in ("bullet_list_close", "ordered_list_close"):
            if list_items >= 3:
                found_heading_ref = True
            list_started = False
            list_items = 0

    return found_heading_ref


def count_badges(tokens: list[Token]) -> int:
    """Count shield/badge images."""
    count = 0
    for token in tokens:
        if token.type == "inline":
            for child in token.children or []:
                if child.type == "image" and child.attrs:
                    src = child.attrs.get("src", "") or ""
                    if any(b in src for b in ["shields.io", "badge", "img?label", "logo="]):
                        count += 1
    return count


def has_table(tokens: list[Token]) -> bool:
    """Check if the document contains a table."""
    return any(t.type == "table_open" for t in tokens)
