# Auxiliary-field metric response

Status: exact finite-graph identities, derived 2026-10-07. These identities preserve the original Ising model. They neither construct a continuum stress tensor nor prove a Ward remainder estimate. The independent review and reproducible matrix check are recorded separately.

## Purpose

The exact auxiliary representation in [auxiliary-field.md](auxiliary-field.md) makes smooth field variations legitimate without assuming universality between Ising and a different scalar model. This note checks a further requirement: derivatives with respect to the original bond couplings, including their second-order contact terms, must agree before and after introducing the auxiliary field. The resulting formulas also show why the auxiliary field cannot remove the microscopic variance merely by rewriting the model.

## Finite graph and convention

Let \(G=(V,E)\) be a finite subgraph of \(\mathbb Z^3\), \(N=|V|\), and

\[
 \mu_J(\sigma)=Z_J^{-1}\exp\!\left(\sum_{e=\{x,y\}}J_e\sigma_x\sigma_y\right).
\]

Let \(B(J)\) be symmetric with diagonal \(b>0\), entries \(B_{xy}=J_{\{x,y\}}\) on edges, and zero other off-diagonal entries. Choose fixed \(b>\max_x\sum_{y\sim x}|J_{xy}|\) on a neighborhood of the reference couplings; then \(B>0\). Set \(C=B^{-1}\). The auxiliary marginal has density

\[
 p_J(\phi)=\frac{e^{-bN/2}}{Z_J(2\pi)^{N/2}\sqrt{\det B}}
 \exp\!\left(-\tfrac12\phi^TC\phi\right)\prod_x2\cosh\phi_x.
 \tag{1}
\]

The joint construction is

\[
 \sigma\sim\mu_J,\qquad \phi=B\sigma+\zeta,\qquad
 \zeta\sim N(0,B)\ \text{independent of }\sigma.
 \tag{2}
\]

In particular,

\[
 \psi:=C\phi=\sigma+\eta,\qquad \eta\sim N(0,C)\ \text{independent of }\sigma.
 \tag{3}
\]

All differentiations below hold \(\phi\), not \(\psi\) or \(\eta\), fixed. This matters because \(C\) varies with the coupling.

## First derivative

For a smooth multiparameter coupling family, use \(h,k\) to label parameter directions and write \(B_h=\partial_hB\), \(B_{hk}=\partial_h\partial_kB\). Define the spin insertions

\[
 S_h=\tfrac12\sigma^TB_h\sigma=\sum_e (\partial_hJ_e)\sigma_x\sigma_y,
 \qquad S_{hk}=\tfrac12\sigma^TB_{hk}\sigma.
 \tag{4}
\]

The diagonal is fixed, so (4) has no diagonal constant. The derivative of the unnormalized logarithm in (1), including the Gaussian determinant, is

\[
 Q_h(\phi)=\tfrac12\bigl(\psi^TB_h\psi-\operatorname{tr}(CB_h)\bigr).
 \tag{5}
\]

Gaussian conditional expectation immediately gives

\[
 \mathbb E[Q_h\mid\sigma]=S_h,
 \qquad \mathbb E Q_h=\mathbb E S_h.
 \tag{6}
\]

For an arbitrary spin observable \(F\), let

\[
 \bar F(\phi)=\mathbb E[F(\sigma)\mid\phi].
 \tag{7}
\]

Conditional on \(\phi\), the spins are independent with means \(\tanh\phi_x\). Thus \(\bar F\) is independent of \(J\) when \(F\) is. For example, for a reduced monomial on distinct vertices, \(\bar F=\prod_{x\in A}\tanh\phi_x\); repeated spins must first be reduced using \(\sigma_x^2=1\). Formula (6) implies the exact equality

\[
 \operatorname{Cov}_{p_J}(\bar F,Q_h)
 =\operatorname{Cov}_{\mu_J}(F,S_h)
 =\partial_h\mathbb E_{\mu_J}F.
 \tag{8}
\]

**Proof of the first equality.** Both sides of the uncentered equality are the joint expectation \(\mathbb E[F(\sigma)Q_h(\phi)]\), evaluated first conditional on \(\phi\), then conditional on \(\sigma\). Subtract the products of the equal means. No approximation of a spin by \(\tanh\phi\) is involved.

## Second derivative and its contact term

Using \(\partial_kC=-CB_kC\) in (5) gives

\[
\begin{aligned}
 Q_{hk}:=\partial_kQ_h
 ={}&\tfrac12\bigl(\psi^TB_{hk}\psi-\operatorname{tr}(CB_{hk})\bigr)\\
 &-\tfrac12\psi^T(B_hCB_k+B_kCB_h)\psi
 +\tfrac12\operatorname{tr}(CB_hCB_k).
\end{aligned}
\tag{9}
\]

The matrices need not commute. In particular, even an affine original coupling path, \(B_{hk}=0\), has a nonzero auxiliary second derivative. It comes from the inverse covariance and determinant, not from curvature of the original spin coupling path.

Define

\[
 V_{hk}(\sigma)=\sigma^TB_hCB_k\sigma
 +\tfrac12\operatorname{tr}(CB_hCB_k).
 \tag{10}
\]

Although the first matrix product in (10) need not be symmetric, its scalar quadratic form equals that with \(h,k\) interchanged. Gaussian Wick contraction in (3) gives

\[
 \operatorname{Cov}(Q_h,Q_k\mid\sigma)=V_{hk}(\sigma),
 \qquad \mathbb E[Q_{hk}\mid\sigma]=S_{hk}-V_{hk}(\sigma).
 \tag{11}
\]

Consequently,

\[
 \boxed{\mathbb E[Q_hQ_k+Q_{hk}\mid\sigma]=S_hS_k+S_{hk}.}
 \tag{12}
\]

**Detailed contraction.** Expand (5) as

\[
 Q_h=S_h+\sigma^TB_h\eta
 +\tfrac12\bigl(\eta^TB_h\eta-\operatorname{tr}(CB_h)\bigr).
\]

The linear and centered quadratic terms are orthogonal in a centered Gaussian law. Their mixed covariances with the corresponding \(k\)-terms are respectively \(\sigma^TB_hCB_k\sigma\) and \(\tfrac12\operatorname{tr}(CB_hCB_k)\). Taking the conditional mean of (9) gives \(S_{hk}-V_{hk}\). Adding the two statements proves (12).

It follows that the normalized second responses also coincide:

\[
 \kappa_{p_J}(\bar F,Q_h,Q_k)+\operatorname{Cov}_{p_J}(\bar F,Q_{hk})
 =\kappa_{\mu_J}(F,S_h,S_k)+\operatorname{Cov}_{\mu_J}(F,S_{hk}).
 \tag{13}
\]

Here \(\kappa\) is the joint third cumulant. To verify (13) without differentiating conditional laws, expand each cumulant, use (6), (8), and (12), and cancel the mean terms. Every term is a finite moment, so differentiating (1) or using the algebra is legitimate.

Omitting \(Q_{hk}\) leaves the additional field-dependent term \(\operatorname{Cov}_{\mu_J}(F,V_{hk})\) in the third cumulant. This can be nonzero. For affine paths its cancellation is precisely what converts the auxiliary quadratic response back to the original spin response. A deterministic vacuum subtraction cannot cancel this covariance. Deterministic determinant terms alone do cancel from normalized expectations; their inclusion in (5) and (9) makes the unnormalized conditional identities exact and transparent.

## Variance comparison

Taking \(k=h\) in (11) and using total variance yields the identity

\[
\begin{aligned}
 \operatorname{Var}_{p_J}(Q_h)
 ={}&\operatorname{Var}_{\mu_J}(S_h)
 +\mathbb E_{\mu_J}[\sigma^TB_hCB_h\sigma]\\
 &+\tfrac12\operatorname{tr}(CB_hCB_h).
\end{aligned}
\tag{14}
\]

Both extra terms are nonnegative because \(C>0\). Thus the auxiliary metric response retains all of the original bond variance. More generally, any square-integrable auxiliary observable \(\widetilde Q_h\) satisfying the same pointwise conditional matching \(\mathbb E[\widetilde Q_h\mid\sigma]=S_h\) has

\[
 \operatorname{Var}(\widetilde Q_h)\ge\operatorname{Var}(S_h).
 \tag{15}
\]

The bond bound in [ward-bridge.md](ward-bridge.md), when specialized to homogeneous \(\beta\), gives

\[
 \operatorname{Var}(Q_h)\ge\operatorname{sech}^4(6\beta)
 \sum_e(\partial_hJ_e)^2.
 \tag{16}
\]

For coefficients sampling a nonzero smooth compact profile at the stress normalization, the sum is of order \(a^{-3}\). Neither adding the auxiliary field nor subtracting a deterministic mean supplies uniformly bounded second moments. Formula (16) alone is not a non-tightness proof for arbitrary auxiliary observables; the stronger characteristic-function argument in the bond note applies directly to the raw spin-bond observable. This distinction is retained.

### Direct non-tightness for the specific quadratic insertion

For the concrete \(Q_h\) in (5), the Gaussian representation provides a separate non-tightness proof. Assume \(|\partial_hJ_e|\le L\) uniformly and put \(W=\sum_e(\partial_hJ_e)^2\). Conditional on \(\sigma\), write \(\eta=C^{1/2}z\), with standard Gaussian \(z\), and set \(D=C^{1/2}B_hC^{1/2}\). The Gaussian integral for a possibly noncentral quadratic form gives

\[
 \left|\mathbb E[e^{itQ_h}\mid\sigma]\right|
 \le\det(I+t^2D^2)^{-1/4}.
 \tag{16a}
\]

To see the inequality, the centered quadratic part contributes \(\det(I-itD)^{-1/2}\), whose modulus is the right side. The real part of the exponent contributed by the linear term is nonpositive, because \(\operatorname{Re}(I-itD)^{-1}=(I+t^2D^2)^{-1}>0\). The remaining terms only change the phase.

For nearest-neighbor \(B_h\), \(\|B_h\|\le6L\), while the eigenvalues of \(C\) lie in \([(b+6\beta)^{-1},(b-6\beta)^{-1}]\). Thus, with \(M=6L/(b-6\beta)>0\),

\[
 \|D\|\le M,\qquad
 \operatorname{tr}D^2\ge\frac{\|B_h\|_F^2}{(b+6\beta)^2}
 =\frac{2W}{(b+6\beta)^2}.
 \tag{16b}
\]

The Frobenius inequality follows by applying the least singular value of \(C^{1/2}\) on both sides of \(B_h\); it does not assume commutation. The concavity chord bound \(\log(1+t^2u)\ge u\log(1+t^2M^2)/M^2\) for \(0\le u\le M^2\) therefore gives

\[
 |\mathbb Ee^{itQ_h}|
 \le\exp\!\left[-\frac{\log(1+t^2M^2)}{2M^2(b+6\beta)^2}W\right].
 \tag{16c}
\]

If \(W\to\infty\), this tends to zero for every fixed \(t\ne0\). Multiplication by the phase of any deterministic centering does not change the bound. A tight subsequence would have a further weakly convergent subsequence and hence a characteristic function continuous at zero, whereas (16c) forces modulus zero at every nonzero argument. This contradiction proves non-tightness for these specific quadratic scores, with no inference from divergent variance alone. The argument also works in the infinite auxiliary construction by restricting the Gaussian covariance to the finite set of vertices incident to the source edges; its eigenvalue bounds are unchanged.

## Auxiliary-parameter variation

The value of \(b\) is arbitrary subject to positivity. If it varies while the physical \(J_e\) are fixed, then \(B_b=I\), and the derivative of the prefactor \(e^{-bN/2}\) must be retained. The insertion is

\[
 Q_b^{\mathrm{phys}}=\tfrac12(\psi^T\psi-\operatorname{tr}C)-N/2,
 \qquad \mathbb E[Q_b^{\mathrm{phys}}\mid\sigma]=0.
 \tag{17}
\]

Hence it has zero first mixed response with every physical spin observable after the conditional map (7), even though it fluctuates. Bare products containing several auxiliary insertions need not have zero pairing; higher physical responses require their corresponding contact terms. Renormalization coefficients and representatives may depend on \(b\), but the final physical mixed correlations and Ward responses, with all contact terms included, must be independent of this arbitrary auxiliary parameter. Its dependence cannot be treated as physical metric data.

## Locality and thermodynamic scope

At isotropic couplings \(B=bI+\beta A\), with \(b>6\beta\),

\[
 C=\frac1b\sum_{n\ge0}\left(-\frac\beta b A\right)^n,
 \quad |C_{xy}|\le\frac1{b-6\beta}
 \left(\frac{6\beta}{b}\right)^{\operatorname{dist}(x,y)}.
 \tag{18}
\]

This estimate is uniform in finite free boxes. Thus the auxiliary insertion is exponentially localized around the bond-support of \(B_h\), with fixed lattice decay length, but is generally not of finite range in \(\phi\). Formula (6) is strictly local in the original spins. Fixed-mesh limits of finite collections of such insertions can be controlled using (18), bounded spin moments, and the Gaussian conditional representation. This does not justify a mesh-dependent sum without estimates uniform in that sum.

Nearest-neighbor metric parametrizations still supply the same three physical bond directions after (6). Introducing \(\phi\) does not create a missing off-diagonal shear direction in the original three-coupling family. Constructing such a tensor insertion requires additional observables or a justified enlarged source family, as explained in [anisotropic-response.md](anisotropic-response.md).

## Consequence for research

There is now an exact route from smooth auxiliary-field calculations back to physical Ising insertions, including the second-order contact term. The unresolved work is analytic: identify an insertion that has the correct local Ward response after contact renormalization, prove uniform control of its mixed correlations, and establish the trace/improvement statement. The auxiliary representation supplies none of these limits automatically. Its practical value is that a continuous-field Ward derivation can be checked against (8), (12), and (17), so a proposed renormalization cannot silently change the original model or discard a physical response.
