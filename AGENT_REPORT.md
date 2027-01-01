# Wave 2 agent report (SAPIENTIA)

Portfolio brief: LLM Wiki Template P1 — source→synthesis walkthrough, ingest search, safe publishing, placeholder fixes.

**Branch:** `docs-portfolio-wave2-2027`

## Verification

```bash
make check
```

## Deliverables

- [`docs/guides/source-to-synthesis.md`](docs/guides/source-to-synthesis.md) — text + PDF specimen chains; automated vs review steps
- Ingest workflow ranks first for query `ingest a PDF` (`tests/test_handbook_search.py`)
- Consumer/maintainer and safe publication sections in handbook
- README clone example uses `sempervent/llm-wiki-template` with fork note

Copy for baseline artifacts: `sempervent-baseline-artifacts/wave2/sapientia/AGENT_REPORT.md`.