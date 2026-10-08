# A global cubic-norm budget for the original response

Research date: 2026-10-08. The original logarithmic bond-response field belongs to \(\ell^3\) on the entire cubic lattice, with a bound controlled by the actual entropy of its positive source parity law. The same bound controls the spatial field of pair-energy covariance products appearing in the exact quartic identity. At the critical endpoint,

\[
\left\|\bigl(\partial_{J_e}\log D_R\bigr)_{e\in E(\mathbb Z^3)}\right\|_3
\le C\log R,
\qquad
\left\|(B_{R,e})_{e\in E(\mathbb Z^3)}\right\|_3
\le CD_R\log R.
\tag{1}
\]

These are global spatial bounds, including edges outside the thermal window. They yield a collective lower certificate for \(D_R\), but no polynomial collar response follows without a lower estimate for the covariance-product field. The source profiles, normalization, collar and staircase remain unchanged.

## Actual source and response field

Use the original source law and [thermal path](../work/parity-response-control.md#original-quantity):

\[
J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\qquad
0\le s\le\beta_c/2,
\qquad u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}.
\tag{2}
\]

At one fixed parameter, write \(D_R>0\) for the original mixed fourth deficit, \(\bar c_R=D_R/(2A_R)\), \(\pi\) for the four-Ising vacuum parity law, and \(\mu_R\) for the positive source parity law. Its vacuum-conditional lift is \(\widehat\mu_R\), with reference \(\mathbb V\). Put

\[
h_R=D(\mu_R\Vert\pi)=D(\widehat\mu_R\Vert\mathbb V),\qquad
\eta_R=\log(1/\bar c_R),\qquad
0\le h_R\le\eta_R.
\tag{3}
\]

The established source bounds are
\(\eta_R(0)\le6\log R+C\) at criticality and
\(\eta_R(u)=\eta_R(0)+L_R(u)\le CR+12\log R+C\) throughout (2). The latter uses the actual fan support theorem; it is not replaced by a logarithmic cooled bound.

Enumerate every unoriented nearest-neighbor edge once. For \(e=uv\), define

\[
\begin{gathered}
G_e=\langle\sigma_u\sigma_v\rangle_J,\qquad
\ell_e=\partial_{J_e}\log D_R\ge0,\qquad
\Delta_e=\mathbb E_{\mu_R}p_up_v-G_e^4\ge0,\\
B_{R,e}=\sum_{\{ij\}\mid\{kl\}}
\operatorname{Cov}_J(M_{i,R}M_{j,R},\sigma_u\sigma_v)
\operatorname{Cov}_J(M_{k,R}M_{l,R},\sigma_u\sigma_v)\ge0.
\end{gathered}
\tag{4}
\]

The sum has three unordered pairings, with the original independently smeared observables. The [exact quartic bond identity](parity-quartic-bond-identity.md) is

\[
\boxed{\Delta_e=G_e^3\ell_e+\frac{G_e^2B_{R,e}}{D_R}.}
\tag{5}
\]

All physical edges, including those outside \(W_R\), have \(J_e\ge\beta_c/2\). Isolated-bond GKS comparison therefore gives
\(G_e\ge t_-:=\tanh(\beta_c/2)>0\) everywhere. Each derivative in (4) is defined by its bounded local spin tilt; no simultaneous infinite coupling change is taken.

## Finite test field

For a nonnegative finitely supported edge field \(d\), use the critical endpoint matrix

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{d_ed_f}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H(d)^2=\operatorname{Tr}P(d)^2,\qquad r(d)=\|P(d)\|_{\rm op}.
\tag{6}
\]

The [replica-product score theorem](../work/spatial-score-concentration.md#product-of-replica-bonds), applied under the actual source lift, gives

\[
\boxed{
0\le\sum_ed_e\Delta_e
\le2H(d)\sqrt{h_R}+r(d)h_R.}
\tag{7}
\]

Indeed the centered product of the four Ising bond variables is \(p_up_v-G_e^4\), and its source-lift mean is exactly \(\Delta_e\). The theorem permits every finite support, shared endpoints, and the critically dominated background in (2). No independence is required under the source lift.

The same spatial theorem supplies one constant \(C_{\rm sc}\), independent of the support and the source, such that

\[
H(d),r(d)\le C_{\rm sc}\|d\|_{3/2}.
\]

Set \(\Lambda(h)=C_{\rm sc}(2\sqrt h+h)\). The two useful finite-test consequences of (5) and (7) are

\[
\sum_ed_e\Delta_e\le\Lambda(h_R)\|d\|_{3/2},
\qquad
\frac1{D_R}\sum_ed_eG_e^2B_{R,e}
\le2H(d)\sqrt{h_R}+r(d)h_R.
\tag{8}
\]

The second inequality retains the exact kernel norms and the true source entropy. The discarded term \(\sum_ed_eG_e^3\ell_e\) is nonnegative by the original response theorem.

## Finite duality and exhaustion

Let \(F\) be a finite edge set and choose \(d_e=\Delta_e^2\mathbf1_F(e)\). Every such coefficient is a deterministic quantity at the fixed background. If \(S_F=\sum_{e\in F}\Delta_e^3>0\), (8) gives
\(S_F\le\Lambda(h_R)S_F^{2/3}\), hence \(S_F^{1/3}\le\Lambda(h_R)\). The zero case is immediate. Exhausting the countable edge set by finite \(F\), monotone convergence proves the actual global bound

\[
\boxed{
\|\Delta\|_{\ell^3(E)}
=\left\|G^3\ell+\frac{G^2B_R}{D_R}\right\|_{\ell^3(E)}
\le\Lambda(h_R).}
\tag{9}
\]

This argument establishes summability rather than presupposing it when optimizing a test field. It uses only finite-support concentration before the monotone exhaustion.

Both summands inside the norm are nonnegative. Consequently

\[
\boxed{
\|\ell\|_3\le t_-^{-3}\Lambda(h_R),\qquad
\|B_R\|_3\le D_Rt_-^{-2}\Lambda(h_R).}
\tag{10}
\]

There is also the joint budget
\(\sum_eG_e^9\ell_e^3+D_R^{-3}\sum_eG_e^6B_{R,e}^3\le\Lambda(h_R)^3\), since \((x+y)^3\ge x^3+y^3\) for nonnegative \(x,y\). Substituting \(h_R(0)\le6\log R+C\) proves (1). At a cooled parameter the valid allowance remains \(\Lambda(h_R(u))\le\Lambda(\eta_R(u))\), with both the actual loss and the separate fan cap retained.

## Collective lower certificate

For \(h_R>0\), the exact finite-test inequality yields

\[
\boxed{
D_R\ge
\sup_{\substack{d\ge0,\ d\ne0\\\operatorname{supp}d\text{ finite}}}
\frac{\sum_ed_eG_e^2B_{R,e}}
{2H(d)\sqrt{h_R}+r(d)h_R}
\ge\frac{\|G^2B_R\|_3}{\Lambda(h_R)}.}
\tag{11}
\]

To verify the second inequality, optimize the \(\ell^{3/2}\) upper envelope for its denominator. On a finite set \(F\), put \(b_e=G_e^2B_{R,e}\) and choose \(d_e=b_e^2\mathbf1_F(e)\). Its numerator is \(\sum_F b_e^3\), and \(\|d\|_{3/2}=(\sum_Fb_e^3)^{2/3}\). Their ratio gives \(\|b\mathbf1_F\|_3/\Lambda(h_R)\); exhaust only after this finite optimization. If \(h_R=0\), (7) forces every \(\Delta_e=0\), so (5) forces \(\ell_e=B_{R,e}=0\); the divided certificate is unnecessary.

At criticality, (11) in particular gives

\[
D_R\ge\frac{c}{\log R}\|B_R\|_3
\qquad\text{for all sufficiently large }R.
\tag{12}
\]

The spatial norm collects many probes. If comparable covariance products occupy \(N\) bonds, it is of order \(N^{1/3}\) times their common size; this can improve a single-bond certificate when that spread is established. No lower bound for \(\|B_R\|_3\), or for such a spread in the original collar, is proved here. The pointwise product lower inequality itself remains the previously proved deletion comparison.

## Spatial consequence and scope

For any \(\lambda>0\), (10) gives a bound on the number of strongly responding physical bonds in the entire lattice:

\[
\boxed{
\#\{e:\ell_e>\lambda\}
\le\frac{t_-^{-9}\Lambda(h_R)^3}{\lambda^3}.}
\tag{13}
\]

At criticality this is \(C(\log R)^3/\lambda^3\), independent of the volume used to inspect the bonds. For a finite edge set \(F\), Hölder also gives \(\sum_{e\in F}\ell_e\le |F|^{2/3}t_-^{-3}\Lambda(h_R)\). Applied to \(W_R\), it recovers the earlier \(CR^2\log R\) critical full-window allowance; (9) is the stronger global spatial statement behind that finite-set bound.

Every source scale and cooling parameter is fixed while the finite-test argument is applied and exhausted. The actual Gibbs and source-parity laws are already defined at that stage. No new infinite Gibbs tilt, field law, or interchange with \(R\to\infty\) is used.

The research lead proposed the weighted covariance-product consequence of the exact bond identity. The bulk-bridge lane derived the global \(\ell^3\) duality, finite optimizing fields, and the spatial counting consequence. The source is a new actual-response budget, not an assertion of a polynomial response floor or nonzero continuum fourth amplitude. The complete proof passed [independent actual-file review](parity-spatial-response-budget-review.md) and is retained in the [canonical global-budget section](../work/parity-spatial-response.md#global-spatial-budget), with tags B1–B13. The source profiles, thermal window, and staircase remain unchanged; no numerical scan was used.
