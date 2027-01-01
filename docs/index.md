# Handbook

Explains **how** to run the repo. **Do not** treat this site as the main workspace—that stays **`wiki/`** + **`raw/`** in Obsidian.

**Next:** open [`quickstart.md`](quickstart.md).

## Task-first

| I want to… | Start here |
|------------|------------|
| **Ingest a PDF** or other evidence | [`workflows/ingest.md`](workflows/ingest.md) |
| See capture → cite → validate → browse | [`guides/source-to-synthesis.md`](guides/source-to-synthesis.md) |
| Publish safely | [`operations/publishing.md`](operations/publishing.md) |

## Read order

1. [`quickstart.md`](quickstart.md) — setup sequence
2. [`guides/source-to-synthesis.md`](guides/source-to-synthesis.md) — worked specimens
3. [`architecture.md`](architecture.md) — layers
4. [`operations/obsidian.md`](operations/obsidian.md) — vault settings
5. [`operations/agent-maintenance.md`](operations/agent-maintenance.md) — agents (maintainers)

## Rules (short)

- `wiki/index.md` — catalog; start navigation here.
- `wiki/log.md` — append-only.
- Ingest = capture **+** activation (`AGENTS.md`).
- `raw/processed/` — immutable; fix meaning in `wiki/` or new raw files.

## Commands

```bash
make sync
make validate
make check
```
