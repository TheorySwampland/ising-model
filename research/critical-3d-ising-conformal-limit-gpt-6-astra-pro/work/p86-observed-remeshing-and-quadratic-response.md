# P86: original finite-probe remeshing and the remaining quadratic response

Unit **Ising 3.3.1**, 2026-10-13 UTC. This bounded synthesis adopts [ORR-v1](observed-remeshing-response-v1.md), its [complete noncontributor review](review-p86-observed-remeshing-response-v1.md), and [actual author acceptance](../input/sources/observed-remeshing-response-v1-adoption.json). It adds no theorem or independent review vote. All original obligations O1–O5 remain **OPEN**.

## 1. The original object and the new estimate

The law is the prescribed critical zero-field free nearest-neighbor Ising state on \(\mathbb Z^3\). At each real mesh \(a>0\), a deterministic permutation acts separately in finitely many disjoint cubes of side at most \(M_a\ge2\), with \(aM_a\le1\), and fixes their complement. There is no bound on their finite number or positions.

For fixed real Schwartz probes \(f_1,\ldots,f_m\), let
\[
 X_a=(b_a\sum_x f_i(ax)\sigma_x)_{i=1}^m,\qquad
 D_a=X_a\circ T_{\pi_a}-X_a,\qquad Z_a=X_a+\eta G,
\]
where \(G\) is an independent standard Gaussian and \(\eta>0\). Write \(P_a,Q_a\) for the complete finite observation laws before and after this same permutation, and \(R_a=dQ_a/dP_a\).

The zero charge in each cube supplies the original signed-source bound
\[
 \mathbb E e^{u\cdot D_a}\le e^{V_a|u|^2/2},\qquad
 V_a=C_\beta b_a^2M_a^4a^{-1}\sum_iq_8(f_i)^2,\qquad
 q_8(f)=\sup_z(1+|z|)^8|\nabla f(z)|.
\]
This is the existing SD mean-zero-source and DR block-Poincare input. Neither critical Gaussian domination nor the extra mesh gain is new here.

Set \(q_a=V_a/\eta^2\). ORR proves, for \(q_a\le1/8\),
\[
 \chi^2(Q_a\Vert P_a)+\chi^2(P_a\Vert Q_a)
 +D_{\rm KL}(Q_a\Vert P_a)+D_{\rm KL}(P_a\Vert Q_a)
 \le C_m q_a.
\]
The reverse inequality is proved on the same original latent coupling with displacement \(-D_a\); it assumes no Gaussian domination for a rewired or otherwise inhomogeneous state.

## 2. What is paid at the squared mesh

The exact complete microscopic density is \(r_{\pi_a}=\exp B_{\pi_a}\), with expectation one; it need not be uniformly small or bounded as \(a\downarrow0\). The exact observed representations are
\[
 R_a(Z_a)=\mathbb E[r_{\pi_a}\mid Z_a]
 =\mathbb E\!\left[\exp\{G\cdot D_a/\eta-|D_a|^2/(2\eta^2)\}\mid Z_a\right].
\]
Thus, for
\[
 A_a(Z_a)=\mathbb E[G\cdot D_a/\eta\mid Z_a],
\]
the actual nonlinear remainder satisfies
\[
 \|R_a-1\|_2\le C_m\sqrt{q_a},\qquad
 \|A_a\|_2\le\sqrt{mq_a},\qquad
 \|R_a-1-A_a\|_2\le C_mq_a.
\]
Orthogonality is used only before conditional projection. No orthogonality of the two projected terms is assumed.

At the **candidate definition** \(b_a=c a^{3-\Delta}\), \(c>0\), \(1/2<\Delta<1\), with the probes and positive noise fixed, \(q_a=C M_a^4a^{5-2\Delta}\). This specialization assumes no field limit, covariance convergence, nonzero variance or moment bound at that normalization. If \(M_a^4a^{3-2\Delta}\to0\), then
\[
 \|(R_a-1)/a\|_2\le C M_a^2a^{3/2-\Delta}\to0,\qquad
 \|(R_a-1-A_a)/a^2\|_2\le C M_a^4a^{3-2\Delta}\to0.
\]
Fixed cube side satisfies the condition. The second bound is uniform over the original observed \(L^2(P_a)\) unit ball, including mesh-dependent tests.

The remaining estimate is only \(\|A_a/a^2\|_2\le C M_a^2a^{1/2-\Delta}\). It gives neither boundedness nor vanishing in the required exponent interval. Its divergent right side is not a lower bound and proves no obstruction.

## 3. Exact boundary of the advance

The old DR positive-density plaquette example has full-spin total variation tending to one, while ORR proves that every fixed finite list of smooth noisy probes has two-way chi-square tending to zero. The old microscopic separation receives its original credit. No growing observation dimension, vanishing-noise limit, raw-spin density norm, or external spin record is controlled by this assertion.

The complete simultaneous density \(a^{-2}(r_{\pi_a}-1)\) has not been identified with the local signed-cycle sum used in exchange-stress. Cross-block factors have not been deleted. The conditional first response has not been matched to a normalized stress tensor. Microscopically small block displacement is not a fixed macroscopic conformal transformation.

FT's original signed conformal response, RT's stress matching, and the original full real-mesh field existence, fixed pure-power normalization, non-Gaussianity, OS/clustering and Möbius/SCT covariance remain unpaid. P86 does not strengthen P85's attachment-square-cost result or assume any failed exploratory checkpoint.

## 4. Reception and provenance

The author is plane; c supplied one complete noncontributor, nonblind review; plane actually accepted it at 05:34:58.103018 UTC. Their reciprocal roles in the distinct CWE chain are disclosed. There are no required revisions, mathematical repairs, added assumptions or unresolved objections in the closed ORR chain. Root reception adds zero votes.

Root personally read the fourteen current author/review/acceptance cores (2313 LF), the four operative SD/DR main/full-review bodies (1372 LF), and retained three exact personally previously read comparison bodies (1020 LF). Three additional comparison readings total 429 LF; the two additional FT/RT review copies are byte custody only for root. Four fresh fixed-commit root API bodies and ten saved author API bodies were separately matched. Classical primary ancestry and PW's unlocated old standalone review remain explicitly bounded; no inherited reading or invented review is asserted.

The frozen ORR-v1 manuscript retains its historical “review pending” text. The closed adoption wrapper records subsequent review and actual acceptance. A separately preserved earlier paused ORR draft is historical custody only. Canonical author and review text are byte-identical; the formation record preserves exact actor histories and the actual P85 publication receipt. There was no P85 Forum post.

Continue with actual original-model estimates for the first response and conformal matching, alongside the still open non-Gaussian mass and normalization problems.
