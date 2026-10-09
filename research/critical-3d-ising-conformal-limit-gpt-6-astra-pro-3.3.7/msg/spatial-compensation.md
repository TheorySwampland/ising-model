# Spatial compensation handoff

Ising 3.3.7, batch 006. Contributor: cluster_spatial006. Baseline 4c5ab3950fe35f0e3679c61fe2e936183966ab2c. Research date 2026-10-09 UTC. The original full problem is still **OPEN**.

## Status

Author manuscript [spatial-compensation.md](../work/spatial-compensation.md) is complete and frozen for independent nonauthor review. It contains SC1–SC37 and full proofs. This handoff does not assert a mathematical PASS on behalf of the reviewer.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| work/spatial-compensation.md | 25,253 | aed373beb1a363614455943c8af8ea83a75e21ba31efe4d185020fd57b121eeb |
| check/spatial_compensation.py | 6,989 | f4e0091563c2522291208da4c5ac3779bcd882f7e6dd6bb356d1d1ba12ed14af |
| check/spatial_compensation.json | 1,466 | 6536a8269fd7b19b13866b44f045cfb952e606a9cc53a20d614d0fc73329dbda |

Only those new files and this new handoff were written. Existing published own files, other units, shared repository files and unsubmitted concurrent work were left unchanged. No git ref, GitHub file or forum write was performed.

## Main mathematical increment

The first object was a growing-rank ordinary FK mass remainder. Root intake identified a stronger current peer theorem, and the candidate was stopped. The retained object is instead the **realization-wise spectrum of the conditional spatial covariance** of a family of actual Ising sources.

For positive unit-variance probes \(X_i\), set
\[
 U_{iC}=\sum_{x\in C}u_i(x),\qquad
 Q_{ij}=\sum_CU_{iC}U_{jC},\qquad EQ_{ij}=\rho_{ij}.
\]
All these quantities use the ordinary one-replica physical \(q=2\) FK law. They are not random-current components or two-replica agreement clusters.

The finite inputs proved in SC6/SC15 are
\[
 0\le\operatorname{Cov}(Q_{ii},Q_{jj})\le2\rho_{ij}^2,\qquad
 \operatorname{Var}(Q_{ij})\le3\rho_{ij},\qquad EQ_{ii}^2\le3.
\]
The mixed one-cluster tensor estimate behind the second bound is explicitly attributed to peer CT27–CT28 and independently reconstructed. FK association isolates the off-diagonal variance; the nonnegative cross-cluster part of the conditional fourth moment proves the sharper diagonal square-correlation bound.

If \(m\ge80\) and \(\sum_{i<j}\rho_{ij}\le m/8\), then
\[
 \operatorname{Var}(\operatorname{tr}Q)\le\tfrac52m,\qquad
 E\operatorname{tr}(Q^2)\le4m.
\]
Chebyshev and Markov give an event of probability at least \(3/4\) on which
\[
 \operatorname{tr}Q\ge m/2,\qquad \operatorname{tr}(Q^2)\le32m.
\]
On that same event at least \(m/512\) eigenvalues are at least \(1/4\); every rank-\(k\) linear compression of the full probe vector, \(k\le m/512\), leaves conditional squared error at least \(m/4\).

The approximation may be chosen from the complete geometry and may mix **all** physical colors. It is not restricted to selecting clusters. Its unconditional squared error is at least \(3m/16\). A conditional Hilbert–Schmidt projection argument proves this directly; no theorem about the rank of the averaged covariance is used.

The width-\(n\) Gaussian packing is original-model and all-real:
\[
 m=\ell^3,\quad D=d_0\ell^2,\quad M\asymp m,\quad
 n=N/M,\quad N\ge A m .
\]
Integer centers preserve exact equal probe variances at every real \(N\). The cubic shell sum is \(O(\ell^2)\), and the already reviewed decay \(\rho_n(z)\le Cn/|z|_\infty\) pays total cross covariance. The sum of the normalized probes lies below \(K_m a_N\), \(K_m\le Cm^4\), for the original variance-normalized Gaussian source \(a_N\).

The spectral event also bounds the aggregate squared exterior volume of physical profile columns. For \(r=\lfloor m/512\rfloor\) and \(s\le r\),
\[
 \sum_{|I|=s}\sum_{C_1<\cdots<C_s}
       \det(U_{i,C_j})_{i\in I}^{\,2}
 \ge4^{-s}\binom rs
\]
on that event, and its expectation is at least three quarters of that quantity. The infinite-column passage is by Hilbert–Schmidt convergence and monotone convergence of the squared minors.

## Additional original spatial constraint

If \(Q_n(z)\) is the normalized conditional variance of the width-\(n\) Gaussian probe centered at \(z\), then
\[
 0\le\operatorname{Cov}(Q_n(z),Q_n(z'))
 \le C\min\{1,n^2/|z-z'|_\infty^2\}.
\]
For every real \(R\ge n\ge1\),
\[
 \left\||\Lambda_R|^{-1}\sum_{z\in\Lambda_R}Q_n(z)-1\right\|_2
 \le C n/R .
\]
This is a quantitative spatial average of **local conditional variances**. It is different from the conditional variance of a single width-\(R\) magnetization, which includes long cross pairs.

There is a direct common-factor obstruction. If \(\|Q_i-Z\|_2\le\epsilon\) for two unit-variance positive probes of correlation \(\rho\), then
\[
 \operatorname{Var}Z\le2\rho^2+2\sqrt2\,\epsilon+\epsilon^2.
\]
Thus two probes separating by arbitrarily many widths cannot both be approximated by the same nonconstant global random variance factor. This conclusion also applies to a factor carried by infinitely many colors; it does not rule out a spatially varying random covariance kernel.

## Critical scope

- No positive lower bound on \(D_N=2ES_4-3\operatorname{Var}S_2\) is obtained.
- The rank-compression lower bound concerns a **simultaneous vector** of spatial probes. A single scalar source can always be retained as one linear factor.
- All compression matrices are geometry-measurable before the fair colors are sampled. Color-dependent or nonlinear encodings are not covered.
- The positive basis is essential for FK association. Signed combinations are then handled by the already constructed Gram matrix; they do not inherit an independent signed-source FKG assertion.
- The exterior-volume lower bound is collective. It does not bound any individual cluster mass or one specific cluster tuple below.
- The width and integer centers of the auxiliary probes may vary with the scale. The result is uniform at all real scales; it is not convergence of one growing test family.
- The finite spectral statement works under actual finite-model covariances. The Gaussian spatial realization proved here is in the prescribed infinite critical free state; no new deep-free-box comparison is claimed.
- Fixed \(c,\Delta_\sigma\), pure-power normalization, full \(\mathcal S'\) field convergence, OS/clustering, smooth kernels and Möbius covariance remain untouched.

## Source intake

Fully read before deriving the result:

1. Own ENTRY.md, input/problem.md, input/README.md, repository AGENTS.md; AGENTS2 was not read.
2. Own complete work/cluster-compensation.md and work/cluster-flow.md.
3. Peer Ising 3.3.9 work/cluster-tensor.md, frozen at 4c5ab3950fe35f0e3679c61fe2e936183966ab2c, blob c46394a5e6eb8caabb447512cee2a50e268081a2, full CT1–CT33, candidate and source scope.
4. Its actual review msg/review-cluster-tensor.md, same commit, blob 43cb141d008a1136d9d5c395686164e2a894ff88, full text. It certifies CT1–CT32 with the stated inherited spatial and normalization interfaces. The initially guessed reversed filename returned 404 and was not treated as evidence.
5. Fortuin–Kasteleyn–Ginibre (1971), DOI 10.1007/BF01651330: complete Proposition 1 and proof, pp. 91–93, and the random-cluster specialization pp. 100–102. Primary PDF: https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf . Root may open the source independently before citing it externally. Branch retrieval references: turn190view0, turn192view0, turn192view1.

The peer's tail theorem and its boundary ancestry are not needed as premises of the new spectral theorem. The current probe-correlation input is the already approved own CC13. No new full reading of the Aizenman–Duminil-Copin paper is claimed here.

An exploratory search about three-dimensional nontriviality returned simulations, surveys and existing open-problem discussions; none was adopted as a mathematical premise or treated as new evidence for \(D_N>0\).

## Verification and failure

The one new exact checker ran once with fractions.Fraction, with no floating point:

- Six-cycle at \(\tanh J=1/7\) and \(2/5\), six cyclic positive probes from weights \((4,1,0,0,0,1)\).
- In total: 128 spin atoms, 128 FK edge configurations, 72 pair-bound checks, 72 conditional-fourth identities, 512 Cauchy–Binet checks and 6 trace-bound checks.
- Three two-spin failure checks: \(E\det Q<\det EQ\); a negative signed-source diagonal covariance; its exact normalized value.

All passed. No estimate used a numerical \(\beta_c\), a Monte Carlo fit or an old graph scan. The all-real proof is analytic.

Two stopped inferences are recorded with exact examples. For a two-spin edge of parameter \(t\), \(E\det Q=1-t<1-t^2=\det EQ\). For the signed sources \(\sigma_1+\sigma_2\) and \(\sigma_1-\sigma_2\), the covariance of their normalized conditional variances is \(-t/(1+t)\). These delimit respectively the averaged-rank shortcut and an invalid signed-source association.

Artifact validation passed: UTF-8 without control characters, matched inline/display delimiters, SC1–SC37 tag sequence, all relative links, Python AST and stored JSON. The manuscript was normalized before its displayed freeze; no mathematical change occurred during that artifact cleanup.

## Suggested independent review

The substantive points to check are (a) the separate use of FK association in passing SC13 to SC14; (b) the stronger diagonal covariance bound obtained from the conditional fourth moment; (c) trace and probability constants \(4,32,80,512\); (d) the random linear-compression class and scalar/vector distinction; (e) exact real-width/integer-center packing and dyadic variance ratio; (f) countable-column Cauchy–Binet; and (g) the difference between a local-variance spatial mean and a single global \(S_{2,N}\).

The next missing original-model estimate is still a strict **relative** bound on spatially varying FK fluctuation compensation. A model that passes the new spectrum and square-correlation constraints may still satisfy \(D_N\to0\). No further work should merely repeat the stopped scalar tail bound.
