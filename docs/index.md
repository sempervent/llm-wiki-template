# Handbook

Explains **how** to run the repo. **Do not** treat this site as the main workspace—that stays **`wiki/`** + **`raw/`** in Obsidian.

**Next:** open [Quickstart](quickstart.md).

## Task-first

| I want to… | Start here |
|------------|------------|
| **Ingest a PDF** or other evidence | [Ingest](workflows/ingest.md) |
| See capture → cite → validate → browse | [Source → synthesis walkthrough](guides/source-to-synthesis.md) |
| Publish safely | [Publishing handbook](operations/publishing.md) |

## Read order

1. [Quickstart](quickstart.md) — setup sequence
2. [Source → synthesis walkthrough](guides/source-to-synthesis.md) — worked specimens
3. [Architecture](architecture.md) — layers
4. [Obsidian](operations/obsidian.md) — vault settings
5. [Agent maintenance](operations/agent-maintenance.md) — agents (maintainers)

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
