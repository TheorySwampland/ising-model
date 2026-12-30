# Non-author review: the actual bond Gram residual and its necessary approximation window

2026-10-07, Ising 3.3.3. The root investigator is the reviewer, not the author of the frozen GR candidate. The complete 364-line candidate was read, and GR1–GR26 were independently reconstructed below. No mathematical correction was required. Adoption is approved within the actual-model and conditional-implication scopes stated here. In particular, the result neither supplies a positive Schur mass nor disproves the ES finite-source approximation premise.

## 1. Exact object and scope of reading

The frozen author object was:

- Scratch path: audit-native/post-green-probe/actual-bond-gram-residual.md.
- Bytes: **22,445**; lines: **364**.
- SHA-256: **c975559f7830f3a968953cb9d65d4311c73ca84284964b65c9738f70fcf88086**.
- Git blob: **f533bea290cec85c8cbdecc41d42562e21f34a0a**.

The published successor is [actual-bond-gram-residual.md](actual-bond-gram-residual.md). Adoption replaces the scratch-status introduction and closing review request with this review's disposition, and points the dependency-metadata sentence to the table below. GR1–GR26 and their proofs are otherwise unchanged. The root owns these integration edits; they are not attributed to the original candidate.

The following three actual source objects were already fully reviewed in the preceding ES/GP/SQ work. For the present review the root reread ES1–ES27, GP1–GP20, SQ5–SQ15, the full GR dependency manifest, and every later GR invocation of those inputs. The source files' local bytes were checked against the pinned Git blob identities. This review does not claim to have newly reopened every primary-paper argument, the entire historical HQ/DF chain, or every unrelated result in the three papers.

### Fixed dependency metadata

All three files in this table belong to this unit and are pinned at [c3f887a7934a827d2c85c051f08d11357a605a7a](https://github.com/TheorySwampland/ising-model/commit/c3f887a7934a827d2c85c051f08d11357a605a7a).

| Work file | Bytes / lines | Git blob | SHA-256 |
|---|---|---|---|
| [even-sector-spectral-certificate.md](even-sector-spectral-certificate.md) | 25,034 / 373 | ca8a8764cc94f48bd1d0d29e3d53e33605649809 | 13ae41d78d11e429c68b8a4a1bb11e2d1d2be0707913f061a78132191c2f7d15 |
| [green-source-budget.md](green-source-budget.md) | 18,956 / 309 | 28d98ffdbae0e5bd92e02c5e2148ced24a48e045 | 6a7296f9f1b66d2b17c7059f30426a2592c3b2f70584920ef9ef233fdd236d1e |
| [square-root-plane-contacts.md](square-root-plane-contacts.md) | 12,087 / 245 | 77a199ed444beac95363118679e9e1748b455c94 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 |

These sources retain the attribution of the original complete-cylinder OS construction, HQ, DF, actual point-covariance bounds, MMS comparison, and selected-radius bubble argument. GR is a new deduction from those actual inputs, not an independent proof of them.

## 2. The three vectors really belong to one actual native space

The state is the prescribed zero-field nearest-neighbor critical free state on \(\mathbb Z^3\). The positive half algebra contains every finite cylinder with all primitive endpoints at normal times at least one. Site reflection, the null quotient, and completion are the same objects as ES1–ES2. In that one Hilbert space the positive normal transfer \(0\le T\le I\) commutes with both tangential unitaries. No transfer from a second native normal is combined with this calculus.

At the anchor \(o=(1,0,0)\), the normal forward bond \(b_0\) uses times one and two. It does not touch the reflection plane. All \(b_i\) are centered actual spin products. With the same translation convention as ES,
\[
k_i=\frac{1+U_{-e_i}}2b_i,\qquad q=k_1-k_2,\qquad s=k_1+k_2.
\]
Thus the proposed companions \(s,b_0\) are actual even spin-flip vectors. In particular \(s\) is centered, which avoids inadvertently introducing the constant vector into the Gram regression. The seed \(q\) agrees with ES/GP, including its anchor and factor \(1/2\).

Write \(u=1-\lambda\), \(w=4\sin^2(p_1/2)+4\sin^2(p_2/2)\), \(\rho^2=u^2+w\), and let the already constructed Poisson multiplier be \(\alpha=e^{-\omega}\), \(\cosh\omega=1+w/2\). Here \(\alpha\) is a spectral function, unrelated to the sparse-observation strength used in SL/SM/WN.

The exact identity \(w=(1-\alpha)^2/\alpha\) and the torus bound \(\alpha\ge5-\sqrt{24}>0\) give, with \(v=1-\alpha\),
\[
\eta=1-\lambda\alpha=u+\lambda v=v+u(1-v)\ge\max(u,v).
\]
Since \(\eta\le u+v\) and \(v^2=\alpha w\le w\),
\[
\eta^2\le2(u^2+w),\qquad
u^2+w\le(1+\alpha_0^{-1})\eta^2.
\]
This verifies GR3–GR4 globally, not only in a continuum approximation. The coordinate \(\lambda=0\) is harmless and remains included.

ES9, ES14 and GP17 already construct
\[
a_J=\rho^{-2}q,\quad a_N=u^{-2}q,\quad a_P=\eta^{-2}q
\]
in the actual OS completion. The normal estimate removes the entire \(u=0\) slice from the \(q\) measure; the joint estimate removes the joint zero atom. The undefined scalar ratios there can therefore be assigned arbitrary values without changing the vectors. Elsewhere
\[
a_P=(\rho^2/\eta^2)a_J,\qquad
a_J=(u^2/\rho^2)a_N,\qquad
a_P=(u^2/\eta^2)a_N
\]
have the claimed bounded multipliers. The first is bounded below; the latter two need not have bounded inverses. This verifies the distinction between the stronger normal target and the two comparable joint targets. Bounded spectral operations have not been asserted to preserve a finite source or its coefficient cost.

## 3. Positive matrix measure and singular Schur complements

For the vector list \(q,s,b_0\), the common joint projection-valued measure gives a positive finite \(3\times3\) matrix measure. Its trace \(\tau\) dominates every entry. If \(\tau=0\), all three vectors vanish and the stated inequalities hold trivially. Otherwise its density is positive semidefinite almost everywhere:
\[
\begin{pmatrix}d&c^*\\ c&D\end{pmatrix}.
\]
For \(z\in\ker D\), evaluating the quadratic form at an arbitrary scalar and the vector \(tz\) forces \(z^*c=0\). In finite dimension this is \(c\in\operatorname{Ran}D\). Minimization on that range gives
\[
0\le c^*D^\dagger c\le d.
\]
The measurable inverse \(D^\dagger\) is legitimate even when the smallest positive eigenvalue tends to zero: on a scalar eigenvalue \(x\ge0\), \(x/(x+\varepsilon)^2\) converges to \(1/x\) for \(x>0\) and to zero at \(x=0\). No bounded inverse is needed.

Completing the square directly yields
\[
d|a|^2+2\operatorname{Re}(b^*ca)+b^*Db
=(d-c^*D^\dagger c)|a|^2+
(b+D^\dagger ca)^*D(b+D^\dagger ca).
\]
The products are correctly oriented for an inner product linear in its second argument. This establishes GR10 without assuming strict positivity of \(D\).

Consequently \(d\mu_*=(d-c^*D^\dagger c)\,d\tau\) is a finite positive measure with \(0\le\mu_*\le\mu_q\). Changing the dominating measure multiplies the entire density matrix by a common nonnegative scalar; the Schur expression scales by that same scalar. It therefore defines the same measure. The companion pair \(s,b_0\), in contrast, is part of the definition and cannot be changed without changing \(\mu_*\).

For bounded spectral coefficients, integration proves
\[
\|f_0q+f_1s+f_2b_0\|_\theta^2
\ge\int |f_0|^2\,d\mu_*.
\]
For the inverse multipliers, first restrict away from the zero set; the established primitive norm convergence passes the left side, and positivity/Fatou passes the right. This also justifies restriction to a momentum subbox below. No minimizing spectral coefficient is claimed to be a finite physical source.

The name “residual” must retain this meaning. Arbitrary measurable spectral regression against \(s,b_0\) is a larger class than the finite-source class of ES25. Even a vanishing \(\mu_*\) would not prove existence, support control, or an \(\ell^1\) budget for actual approximants.

## 4. Collected physical coefficients give the correct local bound

Every finite source of centered nearest-neighbor bonds in the positive algebra may be written as a sum of positively oriented physical bonds based at times \(1+n\), \(n\ge0\). After identical physical edges have been collected, the three coefficient polynomials are
\[
g_i(\lambda,p)=\sum_{n\ge0,z}\gamma_i(n,z)\lambda^n e^{ipz},
\qquad\sum_{i,n,z}|\gamma_i(n,z)|=\mathsf B(b).
\]
All normal powers are nonnegative. It follows on the entire spectral domain that \(|g_i|\le\sum_{n,z}|\gamma_i(n,z)|\). An inverse normal translation would invalidate this simple bound and is excluded by the stated source support.

The symmetric-edge factors are \(\zeta_i=(1+e^{-ip_i})/2\). On \(\Omega=\{|p_1|,|p_2|\le\pi/2\}\), their moduli are at least \(1/\sqrt2\). Solving the two tangential equations therefore gives
\[
H=\tfrac12(g_1/\zeta_1-g_2/\zeta_2),\quad
J=\tfrac12(g_1/\zeta_1+g_2/\zeta_2),\quad K=g_0,
\]
and \(b=Hq+Js+Kb_0\) after the joint projection onto \(\Omega\). In fact \(|H|\le\mathsf B(b)/\sqrt2\); the weaker stated bound \(2\mathsf B(b)\) is sufficient.

This argument is unaffected by cancellations in an uncollected symmetric profile, because it starts from the actual collected oriented-edge coefficients. There is no division by \(\zeta_i\) at the opposite side of the torus, where it vanishes, and no claim that \(H,J,K\) obtained by this division are polynomial physical filters.

## 5. Independent reconstruction of the window and its powers

For \(X=P,J\), let \(h_P=\eta\), \(h_J=\rho\), and
\[
\Phi_X(t)=\int_{0<h_X\le t}h_X^{-4}\,d\mu_*.
\]
Because \(\mu_*\le\mu_q\), the existing fifth-power joint estimate and the integration-by-parts argument in ES9 give \(\Phi_X(t)\le Ct\). This is finite and remains only an upper bound.

If \(\rho\le1/8\), then \(w\le1/64\), so the momenta lie in \(\Omega\). If \(\eta\le1/8\), then \(\alpha\ge1-\eta\) and \(w=(1-\alpha)^2/\alpha\) give the same conclusion. Thus a fixed sufficiently small spectral window is contained in the domain where the physical coefficient decomposition is valid.

Set \(t_B=\min(t_0,[8(1+\mathsf B(b))]^{-1/2})\). On the window \(0<h_X\le t_B\), the target coefficient \(h_X^{-2}\) is at least \(8(1+\mathsf B(b))\), whereas \(|H|\le2\mathsf B(b)\). Hence
\[
|h_X^{-2}-H|\ge\tfrac12h_X^{-2}.
\]
Apply the completed-square inequality to the projected error and discard the other nonnegative contribution. This proves the actual lower inequality
\[
\|a_X-b\|_\theta^2\ge\tfrac14\Phi_X(t_B).
\]
For \(a_N\), use the same \(\eta\) window and \(u\le\eta\); its target coefficient is the larger \(u^{-2}\). The resulting integrand is \(u^{-4}\), which in turn dominates \(\eta^{-4}\). This verifies GR17–GR18 with the normal and joint variables kept separate.

Now suppose the unproved approximation premise holds on some radii:
\[
\|a_X-b_R\|_\theta\le C_{\rm err}/R,\qquad
\mathsf B(b_R)\le C_{\rm B}R^2/\chi_R.
\]
The original-model infrared estimate gives \(\chi_R\le C_{\rm IR}R^2\). A fixed small
\(\varepsilon_R=c_0\sqrt{\chi_R}/R\)
then satisfies \(\varepsilon_R\le t_0\) and \(\varepsilon_R^{-2}\ge8\mathsf B(b_R)\). The same coefficient argument works directly at this window; no comparison with \(1+\mathsf B(b_R)\), and no comparison of susceptibilities at unrelated radii, is needed. It gives
\[
\Phi_P(\varepsilon_R)\le4C_{\rm err}^2R^{-2}
\quad(X=P\text{ or }N),\qquad
\Phi_J(\varepsilon_R)\le4C_{\rm err}^2R^{-2}
\quad(X=J).
\]
Multiplying by the maximum \(h_X^4\) on the window gives
\[
\mu_*\{h_X\le\varepsilon_R\}\le
C\varepsilon_R^4R^{-2}=C\chi_R^2R^{-6}.
\]
The zero point has no mass. These are GR20–GR22.

The SQ consequence used here is exact: SQ11–SQ12 give \(h_j\ge c(R_j+1)^{-3/2}\), while SQ14 gives \(\chi_{R_j}\ge c(R_j+1)^3h_j\). Thus \(\chi_{R_j}\ge cR_j^{3/2}\), and \(\varepsilon_{R_j}\ge c'R_j^{-1/4}\). At \(r_j=dR_j^{-1/4}\) with a fixed sufficiently small \(d\), monotonicity gives
\[
\Phi_X(r_j)\le CR_j^{-2}=C' r_j^8,\qquad
\mu_*\{h_X\le r_j\}\le r_j^4\Phi_X(r_j)\le C'r_j^{12}.
\]
The powers eight and twelve are therefore correct. SQ supplies unbounded selected radii, with no bound on their consecutive ratios. An all-small-\(r\) conclusion is not licensed. Moreover these are implications of the approximation premise, not estimates established for the actual residual.

For a source made only of finite translates of \(q\), the error is a scalar integral against \(\mu_q\). Its collected edge polynomials are \(\zeta_1H,-\zeta_2H\), so the same local coefficient estimate applies. The necessary conclusions then use the whole \(\mu_q\). They are considerably stronger than the second-power primitive or sixth-power seed target, but no lower bound contradicting them has been proved here.

## 6. Exact tangential symmetry and what it excludes

Exchange of the two tangential lattice axes preserves the critical free state, the reflection form and its null space. It induces a unitary involution \(\mathscr R\) with
\[
\mathscr Rq=-q,\qquad \mathscr Rs=s,\qquad
\mathscr Rb_0=b_0.
\]
It commutes with the normal transfer and exchanges the tangential translations. The three inverse multipliers are invariant under this exchange; all three target primitives are therefore in its negative eigenspace.

A swap-invariant scalar filter applied to \(s\) or \(b_0\) is in the positive eigenspace. This includes normal-only filters and the isotropic Poisson filters when their limits exist. Positive and negative eigenspaces are orthogonal. For a negative-sector candidate \(b_-\), adding such a source \(b_+\) gives exactly
\[
\|a_X-b_--b_+\|_\theta^2
=\|a_X-b_-\|_\theta^2+\|b_+\|_\theta^2.
\]
Thus this particular added family cannot improve the approximation. The word “cannot” is justified by an identity in the actual state; it is not based on an auxiliary Gaussian counterexample.

For any finite physical candidate, \((I-\mathscr R)b/2\) decreases its error and does not increase its collected coefficient mass, since the symmetry merely permutes edges. In its local decomposition the \(q\) coefficient is symmetric and the \(s,b_0\) coefficients are antisymmetric. Hence useful companion-channel filters must be anisotropic. Nothing in the identity bounds their support or their coefficients.

The same symmetry makes the cross spectral measures antisymmetric under \(p_1\leftrightarrow p_2\), so their restrictions to the pointwise fixed set \(p_1=p_2\) vanish. This does not force the corresponding densities to vanish in a neighborhood. In fact the inherited separated \(Q\)-\(Q\) bound gives \(|\langle q,U_zq\rangle_\theta|\le C(1+|z|)^{-5}\). Absolute summability on the two-dimensional lattice implies that the tangential marginal of \(\mu_q\) has a continuous Fourier density. The diagonal line has zero marginal mass, and thus zero joint \(\mu_q\) and \(\mu_*\) mass. The exact fixed-locus symmetry cannot by itself provide any mass power or positive residual neighborhood bound.

Spin-flip parity has a different role: all three channels in this Gram problem are even. The odd magnetic orthogonality already proved in ES does not distinguish them.

## 7. Susceptibility sizes and the missing relative alignment

GR26 follows from the actual point estimates with normal separation comparable to \(R\):
\[
\|T^Rq\|_\theta^2\le CR^{-5},\qquad
\|T^Rb_i\|_\theta^2\le C\chi_R^2R^{-6},\qquad
|\langle T^Rq,T^Rb_i\rangle_\theta|
\le C\chi_RR^{-11/2}.
\]
The normal bond's two endpoints and all tangential fixed stencils remain separated after reflection. The mixed exponent and susceptibility factor equal the product of the two norm bounds. They give no relative Schur estimate.

To check the logical boundary, for given positive diagonal entries \(A,B\), the positive matrices with off-diagonal entry \(\theta\sqrt{AB}\), \(0\le\theta\le1\), all obey the same diagonal and Cauchy–Schwarz bounds, while the first Schur residual is \(A(1-\theta^2)\). This algebraic example is sufficient to reject an inference from those size estimates alone. It is not a construction of an alternative Ising state.

The unresolved task is quantitative and actual: control the companion-channel alignment with \(q\), and then realize the needed regression with finite positive-half bond coefficients of the specified mass. Vanishing of the abstract residual alone would solve neither its support nor its coefficient problem.

## 8. Disposition and exact remaining obligations

**PASS for GR1–GR26 in the stated scopes.** The useful new results are the actual Gram necessary bounds GR17–GR23, the same-seed specialization, and the exact symmetry exclusion GR25. The primitive comparisons and Schur construction make their meaning precise.

No numerical or finite-model checker was needed or run in this review: all new assertions are exact functional-calculus, positive-matrix, coefficient and symmetry deductions. Such a checker would not supply the missing infinite-volume lower mass or approximation rate.

The following remain unproved:

- \(\mu_*\ne0\), any quantitative positive lower mass, or any relative lower bound against \(\mu_q\);
- the approximation premise ES25/ES30, for normal or joint targets, or its negation in the actual critical model;
- a sixth-power upper bound on the full joint seed measure, a bounded raw positive-gap reflection norm, or a nonzero continuum stress response;
- the original fixed-power full-mesh field law, actual fourth amplitude, hidden boundary sufficiency, and full SCT covariance.

GP's deterministic Dirichlet majorant obstruction and GR's actual Gram necessary inequality have different scopes. The former cannot be reversed into an actual error lower bound. The latter has an unknown nonnegative right side and cannot be reported as a proved failure of the general source scheme. Both remain useful for directing the next actual-model estimate.
