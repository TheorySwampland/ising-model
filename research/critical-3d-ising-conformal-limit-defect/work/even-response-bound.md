# Product bound for separated even response

Research date: 2026-10-08. The theorem below improves the previously recorded one-sided critical mixing estimate to a product of two boundary-sensitivity moduli. It applies to arbitrary deterministic signed or weakened nearest-neighbor couplings \(|\kappa_e|\le\beta_c\), with zero external field. Its proof uses the signed FK exploration already established in [thermodynamic-limit.md](thermodynamic-limit.md), conditional independence, and spin-flip symmetry. It uses no positivity of signed energy covariances and no current measure with signed weights.

The subsequent [spatial-folding theorem](replica-localization.md) gives a stronger explicit inverse-square estimate for the actual straight vector and planar normal response. The present result retains the broader arbitrary-background and prescribed-boundary scope specified below.

The principal consequences are

\[
\left|\operatorname{Cov}_{\kappa}(\sigma_e,\sigma_f)\right|
\le m_c(r)^2,
\qquad \operatorname{dist}(V(e),V(f))\ge2r+2,
\tag{1}
\]

\[
0\le C(n)\le\frac{\sinh^2(2\beta_c)}{q^2}
m_c\!\left(\left\lfloor\frac{n-2}{2}\right\rfloor\right)^2,
\qquad n\ge2,
\tag{2}
\]

for the exact lattice vector of [vector-response.md](vector-response.md). Here \(\sigma_e=\sigma_x\sigma_y\), \(V(e)=\{x,y\}\), \(m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}\), and \(q\) is the positive single-bulge expectation in that note. The squared modulus tends to zero but currently supplies no polynomial exponent in dimension three.

## Even boundary lemma

Let \(A\subset U\) be finite. In the homogeneous critical wired FK comparison model on \(U\), including the edges from \(U\) to its external vertex boundary, let \(C\subset U\) be the vertices connected to that boundary. Write

\[
q_{U,1}(A)=\phi_{U,c}^{\mathrm w}(A\cap C\ne\varnothing),
\qquad
q_{U,2}(A)=\phi_{U,c}^{\mathrm w}(|A\cap C|\ge2).
\tag{3}
\]

For any bounded \(F\) supported on \(A\), the existing boundary-mixture theorem gives

\[
\operatorname{osc}_{b}\gamma_{U,\kappa}^{b}(F)
\le \operatorname{osc}(F)q_{U,1}(A).
\tag{4}
\]

If \(F\) is even, meaning \(F(-\sigma_A)=F(\sigma_A)\), the stronger bound is

\[
\boxed{\quad
\operatorname{osc}_{b}\gamma_{U,\kappa}^{b}(F)
\le \operatorname{osc}(F)q_{U,2}(A).
\quad}
\tag{5}
\]

The oscillation over \(b\) includes every prescribed boundary assignment and the free boundary condition; the internal couplings are held fixed.

**Proof.** Use the common upper wired-cluster exploration from the thermodynamic note. At its end, \(R=U\setminus C\) has the same upper-model law for all lower boundary conditions. Every edge crossing between \(R\) and \(C\) was closed in the lower models. Conditional on the full exploration, the remaining spins in \(R\) have exactly the signed free law \(\gamma_{R,\kappa}^{\mathrm f}\), independent of the exposed lower root spins in \(C\). This law is invariant under simultaneous reversal of all spins in \(R\).

If \(A\subset R\), the law of \(F\) is common across boundary conditions. If \(A\setminus R=\{v\}\), the same is true: switching the value assigned to \(\sigma_v\) can be undone, as far as an even \(F\) is concerned, by reversing all spins in \(R\). That reversal preserves the signed free law. Thus this common conditional law can be defined by sampling \(\gamma_{R,\kappa}^{\mathrm f}\) and artificially setting \(\sigma_v=+1\), regardless of the actual possibly boundary-fixed spin at \(v\).

Formally, let \(\pi_A\) quotient \(\{-1,1\}^A\) by simultaneous global reversal. There are probability laws \(\nu_R\) on this quotient, independent of the boundary assignment, such that

\[
(\pi_A)_*(\gamma_{U,\kappa}^{b}|_A)
=\sum_{R:\,|A\setminus R|\le1}
w_U(R)\nu_R+q_{U,2}(A)\rho_b.
\tag{6}
\]

Here \(w_U\) is the upper exploration law, and \(\rho_b\) is a probability law when its coefficient is positive. Two quotient laws therefore have total variation at most \(q_{U,2}(A)\). Applying this to the even observable proves (5). This argument uses global spin reversal only in a genuinely free residual region; it does not presume that the signed measure is ferromagnetic. \(\square\)

For a bond \(e=xy\), (5) gives

\[
\operatorname{osc}_b\gamma_{U,\kappa}^{b}(\sigma_e)
\le2\phi_{U,c}^{\mathrm w}(x\in C,y\in C)
\le2\min\{m_U^+(x),m_U^+(y)\}.
\tag{7}
\]

If \(B_r(x)\cup B_r(y)\subset U\), ferromagnetic domain monotonicity in the comparison model bounds the last minimum by \(m_c(r)\).

## Product theorem

Let \(F,G\) be bounded real observables supported in \(A\subset U\) and \(B\subset W\), respectively. Assume \(U\cap W=\varnothing\) and that there is no nearest-neighbor edge from \(U\) to \(W\). In a finite-volume application, require \(U\cup\partial U\) and \(W\cup\partial W\) to lie inside the volume. The infinite-volume application uses any DLR state; critical uniqueness supplies the canonical state used elsewhere in the unit.

For each observable put \(q_F=q_{U,2}(A)\) if it is even and \(q_F=q_{U,1}(A)\) otherwise, and similarly define \(q_G\). Then

\[
\boxed{\quad
|\operatorname{Cov}_{\kappa}(F,G)|
\le\frac{\operatorname{osc}(F)\operatorname{osc}(G)}4\,q_Fq_G.
\quad}
\tag{8}
\]

**Proof.** Condition on the spins in \(H=(U\cup W)^c\), with any fixed outer boundary retained in a finite system. The conditional Hamiltonian splits into its \(U\) and \(W\) parts, so \(F\) and \(G\) are conditionally independent. Let

\[
X=\mathbb E[F\mid\sigma_H],\qquad
Y=\mathbb E[G\mid\sigma_H].
\]

The law of total covariance gives \(\operatorname{Cov}(F,G)=\operatorname{Cov}(X,Y)\). All of \(\partial U\) and \(\partial W\) is contained in \(H\), so (4) or (5) bounds the ranges of \(X,Y\) by \(\operatorname{osc}(F)q_F\) and \(\operatorname{osc}(G)q_G\). A random variable with range length \(d\) has variance at most \(d^2/4\): subtract the midpoint of that range and use the variational characterization of variance. Cauchy–Schwarz therefore proves (8). No independence between \(X\) and \(Y\) is assumed. \(\square\)

For bonds take \(U=B_r(V(e))\), \(W=B_r(V(f))\). The distance hypothesis in (1) ensures the no-edge condition. Each bond observable has oscillation two, and (7) gives \(q_F,q_G\le m_c(r)\), proving (1). Arbitrary deterministic signs multiplying either bond do not change the bound. All estimates remain valid along a coupling interpolation that stays within \([-\beta_c,\beta_c]\).

For general bounded observables, (8) also gives the useful bound

\[
|\operatorname{Cov}_{\kappa}(F,G)|
\le\|F\|_\infty\|G\|_\infty|A||B|m_c(r)^2
\tag{9}
\]

when their support neighborhoods obey the same separation condition. Thus the squaring mechanism is conditional independence in two regions, rather than even parity alone. Even parity sharpens the boundary event and yields the particularly clean bond constant in (1).

## Vector and shape consequence

Set \(s=\sinh(2\beta_c)\). Each vector component in [vector-response.md, equation (6)](vector-response.md) is a signed sum of two bond observables, with coefficients of absolute value \(s/(2q)\). For slices at separation \(n\), every pair of such bonds has endpoint-set distance \(n\). Expanding the covariance and applying (1) to its four terms proves

\[
|\operatorname{Cov}(V_i(0),V_j(n))|
\le(s/q)^2m_c(r)^2,\qquad n\ge2r+2.
\tag{10}
\]

The transverse symmetry makes the matrix diagonal, and the special longitudinal spectral theorem makes the diagonal \(C(n)\) nonnegative. These are independent facts from the cited vector and spectral notes; the absolute-value bound itself does not require them. Taking the greatest allowed integer \(r\) proves (2). In the notation \(M=e^{2\beta_c}s\), it follows that \(C(n)\le M^2m_c(r)^2\).

For disjoint finite bond-flip sets \(D,E\), put \(\kappa_D=\sum_{e\in D}|\kappa_e|\), \(\kappa_E=\sum_{f\in E}|\kappa_f|\). The exact interpolated mixed log ratio from [lattice-response.md](lattice-response.md) has integrand

\[
4\sum_{e\in D,f\in E}\kappa_e\kappa_f
\operatorname{Cov}_{\kappa(s,t)}(\sigma_e,\sigma_f).
\]

If \(\operatorname{dist}(V(D),V(E))\ge2r+2\), apply (1) to each pair throughout the interpolation to obtain

\[
\boxed{\quad
\left|\log\frac{Z_{\kappa^{D\cup E}}Z_\kappa}
{Z_{\kappa^D}Z_{\kappa^E}}\right|
\le4\kappa_D\kappa_E\,m_c(r)^2.
\quad}
\tag{11}
\]

Finite-volume collars are required as above. Local convergence and bounded finite tilts pass (11) to the canonical infinite signed state. This improves the previous \(16\kappa_D\kappa_E m_c(r)\) estimate, with the explicitly stronger separation condition. It still does not control moves whose number of bonds diverges unless that divergence is balanced by an additional rate estimate.

The [longitudinal spectral representation](line-spectral.md) now also gives, for \(0<\varepsilon\le1/2\),

\[
\rho_{\mathrm{vec}}([1-\varepsilon,1])
\le4(s/q)^2
m_c\!\left(\left\lfloor
\frac{\lfloor1/\varepsilon\rfloor-2}{2}
\right\rfloor\right)^2.
\tag{12}
\]

Indeed, with \(n=\lfloor1/\varepsilon\rfloor\), every \(\lambda\ge1-\varepsilon\) satisfies \(\lambda^n\ge(1-\varepsilon)^{1/\varepsilon}\ge1/4\). Therefore \(\rho([1-\varepsilon,1])\le4C(n)\), and (2) applies. This is a quantitative endpoint modulus in terms of a well-defined finite ferromagnetic observable, not the conjectured \(O(\varepsilon^4)\) tail.

## Why two contacts do not supply two arms

The event in (7) does not require two disjoint paths to the boundary. In fact, for adjacent vertices \(x,y\) with \(e=xy\subset U\), positive association in the **upper ferromagnetic FK model** proves

\[
\begin{aligned}
\phi_{U,c}^{\mathrm w}(x,y\in C)
&\ge\phi_{U,c}^{\mathrm w}(e\text{ open},x\in C)\\
&\ge\phi_{U,c}^{\mathrm w}(e\text{ open})m_U^+(x)\\
&\ge\tanh(\beta_c)m_U^+(x).
\end{aligned}
\tag{13}
\]

The last line uses the single-edge FK lower conditional probability \(p_c/[p_c+2(1-p_c)]=\tanh\beta_c\). Together with the upper bound by \(m_U^+(x)\), this shows that the two-contact event for neighboring endpoints is comparable to one boundary connection, uniformly in the domain. Both contacts may share their entire distant path.

Consequently this event cannot by itself furnish a second one-arm factor at each end. The square in (1) comes from two separated conditioning regions. Replacing it by a fourth power would require a genuinely stronger estimate for the even conditional kernel, not a reinterpretation of the same event. The vector triangle inequality in (10) also discards transverse cancellations; proving that those cancellations gain further decay remains a distinct possibility.

As a literature check, [van Engelenburg, Garban, Panis, and Severo, arXiv:2510.23423v2, §1.1.2 after Theorem 1.12](https://arxiv.org/html/2510.23423v2#S1.SS1.SSS2) explicitly leaves a polynomial upper bound for the three-dimensional critical wired or infinite-volume one-arm probability open. Their §3.3, Lemma 3.3 proves a squared-magnetization bound for the **ferromagnetic** wired-versus-free bond difference, using a ferromagnetic correlation inequality. That statement has different hypotheses from (5)–(8) and does not establish the corresponding bound for arbitrary signed boundary kernels.

## Review and remaining estimate

The delegated reviewer `graphical_estimate/even_fk_audit` independently checked the spin-flip quotient common law, the factorization after conditioning outside two regions, the factor \(1/4\) in (8), the bond constant in (1), the vector coefficient in (10), the interpolation coefficient in (11), and the contact comparison (13). No finite enumeration is needed for these structural proofs, and no new sign-positivity assumption was introduced. The upstream signed exploration theorem remains an explicit dependency.

The contribution is a proved improvement from one boundary modulus to its product, together with an exact explanation of the parity gain and its limitation. Historical novelty has not been established. The important unresolved input is a signed even-kernel or vector-cancellation estimate with a controlled spatial rate; the desired \(n^{-4}\) vector asymptotic and an interaction-sensitive bulk bridge remain unproved.
