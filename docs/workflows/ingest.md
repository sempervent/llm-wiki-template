---
search:
  boost: 10
---

# Ingest

**Task:** **ingest a PDF**, Word file, or other evidence — add files to `raw/`, ground them in **`wiki/source-notes/`**, then **activate** into synthesis (do not leave knowledge trapped in source-notes).

Walkthrough with specimens: [`guides/source-to-synthesis.md`](../guides/source-to-synthesis.md).

## Ingest a PDF

| Goal | Command | Output |
|------|---------|--------|
| Text only (fast) | `uv run python scripts/ingest_pdf.py raw/inbox/your-file.pdf` | `raw/processed/<year>/<slug>.md` |
| Markdown + images (Obsidian) | `uv run python scripts/ingest_pandoc.py raw/inbox/scan.pdf` | `.md` + `<slug>_media/` |

After capture: source-note → activate concept/analysis pages → update `wiki/index.md` → append `wiki/log.md` → `make validate`.

Demo chain in-repo: `wiki/source-notes/pdf-ingest-demo.md` (open in the repo; not shipped in this handbook).

## Steps

1. **Capture** — `raw/inbox/` → stable `raw/processed/...`; never rewrite old processed meaning; add new files instead.
2. **Source-note** — `wiki/source-notes/...` with `source_ids` → raw paths; add Evidence summary for high-leverage sources.
3. **Activate** — update canonical pages, hubs, comparisons, checklists as needed.
4. **Route** — `wiki/index.md` + hubs when navigation changes.
5. **Log + validate** — append `wiki/log.md` (`ingest`); `make validate`.

## PDF (text only)

Fast path when you only need page text (no figure extraction):

```bash
uv run python scripts/ingest_pdf.py raw/inbox/your-file.pdf
```

**Automated:** extraction path, frontmatter, processed file layout. **Review:** text quality, sensitive content before `git push`.

## PDF, Word, PowerPoint → Markdown + images (Obsidian)

Use **Pandoc** when you want Markdown **and** embedded images on disk next to the note (Obsidian shows them via relative paths).

**Install** `pandoc` on your machine (not a Python package). PDF conversion usually also needs **Poppler** (e.g. `brew install pandoc poppler` on macOS; `apt install pandoc poppler-utils` on Debian/Ubuntu).

```bash
uv run python scripts/ingest_pandoc.py raw/inbox/report.docx
uv run python scripts/ingest_pandoc.py raw/inbox/slides.pptx
uv run python scripts/ingest_pandoc.py raw/inbox/scan.pdf
```

Output:

- `raw/processed/<year>/<slug>.md` — YAML frontmatter + title + body
- `raw/processed/<year>/<slug>_media/` — images (`…/media/…` by Pandoc convention)

Open the `.md` in Obsidian from a vault rooted at the repo (or `wiki/` — prefer repo root so `raw/` paths resolve like the rest of the corpus).

If Pandoc fails on PDF, use `ingest_pdf.py` for text-only extraction, or fix Poppler/Pandoc and retry.

## Done

Stable raw paths; source-note; activation done or deferred; routing current; log appended; validation passes.

Checklist: `templates/ingest-checklist.md`.

**Next:** **`wiki/index.md`**, then `AGENTS.md` § Ingest.