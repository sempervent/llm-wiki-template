"""Handbook HTML fences must render as real code blocks after a strict MkDocs build."""

from __future__ import annotations

import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
INDEX_HTML = SITE / "index.html"
ARCHITECTURE_HTML = SITE / "architecture" / "index.html"

INLINE_BASH_FENCE = re.compile(r"<p>\s*<code>\s*bash\b", re.I)
INLINE_MERMAID_FENCE = re.compile(r"<p>\s*<code>\s*mermaid\b", re.I)


class _PreTextParser(HTMLParser):
    """Collect visible text inside each <pre> block."""

    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._chunks: list[str] = []
        self.blocks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "pre":
            self._depth += 1
            if self._depth == 1:
                self._chunks = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "pre" and self._depth:
            self._depth -= 1
            if self._depth == 0:
                self.blocks.append("".join(self._chunks))

    def handle_data(self, data: str) -> None:
        if self._depth:
            self._chunks.append(data)


def _pre_texts(html: str) -> list[str]:
    parser = _PreTextParser()
    parser.feed(html)
    return parser.blocks


def _fresh_strict_site() -> None:
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "render_taxonomy_doc.py")],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--clean", "--strict"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )


@pytest.fixture(scope="module")
def handbook_html() -> tuple[str, str]:
    _fresh_strict_site()
    return (
        INDEX_HTML.read_text(encoding="utf-8"),
        ARCHITECTURE_HTML.read_text(encoding="utf-8"),
    )


def test_home_commands_example_is_fenced_code_block(handbook_html: tuple[str, str]) -> None:
    index_html, _ = handbook_html
    command_blocks = [
        text
        for text in _pre_texts(index_html)
        if "make sync" in text and "make validate" in text and "make check" in text
    ]
    assert command_blocks, "site/index.html Commands example must be a <pre> code block, not an inline <code> span"
    assert not INLINE_BASH_FENCE.search(index_html), "site/index.html still contains an inline bash fence"


def test_architecture_mermaid_is_custom_fence(handbook_html: tuple[str, str]) -> None:
    _, architecture_html = handbook_html
    assert re.search(r'<pre class="mermaid">', architecture_html), (
        "architecture mermaid fence must emit Material's mermaid <pre>"
    )
    mermaid_blocks = [text for text in _pre_texts(architecture_html) if "flowchart TB" in text]
    assert mermaid_blocks, "architecture mermaid source must live in a <pre> block"
    assert not INLINE_MERMAID_FENCE.search(architecture_html), (
        "architecture mermaid source is still rendered as inline code"
    )
