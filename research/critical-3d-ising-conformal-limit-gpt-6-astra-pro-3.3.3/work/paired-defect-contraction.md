# The paired fourth defect is an annealed positive contraction

Written 2026-10-06. This note combines the already established positive-semidefinite fourth-cumulant slice with the common-law current deletion formula developed in this unit. The combination gives an upper Loewner bound for the **averaged** deleted covariance, an exact source subspace, and a bounded-operator formulation of the remaining four-point conformal condition. No covariance order under an individual vertex deletion is asserted.

## 1. Sources, prior result, and conventions

Let \(\mathcal G=(V,E)\) be a finite zero-field free Ising graph with finite ferromagnetic pair couplings. Let \(G_{uv}=\langle\sigma_u\sigma_v\rangle\), and fix distinct \(B=\{s,t\}\) with \(q=G_{st}>0\). Finite spin configurations all have positive probability, so \(G\) is positive definite and \(q<1\). Write

\[
U(u,v,s,t)=\langle\sigma_u\sigma_v\sigma_s\sigma_t\rangle-G_{uv}G_{st}-G_{us}G_{vt}-G_{ut}G_{vs},
\qquad D_B(u,v)=-\frac{U(u,v,s,t)}{2q}.
\tag{1}
\]

Repeated labels are included in this cumulant. They are needed for the matrix assertions.

The input \(D_B\succeq0\) is **not a new result of this unit**. The peer note [field-curvature-and-pinning-budget.md, §2](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/field-curvature-and-pinning-budget.md), Git blob `1a6895ed4bce411138b7625a74f3c589c77fe08c`, already proves it from [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, Eq. (1.4)](https://arxiv.org/abs/2107.09243v3). The external theorem allows arbitrary signed finite fields on every finite ferromagnetic graph. The scalar function \(h\mapsto\operatorname{Cov}_h(\sigma_s,\sigma_t)\) has its maximum at zero. Its Hessian there is \([U(u,v,s,t)]_{uv}\), hence is negative semidefinite in every real field direction. Division by \(2q>0\) proves the claimed positivity. Nonnegative field directions alone would not justify this Hessian conclusion. The source's §3 derives the covariance maximum by differentiating its Theorem 1.1; no critical or translation-invariance hypothesis is used.

Use independent currents with source sets \(\varnothing,B\), and let \(C=C_s\) be the component of \(s\) in their summed support. Thus \(s,t\in C\). For a vertex set \(R\), let \(G_R\) denote its free induced-graph covariance, extended by zero if either endpoint is absent. Define

\[
K_B(u,v)=\mathbb E^{\varnothing,B}[G_{V\setminus C}(u,v)].
\tag{2}
\]

In particular \(G_R(u,u)=1\) when \(u\in R\). All expectations here are finite-graph expressions.

## 2. Exact identity, including all collisions

**Theorem 1.**

\[
\boxed{K_B=G-D_B,\qquad 0\preceq D_B\preceq G,\qquad 0\preceq K_B\preceq G.}
\tag{3}
\]

**Proof.** First suppose \(u,v,s,t\) are distinct. The cluster-removal identity in [current-endpoint-response.md, Eq. (27)](current-endpoint-response.md) gives

\[
K_B(u,v)=G_{uv}(1-p_{uv;st}),\qquad
U(u,v,s,t)=-2G_{uv}G_{st}p_{uv;st},
\tag{4}
\]

where \(p_{uv;st}\) is the probability that the two source components meet under \(\mathbb P^{uv,st}\), when \(G_{uv}>0\). If \(G_{uv}=0\), the vertices lie in different positive-coupling components; since \(G_{st}>0\), component factorization makes both \(U(u,v,s,t)\) and the deleted covariance zero. This proves the identity off the collisions. Its switching and component-factorization proof is preserved in that note; no field-covariance monotonicity is used in (4).

For \(u=v\notin B\), repeated-label algebra and rooted switching give respectively

\[
D_B(u,u)=\frac{G_{us}G_{ut}}q
=\mathbb P^{\varnothing,B}(u\leftrightarrow s),
\qquad K_B(u,u)=\mathbb P^{\varnothing,B}(u\notin C).
\tag{5}
\]

For \(u=s\) or \(u=t\), the deleted covariance row is zero. Directly from (1), \(D_B(u,v)=G_{uv}\) for every \(v\), including the remaining coincidences. This proves \(K_B=G-D_B\) everywhere.

Each extended \(G_R\) is positive semidefinite: its quadratic form is the second moment of \(\sum_{u\in R}f_u\sigma_u\). Therefore their probability average \(K_B\) is positive semidefinite. Combining this with the independently justified \(D_B\succeq0\) proves all orders in (3). QED.

The order is specific to the current-weighted average. On two spins with covariance \(G=\left(\begin{smallmatrix}1&q\\q&1\end{smallmatrix}\right)\), deleting the second spin gives an extended covariance \(\operatorname{diag}(1,0)\). The difference has determinant \(-q^2<0\). Thus there is no pointwise deletion order to average first; both ingredients of the proof are material.

An immediate bound for signed probes is

\[
|D_B(f,g)|\le \sqrt{D_B(f,f)D_B(g,g)}
\le \sqrt{G(f,f)G(g,g)}.
\tag{6}
\]

In particular the bounded-domain representation controls a quadratic form on all signed source weights, without dividing an absolute mixing error by a rare deletion event.

## 3. Source subspace and its precise scope

Let \(G_{\cdot B}\) be the two-column source block and set

\[
P_B=G_{\cdot B}G_{BB}^{-1}G_{B\cdot},\qquad
T_B=G^{-1/2}D_BG^{-1/2}.
\tag{7}
\]

Then

\[
\boxed{0\preceq T_B\preceq I,\quad
T_BG^{1/2}e_b=G^{1/2}e_b\ (b=s,t),\quad
P_B\preceq D_B\preceq G.}
\tag{8}
\]

Indeed the source-row identity gives \(D_Be_b=Ge_b\). A self-adjoint contraction fixing the two-dimensional subspace spanned by \(G^{1/2}e_s,G^{1/2}e_t\) is the identity on that subspace, has no cross block to its orthogonal complement, and is positive on that complement. The orthogonal projection onto the source subspace is

\[
G^{1/2}E_B(G_{BB})^{-1}E_B^{\mathsf T}G^{1/2}.
\]

Conjugating its lower bound by \(G^{1/2}\) proves the last claim. This is also exactly the Schur complement of the source block of \(D_B\).

The diagonal of the positive remainder has a useful explicit check. With \(a=G_{us}\), \(b=G_{ut}\),

\[
(D_B-P_B)(u,u)
=\frac{(a-qb)(b-qa)}{q(1-q^2)}\ge0.
\tag{9}
\]

The algebra follows from \(G_{BB}^{-1}=(1-q^2)^{-1}\left(\begin{smallmatrix}1&-q\\-q&1\end{smallmatrix}\right)\). Its sign is consistent with the two GKS inequalities \(a\ge qb\), \(b\ge qa\).

These forced finite-graph modes do not prove a surviving continuum fourth defect. Suppose the source pair and the support of a fixed test are macroscopically separated and, on those separations, \(G_{xs},G_{xt}=O(a^{2\Delta})\), \(G_{st}\asymp a^{2\Delta}\), with \(\Delta>0\). Then the entries of \(P_B\) on that support are \(O(a^{4\Delta})\). Its quadratic form against the target field coefficients \(c a^{3-\Delta}f(ax)\) is \(O(a^{2\Delta})\), and tends to zero. A finite source projection cannot be retained as an order-one non-Gaussian certificate after this normalization.

## 4. Conditional continuum operator formulation

This section is conditional and does not supply any missing scaling input. Assume the target two-point forms converge to the Riesz form

\[
\langle f,g\rangle_{\mathcal H}=\iint f(x)|x-y|^{-2\Delta}g(y)\,dx\,dy,
\qquad \tfrac12<\Delta<1.
\tag{10}
\]

For a fixed distinct continuum pair \(B=\{s,t\}\), also assume rounding-independent separated two-point limits to the same Riesz kernel, and that, for each compact set away from \(B\), the rescaled lattice profiles to \(s_a,t_a\) have a uniform upper bound and the rescaled \(G_{s_at_a}\) a positive lower bound. Finally assume rounding-independent separated four-point limits that are continuous on configurations of distinct points. These are additional hypotheses, not conclusions from (3). The separated two-point hypothesis identifies the denominator and the pair subtractions in (11); convergence of smeared forms alone has not been substituted for it.

Equation (5) and PSD Cauchy–Schwarz bound \(c^2a^{-2\Delta}D_{B_a}(u,v)\) uniformly for \(au,av\) in such a compact set, even when \(u=v\). Piecewise-constant interpolation, pointwise convergence off the diagonal, and dominated convergence therefore give the limiting bilinear form

\[
\mathcal D_B(f,g)=\iint f(x)\left[-\frac{U_4(x,y,s,t)}{2S_2(s,t)}\right]g(y)\,dx\,dy,
\tag{11}
\]

initially for smooth tests supported away from the sources. The finite inequality (3) passes to

\[
0\le\mathcal D_B(f,f)\le\langle f,f\rangle_{\mathcal H}.
\tag{12}
\]

Removing arbitrarily small neighborhoods of two points is dense in the Riesz Hilbert space: for a smooth bounded test, the norm squared of its portion in a ball of radius \(\varepsilon\) is \(O(\varepsilon^{6-2\Delta})\), and then use completion. Thus (12) and polarization define a unique bounded positive contraction \(\mathsf T_B\) on \(\mathcal H\) such that

\[
\mathcal D_B(f,g)=\langle f,\mathsf T_Bg\rangle_{\mathcal H}.
\tag{13}
\]

This Hilbert space is the ordinary Euclidean two-point completion; it is not the reconstructed OS Hilbert space. No stress tensor, infinitesimal conformal generator, or operator-product limit has been introduced.

For a finite Möbius map \(M\) with local length factor \(\Omega_M\), define its action on admissibly supported tests by

\[
(U_Mf)(Mx)=\Omega_M(x)^{\Delta-3}f(x).
\tag{14}
\]

The distance identity \(|Mx-My|^2=\Omega_M(x)\Omega_M(y)|x-y|^2\), together with the Jacobian \(\Omega_M^3\), makes this action unitary for (10). Tests avoiding the pole and its image are dense; the inverse map gives the unitary extension.

The desired separated four-point covariance is precisely the additional intertwining assertion

\[
\boxed{\mathsf T_{MB}=U_M\mathsf T_BU_M^{-1}.}
\tag{15}
\]

The source conformal factors cancel between the fourth cumulant and \(S_2(s,t)\) in (11). The operator identity first gives the integrated covariance; continuity of the separated kernels upgrades its almost-everywhere equality to the pointwise identity. Without that regularity assumption the equivalence is only distributional. If \(M\) fixes both sources, (15) says that \(\mathsf T_B\) commutes with the indicated unitary. The finite-map statement avoids taking a commutator with an unbounded generator on an unspecified domain. Positivity and the bound \(\|\mathsf T_B\|\le1\) do not themselves imply (15). The annealed source-response estimate must still prove that dynamical assertion.

## 5. An existing algebraic obstruction survives the upper order

The peer [quartic-slice-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-2/msg/quartic-slice-obstruction.md), Git blob `907e5bb5aebdc3bb2a66c7903a0ef76c4aa1ce0c`, constructs a fully symmetric formal tensor \(T=-U/2\) with all positive slices, compatible repeated-label identities, and a dimension-dependent failure of a proposed inverse-bubble coercivity bound. Its tensor is not identified with an actual Ising fourth moment. Adding \(T_{st,\cdot,\cdot}/G_{st}\preceq G\) does not eliminate that obstruction.

To verify this added claim, retain its notation \(n=m^2\), \(g=1/m\), \(G_{ii}=1\), \(G_{ij}=g\) for \(i\ne j\), and

\[
t=\frac{2(n-2)g^3/(1+g)-g^2}{n-3},\qquad m\ge2.
\tag{16}
\]

For distinct frozen sources \(s,t\), the matrix \(G-T_{st,\cdot,\cdot}/g\) has zero source rows. Its remaining \((n-2)\)-dimensional block has diagonal \(1-g\) and off-diagonal \(g-t/g\). Its two eigenvalues are

\[
1-2g+t/g>0,\qquad
1-g+(n-3)(g-t/g)=\frac{(1-g)(1+(n-1)g)}{1+g}>0.
\tag{17}
\]

The first is positive because \(g\le1/2\) and \(t>0\). For repeated frozen sources, its slice is \(G_{\cdot s}G_{s\cdot}\preceq G\), by the usual one-coordinate Schur complement. Thus every normalized slice in that formal family is a positive contraction. The vanishing coercivity ratio proved in the peer note remains unchanged. This check precludes promoting (3) alone into that non-Gaussian lower bound; it does not provide a counterexample for the actual critical model.

## 6. Verification and remaining obligation

The exact checker `code/check_paired_defect_contraction.py` independently compares the spin-cumulant matrix with the current-averaged deleted covariance, including all collisions; checks rational Schur pivots for \(D_B,K_B,D_B-P_B\); and retains the individual-deletion negative control and the formal-family upper-order calculation. The finite identity does not depend on these tests. The written review is `work/review-paired-defect-contraction.md`.

All finite matrix inequalities pass to each fixed finite set of probes in the specified critical free infinite-volume state by taking free boxes first; their entries are fixed spin moments. This does not assert convergence of the full random deleted domain. Section 4 lists the separate scaling inputs needed for its operator formulation. Neither the contraction nor its conditional formulation proves the source-response intertwining, the target exponent, full-mesh convergence, non-Gaussianity, or the complete conformal limit.
