# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed target in [input/problem.md](input/problem.md) remains unresolved. Only this continuation unit is writable; the predecessor and repository-level files are read-only.

* [ENTRY](ENTRY.md), [current status](output/status.md), and [latest finite-response ledger](work/finite-bond-ledger.md).
* [Exact finite bond response and raw-defect budgets](work/finite-bond-resummation.md), [diffuse branching-source guard](work/branching-source-response-guard.md), [checker](checks/check_finite_bond_resummation.py), [report](output/finite-bond-resummation-checks.json), and [self-review](work/review-finite-bond-resummation.md).
* [Restored source-localized sparse-bond theorem](work/sparse-bond-response.md), [harmonic truncation audit](work/harmonic-cut-finite-order-audit.md), and [restoration record](input/restored-sparse-bonds-2026-10-04.json).
* [Preserved parity-core comparison](work/parity-core-source-comparison.md), [optimal cut allocation](work/optimal-cut-allocation.md), [its ledger](work/parity-core-cut-ledger.md), [harmonic cuts](work/harmonic-cut-expansion.md), and [electrical contact](work/electrical-source-contact.md).
* [Published Ursell input](work/ursell-monotonicity-domain-control.md), [many deletions](work/many-source-deletions.md), [boundary screening](work/boundary-prediction-and-screening.md), [conditional occupation resolvent](work/source-occupation-resolvent.md), [selected scales](work/selected-bubble-source-scales.md), and [earlier ledger](work/research-ledger.md).

The exact loss from lowering one bond by a is tanh(a) Cov(M^2,sigma_i sigma_j)/[1-tanh(a)G_ij]. Summing these finite losses improves the sparse-bond lower certificate without enlarging its mixed-bond remainder. Along one edge the raw defect is a quadratic polynomial of the variance; CJN monotonicity gives D_hi-D_lo>=3(Delta V)^2 and a pathwise square budget for successive weakenings. No positive critical energy-response estimate is supplied.

A connected fixed-degree binary-tree family with fixed finite coupling and diffuse leaf weights has divergent bubble norm, nondegenerate source ratio and vanishing efficiency even when all original edges are selected. Its source limit is non-Gaussian. This disproves an automatic general-graph efficiency premise, not the cubic critical conjecture. At bounded couplings the finite and infinitesimal efficiencies are comparable, so resummation alone cannot remove the critical gap.

The concurrent result 2delta/3<=theta_odd<=delta and the optimal minimum-cut hierarchy remain intact, with all source-symmetry and conditioning requirements. The restored eight-file sparse-bond batch is now on main as `6a3203a7afaa56fc3af632d420f1b4205f2f9fb8`. Historical restoration mappings supersede old unpushed wording.

Critical non-Gaussianity, pure-power normalization, unique full spin-field convergence and special conformal covariance remain unproved. Run checks locally with `uv run --offline python checks/<script>.py`, without optimization flags or GitHub Actions. Evidence is written proof, identified inputs, self-review and exact regression, not independent-agent or proof-assistant certification.
