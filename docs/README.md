# docs/ — diamonds_are_forever (CONFLICT STONE · DIAMOND NET)

[Package maintenance](package-maintenance.md) covers dependency and release records.

Agent- and human-facing documentation for the BOND film package *Diamonds Are
Forever (1971)*. Four documents, each answering a different question.

| File | Answers |
|---|---|
| `README.md` | This index — what is here and which file to open |
| `agent_instructions.md` | *What am I allowed to do?* Scope, guardrails, the frozen protocol surface, the checklist before changing code |
| `architecture.md` | *How does it work?* Every module in `src/` and what it computes, the layer contract, how `mission.py` satisfies the frozen `MissionProvider`, determinism, and two numerical traps |
| `testing_philosophy.md` | *How do I test it?* The no-mock / real-data / determinism doctrine, the file map, oracle discipline, and the tests that stand in for deliberately removed guards |
| `AGENTS.md` | Directory-level rules for editing these documents |

## Where to start

- **Changing an algorithm** → `architecture.md` for the module's contract, then
  `testing_philosophy.md` before touching its tests.
- **Touching `mission.py`** → `agent_instructions.md`, *The frozen surface*.
  Its shape is consumed by `bond-cli`, the coordinator, and the orchestrator.
- **Adding or changing a number in the manuscript** → `agent_instructions.md`,
  *Before changing code*. Numbers are never written into prose.

## Related documents outside this directory

| Path | Holds |
|---|---|
| `../README.md` | Package overview, module table, install and verify commands |
| `../AGENTS.md` | Package-root agent rules and the layer contract summary |
| `../TODO.md` | Remaining work |
| `manuscript/SYNTAX.md` | Manuscript token and figure protocol |
| `../data/claim_ledger.yaml` | Each headline number and the exact call that produces it |
| `../domain_profile.yaml` | The declared review gates and expected artifacts |

## The standing rule

The authoritative source for every metric is the pure domain core in
`src/diamonds_are_forever/`. Manuscript sections read numbers via `{{TOKEN}}`
injection and never state them in prose — including model constants such as
thresholds, critical values, and requirements, which are exported as named
constants from their owning module and reach the prose as tokens.

## Repository standard and navigation

- [documentation-index.md](documentation-index.md) — complete index of repository and standard documents
- [repository-standard.md](repository-standard.md) — docxology public-repository standard followed here
- [verification.md](verification.md) — reproducible verification commands and scope
- [guides/getting-started.md](guides/getting-started.md) · [guides/testing.md](guides/testing.md) · [guides/manuscript-rendering.md](guides/manuscript-rendering.md) · [guides/versioning-and-releases.md](guides/versioning-and-releases.md)
- [manuscript/README.md](manuscript/README.md) — manuscript sources and build/validation notes
- [api/README.md](api/README.md) — API reference index

## Repository metadata

The [Sidecar manifest](../.docxology/manifest.toml) identifies this repository
by its GitHub name. The [plain lock](../.docxology/.sidecar-lock.toml) lists
no recipients or sealed files. Neither file supplies mission inputs.

Run `uv run --no-sync pytest tests/test_sidecar.py -q` after installing the
development dependencies to check the public metadata.
