# Continuation: independent current-charge pairing and the deleted boundary layer

Read baseline: `e6f928606433b02049b3e206b21fd8870a512697`. This is the entry for an added-file research batch, initially committed locally because this session exposed no GitHub write action. Publication status belongs to the accompanying delivery manifest; it must not be inferred from this historical note.

The original fixed critical-lattice target is unchanged and unresolved. The predecessor and all pre-existing repository files remain untouched by this batch.

* [Independent annealed charge pairing](work/annealed-current-charge-trace.md): under the stated selected-scale envelope and a separately assumed covariance tangent, microscopic charge smoothing is uniformly removable for a freshly sampled original field independent of the source-current geometry. With an identified field tangent the joint pairing converges. On a Gaussian Coulomb candidate it is a conditional Gaussian with random finite energy variance, not necessarily an ordinary Gaussian after averaging over charges.
* [Quantitative deleted boundary layer](work/deleted-charge-trace-boundary-layer.md): the existing exact source FK coupling gives mean-square smoothed pairing error at most `C epsilon^(-6) delta log^2(e/delta)`. A mesoscopic trace therefore retains a nonzero limit on the hypothetical vanishing-defect branch, while the exact microscopic deleted pairing is zero. The two iterated limits differ. This is a necessary noncommutation, not a contradiction or a critical non-Gaussianity proof.
* [Standalone exact checker](checks/check_annealed_charge_trace.py), [report](output/annealed-charge-trace-checks.json), [self-review](work/review-annealed-charge-trace.md), [source record](input/sources/annealed-charge-trace.json), and [research ledger](work/charge-trace-ledger.md).

A fixed smooth approximation to the unit-ball source gives a Coulomb mean-charge energy strictly greater than `3 pi^2 c^3`. The reference unsmoothed ball value is exactly `89560 pi^2 c^3/27027`. Radial mollification of the LIMIT independent pairing has mean-square error O(epsilon), by the shell theorem. No lattice-convergence rate is claimed.

The remaining boundary estimate is stated explicitly in Section 4 of the second note. Assigning undeleted regularity to a deleted field via entrywise GKS is invalid for the signed smoothing difference; the one-edge guard is exact. Positive capacity and strong local field-law transport do not imply that missing estimate.

Run locally from this unit with `uv run --offline python checks/check_annealed_charge_trace.py`; use `--write-results output/annealed-charge-trace-checks.json` only when deliberately regenerating the report. The final script is replayed in a clean directory and the report is byte-compared. Computation is not delegated to Actions. Evidence is a complete written argument and exact finite regressions, not independent-agent or proof-assistant certification.
