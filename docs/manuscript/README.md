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
