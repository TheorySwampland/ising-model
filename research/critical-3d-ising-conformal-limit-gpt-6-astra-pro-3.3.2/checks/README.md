# Reproducible finite mathematical checks

Run from this unit's directory:

```bash
uv run --offline python checks/check_research_identities.py
```

Only Python's standard library is needed. The command writes [output/research-identities.json](../output/research-identities.json), records the script's SHA-256, and exits unsuccessfully on any failed check.

The retained run passed 52,269 checks: 19,078 exact rational comparisons and 33,191 binary64 samples. These counts describe finite computations. They do not certify an infinite-volume theorem or a scaling limit.

| Check | Independent calculation | Mathematical purpose |
|---|---|---|
| Current parity and factorial insertions | Explicit spin enumeration versus edge-parity partition enumeration; separate truncated integer-current sums with analytic tail allowances | Check source-set symmetric differences, overlaps, and factorial normalizations |
| Fixed bond defects | Re-enumerate perturbed spin laws, then compare with source/sourceless reweighting ratios | Check the essential partition denominator for increased and decreased positive couplings |
| Fourth-moment reconstruction | Compute joint moments of overlapping positive sources by rational enumeration | Check mixed-cumulant signs, coefficients, the exact reconstruction identity, and its finite-q bias |
| Three-spin Lee–Yang response | Closed characteristic function and explicit zeros versus spin enumeration and finite differences | Check root-response coefficients, variance centering, and entire derivatives, including evaluation at zeros |
| Compact squared-mass coordinates | Exact rational sequences and sampled complex evaluations | Check the sharp tail extremizers, spectral transport, finite-root completion, and global entire comparison |

The finite graphs include a chain, a triangle, and a square with a diagonal. They test identities valid for general finite ferromagnetic Ising graphs; the latter two are not simulations of the target nearest-neighbor cubic lattice. Abstract spectral parameters are not presumed to define probability laws. Binary64 checks are not interval-certified calculations.

The complete analytic proofs remain in [local odd projection](../work/local-odd-field-projection.md), [Lee–Yang coordinates](../work/lee-yang-coordinates.md), and [fourth-moment reconstruction](../work/fourth-moment-variance-reconstruction.md). The [addenda review](../work/review-lee-yang-addenda.md) explains the exact three-spin formulas, tolerances, and root-tail control.

## Additional DLR score identities

The independent continuation checker runs from this unit with

```sh
uv run --offline python checks/check_dlr_score_identities.py --output output/dlr-score-identities.json
```

Its [report](../output/dlr-score-identities.json) records 371 exact comparisons using only `fractions.Fraction`. It checks the degree-five six-star coefficient by enumerating all 64 spin assignments, including its biased-product coefficient and the absent degree-six component; it covers all 18 possible nonzero displacements of overlapping cubic stars. Independently normalized finite Boltzmann sums on a path, square and six-star check all score contacts, finite covariance range, neighboring covariance signs and a nonlinear discrete integration-by-parts identity.

The listed rational values are values of `tanh(beta J)`, not approximations to the critical coupling. These checks do not test the white-noise limit, the critical spin amplitude, or any continuum claim. The report records the exact source script's SHA-256, and the written infinite-volume arguments and independent reviews remain the mathematical proof.
