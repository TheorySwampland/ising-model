# A signed-gradient energy theorem for the actual Gaussian Ising source

Date: 2026-10-06. This addendum applies the fourth-cumulant matrix theorem to the prescribed infinite-volume, critical, zero-field free nearest-neighbor Ising state on \(\mathbb Z^3\). It proves a strictly negative gradient-energy response at every real Gaussian scale, an all-large-scale quantitative lower bound, and the sign of the entire real-tilt energy transform. It corrects the earlier unresolved-sign status without changing either frozen law-flow proof.

## 1. Scope, provenance, and the actual source

The finite-graph input is `batch10-law-flow-matrix-fourth-cumulant-theorem.md`, Sections 1--3 and 6. Its source is Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3; the matrix theorem differentiates that scalar inequality in arbitrary signed field directions and then uses an exact two-pin Schur complement. The resulting statements are

\[
-\kappa_4(Z,Z,\sigma_a,\sigma_b)\ge0,
\qquad
\operatorname{Cov}_h(\sigma)\succeq\operatorname{Cov}_H(\sigma)\quad(H\ge|h|),
\tag{1.1}
\]

and, for \(Y=f\cdot\sigma\) with \(f\ge0\) and arbitrary signed \(Z=r\cdot\sigma\),

\[
-\kappa_4(Z,Z,Y,Y)\ge2\sum_a f_a(Gf)_a\operatorname{Cov}_0(Z,\sigma_a)^2.
\tag{1.2}
\]

No entrywise matrix ordering is silently used as a Loewner ordering.

The two earlier proofs remain frozen:

* `batch10-law-flow-entropy-and-projected-score.md`, SHA256 `34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a`.
* `batch10-law-flow-gaussian-heat-energy.md`, SHA256 `845dbb0c6dde2e4e49a926dd9c93d39a35b91643b578d0b2affc691463383058`.

This addendum supersedes their statements that the sign of the signed-gradient fourth cumulant or real-tilt gradient energy was still unavailable. Their identities, error estimates, and entropy conditional-covariance warning remain valid.

Use the notation of the heat-flow proof:

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad S_N=\sum_xw_N(x)\sigma_x,\quad V_N=\mathbb ES_N^2,\quad b_N=V_N^{-1/2},\quad Y_N=b_NS_N,
\]

\[
X_N(a)=b_N\sum_xe^{-|x-a|^2/(2N^2)}\sigma_x,\quad Z_{i,N}=N\partial_{a_i}X_N(0)=\sum_xr_{i,N}(x)\sigma_x,
\]

\[
r_{i,N}(x)=b_N\frac{x_i}{N}w_N(x),\qquad K_N=\sum_{i=1}^3Z_{i,N}^2,\qquad f_N(x)=b_Nw_N(x).
\tag{1.3}
\]

At every fixed real \(N>0\), all these coefficient vectors belong to \(\ell^1\); their spin sums are bounded random variables. Reflection in coordinate \(i\) preserves the free state and \(Y_N\), and changes the sign of \(Z_{i,N}\). In particular

\[
\mathbb EZ_{i,N}=0,\qquad \mathbb E[Z_{i,N}Y_N]=0.
\tag{1.4}
\]

## 2. Finite-volume and summable-field limits

For precision, take reflected free boxes \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\). Their zero-field measures converge locally to the prescribed free state. Truncate the coefficients \(f_N,r_{i,N}\) to these boxes, retaining the fixed infinite-volume number \(b_N\) as a deterministic coefficient. Every finite-graph inequality in (1.1)--(1.2) applies to these sources.

The \(\ell^1\) tail bounds give deterministic uniform approximation of each full spin sum by its truncation. Local convergence and this approximation imply convergence of their joint moments of every fixed order. Thus fourth cumulants and quadratic moments pass to the infinite-volume state.

For tilted laws define directly

\[
\mathbb E_z[F]=\frac{\mathbb E[Fe^{zY_N}]}{M_N(z)},\qquad M_N(z)=\mathbb Ee^{zY_N}>0\quad(z\in\mathbb R).
\tag{2.1}
\]

The finite-box tilts have site field \(h_x=zf_N(x)\). Since \(|Y_N|\le\|f_N\|_1\), their densities and all observables under consideration have uniform deterministic bounds at fixed \(N,z\). The same truncation and local-convergence argument therefore passes their covariances to (2.1). This defines the required summable-field tilt of the actual free state; no uniqueness assumption for an unrelated infinite-volume nonzero-field state is used.

For the nonnegative series on the right of (1.2), first keep only a finite set of marked sites, pass the finite-volume limit, and then increase that set. Monotone convergence preserves the lower bound. The series is also absolutely finite at fixed \(N\), since \(f_N\in\ell^1\), \((Gf_N)_a\le\|f_N\|_1\), and \(|\operatorname{Cov}(Z_{i,N},\sigma_a)|\le\|r_{i,N}\|_1\).

## 3. Strict four-point sign at every real scale

Put \(s_{i,N}(a)=\operatorname{Cov}_0(Z_{i,N},\sigma_a)\). Equations (1.2)--(1.4) imply

\[
\begin{aligned}
-\operatorname{Cov}(K_N,Y_N^2)
&=-\sum_{i=1}^3\kappa_4(Z_{i,N},Z_{i,N},Y_N,Y_N)\\
&\ge2\sum_{i=1}^3\sum_a f_N(a)(Gf_N)_a s_{i,N}(a)^2\ge0.
\end{aligned}
\tag{3.1}
\]

The first equality uses the vanishing mixed second moments in (1.4). It would not be legitimate to drop these Wick terms for a general off-lattice center.

In fact (3.1) is strict. Here is an elementary finite-energy proof that no gradient variable vanishes. For an arbitrary signed \(\ell^1\) vector \(r\), split the bipartite lattice into even and odd sites. Conditional on all spins of one color, spins of the other color are independent, with conditional variance at least

\[
q_*:=\operatorname{sech}^2(6\beta_c)>0.
\]

The total-variance identity, applied with either color as the unfixed color, gives

\[
\operatorname{Var}\left(\sum_xr(x)\sigma_x\right)\ge q_*\max\left\{\sum_{x\text{ even}}r(x)^2,\sum_{x\text{ odd}}r(x)^2\right\}\ge\frac{q_*}{2}\sum_xr(x)^2.
\tag{3.2}
\]

For infinite sources, one may first use the conditional product law on finite subsets and then take the \(L^2\) limit of the absolutely convergent source sums. The conditional independence follows from the nearest-neighbor DLR specification after all sites of the opposite color are fixed.

Each \(r_{i,N}\) is nonzero for every \(N>0\), hence \(\operatorname{Var}Z_{i,N}>0\). But

\[
\operatorname{Var}Z_{i,N}=\sum_a r_{i,N}(a)s_{i,N}(a),
\]

so at least one \(s_{i,N}(a)\) is nonzero. Also \(f_N(a)>0\) and \((Gf_N)_a\ge f_N(a)>0\), using \(G_{aa}=1\) and ferromagnetic two-point positivity. Therefore

\[
\boxed{\operatorname{Cov}(K_N,Y_N^2)<0\qquad\text{for every real }N>0.}
\tag{3.3}
\]

No asymptotic four-point estimate or assumed anomalous exponent enters this strictness argument.

## 4. An all-large-scale quantitative energy response

The earlier Gaussian variance and spectral-coercivity proof gives fixed constants \(v_0,C_0>0\), for all sufficiently large real \(N\), such that

\[
v_0\le\operatorname{Var}Z_{i,N}\le C_0\quad(i=1,2,3),\qquad V_{\sqrt2N}/V_N\le C_0.
\tag{4.1}
\]

Indeed cubic symmetry makes the three variances equal; the positive lower bound for \(\mathbb EK_N\) follows from the established spectral coercivity and the exponentially small alias correction. Let \(\chi_{\lfloor N\rfloor}=\sum_{x\in\Lambda_{\lfloor N\rfloor}}G_{0x}\), with \(\Lambda_m=[-m,m]^3\cap\mathbb Z^3\).

Fix one coordinate \(i\), and truncate \(Z_{i,N}\) to \(|a|\le RN\), calling the result \(Z^{(R)}_{i,N}\). For \(R\ge1\), the coefficient tail satisfies

\[
|r_{i,N}(a)|\mathbf1_{\{|a|>RN\}}\le C e^{-R^2/8}b_Nw_{\sqrt2N}(a).
\tag{4.2}
\]

To verify this, write \(u=|a|/N>R\) and bound \(u e^{-u^2/2}\le C e^{-R^2/8}e^{-u^2/4}\). Positivity of \(G\), followed by the variance-ratio bound, gives

\[
\|Z_{i,N}-Z^{(R)}_{i,N}\|_2\le C e^{-R^2/8}.
\tag{4.3}
\]

Choose a fixed sufficiently large \(R\), independent of \(N\), so that this is at most \(\sqrt{v_0}/2\). Then Cauchy–Schwarz and (4.1) show

\[
\operatorname{Cov}(Z_{i,N},Z^{(R)}_{i,N})\ge\tfrac12\operatorname{Var}Z_{i,N}\ge v_0/2.
\tag{4.4}
\]

For \(|a|\le RN\), positivity and restriction of the covariance convolution to \(x=a+u\), \(u\in\Lambda_{\lfloor N\rfloor}\), give

\[
(Gf_N)_a=b_N\sum_uG_{0u}w_N(a+u)\ge b_Ne^{-(R+\sqrt3)^2/2}\chi_{\lfloor N\rfloor},
\]

\[
f_N(a)\ge b_Ne^{-R^2/2}.
\tag{4.5}
\]

Consequently

\[
\sum_{|a|\le RN}\frac{r_{i,N}(a)^2}{f_N(a)(Gf_N)_a}\le\frac{C_R}{b_N^2\chi_{\lfloor N\rfloor}}\sum_a r_{i,N}(a)^2\le C_R\frac{N^3}{\chi_{\lfloor N\rfloor}}.
\tag{4.6}
\]

The last estimate is the elementary Gaussian lattice sum \(\sum_a(a_i/N)^2e^{-|a|^2/N^2}\le CN^3\) for \(N\ge1\).

Apply weighted Cauchy–Schwarz to (4.4):

\[
\left(\sum_{|a|\le RN}r_{i,N}(a)s_{i,N}(a)\right)^2
\le\left(\sum_a f_N(a)(Gf_N)_a s_{i,N}(a)^2\right)
\left(\sum_{|a|\le RN}\frac{r_{i,N}(a)^2}{f_N(a)(Gf_N)_a}\right).
\]

Combining (3.1), (4.4), and (4.6) proves an actual all-large-scale lower bound

\[
\boxed{-\operatorname{Cov}(K_N,Y_N^2)\ge c\frac{\chi_{\lfloor N\rfloor}}{N^3}.}
\tag{4.7}
\]

The first unit's already audited susceptibility-growth refinement gives \(\chi_N/N^{4/3}\to\infty\). Crediting that result, (4.7) yields

\[
\boxed{N^{5/3}\bigl[-\operatorname{Cov}(K_N,Y_N^2)\bigr]\longrightarrow\infty.}
\tag{4.8}
\]

The source is `research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md` at the audited commit `21bffd256553e5c1d07b0ba5a71c80418b238a84`, together with that unit's `susceptibility-bound.md`. Their full proofs were read in the batch source audit. This is a lower bound for the energy response, not a strengthened claim about the previously established Binder lower bound. Its ratio to the Binder defect is not controlled uniformly by this argument.

## 5. Sign and monotonicity of the full real-tilt energy transform

Define

\[
Q_N(z)=\mathbb E_z K_N=\frac{\mathbb E[K_Ne^{zY_N}]}{M_N(z)}\qquad(z\in\mathbb R).
\tag{5.1}
\]

The reflected finite boxes and the infinite tilted state (2.1) satisfy \(\mathbb E_zZ_{i,N}=0\), because the Gaussian field profile is reflection-even while the gradient coefficients are reflection-odd. Therefore \(Q_N(z)=\sum_i\operatorname{Var}_zZ_{i,N}\).

For \(0\le z_1\le z_2\), the two site fields \(z_1f_N,z_2f_N\) are nonnegative and ordered. The Loewner comparison in (1.1), applied in each reflected finite box to the signed gradient coefficient vectors, then passed to the limit as in Section 2, gives

\[
Q_N(z_2)\le Q_N(z_1)\le Q_N(0)=\mathbb EK_N.
\tag{5.2}
\]

Global spin flip makes \(Q_N\) even. Thus it is nonincreasing as a function of \(|z|\), and

\[
\operatorname{Cov}(K_N,e^{zY_N})=M_N(z)[Q_N(z)-Q_N(0)]\le0.
\tag{5.3}
\]

The inequality is strict for every \(z\ne0\). At fixed \(N\), boundedness of the sources makes \(Q_N\) real analytic near zero, and spin-flip symmetry yields

\[
Q_N(z)=Q_N(0)+\frac{z^2}{2}\operatorname{Cov}(K_N,Y_N^2)+O_N(z^4).
\tag{5.4}
\]

Equation (3.3) makes this smaller than \(Q_N(0)\) for all sufficiently small nonzero \(z\). Monotonicity (5.2) extends the strict inequality to every real \(z\ne0\):

\[
\boxed{\operatorname{Cov}(K_N,e^{zY_N})<0\quad(N>0,\ z\in\mathbb R\setminus\{0\}).}
\tag{5.5}
\]

No sign is asserted for imaginary or general complex \(z\), or for the conditional function \(\mathbb E[K_N\mid Y_N]\) pointwise in its argument. The neighborhood size in (5.4) has not been made uniform in \(N\).

## 6. What the new sign gives in the native heat flow

Write \(t=\log N\), \(c_N=3-\tfrac12\partial_t\log V_N\), and \(B_N=3-\mathbb EY_N^4\). The frozen Gaussian heat proof established

\[
\partial_tM_N=c_N(zM_N'-z^2M_N)-z^2\operatorname{Cov}(K_N,e^{zY_N})+\widetilde R_N(z),
\qquad |\widetilde R_N(z)|\le C_R|z|^4e^{-cN}\quad(|z|\le R),
\tag{6.1}
\]

\[
\partial_tB_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+e_N,\qquad |e_N|\le Ce^{-cN}.
\tag{6.2}
\]

For real \(z\ne0\), the energy contribution in (6.1) is strictly positive. For the fourth defect, (4.7) sharpens the one-sided derivative bound to

\[
\partial_tB_N\le4c_NB_N-c'\frac{\chi_{\lfloor N\rfloor}}{N^3}+Ce^{-cN}.
\tag{6.3}
\]

The term \(4c_NB_N\) is positive. Equation (6.3) therefore does not establish monotonicity of the variance-normalized Binder defect.

A useful unnormalized statement follows by setting

\[
A_N:=\frac{B_NV_N^2}{N^{12}}=-\kappa_4\left(\sum_xN^{-3}w_N(x)\sigma_x\right).
\tag{6.4}
\]

Here \(-\kappa_4(W)\) denotes the fourth cumulant with four equal arguments. Since \(\partial_t\log(V_N^2/N^{12})=-4c_N\), the growth term cancels exactly:

\[
\partial_t A_N=12\frac{V_N^2}{N^{12}}\operatorname{Cov}(K_N,Y_N^2)+\frac{V_N^2}{N^{12}}e_N.
\tag{6.5}
\]

The native comparison \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\), together with (4.7), yields

\[
\partial_t A_N\le-c\frac{\chi_{\lfloor N\rfloor}^3}{N^9}+Ce^{-cN}.
\tag{6.6}
\]

Polynomial factors have been absorbed into the exponential error using \(V_N\le CN^5\). Since \(\chi_N\ge1\), the negative term eventually dominates that error: \(A_N\) is strictly decreasing for all sufficiently large real scales. Also \(0\le A_N\le CN^{-2}\), so its limit is zero. This is a genuine monotonicity statement for the raw mass-normalized fourth defect; it does not produce a nonzero critical limit or a fixed anomalous power.

For another form of the real-MGF statement, set \(H_N(z)=z^2/2-\log M_N(z)\). Equation (6.1) becomes

\[
\partial_tH_N(z)=c_Nz\partial_zH_N(z)-z^2[Q_N(0)-Q_N(z)]-\frac{\widetilde R_N(z)}{M_N(z)}.
\tag{6.7}
\]

Along the real characteristic \(\dot z=-c_Nz\), the explicit energy term is nonpositive, strictly so unless \(z=0\). The characteristic itself changes the source amplitude. This does not assert convergence of the fixed-amplitude variance-normalized law.

## 7. Exact center-averaged raw contraction, with the mixture correction retained

There is also an exact statement avoiding the native-center alias error. It concerns an average of conditional cumulants, rather than the cumulant of a phase mixture.

Let \(q_N(x-a)=N^{-3}e^{-|x-a|^2/(2N^2)}\), \(W_N(a)=\sum_xq_N(x-a)\sigma_x\), and

\[
\mathcal A_N(a)=-\kappa_4(W_N(a)),\qquad \mathcal A_N^{\mathrm{av}}=\int_{[0,1]^3}\mathcal A_N(a)\,da.
\tag{7.1}
\]

The weights are positive for every center and satisfy \(\partial_tW_N(a)=N^2\Delta_aW_N(a)\). Differentiating the fourth cumulant by multilinearity gives exactly

\[
\partial_t\mathcal A_N(a)=N^2\Delta_a\mathcal A_N(a)+12N^2\sum_i\kappa_4(\partial_{a_i}W_N(a),\partial_{a_i}W_N(a),W_N(a),W_N(a)).
\tag{7.2}
\]

Every cumulant in the sum is nonpositive by the matrix theorem, although \(\operatorname{Cov}(\partial_{a_i}W_N(a),W_N(a))\) need not vanish. All functions are smooth and periodic in the center, and all differentiations are justified by absolute summability. Integrating the Laplacian over a cell proves

\[
\boxed{\partial_t\mathcal A_N^{\mathrm{av}}\le0.}
\tag{7.3}
\]

In fact strictness follows from the same finite-energy argument as in Section 3 at every center, but only the weak sign is needed here.

If \(U\) is a uniform independent center and \(v_N(a)=\mathbb EW_N(a)^2\), the centered mixture satisfies instead

\[
-\kappa_4(W_N(U))=\mathcal A_N^{\mathrm{av}}-3\operatorname{Var}_U(v_N(U)).
\tag{7.4}
\]

This follows directly from the fourth-moment formula and the law of total variance. The last term cannot be dropped in an exact monotonicity claim for the phase-mixture cumulant. The frozen proof's exponentially small center variations make it small, but do not supply its derivative sign. No Lee–Yang assertion for that mixture is used.

## 8. Remaining obstruction

The signs in (3.3) and (5.5), the quantitative all-scale response (4.7), and the raw contractions (6.6), (7.3) are established for the actual Ising state. They eliminate the previously missing signed-gradient sign. They do not bound \(-\operatorname{Cov}(K_N,Y_N^2)/B_N\) tightly enough to determine the variance-normalized Binder evolution, and they do not close the conditional-energy transform in the fixed-amplitude law flow.

The entropy identity still retains \(\mathbb E\operatorname{Cov}(T_N,\dot Y_N\mid Y_N+\varepsilon G)\); the volume contact is not an entropy derivative. The new real-tilt sign does not imply a sign for the score-curvature covariance in the phase-smoothed relative-entropy equation. A positive limiting non-Gaussian defect, pure-power normalization, full-sequence convergence, and special conformal covariance remain unproved.
