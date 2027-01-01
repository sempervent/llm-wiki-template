"""Sanity checks for the examples/ source→synthesis specimen chain."""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"

CHAIN_FILES = [
    EXAMPLES / "raw/processed/2026/mini-note.md",
    EXAMPLES / "wiki/mini-source-note.md",
    EXAMPLES / "wiki/mini-concept.md",
    EXAMPLES / "wiki/mini-analysis.md",
    EXAMPLES / "wiki/mini-comparison.md",
    EXAMPLES / "wiki/index.md",
    EXAMPLES / "wiki/mini-log.md",
    EXAMPLES / "README.md",
]


@pytest.mark.parametrize("path", CHAIN_FILES, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_example_chain_files_exist(path: Path) -> None:
    assert path.is_file(), f"missing specimen file: {path}"


def test_example_source_note_links_to_raw() -> None:
    text = (EXAMPLES / "wiki/mini-source-note.md").read_text(encoding="utf-8")
    assert "mini-note.md" in text
    assert "mini-concept" in text
    assert "activation" in text.lower()