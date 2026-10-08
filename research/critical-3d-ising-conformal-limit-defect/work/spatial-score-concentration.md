# Spatial energy concentration and source entropy

Research date: 2026-10-08. The weighted positive-propagator method extends from a disjoint row to arbitrary finite edge supports, including shared endpoints. It gives a determinant bound for centered spatial energy insertions at every critically dominated signed background. A discrete potential estimate identifies the three-dimensional \(\ell^{3/2}\) scale. Finite inverse-square budget also gives all real exponential score moments and all finite-order Rényi divergences of the actual complete Gibbs laws.

The original four-replica source lift consequently has an explicit subvolume energy-transport allowance. Its conditional-kernel remainder remains in the thermal identity; no positive fourth-amplitude conclusion is drawn. Outward positive references below are finite-volume auxiliary measures only.

## Endpoint kernel

Let \(\mu_\kappa\) be the actual canonical signed Gibbs law on the cubic lattice, with \(|\kappa_e|\le\beta_c\), and let \(d\) be a real finitely supported edge field. Enumerate the two endpoints of each edge as \(x_e^0,x_e^1\), and put \(a_e=|d_e|\). On the labelled endpoint space \(\{(e,\alpha):a_e>0,\alpha\in\{0,1\}\}\), define

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{a_ea_f}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H(d)^2=\operatorname{Tr}P(d)^2,\qquad
r(d)=\|P(d)\|_{\rm op}.
\tag{1}
\]

Physical vertices shared by several edges have several labels. This is deliberate: \(P(d)\) is a positive semidefinite Gram matrix even with these repetitions. Its entries are nonnegative. Let \(S\) interchange \((e,0)\) with \((e,1)\); it is a nonnegative symmetric orthogonal involution.

Write \(X_d=\sum_ed_e(\sigma_{e_-}\sigma_{e_+}-\mu_\kappa[\sigma_{e_-}\sigma_{e_+}])\). For \(|\lambda|r(d)<1\),

\[
\boxed{
\log\mu_\kappa e^{\lambda X_d}
\le\frac12\sum_{n\ge2}\frac{|\lambda|^n}{n}
\operatorname{Tr}P(d)^n
\le\frac{H(d)^2\lambda^2}{4(1-|\lambda|r(d))}.}
\tag{2}
\]

The first bound is \(-\tfrac12\log\det_2(I-|\lambda|P(d))\), with the second-order regularized determinant. For finite matrices this means \(-\tfrac12\log\det(I-|\lambda|P)-\tfrac12|\lambda|\operatorname{Tr}P\). The zero field has \(X_d=H=r=0\) and is treated separately.

## Finite positive comparison

Work first in a finite free box containing the support. The positive reference has coupling \(\beta_c+s a_e\) on the selected edges and \(\beta_c\) elsewhere. Let \(G_s\) be its spin two-point function and \(P_s\) its endpoint matrix. The coefficient-one [energy product comparison](signed-energy-product.md#theorem), with repeated vertices allowed, gives

\[
0\le P_s'\le P_sSP_s
\quad\hbox{entrywise}.
\tag{3}
\]

Indeed each derivative is a sum over physical edges exactly once. Summing the two endpoint labels on the right gives the two crossed propagator products for that edge. Shared endpoints create no additional interaction or multiplicity factor.

For \(0\le s<\|P_0\|_{\rm op}^{-1}\), the nonnegative Neumann series

\[
Q_s=P_0(I-sSP_0)^{-1}
=P_0^{1/2}(I-sP_0^{1/2}SP_0^{1/2})^{-1}P_0^{1/2}
\tag{4}
\]

solves \(Q_s'=Q_sSQ_s\). The cooperative finite-matrix comparison from [weighted-line-response.md](weighted-line-response.md#finite-positive-comparison) therefore gives \(P_s\le Q_s\) entrywise. Its proof uses only the nonnegative permutation \(S\), not disjointness of the underlying physical vertices.

There is also a useful Loewner bound on the explicit comparator, rather than on the entrywise differential inequality. Since \(-I\le S\le I\),

\[
I-sP_0^{1/2}SP_0^{1/2}\succeq I-sP_0\succ0,
\qquad
0\preceq Q_s\preceq P_0(I-sP_0)^{-1}.
\tag{5}
\]

The inverse order is valid on the full endpoint space even when \(P_0\) has a kernel. Finite eigenvalue monotonicity gives
\(\operatorname{Tr}Q_s^2\le\operatorname{Tr}[P_0^2(I-sP_0)^{-2}]\).

For the signed tilt \(\kappa+\lambda d\), absolute couplings are bounded by this positive reference at \(s=|\lambda|\). Thus

\[
\begin{aligned}
\operatorname{Var}_{\kappa+\lambda d}\!\left(\sum_ed_e\sigma_e\right)
&\le\tfrac12\operatorname{Tr}(P_sSP_sS)
\le\tfrac12\operatorname{Tr}P_s^2\\
&\le\tfrac12\operatorname{Tr}Q_s^2
\le\tfrac12\operatorname{Tr}[P_0^2(I-sP_0)^{-2}].
\end{aligned}
\tag{6}
\]

The first equality underlying the upper bound counts the two Wick crossing products. The second inequality is Hilbert–Schmidt Cauchy–Schwarz, since \(S\) is orthogonal. The next uses entrywise nonnegativity and \(P_s\le Q_s\); it does not infer a Loewner comparison between these two matrices.

The finite positive free propagator is entrywise bounded by \(G_c\). Consequently \(\operatorname{Tr}P_0^n\le\operatorname{Tr}P(d)^n\) for every integer \(n\ge2\), by the closed-walk expansion. Also \(\|P_0\|_{\rm op}\le r(d)\), by replacing a test vector by its absolute value in the Rayleigh quotient of these symmetric nonnegative matrices. Integrating (6) twice along either sign of the tilt, with zero initial centered value and derivative, gives (2) at finite volume. Its geometric-series upper bound follows from \(1/n\le1/2\) and \(\operatorname{Tr}P^n\le r^{n-2}H^2\). Fixed-support canonical local convergence proves (2) in the actual infinite-volume baseline. No infinite outward Gibbs law is used.

## Spatial potential estimate

Enlarge the standing infrared constant so that
\(0\le G_c(x,y)\le K/(1+\|x-y\|_\infty)\), including \(x=y\). Define the incident coefficient mass

\[
b(x)=\sum_{e\ni x}a_e.
\tag{7}
\]

Let \(L\) map an endpoint-labelled vector \(v\) to the physical vector \((Lv)(x)=\sum_{(e,\alpha):x_e^\alpha=x}\sqrt{a_e}\,v_{e\alpha}\). Then \(P=L^*G_cL\) and \(LL^*=\operatorname{diag}b\). Hence the nonzero eigenvalues of \(P\) equal those of
\(B=\operatorname{diag}(\sqrt b)G_c\operatorname{diag}(\sqrt b)\), and

\[
H(d)^2=\sum_{x,y}b(x)b(y)G_c(x,y)^2.
\tag{8}
\]

For completeness, the two discrete potential estimates used here are

\[
\left\|\sum_y\frac{f(y)}{(1+\|x-y\|_\infty)^2}\right\|_3
\le C\|f\|_{3/2},\qquad
\left\|\sum_y\frac{f(y)}{1+\|x-y\|_\infty}\right\|_6
\le C\|f\|_{6/5}.
\tag{9}
\]

These need only nonnegative finite \(f\); absolute values cover signed inputs. Here is a proof rather than an additional imported hypothesis. For the kernel \((1+|x-y|)^{\alpha-3}\), with \((\alpha,p)=(1,3/2)\) or \((2,6/5)\), let \(F=\|f\|_p\) and \(M=\mathsf Mf(x)\), where \(\mathsf M\) is the centered cube maximal function. If \(M=0\), the sum vanishes. Otherwise \(0<M\le F\). For any radius \(L\ge1\), dyadic inner shells give a bound \(CL^\alpha M\); Hölder and dyadic outer shells give \(C F L^{\alpha-3/p}\). Choose \(L=(F/M)^{p/3}\ge1\). The sum is at most

\[
C F^{\alpha p/3}M^{1-\alpha p/3}.
\tag{10}
\]

The established [maximal estimate](local-vacuum-entropy.md#summation-and-scope) holds for every \(p>1\). Raising (10) to \(q\), where \(1/q=1/p-\alpha/3\), gives exponent \(p\) on \(M\); summing proves (9), with constants independent of support.

The first estimate in (9) and Hölder apply to (8). For the operator norm, if \(\|v\|_2=1\), then \(\|\sqrt b\,v\|_{6/5}\le\|\sqrt b\|_3=\|b\|_{3/2}^{1/2}\). The second estimate in (9) and duality bound its quadratic form. Thus

\[
\boxed{
H(d)\le CK\|b\|_{3/2},\qquad
r(d)\le CK\|b\|_{3/2},\qquad
\|b\|_{3/2}\le C\|d\|_{\ell^{3/2}(E)}.}
\tag{11}
\]

For the last inequality use the degree bound six and count each edge twice. The two norm estimates have the same power but retain different exact kernel norms in (2).

The inverse-square budget \(\mathcal Q(d)\) in [bulk-coupling-information.md](bulk-coupling-information.md#coupling-field-and-quadratic-budget) also gives
\(H(d)^2\le C_K\mathcal Q(d)\), including shared or coincident endpoints. Conversely no operator-norm decay follows merely from a bounded \(\ell^{3/2}\) norm. In a diameter-\(R\) window of \(O(R^3)\) edges with coefficients bounded by a fixed constant, both \(H\) and \(r\) are at most \(CR^2\). This is a concentration allowance, not a matching variance exponent.

## Concentration and entropy transport

Chernoff optimization of the second bound in (2) gives

\[
\boxed{\mu_\kappa(|X_d|>H(d)\sqrt t+r(d)t)\le2e^{-t},\qquad t>0.}
\tag{12}
\]

Indeed (2) is the subgamma bound with variance parameter \(H^2/2\) and scale \(r\); substituting \(\lambda=2\sqrt t/(H+2r\sqrt t)\) gives either one-sided estimate.

For any probability \(\nu\ll\mu_\kappa\) with relative entropy \(h=D(\nu\Vert\mu_\kappa)<\infty\), the entropy variational inequality and optimization in \(0<\lambda<r^{-1}\) give

\[
\boxed{|\nu X_d|\le H(d)\sqrt h+r(d)h.}
\tag{13}
\]

This can be proved first for bounded scores, as here, by Jensen applied to the normalized exponential density. For \(k\) independent copies of \(\mu_\kappa\), their summed centered score has the same scale \(r\) and variance parameter \(kH^2/2\). Thus a law \(\nu\) of the full \(k\)-replica configuration satisfies

\[
\left|\nu\sum_{j=1}^kX_d^{(j)}\right|
\le\sqrt{k}\,H(d)\sqrt{D(\nu\Vert\mu_\kappa^{\otimes k})}
+r(d)D(\nu\Vert\mu_\kappa^{\otimes k}).
\tag{14}
\]

No independence is required under \(\nu\).

## Product of replica bonds

There is a separate consequence for a product, rather than a sum, of replica bond variables. Let \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\) in \(k\) independent copies of the same actual baseline, and put \(m_e=\mu_\kappa\sigma_e\). For a finite real edge field \(d\), define

\[
Z_d^{(k)}=\sum_ed_e\left[\prod_{j=1}^kY_e^{(j)}-m_e^k\right].
\tag{14a}
\]

Its exact telescoping decomposition is

\[
Z_d^{(k)}=\sum_{j=1}^k
\sum_e d_e\left(\prod_{i<j}Y_e^{(i)}\right)m_e^{k-j}
(Y_e^{(j)}-m_e).
\tag{14b}
\]

Given the preceding replicas, the \(j\)-th inner sum is a centered single-replica score with real coefficients \(d_e^{(j)}\) of magnitude at most \(|d_e|\). Its endpoint kernel is entrywise bounded by \(P(d)\), so all its trace powers and its operator norm have the corresponding bounds. Equation (2) applies conditionally with one common deterministic upper envelope. Integrate the last replica, then the next to last, and continue. For real \(\lambda\) with \(|\lambda|r(d)<1\), this proves

\[
\boxed{
\log\mu_\kappa^{\otimes k}e^{\lambda Z_d^{(k)}}
\le\frac{k}{2}\sum_{n\ge2}\frac{|\lambda|^n}{n}\operatorname{Tr}P(d)^n
\le\frac{kH(d)^2\lambda^2}{4(1-|\lambda|r(d))}.}
\tag{14c}
\]

In particular, for any full-replica law \(\nu\) of finite relative entropy \(h\) to \(\mu_\kappa^{\otimes k}\),

\[
\boxed{|\nu Z_d^{(k)}|\le\sqrt{k}\,H(d)\sqrt h+r(d)h.}
\tag{14d}
\]

For \(k=4\), \(\prod_jY_e^{(j)}=p_{e_-}p_{e_+}\), where \(p_x\) is the four-replica site parity. This is an actual parity-bond energy estimate. It assumes no FKG property of the parity measure and does not yet identify that score with a derivative of the original fourth deficit.

## Infinite spatial score and likelihood

Suppose \(\mathcal Q(d)<\infty\). The inverse-square covariance comparison constructs the centered score as the \(L^2(\mu_\kappa)\) limit of finite edge truncations. Equation (8) defines a positive Hilbert–Schmidt endpoint operator, by the bound following (11); its finite compressions have no larger norm or trace powers. Fatou along an almost-sure subsequence proves (2) for the infinite score whenever \(|\lambda|r(d)<1\), interpreting its regularized determinant through the convergent series. The same argument gives (12).

In fact the infinite score has every real exponential moment:

\[
\boxed{\mu_\kappa e^{\Lambda|X_d|}<\infty\quad\hbox{for every finite }\Lambda>0.}
\tag{15}
\]

To prove this, split off a finite head; its centered score is bounded. The tail has \(\mathcal Q\) tending to zero, hence \(H\to0\) and \(r\to0\). Apply (2) to both signs at the prescribed \(\Lambda\). For any fixed larger exponential parameter, the same head bounds all truncations, and their remaining tails have uniformly bounded exponential moments. Consequently truncation scores converge with all finite exponential weights, and \(z\mapsto\mu_\kappa e^{zX_d}\) is entire. Zero-freeness outside a local neighborhood is not asserted.

If also \(|\kappa_e+d_e|\le\beta_c\), the [spatial information theorem](bulk-coupling-information.md#infinite-quadratic-budget-change) already identifies finite-support Gibbs tilts with the actual canonical endpoint law in total variation. The exponential uniform integrability just proved identifies its density explicitly:

\[
R=\frac{d\mu_{\kappa+d}}{d\mu_\kappa}
=\frac{e^{X_d}}{\mu_\kappa e^{X_d}},\qquad
\mu_\kappa R^p<\infty\quad(p\in\mathbb R).
\tag{16}
\]

For example, for any prescribed exponent choose a finite head so that a slightly larger exponential parameter lies in the tail radius; the bounded head and (2) give uniform integrability before passing the finite density. Both orientations of Rényi divergence therefore exist at every finite positive order, including relative entropy. For \(\alpha\ne1\) the expressions are

\[
D_\alpha(\mu_{\kappa+d}\Vert\mu_\kappa)
=\frac{\log\mu_\kappa R^\alpha}{\alpha-1},\qquad
D_\alpha(\mu_\kappa\Vert\mu_{\kappa+d})
=\frac{\log\mu_\kappa R^{1-\alpha}}{\alpha-1}.
\tag{17}
\]

Finiteness at order one follows from the existing entropy theorem or from (15). This is a sufficiency result under finite \(\mathcal Q\), not a classification of the unresolved region \(\mathcal S<\infty=\mathcal Q\).

## Original four-replica thermal source

Apply (14) to the positive source lift of [charged-cut-parity-response.md](charged-cut-parity-response.md#thermal-energy-interface). For the finite original window \(W_R\), let \(d_e=a_e(u)\mathbf1_{W_R}\), with \(a_e(u)=\tanh J_e(u)/(1-\tanh^2J_e(u))\), and write \(H_u=H(d)\), \(r_u=r(d)\). These rates are bounded by \(a_c\), so \(H_u,r_u\le CR^2\). Let \(h_R(u)\) be the relative entropy of the positive lift with respect to the actual four-replica vacuum at the same cooled parameter. The established source bound is

\[
h_R(u)\le H_R^{\rm src}(u):=
\log\frac{2A_R}{D_R(0)}+L_R(u),\qquad
H_R^{\rm src}(0)\le6\log R+C.
\]

The actual cooled vacuum remains critically dominated. Its four copies therefore obey (14), giving

\[
\boxed{
\left|\mathbb E_{\widehat\mu_{R,u}}\mathcal E_{W_R}^{(4)}
-\mathbb E_{\mathbb V_u}\mathcal E_{W_R}^{(4)}\right|
\le2H_u\sqrt{H_R^{\rm src}(u)}+r_u H_R^{\rm src}(u).}
\tag{18}
\]

At the critical endpoint this is \(O(R^2\log R)\), improving the elementary volume allowance \(O(R^3)\) for this energy term. Equation (18) is not a bound on the full logarithmic fourth-deficit derivative: its exact identity still adds \(\mathbb E_{\mu_{R,u}}[-\partial_u\log P_R]\). The cooled upper budget still contains the unknown thermal loss \(L_R(u)\). No sign, cancellation, macroscopic lower bound, or critical exponent is obtained by omitting either quantity.

## Review status

The row propagation comparison is an inherited proved mechanism. The new steps are its arbitrary-support endpoint bookkeeping, the determinant refinement, the spatial potential estimates, complete-law exponential integrability, and the four-replica energy interface. The core equations (1)–(18) passed the [independent actual-file audit](../msg/spatial-score-concentration-review.md), including the explicit nonnegative comparison domain and finite-to-critical radius comparison. The bulk-bridge lane subsequently proposed the replica-product extension; the research lead independently reconstructed its telescoping conditional-MGF proof before writing (14a)–(14d). The separate [addendum audit](../msg/spatial-score-concentration-review.md#replica-product-addendum) passed those four formulas, their explicit real-parameter domain, and the disclosed provenance. The research lead read both complete reviews. No old numerical verification or continuum completion is claimed.

The [complete source](../msg/spatial-score-concentration.md) is preserved here with destination-relative links and no mathematical change. The [canonical comparison and historical-pointer audit](../msg/spatial-score-concentration-review.md#canonical-promotion-audit) passed, including the finite-support scope of replica-product transport.
