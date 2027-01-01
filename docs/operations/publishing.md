# Publishing handbook (optional)

GitHub Pages mirrors **`docs/`** only. Live work stays in **`wiki/`** + **`raw/`** (Obsidian).

## Consumer vs maintainer

| Audience | What may appear on GitHub / Pages | What stays local by default |
|----------|-----------------------------------|-----------------------------|
| **Template consumer** | Your chosen `wiki/` + `raw/` after review; optional handbook edits | Draft notes, inbox clutter, credentials, private evidence |
| **Template maintainer** | Generic handbook (`docs/`), scripts, `examples/`, demo specimens | Downstream forks; never check in private operating contracts |

Consumers use this repo pattern for their own domain. Maintainers change how the template works — see [`agent-maintenance.md`](agent-maintenance.md).

## Safe publication

Before pushing or enabling Pages:

1. **Scope** — Only `docs/` ships to the handbook site. `wiki/` and `raw/` publish only if *you* commit them to a public remote.
2. **Scan** — Search for secrets, internal hostnames, and personal data in diffs; redact or keep offline.
3. **Evidence** — Raw captures can include PII or licensed PDFs. Prefer public demo files (like `pdf-ingest-demo.pdf`) in shared repos; hold restricted sources outside git when policy requires it.
4. **Synthesis** — Published wiki prose should cite `raw/` paths without pasting large verbatim excerpts from restricted sources.
5. **Verify** — `make check`; inspect `site/` if you customized MkDocs to export extra paths (default template does not).

Worked publication boundaries: [`guides/source-to-synthesis.md`](../guides/source-to-synthesis.md).

## What publishes

- `docs/` → MkDocs site
- `wiki/` is **not** auto-exported into the handbook nav

## Local preview

```bash
make docs-build    # output: site/
make docs-serve
```

## CI

- `.github/workflows/ci.yml` — PR/push
- `.github/workflows/docs.yml` — deploy on `main` (or manual)

Enable **Settings → Pages → GitHub Actions**. No `gh-pages` branch required.

**Next:** [`../quickstart.md`](../quickstart.md) or [`validation.md`](validation.md).
