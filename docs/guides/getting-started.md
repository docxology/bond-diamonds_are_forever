# Getting started

BOND film package implementing deterministic custody provenance, smuggling routing, lot forensics, casino-network/Benford audit, and orbital-mirror beam analysis behind the frozen bond-api MissionProvider contract.

## Setup and checks

```bash
uv sync --locked --extra dev
uv run --no-sync pytest tests/ --cov=src --cov-fail-under=90
```

- Documentation map: [../README.md](../README.md)
- Verification commands: [../verification.md](../verification.md)
- Standard contract: [../repository-standard.md](../repository-standard.md)
- Manuscript: [../manuscript/README.md](../manuscript/README.md)
