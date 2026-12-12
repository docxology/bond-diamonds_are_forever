# Manuscript Status

- **Project:** bond-diamonds_are_forever
- **Manuscript title:** Diamonds Are Forever: CONFLICT STONE — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/diamonds_are_forever/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** `HEAD c02e162713f59e271b0318e9f86dd8741338b68c` (`git rev-parse HEAD` when this file was written).
- **Publication decision / evidence boundary:** `config.yaml` declares the paper identity, authors, keywords and `metadata.license: MIT`; it has no `publication:` block, no venue and no DOI. Nothing beyond that is claimed here.
