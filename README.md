# LLM Wiki Template

**Primary interface:** open this repo in **Obsidian** (vault = repo root or `wiki/`). **Primary corpus:** `wiki/` + `raw/`. **Primary law:** [`AGENTS.md`](AGENTS.md).

## First 10 minutes

```bash
# After "Use this template", substitute your fork URL for the clone line below.
git clone https://github.com/sempervent/llm-wiki-template.git
cd llm-wiki-template
uv sync --all-groups
```

1. Obsidian → open **`wiki/index.md`**
2. Open **`AGENTS.md`**
3. Edit any `wiki/` page (e.g. `wiki/concepts/llm-wiki-pattern.md`)
4. `make validate`

## Daily loop

| Step | Where |
|------|--------|
| Capture | `raw/` |
| Ground | `wiki/source-notes/` |
| Activate | canonical pages / hubs / comparisons (not source-note only) |
| Route | `wiki/index.md` + topic hubs |
| Record | `wiki/log.md` (append-only) |
| Check | `make validate` before commit |

## Layout

| Path | Role |
|------|------|
| `AGENTS.md` | Operating contract |
| `wiki/` | Synthesis |
| `raw/` | Immutable evidence |
| `docs/` | Handbook (optional public mirror via Pages) |
| `scripts/`, `templates/`, `examples/` | Tooling, scaffolds, specimens |

**Office / PDF → Markdown (optional):** install [Pandoc](https://pandoc.org/) locally, then `uv run python scripts/ingest_pandoc.py raw/inbox/file.docx` — writes `raw/processed/...` plus a `<slug>_media/` folder for Obsidian-friendly images. See [`docs/workflows/ingest.md`](docs/workflows/ingest.md).

## Commands

`just` mirrors `make` (same names).

```bash
make sync
make validate
make check      # validate + test + strict docs build
make docs-serve # local handbook only
```

**Next:** [`docs/quickstart.md`](docs/quickstart.md) → then [`docs/operations/obsidian.md`](docs/operations/obsidian.md).

## License

`LICENSE`.
