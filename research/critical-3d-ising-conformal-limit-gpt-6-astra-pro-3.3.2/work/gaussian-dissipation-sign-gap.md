# Can the original Gaussian dissipation dominate normalization?

Research batch 19, 2026-10-07. Unit: Ising 3.3.2. This note tests a concrete closure of the [lattice dissipation formula](lattice-deficit-dissipation.md): whether its nonnegative dissipation dominates the original Gaussian variance compensation modulo an integrable error. The [root reconstruction](review-nineteenth-batch-root.md) checks the conclusion and the small-tilt quantifiers. No counterexample to the actual critical Gaussian family is asserted.

## 1. The proposed inequality and the exact first missing sign

Retain the original actual critical source

\[
f_N(u)=V_N^{-1/2}e^{-|u|^2/(2N^2)},\quad
\nu_N(u)=f_N(u)(Gf_N)(u),\quad
a_N(u)=|u|^2/N^2-k_N,\quad k_N=\nu_N(|u|^2/N^2).
\]

Thus \(\partial_{\log N}f_N=a_Nf_N\), and \(\nu_N(a_N)=0\). Write \(d_{N,z}=A_{N,z}1\), using the reviewed all-order endpoint operator. The already retained exact scalar equation (PR20)–(PR22), or its new operator notation (FT23), gives

\[
\boxed{
\partial_{\log N}H_N(z)
=z^2\langle a_N,d_{N,|z|}\rangle_{\nu_N}.
}
\tag{GS1}
\]

The new lattice-source representation (RD32) is

\[
\partial_{\log N}H_N(z)
=\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)+\epsilon_N(z),\qquad
|\epsilon_N(z)|\le CN^{-2}|z|^4B_N.
\tag{GS2}
\]

Combining the two **exact** identities gives

\[
\boxed{
\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)
=z^2\langle a_N,d_{N,|z|}\rangle_{\nu_N}-\epsilon_N(z).
}
\tag{GS3}
\]

Consequently the proposed domination by dissipation is equivalent, modulo the already controlled error, to an upper bound on the positive part of the actual Gaussian radial cross-response. Pointwise negativity would follow from

\[
\langle a_N,d_{N,z}\rangle_{\nu_N}\le0.
\tag{GS4, unproved}
\]

For a convergence proof it would suffice to bound its positive part by a logarithmically integrable function at every fixed real test tilt. Neither (GS4) nor that weaker integrable bound follows from the currently proved estimates. This is the first missing signed inequality in the proposed closure, rather than an omitted normalization or source-domain term.

## 2. What reflection symmetry actually supplies

The actual state, Gaussian source and tilted state are invariant under the coordinate reflections through the source center. Hence \(a_N\), \(\nu_N\), and \(d_{N,z}\) are reflection-even. The exact expression for the last profile is

\[
d_{N,z}(u)=1-\frac{m_{N,z}(u)}{z(Gf_N)(u)},\qquad
m_{N,z}(u)=\mathbb E_{zf_N}\sigma_u.
\tag{GS5}
\]

This symmetry matches the values at reflected points with equal radius. It does not compare the ratio in (GS5) at different radii. In particular, the Gaussian scale score \(a_N\) is even; its cross-response is not an odd integrand that integrates to zero.

Writing \(q_N(u)=|u|^2/N^2\), the covariance has the exact pair form

\[
\langle a_N,d_{N,z}\rangle_{\nu_N}
=\frac12\sum_{u,v}\nu_N(u)\nu_N(v)
[q_N(u)-q_N(v)][d_{N,z}(u)-d_{N,z}(v)].
\tag{GS6}
\]

Uniform moment bounds and the bounded row profile justify the sum. One sufficient new theorem would say that \(d_{N,z}\) is radially nonincreasing, or equivalently that \(m_{N,z}(u)/(Gf_N)(u)\) is radially nondecreasing, in an order strong enough for (GS6). The lattice has only cubic spatial symmetry, so an exact radial-order statement would be stronger than its symmetries. The proof would need to compare this **ratio**; separate bounds on its numerator and denominator do not order the ratio.

The retained `positive-tilt-radial-response.md` proves local spatial regularity and a complete-source averaged local current covariance estimate, particularly (PR14), (PR18)–(PR19), and the fourth-profile estimate (PR28). These are absolute difference bounds. Their signs do not supply (GS6), and summing across order \(N\) lattice steps still permits order-one profile variation. No newly found radial ordering proof is available.

## 3. Why convexity and the endpoint contraction do not fill the gap

Raw positive-cone convexity gives \(A_{N,z}\succeq0\), and the other retained comparisons give nonnegative entries and upper operator bounds. These imply nonnegativity of the quadratic form \(\langle a_N,A_{N,z}a_N\rangle\), and Cauchy–Schwarz controls the magnitude of \(\langle a_N,A_{N,z}1\rangle\). They do not assign a sign to this centered-to-constant cross term. The centered subspace is not preserved by the uncompressed operator; replacing \(A_{N,z}1\) by its scalar mass would change the actual response.

This distinction is elementary even in an invariant subspace consisting entirely of even vectors: for a nonzero centered vector \(a\), a positive rank-one matrix \(vv^{\mathsf T}\) can have either sign of \(\langle a,vv^{\mathsf T}1\rangle\), depending on how the positive vector \(v\) weights the positive and negative regions of \(a\). This only illustrates the absence of a cross-term sign in the quadratic-form argument. It is not offered as an Ising covariance matrix, a counterexample satisfying all the actual source identities, or a counterexample to the original Gaussian claim.

The improved finite-tilt variance lower bound on reflection-odd gradients also points in the opposite direction from the needed new estimate. If

\[
Z_{i,N}=M_{N\partial_i f_N},\qquad
Q_N(z)=\sum_i\mathbb E_{zf_N}Z_{i,N}^2,
\]

then \(\mathbb E_{zf_N}Z_{i,N}=0\) by reflection. The reviewed source-orthogonal bound gives

\[
Q_N(z)\ge Q_N(0)/M_N(z),\qquad
0\le\delta_N(z):=Q_N(0)-Q_N(z)
\le Q_N(0)[1-M_N(z)^{-1}].
\tag{GS7}
\]

Thus it is an **upper** bound on dissipation. The existing (UC14) is another upper bound, \(\delta_N(z)\le C z^2 B_N\). Raw convexity and the signed-energy theorem give the lower bound \(\delta_N(z)\ge0\), and strictness at finite nonzero tilt, but do not compare it with the compensation \(c_ND_N(z)/z^2\).

## 4. The first nonzero Taylor coefficient already contains the old critical residual

At each fixed \(N\), boundedness of the summable Gaussian source permits Taylor expansion at zero. Define the retained fourth-order endpoint profile

\[
\alpha_N(u)=\frac{-\kappa_4(\sigma_u,X_N,X_N,X_N)}{(Gf_N)(u)}.
\]

The old (PR23)–(PR25) give \(0\le\alpha_N\le2\), \(\nu_N(\alpha_N)=B_N\), and

\[
d_{N,z}(u)=\frac{z^2}{6}\alpha_N(u)+O_N(z^4).
\]

Therefore (GS1) has its first nonzero term

\[
\partial_{\log N}H_N(z)
=\frac{z^4}{6}\operatorname{Cov}_{\nu_N}(q_N,\alpha_N)+O_N(z^6),\qquad
\partial_{\log N}B_N=4\operatorname{Cov}_{\nu_N}(q_N,\alpha_N).
\tag{GS8}
\]

A negative scalar derivative at all small real tilts would in particular require nonpositive radial covariance in (GS8). The retained continuous-center heat equation expresses the same requirement as

\[
\partial_{\log N}B_N=4c_NB_N-12d_N+e_N,
\qquad d_N=-\operatorname{Cov}_0(K_N,X_N^2),\qquad |e_N|\le Ce^{-cN}.
\tag{GS9}
\]

Thus already at fourth order the new desired lower estimate is

\[
d_N\ge c_NB_N/3
\quad\text{modulo a relative logarithmically integrable correction.}
\tag{GS10, unproved}
\]

This fourth-order test concerns pointwise domination at each \(N\) for all sufficiently small tilts, or a domination whose error has a controlled common \(z^4\) scale. It is not asserted to follow necessarily from the later hypothesis (GS12) with an arbitrary separately integrable error for each fixed \(z\): passing such a hypothesis to \(z\to0\) would require additional uniformity.

The precise surviving term was previously isolated in `gaussian-pinning-residual.md`, (AP4)–(AP7) and Sections 5–7:

\[
d_N=P_N+R_N,\qquad P_N,R_N\ge0,\qquad
\int^\infty P_N/B_N\,dN/N<\infty.
\tag{GS11}
\]

Here \(R_N\) is the actual source-weighted difference of opposite-pin and aligned-pin conditional gradient variances. Its known positivity, uniform upper bound by \(CB_N\), macroscopic localization and long-time average bounds do not imply a pointwise lower bound \(R_N/B_N\ge c_N/3\), or integrability of the positive part of \(c_N/3-R_N/B_N\). This is not a small projection term that can be discarded. The attempted all-order domination would have to control this existing fourth-order residual before it could control every finite tilt.

## 5. What a successful estimate would and would not establish

Suppose for each fixed real \(z\ne0\) one proved

\[
\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)\le e_N(z),\qquad
\int^\infty e_N(z)^+\,dN/N<\infty.
\tag{GS12, additional hypothesis}
\]

The already proved \(\epsilon_N(z)\) bound is absolutely integrable, since \(B_N\le2\). Hence the positive part of \(\partial_{\log N}H_N(z)\) would be integrable. Since \(H_N(z)\ge0\), its negative variation could not exceed its initial value plus its positive variation. Thus \(H_N(z)\) would have a finite limit. A countable sequence of such \(z\)'s accumulating at zero, together with the retained uniform entire-MGF bound and tightness, would then give full-sequence convergence of this one normalized Gaussian-source scalar law, exactly by the old argument following (PR31).

Even that successful step would permit the limiting deficit to be zero. It would not establish a positive non-Gaussian limiting defect, the same limit for all test functions, a fixed pure-power normalization, or special conformal covariance. No form of (GS12) is proved here. The progress is the explicit closure target with its original source, actual variance, first Taylor obstruction, and already controlled error kept separate.
