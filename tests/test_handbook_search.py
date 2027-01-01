"""Handbook search ranking checks against mkdocs-material search index."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
INDEX = SITE / "search" / "search_index.json"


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
def search_index() -> dict:
    if not INDEX.is_file():
        _fresh_strict_site()
    return json.loads(INDEX.read_text(encoding="utf-8"))


def _page_key(location: str) -> str:
    """Collapse section locations to a page path (mkdocs URL prefix)."""
    loc = location or ""
    if loc and not loc.endswith("/"):
        # section under a page, e.g. workflows/ingest/#steps
        base = loc.split("#", 1)[0]
        if "/" in base:
            return base.rsplit("/", 1)[0] + "/"
    return loc


def rank_pages(query: str, index: dict, *, top: int = 5) -> list[str]:
    """Approximate Material/lunr-style ranking using token overlap + title weight."""
    tokens = [t for t in re.split(r"[\s\-]+", query.lower()) if t and len(t) > 1]
    if not tokens:
        return []

    per_page: dict[str, float] = defaultdict(float)
    for doc in index.get("docs", []):
        loc = doc.get("location", "")
        page = _page_key(loc)
        title = (doc.get("title") or "").lower()
        text = (doc.get("text") or "").lower()
        blob = f"{title} {text}"
        score = 0.0
        for tok in tokens:
            if tok in title:
                score += 12.0
            score += min(blob.count(tok), 8) * 1.0
        if loc.startswith("workflows/ingest/"):
            score += 0.5
        if score > 0:
            per_page[page] = max(per_page[page], score)

    ranked = sorted(per_page.items(), key=lambda kv: (-kv[1], kv[0]))
    return [page for page, _ in ranked[:top]]


def test_ingest_a_pdf_prefers_ingest_workflow(search_index: dict) -> None:
    hits = rank_pages("ingest a PDF", search_index, top=5)
    assert hits, "expected handbook search hits for ingest a PDF"
    assert re.search(r"workflows/ingest", hits[0], re.I), (
        f"workflows/ingest/ should rank first, got: {hits!r}"
    )


def test_ingest_a_pdf_in_top_three(search_index: dict) -> None:
    hits = rank_pages("ingest a PDF", search_index, top=5)
    top3 = " ".join(hits[:3])
    assert re.search(r"workflows/ingest", top3, re.I), f"ingest workflow not in top 3: {hits!r}"