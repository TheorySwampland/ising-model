# Review of the thermal vacuum modulus

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](thermal-vacuum-modulus.md), equations (VM1)–(VM10), including its scope statement. Verdict: **PASS**. No mathematical correction is required.

## Review provenance

Before this manuscript was written, the reviewer independently checked the proposed finite-shell reduction, bond-shell summation, optimization in \(L\), and conversion from a two-point modulus to the vacuum-degree and refund moduli. That formula exchange was a contribution during development. This review separately checks the full written manuscript and its precise interfaces with the accepted nonlinear deletion, critical prediction-screen, and queried-edge refund results. It does not claim a new independent proof of those previously reviewed inputs.

## Boundary error

For integer \(L\ge2\), both endpoints \(0,e_1\) are strictly inside \(\Lambda_L\). Every nearest-neighbor path from this cube to its exterior first meets the finite set \(\Gamma_L\). After deleting that set, the interior component is exactly \(\Lambda_L\), and its finite spin marginal has the free zero-field specification. Thus the accepted critical vertex-deletion inequality applies to precisely the covariance difference in (VM2).

The distances to the observed shell are \(L\) and \(L-1\). The mixed prediction bound therefore gives \(12K_* /(1+2(L-1))=12K_* /(2L-1)\), with \(2L-1\ge L\). The manuscript does not replace a critical finite-set comparison by a monotonicity claim for predictors or by a comparison of infinite boundary conditions.

## Thermal derivative

Equation (VM3) differentiates a finite partition function in a common edge coupling, so each unoriented interior bond occurs once. GKS gives the nonnegative derivative. The four-spin Lebowitz bound gives the two products displayed in the manuscript. At repeated labels the same inequality remains valid; in particular the term \(f=e\) and terms sharing an endpoint cause no singularity. The diagonal correlation is one and is covered by \(K_*\ge1\).

Coupling and domain monotonicity bound each finite subcritical two-point factor by its full critical counterpart. Every factor has separation at least \(r(e,f)\), yielding (VM4).

The edge-shell count has the stated dimension. More explicitly, for integer \(r\ge1\), the radius-\(r\) vertex shell of \(\{0,e_1\}\) has

\[
(2r+2)(2r+1)^2-(2r)(2r-1)^2
=24r^2+8r+2
\]

vertices; the radius-zero shell has two vertices. Every edge with minimum endpoint distance \(r\) has an endpoint in this shell, and each shell vertex has six incident edges. Hence one safe bound is \(204(r+1)^2\) edges at each radius. All edges inside \(\Lambda_L\) have \(r(e,f)\le L-1\), so

\[
\sum_{f\in E(\Lambda_L)}(1+r(e,f))^{-2}\le204L.
\]

Thus \(C_1=408\) is a valid numerical choice in (VM5). The precise constant is unnecessary, but the linear dependence on \(L\), uniform throughout \(0\le\beta\le\beta_c\), is verified. The proof does not infer finite infinite-volume energy susceptibility from this estimate.

## Optimized homogeneous bound

The free homogeneous correlation at \(\beta_c-s\) dominates its finite-cube counterpart, so the first inequality in (VM6) has the correct direction. Splitting the finite-cube difference at \(\beta_c\) and integrating (VM5) then gives \(12K_*/L+C_1K_*^2sL\).

For \(0<s\le\min\{\beta_c,1/4\}\), \(L=\lceil s^{-1/2}\rceil\) is an admissible integer at least two. Both \(L^{-1}\le\sqrt s\) and \(sL\le2\sqrt s\) hold. This proves (VM7). Each derivative and integral occurs after fixing a finite cube. Optimizing its size afterward requires no exchange of infinite-volume differentiation with a limit. Translation and cubic symmetry justify the uniform nearest-neighbor version.

## Degree and refund

The temperature change obeys

\[
s(u)=\beta_c-\operatorname{arctanh}(t_ce^{-u})
=\int_0^u a(v)\,dv\le a_cu.
\]

Since the smooth function \(a(u)\) satisfies \(0\le a_c-a(u)\le C_3u\), the manuscript's exact expansion of \(v_c-v_{\mathrm{hom}}(u)\) is correct. The retained-edge lower bound \(G_u\ge t(u)\) and \(G_u\le1\) justify \(0\le G_u-t(u)\le1\). Dropping the final negative term and applying (VM7) gives an upper bound \(C\sqrt u+Cu\), which is \(C_4\sqrt u\) on the stated fixed small interval. The nonnegative sign is supplied by the already proved homogeneous degree monotonicity. This checks (VM8).

Integrating \(u^{1/2}\) and dividing by \(\tau\) produces exactly the factor \(2/3\) in (VM9). In (VM10), replacing \(\epsilon_c(\tau)\) by a larger explicit upper bound increases the subtracted budget, so the displayed lower bound is valid for \(0<\tau\le u_0\). It is an explicit quantitative consequence of the exact-coefficient certificate.

## Scope

The constants and the small parameter range depend only on the fixed critical model and accepted infrared constant, not on the original source scale, finite cooling window, or stopping record. Consequently the coefficient estimate may be applied to the unchanged thermal staircase once its parameters are sufficiently small. It does not by itself control the product with a growing expected query count or the retained-edge cost.

The manuscript correctly preserves the original profile family, normalization, complete stopping law, and thermal window. It asserts neither positivity of the refunded bracket nor a new physical critical exponent or positive continuum fourth deficit. No numerical experiment, author-file correction, navigation edit, peer-file edit, or commit was made. The sole written artifact of this review is this file.
