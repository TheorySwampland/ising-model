# Independent review of the batch-03 contact-mass manuscript

Reviewer: root. Author: curvature branch. Unit Ising 3.3.8. Review date: 2026-10-08 UTC.

**Reviewed body:** [contact-mass-batch-03.md](../work/contact-mass-batch-03.md), SHA-256
0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e.

**Disposition:** the complete manuscript was read and its CM1–CM21 derivation independently reconstructed. No mathematical correction is required. The native decomposition and lower bound may be adopted with their stated scope. The missing mass-weighted confinement estimate remains open.

## 1. Observations and the exact variance account

The crucial distinction is between the original spin-grid sigma-field \(\mathcal F_r\) and its enlargement by the whole FK geometry. Conditional on the latter, a cluster hitting the grid has a known sign, while every cluster disjoint from the grid retains an independent fair sign. Nearest-neighbor connectivity forces a cluster meeting one cell and avoiding the grid to remain inside that cell. Therefore CM3 is exact.

Applying conditional total covariance before averaging gives CM4–CM5, including signed source vectors. The remainder is a covariance of a random boundary-cluster predictor and is positive semidefinite. The manuscript correctly refrains from claiming entrywise positivity of that difference. Averaging over cluster colors gives CM7–CM9 without identifying geometry with the observed spin record.

## 2. Placement factor and scale-dependent remainder

The root counting in CM11 was reconstructed directly. For a root cluster of coordinate span \(d_i\), translations into \(\{1,\ldots,r-1\}\) have exactly \([r-1-d_i]_+\) choices in coordinate \(i\). Dividing the product by \(r^3\) gives the displayed factor, including the \(+1\) inside its definition. It tends increasingly to one for every finite cluster.

If the cluster lies inside \(B_T\), each span is at most \(2T\); \(r\ge4T+2\) makes the placement weight at least \(1/8\). Restricting its mass further to \(B_R\), \(R\le T\), proves CM15. The discarded term is exactly
\(E[|K(0)\cap B_R|;K(0)\not\subset B_T]\).
Neither almost-sure cluster finiteness nor an unweighted escape probability can be substituted for its uniform relative bound. The distinction from a complete sourced-plus-vacuum current component is necessary.

Monotone convergence recovers the old qualitative conclusion \(m_r\to\infty\). It does not furnish a rate for an \(R\) growing with \(T\).

## 3. Finite susceptibility and the delayed-kernel obstruction

The derivative in CM18 holds the original boundary law fixed while differentiating the finite conditional pressure. It is not a free-boundary derivative. DSS gives an upper comparison and does not supply the lower comparison needed by this attempted route.

The exact CM19 fractions were reconstructed algebraically. Their cell-sum values are \(208/91=16/7\), \(40/27\), and \(8/3\), with geometry remainder \(1976/2457=152/189\). Thus reduced fractions in the result file agree with the manuscript. The covariance difference matrix has positive eigenvalues \(988/2457\) and \(420/2457\).

The delayed allocation CM20 preserves every claimed kernel positivity, finite-range upper bound and the limiting covariance. Taking \(N_j\) increasing with \(N_j\ge j\) and \(F(N_j)\ge M_j\) proves the slow-growth assertion. This is a logical obstruction for that restricted collection of abstract properties. It is explicitly not another grid projection or another Ising measure, and does not refute a native lower bound that uses additional DLR information.

## 4. Source and verification scope

The whole manuscript, its checker and its recorded result were read. The checker contains an independent direct spin-weight marginal as well as the FK/color enumeration, so it addresses the finite normalization issue. Its 338 exact assertions were not rerun: the analytic proof and the already recorded successful execution resolve the identified risks without duplicate computation.

The original DLR, Edwards–Sokal coloring and critical-continuity inputs are the previously audited unit inputs. This review checks the new use of them, not a fresh proof of those primary theorems. The peer plane and sparse-reconstruction papers are explicitly not imported as a critical rate. Root did not re-review their entire inherited source chains, because no conclusion from them is a premise of CM4–CM21.

The adopted statements leave fixed pure-power normalization, full-sequence field/moment convergence, non-Gaussian amplitude and conformal covariance unresolved. This review is not an independent validation of a claimed solution to the complete problem.

