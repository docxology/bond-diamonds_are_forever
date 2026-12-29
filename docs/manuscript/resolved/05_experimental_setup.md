# Experimental Setup

All experiments are deterministic and use fixed canonical datasets seeded into
the pure domain core; there is no random number generation and no mock
framework.

**Mission configuration.** The package identity `diamonds_are_forever` runs
under codename `CONFLICT STONE`, version 2026.12.29. Keywords
of the analysis: conflict diamonds, supply-chain provenance, risk-weighted routing, forensic gemology, money laundering, Benford's law, network analysis, orbital targeting geometry, beam delivery physics, deterministic mission software.

**Provenance dataset.** 5 ordered custody handoffs along
the mine-to-fence route; break points are flagged at build time.

**Smuggling dataset.** A 10-corridor directed network of
transport costs and seizure probabilities, carrying a cargo valued at
5.0 million US dollars. The least-risk route is computed
by a deterministic Dijkstra over expected cost; the baseline is a fewest-hops
BFS in the same network, which bounds the reduction metric below at zero.

**Forensic dataset.** 5 weight/density handoff samples for lot
DF-71, audited against a 25% per-handoff cutting
allowance and a 3.40-3.65 g/cm3 density window
(nominal 3.52), yielding a 4-point score.

**Casino dataset.** 7 casinos with 9
transfers totalling 31.0 million US dollars, and a
141-transaction ledger tested at df=8,
alpha=0.05 (critical value 15.507). The
ledger is a matched pair: a 80-transaction
legitimate baseline drawn from Fibonacci leading digits (Benford-conforming by
theorem — the negative control) plus 61
round-figure deposits. Each half is audited on its own as well as together.

**Orbital dataset.** 3 ground targets surveyed from a
geostationary post at 36000 km.

**Beam scenario.** A 40 m mirror at
500 nm over a 36,998 km slant range, with
atmospheric attenuation giving a transmittance of
45%; the strike requirement against which the minimum
mirror is solved is 1 MW/m2.

**Software environment.** Python 3.14.10, resolved at generation
time — the one token whose value is read from the machine rather than from a
committed input. The manuscript edition is stamped 2026-08-04, taken
from `paper.date` in `docs/manuscript/config.yaml`; no value in this manuscript comes
from the wall clock, so re-running hydration on the same interpreter rewrites
the same bytes.
