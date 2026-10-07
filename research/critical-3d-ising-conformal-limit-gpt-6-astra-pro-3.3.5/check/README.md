# Check

All Python checks run with `uv run` as required by the repository. They use the standard library and do not require a network dependency installation.

From this unit directory:

```bash
uv run python check/anisotropic_response.py
uv run python check/ward_bridge.py
uv run python check/auxiliary_response_wick.py
uv run python check/auxiliary_ward.py
```

Each writes a deterministic JSON report beside its script. The first two enumerate a small cube or star with integer Boltzmann weights at `beta = log(2)/2`; this value is not an estimate of the three-dimensional critical inverse temperature. The auxiliary response check uses exact rational matrices and polynomial dependence on `tanh(1)` to keep noncommuting source directions and omitted-contact errors visible. The stencil check verifies the quadratic-kernel commutator and a nonzero nonlinear-potential defect.

These checks verify signs, coefficients, and explicit counterexamples. Infinite-volume arguments, non-tightness, distribution-space transfer, and any conditional continuum implication are proved in the linked mathematical notes; no finite check is presented as their replacement.
