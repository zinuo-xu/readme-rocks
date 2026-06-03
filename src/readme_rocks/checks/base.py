"""Abstract base class for README quality checks."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.token import Token


@dataclass
class CheckResult:
    """Result of running a single quality check."""

    name: str
    description: str
    max_points: int
    score: int
    details: list[str] = field(default_factory=list)
    passed: bool = True


class BaseCheck(ABC):
    """Base class for all README quality checks."""

    name: str = ""
    description: str = ""
    max_points: int = 0

    @abstractmethod
    def run(self, content: str, ast: list[Token], md: MarkdownIt, **kwargs: Any) -> CheckResult:
        """Run the check against the README content and return a result."""
        ...


def get_headings(ast: list[Token]) -> list[tuple[int, str, int]]:
    """Extract all headings from the AST.

    Returns list of (level, text, token_index) tuples.
    """
    headings: list[tuple[int, str, int]] = []
    for i, token in enumerate(ast):
        if token.type == "heading_open":
            level = int(token.tag[1])  # h1 -> 1, h2 -> 2, etc.
            # The next inline token contains the text
            if i + 1 < len(ast) and ast[i + 1].type == "inline":
                text = ast[i + 1].content.strip()
                headings.append((level, text, i))
    return headings


def find_section_content(ast: list[Token], heading_text: str, level: int = 2) -> list[Token]:
    """Find tokens belonging to a section identified by heading text and level.

    Returns tokens from after the heading to the next heading of same or lower level.
    """
    start_idx = -1
    end_idx = len(ast)

    for i, token in enumerate(ast):
        if token.type == "heading_open" and token.tag == f"h{level}":
            if i + 1 < len(ast) and ast[i + 1].type == "inline":
                if heading_text.lower() in ast[i + 1].content.lower():
                    start_idx = i
                    break

    if start_idx == -1:
        return []

    for i in range(start_idx + 1, len(ast)):
        if ast[i].type == "heading_open" and int(ast[i].tag[1]) <= level:
            end_idx = i
            break

    return ast[start_idx:end_idx]


def count_code_blocks(ast: list[Token]) -> int:
    """Count fenced code blocks in the AST."""
    return sum(1 for t in ast if t.type == "fence")


def count_images(ast: list[Token]) -> list[str]:
    """Extract image URLs from inline tokens."""
    urls: list[str] = []
    for token in ast:
        if token.type == "inline":
            for child in token.children or []:
                if child.type == "image":
                    urls.append(child.attrs.get("src", ""))
    return urls


def count_links(ast: list[Token]) -> int:
    """Count markdown links in inline tokens."""
    count = 0
    for token in ast:
        if token.type == "inline":
            for child in token.children or []:
                if child.type == "link_open":
                    count += 1
    return count


def count_badges(ast: list[Token]) -> int:
    """Count badge-like images (shields.io or similar badge images)."""
    badges = 0
    for token in ast:
        if token.type == "inline":
            for child in token.children or []:
                if child.type == "image":
                    src = child.attrs.get("src", "") or ""
                    if any(domain in src for domain in ["shields.io", "badge.fury.io", "img.shields.io",
                                                         "badgen.net", "github.com"]):
                        badges += 1
    return badges


def find_toc(ast: list[Token]) -> bool:
    """Check if a Table of Contents is present."""
    for token in ast:
        if token.type == "inline":
            content = token.content.lower()
            if any(marker in content for marker in ["table of contents", "- [", "* [", "1. ["]) and \
               any(t.type == "heading_open" for t in ast):
                # Check it's in a section that looks like TOC
                return True
    return False


def get_text_content(ast: list[Token]) -> str:
    """Extract all text content from the AST."""
    parts: list[str] = []
    for token in ast:
        if token.type == "inline":
            parts.append(token.content)
    return "\n".join(parts)
