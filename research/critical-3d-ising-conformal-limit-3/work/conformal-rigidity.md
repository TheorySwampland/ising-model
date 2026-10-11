# Conformal rigidity from spherical overlap and angular information

Written 2026-10-12. This is a conditional result for the compactification of the original critical Ising field constructed in [the spherical Ward note](spherical-ward.md). It does not establish that field limit, its exponent, or a new estimate on its conformal response. The addition is a measure decomposition under the conformal group and a finite-source sufficient condition that preserves non-Gaussianity.

For a law invariant under Euclidean similarities, averaging over sphere rotations produces a genuinely conformal-quasi-invariant reference measure. Its absolutely continuous part in the original law is exactly the maximal conformally invariant submeasure. Every conformal transformation that moves the compactification point has the same Hellinger overlap with the original law: the mass of this invariant part. Consequently a uniform angular Fisher-information bound for one sphere rotation, measured on increasingly complete Gaussian-noisy spherical records, would force conformal covariance. The elementary bound grows with the number of modes and does not establish this criterion.

## Setting and group action

Retain the hypotheses of [the spherical construction](spherical-ward.md): a global covariance envelope, convergence of the actual fields along the specified mesh sequence in law and moments, entire limiting covariance

\[
Q(h,k)=\iint_{S^3\times S^3}h(u)k(v)|u-v|^{-2\Delta}\,dV(u)dV(v),
\qquad 0<\Delta<3/2,
\tag{1}
\]

and invariance of the full limiting Euclidean law under translations, rotations, and dilations with dimension \(\Delta\). The target range is \(1/2<\Delta<1\). These are hypotheses, not conclusions obtained from the covariance alone. A subsequential field with homogeneous covariance need not satisfy the full-law dilation hypothesis.

The spherical lattice field remains

\[
\Psi_a(h)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x
\omega(ax)^{3-\Delta}h(P(ax)),
\qquad \omega(x)=\frac2{1+|x|^2},
\tag{2}
\]

with the original spins and coupling. Its limit \(\Psi\) has law \(\mu\). Work on the separable Hilbert space \(E=H^{-3}(S^3)\), on which the spherical construction gives weak convergence. Let

\[
G=\operatorname{Conf}^{+}(S^3)\simeq SO_0(4,1),\qquad K=SO(4),
\qquad P_0=\{g\in G:gN=N\},
\tag{3}
\]

where \(N\) is the compactification point. The notation \(P_0\) distinguishes the parabolic subgroup from the stereographic map \(P\) in (2). In Euclidean coordinates, \(P_0\) consists of orientation-preserving similarities.

If \(g^*ds^2=\lambda_g^2ds^2\), define the left action on distributions by

\[
(\alpha_g\psi)(h)=\psi(T_gh),\qquad
T_gh=\lambda_g^{3-\Delta}(h\circ g).
\tag{4}
\]

The conformal-factor cocycle gives \(\alpha_g\alpha_h=\alpha_{gh}\). For rotations, \(T_kh=h\circ k\). The action is continuous on \(E\): the chain rule gives locally uniform bounds for \(T_g\) on \(H^3\); duality gives the corresponding bounds on \(H^{-3}\); continuity on smooth functions and their density then gives strong continuity, and the local uniform bounds give joint continuity. Thus no discontinuous distribution-space representation is being assumed.

The Euclidean invariance and the cutoff extension from the spherical note give

\[
(\alpha_p)_*\mu=\mu\qquad(p\in P_0).
\tag{5}
\]

All group pushforwards below refer to (4). The orientation-preserving statement suffices: the assumed spatial reflection symmetry extends the resulting invariance to the full Möbius group in the original problem.

## Rotation average and invariant component

The next result is a statement about any continuous \(G\)-action on a Polish space and any \(P_0\)-invariant probability, so it does not use Gaussianity, reflection positivity, or the Ising inequalities.

Define the rotation average

\[
\bar\mu=\int_K k_*\mu\,dk,
\tag{6}
\]

with normalized Haar measure. Since \(G/P_0\simeq S^3\), the measure \(\mu_q=g_*\mu\), where \(gN=q\), is well defined. It depends continuously on \(q\) in the weak topology, as can be seen using local continuous sections in \(K\). If \(\eta\) denotes normalized spherical volume, then

\[
\bar\mu=\int_{S^3}\mu_q\,\eta(dq),\qquad
g_*\bar\mu=\int_{S^3}\mu_q\,r_g(q)\eta(dq),
\quad r_g(q)=\lambda_{g^{-1}}(q)^3.
\tag{7}
\]

For each fixed \(g\), the smooth positive function \(r_g\) has a positive minimum and finite maximum. Consequently

\[
(\min r_g)\bar\mu\le g_*\bar\mu\le(\max r_g)\bar\mu.
\tag{8}
\]

In particular, \(\bar\mu\) is quasi-invariant under the full group. A component of the continuum mixture need not be absolutely continuous with respect to that mixture; (8) is a statement about the average only.

Write the Lebesgue decomposition

\[
\mu=\lambda+\sigma,\qquad \lambda\ll\bar\mu,
\quad \sigma\perp\bar\mu.
\tag{9}
\]

**Invariant-component theorem.** Both components in (9) are \(P_0\)-invariant. The measure \(\lambda\) is \(G\)-invariant and is the largest \(G\)-invariant finite measure dominated by \(\mu\). For every \(g\notin P_0\),

\[
\boxed{
\mu\wedge g_*\mu=\lambda,\qquad
\operatorname{Aff}(\mu,g_*\mu)=\lambda(E),\qquad
\|\mu-g_*\mu\|_{\mathrm{TV}}=1-\lambda(E).
}
\tag{10}
\]

Here \(\operatorname{Aff}(\rho,\tau)=\int\sqrt{d\rho\,d\tau}\), the meet is the largest common submeasure, and total variation is normalized to lie in \([0,1]\) for probabilities.

To prove the invariance assertion, uniqueness of the Lebesgue decomposition and (8) show that \(p_*\lambda=\lambda\) and \(p_*\sigma=\sigma\) for \(p\in P_0\). On \(L^2(\bar\mu)\), the nonsingular Koopman representation is

\[
(U_gF)(\psi)=\sqrt{\frac{d(g_*\bar\mu)}{d\bar\mu}(\psi)}
F(\alpha_{g^{-1}}\psi).
\tag{11}
\]

This is a legitimate unitary representation of the full group. It is strongly continuous: as \(g\to e\), (7)–(8) bound its Radon–Nikodym derivative between two constants tending to one; bounded continuous functions converge in \(L^2\) under the continuous action; density extends this to all of \(L^2\).

The vector \(v=\sqrt{d\lambda/d\bar\mu}\) is fixed by the dilation subgroup \(A\subset P_0\). If \(u\) is an ordinary or opposite translation, choose \(a_n\in A\) such that \(a_nua_n^{-1}\to e\). Unitarity and \(U_{a_n}v=v\) give

\[
\|U_uv-v\|_2
=\|U_{a_nua_n^{-1}}v-v\|_2\longrightarrow0.
\tag{12}
\]

Ordinary and opposite translations generate the connected conformal group: their infinitesimal generators satisfy \([P_i,K_j]=2(\delta_{ij}D-M_{ij})\), so their Lie algebra includes translations, special conformal transformations, rotations, and dilations. Hence \(v\) is fixed by \(G\), which means \(\lambda\) is \(G\)-invariant. This is the elementary contraction proof of the fixed-vector part of the Mautner phenomenon; [Moore, Theorem 1.1, printed p. 156](https://msp.org/pjm/1980/86-1/pjm-v86-n1-p10-s.pdf) gives the general unitary-representation theorem. The full-group unitarity has been constructed before this argument is used.

If \(\theta\le\mu\) is any invariant finite measure, then \(\theta=\int_Kk_*\theta\,dk\le\bar\mu\). Thus \(\theta\le\lambda\), proving maximality.

For the stronger assertion (10), choose a Borel set \(B\) supporting \(\sigma\) with \(\bar\mu(B)=0\). Since \(\sigma\le\mu\),

\[
\int_K(k_*\sigma)(B)\,dk\le\bar\mu(B)=0.
\tag{13}
\]

Therefore \(\sigma\perp k_*\sigma\) for Haar-almost every \(k\). The subgroup \(K\cap P_0\simeq SO(3)\) has Haar measure zero in \(K\), so choose such a \(k\notin P_0\). There is one nontrivial \(P_0\)-double coset in \(G\). An elementary verification suffices: choose a fixed \(w\) exchanging \(N\) with the south pole; for \(gN\ne N\), a translation in \(P_0\) takes \(wN\) to \(gN\), and the remaining factor fixes \(N\). Thus

\[
G=P_0\sqcup P_0wP_0.
\tag{14}
\]

The \(P_0\)-invariance of \(\sigma\) transfers its singularity with the selected \(k_*\sigma\) to \(\sigma\perp g_*\sigma\) for every \(g\notin P_0\). Also \(\lambda\perp\sigma\), and invariance of \(\lambda\) gives \(\lambda\perp g_*\sigma\). Hence the only common component in \(\lambda+\sigma\) and \(\lambda+g_*\sigma\) is exactly \(\lambda\), proving (10).

Several consequences distinguish the scope of the result.

* \(\mu\ll\bar\mu\) forces \(\mu\) to be conformally invariant without an ergodicity hypothesis.
* One-sided absolute continuity \(g_*\mu\ll\mu\) for any single \(g\notin P_0\) also forces invariance, directly from (10).
* If \(\mu\) is ergodic for one nontrivial discrete dilation, then \(\lambda\) is either \(0\) or \(\mu\): the density of a dilation-invariant submeasure with respect to the ergodic probability is constant, and the mutually singular decomposition (9) leaves only these alternatives. Therefore

\[
\boxed{\quad \mu=\bar\mu\quad\text{or}\quad\mu\perp\bar\mu.\quad}
\tag{15}
\]

In the retained Ising class, dilation mixing and thus ergodicity follow from association and the Riesz covariance by [the predecessor's proof](../../critical-3d-ising-conformal-limit/work/kelvin-law-dichotomy.md#dilation-mixing-from-association). The original Kelvin equality-or-singularity result is recovered. Equations (9)–(10) additionally describe the nonergodic case and all transformations moving the pole, and (6) gives a canonical full-group reference measure.

## Conformally matched Gaussian observation

Let \(\Gamma\) be an independent centered Gaussian distribution with covariance \(Q\), and fix \(\varepsilon>0\). The kernel in (1) is positive definite, and its covariance operator is bounded on \(L^2(S^3)\), by its locally integrable singularity and the Schur bound. Its Gaussian harmonic expansion converges in \(H^{-3}\). The covariance is strictly positive on nonzero smooth tests: the stereographic transformation turns it into the Euclidean Riesz form, whose Fourier multiplier is a positive constant times \(|\xi|^{2\Delta-3}\); see [Neeb–Ólafsson, Lemma 2.13](https://arxiv.org/html/1206.2039v2#S2).

The spherical chordal identity

\[
|gu-gv|^2=\lambda_g(u)\lambda_g(v)|u-v|^2
\tag{16}
\]

and change of variables show that \(Q(T_gh,T_gk)=Q(h,k)\). Consequently the Gaussian law is \(G\)-invariant. Define

\[
\mu_\varepsilon=\operatorname{Law}(\Psi+\varepsilon\Gamma),\qquad
\bar\mu_\varepsilon=\int_Kk_*\mu_\varepsilon\,dk.
\tag{17}
\]

These are observation laws used to compare the original field. The target is still the original Ising field. Convolution commutes with the group action and

\[
\widehat\mu_\varepsilon(h)=\widehat\mu(h)e^{-\varepsilon^2Q(h,h)/2}.
\tag{18}
\]

The Gaussian factor never vanishes and is invariant under \(T_g\). Thus \(\mu_\varepsilon\) is conformally invariant if and only if \(\mu\) is. Non-Gaussianity also persists: if every finite source under \(\mu_\varepsilon\) were Gaussian, division in (18), together with its known covariance, would make \(\mu\) Gaussian.

For the Ising mixing hypothesis used in (15), \(\mu_\varepsilon\) is still dilation-mixing. The Gaussian factor is mixing because cross covariances of separated dilated compact probes tend to zero; Gaussian characteristic functionals then factorize, and cylinder density extends the statement to \(L^2\). The independent product of this mixing system and the original mixing field is mixing, and their sum is a factor. Therefore (15) applies to (17). A fixed positive noise level is enough; there is no limit \(\varepsilon\downarrow0\).

## Native finite-record affinity

Fix a real orthonormal harmonic basis, enumerated by increasing degree. Let \(Y_1,\ldots,Y_{d_L}\) be its initial complete set of degrees at most \(L\), where

\[
d_L=\sum_{\ell=0}^L(\ell+1)^2
=\frac{(L+1)(L+2)(2L+3)}6.
\tag{19}
\]

Let \(C_L=(Q(Y_i,Y_j))_{i,j}\), which is positive definite, and use the actual lattice vector

\[
X_{a,L}=C_L^{-1/2}(\Psi_a(Y_1),\ldots,\Psi_a(Y_{d_L}))^T.
\tag{20}
\]

The matrix \(C_L\) commutes with the orthogonal matrix \(O_L(k)\) describing the rotation of these complete harmonic blocks. Consequently the whitened rotated source vector is exactly \(O_L(k)X_{a,L}\) at every mesh. This is a rotation of test functions, not a rotation or change of lattice coupling.

With \(\xi_L\sim N(0,I_{d_L})\) independent, define positive smooth densities

\[
\begin{aligned}
p_{a,L}(z)&=\mathbb E\,\varphi_{\varepsilon^2I}(z-X_{a,L}),\\
q_{a,L}(z)&=\int_K\mathbb E\,\varphi_{\varepsilon^2I}
(z-O_L(k)X_{a,L})\,dk,\\
A_{a,L}&=\int_{\mathbb R^{d_L}}\sqrt{p_{a,L}(z)q_{a,L}(z)}\,dz.
\end{aligned}
\tag{21}
\]

Each expression uses the prescribed critical free state and a finite collection of the genuine sources (2). For fixed \(L\), the established field convergence gives convergence of the two signal laws. Gaussian convolution gives pointwise convergence of their densities; Scheffé's lemma gives convergence in \(L^1\), hence convergence of the affinities. Write the limit as \(A_L\).

The limiting records are exactly the whitened harmonic projections of \(\mu_\varepsilon\) and \(\bar\mu_\varepsilon\). Complete harmonic coordinates generate the Borel sigma algebra of \(H^{-3}\). Affinity on these increasing sigma algebras decreases to full-law affinity. For a direct proof, dominate the two full laws by their sum, condition their densities on the first harmonic blocks, use martingale convergence in \(L^1\), and apply \(|\sqrt a-\sqrt b|^2\le|a-b|\). Under the Ising mixing assumptions,

\[
\boxed{
\lim_{L\to\infty}\lim_{a\to0}A_{a,L}
=\operatorname{Aff}(\mu_\varepsilon,\bar\mu_\varepsilon)
=\begin{cases}
1,&\mu\text{ is conformally invariant},\\
0,&\mu\text{ is not conformally invariant}.
\end{cases}
}
\tag{22}
\]

In particular, any strictly positive lower bound on this double limit would prove the missing symmetry. Positivity at each fixed cutoff is automatic after Gaussian smoothing and is insufficient. The order of limits in (22) is fixed; a mesh-dependent choice of the test cutoff has not been justified.

A uniform finite relative-entropy bound is a sufficient, stronger condition, since \(\operatorname{Aff}(P,Q)\ge e^{-D(P\Vert Q)/2}\). The covariance supplies only a growing bound. Coupling the same whitened limiting vector \(X_L\), a Haar rotation, and the two Gaussian conditional observations gives

\[
D(p_L\Vert q_L),\ D(q_L\Vert p_L)
\le\frac{\mathbb E_{X,k}|X_L-O_L(k)X_L|^2}{2\varepsilon^2}
=\frac{d_L-1}{\varepsilon^2}.
\tag{23}
\]

Here \(\mathbb E X_LX_L^T=I\), and Haar averaging the harmonic representation projects onto its single constant mode. Thus the elementary bound is \(O(L^3)\), not uniform.

## One angular Fisher-information criterion

Use the rotation \(R_t\) and generator \(J\) from the spherical Ward note. Put \(O_L(R_t)=e^{tB_L}\), where \(B_L\) is skew-symmetric. The observed density after this rotation is exactly

\[
p_{a,L,t}(z)=p_{a,L}(e^{-tB_L}z).
\tag{24}
\]

Write \(Z_{a,L}=X_{a,L}+\varepsilon\xi_L\) and
\(m_{a,L}(z)=\mathbb E[X_{a,L}\mid Z_{a,L}=z]\). Differentiation of the Gaussian kernel gives the angular score

\[
\begin{aligned}
s_{a,L}(z)
&=\left.\partial_t\log p_{a,L,t}(z)\right|_{t=0}\\
&=\varepsilon^{-2}\mathbb E[(z-X_{a,L})\cdot B_LX_{a,L}\mid Z_{a,L}=z]\\
&=\varepsilon^{-2}z\cdot B_L
\left(m_{a,L}(z)-\frac{z}{1+\varepsilon^2}\right).
\end{aligned}
\tag{25}
\]

Skew symmetry gives \(x\cdot B_Lx=z\cdot B_Lz=0\), so the last subtraction is exact even at a finite mesh. It displays the cancellation for an isotropic Gaussian signal. It also vanishes for any rotation-invariant non-Gaussian signal; the criterion does not require a fourth amplitude to vanish.

Define

\[
I_{a,L}=\mathbb E\,s_{a,L}(Z_{a,L})^2.
\tag{26}
\]

**Native sufficient condition.** Under the limiting and full-law similarity hypotheses, it is sufficient that, for some fixed \(\varepsilon>0\),

\[
\boxed{\qquad \sup_{L\ge0}\limsup_{a\to0}I_{a,L}<\infty.\qquad}
\tag{27}
\]

This implication does not require dilation ergodicity or the association hypothesis.

Indeed the \(L^2(dz)\) norm of the derivative of \(\sqrt{p_{a,L,t}}\) is \(\sqrt{I_{a,L}}/2\), independent of \(t\), because (24) is an orthogonal change of coordinates. Integration in \(t\) gives

\[
\operatorname{Aff}(p_{a,L},p_{a,L,t})
\ge1-\frac{t^2I_{a,L}}8.
\tag{28}
\]

First pass \(a\to0\) at fixed \(L\), using the Gaussian-convolution argument above; then pass through the increasing harmonic projections. If the supremum in (27) is \(C\),

\[
\operatorname{Aff}(\mu_\varepsilon,(R_t)_*\mu_\varepsilon)
\ge1-Ct^2/8.
\tag{29}
\]

Apply the invariant-component theorem to the \(P_0\)-invariant law \(\mu_\varepsilon\). For every sufficiently small nonzero \(t\), \(R_t\notin P_0\), so the left side of (29) is the same constant: the mass of its maximal invariant submeasure. Letting \(t\to0\) forces that mass to be one. Thus \(\mu_\varepsilon\), and by (18) the original \(\mu\), is conformally invariant.

This proof uses one generator because (10) already treats every nonparabolic transform. It does not replace Haar averaging in (6) by averaging over a circle of rotations.

The angular score is directly connected to the existing signed Ward response. With Fourier convention \(\widehat p(\xi)=\int e^{i\xi\cdot z}p(z)\,dz\),

\[
\widehat{\dot p}_{a,L}(\xi)
=i e^{-\varepsilon^2|\xi|^2/2}
\mathbb E\left[(\xi\cdot B_LX_{a,L})e^{i\xi\cdot X_{a,L}}\right].
\tag{30}
\]

For \(h_{L,\xi}=\sum_j(C_L^{-1/2}\xi)_jY_j\), the two variables inside this expectation are precisely \(\Psi_a(Jh_{L,\xi})\) and \(\Psi_a(h_{L,\xi})\). Thus [the rooted-current response](spherical-response.md#exact-rooted-current-response) is the Fourier numerator of the score condition. Equation (27) asks for a uniform, integrated control of these signed responses as the harmonic cutoff grows. It is not a new assumption that an unrelated auxiliary model is conformal.

The elementary score estimate is too large. Conditional Jensen and the independent Gaussian noise give

\[
I_{a,L}\le\varepsilon^{-2}\mathbb E|B_LX_{a,L}|^2.
\tag{31}
\]

At a fixed cutoff the limiting covariance is identity, so

\[
\limsup_{a\to0} I_{a,L}
\le\frac{\operatorname{tr}(B_L^TB_L)}{\varepsilon^2}
=\frac1{6\varepsilon^2}\sum_{\ell=0}^L
\ell(\ell+2)(\ell+1)^2
=O(L^5/\varepsilon^2).
\tag{32}
\]

For the middle identity, the sum of the squares of the six coordinate-plane rotation generators is the sphere Laplacian, whose degree-\(\ell\) eigenvalue is \(-\ell(\ell+2)\); symmetry makes the six traces equal. All finite records have finite information. The missing estimate is uniformity as the number of modes tends to infinity, and the covariance does not supply it.

The assumed moment convergence makes the alternative sharp. At each fixed cutoff, \(I_{a,L}\to I_L\), the angular information of the limiting noisy record. To justify this additional passage, the density and its angular derivative converge uniformly on compact sets by the Gaussian-kernel formulas, and the limiting density is strictly positive there. For the tail, conditional Jensen gives

\[
\int_{|z|>R}s_{a,L}(z)^2p_{a,L}(z)\,dz
\le \mathbb E\left[
\varepsilon^{-2}(\xi_L\cdot B_LX_{a,L})^2
\mathbf1_{\{|X_{a,L}+\varepsilon\xi_L|>R\}}\right].
\tag{33}
\]

The fixed-cutoff fourth-moment bound and Gaussian moments make this uniformly small as \(R\to\infty\), by Cauchy–Schwarz and the second-moment tail bound. The score of a smaller complete harmonic record is the conditional expectation of the score of a larger one, so \(I_L\) is nondecreasing in \(L\). Equations (27)–(29) therefore give the exact information alternative

\[
\boxed{
\begin{aligned}
&I_L=0\text{ for every }L,&&\text{if }\mu\text{ is conformally invariant},\\
&I_L\longrightarrow\infty,&&\text{otherwise}.
\end{aligned}}
\tag{34}
\]

This statement again does not use ergodicity. It describes the missing uniform estimate; it does not prove the first alternative for the Ising field.

## Scope of the representation argument

The Riesz covariance gives a conformal unitary action on the closure of the *linear* field observables. It does not give the corresponding representation on \(L^2(\mu)\): inner products of quadratic and higher observables involve higher Schwinger functions. Replacing that space by the Gaussian Fock construction would change the law. Planar Osterwalder–Schrader positivity likewise does not provide the nonsingular conformal action or the spherical polynomial identities. The legitimate full-group representation here is (11), on the averaged law, and moving the original law into that representation requires the additional overlap information.

No counterexample satisfying all the retained Ising, OS, and full-law similarity hypotheses has been constructed here. Hence this note does not prove that those hypotheses are insufficient to imply conformal invariance. It identifies the exact measure-theoretic obstruction to this particular rigidity route and supplies native sufficient criteria (22) and (27). The actual missing work is an overlap or angular-information estimate for the unchanged critical lattice sources. Unlike absolute suppression of the universal positive fourth envelope, these criteria allow a nonzero interacting fourth cumulant.
