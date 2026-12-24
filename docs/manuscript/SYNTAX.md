# Manuscript Syntax — diamonds_are_forever (CONFLICT STONE)

Project-specific overlay for the manuscript rendering syntax. The relevant
canonical guide lives in the shared template docs; this file records the
**diamonds_are_forever**-specific token and figure protocol.

## {{TOKEN}} protocol

Every numeric/metric token in a numbered section resolves through
`src/diamonds_are_forever/manuscript_variables.py::generate_variables()`,
which reads `docs/manuscript/config.yaml` plus the pure analytic core. Never
hand-author a metric in prose.

Full token list (source of truth: `generate_variables()` return dict):

```
CONFLICT_IDENTITY, CONFLICT_CODENAME, CONFLICT_TITLE, CONFLICT_SUBTITLE,
CONFLICT_VERSION, CONFLICT_KEYWORDS,
PROVENANCE_TRANSFERS, PROVENANCE_BREAKPOINTS, PROVENANCE_COVERAGE_PCT,
PROVENANCE_CONFLICT_FREE,
SMUGGLE_CORRIDORS, SMUGGLE_ROUTE, SMUGGLE_NAIVE_ROUTE, SMUGGLE_CARGO_VALUE_M,
SMUGGLE_EXPECTED_COST_M, SMUGGLE_NAIVE_COST_M, SMUGGLE_SURVIVAL_PCT,
SMUGGLE_EXPOSURE_PCT, SMUGGLE_REDUCTION_PCT,
LOT_ID, LOT_SAMPLES, LOT_ANOMALIES, LOT_AUDIT_SCORE, LOT_VERDICT,
LOT_CUTTING_ALLOWANCE_PCT, LOT_DENSITY_NOMINAL, LOT_DENSITY_MIN, LOT_DENSITY_MAX,
CASINO_CASINOS, CASINO_TRANSFERS, CASINO_TOTAL_FLOW_M, CASINO_HUB,
CASINO_MONEY_CYCLES, CASINO_LAUNDERING_CLOSURE_PCT,
BENFORD_TRANSACTIONS, BENFORD_CHI_SQUARE, BENFORD_CRITICAL_VALUE, BENFORD_ALPHA,
BENFORD_DF, BENFORD_VERDICT,
BENFORD_LEGIT_TRANSACTIONS, BENFORD_LEGIT_CHI_SQUARE, BENFORD_LEGIT_VERDICT,
BENFORD_LAUNDERED_TRANSACTIONS, BENFORD_CARRIER_DIGIT, BENFORD_CARRIER_SHARE_PCT,
ORBITAL_ALTITUDE_KM, ORBITAL_TARGETS, ORBITAL_VISIBLE_TARGETS,
ORBITAL_VISIBLE_NAMES, ORBITAL_OCCULTED_NAMES,
BEAM_MIRROR_DIAMETER_M, BEAM_WAVELENGTH_NM, BEAM_SLANT_RANGE_KM,
BEAM_TRANSMITTANCE_PCT, BEAM_SPOT_RADIUS_M, BEAM_IRRADIANCE_W_M2,
BEAM_CONCENTRATION_X, BEAM_VAPORIZE_TIME_S, BEAM_REQUIRED_IRRADIANCE_MW,
BEAM_MIN_MIRROR_DIAMETER_M,
PYTHON_VERSION, MANUSCRIPT_DATE
```

To add a token: add the key in `generate_variables()`, wire it into the
relevant numbered section, and regenerate. The live cross-reference gate in
`tests/test_manuscript_variables.py` fails if a section uses an unknown token.

Note: this guide intentionally shows literal brace forms for illustration;
the numbered sections must not.

## Figures

Image links are written relative to the hydrated render tree
(`output/manuscript/`), so `../figures/<name>.png` resolves to
`output/figures/<name>.png` after both generators have run. The source sections
under `docs/manuscript/` are never rendered in place.

| Label | PNG (relative to `output/manuscript/`) | Generator |
|---|---|---|
| `{#fig:provenance}` | `../figures/provenance_chain.png` | `figures.generate_provenance_figure` |
| `{#fig:smuggling}` | `../figures/smuggling_route.png` | `figures.generate_smuggling_figure` |
| `{#fig:lot}` | `../figures/lot_forensics.png` | `figures.generate_lot_figure` |
| `{#fig:casino}` | `../figures/casino_network.png` | `figures.generate_casino_figure` |
| `{#fig:benford}` | `../figures/benford_ledger.png` | `figures.generate_benford_figure` |
| `{#fig:orbital}` | `../figures/orbital_visibility.png` | `figures.generate_orbital_figure` |
| `{#fig:beam}` | `../figures/beam_physics.png` | `figures.generate_beam_figure` |
| `{#fig:cargo}` | `../figures/cargo_sweep.png` | `figures.generate_cargo_sweep_figure` |

Reference figures via Pandoc-crossref: `[@fig:provenance]` or `@fig:casino`;
never a hardcoded number. Regenerate figures with
`uv run python scripts/generate_figures.py`.
