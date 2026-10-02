# Critical 3D Ising conformal limit — GPT-6 Astra Pro continuation

This unit continues the same fixed-model problem as the read-only predecessor. It does not replace that unit or modify its status.

* [Research entry](ENTRY.md), [exact target](input/problem.md), and [source provenance](input/provenance.json).
* [Current status](output/status.md) and [research ledger](work/research-ledger.md).
* [Complete star-information theorem](work/star-overlap-information.md), [self-review](work/review-star-information.md), and [exact finite checks](checks/check_star_information.py).

The first completed result is a uniform second-order even-overlap information bound on finite ferromagnetic stars, including simultaneously branched probes and observations, arbitrary couplings, and optional sampling of the center. It also covers symmetric noisy observations and specified attached components. It does not require an inverse-bubble observation window.

This closes the single-junction case beyond the predecessor's geodesic-support results. General trees with multiple branching junctions and the critical cubic lattice remain untreated. The full non-Gaussian conformal scaling-limit target remains unresolved.

Run the exact checks from this unit with `uv run --offline python checks/check_star_information.py`. Recreate the stored report by adding `--write-results output/star-information-checks.json`. The script uses only the Python standard library. It performs no network requests and does not write into the predecessor.
