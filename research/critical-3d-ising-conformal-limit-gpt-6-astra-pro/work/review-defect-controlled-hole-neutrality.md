# Self-review: original-defect control on native holes

Ising 3.3.1. Research date: 2026-10-06. Read baseline: `b6d21a724f0bf2c9db25dc9572aa3fd277228979`. This is a mathematical self-review of `defect-controlled-native-hole-neutrality.md`, with independent finite oracles. It is not an independent-agent audit or formal certificate.

## Proof-critical distinctions

* The first hole is the marked **odd** component of the first original sourced current. Its law retains the full original source average. Its exterior is sourceless only because all first-current odd crossing edges are absent; its positive even crossing counts must still be retained. The second original source may be different, and the physical normalizer is V_w V_v.
* The exact nonmeeting source switch changes the second source law to v_c v_d G_D(c,d)/V_D and introduces the factor V_D/V_v. It establishes an identity on the nonmeeting submeasure. The auxiliary law on the meeting event is not identified with the original two-source law. The proof and checker both retain the cemetery branch V_D=0.
* The extra independent even crossings give e_cross, while the D/H pair alone gives e. These are generally unequal. On the one-edge same-source model, omitting the extra crossings misses 1/32 in the original defect budget. All comparisons use e<=e_cross<=rho, never an equality of these probabilities.
* Inside complete records, the D/H and D/D pair laws have the same source normalizer V_D and internal counts. Their ratio is r_H(K)/r_D(K)<=1. The current, not only parity, partition contains all cosh factors. Thus full-record TV equals bare mixed escape. This is a reuse of the prior finite comparison, not a stochastic ordering of arbitrary supports.
* The exterior-neutrality comparison keeps the actual law of the second restricted record. Its exterior is record-dependent even after neutralization. It is not the D/D experiment used for complete-record comparison. Disjoint source sectors prove the second TV identity independently. Nonempty sectors certify bare mixed escape, which is controlled by physical meeting after the exact source switch.
* The two-visit substitute uses a same-domain sourced augmented law and an l1-normalized nonnegative query. It does not prove an arbitrary-root, sourceless mixed triangle. Cross-source domination keeps c^2 V_w/V_v; discarding that factor would invalidate localized-root applications.

## Infinite critical passage

At a fixed finite hole, conditioning the first full H-current on zero counts on all edges incident to that hole constructs the selected perforated-domain current. For a feasible fixed source pair, its conditioning probability has the positive uniform lower bound in equation (21). This avoids assuming Gibbs uniqueness in arbitrary random domains. A joint record of the finite full marked component and the finitely many cut-edge counts has a countable state space; current cylinder convergence, factorial tails and finiteness of the limiting component give discrete Scheffe convergence. The conditioning is therefore legitimate before mixing over source pairs.

The first native record law is likewise a countable law of finite records. Only after fixed-record convergence is proved are bounded errors averaged over that law. The induced exterior source set always lies in the finite first hole. Parity on a locally finite infinite graph is local, so the disjoint-sector TV identity is re-established in the limit instead of inferred from weak convergence of measures. Growing source scale is introduced after the fixed-source infinite-state identities have been proved.

The primary critical uniqueness and sliding infrared inputs were checked in their d>2 scope. No four-dimensional Gaussian limit, endpoint Gaussianity result, CJN cumulant monotonicity, or positivity of a conjectured mixed triangle is a premise.

## Executed verification

Command from this unit:

```sh
uv run --offline python checks/check_defect_controlled_hole_neutrality.py --output output/defect-controlled-hole-neutrality-checks.json
```

The checker was run twice and the reports were byte-identical. Eight models test 106653 original sourced-current pair states, 55 native holes and 1353 complete exterior-state comparisons. Independent spin sums give the mixed fourth defect and induced source variances. Original current-pair enumeration supplies conditional physical meeting separately from the auxiliary D/H and D/D computations. The record law is aggregated over exact zero/positive-even/odd current classes; these sum unbounded integer multiplicities without truncation. The all-integer recordwise identity is a written factorization, not a claim of enumerating infinitely many records.

The tests also verify the surviving-variance-weighted budget, the same-domain two-visit substitute, fixed-hole product error bounds, source domination when applicable, and exact zero mixed defect for disjoint source components. The checks are finite regressions, not evidence that the actual growing critical defect is positive or tends to zero.

## Remaining obstruction and maintenance

The result controls the requested adjacent random-hole experiment after its exact original-source averaging. It resolves that average replacement error in terms of delta, but does not evaluate delta. Any proposed contradiction to delta_N->0 must still exhibit a bounded spatial observable whose discrepancy cannot vanish, or provide an independent contact lower bound. An unbounded mass estimate cannot simply be inserted into the TV bound. Further purely formal restatements of neutrality do not replace that missing spatial input.

Only new Ising 3.3.1 files are included. Peers remain read-only and equal status. Local ordinary Git transport failed DNS; the available GitHub interface is used only after a fresh concurrent-head comparison. A full checkout and repository-wide consistency validation were not obtained. No validation rule was relaxed, and central generated views were not regenerated. Actual publication and read-back hashes are recorded in the delivered manifest rather than predicted here.
