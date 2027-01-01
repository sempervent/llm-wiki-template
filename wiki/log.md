# Wiki log

Append-only chronological record. New entries go at the **bottom**. Heading format is validated by `scripts/validate_wiki.py`.

---

## [2026-04-17] policy | Initialize template wiki

- Seeded `wiki/` with example pages demonstrating taxonomy and linking.
- Established `raw/processed/2026/example-llm-wiki-note.md` as immutable demo source.
- Documented conventions in `AGENTS.md` and `docs/`.

---

## [2026-04-17] ingest | Example LLM Wiki note

- Filed demo raw source at `raw/processed/2026/example-llm-wiki-note.md`.
- Added source-note [`source-notes/example-llm-wiki-note.md`](source-notes/example-llm-wiki-note.md) and linked from [`concepts/llm-wiki-pattern.md`](concepts/llm-wiki-pattern.md).

---

## [2026-04-17] query | What is the LLM Wiki pattern?

- Answer captured in [`analyses/why-synthesis-layer.md`](analyses/why-synthesis-layer.md) with pointers to concepts and comparisons.

---

## [2026-04-17] lint | Template validation pass

- Ran `validate_wiki.py` with `--strict`; fixed index and link set for demo pages.
---

## [2026-04-17] ingest | PDF to markdown ingest

- Added `scripts/ingest_pdf.py` (PyMuPDF) and `pymupdf` dependency; documented in `docs/workflows/ingest.md` and `README.md`.
- Demo: `raw/inbox/pdf-ingest-demo.pdf` → `raw/processed/2026/pdf-ingest-demo.md`.
- New wiki pages: `concepts/pdf-to-markdown-ingest.md`, `source-notes/pdf-ingest-demo.md`; updated `index.md` and `concepts/llm-wiki-pattern.md`.
---

## [2026-04-18] policy | Dev UX: dependency groups, Makefile, docs validation, optional pre-commit

- Split **runtime** vs **docs** vs **dev** dependencies in `pyproject.toml`; CI uses `uv sync --frozen --all-groups`.
- Added `Makefile` targets (`validate`, `test`, `docs-serve`, `docs-build`, `bootstrap`, taxonomy render/check).
- Added `scripts/validate_docs_links.py`, `mkdocs.yml` `strict: true`, generated `docs/reference/page-taxonomy.md` via `scripts/render_taxonomy_doc.py`.
- Optional scripts: `wiki_search.py`, `wiki_wikilinks.py`, `intake_inbox.py`; `.pre-commit-config.yaml` + dev dependency `pre-commit`.
- Extended `AGENTS.md` (query workflow example, example lint policy) and handbook pages (`docs/operations/validation.md`, Dataview notes in frontmatter conventions).
---

## [2026-04-18] policy | Add justfile mirroring Makefile

- Added `justfile` with recipes matching `Makefile` (`just validate`, `just docs-serve`, etc.); documented in `README.md` and handbook index/quickstart.
---

## [2026-04-18] policy | AGENTS: ingest activation + routing (downstream abstraction)

- Revised `AGENTS.md` with capture+activation ingest, evidence-summary guidance, artifact table, structural vs integration quality, canonicalization, hubs, derivative artifacts, evidence routing, and generic claim/entity/sensitive-raw rules.
- Added `docs/operations/agents-downstream-abstraction.md`; linked from agent-maintenance and ingest workflow; regenerated `docs/reference/page-taxonomy.md`.
---

## [2026-04-18] refactor | Remove downstream AGENTS snapshot from template

- Deleted `AGENTS-smartfarmwiki.md` (private/downstream reference); template stays self-contained.
- Rewrote `docs/operations/agents-downstream-abstraction.md` as maintainer guidance only—no local fork artifact required; updated `agent-maintenance.md` link text.
---

## [2026-04-18] policy | Template neutrality: fork abstraction wording

- Tightened `docs/operations/agents-downstream-abstraction.md` “omitted” list to remove sector-specific jargon; kept the same intent in generic language.
- `AGENTS.md` entity-first rule: “sites” → “locations” for neutral reading.
---

## [2026-04-18] refactor | Obsidian-first onboarding and operations tightening

- Rewrote onboarding and operator docs (README, docs home, quickstart, architecture, Obsidian, workflows, agent maintenance) to make Obsidian/local-first operation explicit and reduce ceremony.
- Updated command ergonomics: documented `uv sync --all-groups`; added `make check` / `just check` for a full local run.
- Improved templates for capture→activation behavior and routing prompts; upgraded examples into a small end-to-end chain (raw -> source-note -> concept -> analysis -> comparison -> index/log specimen).
---

## [2026-04-18] policy | Correction: clean summary for Obsidian-first refactor

- Correction to prior refactor log entry: shell command substitution inserted validator output into the body. Use this entry as the canonical summary.
- Rewrote README/docs onboarding for Obsidian-first operation, index-first traversal, and AGENTS-first maintenance.
- Updated workflows/templates/examples for capture-plus-activation, routing, and practical specimen pages.
- Added make check and just check for a single full local confidence run.

---

## [2026-04-18] refactor | Handbook scalpel pass

- Trimmed README and handbook onboarding pages; added explicit **Next:** file pointers; standardized on `make` with one `just` note.
- Shortened workflows (`ingest`, `query`, `lint`); repaired corrupted body text in the prior refactor log entry above.

---

## [2026-05-09] refactor | Pandoc ingest for DOCX, PPTX, PDF + images

- Added `scripts/ingest_pandoc.py` (Pandoc → `raw/processed/<year>/<slug>.md` plus `<slug>_media/` for Obsidian-relative figures).
- Moved `slugify_stem` / `yaml_escape_double_quoted` into `wiki_common.py`; `ingest_pdf.py` imports them.
- Documented install + usage in `docs/workflows/ingest.md`, README, Obsidian ops, `AGENTS.md` scripts table, and ingest checklist.
- Tests: `tests/test_ingest_pandoc.py` (mocked pandoc).

---

## [2027-01-01] refactor | Handbook source→synthesis guide, ingest search, safe publishing

- Handbook guide `docs/guides/source-to-synthesis.md`; consumer vs maintainer and safe publication in quickstart/publishing.
- Ingest workflow leads with **ingest a PDF**; search boost + `test_handbook_search.py` for ranking gate.
- README clone URL fixed for the public template; `examples/` chain tests added.

---

## [2027-01-01] refactor | Handbook code fences and home page links

- Pin `pymdown-extensions` so MkDocs superfences emit real code blocks with the locked Material build.
- Enable Material mermaid custom fences; handbook home, task table, and read-order links use page titles.
