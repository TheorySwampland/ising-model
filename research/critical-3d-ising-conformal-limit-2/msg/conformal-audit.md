# Conformal formulation and axial reduction audit

Written 2026-10-06. This is an independent mathematical audit of the exact formulation in [the problem](../input/problem.md), followed by a check useful for the normalization route. It is not a proof or a strict negation of the complete target. The existing formulation, exponent, and contact results are not presented as new discoveries.

## Formulation finding

No exact inconsistency was found in the requested finite Möbius domains, Schwartz moments, Osterwalder–Schrader axioms, clustering, or the fixed critical free state.

* The covariance identity for inversion is compatible with the specified positive conformal factor: for \(I(x)=x/|x|^2\), \(|I(x)-I(y)|=|x-y|/(|x||y|)\) and \(\Omega_I(x)=|x|^{-2}\). Its excluded pole is exactly outside the problem's permitted domain.
* Full convergence with a fixed pure power implies exact dilation covariance, by the identity \(\Phi_a(f(\cdot/\lambda))=\lambda^{3-\Delta}\Phi_{a/\lambda}(f)\). This statement would not follow for an arbitrary isolated subsequence.
* Translation invariance and dilation covariance exclude a covariance contact distribution when the separated covariance is \(|x-y|^{-2\Delta}\), since the latter is locally integrable and every distribution supported at one difference point is a finite sum of Dirac derivatives, with homogeneous degrees \(-3-k\), unequal to \(-2\Delta\).
* Excluding higher partial-diagonal terms requires an additional argument; it does not follow from the preceding one-point-support argument alone. With the full covariance identified, positive Ising correlation measures and pairing domination supply the required exclusion, as proved in the inherited [correlation-measure note](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/correlation-measure.md).
* The existing bubble argument restricts any successful target exponent to \(1/2<\Delta\le3/4\). It does not exclude the endpoint \(3/4\), and it does not strictly negate the existential target. This is already established in the inherited [exponent obstruction](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/exponent-obstruction.md).

The audit supplies no reason to weaken the Möbius statement to similarities, change the Gibbs-state prescription, omit moment quantifiers, or declare non-Gaussianity from continuum covariance alone. The existing [angular Ward note](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/angular-conformal-ward.md) already gives the exact unresolved four-point vertex equations; no additional inequality forcing them was found here. These old-unit links specify pinned provenance; this audit does not independently certify their current-worktree hashes.

## Axial amplitude without a pointwise-limit assumption

Let \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}\), \(q(n)=G(ne_1)\), and \(p=2\Delta\). Assume only that the pure-power covariances satisfy, for all real compact smooth tests,

\[
c^2 N^{-(6-p)}\sum_{x,y\in\mathbb Z^3}G(y-x)f(x/N)g(y/N)
\longrightarrow
A\iint f(u)g(v)|u-v|^{-p}\,du\,dv.
\tag{1}
\]

Here \(A>0\); the target has \(A=1\). Then

\[
\boxed{q(N)\sim (A/c^2)N^{-p}.}
\tag{2}
\]

The proof needs only the MMS comparison

\[
q(|z|_1)\le G(z)\le q(|z|_\infty),\qquad q(n+1)\le q(n).
\tag{3}
\]

These apply to the exact free state; see footnote 1 of [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).

Fix \(0<\epsilon<1/16\), choose a nonnegative smooth unit-mass \(f_\epsilon\) supported in the \(\ell^\infty\) ball of radius \(\epsilon\) about zero, and set

\[
g_\epsilon^-(v)=f_\epsilon(v-(1-8\epsilon)e_1),\qquad
g_\epsilon^+(v)=f_\epsilon(v-(1+4\epsilon)e_1).
\tag{4}
\]

For every pair of lattice points weighted by \(f_\epsilon(x/N)g_\epsilon^-(y/N)\), one has

\[
|(y-x)/N|_1\le1-2\epsilon<1,
\]

so (3) gives \(G(y-x)\ge q(N)\). For the plus choice, the first displacement coordinate is at least \(1+2\epsilon\), so \(G(y-x)\le q(N)\). Therefore the minus covariance in (1) bounds \(c^2N^p q(N)\) from above, up to the factor

\[
\left[N^{-3}\sum_x f_\epsilon(x/N)\right]
\left[N^{-3}\sum_y g_\epsilon^\pm(y/N)\right]\longrightarrow1,
\]

and the plus covariance bounds it from below. Take \(N\to\infty\). Finally take \(\epsilon\downarrow0\); both limiting Riesz integrals approach \(A\), because all displacements converge uniformly to \(e_1\). This proves (2).

This check avoids an unnecessary appeal to the more substantial locally uniform lattice-hierarchy theorem. It does not prove (1), and it does not show that an axial asymptotic alone implies isotropy without additional lattice reflection information.

## Transfer-spectrum constant

Suppose the axial sequence has the following transfer representation with a finite positive measure \(\nu\):

\[
q(n)=\int_{[0,1]}\lambda^n\,d\nu(\lambda),\qquad n\ge1.
\tag{5}
\]

Push the restriction of \(\nu\) to \((0,1]\) forward by \(s=-\log\lambda\), obtaining \(\mu\) on \([0,\infty)\). An atom at \(\lambda=0\), if present, contributes zero to every \(q(n)\) with \(n\ge1\); it should not be silently identified with finite energy. Define \(Q(t)=\int e^{-ts}\,d\mu(s)\) for \(t>0\). Monotonicity sandwiches real \(t\) between its integer neighbors, so \(q(n)\sim Bn^{-p}\) is equivalent to \(Q(t)\sim Bt^{-p}\), for \(p>0\).

The correct cumulative low-energy equivalent is

\[
\boxed{
q(n)\sim Bn^{-p}
\quad\Longleftrightarrow\quad
\mu([0,s])\sim\frac{B}{\Gamma(p+1)}s^p
\quad(s\downarrow0).
}
\tag{6}
\]

The constant is checked directly: the model density \(B s^{p-1}/\Gamma(p)\) has Laplace transform \(Bt^{-p}\) and cumulative mass \(Bs^p/\Gamma(p+1)\).

For completeness, the nontrivial converse can be justified without assuming a spectral density. Put \(\mu_s(E)=s^{-p}\mu(sE)\). Its Laplace transform at \(r>0\) is \(s^{-p}Q(r/s)\to Br^{-p}\). On each bounded interval, \(\mu_s([0,R])\le e^R s^{-p}Q(1/s)\), so these measures are vaguely precompact. Their Laplace tails are uniform, since

\[
\int_R^\infty e^{-ru}\,d\mu_s(u)
\le e^{-rR/2}s^{-p}Q(r/(2s)).
\]

Every vague limit therefore has Laplace transform \(Br^{-p}\), hence equals \(Bu^{p-1}du/\Gamma(p)\) by uniqueness. Its boundary mass at \(u=1\) is zero, yielding (6). The other direction follows by Stieltjes integration by parts and dominated convergence; the finite total mass controls the large-energy tail.

This verifies the normalization constant and the possible zero-transfer-eigenvalue issue in the proposed reduction. No small-energy asymptotic has been proved for the actual model by this audit.

## Review of the axial spectral route

The new [axial spectral route](scale-conformal.md) was read in full. Its mathematical deductions pass this independent review, conditional on the explicitly imported additive-gradient and radiality results. The stated hypotheses of the inherited radiality theorem were inspected and matched to the constructed covariance; its complete complex-analysis proof was not rechecked or newly certified.

The checked scope was:

* Regular variation to the two-sided Potter envelope, including the finite lattice indices and the diagonal atom; local equicontinuity away from zero; absence of covariance contact; passage of cubic symmetry and the required mirror reflection positivities; radial identification of every covariance subsequential limit; the uniform angular asymptotic; and the full real-mesh Schwartz covariance passage.
* The cube susceptibility constant \(I_p\), positivity of the transfer measure, the possible zero-transfer atom, both implications of the cumulative spectral threshold equivalence, and the remainder estimate's Gamma factor and scope.
* Both unconditional bounds on \(M(s)\), including the strict condition \(K>2\) in the logarithmic cutoff; equivalence of the spatial, axial, and spectral bubble divergences; and the exact power and constant in the Duminil-Copin–Panis slack computation.

A further independent reader checked the spectral portion and the primary-source specialization of Duminil-Copin–Panis Theorem 1.3. That reader found no mathematical error. This additional check did not inspect the inherited radiality proof.

The phrase describing the kernel after equation (20) was clarified to mean bounded on \(\{s+t\ge\delta\}\), rather than bounded below away from zero. The Schwartz passage was expanded using the explicit discrete displacement convolution. The cube susceptibility \(\chi_N\) is now explicitly defined, and equation (13) uses \(q_N=q(\lfloor N\rfloor)\) consistently with real \(N\). These clarifications have been inspected and are correct; no requested correction remains outstanding.

This verdict certifies the stated conditional covariance equivalence and the native spectral constraints. It does not certify existence of the axial asymptotic, pure-power normalization, full-law uniqueness, non-Gaussianity, or higher conformal covariance.
