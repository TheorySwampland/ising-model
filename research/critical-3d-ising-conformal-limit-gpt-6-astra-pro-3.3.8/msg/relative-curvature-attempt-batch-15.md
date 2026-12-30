# Relative curvature attempt and its source-only boundary

Ising **3.3.8**, batch **15**, 2026-10-12. Author: **/root/audit_response**. This is a preserved exploratory failure record, not an independent review or a proof of the original critical model. Root proposed testing whether scalar nonnegative-source Lee–Yang control could remove the raw observation-sum cost in 3.3.5's complete-record Taylor remainder. The calculation below is this author's response to that task.

## 1. The actual target and the prior overlap

At pinned remote main `e2b23524f92a8807ac1993f75d6ca8f174e81fa8`, the complete text of 3.3.5's [CI v3](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/complete-record-initial-curvature-v3.md) was read. Its target is the original complete observation

\[
h_i(t)=tq_i\sigma_i+\sqrt{q_i}B_i(t),\quad
q_i=w_R(i)/\lambda_R,\quad
E_R(t)=E\|\kappa_{4,h(t)}(X_R,s,s,s)\|_{\rm HS}^2,
\quad s_i=\sqrt{q_i}\sigma_i.
\]

With \(T_0=E_R(0)=6V_RJ_3(R)\), CI identifies the classical initial derivatives and bounds its third-order Taylor remainder by

\[
60c_*^5W_R^2S_R^6t^3,\qquad
W_R=\sum_iw_R(i),\quad S_R=\sum_iq_i.
\]

The factor has not been paid uniformly relative to \(T_0(R)\). The complete [zero-field sixth/curvature proof](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/zero-field-sixth-and-energy-curvature.md) was also read. Its finite zero-field input is genuinely about ferromagnetic **pair** interactions, not only the scalar law of the source. The model, alternating sign, and Theorem 1 of [Camia–Jiang–Newman v2](https://arxiv.org/html/2207.12247v2), equations (4), (6), and (7), were checked directly; the complete paper proof was not newly audited.

Two apparently promising shortcuts are already treated by the peer unit. The complete [CV proof](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md) was read: its covariance-normal-ordered cubic and exact best linear projection already give

\[
\frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}
\ge\frac{(1-t)^2}{(1+t)^3+2t^3}J_3(R),\qquad 0<t<1.
\]

The missing direction is an upper bound for the entire posterior residual. The complete [SB proof](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-observation-spectral-budget.md) was read: SB13 already disproves a homogeneous pointwise generator inequality at a zero of the one-spin fourth cumulant, while its averaged energy decreases. Neither fact is a new result of this note.

## 2. An exact eight-spin auxiliary law

Fix a finite \(J>0\), put \(r=\tanh J\in(0,1)\), and take eight spins with law

\[
\mu_J(\sigma_0,\ldots,\sigma_7)
=\frac{\exp(J\sigma_0\sigma_1\cdots\sigma_7)}{2^8\cosh J}
=2^{-8}\left(1+r\prod_{i=0}^7\sigma_i\right).
\tag{RC1}
\]

This is an eight-body interaction. It is **not** a ferromagnetic pair-Ising model, and no representation as the original critical lattice is claimed. It is globally spin-flip invariant. Every nonempty product of fewer than eight distinct spins has zero expectation. In particular, all pair covariances are those of independent fair spins.

Take the nonnegative linear source \(X=\sigma_0\), and observe spins \(1,\ldots,7\) at rate one, leaving spin zero unobserved. The scalar source law is exactly fair Rademacher:

\[
E e^{zX}=\cosh z.
\tag{RC2}
\]

Its zeros are imaginary. This is only a **scalar** Lee–Yang assertion for this one source. There is no claim that the full multivariate generating function has a Lee–Yang property, or that every nonnegative reweighting has one.

Here \(A=E(ss^{\mathsf T})=I_7\), with \(s_i=\sigma_i\). If the source coefficients are \(w_0=1\) and \(w_i=0\) for \(i\ge1\), then \(F_i=E[X\sigma_i]=0\) on the observation set. Thus the algebraic adaptation inequality \(q_iF_i\le w_i\) holds. These rates are **not** the original proportional prescription \(q_i=w_i/\lambda_R\).

Every moment block in \(\kappa_4(X,s_i,s_j,s_k)\) that contains the source has at most three other observer occurrences, so it vanishes under RC1. The same argument applies with five observer occurrences, including repeated physical labels. Therefore

\[
T_0=\|\kappa_{4,0}(X,s,s,s)\|_{\rm HS}^2=0,
\qquad \kappa_{6,0}(X,s^5)=0.
\tag{RC3}
\]

## 3. The actual posterior has positive fourth-tensor energy

Summing RC1 over \(\sigma_0\) shows that the seven observed spins are exactly independent fair spins. Their actual Gaussian observations may be written

\[
h_i(t)=t\sigma_i+\sqrt t\,Z_i,\qquad Z_i\ {
m iid}\ N(0,1),
\]

so the seven marginal fields are independent and identically distributed. Conditional on the seven spins, \(E[X\mid\sigma_1,\ldots,\sigma_7]=r\prod_{i=1}^7\sigma_i\). The observed spins' posterior stays a product, giving the exact, correctly normalized source posterior mean

\[
m_X(h)=E[X\mid h]=r\prod_{i=1}^7\tanh h_i.
\tag{RC4}
\]

For three distinct observed labels \(i,j,k\), differentiation in their physical fields is exactly the source-marked fourth cumulant:

\[
\kappa_{4,h}(X,s_i,s_j,s_k)
=r\,\operatorname{sech}^2h_i\operatorname{sech}^2h_j
\operatorname{sech}^2h_k
\prod_{\ell\notin\{i,j,k\}}\tanh h_\ell.
\tag{RC5}
\]

Set \(A(t)=E\operatorname{sech}^4h_1(t)\) and \(B(t)=E\tanh^2h_1(t)\). There are \(7\cdot6\cdot5=210\) ordered triples of distinct labels. Discarding the other nonnegative tensor squares and using independence proves

\[
\boxed{\quad E_4(t):=E\|\kappa_{4,h(t)}(X,s,s,s)\|_{\rm HS}^2
\ge210r^2A(t)^3B(t)^4>0,\qquad t>0.\quad}
\tag{RC6}
\]

Strict positivity follows because the marginal field density is positive everywhere, \(\operatorname{sech}h>0\), and \(\tanh h\ne0\) off the single point zero. This is a statement in the actual signal-plus-noise law, not an independent Gaussian-field substitute.

The same calculation identifies the initial order. Write

\[
C(t)=E[(\tanh h_1(t))''^2],\qquad
D(t)=E[(\tanh h_1(t))'''^2].
\]

Primes in these definitions are physical-field derivatives. Counting distinct, two-equal, and three-equal triples gives the exact identity

\[
E_4(t)=r^2\{210A(t)^3B(t)^4+126C(t)A(t)B(t)^5+7D(t)B(t)^6\}.
\tag{RC7}
\]

All functions are smooth from the right at zero by repeated finite-dimensional Dynkin identities with bounded derivatives. The scalar posterior-mean generator is \(\tfrac12(1-m^2)^2\partial_m^2\), where \(m=\tanh h\). Hence \(B(t)=t+O(t^2)\), \(A(t)=1+O(t)\), \(C(t)=O(t)\), and \(D(t)=4+O(t)\). Consequently

\[
E_4(t)=210r^2t^4+O(t^5),\qquad
E_4'''(t)=5040r^2t+O(t^2).
\tag{RC8}
\]

The first two initial energy derivatives and the displayed initial sixth tensor vanish, yet the energy is positive at every positive time. Thus the auxiliary class cannot obey a relative persistence upper bound \(E_4(t)\le C T_0\), or \(|E_4'''(t)|\le C T_0\), on any nontrivial common interval.

The zero denominator is not essential to the source-only failure. Add an observation of \(\sigma_0\) at rate \(\varepsilon\in(0,1]\), keeping the same law and source. The complete eight-coordinate covariance operator has norm one, adaptation still holds, and all moments of order at most four agree with the independent-spin law. Thus \(T_{0,\varepsilon}=4\varepsilon^3>0\). The posterior mean is

\[
\frac{\tanh h_0+r\prod_{i=1}^7\tanh h_i}
{1+r\tanh h_0\prod_{i=1}^7\tanh h_i},\qquad
h_0=\varepsilon t\sigma_0+\sqrt{\varepsilon t}\,Z_0.
\]

At fixed \(t>0\), bounded finite-spin cumulants and \(h_0\to0\) give \(E_{4,\varepsilon}(t)\to E_4(t)>0\). Hence \(E_{4,\varepsilon}(t)/T_{0,\varepsilon}\to\infty\). This auxiliary rate degeneration does not satisfy a uniform bound on the source's coefficient norm in observed signal coordinates; no assertion requiring that extra bound is refuted by this variant.

## 4. Scope and execution boundary

RC1–8 are an exact limitation on using only the scalar source's Lee–Yang law, the zero-field observation covariance operator, adaptation, and the displayed initial tensors. The law fails the pair-Ising signed-field covariance domination used by DSS: RC4 has \(\operatorname{Cov}_h(X,\sigma_i)\ne0\) at suitable finite fields although its zero-field value is zero. It does not meet the original lattice, source-profile, or rate-prescription assumptions, and no multivariate Lee–Yang input is supplied. Therefore the example does **not** refute the sought actual critical bound, the peer's pair-Ising results, or the full conformal scaling-limit proposition. A successful argument must retain additional genuine pair-Ising control on moving mixed tensors or the actual likelihood.

The eight-spin verification above is analytic, including its posterior normalizer, occurrence count, and positive actual-law energy. No enumeration or simulation was used for RC1–8. During the preceding one-spin diagnostic, one short `uv run --no-project python` program applied the exact rational polynomial operator \(\tfrac12(1-m^2)^2\partial_m^2\) repeatedly to \((-2+8m^2-6m^4)^2\). Its values at zero for orders zero through six were \(4,-32,592,-16352,615712,-30323072,1894776832\). This only calibrated the already known one-spin flow; it is not evidence for an interacting or critical bound. No legacy checker was rerun.

This author fully read the owning unit's ENTRY and both input files before this write. All peer-unit files remain unchanged. The pinned read-only audit is a separate scratch handoff. This exploratory note supplies no independent review vote for the forthcoming axis-cooling manuscript; its review must begin only after the separate author freeze.
