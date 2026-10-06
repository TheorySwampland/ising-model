# A vanishing bilinear vector can retain a local spin contact

Written 2026-10-06. This exact hard-spin calculation checks a possible but invalid shortcut between the local-vector and lattice-Ward routes. It does not obstruct conformal covariance. It shows why an ordinary integrated-vector estimate does not by itself remove products at coincident microscopic sites.

## 1. Exact identity and normalization

Use the target normalization

\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\qquad
b_i(x)=\sigma_x\bigl(\sigma_{x+e_i}-\sigma_{x-e_i}\bigr).
\tag{1}
\]

The field \(b_i\) is an inversion-odd bilinear translation difference. In particular, [the running-bilinear theorem](running-bilinear-vector-bound.md) applies with a fixed coefficient budget, and

\[
a\sum_x f(ax)b_i(x)\longrightarrow0\quad\text{in ordinary }L^2
\tag{2}
\]

if \(B_N=o(N)\). A sufficient condition is the one-sided envelope \(G(z)\le C(1+|z|)^{-2\Delta}\) with \(\Delta>1/2\), in its model-compatible range. Neither input is asserted here for the actual critical model.

Define a different, explicitly normalized observable

\[
\mathcal C_{a,i}(f)=c\,a^{2-\Delta}\sum_x f(ax)\sigma_x b_i(x).
\tag{3}
\]

The relation \(\sigma_x^2=1\), followed by a change of summation variable, gives the samplewise identity

\[
\begin{aligned}
\mathcal C_{a,i}(f)
&=c\,a^{2-\Delta}\sum_x f(ax)(\sigma_{x+e_i}-\sigma_{x-e_i})\\
&=c\,a^{2-\Delta}\sum_x\sigma_x\bigl[f(a(x-e_i))-f(a(x+e_i))\bigr]\\
&=2\Phi_a(D^-_{a,i}f),\qquad
D^-_{a,i}f(z)=\frac{f(z-ae_i)-f(z+ae_i)}{2a}.
\end{aligned}
\tag{4}
\]

For Schwartz tests all sums converge absolutely at fixed mesh, so there is no boundary or summation-order remainder. The finite difference has sign \(D^-_{a,i}f\to-\partial_i f\).

## 2. Limit statement with its needed continuity

Assume, along the mesh family under consideration, that there is a continuous Schwartz seminorm \(p\) such that

\[
\sup_{0<a\le a_0}\|\Phi_a(g)\|_2\le p(g)\qquad(g\in\mathcal S).
\tag{5}
\]

This follows from a uniform two-point power envelope with \(0<2\Delta<3\): split the covariance sum at physical distance one, use the integrable singularity \(|x-y|^{-2\Delta}\) near the diagonal and Schwartz decay at infinity. Alternatively, if all fixed-test second moments of \(\Phi_a\) converge, uniform boundedness for the continuous linear maps \(\mathcal S\to L^2(\mu_{\mathrm{crit}})\) gives (5). The same critical spin probability space can be used for every \(a\); no coupling of a putative limit is required.

Taylor's formula, including every Schwartz derivative and polynomial weight, gives

\[
p\bigl(D^-_{a,i}f+\partial_i f\bigr)\le C_f a^2.
\]

Consequently (4) proves the same-space error estimate

\[
\boxed{\|\mathcal C_{a,i}(f)+2\Phi_a(\partial_i f)\|_2\le2C_fa^2.}
\tag{6}
\]

If \(\Phi_a\) also has a distributional limit \(\Phi\), Slutsky's lemma yields joint finite-test convergence

\[
\boxed{\mathcal C_{a,i}(f)\ \Longrightarrow\ -2\Phi(\partial_i f)=2(\partial_i\Phi)(f).}
\tag{7}
\]

Equation (6) is an \(L^2\) estimate comparing two observables at the same mesh. Equation (7) is convergence in law; it is not an assertion of \(L^2\) convergence to an uncoupled limit field. If the candidate limit has nonzero Riesz covariance, the derivative field is nonzero: its spectral covariance multiplies the positive Riesz spectral density by \(k_i^2\), and any Schwartz test with Fourier mass off \(k_i=0\) has positive derivative variance.

## 3. What the check does and does not establish

In cell-density notation \(\phi_a(x)=c a^{-\Delta}\sigma_x\) and \(v_{a,i}(x)=a^{-2}b_i(x)\), equation (3) reads

\[
\mathcal C_{a,i}(f)=a\left[a^3\sum_x f(ax)\phi_a(x)v_{a,i}(x)\right].
\tag{8}
\]

Thus (7) identifies a nonzero derivative contribution after multiplying the raw co-located product by \(a\); the raw product has a \(1/a\) derivative mixing. The comparison is between two different specified normalizations, not a claim that a bounded multiplier outside an \(L^2\)-vanishing random variable changes its limit.

The bounded-global-insertion consequence of the running-bilinear theorem remains valid. In (3), \(\sigma_x\) varies inside the summation and shares the microscopic site with the vector. It cannot be pulled out as one globally \(L^2\)-bounded observable multiplying (2). Separated-insertion matching statements, including those discussed in [the virial source audit](virial-source-audit.md), do not automatically control such a co-located product. This example does not refute their separated statements.

There is also an unconditional algebraic warning. The subspace of translation differences is not an ideal under co-located multiplication. Put \(E_i=\sigma_0\sigma_{e_i}\), so \(b_i(0)=E_i-\tau_{-e_i}E_i\) is a translation difference. Yet

\[
E_i b_i(0)=1-\sigma_{e_i}\sigma_{-e_i}
\tag{9}
\]

has nonzero coefficients in two distinct translation-orbit classes, the empty set and a two-site set. By the orbit-quotient criterion reproved in the virial audit, (9) is not a translation difference. Its mean is \(1-G(2e_i)>0\) in any finite-temperature translation-invariant nearest-neighbor Gibbs state, also showing the obstruction directly; strict positivity follows from the finite-energy lower bound for opposite spins. Thus the quotient useful for classifying integrated vectors cannot be treated as an algebra of arbitrary local products.

For a conformal Ward derivation, a derivative contact can be the required action of the symmetry on an insertion. The task is to identify its coefficient and combine all contact terms with the intended test-function action. Merely proving (2), then discarding every local product containing \(b_i\), would lose the exact contribution (7). The original Ward cancellation and the construction or exclusion of a renormalized virial operator remain open.

Independent review: [review-contact-product.md](review-contact-product.md). The proof uses only the hard-spin identity, summation by parts and the stated continuity assumptions; no numerical test is needed for this identity.
