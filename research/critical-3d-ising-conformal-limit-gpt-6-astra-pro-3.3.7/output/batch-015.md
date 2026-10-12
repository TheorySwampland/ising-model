# Batch 015 — signed plane response and finite surface perturbation

Unit **Ising 3.3.7**. Date: **2026-10-12 UTC**.
Starting remote main: **93a401730c0d8262bf7eeeee05d8dd5cc145657a**.
**The complete original non-Gaussian conformal-limit problem remains OPEN.**

## Outcome

This batch extends the actual critical plane-response route in four directions.
The response now has a signed bulk-source matrix order and a full antisymmetric-source transform order.
A complete disagreement reveal has an exact decomposition, retaining the term that was not yet paid in this batch.
Fixed trace-square responses are localized to separated bulk source pairs.
Actual finite plane-bond changes are controlled through their full normalized likelihoods and source transforms, including every fixed Schwartz mixed moment; a small strengthening window also transfers the complete random-distribution subsequential law.

The new results do not rely on a preferred unit. The
[remote-main audit](../input/remote-main-audit-015.md)
records all fourteen existing units, the exact original joint proposition, current proof interfaces, read scopes and remaining gaps.
In particular, DG's curvature kernel, QR's signed local quadratic rates, NP's conditional-derivative variance method, TSc's Riccati comparison and WC's Schwartz envelope are credited as prior results.

## Hypothesis and original law

Throughout, \(\mu=\mu_{\beta_c}^{\mathrm f}\) is exactly the prescribed zero-field critical unit-NN state on \(\mathbb Z^3\).
Let \(P=\{x_1=0\}\), \(H=\{x_1>0\}\), and let \(\theta\) reflect across \(P\).
All plane perturbations are finite at each fixed mesh and have their actual density with respect to this state.

PO and the reveal identities have no scaling hypothesis.
The quantitative perturbation and source-pair estimates use the explicitly unpaid envelope
\[
(E_\Delta)\qquad
G(x,y)\le C_0(1+|x-y|)^{-2\Delta},
\qquad \tfrac12<\Delta<1.
\]
Their field is the original fixed \(c a^{3-\Delta}\sum_x f(ax)\sigma_x\).
H2 is a stronger still-unproved original covariance limit; G is the additional Gaussian bulk branch.
Neither is silently promoted to a theorem.
No source-variance renormalization replaces the problem's fixed power.

## 1. Signed source order and the complete antisymmetric experiment

For any finite real signed upper-source vector \(\mathbf U\), write
\[
\mathbf D=\mathbf U-\theta\mathbf U,\quad
\mathsf V=\operatorname{Cov}(\mathbf U\mid\mathcal B),\quad
\mathsf K=E_\pi\mathsf V,
\]
where \(\mathcal B\) is the full physical plane and \(\pi\) its actual marginal.
For every fixed plane pair \(e=\{i,j\}\),
\[
\mathsf B_e
=-\operatorname{Cov}_\pi(\mathsf V,\sigma_i\sigma_j)
=-\tfrac12[\kappa(D_r,D_s,\sigma_i,\sigma_j)]_{rs}
\succeq0.
\]
The matrix order is in the **bulk-source indices**.
Nonnegative sums of plane pairs retain the order.
An arbitrary signed plane direction, an arbitrary even plane monomial with signed bulk sources, or a plane-index matrix order is not included.

The deduction uses DSS at an arbitrary signed antisymmetric magnetic source.
Its zero-field curvature PSD kernel is already DG's result.
Reflection makes all bulk-to-plane antisymmetric cross correlations vanish, and the actual conditional-iid theorem identifies the cumulant with this conditional-variance response.
The full four-spin counterexample in PO shows why the plane-index interpretation would be false.

For \(g_e=E\sigma_i\sigma_j\) and
\(\mathsf K_\pm=E[\mathsf V\mid\sigma_i\sigma_j=\pm1]\), exact binary conditioning gives
\[
\mathsf B_e=\frac{1-g_e^2}{2}(\mathsf K_--\mathsf K_+),
\qquad
0\preceq\mathsf B_e\preceq(1+g_e)\mathsf K.
\]
This relative estimate retains the actual signed-source variance and its zero modes.

The full transform is also ordered:
\[
\frac{d}{ds}\log E_{\mu_s}e^{\xi^\mathsf T\mathbf D}\le0,
\qquad \xi\in\mathbb R^m,
\quad d\mu_s\propto e^{s\sum_e\alpha_e\sigma_i\sigma_j}d\mu,\quad \alpha_e\ge0,
\]
on every ferromagnetic coupling interval.
Reflection followed by global spin flip makes the plane means zero under the source tilt. DSS then compares the actual plane pair expectation at the same perturbed base.
The monotone variable is the plane pair coupling, not the magnitude of an arbitrary signed magnetic field.
The exact one-edge matrix and full partition-ratio formulas retain their denominators.

Complete proof: [plane-response-order.md](../work/plane-response-order.md).  
Complete noncontributor review: [review-plane-response-order.md](../work/review-plane-response-order.md).

## 2. Complete reveal, retained residual and macroscopic source pairs

Use the physical fold
\(q_x=(\sigma_x-\sigma_{\theta x})/2\) and
\(D=\{x:q_x^2=1\}\).
For nonnegative finite upper \(U,V\), put \(F=Q_UQ_V\);
let \(W\) be a finite nonnegative combination of even plane monomials.
For any exhaustive membership-bit reveal, the exact identity is
\[
B_W
=2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k]
+R_D(F,W),
\quad
R_D=-2E\operatorname{Cov}(F,W\mid\sigma(D))\ge0.
\]
Both increments in the product are nonnegative.
The residual conditional covariance is nonpositive almost surely.
The captured sum is enumeration independent; independent random seeds and adaptive or almost surely finite stopped reveals are covered.

The physical finite-energy estimate is uniform:
\[
\varepsilon_\beta\le p_k\le1-\varepsilon_\beta,\qquad
\varepsilon_\beta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
Thus a fixed bit's degeneracy is not the missing response amplitude.

For the conditional Ising specification on the actual doubled-coupling disagreement domain, the proof gives the sufficient residual bound
\[
R_D(F,W)\le \frac{\operatorname{osc}(W)}2\,E\omega_{F,\infty}(D).
\]
This batch does not set the right side to zero.
Original Gibbs-state tail triviality is not a general license to commute an intersection with conditioning on all of \(D\).
The exact infinite specification and the finite-volume product law are distinguished.

Every nonnegative bulk source-pair mask preserves the response sign.
For a fixed normalized smooth plane source
\(T_a=c a^{2-\Delta}\sum_{i\in P}h(ai)\sigma_i\), \(W=T_a^2\),
the part whose two bulk source vertices satisfy \(|x-y|\le r\) obeys
\[
0\le B_{\le r,a}\le C\min\{1,a^3(1+r)^3\}.
\]
This uses \(E_\Delta\), nonnegative compact smooth upper profiles separated from the plane, and a fixed nonnegative compact smooth plane profile.
In particular, diagonal pairs contribute \(O(a^3)\) and any \(r_a=o(a^{-1})\) part vanishes.
A positive total response is therefore equivalent to one on some fixed macroscopically separated source-pair mask.
This is not a cutoff on the location or number of revealed bits.

A six-site NN ladder calculation gives an exact positive off-diagonal response captured by one bit.
It checks the algebra, not an original-model macroscopic lower bound.
The variance certificate explicitly handles \(\operatorname{Var}(T_a^2)=0\), avoiding division by zero.

Complete proof: [disagreement-reveal.md](../work/disagreement-reveal.md).  
Complete noncontributor review: [review-disagreement-reveal.md](../work/review-disagreement-reveal.md).

## 3. Finite physical weakening and its necessary likelihood cost

Let \(0\le t_e\le\beta_c\) be any finite array on NN plane edges and
\[
d\mu_s=\frac{e^{-sW_t}}{Ee^{-sW_t}}\,d\mu,\qquad
W_t=\sum_e t_e\sigma_i\sigma_j.
\]
The physical interpolation \(0\le s\le1\) remains ferromagnetic and may completely delete selected edges.
The squared likelihood also uses \(1<s\le2\), where some couplings can be negative.
The proof handles that auxiliary interval through bounded local fields and a two-color conditional variance argument, without using a ferromagnetic inequality there.

Set \(\nu_\beta=\operatorname{sech}^2(6\beta_c)\).
The actual plane and full-configuration likelihoods have the same divergence, and
\[
D_t:=\log(1+\chi^2(\pi_1\Vert\pi))
\ge \frac{\nu_\beta^2}{4}\|t\|_2^2.
\]
This is a full-array bound; it does not discard edges to an induced matching.

Along the physical interval \(G_s\le G_0\).
CC and the crossing-pairing bound therefore give, for all real finite upper \(U,V\),
\[
|K_{UV}(1)-K_{UV}(0)|
\le\sum_{e=\{i,j\}}t_e
\{b_i(U)b_j(V)+b_j(U)b_i(V)\},
\]
where the attachments use the original two-point function and absolute source coefficients.
Under \(E_\Delta\), full-plane \(\ell^4\) summation yields
\[
|K_{U_aV_a}(1)-K_{U_aV_a}(0)|
\le C a^{2\Delta-1}\|t_a\|_2
\le \frac{2C}{\nu_\beta}a^{2\Delta-1}\sqrt{D_{t_a}}.
\]
No restriction is placed on the changing finite support's location or size.

A positive-source MGF comparison, followed by coefficientwise positivity of zero-field spin-monomial increments, extends this same rate to every fixed finite complex Schwartz-source compact and every fixed mixed moment.
Sources in this transform assertion may cross the plane.
No complex-field correlation inequality is used.

Bounded actual \(\chi^2\) therefore forces this finite response to vanish.
Conversely, a fixed positive response would require
\[
D_{t_a}\ge c\,a^{2-4\Delta};
\]
this diverges when \(\Delta>1/2\).
It is a necessary cost, not a constructed response or a sharp thermal exponent.

Complete proof: [local-plane-response.md](../work/local-plane-response.md).  
Complete noncontributor review: [review-local-plane-response.md](../work/review-local-plane-response.md).

## 4. A support-uniform strengthening window and complete field transfer

For finite nonnegative NN plane strengthening \(r\), let
\[
S_P=\left(\sum_{z\in P}G(0,z)^2\right)^{1/2},\quad
L_r=2\sqrt2\|r\|_2,\quad q_r=S_PL_r.
\]
The unpaid envelope \(E_\Delta\), \(\Delta>1/2\), makes \(S_P\) finite.

The new operator step is
\[
A_r:\ell^4(P)\longrightarrow\ell^{4/3}(P),\quad
\|A_r\|\le L_r,\qquad
\|G_PA_r\|_{4\to4}\le q_r.
\]
It pays the actual finite-volume nonzero spectrum needed in the inherited TSc Riccati comparison.
For \(q_r\le q_0<1\), the resulting finite perturbation satisfies
\[
\sup_{z\in K}
\left|E_{\mu_r}e^{\sum_jz_j\Phi_a(f_j)}
-E_\mu e^{\sum_jz_j\Phi_a(f_j)}\right|
\le C_{K,f,q_0}a^{2\Delta-1}\|r\|_2
\]
for every fixed finite real Schwartz family and compact \(K\subset\mathbb C^m\).
All fixed mixed moments obey the same rate.

A fixed-Schwartz-seminorm second-moment bound and an explicit compact negative-Hermite-space argument prove uniform strong-\(\mathcal S'\) tightness.
The original and perturbed families have the same subsequential laws, and any subsequently proved full original law is preserved.
This does not select or construct that original limit.

With the stricter \(2q_r<1\), the true doubled likelihood obeys
\[
\log(1+\chi^2(\mu_r\Vert\mu))
\le
\frac{4S_P^2\|r\|_2^2}{(1-q_r)(1-2q_r)}.
\]
For \(O(a^{-2})\) edges in a physical plane patch, amplitudes of order \(a\) at a sufficiently small fixed \(\ell^2\) budget have bounded likelihood cost and vanishing bulk-field effects.
The sufficient resolvent threshold is not asserted to be a phase-transition threshold.

A signed finite endpoint-preserving perturbation is bracketed between its positive strengthening and negative weakening envelopes, giving fixed-source transform and moment transfer under the stated two budgets.
The complete strong-\(\mathcal S'\) claim is proved in the strengthening theorem; it is not attributed to the weakening manuscript or silently enlarged to a signed-likelihood theorem.

Complete proof: [surface-resolvent-window.md](../work/surface-resolvent-window.md).  
Complete noncontributor review: [review-surface-resolvent-window.md](../work/review-surface-resolvent-window.md).

## Review, formation and preservation

| Body | Contributor | Complete noncontributor reviewer | Adopted body |
|---|---|---|---|
| PO | root; audit_response | audit_scale | v1, `33db0e6c1e14daf113b321f090b9346ea5a8e2f7` |
| DR | root's question/scope contribution; audit_geometry | audit_response | corrected v2, `01372e4e49b8c54ce205ad510bd96064ff9000af` |
| LPR | root; audit_scale | audit_geometry | v1, `12a4cd3bc347641522f3063609d87b4e2466a55e` |
| SR | root; credited positive-source MGF contribution from audit_scale | audit_geometry | v1, `234cbc45f0e755bf0035b304e54778849f8b6a5d` |

All four reviews are PASS for exactly the listed statements and hypotheses, and were actually read and accepted by the corresponding author.
DR retains its v1-to-v2 delimiter correction and zero-variance scope repair in its handoff and review.
The other three mathematical bodies were unchanged after review.
Frozen author headers retain their historical “review pending” label; the complete review and this adoption table determine final status.

No new mathematical program, enumeration, simulation, symbolic proof or old-checker rerun supplied evidence.
The finite examples are algebraic calculations in the manuscripts.
Metadata scripts computed file identity only.

The [source record](../input/source-015.json),
[manifest](manifest-015.json), and
[formation record](../msg/batch015-formation.md)
separate original sources, read scope, contributors, independent review and publication scope.
Every previous own-unit blob except the navigation index is retained; the historical README tail is retained exactly.
The publication operation overlays only an explicit own-unit file list on the latest remote tree and uses a checked, non-forced main update.
The later receipt records the actual commit and any sparse Forum communication.

## Remaining original problem and next question

The batch still does not prove the original fixed power, its nonzero amplitude, a full-real-mesh unique limit, a positive normalized non-Gaussian witness, or the complete OS/Möbius conclusion.
The audited units also leave these joint requirements open.
The strongest relevant original non-Gaussian exponent restriction recorded in the audit is the necessary interval \(1/2<\Delta<3/4\); it is not an exponent determination.

For this unit's route, a positive finite or stopped reveal witness remains useful even without complete exhaustion.
After the present author freezes, a new finite antisymmetric boundary-field comparison was identified as a candidate to control the retained reveal residual by the original plus-boundary magnetization.
That new proof and its review belong to the next natural batch; no such conclusion is imported into the four frozen bodies above.
