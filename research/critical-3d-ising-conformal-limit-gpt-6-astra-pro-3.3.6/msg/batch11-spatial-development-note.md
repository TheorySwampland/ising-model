# Batch 11 spatial development and handoff

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Contributor: spatial branch. The coordinator co-developed the global manuscript by proposing its complete trace-budget optimization. Both new mathematical manuscripts await a full nonparticipant review.

## 1. Task and completed reading

The root AGENTS.md and this unit's ENTRY.md, input/problem.md, and input/README.md were read in full before development. The original critical free-state, pure-power normalization, full-mesh limit, all Schwartz mixed moments, non-Gaussian law, OS requirements, and full Möbius covariance remain the completion target.

The complete local texts of the frozen Gaussian-source comparison, Batch 10 spatial manuscript, and Batch 10 trace-compatibility manuscript were read. They were not edited. In particular, the known optimality of all diagonal weights on the original ball was treated as a starting constraint, not repeated as a new result.

## 2. New completed drafts

### Full-space Gaussian-source observers

[work/batch11-spatial-global-observers.md](../work/batch11-spatial-global-observers.md), GO1–GO25.

Initial mathematical freeze SHA256: 38f6bace104981af424bd1972a35ce4ebfd1e22f6db8b67748cfaf30d4857c09.

The sole subsequent correction before review changed the Theorem 5.6 citation from “PDF pp. 27–28” to its printed pp. 28–29. It changed no mathematical statement or proof. The resulting manuscript SHA256 is ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081.

At every fixed \(R\ge1\), for the original Gaussian source,

\[
F_R(i)\le C\lambda_R\frac{R}{R+|i|},\qquad
\sum_{i\in\mathbb Z^3}s_i^p\asymp_p
\lambda_R^pR^{3-3p}\quad(p>3/2).
\]

Optimizing over every finite observer set and admissible diagonal strengths, with trace budget \(\tau\ge0\),

\[
\sup_{\substack{I\ {\rm finite},\,M\preceq I\\
\operatorname{Tr}M^2\le\tau}} A
\asymp
\min\left\{
\frac{\lambda_R^2}{R^3\mathcal B(2R)},
\frac{\sqrt\tau\,\lambda_R^2}{R^{9/2}}
\right\}.
\]

The lower bound uses uniform strengths on the original ball, multiplied by one scalar. The upper bound applies to any location, cardinality, and spacing of the finite set. It combines the source tail with translated-ball Gram estimates after partitioning the lattice into source-sized cubes.

Consequently \(A\le C\sqrt{\operatorname{Tr}(M^2)/R}\) globally. The potential strategy of taking order \(R^4\) or more observers while keeping the trace bounded is excluded for this diagonal channel. The result is not a lower bound on the actual thermal response.

### The remaining anti-concentration criterion

[work/batch11-spatial-growth-criterion.md](../work/batch11-spatial-growth-criterion.md), HG1–HG16.

Initial mathematical freeze SHA256: edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0.

For the actual critical two-point function,

\[
B(2^n)\asymp\sum_{j=0}^n\frac{\chi(2^j)^2}{2^{3j}}.
\]

This proves that a uniform nonzero optimized diagonal signal is equivalent to

\[
\frac{\chi(R)}{\chi(r)}
\ge c_g(R/r)^{3/2+\varepsilon}
\quad\hbox{for all }1\le r\le R
\]

for some fixed \(\varepsilon>0\), or to a fixed-dilation expansion strictly beyond the \(3/2\) threshold. Dyadic interpolation, all real radii, bounded starting scales, and the exact two-scale quantifiers are proved explicitly. The criterion itself is still unproved for the actual model.

## 3. Decisions, failed shortcuts, and scope

* The initial coarse full-space estimate used \(F_R(i)\le C\min\{\lambda_R,R^3/(R+|i|)\}\). It already ruled out the finite-cardinality escape, but lost the actual susceptibility amplitude. The sliding-scale infrared input supplies the stronger tail required for a matching theorem.
* The full-space coefficient upper bound cannot be obtained by only multiplying a global \(L^2\) source estimate by \(u_i^2\le1\); that omits the bubble normalization. The final proof uses a separate local Gram constraint on each cube.
* The Fourier normalization in the printed sliding-scale proof was not copied without checking. Its required application was reconstructed with explicit \(L^3\), the Poisson-summed Gaussian, the \(1/\beta\) term, and the high-momentum remainder. See the [source audit](batch11-spatial-source-audit.md).
* The exact growth criterion uses uniform ratios \(\chi(R)/\chi(r)\). An absolute lower bound at \(R\), a guessed exponent, or some selected favorable scales were not substituted for this condition.
* No abstract spectral or power-profile example was called an actual Ising counterexample. No numerical experiment or new model scan was needed.

## 4. Review boundaries and next work

The spatial contributor developed both manuscripts; the coordinator contributed the final all-budget theorem of the global manuscript. Neither role counts as its nonparticipant review. A separate contributor should reconstruct GO1–GO25 and HG1–HG16, including the Gaussian Fourier profile, spectral domains, free-state passage, block padding, trace lower witness, Hardy constants, and the dyadic-to-real quantifiers.

The manuscripts do not prove that the optimal coefficient stays positive, and even such a proof would still leave the physical fourth-deficit lower bridge. The direct next spatial question is the uniform relative lower growth in HG4, or a physical argument that bypasses this diagonal coefficient entirely. The source, normalization, and original continuum completion requirements have not changed.

No navigation file, predecessor unit, peer unit, shared rule, or previously frozen mathematical manuscript was modified by this branch. No commit or forum post was made. Any further change to the initial freezes should be recorded together with the independent review that requested it.
