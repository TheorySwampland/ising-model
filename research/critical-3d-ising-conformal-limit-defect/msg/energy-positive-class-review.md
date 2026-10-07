# Independent review of the finite energy comparison

Research date: 2026-10-08. Reviewer: `finite_audit`. Result: pass for the finite classes stated below. The subsequent [clock theorem](../work/signed-energy-product.md) proves the unrestricted signed-graph bound and its canonical critical-lattice application. These earlier proofs and certificates remain separately valid.

## Audited result

For finite free zero-field Ising laws, finite signed couplings \(\kappa\), and nonnegative comparison couplings \(J\ge|\kappa|\), the reviewed target is

\[
\left|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)\right|
\le G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u),
\tag{1}
\]

for actual edge observables \(xy,uv\). The checked output consists of:

* [The K4-minor-free theorem](energy-product-analytic-review.md), including signed cofacial Pfaffian reduction, the cofacial embedding lemma, and block independence.
* [The K4 theorem](k4-energy-certificate.md), with a self-contained analytic proof and a separate exact polynomial certificate.
* [Subdivision closure](energy-product-subdivision.md), which extends a theorem uniform over all core couplings to every edge subdivision of that core. In particular, all subdivisions of \(K_4\) satisfy (1).
* [The forest duplex theorem](duplex-forest-response.md), which bounds arbitrary-signed rung covariance by the square of the uncoupled forest propagator and hence by the full positive reference product.

Articulation gluing preserves the edge comparison. Therefore (1) holds whenever every block is either \(K_4\)-minor-free or a subdivision of \(K_4\). This is a theorem about those stated finite graph classes, not a criterion involving only the presence of a minor.

## K4 analytic algebra

The reviewer derived the two-spin marginal independently. In edge order \(01,02,03,12,13,23\), write the couplings as \(\alpha,\beta,\gamma,\delta,\varepsilon,\varphi\). With \(A=\sigma_0\sigma_1\), \(B=\sigma_2\sigma_3\), and \(T=\sigma_0\sigma_2\), summing \(T\) gives

\[
w(A,B)=e^{\alpha A+\varphi B}
\cosh(\beta+\gamma B+\delta A+\varepsilon AB).
\tag{2}
\]

The common factor from global spin reversal is immaterial. The odds ratio of the four weights determines the effective two-spin coupling \(K\); \(\alpha,\varphi\) affect only the effective fields. Using \(\cosh(X+Y)\cosh(X-Y)=\cosh^2X+\cosh^2Y-1\) proves the stated formula for \(e^{4K}\).

For \(H_i\ge L_i\ge1\) and \(r_i=H_i/L_i\), the crucial inequality is exact:

\[
\begin{aligned}
r_1r_2(L_1+L_2-1)-(H_1+H_2-1)
={}&r_1(r_2-1)(L_1-1)\\
&+r_2(r_1-1)(L_2-1)
+(r_1-1)(r_2-1)\ge0.
\end{aligned}
\tag{3}
\]

For arbitrary signs of the four cross couplings, each hyperbolic square selects the high or low value of its pair. Both an odds ratio and its inverse are therefore bounded by \((H_1+H_2-1)/(L_1+L_2-1)\). Equation (3) proves

\[
|K|\le\operatorname{atanh}(be)+\operatorname{atanh}(cd),
\tag{4}
\]

where \(b,c,d,e\) are the nonnegative cross-edge tangent magnitudes. The exact two-spin determinant formula and \(\cosh(h\pm k)\ge1\) give \(|\operatorname{Cov}(A,B)|\le\tanh|K|\), including \(K<0\). Consequently

\[
|\operatorname{Cov}(A,B)|\le\frac{be+cd}{1+bcde}.
\tag{5}
\]

The four-cycle calculation for the positive reference with the probe edges deleted was also expanded independently. Its crossing-product sum minus (5) is exactly

\[
\frac{cd(b^2+e^2)+be(c^2+d^2)}{(1+bcde)^2}\ge0.
\tag{6}
\]

Restoring the positive probe couplings uses ordinary GKS monotonicity. All zero-coupling cases are contained in these formulas, and every denominator is positive for finite couplings. No external field has been added to the original four-spin law; the fields in this proof are only coordinates of its two-observable marginal.

## Independent exact reconstruction

The retained [generator](../work/k4-energy-certificate.py) and [metadata](../work/k4-energy-certificate.json) were inspected directly. The source masks, signed covariance numerator, both inequality signs, gauge transformation, degree-four multiplier, sequential binomial expansion, and relabeling argument are consistent with (1). Gauge reduction covers all 64 sign assignments even when a coupling is zero. The generator uses exact integer arithmetic throughout.

The reviewer additionally reconstructed the transformed coefficient dictionaries by a different method. For each source set \(A\), define directly in the nonnegative variables \(u\)

\[
\widehat N_A^s(u)=2^{-4}
\sum_{\sigma\in\{\pm1\}^4}\sigma_A
\prod_{ij\in E}\left[1+u_{ij}(1+s_{ij}\sigma_i\sigma_j)\right].
\tag{7}
\]

Every coefficient was computed by summing the sixteen spins and dividing its integer numerator by sixteen, with exact divisibility asserted. This method uses neither the high-temperature source-parity enumeration nor the binomial transformation of the retained generator. Algebraically,

\[
\widehat N_A^s(u)=
\prod_e(1+u_e)\,
N_A^s\!\left(\frac{u}{1+u}\right),
\tag{8}
\]

so substituting the directly constructed \(\widehat N\)'s into the four-factor polynomial produces exactly the claimed transformed certificate. The independent reconstruction was executed through `uv run` and compared its sorted coefficient dictionaries against the archived canonical SHA-256 digests.

All sixteen hashes agreed exactly. Every reconstructed polynomial had zero negative coefficients and smallest nonzero coefficient \(2\). The nonzero coefficient counts also matched every metadata row, ranging from \(13021\) to \(15072\). This check validates a continuum-domain algebraic certificate; it does not sample coupling values. The separate analytic proof above does not depend on the computation.

## Graph and path algebra

The boundary Pfaffian source was checked directly in [Aizenman–Duminil-Copin–Tassion–Warzel, Theorem 1.1](https://arxiv.org/pdf/1801.04960v2#page=3): it permits arbitrary couplings and cyclically ordered vertices of a common face. The covariance cancellation has the correct noncrossing sign. Polynomial continuation supplies a separate safeguard for signed couplings without assigning probabilities to signed currents.

The cofacial embedding lemma passes. A forbidden Kuratowski subdivision after adding an edge between probe midpoints would yield \(K_5-e\) or \(K_{3,3}-e\) as a minor after deleting that branch path. Both have a \(K_4\) minor; for \(K_{3,3}-e\), suppressing its two degree-two vertices exhibits one explicitly. Removing the added edge and using a simple face boundary in the two-connected block then makes both original probe edges cofacial. Global spin reversal gives the claimed independence of bond-observable families across articulation blocks, even with frustration.

For subdivision closure, the conditional path regression coefficient is

\[
b_e=\frac{\ell_er_e(1-t_e^2)}{1-t_e^2\ell_e^2r_e^2},
\qquad |b_e|\le|\ell_er_e|.
\tag{9}
\]

Distinct path interiors are independent conditional on all core spins, so constant regression terms disappear from their covariance. GKS supplies the necessary full-reference comparison through the core; there is no replacement by an uncoupled path reference. Shared core endpoints are covered by raw two-point domination and the triangle inequality. If both probes lie on the same replacement path, the note correctly avoids conditional-independence misuse and instead integrates the complementary graph to one closing coupling, dominated in magnitude by its positive-reference counterpart. That yields a weighted cycle. The property must hold for all core couplings, since the effective couplings vary with the subdivision.

The forest duplex reduction and its path response were independently reviewed by `finite_audit/contact_skeptic`. They have \(K_e=\tfrac12\log\cosh(2J_e)\), \(\tanh K_e=\tanh^2J_e\), and binary influence at most \(\tanh K_e\). Equal and disconnected endpoint cases are included. The known square-chain obstruction prevents extending that halfgraph-square bound to cyclic halfgraphs merely by articulation factorization.

The subsequent [hidden-terminal interface](hidden-terminal-interface.md), with its [independent review](hidden-terminal-interface-review.md), adds a sufficient criterion for balanced hidden components attached to at most three probe terminals. It also retains the induced four-spin term in an exact cavity energy-odds reduction. Direct domination of these odds by the absolute reference is false, even at weak cubic couplings; that failed comparison is consistent with the later general product theorem.

## Frontier

These finite-class arguments do not themselves cover arbitrary added edges or arbitrary hidden traces. The clock theorem supplies the general result by a different representation, with no graph restriction. The remaining distinctions still matter: a full positive coupled reference cannot be replaced by signed-model propagators or an uncoupled halfgraph, and the forest overlap identity does not become a pair-interaction law merely because its halfgraph has cycles.
