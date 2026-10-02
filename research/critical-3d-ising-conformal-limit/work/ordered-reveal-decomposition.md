# An exact decomposition of the ordered reveal bound

Written 2026-10-02. The [ordered boundary reveal bound](boundary-reveal-bound.md#ordered-reveal) reduces prediction from a boundary to a sum of squared free covariances on successively deleted graphs. This note decomposes that sum into a telescoping covariance loss and a nonnegative remainder. The remainder has two exact descriptions: variance suppression by the neighbor fields of a pinned spin, and the extra covariance loss caused by deleting its entire sourceless double-current component.

The covariance loss vanishes along the hypothetical white tangent already treated in the [free-domain transfer](white-tangent-domain-transfer.md). The remainder is not controlled by that result. A reflected version isolates the analogous missing term for a plane patch. A nearest-neighbor lattice subgraph with the fixed critical coupling shows why the covariance loss alone cannot bound the reveal sum. None of these identities proves boundary concentration or excludes a white tangent for the full critical lattice.

## Finite-graph convention

Let \(H=(V,E)\) be a finite graph with free boundary, zero external field, and finite couplings \(J_e\ge0\), with inverse temperature absorbed into \(J_e\). Write

\[
G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H,
\qquad
\chi_w(H)=\sum_{x,y\in V}w_xw_yG_H(x,y),
\qquad
F_b(H)=\sum_{x\in V}w_xG_H(x,b).
\tag{1}
\]

Spin-flip symmetry makes \(G_H\) the spin covariance. Deleting a vertex set always means passing to its induced complement with free boundary and restricting the weights to that complement. Set \(G_R(x,y)=0\) if either endpoint is absent from the induced graph \(R\). The quadratic identities below allow arbitrary real weights. Statements using domain monotonicity will assume \(w_x\ge0\).

For a current \(n\in\mathbb N^E\), use

\[
a_H(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_H^A=\sum_{\partial n=A}a_H(n),
\qquad Z_H=Z_H^\varnothing.
\tag{2}
\]

All source sets are parity sets. Thus \(xy\) abbreviates \(\{x\}\mathbin\triangle\{y\}\), so \(xx=\varnothing\), while the two label indices are still retained in restrictions on their locations. In these conventions \(G_H(x,y)=Z_H^{xy}/Z_H\).

Draw two independent sourceless currents \(n_1,n_2\) with probability \(a_H(n_1)a_H(n_2)/Z_H^2\). Let \(C_b\) be the entire component of \(b\) in the union of their positive-edge supports; an isolated \(b\) has \(C_b=\{b\}\). Expectation under this probability law is \(E_0\).

## Component identity

The identity holds coefficientwise:

\[
\boxed{
E_0\!\left[
\mathbf1_{\{x,y\notin C_b\}}G_{H\setminus C_b}(x,y)
\right]
=G_H(x,y)-G_H(x,b)G_H(y,b).
}
\tag{3}
\]

In particular,

\[
\boxed{
E_0\chi_w(H\setminus C_b)=\chi_w(H)-F_b(H)^2.
}
\tag{4}
\]

This is the first factorization identity in [the current visitation note, equation (6)](current-visitation-identity.md#source-component-factorization). The following argument records its source and repeated-label conventions explicitly.

For \(A\subseteq V\) containing \(b\), let \(Q_b(A)\) be the total weight of pairs of individually sourceless currents on \(H[A]\) whose union connects every vertex of \(A\) to \(b\). If \(R=V\setminus A\), factorization across the component gives

\[
\mathbb P_0(C_b=A)=\frac{Q_b(A)Z_{H[R]}^2}{Z_H^2}.
\tag{5}
\]

Indeed, all currents crossing from \(A\) to \(R\) vanish, and the currents in \(R\) are unrestricted sourceless currents. Multiplication by \(\mathbf1_{\{x,y\in R\}}G_{H[R]}(x,y)\) replaces one of the two exterior factors \(Z_{H[R]}\) by \(Z_{H[R]}^{xy}\). Summing over \(A\) yields the total normalized weight of currents with source sets \((xy,\varnothing)\) for which the component of \(b\) avoids both label indices \(x,y\).

For \(x\ne y\), the two sources of the first current belong to the same component. Thus a component either contains both labels or neither. For \(x=y\), the labels have canceled as sources but share the same location, so the same dichotomy remains true. The complementary sector is therefore exactly \(b\leftrightarrow x\). Switching gives

\[
\frac1{Z_H^2}
\sum_{\substack{\partial n_1=xy\\\partial n_2=\varnothing}}
a_H(n_1)a_H(n_2)
\mathbf1_{\{b\leftrightarrow x\text{ in }n_1+n_2\}}
=\frac{Z_H^{xb}Z_H^{yb}}{Z_H^2}.
\tag{6}
\]

One can see the switching directly by fixing the total multigraph, distinguishing parallel edge copies, and switching the two current colors along a deterministic path from \(y\) to \(b\). The path exists in the indicated sector. The new sources are \((xb,yb)\), whose total support automatically connects \(b\) to \(x\). Switching the same path is the inverse. Symmetric differences and the empty path cover coincident labels. Subtracting (6) from the unrestricted \((xy,\varnothing)\) mass proves (3), and summing with \(w_xw_y\) proves (4). No division by a possibly zero spin correlation is required.

Equation (3) also identifies the averaged deleted-graph kernel with the conditional covariance kernel given \(\sigma_b=+1\). Indeed,

\[
\langle\sigma_x\mid\sigma_b=+1\rangle_H=G_H(x,b),
\qquad
\langle\sigma_x\sigma_y\mid\sigma_b=+1\rangle_H=G_H(x,y),
\tag{7}
\]

where the second identity follows because the corresponding three-spin expectation vanishes. Thus (4) equals the conditional variance of \(\sum_xw_x\sigma_x\), including when \(w_b\ne0\). Signed weights preserve the identity but do not imply monotonicity under deletion.

## Ordered decomposition

Assume now \(w_x\ge0\), and let \(B=\{b_1,\ldots,b_m\}\) be disjoint from the support of \(w\). Set

\[
S_0=\varnothing,\quad S_j=\{b_1,\ldots,b_j\},\qquad
H_j=H\setminus S_{j-1},\qquad
R_\pi=\sum_{j=1}^mF_{b_j}(H_j)^2.
\tag{8}
\]

For each remaining graph \(K\) and \(b\in B\cap K\), let \(E_0\) and \(C_b\) now refer to the sourceless current pair on \(K\), and define

\[
\begin{aligned}
\delta_b(K)&=\chi_w(K)-\chi_w(K\setminus b),\\
\mathcal K_b(K)
&=\chi_w(K\setminus b)-E_0\chi_w(K\setminus C_b)\\
&=F_b(K)^2-\delta_b(K).
\end{aligned}
\tag{9}
\]

Both \(\delta_b(K)\) and \(\mathcal K_b(K)\) are nonnegative. The first assertion is GKS domain monotonicity. For the second, \(C_b\supseteq\{b\}\), so the same monotonicity gives \(\chi_w(K\setminus C_b)\le\chi_w(K\setminus b)\) for every component realization. Telescoping (9) gives the exact identity

\[
\boxed{
R_\pi
=\chi_w(H)-\chi_w(H\setminus B)
+\sum_{j=1}^m\mathcal K_{b_j}(H_j).
}
\tag{10}
\]

The first term is independent of the reveal order. Order optimization acts only on the nonnegative remainder. In particular, the covariance deficit is a lower bound for this reveal majorant, not an upper bound.

There is an exact spin interpretation of the remainder. Let \(M=\sum_xw_x\sigma_x\), and on \(K\setminus b\) put

\[
h_v^{(b)}=J_{bv},
\tag{11}
\]

with zero when \(v\) is not a neighbor of \(b\). This is the field induced by conditioning \(\sigma_b=+1\). Global spin flip shows that the two conditional variances of \(M\) coincide, while its conditional means are \(\pm F_b(K)\). Total variance and (4) give

\[
\boxed{
\mathcal K_b(K)
=\operatorname{Var}_{K\setminus b,0}(M)
-\operatorname{Var}_{K\setminus b,h^{(b)}}(M).
}
\tag{12}
\]

Thus the extra term is exactly the suppression of the bulk variance by the finite neighbor fields of the pinned spin. The component formula measures the same suppression through an additional deletion beyond the root \(b\).

## Fourth-defect control

The component representation also links the remainder to a mixed fourth defect. For a remaining graph \(K\), define

\[
D_b(K)=-\kappa_{4,K}(M,M,M,\sigma_b)
=3\chi_w(K)F_b(K)-\langle M^3\sigma_b\rangle_K,
\qquad
L_b(K)=\sum_{v:\{b,v\}\in E(K)}J_{bv}.
\tag{12a}
\]

Then

\[
\boxed{
\mathcal K_b(K)^2
\le \sinh^2 L_b(K)
\left[\frac23F_b(K)D_b(K)-F_b(K)^4\right].
}
\tag{12b}
\]

In particular, the bracket is nonnegative. All weights are still nonnegative, as required for the current visitation inequality used below.

To prove (12b), set

\[
Y=\chi_w(K\setminus b)-\chi_w(K\setminus C_b).
\]

By (9), \(Y\ge0\), \(E_0Y=\mathcal K_b(K)\), and \(\operatorname{Var}_0Y=\operatorname{Var}_0\chi_w(K\setminus C_b)\). The event \(C_b=\{b\}\) forces \(Y=0\), and its probability is exactly

\[
p_{\rm iso}=\left(\frac{Z_{K\setminus b}}{Z_K}\right)^2
\ge \operatorname{sech}^2 L_b(K).
\tag{12c}
\]

Indeed, summing the spin at \(b\) gives

\[
\frac{Z_K}{Z_{K\setminus b}}
=\left\langle
\cosh\left(\sum_vJ_{bv}\sigma_v\right)
\right\rangle_{K\setminus b}
\le\cosh L_b(K).
\]

For \(p_{\rm iso}<1\), Cauchy–Schwarz on the complement of the isolation event gives

\[
(E_0Y)^2\le(1-p_{\rm iso})E_0Y^2,
\qquad
\operatorname{Var}_0Y
\ge\frac{p_{\rm iso}}{1-p_{\rm iso}}(E_0Y)^2.
\tag{12d}
\]

If \(p_{\rm iso}=1\), then \(Y=0\) almost surely and \(\mathcal K_b(K)=0\). This includes \(L_b(K)=0\). For the remaining case, (12c)–(12d) show

\[
\mathcal K_b(K)^2
\le\sinh^2 L_b(K)\,
\operatorname{Var}_0\chi_w(K\setminus C_b).
\]

The [current visitation identity, equation (4)](current-visitation-identity.md#finite-graph-statement) states

\[
\mu_b
=2F_b(K)D_b(K)-3F_b(K)^4
-3\operatorname{Var}_0\chi_w(K\setminus C_b),
\qquad \mu_b\ge0,
\tag{12e}
\]

where \(\mu_b\) is the nonnegative weighted four-source visitation mass defined there. Equation (12b) follows.

For the order in (8), abbreviate \(F_j=F_{b_j}(H_j)\), \(D_j=D_{b_j}(H_j)\), and suppose \(L_{b_j}(H_j)\le L_*\). Summing (12b) and applying Cauchy–Schwarz gives the sufficient criterion

\[
\boxed{
\sum_{j=1}^m\mathcal K_{b_j}(H_j)
\le \sinh L_*
\sqrt{m\sum_{j=1}^m
\left(\frac23F_jD_j-F_j^4\right)}.
}
\tag{12f}
\]

For the critical cubic lattice one may take \(L_*=6\beta_c\), uniformly under all vertex deletions. The defects in (12f) belong to the successive deleted graphs and have one boundary-spin argument. Convergence of the normalized bulk self-cumulant to zero does not by itself estimate this sum with the required factor \(m\). No such rate or reduction is asserted here.

## Random order

Choose a uniform random permutation of \(B\), independently of the spin law. Equivalently, assign independent uniform priorities to its vertices. Conditional on the priority \(p\) of \(b\), the set \(S_p\subseteq B\setminus\{b\}\) of vertices preceding it has independent Bernoulli membership of density \(p\). Consequently

\[
\boxed{
\begin{aligned}
E_\pi R_\pi
&=\int_0^1\sum_{b\in B}
E_{S_p}\!\left[F_b(H\setminus S_p)^2\right]\,dp\\
&=\chi_w(H)-\chi_w(H\setminus B)
+\int_0^1\sum_{b\in B}
E_{S_p}\!\left[\mathcal K_b(H\setminus S_p)\right]\,dp.
\end{aligned}
}
\tag{13}
\]

Here the Bernoulli subset excludes \(b\) in each summand. For a fixed \(S\subseteq B\setminus\{b\}\), the integration weight is

\[
\int_0^1p^{|S|}(1-p)^{m-1-|S|}\,dp
=\frac{|S|!(m-1-|S|)!}{m!},
\tag{14}
\]

exactly the probability that \(S\) is the predecessor set of \(b\).

The susceptibility derivative under Bernoulli deletion only captures the first term. If \(S\subseteq B\) has independent membership of density \(p\) and

\[
\psi(p)=E_S\chi_w(H\setminus S),
\]

then differentiation of this finite polynomial gives

\[
-\psi'(p)=\sum_{b\in B}E_{S_p}\delta_b(H\setminus S_p).
\tag{15}
\]

Integrating (15) recovers \(\chi_w(H)-\chi_w(H\setminus B)\). It does not include the integrated remainder in (13).

## Reflected plane identity

There is a separate reflected version with a potentially smaller telescoping term. Let \(H\) be invariant under an involutive reflection \(\theta\), let every vertex of \(B\) be fixed by \(\theta\), and let \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\), be supported on one side of the reflection plane, away from \(B\). Reflection preserves all couplings. Deleting any subset of \(B\) preserves this symmetry.

Write

\[
C_j=\langle M\,\theta M\rangle_{H\setminus S_j},
\qquad
C_j^+=\operatorname{Cov}_{H\setminus S_j,h^{(b_j)}}(M,\theta M),
\tag{16}
\]

where the field \(h^{(b_j)}\) in the second expression is induced by pinning \(b_j=+1\) in \(H\setminus S_{j-1}\). Reflection gives equal conditional slopes \(F_{b_j}(H_j)\) for \(M\) and \(\theta M\). Conditional covariance therefore gives exactly

\[
C_{j-1}=F_{b_j}(H_j)^2+C_j^+.
\tag{17}
\]

The [Ding–Song–Sun covariance comparison](https://arxiv.org/html/2107.09243v3#S1), applied to each pair of spin terms with nonnegative weights, gives \(C_j^+\le C_j\). GKS gives \(0\le C_j\le C_{j-1}\). Define the nonnegative field-suppression term \(\mathcal R_j=C_j-C_j^+\). Then

\[
\boxed{
R_\pi=C_0-C_m+\sum_{j=1}^m\mathcal R_j.
}
\tag{18}
\]

If deleting all of \(B\) separates the two reflected supports, then \(C_m=0\). This applies when \(B\) is the entire intervening vertex plane in a finite nearest-neighbor lattice box. For a finite patch, paths may go around it and \(C_m\) need not vanish, but \(0\le C_0-C_m\le C_0\) always holds.

Along a white covariance tangent, fixed macroscopic susceptibility-normalized tests supported a positive distance on opposite sides of a fixed plane have \(C_0=o(1)\). Thus the plane reveal sum tends to zero if and only if its accumulated field-suppression term \(\sum_j\mathcal R_j\) tends to zero. The small reflected covariance alone does not establish this.

For a cube one can order the boundary face by face. In each face's contribution, dropping deletions from earlier faces only increases the zero-field coefficients by GKS. This bounds the cube reveal sum by a sum of six single-plane-patch reveal sums, each computed with only its own earlier patch vertices deleted. Reflection applies to those comparison sums in the full lattice, using a separate reflection-invariant free exhaustion for each face. It still leaves the six accumulated suppression terms to estimate.

## Critical-lattice passage

Fix the scale, the finite observed set, and the finitely supported weights before taking an increasing free exhaustion. All spin covariances in (9) converge by GKS. Define the infinite-volume remainder by the algebraic expression

\[
\mathcal K_b(K)=F_b(K)^2-
\bigl[\chi_w(K)-\chi_w(K\setminus b)\bigr].
\tag{19}
\]

Its nonnegativity follows from the finite-volume inequality. Equations (10) and (13) then pass to the limit using finitely many deleted subsets. The fourth-defect bounds (12b) and (12f) also pass: each \(D_j\) is a finite sum of fixed-support two-spin and four-spin moments. No convergence of an infinite sourceless current component, its visitation mass, or its covariance variance is needed. The reflected identity passes through reflection-invariant free boxes in the same way; its field covariance can equivalently be recovered from the finite-spin conditional covariance given \(\sigma_b=+1\).

For the external vertex boundary \(B_N\) of a nearest-neighbor cube \(D_N\), deleting \(B_N\) separates the bulk support from the exterior. Hence

\[
\chi_{w_N}(\mathbb Z^3\setminus B_N)=\chi_{w_N}(D_N).
\tag{20}
\]

For the susceptibility-normalized positive bulk envelopes used in the boundary reveal bound, the established [white-tangent domain transfer](white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent) gives

\[
\chi_{w_N}(\mathbb Z^3)-\chi_{w_N}(D_N)=o(1).
\tag{21}
\]

Therefore the deterministic or random-order reveal majorant vanishes along that sequence if and only if its corresponding nonnegative remainder in (10) or (13) vanishes. This is a criterion for the majorant. Since the actual predictor variance is only bounded above by that majorant, no converse statement about actual boundary prediction follows.

## Fixed-coupling leaf obstruction

The need to control the remainder persists on a nearest-neighbor subgraph of \(\mathbb Z^3\) with degree at most six and every retained edge coupling equal to \(\beta_c\). Take an integer cube \(D\) and its external vertex boundary \(B\). Each \(b\in B\) has a unique inward neighbor \(u_b\in D\). Let \(H\) retain every edge inside \(D\) and the edges \((b,u_b)\), with no other edges incident to \(B\). Thus every vertex of \(B\) is a leaf. Let \(M\) be supported in \(D\).

Summing over a leaf multiplies the partition function by \(2\cosh\beta_c\), independently of the bulk configuration. The bulk marginal on \(H\setminus S\) is therefore exactly the free critical law on \(D\) for every \(S\subseteq B\). In particular,

\[
\chi_w(H)-\chi_w(H\setminus B)=0,
\qquad
\delta_b(H\setminus S)=0\quad(b\in B\setminus S).
\tag{22}
\]

With \(t=\tanh\beta_c\), the leaf conditional mean gives, whenever \(b\notin S\),

\[
F_b(H\setminus S)
=t\sum_{x\in D}w_xG_D(x,u_b).
\tag{23}
\]

Thus every reveal order has

\[
\boxed{
R_\pi=t^2\sum_{b\in B}
\left(\sum_{x\in D}w_xG_D(x,u_b)\right)^2,
\qquad
\mathcal K_b(H\setminus S)=F_b(H\setminus S)^2.
}
\tag{24}
\]

Deleting the other leaves produces no screening at all. The whole reveal sum is remainder, despite the exact preservation of the critical bulk law and its susceptibility. Consequently an upper bound for \(R_\pi\) in terms of the covariance deficit alone, with any modulus vanishing at zero, fails even in this fixed-coupling bounded-degree lattice-subgraph class.

This construction omits the exterior edges present in the full lattice. It is not a counterexample for the specified critical Gibbs state. It shows that a successful use of the decomposition requires additional control of the accumulated suppression term. The actual exterior geometry is one possible source of that control; a vanishing covariance deficit alone does not supply it.

## Review

The coefficientwise double-current identity, component law, and repeated-label cases were independently reconstructed before this note was written. The current-identity reviewer confirmed that arbitrary signed weights preserve the identity, while the nonnegative remainder requires the nonnegative weights used here. The route coordinator and two branch reviewers then read the complete written note and passed its identities, Bernoulli derivative, reflected argument, exhaustion, majorant-only white criterion, and fixed-coupling leaf construction. Their corrections to the kernel convention, finite-coupling and test-separation assumptions, and the scope of the final obstruction have been incorporated. The coordinator and both branch reviewers also read and passed the subsequently added fourth-defect subsection, including the isolation probability normalization, variance lower bound, zero-coupling case, and summed criterion; their explicit exhaustion clarification has been incorporated. The existing exact current checker passed all 93,750 parity/support states and 20 root/test combinations when rerun for the component identity.
