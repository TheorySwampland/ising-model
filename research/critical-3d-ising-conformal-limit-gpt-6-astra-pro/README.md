# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

The fixed target in [input/problem.md](input/problem.md) remains unresolved. Only this continuation unit is writable; its predecessor and repository-level files are read-only.

* [ENTRY](ENTRY.md), [current status](output/status.md), and [latest even-bridge ledger](work/even-bridge-ledger.md).
* [Exact bridge/contact and boundary-energy identities](work/even-bridge-contact.md), [positive frozen-parity connection flow](work/frozen-parity-connection-flow.md), [checker](checks/check_even_bridge_response.py), [report](output/even-bridge-response-checks.json), and [self-review](work/review-even-bridge-response.md).
* [Published Ursell input](work/ursell-monotonicity-domain-control.md), [many sequential deletions](work/many-source-deletions.md), and [previous ledger](work/monotone-packing-ledger.md).
* [Reversible source packing](work/sequential-source-packing.md), [occupation/contact limits](work/sequential-occupation-and-contact.md), [conditional occupation resolvent](work/source-occupation-resolvent.md), and [replica-product transport](work/overlap-product-deletion-transport.md).
* [Boundary screening](work/boundary-prediction-and-screening.md), [FK source martingale](work/source-martingale-deletion-coupling.md), [charge trace](work/annealed-current-charge-trace.md), [deleted boundary layer](work/deleted-charge-trace-boundary-layer.md), and [earlier research ledger](work/research-ledger.md).

The latest finite-graph identity identifies the actual accepted-pair adjacency with pair-separating bridges in the physical TWO-sourced-current experiment. The exact insertion coefficient is sinh^2 K, not tanh^2 K. If c_adj is accepted mean weighted adjacency and b_sep is conditional mean bridge count given physical meeting, then (1-delta)c_adj=delta b_sep. The ratio gives a positive defect only after suitable contact and multiplicity estimates; those critical estimates are still missing.

Conditional on the original two parity subgraphs, additional union edges have independent probabilities tanh^2 K. Freezing the full endpoint/parity distribution while multiplying these probabilities by lambda gives a monotone curve Theta(lambda), with Theta(1)=delta and lambda Theta'(lambda)=E B_sep(lambda). This supplies a nonnegative integrated response and an exact expression at lambda=1 in terms of the true deleted source potential. It is not a temperature interpolation. Curvature and fixed-endpoint multiplicity guards prevent shortcut bounds.

Earlier selected-scale, Gaussian-candidate, Brownian occupation, transport and growing-population results retain their hypotheses. No native contact lower bound, uniform critical pivotal bound, non-Gaussian scaling limit or conformal construction is asserted. Historical restoration records remain authoritative.

Run computations locally with `uv run --offline python checks/<script>.py`, without optimization flags. Checkers accept `--write-results output/<report>.json`. Evidence is written proof, identified primary input, self-review and exact regression, not independent-agent or proof-assistant certification. No computation is delegated to Actions.
