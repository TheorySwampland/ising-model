# Check

All Python checks run with `uv run` as required by the repository. They use the standard library and do not require a network dependency installation.

From this unit directory:

```bash
uv run python check/anisotropic_response.py
uv run python check/ward_bridge.py
uv run python check/auxiliary_response_wick.py
uv run python check/auxiliary_ward.py
uv run python check/bulk_improvement.py
uv run python check/lattice_os.py
```

Each writes a deterministic JSON report beside its script. The first two enumerate a small cube or star with integer Boltzmann weights at `beta = log(2)/2`; this value is not an estimate of the three-dimensional critical inverse temperature. The auxiliary response check uses exact rational matrices and polynomial dependence on `tanh(1)` to keep noncommuting source directions and omitted-contact errors visible. The stencil check verifies the quadratic-kernel commutator and a nonzero nonlinear-potential defect.

The second-batch pair check verifies conditional block factorization for a range-two observable on an eight-site nearest-neighbor path and checks the exact support separation of a local derivative improvement on a thirteen-cubed periodic lattice. It does not change the interaction graph of the original model. The stress/non-Gaussian certificate is independently checked analytically, including its exact Gaussian benchmark at dimension three quarters, in `work/review-stress-gaussian-criterion.md`.

The third-batch reflection check enumerates all 512 configurations of a three-by-three planar free graph. It checks a positive signed connected projection using a distinct, nonsaturating auxiliary probe, while every individual connected entry is negative. Two repeated-site representations verify exact cancellation between a nonzero Wick form and its contact cumulant. The plane Wick constants and separated-source bounds have independent analytic reviews rather than additional numerical copies of their proofs.

These checks verify signs, coefficients, and explicit counterexamples. Infinite-volume arguments, non-tightness, distribution-space transfer, and any conditional continuum implication are proved in the linked mathematical notes; no finite check is presented as their replacement.
