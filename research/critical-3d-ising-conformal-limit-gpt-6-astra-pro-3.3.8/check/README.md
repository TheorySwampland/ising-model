# Reproducible checks and their scope

These checks accompany Ising 3.3.8 batch 01. The universal results are proved in the manuscripts and their independent reviews. Finite enumeration verifies algebra and calibrates failure examples; it is not a simulation or proof of the critical three-dimensional scaling limit.

Run the commands below from this unit directory, using the repository's `uv` convention. The first two programs write their companion JSON report. The independent review program writes JSON to standard output.

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_projection.py](check_projection.py) | [projection-result.json](projection-result.json): 21 exact projection/tower/orthogonality assertions and 36,864 conditional-covariance comparisons | All 4,096 spin configurations of a free \(3\times2\times2\) cubic graph, \(\tanh K=1/3\); exact integer weights and rational arithmetic. This temperature is not asserted to be \(\beta_c\). |
| [check_block_mechanism.py](check_block_mechanism.py) | [block-mechanism-result.json](block-mechanism-result.json): 2,106 exact check groups, 1,952 cosine diagnostics | Finite spin/FK enumeration for a path and a cycle, full joint covariance, Wick replacement/deletion bounds, and selected-tail counterexample. The cosine remainder diagnostics use floating arithmetic. |
| [uniqueness_hessian.py](uniqueness_hessian.py) | [uniqueness-hessian-result.json](uniqueness-hessian-result.json): formal 2/3-site identities, nine polynomial certificates, 72 exact graph calibrations, and 203-partition witness checks | Exact algebra uses the standard library. Optional exploratory floating portions use NumPy and do not prove the larger-source conjecture. The saved default run includes these portions. |
| [review_uniqueness_independent.py](review_uniqueness_independent.py) | [review-uniqueness-independent-result.json](review-uniqueness-independent-result.json): PASS | Independent polynomial implementation, with no author-checker imports: 30-monomial identity, three square-completion certificates, all 203 partitions, and the polarized witness as a polynomial in the pair correlation. |

```sh
uv run python check/check_projection.py
uv run python check/check_block_mechanism.py
uv run python check/uniqueness_hessian.py --output check/uniqueness-hessian-result.json
uv run python check/review_uniqueness_independent.py
```

The source-response report records Python 3.12.14 and NumPy 2.3.5. A fresh environment lacking NumPy can run the author's full exploratory program with `uv run --with numpy==2.3.5 python check/uniqueness_hessian.py --output check/uniqueness-hessian-result.json`. The other three programs require only the Python standard library. No repository-level dependency file is changed for these checks.

The higher-order source scan uses seed 3804, 256 finite graphs at each of four sizes, orders 6/8/10/12, and a declared numerical violation threshold. The positive-ray scan uses seed 3801 and a 1,001-point phase grid to bracket a sign change. It does not certify the entire pre-zero phase interval; small numerical eigenvalues are not exact positivity certificates. The 72 exact graph calibrations use seed 3808 and rational edge parameters.

The authors' runs and the separate independent proof audits are already recorded. Re-run when changing the corresponding identity, discovering a discrepancy, or reproducing the result for a new purpose. Repeating the same finite checks without new evidence will not settle the macroscopic source inequality or the scale-flow problem.
