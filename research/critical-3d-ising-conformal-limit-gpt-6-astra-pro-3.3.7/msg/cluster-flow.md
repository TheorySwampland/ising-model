# Cluster-flow handoff

Unit: Ising 3.3.7. Batch: 004. Contributor: cluster-flow. Repository baseline: `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. The complete entry and both input documents were read before development. Writes are confined to this unit; no remote mutation was performed by this contributor.

## Result

The all-real-scale original critical theorem is (CF4): for the ordinary FK statistic
\[
U_{N,r}=\sum_{|x-y|_\infty\le r}a_N(x)a_N(y)1_{x\leftrightarrow y},
\qquad \operatorname{Var}U_{N,r}\le C(r/N)^3.
\]
It is a concentration statement and does not require its mean to vanish. The source is the original variance-normalized Gaussian window, not a surrogate FK source.

The proof has three independently checkable pieces: conditional expectation plus the classical zero-field Wick upper bound gives (CF6); the Gaussian-weighted covariance matrix has norm at most the smoothed susceptibility (CF10), by positive definiteness and Poisson summation; the Hilbert–Schmidt estimate (CF12) cancels that susceptibility against the actual source variance. The cutoff mask need not be positive semidefinite.

Consequences: the fluctuating FK variance debit is carried by pairs separated by more than any \(r_N=o(N)\), at every real scale, with centered \(L^2\) error \(O((r_N/N)^{3/2})\). A small-cluster cutoff is controlled separately in (CF18): both its fourth cluster mass and its effect on the variance compensation vanish once the short-pair mean is small. Combining with the root's separately reviewed scale-density estimate retains the exponent \(\eta\), giving error \(O((r/N)^\eta)\) on the positive logarithmic-density scale set.

This does not prove a positive macroscopic fourth-deficit gap. The remaining certificate is (CF23), a large-cluster fourth-mass-minus-variance estimate in the original ordinary FK law. The common source-pair marginal does not identify the FK and heat-bath configuration laws.

## Candidate disposition

The initial merger route produced the exact positive single-bridge raw deficit formula (CF25), with no statement of bondwise monotonicity on a graph with alternate paths. It also rejected \(D\ge ES_4\) even on homogeneous finite trees: the depth-four binary tree at \(\tanh J=3/5\), source on its sixteen leaves, has exact ratio `461993758264/510757876175 < 1`. The complete spin and FK recursions are (CF27)–(CF28). This strengthens the failure record beyond the previous increasing-degree complete-graph example, but it is not a counterexample to the fixed cubic critical model or to every positive forest comparison constant.

No new information telescope is claimed: peer 3.3.6 already treats a geometry-first variance debit under its different two-replica law. Its Sections 1–6 were checked and distinguished. The known gap in an auxiliary CJN monotonicity proposition is not used here. The zero-field four-spin inequality has an accessible primary switching derivation in Aizenman–Duminil-Copin, arXiv:1912.07973v4, Sections 3.1–3.2, equations (3.6)–(3.11), which was checked. Failed retrieval of the legacy Lebowitz PDF is explicitly recorded in the manuscript.

## Verification

Ran once:

```text
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/cluster_flow.py
```

Result: **PASS**, exact `fractions.Fraction` arithmetic. The main observation checks use 208 spin atoms and 200 ordinary FK atoms on a four-site path, a six-site ladder and a seven-site binary tree. They verify 101 pair identities, eighteen quadratic masks, including spectrally indefinite adjacency masks, and six small-cluster cases. An independent depth-two spin/FK enumeration calibrates nine tree moments before the depth-four rational recursion. A separate joined four-site spin law checks the single-bridge variance and raw deficit formulas. These tests target new matrix indexing and merger formulas; no repeat of the earlier zero-bias checker was run.

The complete [independent review](cluster-flow-review.md) by spectral-bridge returned **PASS**. Its only repair was a missing plus sign in displayed (CF22); this was corrected before the mathematical freeze, and changed no derivation. The review checked mathematical freeze `92f41f134ad944beadc26ee00dd306d8a802365d8dab28342879bd23e771a708`. The final manuscript differs only by replacing the requested-review footer with the completed review status and links. The root's scale-density dependency separately passed the [complete review](scale-density-review.md) against SHA-256 `09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1`.

Current artifact SHA-256:

| Artifact | SHA-256 |
| --- | --- |
| `work/cluster-flow.md` | `770364f508f81cadcc279067adcc7be0f45586884cf8a224fea912089c0c363b` |
| `check/cluster_flow.py` | `76b270f60ef8f4946eac473263fa0c1cf1d259b558143a1efc8c80507b0ad394` |
| `check/cluster_flow.json` | `633631f20ccfdbc0cd50468c1b5127df5ec00cdd207898a5955ac82addfada40` |

The source result and the root's optional scale-set application have separate review boundaries. No full-scaling-limit claim is made.
