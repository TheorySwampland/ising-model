# Source displacement by a bond defect

Written 2026-10-02. A finite change of one bond incident to an insertion acts, to first order, as a universal fractional displacement of that insertion in the moment-to-Wick ratio \(r_A=g_A/W_A\). A bond macroscopically separated from every insertion has a smaller effect: a perturbation with bounded total coupling variation changes that ratio and the normalized separated moments by \(O(a^{2\Delta})\), hence by \(o(a)\) when \(\Delta>1/2\).

These conclusions retain the scaling hypotheses of [current source transport](current-source-transport.md). They do not prove that the limit exists. The incident-defect first-order limit uses the proved derivative theorem only on coordinate-generic compact sets. The remote-defect estimate and the comparison between a source-current response and a true coupling response hold on every separated compact set. Their error can therefore also be removed in the previously proved weak Ward formula.

The distinction between a local response and a macroscopic sum remains essential. The absolute remote bound has a precise summability threshold; it does not control a sheet or volume of order-one coupling changes. No special-conformal cancellation, stress tensor, or entropy upper bound follows here.

The subsequent [annular information theorem](annular-bond-information.md) proves that bounded total coupling perturbations become undetectable through countably many noisy outward scales of a fixed probe, with an unconditional rate for the actual variance normalization. It still keeps the coupling budget fixed and does not compare Kelvin-deformed graphs. The [raw local-vector dichotomy](local-vector-contact.md) also rules out a nonzero dimension-two field from a fixed local even observable under the stated power bound; it does not exclude renormalized or mesh-dependent virial insertions.

## Finite reweighting

On a finite zero-field ferromagnetic graph, let

\[
g_B=\left\langle\sigma_B\right\rangle,
\qquad \sigma_B=\prod_{x\in B}\sigma_x,
\qquad G_{xy}=g_{\{x,y\}}.
\]

Take \(A=\{x_1,\ldots,x_n\}\) with \(n=2m\) distinct labels and positive correlations. Write

\[
W_A=\sum_{\pi\in\mathcal P_2(n)}
\prod_{\{j,k\}\in\pi}G_{x_jx_k},
\qquad r_A=\frac{g_A}{W_A},
\qquad
\lambda_\pi=\frac{\prod_{\{j,k\}\in\pi}G_{x_jx_k}}{W_A}.
\tag{1}
\]

Changing only the coupling of \(e=\{u,v\}\) from \(J_e\) to \(J_e+\delta\ge0\) gives the exact spin reweighting

\[
t=\tanh\delta,\qquad D=1+tG_{uv},
\qquad
g_B^\delta=\frac{g_B+t g_{B\triangle\{u,v\}}}{D}.
\tag{2}
\]

Indeed \(e^{\delta\sigma_u\sigma_v}=\cosh\delta\,[1+t\sigma_u\sigma_v]\). This proof allows either sign of \(\delta\), subject to the ferromagnetic endpoint condition. For every finite \(\delta\), \(D\ge1-|t|>0\).

Put \(R_B=g_{B\triangle\{u,v\}}/g_B\). Whenever the perturbed Wick denominator is positive,

\[
\boxed{
\frac{r_A^\delta}{r_A}
=\frac{(1+tR_A)D^{m-1}}
{\displaystyle\sum_\pi\lambda_\pi
\prod_{\{j,k\}\in\pi}(1+tR_{\{x_j,x_k\}})}.
}
\tag{3}
\]

Formula (2), rather than a ratio, is used if an intermediate correlation vanishes. The application starts from strictly positive nearest-neighbor couplings, where all baseline correlations in (1) and (3) are positive; the asymptotic estimates below also ensure positivity of the needed perturbed denominators.

## Separated scaling hypothesis

Set \(z_i=ax_i\), fix \(\Delta\in(1/2,1)\), and retain the full-law and all-moment scaling limit used in the [source transport note](current-source-transport.md#weak-conformal-limit), with normalization \(c a^{3-\Delta}\) and covariance \(A_0|z-w|^{-2\Delta}\), \(c,A_0>0\). Define

\[
S_{n,a}=c^na^{-n\Delta}g_A,
\qquad W_{n,a}=c^na^{-n\Delta}W_A,
\qquad r_{n,a}=\frac{S_{n,a}}{W_{n,a}}=r_A.
\tag{4}
\]

The pointwise hierarchy theorem and the pairing inequality give locally uniform convergence to \(S_n,W_n\) on the configuration space of distinct points. On each fixed separated compact set,

\[
c_K a^{n\Delta}\le g_A\le C_K a^{n\Delta},
\qquad c_K a^{n\Delta}\le W_A\le C_K a^{n\Delta}.
\tag{5}
\]

The lower bound follows from GKS, using one fixed pairing and the strictly positive Riesz limit of each pair. The upper bound follows from the pairing inequality. The same bounds apply to any even subset of the labels, with its corresponding cardinality; the empty correlation equals one.

For the estimates below, lattice bond endpoints other than insertion neighbors range over a fixed macroscopic compact set and remain at distance at least \(\eta>0\) from every insertion. Source tuples also range over a fixed separated compact set. These conditions ensure uniform two-point estimates for every source-to-bond correlation used below. No uniform estimate for bond locations escaping to infinity is inferred from local convergence.

A compact set is coordinate-generic if all labels have distinct projections in each coordinate. On such a set, the [generic first-derivative theorem](current-source-transport.md#generic-first-derivative) gives convergence of the forward, backward, and central lattice differences of \(S_{n,a}\), \(W_{n,a}\), and their positive quotient. The limiting derivatives are rate-free. That theorem is used only for the explicit first-order incident-defect limits below.

All infinite-volume statements first exhaust the lattice by free boxes at fixed \(a\), insertion tuple, and finite perturbation. Finite spin reweighting defines the perturbed state from the prescribed critical free state. No convergence of an infinite current connection event is needed.

## Incident defect

Take \(e=\{x_i,y\}\), \(y=x_i\pm e_\mu\), and let \(A'\) replace \(x_i\) by \(y\). A prime on \(g_A,W_A,r_A\) means this source replacement in the original, unperturbed model. For each pairing, call its unique pair containing \(i\) active, and its other \(m-1\) pairs spectators.

For a spectator \(\{j,k\}\), the four labels \(x_j,x_k,x_i,y\) are distinct. GKS and the four-spin pairing bound give

\[
\begin{aligned}
R_{\{x_j,x_k\}}&=G_{x_iy}+d_{jk,e},\\
0\le d_{jk,e}
&=\frac{\operatorname{Cov}(\sigma_{x_j}\sigma_{x_k},
\sigma_{x_i}\sigma_y)}{G_{x_jx_k}}\\
&\le\frac{G_{x_jx_i}G_{x_ky}+G_{x_jy}G_{x_kx_i}}
{G_{x_jx_k}}
\le C_K a^{2\Delta}.
\end{aligned}
\tag{6}
\]

No estimate on the short correlation \(G_{x_iy}\) is required. If \(\delta\) ranges over a fixed compact subset of \([-\beta_c,\infty)\), \(D\) is uniformly positive. Expanding the finitely many spectator factors in (3) and keeping the active factor exact gives

\[
\frac1{D^{m-1}}\sum_\pi
\prod_{\{j,k\}\in\pi}
\left(G_{x_jx_k}+t g_{\{x_j,x_k\}\triangle e}\right)
=W_A+tW_A'+O_K(W_Aa^{2\Delta}).
\tag{7}
\]

Here \(B\triangle e\) abbreviates \(B\triangle\partial e\). For the active pair, its toggled correlation is exactly the shifted two-point function; summing its contribution over the original pairings gives \(W_A'\). Uniform covariance convergence makes every active shifted-to-unshifted ratio bounded and tending to one, which controls the expansion also for negative \(t\).

Since \(W_A'/W_A\to1\), the denominator \(W_A+tW_A'\) is bounded below by a positive constant times \(W_A\), uniformly over the stated \(\delta\)-range for small \(a\). Equations (2) and (7) therefore prove

\[
\boxed{
r_A^\delta
=\frac{W_A r_A+tW_A' r_A'}{W_A+tW_A'}
+O_K(a^{2\Delta}),
}
\tag{8}
\]

and hence

\[
r_A^\delta-r_A
=\frac{tW_A'}{W_A+tW_A'}(r_A'-r_A)
+O_K(a^{2\Delta}).
\tag{9}
\]

The rational expression in (8) is an affine combination, not necessarily a positive mixture when \(\delta<0\). Its denominator remains positive. This avoids attributing a probabilistic interpretation to a negative coefficient.

On a coordinate-generic compact set, the first-derivative theorem now yields

\[
\boxed{
\frac{r_A^\delta-r_A}{a}
\longrightarrow
\pm\kappa_\delta\,\partial_{i\mu}r_n(z),
\qquad
r_n=\frac{S_n}{W_n},
\qquad
\kappa_\delta=\frac{\tanh\delta}{1+\tanh\delta}
=\frac{1-e^{-2\delta}}2.
}
\tag{10}
\]

Convergence is locally uniform in the source tuple and uniform for \(\delta\) in the stated compact range. The sign is that of the source displacement. The explicit spectator error after division by \(a\) is \(O(a^{2\Delta-1})\); the derivative convergence has no stated rate. At \(n=2\), \(r_{2,a}=1\), and the conclusion is identically zero. The displacement law is for \(r_A\): by (2), the normalized moment \(S_{n,a}\) itself also acquires the generally nonunit zeroth-order factor \((1+t)/(1+tG_{x_iy})\), which cancels in the ratio.

Equation (10) is a first-order statement about one defect. It does not assert cancellation for two finite defects placed on opposite bonds at the same source. Their joint reweighting introduces an additional local spin product, for which (6) alone supplies no first-order fusion estimate.

## Coupling response

At the unperturbed coupling \(\beta_c\), define the true logarithmic response to one bond by

\[
T_e=\beta_c\,\partial_{J_e}\log\frac{g_A}{W_A}.
\tag{11}
\]

The derivative holds every other coupling fixed. Let \(n\) denote a current with all sources \(A\), let the Wick law choose \(\pi\) with the original weights \(\lambda_\pi\) and then independent pair currents, and let \(n^{(0)}\) be a sourceless current. The source-factorial identity gives

\[
\boxed{
T_e=\mathbb E^A n_e
-\mathbb E^{\mathrm W}\sum_{\{j,k\}\in\pi}n_e^{jk}
+(m-1)\mathbb E^\varnothing n_e.
}
\tag{12}
\]

Indeed \(\partial_{J_e}\log g_B=R_B-G_{uv}\), while differentiating \(\log W_A\) gives the \(\lambda_\pi\)-average of the derivatives of all its pair factors. Formula (12) contains the total pair-current occupation and \(m-1\) vacuum copies; an active-pair occupation alone is not a coupling derivative.

For an incident edge define the active response used in the previous source-transport identity by

\[
q_{i,e}=\mathbb E^A n_e
-\mathbb E^{\mathrm W}n_e^{\mathrm{active}(i)}.
\]

Then (6) and (12) give the exact comparison and its bound:

\[
\boxed{
q_{i,e}=T_e+\mathcal R_{i,e},
\qquad
\mathcal R_{i,e}
=\beta_c\sum_\pi\lambda_\pi
\sum_{\{j,k\}\in\pi\text{ spectator}}d_{jk,e},
\qquad
0\le\mathcal R_{i,e}\le C_Ka^{2\Delta}.
}
\tag{13}
\]

In particular, for a smooth bounded vector field on the source region, set

\[
\mathcal T_v^a=\sum_{i,\mu}v_\mu(z_i)
\left(T_{\{x_i,x_i+e_\mu\}}-T_{\{x_i,x_i-e_\mu\}}\right).
\tag{14}
\]

The response \(q_v^a\) of the source-transport note satisfies

\[
\boxed{
q_v^a=\mathcal T_v^a+O_K(a^{2\Delta}),
\qquad
\frac{q_v^a-\mathcal T_v^a}{a}=O_K(a^{2\Delta-1})\to0.
}
\tag{15}
\]

This error bound holds on all separated compact sets, without coordinate genericity. Thus the previously proved weak identity becomes

\[
\boxed{
\langle L_{v_b}S_n,F\rangle
=\frac1{2\beta_c}\lim_{a\downarrow0}a^{3n-1}
\sum F\,S_{n,a}\,\mathcal T_{v_b}^a,
}
\tag{16}
\]

for every separated compact product test \(F\) and special-conformal vector field \(v_b(z)=2(b\cdot z)z-|z|^2b\). Uniform bounds on \(S_{n,a}\) make the accumulated replacement error \(O(a^{2\Delta-1})\). The weak limit exists by the already established Ward formula; (16) does not say that it vanishes. On coordinate-generic compact sets only, the pointwise counterpart is

\[
\frac{\mathcal T_v^a}{a}
\longrightarrow2\beta_c\sum_i v(z_i)\cdot\nabla_i\log r_n.
\tag{17}
\]

## Remote covariance bound

For any even set \(B\) and \(b\in B\), the anchored pairing inequality is

\[
g_B\le\sum_{c\in B\setminus\{b\}}G_{bc}\,g_{B\setminus\{b,c\}}.
\tag{18}
\]

Here is a direct current proof. In two currents with sources \((B,\varnothing)\), the union component of \(b\) contains another vertex of \(B\), since every union component contains an even number of sources. The switching lemma gives

\[
G_{bc}g_{B\setminus\{b,c\}}
=g_B\,\mathbb P^{B,\varnothing}(b\longleftrightarrow c).
\]

Summing over \(c\ne b\) proves (18). Zero correlations and zero couplings follow by continuity, or by using the unnormalized current sums.

Let \(u,v\notin A\), \(u\ne v\). Apply (18) first with anchor \(u\) in \(A\cup\{u,v\}\). Keep the term pairing \(u\) with \(v\), and apply (18) with anchor \(v\) to each remaining term. Subtracting \(G_{uv}g_A\), and using GKS for the lower bound, proves

\[
\boxed{
0\le\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)
\le\sum_{i\ne j}
G_{ux_i}G_{vx_j}\,g_{A\setminus\{x_i,x_j\}}.
}
\tag{19}
\]

The sum is over ordered distinct insertion labels. For \(n=2\), its two terms are the usual four-spin covariance bound. For a remote nearest-neighbor edge, (5) and the source-to-bond two-point estimates give

\[
\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)
\le C_Ka^{(n+2)\Delta},
\qquad
0\le\partial_{J_e}\log g_A\le C_Ka^{2\Delta}.
\tag{20}
\]

The same estimate for each pair factor gives

\[
\boxed{|T_e|\le C_Ka^{2\Delta}}
\quad\text{for every remote bond in the specified compact region.}
\tag{21}
\]

The difference defining \(T_e\) need not have a sign. Positivity has only been used for each individual covariance before subtraction.

## Bounded remote perturbation

Let \(E_a\) be a finite collection of remote nearest-neighbor bonds as specified after (5). Its cardinality may depend on \(a\). Change their couplings by \(\delta_e\), assume

\[
\beta_c+\delta_e\ge0,
\qquad \sum_{e\in E_a}|\delta_e|\le L,
\tag{22}
\]

where \(L\) is fixed. Denote perturbed correlations by \(\widetilde g_B\).

A uniform comparison along the interpolation \(J_e(s)=\beta_c+s\delta_e\), \(0\le s\le1\), follows from GKS and positive coupling changes. For any even \(B\), compare \(J(s)\) to the model with couplings \(\beta_c+\delta_e^+\). Along the latter increasing path, the elementary current occupation bound gives

\[
0\le\partial_{J_e}\log g_B
=\frac{g_{B\triangle\partial e}}{g_B}-G_{uv}
\le\coth J_e\le\coth\beta_c.
\]

Consequently,

\[
\boxed{
0\le g_B^{J(s)}
\le e^{L\coth\beta_c}g_B^{\mathrm{base}}
\quad(0\le s\le1).
}
\tag{23}
\]

This comparison applies to all even sets, including two-point functions whose labels are bond endpoints. It is obtained from correlation monotonicity and a logarithmic derivative bound. Bounded comparison of spin-measure densities alone would not compare expectations of the signed variable \(\sigma_B\).

Apply (19) at each \(J(s)\), and use (23) on its three factors. The baseline bounds yield a uniform estimate

\[
\left|\frac{d}{ds}g_A^{J(s)}\right|
\le\sum_e|\delta_e|
\operatorname{Cov}_{J(s)}(\sigma_A,\sigma_u\sigma_v)
\le C_{K,L}a^{(n+2)\Delta}\sum_e|\delta_e|.
\tag{24}
\]

Integrating and dividing by the baseline lower bound in (5) gives

\[
\frac{\widetilde g_A}{g_A}=1+O_{K,L}(a^{2\Delta}).
\]

The same argument for every source pair controls each Wick factor. Therefore

\[
\boxed{
\frac{\widetilde g_A}{g_A}=1+O_{K,L}(a^{2\Delta}),
\qquad
\frac{\widetilde W_A}{W_A}=1+O_{K,L}(a^{2\Delta}),
\qquad
\widetilde r_A-r_A=O_{K,L}(a^{2\Delta})=o(a).
}
\tag{25}
\]

The proof is first finite-volume. For fixed \(a\), finite local reweighting and free-box exhaustion pass its correlation identities and inequalities to the prescribed critical state. The baseline upper estimates needed in (24) hold uniformly in free boxes because their correlations are bounded by the infinite critical correlations. Division by the positive baseline lower bound is performed after exhaustion. Thus no lower estimate uniform in small boxes is required.

This is a conditional universality statement for the separated moment ratios and normalized separated moments under a bounded remote perturbation. It does not by itself establish a new field-law limit, a contact estimate for overlapping tests, or invariance under a perturbation touching an insertion.

## Summation limit

For linear responses under the original, unperturbed critical law, (21) gives a bound independent of the number of remote bonds:

\[
\boxed{
\frac1a\left|\sum_{e\in E_a}c_e T_e\right|
\le C_K a^{2\Delta-1}\sum_{e\in E_a}|c_e|.
}
\tag{26}
\]

This absolute estimate tends to zero if

\[
\sum_{e\in E_a}|c_e|=o(a^{1-2\Delta}).
\tag{27}
\]

Condition (27) is sufficient for this estimate, not necessary for cancellation of the actual signed sum. With bounded coefficients on a sheet of \(O(a^{-2})\) bonds, the available bound is \(O(a^{2\Delta-3})\); on a volume of \(O(a^{-3})\) bonds, it is \(O(a^{2\Delta-4})\). Neither tends to zero for \(\Delta\in(1/2,1)\). The nonlinear perturbation theorem (25) has a fixed \(\ell^1\) budget and is not being applied at these diverging budgets.

The source-current Ward expression can therefore be replaced by the dipole of genuine thermal coupling responses in (16), with a vanishing spectator error. The remaining task is to cancel that signed, source-supported dipole, or to construct and control a suitable extended flux whose sum has the same limit. Translation, rotation, and scale identities alone do not supply the quadratic special-conformal cancellation. Neither the one-bond displacement law nor the remote estimate closes that gap.

## Review

An independent reader and the coordinating researcher reviewed the complete note and passed its substantive formulas. Checks covered exact reweighting, the positive-denominator qualification, the signed spectator expansion, the uniform incident-defect limit and its restriction to the moment-to-Wick ratio, the vacuum-current coefficient, the nonnegative spectator correction, the weak replacement error, the anchored switching inequality, and the signed bounded-budget interpolation with free-box exhaustion. The coordinate-generic derivative restriction and the strict summability limitation were retained. The original special-conformal and construction questions remain open.
