# Separated analyticity from rotation and reflection positivity

**Later strengthening:** the [finite-mirror theorem](higher-point-analyticity.md) now proves the same separated analyticity for every existing normalized Ising tangent without the rotation hypothesis. Its cut-matrix continuation and propagation through projection ties use the inherited coordinate and diagonal mirrors. The conditional OS argument below is retained as a separately checked source-based proof and for its reconstruction and Ward-identity discussion.

**Status:** conditional obligation reduction. For every convergent subsequence of the Ising fields considered in [the compactness route](compactness-route.md), full \(SO(3)\) invariance of its moment hierarchy implies that every Schwinger distribution has a unique real-analytic representative away from all pairwise coincidences. Thus the problem's separated-point smoothness requirement is not an independent obligation once full rotation invariance has been proved. This result neither proves rotation invariance nor removes distributions supported on coincidence sets.

## Hypothesis

Write

\[
\mathcal C_n=\{(x_1,\ldots,x_n)\in(\mathbb R^3)^n:x_i\ne x_j\text{ for }i\ne j\}.
\]

Suppose \(X_{a_k}\Rightarrow X\) in \(\mathcal S'(\mathbb R^3)\), with \(X_a(f)=b_a\sum_x\sigma_xf(ax)\) and the fixed critical free Gibbs state in the problem. The normalization may be the variance normalization or a proposed pure power; no relation between different subsequences is needed here. The compactness note proves all of the following for this very subsequence:

* Every mixed Schwartz moment converges; its limit defines \(S_n\in\mathcal S'(\mathbb R^{3n})\), with \(S_0=1\).
* The distributions are real and invariant under simultaneous translations, permutations, and signed coordinate permutations.
* The hierarchy is reflection positive across \(x^0=0\), where \(x^0=x_1\) denotes the chosen Euclidean time coordinate.
* There are fixed \(K,N<\infty\) such that

    \[
    |S_n(f_1\otimes\cdots\otimes f_n)|
    \le n!K^n\prod_{j=1}^np_N(f_j),\qquad
    p_N(f)=\sup_x(1+|x|)^N|f(x)|.
    \tag{1}
    \]

Assume additionally that every \(S_n\) is invariant under simultaneous \(SO(3)\) rotations. Distributional invariance is sufficient. Together with the already inherited reflections, this is full Euclidean invariance.

The conclusion is

\[
S_n|_{\mathcal C_n}=s_n(x_1,\ldots,x_n)\,dx_1\cdots dx_n,
\qquad s_n\in C^\omega(\mathcal C_n).
\tag{2}
\]

In particular, it is the original moment distribution that has this representative. The argument does not introduce a different hierarchy agreeing with the moments only on some smaller set of separated tensor tests.

## Primary analytic input

[Osterwalder–Schrader II (1975)](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms-for-Euclidean-Greens-functions-II-with-an-Appendix-by/cmp/1103899050.pdf), Theorem 4.1, assertion \(A_0\), p. 288, gives analytic representatives near the positive-time difference-variable domain. Equation (4.4) identifies the original distributions. Section V.1, pp. 291–292, proves this by semigroup continuation, rotation, and the Malgrange–Zerner theorem; p. 292 explicitly identifies the real restriction with the original distribution. Page 289 distinguishes this analytic conclusion from Lorentzian temperedness: the stronger growth hypothesis \(E0'\) is needed for the estimates \(TE_r\), while the analytic argument assumes only

> “\(E0\), \(E1\) (invariance) and \(E2\) (positivity).”

Original \(E0\) uses Schwartz tests flat on all coincidence diagonals; see [OS I (1973), pp. 86, 88](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-31/issue-2/Axioms-for-Euclidean-Greens-functions/cmp/1103858969.pdf). Our full tempered distributions restrict continuously to that space. Every smooth compactly supported test in \(\mathcal C_n\) belongs to it.

The displayed dimension in OS II is four. Here its local proof is applied with three independent directions instead of four. To make this adaptation explicit, fix an ordered-time difference configuration \(\xi=(\xi_1,\ldots,\xi_k)\), \(\xi_i^0>0\), and take three independent vectors arbitrarily close to the time axis. For example, for sufficiently small \(\varepsilon>0\),

\[
e_1=(1,0,0),\quad e_2=(1,\varepsilon,0),\quad e_3=(1,0,\varepsilon)
\]

are independent and have positive scalar product with every \(\xi_i\). The inequalities persist in a neighborhood of \(\xi\). Small rotations sending these directions to the time axis therefore preserve the local ordered-time domain. Choose \(\delta>0\) small enough that every \(\eta_i=\xi_i-\delta(e_1+e_2+e_3)\) still has positive projection on all three directions. Use local coordinates

\[
\eta_i+\sum_{\mu=1}^3u_i^\mu e_\mu,\qquad u_i^\mu\text{ near }\delta>0.
\]

In the frame with time direction \(e_\mu\), the semigroup argument continues \(u_i^\mu\) while treating the other coordinates distributionally. The pairwise scalar products of the chosen \(e_\mu\) are positive, so positive values of the other \(u_j^\nu\) preserve the ordered-time condition in every one of these frames. The resulting \(3k\) independent coordinate directions supply the same local Malgrange–Zerner step. The product dimension changes from \(4k\) to \(3k\); neither the positive-time semigroup nor this local complex-analytic argument needs a fourth direction. No quantitative radius estimate from the later four-dimensional lemma is imported.

Thus the input used below is local analyticity in a neighborhood of every configuration with strictly ordered Euclidean times, representing the original distribution there. It does not depend on clustering or a claim about tempered boundary values at real Lorentzian times.

## Cover of the separated configuration space

Fix \(n\ge2\) and \(x=(x_1,\ldots,x_n)\in\mathcal C_n\). The bad time directions are

\[
\mathcal B_x=\bigcup_{i<j}\{e\in S^2:e\cdot(x_i-x_j)=0\}.
\tag{3}
\]

Each term is a great circle because \(x_i-x_j\ne0\). A finite union of great circles cannot cover the sphere. Choose \(e\in S^2\setminus\mathcal B_x\), and choose \(R\in SO(3)\) such that the first coordinate of \(Rx_i\) is \(e\cdot x_i\). These projections are pairwise distinct. There is consequently a permutation \(\pi\) satisfying

\[
(Rx_{\pi(1)})^0<\cdots<(Rx_{\pi(n)})^0.
\tag{4}
\]

The minimum of the finitely many successive gaps in (4) is strictly positive. The same \(R,\pi\) therefore work on a neighborhood \(U_x\subset\mathcal C_n\). A common translation, if required to place all times in the positive half-space, can be chosen uniformly on a smaller neighborhood; translation invariance then restores the original positions.

In the chart defined by \(R,\pi\), the analytic input gives a real-analytic density representing \(S_n\). Pull it back by the fixed rotation and permutation. Their absolute Jacobian is one, and distributional Euclidean invariance and permutation symmetry show that this pulled-back density represents the original \(S_n|_{U_x}\). This proves local existence in (2).

For completeness, the difference-variable form causes no identification loss. With \(\xi_j=x_{j+1}-x_j\), the linear map from \((x_1,\xi_1,\ldots,\xi_{n-1})\) to the ordered tuple has determinant one. Translation invariance makes the first factor Lebesgue measure. Consequently the analytic difference-variable representative gives the density on every compactly supported test in the ordered chart, including tests that are not tensor products.

If \(U_x\cap U_y\ne\varnothing\), the two local analytic densities represent the same distribution on the overlap. Their difference is continuous and integrates to zero against every compactly supported smooth test. It therefore vanishes everywhere on the overlap. The local densities glue to a unique \(s_n\in C^\omega(\mathcal C_n)\). This also proves that the original distributional Euclidean and permutation symmetries hold pointwise for \(s_n\). For \(n=1\), translation invariance alone makes the distribution constant; in this Ising model the constant is zero.

This proof includes tuples with equal times in the initially chosen coordinate system, collinear tuples, and any other separated configuration. Only pairwise distinctness is used to choose the local time direction.

## Reflection positivity and growth audit

The positive-time inequality available from the lattice is

\[
\sum_{m,n=0}^M S_{m+n}\bigl((\Theta\overline{F_m})\otimes F_n\bigr)\ge0
\tag{5}
\]

for finite families of Schwartz tests supported with all time coordinates positive. Here \(\Theta\) reflects all times and may reverse the order of variables; symmetry makes the reversal immaterial. This is at least as strong as the ordered positive-time test inequality used by the original OS construction. Its extension from tensor tests to arbitrary tests is by density and the continuity of each \(S_n\), as established in the compactness note.

Even the boundary-inclusive variant follows. If \(F_n\) is supported where all its time coordinates are nonnegative, set

\[
F_{n,\epsilon}(x_1,\ldots,x_n)
=F_n(x_1-\epsilon e_0,\ldots,x_n-\epsilon e_0).
\]

Its support lies where every time is at least \(\epsilon>0\), and \(F_{n,\epsilon}\to F_n\) in the Schwartz topology. Passing to the limit in the finite sum (5) proves the same inequality on the closed half-space. This argument uses the full distributions' continuity, not a lattice mollifier crossing a reflection plane.

The growth already proved in (1) also matches an explicit reconstruction theorem, although that stronger result is unnecessary for (2). In [Eckmann–Epstein (1979), pp. 97–99, condition S6 and Theorem 2](https://fiteoweb.unige.ch/~eckmannj/ps_files/Eckmann-Epstein1979_Article_Time-orderedProductsAndSchwing.pdf), S6 is the product estimate

\[
|S_n(f_1\otimes\cdots\otimes f_n)|\le K_0^n(n!)^L\prod_{j=1}^n|f_j|_s,
\qquad
|f|_s=\sup_{x,\,|\alpha|,|\beta|\le s}|x^\beta D^\alpha f(x)|.
\tag{6}
\]

Take an integer \(s\ge N\). Polynomial comparison gives \(p_N(f)\le C_s|f|_s\), so (1) implies (6) with \(L=1\). The paper treats an arbitrary Euclidean dimension and full tempered Schwinger distributions, including coincidences. Temperedness, symmetry, time translations, and (5) give its S1–S4; full rotations give S5. Theorem 2 reconstructs time-ordered products under S1–S4 and S6; Corollary 3 adds Poincaré covariance from S5. Clustering is still a separate issue in the target.

We do not identify a tensor-product norm estimate with the differently formulated \(E0'\) of OS II without a norm-conversion argument. The analyticity proof above avoids that conversion entirely, while (6) records the precise reconstruction convention verified by the existing bound.

## Contact distribution check

Off-diagonal analyticity alone does not determine how \(S_n|_{\mathcal C_n}\) extends across coincidence sets. A direct counterexample is real Gaussian white noise \(W\) on \(\mathbb R^3\), with

\[
\mathbb E[W(f)W(g)]=\int f(x)g(x)\,dx.
\tag{7}
\]

Its law is Euclidean invariant. Wick's formula and Cauchy–Schwarz give (1) for a sufficiently large fixed \(N\), since \(\|f\|_2\le C_Np_N(f)\) when \(N>3/2\). Positive-half and negative-half white noises are independent. For every positive-half polynomial \(F\),

\[
\mathbb E[\overline{F(\theta W)}F(W)]
=|\mathbb EF(W)|^2\ge0.
\tag{8}
\]

Thus this example has all the inputs of the analyticity theorem. Its two-point distribution is \(\delta(x-y)\), and its higher even moments are sums of products of pairwise delta distributions. Their restrictions to \(\mathcal C_n\) are zero for \(n\ge1\), so their off-diagonal representatives are analytic. The nonzero contact distributions remain.

This is a logical counterexample to deriving contact exclusion from OS regularity and rotations, not a proposed Ising scaling limit with the requested exponent. For the actual candidate, [the two-point contact argument](symmetry-reduction.md#two-point-contact-term) and [correlation-measure domination](correlation-measure.md) address extension across coincidences. When those results identify the full covariance with a locally integrable Riesz kernel, domination also excludes higher-point contact measures. The present argument then improves the already existing off-diagonal densities to analytic functions once rotations are established.

## Consequence for the Ward route

There is no need to assume smoothness in order to integrate the rotational Ward identities. Let \(A\) be a real skew-symmetric \(3\times3\) matrix, and let

\[
\mathcal L_AF=\sum_{i=1}^n(Ax_i)\cdot\nabla_iF.
\]

Assume the distributional identity \(S_n(\mathcal L_AF)=0\) for every \(F\in\mathcal S(\mathbb R^{3n})\), on the full configuration space, including neighborhoods of coincidence sets. Put

\[
F_t(x_1,\ldots,x_n)=F(e^{tA}x_1,\ldots,e^{tA}x_n).
\]

The map \(t\mapsto F_t\) is differentiable in the Schwartz topology and \(\partial_tF_t=\mathcal L_AF_t\). Therefore

\[
\frac{d}{dt}S_n(F_t)=S_n(\mathcal L_AF_t)=0.
\tag{9}
\]

This gives invariance under every rotation generated by \(A\); the three coordinate generators generate \(SO(3)\). The same reasoning works if the identity is first known for compactly supported smooth tests, because their rotated supports stay compact and the resulting invariance extends by Schwartz continuity.

The logical order may therefore be:

1. Obtain a subsequential law and its inherited tempered hierarchy and reflection positivity.
2. Prove the rotational Ward cancellation at the distribution level and use (9).
3. Apply (2) to obtain separated real analyticity.
4. If the remaining distributional special-conformal Ward identities hold, restrict them to \(\mathcal C_n\); their smooth coefficients and (2) make them classical pointwise identities. When similarity covariance with the same specified exponent \(\Delta\) is also available, use [the finite conformal bridge](conformal-bridge.md), retaining its global-domain argument. Full pure-power convergence is one previously proved source of the required dilation covariance.

The unproved rotational cancellation in [the lattice Ward route](lattice-ward-route.md) is not supplied by (9). Neither convergence of the full family, pure-power normalization, covariance normalization, special-conformal covariance, clustering, nor non-Gaussianity follows from (2). It also does not prove pointwise convergence of microscopic lattice correlations. It proves regularity of the already existing limiting distributions.

With the later finite-mirror theorem, step 3 can precede step 2. The separate [lattice hierarchy theorem](lattice-higher-point-convergence.md) now also proves locally uniform convergence of microscopic correlations on separated compact sets along every field-convergent sequence. The [quantitative analyticity theorem](quantitative-higher-analyticity.md) gives a complex radius proportional to minimum pair separation. The rotational and special-conformal cancellations remain independent obligations; these conclusions do not remove the cubic angular harmonics.

## Verification record

The source audit was performed on 2026-09-29. OS II's primary Project Euclid PDF was accessible through indexed primary page text for pp. 288, 289, 291, and 292, but direct PDF delivery returned a firewall response. No downloaded or visually checked OS II PDF is claimed. A [durable extraction record](../input/source/os-ii-analytic-extract.md) preserves short exact spans, page locators, retrieval queries, and the extraction limitation. The decisive distribution-identification statement is the final paragraph before Lemma 5.1 on p. 292; this supplements the partially dropped equation (4.4) in the indexed p. 288 text. The growth distinction is explicit in the paragraph before Theorem 4.3 and the opening paragraph of Section V on p. 289.

The Eckmann–Epstein author PDF was downloaded to a temporary directory, and printed p. 98 was rendered and visually checked. Its SHA-256 is `7d347b48bf9bc5681e45a62c1bd9053e968a2cb7b571a3186faca3d27c97ad72`. That source checks the exact product growth norm; it is not substituted for the OS II local analyticity result.

An independent agent verified the OS II theorem scope, original-distribution identification, the distinction between \(E0\) and \(E0'\), and the dimension-three adaptation. Its subsequent full-draft review passed the theorem, test-space identification, reflection positivity, chart gluing, explicit three-direction geometry, white-noise counterexample, and Eckmann–Epstein bound. Its requested clarification retaining the conformal bridge's similarity and exponent assumptions has been incorporated.
