# A surface resolvent window for the original critical field

Ising **3.3.7**, batch **015**, 2026-10-12 UTC. Author: **root / Lacia**. Author version 1; independent mathematical review pending. **The complete original problem remains open.**

## 1. Statement and contribution

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be exactly the critical, zero-field, unit nearest-neighbor state in the question, and put \(P=\{0\}\times\mathbb Z^2\). Assume only the explicit, still unproved two-point envelope
\[
0\le G(x,y)=E_\mu\sigma_x\sigma_y
 \le C_0(1+|x-y|)^{-2\Delta},\qquad \tfrac12<\Delta<1.
\tag{SR1}
\]
Neither the full H2 covariance limit nor a Gaussian branch is assumed. The source normalization is the original fixed form
\[
\Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x,
\qquad c>0,\quad f\in\mathcal S(\mathbb R^3;\mathbb R).
\tag{SR2}
\]
No variance normalization or slowly varying correction is substituted.

Let \(r=(r_e)\) be any finitely supported, nonnegative array on the unordered nearest-neighbor edges contained in \(P\). Define
\[
W_r=\sum_{e=\{i,j\}\subset P}r_e\sigma_i\sigma_j,
\quad d\mu_{s,r}=\frac{e^{sW_r}}{E_\mu e^{sW_r}}d\mu,
\quad 0\le s\le1.
\tag{SR3}
\]
The perturbation changes actual plane bond strengths from \(\beta_c\) to \(\beta_c+s r_e\). Each support is finite, but its size, position and shape may depend arbitrarily on \(a\). Set
\[
S_P=\left(\sum_{z\in\mathbb Z^2}G(0,(0,z))^2\right)^{1/2}<\infty,
\quad L_r=2\sqrt2\,\|r\|_{\ell^2(E(P))},
\quad q_r=S_PL_r.
\tag{SR4}
\]
The diagonal term of \(S_P\) is included. Its finiteness follows from \(4\Delta>2\).

**Theorem SR-A.** Fix \(q_0<1\). Uniformly over every such finite perturbation with \(q_r\le q_0\), all \(0<a\le1\), every fixed finite real Schwartz family \(f_1,\ldots,f_m\), and every fixed compact \(K\subset\mathbb C^m\),
\[
\sup_{z\in K}\left|
 E_{\mu_{1,r}}e^{\sum_j z_j\Phi_a(f_j)}
 -E_\mu e^{\sum_j z_j\Phi_a(f_j)}\right|
\le C_{K,f,q_0}\,a^{2\Delta-1}\|r\|_2.
\tag{SR5}
\]
Every fixed mixed moment has the same order of difference. The two field families are uniformly tight in the strong tempered-distribution topology and have the same subsequential limit laws. In particular, a full original field limit, if it is subsequently proved, is preserved by all these perturbations with the same fixed \(c,\Delta\).

For fixed real sources \(U,V\), with
\(b_0(U)_i=\sum_x|u_x|G(i,x)\) for \(U=\sum_xu_x\sigma_x\), the finite-change covariance estimate underlying this theorem is
\[
\left|E_{\mu_{1,r}}UV-E_\mu UV\right|
\le\frac{L_r}{1-q_r}\,
 \|b_0(U)\|_{\ell^4(P)}\|b_0(V)\|_{\ell^4(P)}.
\tag{SR6}
\]

**Theorem SR-B.** If \(2q_r<1\), the same actual finite perturbation also satisfies the likelihood upper bound
\[
\log\bigl(1+\chi^2(\mu_{1,r}\Vert\mu)\bigr)
\le \frac{4S_P^2\|r\|_2^2}{(1-q_r)(1-2q_r)}.
\tag{SR7}
\]
Because the density is plane measurable, this is exactly the same chi-squared divergence for the plane marginals. It is not an auxiliary observer likelihood.

For a fixed physical plane patch with \(O(a^{-2})\) edges, amplitudes \(r_e=O(a)\) with a sufficiently small fixed \(\ell^2\) budget therefore have bounded likelihood cost but affect every fixed bulk source transform by only \(O(a^{2\Delta-1})\). This is a sufficient perturbation window; no sharp surface critical exponent is asserted.

**Attribution and new step.** The entrywise matrix Riccati comparison is already proved in this unit's [TSc, TSc17--18](thermal-score.md), and the general determinant/Fisher likelihood bound is TSc23. The all-Schwartz pointwise source envelope is already [WC, WC23--28](weak-channel.md). They are credited and reconstructed only where needed below. The new operator step is the support-uniform plane \(\ell^4\to\ell^4\) resolvent bound from the square-summable plane propagator and an \(\ell^2\) bond array. Its consequences are the finite strengthening window, the full transform/moment/field transfer, and the explicit surface likelihood budget. The companion weakening manuscript independently uses a positive-source MGF comparison suggested by `audit_scale`; the author received that suggestion and uses the same credited comparison in Section 5. There is no claim of an independent review of that companion manuscript.

## 2. Plane operator bound

For a finite array \(r\), let \(A_{ij}=r_{\{i,j\}}\) on neighboring plane sites, with \(A\) symmetric and zero elsewhere. The four coordinate displacements in \(P\) are denoted by \(\mathcal N\), and \(r_\delta(i)=r_{\{i,i+\delta\}}\). Thus
\[
(Af)(i)=\sum_{\delta\in\mathcal N}r_\delta(i)f(i+\delta),
\qquad \sum_\delta\|r_\delta\|_2^2=2\|r\|_2^2.
\]
Hölder for each shifted product and Cauchy--Schwarz over the four directions give
\[
\|Af\|_{4/3}
\le\sum_\delta\|r_\delta\|_2\|f\|_4
\le 2\sqrt2\|r\|_2\|f\|_4=L_r\|f\|_4.
\tag{SR8}
\]
Let \(G_P\) be convolution on \(P\) by the original plane two-point function. Discrete Young convolution, with \(1+1/4=1/2+3/4\), gives
\[
\|G_P h\|_4\le S_P\|h\|_{4/3},
\qquad \|G_PA\|_{4\to4}\le q_r.
\tag{SR9}
\]
These statements also hold for the restriction of the zero-field two-point matrix of any original free box: GKS domination bounds every entry by the infinite-state convolution kernel, and extension by zero does not change the indicated norms. The estimates do not depend on the containing box or on the perturbation support.

Consequently, for \(s q_r<1\),
\[
\|(I-sG_PA)^{-1}\|_{4\to4}\le(1-sq_r)^{-1}.
\tag{SR10}
\]
Its Neumann series is entrywise nonnegative. No covariance matrix is claimed to be ordered in Loewner order at this step.

## 3. The inherited Riccati comparison and its surface use

Initially work in a finite free box containing all edges and the source support. Let \(G_s\) be the zero-field covariance matrix at couplings \(J+sA\), with \(J\) the original box couplings. At each \(s\), GKS and the repeated-label Lebowitz inequality give
\[
0\le\frac{d}{ds}G_s(x,y)
\le(G_sAG_s)(x,y).
\tag{SR11}
\]
Indeed the derivative is \(\sum_{i<j}r_{ij}\operatorname{Cov}_s(\sigma_x\sigma_y,\sigma_i\sigma_j)\), bounded above by the two crossing pairings. The equality \(G_s(x,x)=1\) is consistent with the inequality and is not omitted.

As in TSc17--18, the nonnegative matrix cone makes \(M\mapsto MAM\) entrywise increasing. On any compact time interval before the resolvent singularity, the positive part of the difference from the equality solution obeys a finite-dimensional Gronwall estimate. Hence
\[
G_s\le X_s:=(I-sG_0A)^{-1}G_0
\quad\text{entrywise}.
\tag{SR12}
\]
To verify that this comparison is available up to \(s=1\), one must control the actual spectrum. All nonzero eigenvalues of \(G_0A\) are those of the plane compression \(G_{0,P}A_P\); this follows either from its block matrix form, ordering plane coordinates first, or from the nonzero-spectrum identity for rectangular products. SR9 bounds their absolute values by \(q_r\). Moreover \(G_0\) is positive definite on a finite box, so \(G_0A\) is similar to the real symmetric matrix \(G_0^{1/2}AG_0^{1/2}\). Thus the finite Riccati comparison has no singularity for \(s q_r<1\), including any negative eigenvalues. This is a genuine support-uniform spectral check, not merely an entrywise formal series.

For a nonnegative finite source vector \(u\), write \(b_s=(G_su)|_P\). Restrict the identity \(X_s=G_0+sG_0AX_s\) to the plane and apply it to \(u\). It yields
\[
0\le b_s\le (I-sG_{0,P}A_P)^{-1}b_0,
\qquad \|b_s\|_4\le\frac{\|b_0\|_4}{1-sq_r}.
\tag{SR13}
\]
For a signed source, the same bound applies to its absolute coefficient envelope. It does not identify a signed-field covariance with a zero-field one.

## 4. The finite covariance change and the exact source scale

The absolute value of the coupling derivative of \(E_s UV\) is at most
\[
\sum_{i<j}r_{ij}
 [b_s(U)_i b_s(V)_j+b_s(U)_j b_s(V)_i]
=b_s(U)^TA b_s(V).
\tag{SR14}
\]
Here each \(b_s\) uses absolute source coefficients. The zero-field covariance of any two spin monomials is nonnegative, so absolute source coefficients legitimately dominate the derivative even for signed \(U,V\). Hölder and SR8--13 imply that SR14 is at most
\[
\frac{L_r\|b_0(U)\|_4\|b_0(V)\|_4}{(1-sq_r)^2}.
\]
Since \(\int_0^1(1-sq)^{-2}ds=(1-q)^{-1}\), including the continuous case \(q=0\), integration proves SR6.

For completeness, the WC pointwise bound is
\[
b_0(\Phi_a(f))_i
\le C_f a^\Delta(1+|ai|)^{-2\Delta},\qquad i\in P.
\tag{SR15}
\]
Its proof retains the exact diagonal: write
\(F_a(w)=a^3\sum_x|f(ax)|(a+|ax-w|)^{-2\Delta}\). The lattice sum in \(|ax-w|\le1\) is bounded because \(2\Delta<3\); outside it, a weighted Schwartz bound applies. Multiplication by \(a^\Delta\) gives SR15, even when the source crosses the plane. The two-dimensional fourth-power sum therefore gives
\[
\|b_0(\Phi_a(f))\|_4^2\le C_f a^{2\Delta-1}.
\tag{SR16}
\]
The tail sum uses \(8\Delta>2\). The stricter \(\Delta>1/2\) in this manuscript is needed both for \(S_P<\infty\) and for the vanishing exponent \(2\Delta-1\). The same shell estimate gives \(E_\mu\Phi_a(|f|)^2\le C_f\); here \(\Phi_a(|f|)\) means the explicit positive-coefficient lattice sum, without claiming that \(|f|\) is smooth.

All constants can be bounded by a fixed weighted Schwartz supremum seminorm, with a sufficiently high polynomial weight. No separation of the bulk source from the plane and no truncation of the physical plane are used.

## 5. Positive-source transform comparison and arbitrary complex source

Let \(X=\sum_x h_x\sigma_x\), with finite \(h_x\ge0\), and let \(M_s(h)=E_s e^X\). Under the positive external field \(h\), GKS gives
\(E_s^h\sigma_i\sigma_j\ge G_s(i,j)\). Positive-field GHS gives the truncated covariance bound \(C_s^h(i,j)\le G_s(i,j)\); this is already proved in TSc13. Integrating the mean along the ray \(th\), \(0\le t\le1\), gives \(0\le m_s^h(i)\le b_s(h)_i\). Hence
\[
0\le E_s^h\sigma_i\sigma_j-G_s(i,j)
\le m_s^h(i)m_s^h(j)
\le b_s(h)_i b_s(h)_j.
\tag{SR17}
\]
Only nonnegative external fields are used here. The middle inequality is obtained by writing the two-point function as truncated covariance plus the mean product.

Differentiate the normalized source partition function in the actual bond parameter:
\[
0\le\frac{d}{ds}\log M_s(h)
=\sum_{i<j}r_{ij}[E_s^h\sigma_i\sigma_j-G_s(i,j)]
\le\tfrac12 b_s(h)^TA b_s(h).
\tag{SR18}
\]
Therefore, with
\[
\eta_r(h)=\frac{L_r}{2(1-q_r)}\|b_0(h)\|_4^2,
\]
one has
\[
0\le\log M_1(h)-\log M_0(h)\le\eta_r(h),
\quad
0\le M_1(h)-M_0(h)
\le e^{E_\mu X^2/2+\eta_r(h)}\eta_r(h).
\tag{SR19}
\]
The last estimate uses the positive-source sub-Gaussian bound \(M_0(h)\le e^{E_\mu X^2/2}\), obtained by twice integrating positive-field GHS. It does not use a Gaussian limit.

Now take arbitrary finitely supported complex coefficients \(v_x\), and choose \(h_x\ge|v_x|\). Every even spin-monomial expectation is nondecreasing as the plane bonds are increased, and every odd one stays zero. The absolutely convergent exponential series then gives
\[
\left|E_1e^{\sum_xv_x\sigma_x}-E_0e^{\sum_xv_x\sigma_x}\right|
\le M_1(h)-M_0(h).
\tag{SR20}
\]
This uses positivity of the **moment increments**, not a false coefficientwise comparison of logarithms. Repeated spin labels reduce to ordinary monomials and obey the same GKS comparison.

For a fixed complex parameter vector \(z\), choose
\(h_x=c a^{3-\Delta}\sum_j|z_j||f_j(ax)|\). SR15--16 and the uniform source variance bound apply to this envelope. On any fixed compact set of \(z\), SR19--20 prove SR5. Every such source is absolutely summable at each fixed mesh. Finite source truncations converge uniformly as random variables, including their bounded finite-perturbation expectations at that mesh, so the estimates extend to the full Schwartz sums before taking \(a\downarrow0\).

Entire source transforms at every fixed mesh and the uniform estimate on a slightly larger polydisc give the claimed mixed-moment rate by Cauchy's formula. Equivalently, one can dominate each signed mixed-moment increment by the corresponding positive-envelope moment increment. The estimate applies to every fixed order; no growing-order assertion is made.

## 6. Original infinite state and whole-field transfer

At fixed \(a,r,s\), the perturbation is a bounded finite cylinder function. The original free-box construction therefore gives, for every bounded cylinder \(F\),
\[
E_{\mu_{s,r}}F
=\lim_{\Lambda\uparrow\mathbb Z^3}
\frac{E_{\mu_\Lambda}[F e^{sW_r}]}{E_{\mu_\Lambda}e^{sW_r}}.
\tag{SR21}
\]
All denominators are positive. The finite estimates above are uniform in the containing free box, so SR21 passes them to precisely the specified original state and its finite perturbation. No infinite random-field or infinite bond-product density is introduced. Each volume limit precedes the source truncation and mesh limit for the fixed objects involved.

There is a common strong-\(\mathcal S'\) tightness argument. SR6 and the source-envelope estimate yield
\[
\sup_{a,r:q_r\le q_0}E_{\mu_{1,r}}|\Phi_a(f)|^2
 +\sup_a E_\mu|\Phi_a(f)|^2
\le C p(f)^2,
\tag{SR22}
\]
for a fixed continuous Schwartz seminorm \(p\). One may dominate \(p(f)\) by \(C\|(1+H)^k f\|_2\), where \(H=-\Delta_x+|x|^2\) is the three-dimensional harmonic oscillator and \(k\) is a sufficiently large fixed integer. This is the usual weighted Sobolev description of the Schwartz topology; it is unrelated to the critical exponent \(\Delta\).

Let \(h_\nu\) be its Hermite basis, with eigenvalues \(\lambda_\nu=2|\nu|+3\), and use
\[
\|T\|_{-s}^2=\sum_\nu(1+\lambda_\nu)^{-2s}|T(h_\nu)|^2.
\]
SR22 implies a uniform expectation bound for this norm whenever \(s>k+3/2\), because the number of eigenvalues at level \(n\) is \(O(n^2)\). Hilbert balls in this space are compact in the space with norm \(\|\cdot\|_{-(s+1)}\); the latter embeds continuously in the strong dual of Schwartz space by Cauchy--Schwarz on each Schwartz bounded set. Markov's inequality therefore gives strong-\(\mathcal S'\) tightness. This is the same type of compact-Hilbert argument used in TSc Section 7, with the new uniform covariance estimate SR22.

SR5 on imaginary parameters shows that paired original and perturbed subsequences have the same limiting characteristic functionals. Tightness and the countable separating Hermite coordinates identify the probability laws. Each original convergent subsequence thus forces the corresponding perturbed sequence to converge to the same law, and conversely. The argument works along every sequence of real meshes; it does not first select a dyadic lattice.

This transfer preserves whatever limiting law is actually established. It proves neither existence of the prescribed full original limit nor its non-Gaussian, OS, smoothness or Möbius properties.

## 7. A likelihood budget from the same surface norm

The general TSc23 bound, with zero magnetic field and parameter increment one, is
\[
\log(1+\chi^2)\le
\frac{\operatorname{Tr}(B^2)}{2(1-b)(1-2b)},
\quad B=G_0^{1/2}AG_0^{1/2},\quad b=\|B\|_{\rm op},\quad 2b<1.
\tag{SR23}
\]
It follows by integrating the true path variance over the exact second difference of \(\log E e^{sW_r}\); the already proved TSc estimate is not differentiated as a mere function inequality. SR9--12 give \(b\le q_r\). It remains to pay the trace independently of the perturbation support.

Write \(g(z)=G(0,(0,z))\). Expansion in the four directed displacements gives terms
\[
\sum_{i,k} r_\delta(i)r_\epsilon(k)
 G_0(i+\delta,k)G_0(k+\epsilon,i).
\]
Their absolute values are bounded by convolution with
\(g(k-i-\delta)g(k-i+\epsilon)\), whose \(\ell^1\) norm is at most \(S_P^2\) by Cauchy--Schwarz and translation. Young in \(\ell^2\) now yields
\[
\operatorname{Tr}(AG_0AG_0)
\le S_P^2\left(\sum_\delta\|r_\delta\|_2\right)^2
\le8S_P^2\|r\|_2^2.
\tag{SR24}
\]
This also holds in finite free boxes by entrywise domination. Substitute SR24 and \(b\le q_r\) in SR23, then pass the bounded finite tilt to the infinite state. This proves SR7. All actual normalizers at one and two times the perturbation are retained.

## 8. Signed finite perturbation and the remaining direction

A useful direct corollary allows signed nearest-neighbor plane changes \(d_e\) with finite support and \(\beta_c+d_e\ge0\). Write \(d=d^+-d^-\). The negative envelope preserves ferromagnetism because \(d_e^-\le\beta_c\). GKS orders every even spin-monomial moment of the signed perturbation between the two laws with bond arrays \(-d^-\) and \(+d^+\). The companion [finite weakening theorem](local-plane-response.md), together with SR5 for \(+d^+\), therefore gives the same transform and fixed-moment convergence when \(S_P 2\sqrt2\|d^+\|_2\le q_0<1\) and \(\|d^-\|_2\) is uniformly bounded. This corollary adopts that companion theorem after its own review; it is not an additional independent proof of the weakening result. No signed-tilt chi-squared upper bound is asserted here.

The new theorem shows that a broad class of actual local surface changes is invisible to the macroscopic bulk field under SR1. It does not control a surface array with unbounded \(\ell^2\) norm or with resolvent norm reaching its comparison threshold. The failure of this sufficient Neumann bound is not a phase transition theorem. It also does not control arbitrary nonlocal pair perturbations, arbitrary even plane functions, or the entire microscopic plane law in total variation. Indeed SR7 gives only bounded, not vanishing, likelihood divergence when \(\|r\|_2\) stays at a small positive constant.

For the conditional-covariance research route, the consequence is a concrete restriction: producing a nonzero macroscopic response by surface strengthening requires leaving this small surface \(\ell^2\) window. That narrows the admissible perturbation mechanisms but supplies no positive response outside the window. Fixed pure-power normalization, complete-mesh uniqueness, a non-Gaussian lower bound, and full OS/Möbius covariance in the original model remain unproved.

## 9. Source and verification scope

- Original model, authorization and target: own ENTRY and both input files at remote snapshot `93a401730c0d8262bf7eeeee05d8dd5cc145657a`; read in full.
- [thermal-score.md](thermal-score.md), blob `996583be3ed60e859e04ef3fff855c8f1757d750`: Sections 2--3 were read in full for TSc13 and TSc17--23. The corresponding review's Sections 1--4 and the beginning of Section 5 were read; this is adoption of stated proof interfaces, not a fresh review of that entire prior package. Its Section 7 is credited for the prior strong-dual compact-Hilbert strategy; the argument actually needed here is given in Section 6 above.
- [weak-channel.md](weak-channel.md), blob `d180a5478cda0df5ca1f3f59d9f7151a3be67430`: source and posterior Sections 1--3, the countable-observer passage and full Schwartz Section 5 were read; SR15 uses its already proved pointwise envelope, not its additional H2/G conclusions.
- GKS, GHS and the repeated-label Lebowitz bound are classical; the needed finite GHS and Riccati proofs are already reproduced in TSc. Root additionally opened the original Lebowitz paper, *GHS and other inequalities*, CMP 35 (1974), 87--92, DOI `10.1007/BF01646608`, and read the returned six-page text, whose formula OCR is incomplete. No image-level source verification is claimed. The DSS primary statement in arXiv:2107.09243v3 was read, but arbitrary signed external-field monotonicity is not needed or assumed in this manuscript.
- The all-complex-source comparison was discussed with `audit_scale`; the actual inequalities and coefficient argument are explicitly proved in Section 5. Root is a contributor to the companion weakening proof and does not count as its independent reviewer.
- No new numerical experiment, critical simulation or old-checker rerun is used. The proof is analytic. Future independent review and any corrections are recorded separately.
