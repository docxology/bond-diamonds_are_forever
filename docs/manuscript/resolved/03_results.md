# Results

All results are computed at runtime from the frozen canonical datasets; the
prose below cites resolving variables rather than hand-authored numbers.

## Provenance chain

The canonical route tracks a diamond lot through 5
handoffs from mine to fence. 2 of those handoffs are
undocumented — the smuggling hops that make the lot conflict goods — giving a
documented coverage of 60%. The chain is therefore
conflict-free = **false**. Figure
[@fig:provenance] marks each handoff as documented or a break point.

![Provenance chain: documented handoffs vs. break points](../figures/provenance_chain.png){#fig:provenance}

## Smuggling corridor routing

Across a 10-corridor network moving a
5.0 M USD cargo, the stochastic-optimum route is
**sierra_leone -> nairobi -> paris -> amsterdam -> las_vegas** at an expected cost of 9.35 M USD,
carrying the cargo with survival 34% (seizure exposure
66%). The fewest-hops baseline in the same graph
(sierra_leone -> nairobi -> london -> amsterdam -> las_vegas) costs 11.15 M USD, so optimising
over expected cost rather than hop count cuts expected cost by
16%: at the same hop count, the optimum swaps the pricey
London-Amsterdam Channel ferry for the cheaper Paris leg. The two routes carry
almost the same seizure exposure — the saving is on transport cost, not on
seizure risk, which is why the survival probabilities barely differ. Figure
[@fig:smuggling] plots the corridor expected costs with the optimum route
marked.

![Smuggling corridor expected costs (red = optimum route)](../figures/smuggling_route.png){#fig:smuggling}

**Cargo-value sensitivity is reported as measured, not asserted.** The
optimal route is cargo-dependent: at low cargo value the transport cost
dominates and cheap corridors win; as the cargo's value grows the seizure
probability dominates and a low-seizure, more-hop corridor wins instead.
Figure [@fig:cargo] plots the resulting ``route_reduction`` across a cargo
sweep. The curve is deliberately *not* monotone — measured it falls and then
rises as the optimum switches from the Paris leg to the New York leg — so no
single figure stands in for the dependency, and the canonical
5.0 M USD point is marked.

![Route reduction vs. cargo value (canonical 5.0 M USD marked)](../figures/cargo_sweep.png){#fig:cargo}

## Lot forensics

Auditing 5 handoff samples of lot DF-71 by weight and
density surfaces **2 anomalies** and a
4-point audit score — a **flagrant** verdict. The
density probe catches the Amsterdam paste substitution (a measured density
outside the 3.40-3.65 g/cm3 window); the weight
ledger catches the final theft, a loss well beyond the
25% cutting allowance. The two rules are
independent — one physical, one accounting — so the verdict does not rest on a
single instrument. Figure [@fig:lot] shows the per-handoff weight deltas
against the cutting allowance.

![Lot weight reconciliation](../figures/lot_forensics.png){#fig:lot}

## Casino money movement

The strip network resolves to 7 casinos and
9 transfers moving 31.0 million US
dollars in aggregate. The network hub is the **whyte_house** operation.
Detection surfaces 3 distinct money cycles, and the
laundering closure — the share of flow that circulates — is
77%. Figure [@fig:casino] visualises the graph.

![Las Vegas casino money movement](../figures/casino_network.png){#fig:casino}

## Benford's-law ledger audit

The audit is reported as a matched pair, so that the anomalous verdict can be
attributed to something.

**Negative control.** The legitimate baseline alone —
80 transactions whose leading digits are the
Fibonacci leading digits, Benford-distributed by theorem rather than by
construction against the test — scores a chi-square of
**0.53**, far below the 15.507
critical value: a verdict of **conforms**. The screen does not
fire on clean books.

**Full ledger.** Adding the 61 round-figure
deposits takes the same statistic, computed by the same code path, to
**35.80** over 141 transactions — above
the df=8, alpha=0.05 critical value of
15.507, a verdict of **anomalous**. Because the
baseline passes on its own, the flag is attributable to the deposits and not
to the baseline.

Figure [@fig:benford] plots all three distributions — baseline, full ledger,
Benford expectation — so the separation is visible. Digit 5
alone carries 55% of the statistic — the 5 x 10^n
structuring. The full ledger runs above the Benford expectation on exactly the
digits the deposits sit on (1, 2 and 5) and below it on every other digit.

This is a specificity check on two constructed fixtures, not a measurement of
detection accuracy: it shows the implemented test separates *these* halves. No
false-positive or false-negative rate is estimated here, and none should be
read off it.

![Casino ledger vs. Benford's law: legitimate baseline (negative control), full ledger, and the Benford expectation](../figures/benford_ledger.png){#fig:benford}

## Orbital-mirror targeting

At a geostationary post of 36000 km, the mirror surveys
3 threatened cities, of which 2
fall within the visible face: Las Vegas, Washington DC. The remaining target
(Beijing) is occulted by the Earth — no pointing solution
exists for it from this post, whatever the mirror's power. Figure
[@fig:orbital] reports the slant range of each target, shaded by beam
visibility.

![Orbital-mirror slant range and visibility](../figures/orbital_visibility.png){#fig:orbital}

## Beam delivery physics

The canonical scenario is a 40-m mirror working at
500 nm over a 36,998 km slant range, with
an atmospheric transmittance of 45%. At the resulting
0.56-m diffraction-limited spot it delivers
768,382 W/m$^2$ — a beam concentrated
565× over raw sunlight, which would still need
325 seconds of dwell to vaporize a steel layer. The
physics sets an honest bound on the weapon's fantasy: delivering
1 MW/m$^2$ at geostationary range requires a
42.7-m mirror. Because irradiance grows as the fourth
power of the diameter, that bound moves slowly — the mirror is the binding
constraint, and the dwell time is what a moving target denies. Figure
[@fig:beam] shows delivered irradiance versus mirror diameter with the
requirement marked.

![Beam delivery vs. mirror size at GEO](../figures/beam_physics.png){#fig:beam}

## Mission outcome

The execute phase aggregates these seven lines into a single deterministic
outcome carrying a full provenance block (package version, seed, and a SHA-256
input fingerprint). The debrief distills the standing lessons: an undocumented
handoff is a provenance break; seizure risk rewrites the route; weight and
density tell the physical story; circular money movement and a failing
Benford test are the laundering signatures; and beam physics bounds the
orbital weapon.
