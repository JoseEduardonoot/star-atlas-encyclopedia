# Star Atlas Lore Encyclopedia

A fan-made, structured encyclopedia of the **Star Atlas** universe — factions, species, geography, history, institutions, and cosmology — published as a searchable [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) static site and backed by a Python content pipeline.

> **Unofficial / fan project.** Not affiliated with or endorsed by ATMTA, Inc. All Star Atlas names and concepts belong to their respective owners. This repository collects and organizes publicly available lore for reference and enjoyment.

## What's inside

| Area | Count |
|---|---|
| Faction pages | **86** |
| Species pages | **12** |
| Total lore articles (canon + rendered) | **390** |
| Python ETL / tooling scripts | **24** |

Coverage spans factions, species, sectors and worlds, historical timelines, institutions, manufacturers, cosmology, and narrative articles — cross-linked into a navigable wiki.

## Architecture

```
canon/    # source-of-truth lore, authored + curated (Markdown)
docs/     # MkDocs docs_dir — the rendered/published article tree
tools/    # Python pipeline: ingest, dedup, timeline-merge, query, export
overrides/# MkDocs Material theme overrides (home page + CSS)
mkdocs.yml# site config + full navigation
```

The `tools/` pipeline handles the unglamorous data work behind a large wiki: ingesting raw lore sources, de-duplicating overlapping entries, merging event timelines into a coherent history, and exporting query-ready views — so the published site stays consistent as content grows.

## Run it locally

```bash
pip install mkdocs-material mkdocs-minify-plugin
mkdocs serve         # live-reload dev server at http://127.0.0.1:8000
mkdocs build         # render the static site into ./site
```

## Deployment

`.github/workflows/deploy.yml` renders the site with MkDocs Material and publishes it to GitHub Pages on every push to `main`.

## Tech

- **MkDocs + Material for MkDocs** — static-site generation, search, navigation, theming
- **Python 3.12** — the content ETL/tooling in `tools/`
- **GitHub Actions** — CI build + Pages deploy

---

*Built and maintained by [José Siqueira](https://github.com/JoseEduardonoot).*
