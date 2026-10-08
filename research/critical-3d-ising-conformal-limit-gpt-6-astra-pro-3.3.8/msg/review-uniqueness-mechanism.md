# Independent review: finite-source signed sixth theorem

Reviewer: Ising 3.3.8 block-mechanism task. Date: 2026-10-08 UTC. Reviewed manuscript: `work/uniqueness-mechanism.md`, including its subsequently added polynomial loss certificate and native polarized-sixth obstruction. Core reviewed version SHA-256: `da03b32f7a5943c73ad29910f3bf028e247b7112958a53efabfb7c5f9d666c6c`. All peer inputs retain the frozen main commit `27f594bc58edea146ca5e5fe31786d3809807ef5`.

**Verdict: the theorems in Sections 3–5 and the counterexample (20a) pass independent reconstruction. No mathematical correction is requested.** The universal positive result concerns a nonnegative base source supported on at most three sites, with an arbitrary signed source in the two direction slots. It does not establish the macroscopic positive-source conjecture, any higher-order analogue, a sign for the centered scale derivative, or full-sequence convergence.

## 1. Input and infinite-volume scope

The primary input was checked directly in [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3). Its comparison permits arbitrary real site fields, including signed fields. Therefore, for any finite signed source \(Z=\sum r_x\sigma_x\), the real analytic function

\[
t\longmapsto\operatorname{Cov}_{t r}(\sigma_a,\sigma_b)
\]

has a global maximum at zero. Its second derivative is the four-point cumulant with two copies of \(Z\). This proves positive semidefiniteness of

\[
D^{ab}(Z,W)=-\kappa_4(Z,W,\sigma_a,\sigma_b)
\]

in its two signed arguments. No monotonicity of covariance along the entire field ray is required or inferred. Repeated direction or mark labels cause no difficulty.

Spin-flip symmetry and the spin-square relation independently give

\[
D^{ab}(Z,Z)=g_{ab}\mathbb EZ^2+2s_as_b-\mathbb E[Z^2\sigma_a\sigma_b],
\qquad D^{ab}(\sigma_c,\sigma_c)=2g_{ac}g_{bc}.
\]

Finite-source statements pass to the prescribed free-box infinite-volume state because cumulants are finite polynomials in convergent spin moments. If \(Z\) has an arbitrary signed \(\ell^1\) coefficient sequence, finite truncations converge deterministically and uniformly over spin configurations. All cumulants and the displayed expressions therefore converge. The argument does not require a mixing rate, uniform boundary comparison, or a bound on the number of direction sites.

## 2. Sixth partition coefficients and exact reduction

Set \(A=\mathbb EZ^2\), \(V=\mathbb EH^2\), and \(c=\mathbb EZH\). Only even-sized blocks survive the sixth cumulant partition formula. The \(4+2\) partitions have contributions

\[
6V\mathbb E[Z^2H^2],\quad 8c\mathbb E[ZH^3],\quad A\mathbb EH^4,
\]

and twice the \(2+2+2\) contributions are \(6AV^2+24c^2V\). This independently confirms every coefficient in (8), without assuming distinct physical spin labels.

For three base sites, write \(H=\sum_{i=1}^3x_i\sigma_i\), \(T=\sum_{i<j}g_{ij}x_ix_j\), \(s_i=\mathbb EZ\sigma_i\), and \(d=-\kappa_4(Z,\sigma_1,\sigma_2,\sigma_3)\). Expand powers in the parity basis \(1,\sigma_i,\sigma_i\sigma_j,\sigma_1\sigma_2\sigma_3\). The substitutions

\[
\mathbb E[Z^2\sigma_i\sigma_j]=g_{ij}A+2s_is_j-D^{ij}(Z,Z),
\]

\[
\mathbb E[Z\sigma_1\sigma_2\sigma_3]
=g_{12}s_3+g_{13}s_2+g_{23}s_1-d
\]

yield exactly

\[
\begin{aligned}
\kappa_6(Z,Z,H^4)={}&\sum_{i<j}8x_ix_j(x_i^2+x_j^2+3T)D^{ij}(Z,Z)
 +48x_1x_2x_3 c d\\
&+16\sum_i x_i^4s_i^2
 +48\sum_{i<j}g_{ij}x_ix_j
 (x_i^2s_i^2+x_j^2s_j^2+x_ix_js_is_j).
\end{aligned}
\]

The independent symbolic checker constructs this expression from the spin-parity multiplication rule. All \(A\)-terms cancel. The resulting two expressions are identical as formal polynomials, with 30 surviving monomials. This check does not import the author's checker or use sampled correlations. Setting a base coefficient to zero gives the exact two-site formula (7); its last quadratic form is nonnegative for signed \(s,t\).

## 3. Signed-term completion and every constant

Cumulant symmetry gives \(d=D^{ij}(Z,\sigma_k)\) for each complementary pair \(\{i,j\}\). The signed contribution splits without multiplicity loss as

\[
48x_1x_2x_3cd=\sum_{i<j}48x_ix_jx_k^2s_kD^{ij}(Z,\sigma_k).
\]

For a positive semidefinite bilinear form \(D\), \(C>0\), and real \(L\),

\[
CD(Z,Z)+LD(Z,W)\ge-\frac{L^2}{4C}D(W,W).
\]

Here \(C=8x_ix_jA_{ij}\), \(A_{ij}=x_i^2+x_j^2+3T\), \(L=48x_ix_jx_k^2s_k\), and \(D(W,W)=2g_{ik}g_{jk}\). Thus the loss is precisely

\[
\frac{144x_ix_jx_k^4g_{ik}g_{jk}}{A_{ij}}s_k^2.
\]

The coefficient 144 is correct. No nondegeneracy of \(D\) is needed. If \(x_ix_j=0\), both original terms vanish and are omitted; if \(x_ix_j>0\), then \(A_{ij}>0\).

The loss estimate (17) has the following exact polynomial certificate, independently derived during review and communicated to the author:

\[
\begin{aligned}
&12x_k^3uA_{ij}-144x_ix_jx_k^4g_{ik}g_{jk}\\
&\quad=12x_k^3\left[u(x_i^2+x_j^2+3g_{ij}x_ix_j)
  +3x_k(g_{ik}x_i-g_{jk}x_j)^2\right]\ge0,
\end{aligned}
\]

where \(u=g_{ik}x_i+g_{jk}x_j\). This avoids division by \(x_ku\) and covers its zero cases directly. The independent checker verifies this identity for all three complementary pairs.

Summing the losses removes twelve units from each original forty-eight-unit diagonal term. With \(u_i=x_is_i\), the remaining pair quadratic form is

\[
36(u_i^2+u_j^2)+48u_iu_j
=12\{u_i^2+u_j^2+2(u_i+u_j)^2\}\ge0.
\]

This proves the stated lower bound (11), including all source-coefficient degeneracies. The shared signed fourth cumulant \(d\) was never assigned a sign. This is the essential reason the proof permits fully signed and arbitrarily extended direction sources.

## 4. Two-site imaginary field and its exact domain

Let \(g=\mathbb E\sigma_a\sigma_b\), \(s=\mathbb EZ\sigma_a\), \(t=\mathbb EZ\sigma_b\), \(A=\mathbb EZ^2\), and \(B=\mathbb E[Z^2\sigma_a\sigma_b]\). After dividing the exponential source by \(\cos\theta_a\cos\theta_b\), parity gives

\[
F/(\cos\theta_a\cos\theta_b)=1-guv,
\]

\[
\mathbb E_{i\theta}Z^2=\frac{A-uvB}{1-guv},\qquad
\mathbb E_{i\theta}Z=i\frac{us+vt}{1-guv}.
\]

Subtracting the square of the second expression and then \(A\), with \(D^{ab}(Z,Z)=gA+2st-B\), reproduces (18) exactly. Its remainder matrix has diagonal \(u^2,v^2\) and determinant \(u^2v^2[1-(guv)^2]\). It is positive semidefinite when \(u,v\ge0\) and \(guv<1\); the coefficient of \(D^{ab}\) is also nonnegative. This is an algebraic covariance under a complex tilt, not a probabilistic variance.

For a nonzero positive two-site ray \((tx,ty)\), the first coordinate to reach \(\pi/2\) does so at \(t_* = \pi/(2\max\{x,y\})\). At that time the explicit \(F\) is nonpositive. Since \(F(0)=1\), a positive zero occurs no later than \(t_*\). Therefore a phase strictly before the first positive zero satisfies the claimed coordinate and positivity assumptions. The identically zero source is immediate and needs no division by its maximum weight.

The signed-ray failure is also correct. For \(0<g<1\), \(F(t,-t)>0\) for all real \(t\), while at \(t=\pi/2\),

\[
\frac{d^2}{dt^2}\log F(t,-t)=\frac{2(1-g)}g>0.
\]

Thus positivity of the negative logarithmic Hessian cannot be extended to the entire real component containing the origin. Interval positivity also does not imply coefficientwise signs for the full Taylor expansion. The revised manuscript states both restrictions.

## 5. Native polarized-sixth obstruction

This obstruction was independently checked by the full cumulant partition formula, using only the zero-field two-spin marginal with correlation \(g\). There are 203 set partitions of the six formal labels. The calculation gives

\[
\kappa_6(A,A,A,A,B,B)=16g^2,
\qquad
\kappa_6(A,A,A,B,B,B)=4g+12g^3.
\]

Exchanging \(A,B\) leaves the first value unchanged. Consequently

\[
\kappa_6(A-B,A-B,A,A,B,B)
=32g^2-8g-24g^3=8g(1-g)(3g-1).
\]

It is strictly negative whenever \(0<g<1/3\). The infinite critical-state realization is valid. Deleting couplings outside a nearest-neighbor path and using GKS gives a strictly positive lower bound \((\tanh\beta_c)^L\). The primary statement [Panis, arXiv:2406.15243v1, equation (1.11)](https://arxiv.org/html/2406.15243v1#S1.E11) was directly read: the infrared and Messager–Miracle-Solé bounds apply in dimension three and give \(G(0,Le_1)\le C/L\). This suffices for \(g<1/3\) at sufficiently large separation. No high-dimensional susceptibility theorem is used.

Even the qualitative decay needed for this witness follows from the already checked critical FK input: the origin cluster is almost surely finite, so \(G(0,x)=\phi(0\leftrightarrow x)\to0\). This is an alternative verification of the witness's scope, not an additional assumption.

The obstruction concerns independently specified nonnegative base-source slots. It is compatible with the proved partially diagonal polynomial \(\kappa_6(Z,Z,H,H,H,H)\ge0\). A nonnegative polynomial on the positive cone may have negative mixed coefficients. The exact witness therefore refutes termwise sixth-matrix positivity and the corresponding polarization shortcut, while leaving the macroscopic partially diagonal candidate open.

## 6. Preserved audit and limits

The review's independent executable is `check/review_uniqueness_independent.py`; its recorded result is `check/review-uniqueness-independent-result.json`. It uses only the Python standard library and exact rational coefficients. It reconstructs the three-site spin-parity expansion, verifies the three polynomial completion identities, enumerates all six-label partitions, and checks the obstruction as a polynomial in \(g\). The execution command was:

```sh
uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/check/review_uniqueness_independent.py
```

The result was `PASS`. The finite exact calculations support algebra verification; the universal statements follow from the proofs above and the cited fourth-matrix theorem. The author's floating searches of the macroscopic conjecture were not used as mathematical evidence in this acceptance, and were not repeated.

The manuscript properly preserves the remaining obstacles: four distinct base-source sites introduce a new centered sixth-order matrix; no macroscopic signed-Hessian inequality is proved; a quadratic signed-direction inequality would still not control the one-direction centered normalization derivative; and no scale summability, pure-power exponent or amplitude, non-Gaussian conformal field, full-sequence uniqueness, or special conformal covariance follows from this local theorem.

Integration note: root removed surplus final blank lines. The reviewed mathematical statements and derivations are unchanged. Final publication SHA-256: `e015d7f837f131dc9af61e8dc7361946efea437a107e01f96d2a5d25af2298be`.
