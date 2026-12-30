# Native deletion and source-transport audit for batch 17

Research date: 2026-10-07 UTC. Reviewer: root, independent Ising unit 3.3.2. The read-only repository checkpoint is [24ec79bc14b0d014a86616548f0d9550ccb45df8](https://github.com/TheorySwampland/ising-model/commit/24ec79bc14b0d014a86616548f0d9550ccb45df8). Four peer proofs and their four complete self-reviews were read. This document records an independent reconstruction of the stated arguments; neither the upstream self-review labels nor a file hash is mathematical certification. No peer file was edited.

The own unit's 378 published files agree byte for byte with the initial remote snapshot. Its complete original target remains open. Relative to own publication 4aee7e7c, the snapshot adds fifteen files in the peer unit, belonging to three new mathematical packages. The exchangeable-transport package was already present in the parent of that publication but was not adopted in batch 16; it is first fully read here.

## 1. Read object and retained scope

All paths in the following table are relative to the equal-status peer unit research/critical-3d-ising-conformal-limit-gpt-6-astra-pro. The source bodies are preserved separately at the pinned checkpoint.

| Proof | Git blob | Body bytes | Fresh mathematical read |
|---|---|---:|---|
| work/two-source-deletion-stability.md | 1359fc64341c374f7cca4f5a8858e208b87eabfa | 18891 | Complete |
| work/screened-deletion-response.md | 40f45841803330e05faa715bf47a154973f7d300 | 24129 | Complete |
| work/exchangeable-transport-gap.md | 3c884e31998fc3c058417c750cf06839396a956b | 18805 | Complete |
| work/wire-transport-invariance.md | 278aff2e857adf655e66267bc92c2fca0f3b842e | 26109 | Complete |

The corresponding review blobs are fd0c599ffb00290ab903fa9ad50975e5a143f7c7, c59b678832957f412141f4d5b22855baafa31da1, 0f65f6b2c47f36a335d09d2e36786d91a0752bfa, and 028bfe4a462ea02ea1ad5b28a514c385bc5e4eaa. All were read completely. Upstream computation reports are not re-executed or independently certified in this audit. The mathematical conclusions below follow from the proofs and explicitly retained inputs.

Write \(G\) for the covariance of one finite free zero-field pair ferromagnet and
\[
D(a,b,c,d)=-\kappa_4(M_a,M_b,M_c,M_d),\quad
d(a)=D(a,a,a,a),\quad V_a=\langle M_a^2\rangle,\quad
\delta_a=\frac{d(a)}{2V_a^2}.
\]
Nonnegative sources are nonzero when used in a denominator. The current experiment \(Q_a\) samples an ordered pair with probability \(a_xa_yG(x,y)/V_a\), then an \(xy\)-sourced current and an independent vacuum current. Their full positive-support component containing the first marked occurrence is retained. It is not the physical two-sourced-current contact experiment.

## 2. Fourth-source inequality and its previous occurrence

Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, bounds every scalar connected two-spin covariance at arbitrary signed external field by its zero-field value. Its negative Hessian at zero is therefore positive semidefinite. Contracting the two fixed marks with nonnegative coefficients gives the positive semidefinite form
\[
(h,k)\longmapsto D(a,b,h,k)\qquad(a,b\ge0)
\]
on signed derivative slots. This is a Hessian statement at zero field, not finite-field Loewner monotonicity.

The source proof was reopened through its finite induction, Lemma 2.1, and the derivative passage proving Corollary 1.3. The induction decreases either the number of perturbed sites or the number of vertices. The common-field mixture is used as an inequality, not as a simultaneous exact mixture identity. Its scalar lemma selects a hyperbolic-tangent parameter using the two rational inequalities whose left sides sum to two. FKG supplies the nonnegative conditional influence coefficients. These steps cover arbitrary finite nonnegative pair couplings and signed finite background fields. The displayed HTML date is not treated as a new revision of the explicit v3 identifier. No strong-spatial-mixing statement at criticality is imported.

With \(A=d(u)\), \(B=D(u,u,u,v)\), \(C=D(u,u,v,v)\), \(E=D(u,v,v,v)\), \(F=d(v)\), the three positive forms give
\[
B^2\le AC,\qquad C^2\le BE,\qquad E^2\le CF.
\]
If \(C=0\) the mixed inequality is immediate. Otherwise multiplication and cancellation give \(C^2\le AF\). Two additional applications of Cauchy–Schwarz give
\[
|D(a,b,c,d)|\le d(a)^{1/4}d(b)^{1/4}d(c)^{1/4}d(d)^{1/4}
\]
for nonnegative sources. Lebowitz supplies nonnegativity on that cone and absolute-envelope domination for arbitrary signed slots.

This is an independently agreeing peer derivation, not a newly established inequality in unit 3.3.2: [gaussian-pinning-residual.md](gaussian-pinning-residual.md), AT2–AT6, and [review-pinning-and-inverse-covariance.md](review-pinning-and-inverse-covariance.md), Section 7, already contain the same three-slice proof. Those exact sections were reread to prevent duplication. The earlier fourth-root Minkowski and discrete Gaussian convolution arguments remain credited to their original files.

The form indexed by arbitrary source pairs is a different object. Positivity in two derivative slots does not imply positivity after signed contraction of both pairs. The peer's one-edge source-square example and this batch's native translated-dipole example are consistent with all the preceding inequalities.

## 3. Real deletion identity and correct field coupling

For fixed marks \(a,b\), let \(K\) be the complete component in the \(ab\)-sourced-plus-vacuum experiment. Complete component factorization, then finite switching, gives
\[
G(x,y)-\mathbb E_{Q_{ab}}G_{H\setminus K}(x,y)
=\frac{D(e_a,e_b,e_x,e_y)}{2G(a,b)}.
\tag{P1}
\]
A deleted query point has deleted covariance zero, including a diagonal query. Crossing counts vanish in both currents. Every exterior multiplicity is summed, so no parity-only surrogate is introduced.

The exact first equality of Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (A.7), and its complete-component proof in Lemma A.1 were reopened. The four-point source normalization is its (3.11), already retained in this unit. The equality in (P1) uses the physical contact probability; the later inequality in (A.7) is not substituted for it. Infeasible channels have zero mixture mass and are omitted before division.

Multiplying by the actual \(u_au_bG(a,b)/V_u\) and by \(v_xv_y/V_v\), and summing, proves
\[
\epsilon_{u,v}
=\mathbb E_{Q_u}\left[1-\frac{V_v^{(K)}}{V_v}\right]
=\frac{D(u,u,v,v)}{2V_uV_v}
=\epsilon_{v,u}
\le\sqrt{\delta_u\delta_v}.
\tag{P2}
\]
This reciprocity retains both original variances and all ordered source occurrences. For \(v=u\), it is exactly \(\epsilon_{u,u}=\delta_u\).

For a deterministic hole \(S\), couple the FK configuration with that obtained by deleting every edge incident to \(S\), using monotone finite heat-bath updates. Every lower surviving cluster lies in one upper cluster. In an upper cluster, let \(A\) be its nonnegative \(v\)-mass, \(B_j\) the masses of its surviving children, and \(B_0=A-\sum_jB_j\) the deleted mass. Give the children independent fair signs \(\xi_j\). Choose the upper sign to be \(\xi_j\) with probability \(B_j/A\), or a fresh fair sign with probability \(B_0/A\). Zero-mass clusters use a fresh sign.

Different upper clusters use disjoint randomness, so both complete spin marginals are the genuine Gibbs marginals. Conditional on the two bond configurations,
\[
\mathbb E[\zeta\xi_j]=B_j/A,\qquad
\mathbb E\left(A\zeta-\sum_jB_j\xi_j\right)^2=A^2-\sum_jB_j^2.
\tag{P3}
\]
Averaging yields squared envelope error exactly \(V_v-V_v^{(S)}\). The error covariance is entrywise nonnegative: within one upper cluster it is \(2(1-B_i/A)\) in a common surviving child, \(1-(B_i+B_j)/A\) in distinct children, \(1-B_i/A\) between a child and a deleted site, and one between deleted sites. Hence the same coupling controls every signed or Hilbert-valued probe dominated by the deterministic envelope \(v\).

The scalar mass-weighted inheritance construction already appeared in the peer thermal-curvature input audited by [review-thermal-and-domain-sources.md](review-thermal-and-domain-sources.md). The new package's useful retained interface is the joint actual-hole law, the independently specified second envelope, and the simultaneous signed/Hilbert error control. It is not counted as the first scalar martingale coupling.

Choose this coupling conditional on the actual \(K\). The upper field's conditional marginal is always the original field law, so that field is independent of \(K\). Combining (P2) and (P3) gives
\[
W_2^2\!\left(\mathcal L(M_v/\sqrt{V_v}),
  \mathbb E_{Q_u}\mathcal L(M_{v,H\setminus K}/\sqrt{V_v})\right)
\le\epsilon_{u,v}\le\sqrt{\delta_u\delta_v}.
\tag{P4}
\]
Adaptive probe rules require a single deterministic envelope. They do not permit replacing \(V_v\) by an adaptive signed variance. The independent-spin examples check the sharp constant and exponent, and their opposite parity supports show why a full-TV replacement is false.

At fixed finite source supports, free-box spin moment convergence passes the right side. The original field marginal converges; any subsequential deleted-probe law limit obeys (P4) by lower semicontinuity. This does not assert a unique infinite random-deleted-domain Gibbs law. Source scales grow only after this statement. No positive original critical response is obtained.

## 4. Boundary screen and history quantifier

Let \(K\subset E(U)\) and let \(L\) be arbitrary pre-existing edge deletions. For queries \(x,z\notin U\), cutting every surviving edge crossing \(U\) removes all influence of modifications inside \(U\). GKS therefore compares the \(K\)-deleted covariance with the free exterior covariance in the required direction.

There is a sharper vertex screen. Write \(Z(A)\) for the vacuum-current partition on an induced vertex set and \(W(A)=Z(A)^2\). The ratio \(Z(A\cup\{v\})/Z(A)\) is the expectation of a cosh of the neighboring spin sum. Its expansion has nonnegative even-spin coefficients. GKS and the addition of nonnegative terms make this ratio increase with \(A\), proving vertex-set log-supermodularity. For a full marked component \(C\subset H\setminus U\), this gives
\[
\frac{W(H\setminus C)}{W(H)}
\le
\frac{W(H\setminus(U\cup C))}{W(H\setminus U)}.
\]
Summing its raw connected component weights yields
\[
Q_{xz}(C\cap U=\varnothing)\le G_{H\setminus U}(x,z)/G_H(x,z).
\]
The source correlation after deletion is never inverted. An exterior-root component hits \(U\) exactly when it hits the surviving inner vertex boundary. The finite one-visit identity then proves
\[
0\le G_H^L(x,z)-G_H^{L\cup K}(x,z)
\le \sum_{b\in B_L(U)}G_H^L(x,b)G_H^L(b,z).
\tag{P5}
\]
This is a union bound, not independent boundary visits.

For a nonnegative whole source \(w\), the first mark may already be in \(U\). Keeping that event gives
\[
0\le V_w^L-V_w^{L\cup K}
\le V_w^L-V_{w,H\setminus U}^L
\le\sum_{u\in U}w_u(G^Lw)_u+
       \sum_{b\in B_L(U)}(G^Lw)_b^2.
\tag{P6}
\]
The coefficient of the first-mark term is one. Omitting it fails for an isolated interior component. The source contraction cancels its own \(V_w^L\) before the comparison with the undeleted source potential.

Here take \(w_N(x)=f(x/N)\) for one fixed nonzero nonnegative smooth compactly supported profile \(f\), and let \(V_N\) be its original, undeleted critical variance. Using the retained actual critical estimates \(V_N\ge c_fN^3\chi_N\), \(\sup_x(Gw_N)_x\le C_f\chi_N\), and \(\chi_N\le CN^2\), the fixed-source free-box passage gives for a cube of radius \(r\)
\[
\frac{V_N^L-V_N^{L\cup K}}{V_N}
\le C_f\left[\frac{(1+r)^3}{N^3}
+\frac{(1+r)^2\chi_N}{N^3}\right].
\tag{P7}
\]
No weakened-domain variance occurs in this denominator. This estimate also bounds the stronger vertex-deletion loss. It is useful below the stated source scale and need not be small at comparable scales.

For fixed finite deletions, the ordinary single-current local IIC limit and the fixed-shift ratio give \(a_A(x)=\lim_{|z|\to\infty}G^A(x,z)/G(x-z)\). Taking this limit in (P5) only after free exhaustion yields
\[
0\le a_L(x)-a_{L\cup K}(x)
\le\sum_{b\in B_L(U)}G(x-b).
\tag{P8}
\]
At a root distance \(D\) from a radius-\(n\) cube the bound is \(C(1+n)^2/(1+D)\). It remains additive.

The complete first-exit prefix law has raw weights \(r_\eta=P_\eta d_{L_\eta}\), actual masses \(r_\eta a_{L_\eta}(v_\eta)\), and, under a remote zero-count conditioning \(D_K\), masses
\[
r_\eta\,\frac{d_{K\cup L_\eta}}{d_Kd_{L_\eta}}\,
\frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)}.
\]
For disjoint tested and conditioned edges, the four-corner vacuum partition quotient is at least one by GKS. One-sided TV cancels the inverse conditioning amplitude from the upper bound, while \(a_K(x)>0\) remains a hypothesis. The retained flux estimate \(\sum_\eta r_\eta\le C(1+\rho)\), followed by (P8), gives
\[
\operatorname{TV}(p^K,p)
\le C\frac{(1+n)^2(1+\rho)}{1+D}.
\tag{P9}
\]
The exact tested counts have the same conditional parity-Poisson kernel under both laws, so adjoining them preserves TV. Untested currents do not have that kernel. A nearby extra history reintroduces its own amplitude denominator. These distinctions agree with the own relative-deletion and native-history proofs.

## 5. Exchangeable transport and wire diagnosis

The exchangeable proof keeps the full pair-conditioned component marginals. On a complete graph, outside four fixed distinct marks, the single and double visit estimates are \(g\) and at most \(2g^2\). Hence a component hits the other mandatory pair with probability between \(2g-2g^2\) and \(2g\).

Conditional on avoiding those roots and on its unmarked size \(j\), permutation symmetry makes the set uniform. Coupling two equal sizes by opposite ends of one uniform ordering avoids contact whenever \(2j\le n-4\). The factorial second moment bounds the remaining unnormalized tail by \(8g^2\). Thus the optimized contact \(c_n\) lies between \(2g-2g^2\) and \(2g+8g^2\). The proof uses full permutation symmetry, which translations of the cubic lattice do not provide.

The ordered repeated-label contributions were separately checked algebraically. They give the displayed \(r_n\le6/n\); the distinct coefficient tends to one when \(ng_n\to\infty\). At \(g_n\to0\), both source-conditioned certificates are consequently asymptotic to \(2g_n\).

The Curie–Weiss calibration preserves coupling \(1/n\). The supplied Gaussian-integral proof gives the quartic limiting density and every fixed moment: quartic domination in the central window and quadratic tails control the auxiliary integral, and conditional bounded-spin fluctuations vanish at \(n^{3/4}\) normalization. With \(v_0=\mathbb EY^2\), integration by parts gives \(\mathbb EY^4=3\) and \(\mathbb EY^6=9v_0\); strict Cauchy–Schwarz gives \(v_0^2>1\). Thus the physical fourth defect persists while the optimized certificate vanishes. Deleting \(a\sqrt n\) vertices retains coupling \(1/n\), shifts the surviving critical window, and gives a strict variance response. Retuning to \(1/(n-a\sqrt n)\) would change the model.

The wire proof preserves that diagnosis under exact series replacement. At each source-free degree-two interior vertex, both incident parities agree. The effective tangent is the product of path tangents; an even-even pair of currents opens each wire edge independently with probability \(\tanh^2 k_e\). A boundary wire, conditional on a root trace, therefore has a fixed nonspanning product law. Two disjoint coarse root traces can share that fine nonspanning bond field from opposite ends, keeping both conditional component marginals and avoiding every new interior contact. Projection gives the reverse bound. Thus optimized contact is invariant, while independent augmented contact need not be.

For strong-tree vertex expansion, the unique internal parity assignment gives an external raw density factor in \([\alpha^2,1]\), including the changing source probabilities. The factor is normalized once. Failure of a chosen current to fill some internal tree edge has probability at most \(b\operatorname{sech}J\). This yields the stated total-law error without dividing by a small source probability. The separate representative-spin comparison controls all fixed moments. The explicit routing uses disjoint wire interiors, omits unintended ambient edges, and preserves sources only at designated representatives.

These facts give a non-Gaussian comparison sequence on connected degree-three nearest-neighbor subgraphs of \(\mathbb Z^3\) whose transport certificates vanish. The missing ambient edges, nonuniform growing couplings, and sparse varying source support remain essential differences from the original target. No inference about the homogeneous critical cubic state's certificate or field limit is warranted. The classical mean-field limit is attributed to its literature; this audit verifies the supplied proof and does not claim priority for it.

## 6. Decision for the original research

The native surface screen and actual two-source deleted-field estimate are retained as valid quantitative interfaces. They do not produce the comparable-scale lower response, centered scalar primitive, or full-law Cauchy estimate needed by the original problem.

In particular, the one-hole response in (P2) is not the alternating multi-hole deletion difference conditional on the retained colored current in the higher-order annular argument. Its probability space and source denominator must be identified before applying Hölder; the analogy alone supplies no bound.

The transport comparison examples explain why more permissive coupling or lattice routing cannot replace a source-preserving critical estimate. The actual source-pair negative direction in the companion dipole proof coexists with the positive DSS additive-endpoint compression. The actual complete-scale Gaussian record can remain informative even when bounded finite-dimensional scale observables concentrate. Each observation prevents a specific unjustified upgrade; none disproves the original fixed-lattice conformal-limit proposition.

Fresh literature screening identified a 2026 high-loop exponent-resummation abstract and an away-from-critical RG abstract. Neither is used as a theorem about the target. The latter full page retrieval failed; no proof claim is made from the search snippet. This was a limited search, not an exhaustive claim that no newer result exists.

The next missing estimates retain their original laws: an exterior-test bound on the signed higher-order remainder after collision subtraction, and a convergent centered scalar/source-shape primitive at comparable scales. The present audit closes no original obligation.
