# docs/manuscript/ — diamonds_are_forever (CONFLICT STONE)

Source for the CONFLICT STONE manuscript. Numbered `NN_*.md` sections are the
rendering input; `config.yaml` drives the `{{TOKEN}}` values.

- Hydrate every `{{TOKEN}}` with `scripts/z_generate_manuscript_variables.py`
  (strict by default).
- See `AGENTS.md` for the token + figure protocol and the cross-reference gate.
- Metrics flow from `../src/diamonds_are_forever/manuscript_variables.py` —
  never restate a number in prose.

## Sections

| File | Section |
| --- | --- |
| `00_abstract.md` | Abstract |
| `01_introduction.md` | Introduction |
| `02_methodology.md` | Methodology |
| `03_results.md` | Results |
| `04_conclusion.md` | Conclusion |
| `05_experimental_setup.md` | Experimental setup |
| `06_reproducibility.md` | Reproducibility |
| `07_scope_and_related_work.md` | Scope and related work |
| `99_references.md` | References |

`output/manuscript/` is the generated, token-resolved copy of these sections —
output, not maintained source.

## Render

Prerequisites: Python 3.11+ with `uv`; Pandoc 3.x and XeLaTeX for the PDF.

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

Writes `output/data/manuscript_variables.json` and the token-resolved sections
to `output/manuscript/`; figures land in `output/figures/` where generated.
Build the PDF from `output/manuscript/` with Pandoc.

## Public-repository standard snapshot

The numbered `{{TOKEN}}` sources remain the canonical authoring inputs for the
repository's hydration pipeline (`scripts/z_generate_manuscript_variables.py`).
The resolved snapshot under `resolved/` is listed in `config.yaml` for the
docxology public-repository standard validator and renderer, so the manuscript
validates without unresolved template tokens.

