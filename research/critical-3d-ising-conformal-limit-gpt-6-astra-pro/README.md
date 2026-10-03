# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed target in [input/problem.md](input/problem.md) remains unresolved. Only this continuation unit is writable; its predecessor and repository-level files are read-only.

* [ENTRY](ENTRY.md), [current status](output/status.md), and [latest thermal-tilt ledger](work/thermal-tilt-ledger.md).
* [Finite thermal-tilt stability and full limiting energy/spin independence](work/weak-thermal-tilt-independence.md), [checker](checks/check_weak_thermal_tilt.py), [report](output/weak-thermal-tilt-checks.json), and [self-review](work/review-weak-thermal-tilt.md).
* [Restored scalar thermal-curvature kernel](work/thermal-curvature-kernel.md), [bare energy versus mesoscopic Wick square](work/microscopic-energy-and-wick-square.md), and [restoration mapping](input/restored-thermal-energy-2026-10-04.json).
* [Preserved finite-bond resummation](work/finite-bond-resummation.md), [diffuse branching-source guard](work/branching-source-response-guard.md), [source-localized sparse bound](work/sparse-bond-response.md), and [previous finite-response ledger](work/finite-bond-ledger.md).
* [Preserved parity-core comparison](work/parity-core-source-comparison.md), [optimal positive cut allocation](work/optimal-cut-allocation.md), [electrical contact](work/electrical-source-contact.md), [many deletions](work/many-source-deletions.md), [boundary screening](work/boundary-prediction-and-screening.md), and [earlier research ledger](work/research-ledger.md).

The new finite theorem controls an actual interval of simultaneous coupling changes K_e(t)=K_e-t b_e/chi, with nonnegative bounded b. It proves the source-potential floor rather than assuming it, and integrates the existing sparse-response estimate without requiring an interior optimizer. A separate finite Gaussian comparison gives two-sided exponential energy bounds; signed energy profiles are handled by decomposition, not by a signed Wick domination claim.

Under explicitly stated selected-scale row, bubble and source-potential bounds, and raw D4_N tending to zero, the centered bare energies at normalization 1/chi_N are independent of the complete controlled spin field in every joint subsequential limit. This strengthens the restored zero-conditional-mean theorem. The conclusion does not construct the spin limit, prove a critical Gaussian branch, identify the energy law, or show that the energy sector is nonzero. Local weak thermal tilts then leave the spin limit unchanged for small signed strengths and for every fixed nonnegative-profile weakening strength. Growing tilts or global infinite-lattice temperature changes are not covered.

The prior nine-file local thermal-energy batch has been published as `f04a86071daa41ea6300e8e66b72d6439d16d6f1`, with every original file hash preserved. Its restoration mapping supersedes historical unpushed wording. Concurrent finite-bond/tree and parity-core/minimum-cut results remain intact with their original scopes.

Run checks locally with `uv run --offline python checks/<script>.py`, without optimization flags or GitHub Actions. Evidence is full proof, attributed primary inputs, labeled self-review and exact regression, not independent-agent or proof-assistant certification. The four original conformal-limit obligations and the needed nontrivial microscopic response remain unproved.
