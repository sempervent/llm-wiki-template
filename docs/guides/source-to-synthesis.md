# Source → synthesis walkthrough

Tiny **complete** chains you can copy without touching production `wiki/` paths:

| Chain | Paths | Best for |
|-------|--------|----------|
| Text specimen | `examples/README.md` | First visit; no PDF tooling |
| PDF specimen | `wiki/source-notes/pdf-ingest-demo.md` + `wiki/concepts/pdf-to-markdown-ingest.md` | Real `ingest_pdf.py` output in-repo |

Both follow the same doctrine: **capture → cite → activate → route → validate → browse**.

Repo files above are not part of the published handbook nav; open them in Obsidian, your editor, or on GitHub beside this site.

## Roles

| | Template consumer | Template maintainer |
|---|-------------------|---------------------|
| Goal | Run a wiki for your domain | Improve handbook, scripts, CI |
| Primary surfaces | `wiki/`, `raw/`, Obsidian | above + `docs/`, `tests/`, `AGENTS.md` |
| Handbook | Optional reference | Required before changing contracts |
| Publication | You choose what syncs to GitHub; see [safe publishing](../operations/publishing.md#safe-publication) | Keeps `docs/` free of private evidence |

## A. Text chain (`examples/`)

Isolated under `examples/` — not validated as live wiki pages.

1. **Capture** — Read `examples/raw/processed/2026/mini-note.md` (processed excerpt).
2. **Cite** — `examples/wiki/mini-source-note.md` lists `source_ids` and activation targets.
3. **Activate** — `examples/wiki/mini-concept.md`, `mini-analysis.md`, `mini-comparison.md`.
4. **Route** — `examples/wiki/index.md`.
5. **Validate** — `make validate` (checks real `wiki/`, not `examples/`).
6. **Browse** — Open the example index in Obsidian or GitHub; handbook: `make docs-serve` and read this page.

**Automated:** link checkers, wiki strict validator, pytest. **Needs review:** claim wording, what to activate, what stays private.

## B. PDF chain (template demo)

Public demo PDF and extract already live in the repo.

1. **Capture** — `raw/inbox/pdf-ingest-demo.pdf` → processed `raw/processed/2026/pdf-ingest-demo.md`.  
   **Automated:** `uv run python scripts/ingest_pdf.py raw/inbox/pdf-ingest-demo.pdf` (text-only; PyMuPDF).  
   **Needs review:** extraction quality, page breaks, tables.
2. **Cite** — `wiki/source-notes/pdf-ingest-demo.md` with `source_ids` → raw paths. See [citations](../conventions/citations.md).
3. **Activate** — `wiki/concepts/pdf-to-markdown-ingest.md` documents the operator path and limits.
4. **Route** — Linked from template `wiki/` navigation (see `wiki/index.md`).
5. **Validate** — `make validate` or `make check` before commit.
6. **Browse** — Obsidian for vault pages; `make docs-serve` for [ingest workflow](../workflows/ingest.md).

To ingest **your** PDF: start at [Ingest — ingest a PDF](../workflows/ingest.md#ingest-a-pdf).

## Commands (copy-paste)

```bash
uv sync --all-groups
make validate          # after wiki edits
make docs-serve        # handbook preview (this site)
make check             # full CI parity
```

**Next:** [Ingest workflow](../workflows/ingest.md) · [Publishing & safety](../operations/publishing.md)