# Connected response of separated energy profiles

Research date: 2026-10-08. This note proves factorization of the exact partition ratio for two nonnegative longitudinal rung-energy profiles in the actual canonical straight critical state. The profiles may have unequal lengths and different coupling signs. For two blocks of length \(L\), even adjacent blocks admit normalized amplitudes of order \(\sqrt{\log L}\). A separation of order \(\exp(L^\gamma)\), \(0<\gamma<1\), increases the allowed lattice coupling amplitudes to order \(L^{(\gamma-1)/2}\). An explicit exponential-separation example reaches order \(1/\log L\), and a separate bounded-source estimate covers fixed lattice amplitude at a larger exponential separation, including unit-strength segment rung flips. These statements control the connected free energy of two finite physical sources; they do not assert overlap of entire translated line states.

## Actual source and normalization

Use the canonical straight critical state \(\mu_0\), the allocation energy \(\alpha_{q_j}\), and the constants from [the physical slice response](../work/physical-slice-response.md) and [the moment comparison](../work/line-moment-bound.md):

\[
a_j=\alpha_{q_j}-\mu_0(\alpha_{q_j}),\qquad
\kappa=\pi^2/3-1,\qquad
\mathcal B=4K_{\rm IR}^2\kappa,\qquad
b_E=4\sqrt{\mathcal B}=8K_{\rm IR}\sqrt\kappa.
\tag{1}
\]

Let \(w,v\) be nonzero, finitely supported, nonnegative sequences with disjoint supports. Set

\[
X=\frac{\sum_jw_ja_j}{b_E\|w\|_2},\qquad
Y=\frac{\sum_jv_ja_j}{b_E\|v\|_2},\qquad
M(t,s)=\mu_0(e^{tX+sY}),
\tag{2}
\]

\[
\boxed{\quad
\mathscr D(t,s)=\log M(t,s)-\log M(t,0)-\log M(0,s).
\quad}
\tag{3}
\]

All expectations in (2) are in the original straight state. Finite support makes the exponential tilts well-defined at every finite real \(t,s\). The physical rung changes are

\[
-\beta\longmapsto-\beta+2\beta(\theta w_j+\phi v_j),
\qquad
t=2\beta b_E\|w\|_2\theta,\quad
s=2\beta b_E\|v\|_2\phi.
\tag{4}
\]

Thus (3) is exactly the logarithm of the combined physical partition ratio divided by the two individual partition ratios. Centering cancels from this expression. Positive amplitudes satisfying \(0\le\theta w_j,\phi v_j\le1\) soften the original negative rungs. Opposite signs are also legitimate finite perturbations, although a negative amplitude strengthens those rungs and leaves the critical dominated-coupling interval. No estimate below assumes covariance control in that perturbed state.

Allocation association and the previously proved endpoint energy bound give

\[
A(n):=\operatorname{Cov}_{\mu_0}(a_0,a_n)\ge0,
\qquad
A(n)\le\frac{4K_{\rm IR}^2}{n^2}\quad(n\ne0),
\tag{5}
\]

\[
0\le r:=\operatorname{Cov}(X,Y)
=\frac{\sum_{j,k}w_jv_kA(k-j)}{b_E^2\|w\|_2\|v\|_2}
\le\overline r:=
\frac1{16\kappa\|w\|_2\|v\|_2}
\sum_{j,k}\frac{w_jv_k}{|j-k|^2}.
\tag{6}
\]

The disjoint-support hypothesis removes contact terms from (6). It does not by itself imply that \(\overline r\) is small; interlaced profiles, for example, can retain a macroscopic cross covariance.

## Weighted determinant bound

For \(J=\operatorname{supp}w\), let

\[
(K_J)_{jk}=\frac{2K_{\rm IR}}{1+|j-k|},\qquad
T_w=\frac{K_J^{1/2}\operatorname{diag}(w)K_J^{1/2}}
{\sqrt{\mathcal B}\|w\|_2},\qquad
\delta_w=\|T_w\|.
\tag{7}
\]

Define \(T_v,\delta_v\) in the same way. The [energy convex-order comparison](../work/finite-segment-amplitude.md) and the Gaussian bilinear comparison give, for either sign of \(u\),

\[
\mu_0(e^{uX})\le\det(I-u^2T_w^2)^{-1/2},
\qquad |u|\delta_w<1.
\tag{8}
\]

Indeed, the centered energy sum is below \((2/v_0)\sum_jw_jV_y(j)\) in convex order, where \(v_0=\sinh(2\beta_c)/q\). That symmetric comparison variable has even moments bounded by those of \(4\sum_jw_jg_jh_j\), with independent Gaussian vectors of covariance \(K_J\). Dividing by \(b_E\|w\|_2=4\sqrt{\mathcal B}\|w\|_2\) gives exactly (7)–(8). Symmetry is used for the comparison variable; the energy law itself need not be symmetric.

Young's inequality for the summable squared kernel and a finite matrix row-sum estimate yield

\[
\operatorname{Tr}T_w^2\le1,\qquad
\delta_w\le
\frac{\|w\|_\infty}{\sqrt\kappa\|w\|_2}
(2H_{|J|}-1),
\qquad H_m=\sum_{j=1}^m\frac1j.
\tag{9}
\]

For the norm estimate, \(\|K_J\|\le2K_{\rm IR}(2H_{|J|}-1)\), including nonconsecutive supports: at most two lattice sites occur at each positive distance from a fixed site. Hence

\[
\boxed{\quad
\log\mu_0(e^{uX})
\le\frac{u^2}{2(1-u^2\delta_w^2)},
\qquad |u|\delta_w<1,
\quad}
\tag{10}
\]

and the corresponding bound holds for \(Y\). All matrices act on finite supports; boundedness of the infinite convolution operator with kernel \(K\) is not claimed.

## Signed covariance interpolation

The pair \(X,Y\) is associated. Its Hoeffding kernel

\[
H(x,y)=\operatorname{Cov}
(\mathbf1_{\{X>x\}},\mathbf1_{\{Y>y\}})
\ge0
\tag{11}
\]

has total mass \(r\). Boundedness of the two finite sums justifies the exact identity

\[
C(t,s):=\operatorname{Cov}(e^{tX},e^{sY})
=ts\int_{\mathbb R^2}e^{tx+sy}H(x,y)\,dx\,dy.
\tag{12}
\]

Consequently \(C(t,s)\), and therefore \(\mathscr D(t,s)\), has the sign of \(ts\), allowing zero. In particular opposite signs require an absolute covariance estimate; a same-sign positive-covariance bound cannot simply be reused without this step.

Suppose \(ts\ne0\) and choose \(0<\lambda<1\) with

\[
2|t|\delta_w<\lambda,\qquad
2|s|\delta_v<\lambda.
\tag{13}
\]

Hölder's inequality in the positive measure \(H(x,y)\,dx\,dy\), followed by covariance Cauchy–Schwarz and (10), gives

\[
\boxed{\begin{aligned}
|C(t,s)|\le E(t,s;\lambda)
:={}&\lambda^{2\lambda}(|ts|\overline r)^{1-\lambda}\\
&\times\exp\left\{\frac1\lambda\left[
\frac{t^2}{1-4t^2\delta_w^2/\lambda^2}
+\frac{s^2}{1-4s^2\delta_v^2/\lambda^2}
\right]\right\}.
\end{aligned}}
\tag{14}
\]

To verify the sign-independent anchor, (12) gives

\[
|C(t,s)|\le
|ts|r^{1-\lambda}
\left[\frac{\lambda^2}{|ts|}
|C(t/\lambda,s/\lambda)|\right]^\lambda.
\tag{15}
\]

For arbitrary signed \(u,z\),

\[
|\operatorname{Cov}(e^{uX},e^{zY})|
\le[\mu_0(e^{2uX})\mu_0(e^{2zY})]^{1/2}.
\tag{16}
\]

Substituting (10) in (16) proves (14). If \(r=0\), the positive kernel vanishes almost everywhere and \(C(t,s)=\mathscr D(t,s)=0\) for every finite \(t,s\). The same conclusion holds if \(ts=0\).

Since both scores are centered, \(M(t,0),M(0,s)\ge1\). The exact identity

\[
\boxed{\quad
e^{\mathscr D(t,s)}-1
=\frac{C(t,s)}{M(t,0)M(0,s)}
\quad}
\tag{17}
\]

therefore implies, whenever \(E:=E(t,s;\lambda)<1\),

\[
|e^{\mathscr D(t,s)}-1|\le E,
\qquad
|\mathscr D(t,s)|\le-\log(1-E)\le\frac E{1-E}.
\tag{18}
\]

For \(ts\ge0\), the stronger one-sided statement \(0\le\mathscr D(t,s)\le E\) holds without requiring \(E<1\). Formula (18) is the form that treats both signs uniformly.

There is a sharper anchor because the profiles have disjoint supports. Put \(h=\sqrt{t^2+s^2}\), \(\delta=\max(\delta_w,\delta_v)\). On the union of the two supports, the nonnegative profile

\[
z_j=\frac{|t|w_j}{\|w\|_2}+\frac{|s|v_j}{\|v\|_2}
\qquad\text{has}\qquad \|z\|_2^2=h^2.
\tag{18a}
\]

Its normalized Gaussian matrix before dividing by \(h\) has Hilbert–Schmidt norm squared at most \(h^2\) and operator norm at most \(|t|\delta_w+|s|\delta_v\le\sqrt2h\delta\). To see the operator statement, embed the two positive matrices in the common covariance space of the union support. Each embedded summand has the same nonzero eigenvalues as its own matrix (7), by the equality of the nonzero spectra of \(CC^*\) and \(C^*C\); the operator triangle inequality then applies.

If \(ts>0\), bound the positive anchor covariance by its joint exponential moment and apply (8) to (18a), with the common sign of \(t,s\). If \(ts<0\), the anchor covariance is negative, so its absolute value is bounded by the product of its two marginal exponential moments. Equations (10) and (18a) therefore give, in both sign cases,

\[
|C(t/\lambda,s/\lambda)|
\le\exp\left[\frac{h^2}{2\lambda^2(1-2h^2\delta^2/\lambda^2)}\right],
\qquad \sqrt2h\delta<\lambda.
\tag{18b}
\]

The opposite-sign marginal estimate actually has a smaller denominator loss; (18b) is a convenient common bound. Substitution in (15) proves

\[
\boxed{\quad
|C(t,s)|\le E_*(t,s;\lambda):=
\lambda^{2\lambda}(|ts|\overline r)^{1-\lambda}
\exp\left[\frac{h^2}{2\lambda(1-2h^2\delta^2/\lambda^2)}\right].
\quad}
\tag{18c}
\]

Equations (17)–(18) apply with \(E_*\) in place of \(E\). This refinement is the estimate used below. The direct separate-variable estimate (14) remains valid without disjointness whenever a cross-covariance bound is supplied.

## Uniform amplitude window

Consider a sequence of pairs of profiles. Any explicit upper bound \(0<\overline r<1\) on (6) may be used, not necessarily its displayed right side. Set

\[
R=\log(1/\overline r),\qquad
\delta=\max(\delta_w,\delta_v).
\tag{19}
\]

**Theorem.** If \(R\to\infty\) and \(R\delta^2\to0\), then for every \(0<c<1/\sqrt2\), uniformly over the signed disk

\[
t^2+s^2\le c^2R,
\tag{20}
\]

one has

\[
\boxed{\quad
\mathscr D(t,s)\longrightarrow0,
\qquad
\frac{M(t,s)}{M(t,0)M(0,s)}\longrightarrow1.
\quad}
\tag{21}
\]

More quantitatively, for every \(0<\zeta<1-\sqrt2c\), the absolute quantities \(|\mathscr D(t,s)|\) and \(|e^{\mathscr D(t,s)}-1|\) are \(O_{c,\zeta}(\overline r^{1-\sqrt2c-\zeta})\), uniformly on (20).

For the proof, when \(ts\ne0\) put \(h=\sqrt{t^2+s^2}\) and \(\lambda=h/\sqrt{2R}\le c/\sqrt2<1\). The radius requirement in (18b) follows for large indices from \(4R\delta^2<1\). Since \(\lambda^{2\lambda}\le1\) and \(|ts|^{1-\lambda}\le\max(1,c^2R/2)\), (18c) gives the explicit uniform estimate

\[
|C(t,s)|\le\mathcal E_c(R,\delta):=
\max(1,c^2R/2)
\exp\left[-\left(1-\frac c{\sqrt2}-\frac {c/\sqrt2}{1-4R\delta^2}\right)R\right].
\tag{22}
\]

The coefficient of \(R\) tends to \(1-\sqrt2c>0\). Equations (17)–(18) prove the theorem. Zero amplitudes follow directly. In particular the theorem is uniform even when one amplitude tends to zero much faster than the other.

A useful finite-radius version retains a constant slack. If

\[
4R\delta^2\le\eta<1,\qquad
0<c<\frac{\sqrt2(1-\eta)}{2-\eta},
\tag{23}
\]

then the right side of (22) is at most

\[
\max(1,c^2R/2)e^{-\gamma R},
\qquad
\gamma=1-\frac c{\sqrt2}-\frac{c/\sqrt2}{1-\eta}>0.
\tag{24}
\]

Thus (21) also holds with \(R\delta^2\) bounded by a sufficiently small positive constant. At fixed normalized amplitudes \(t^2+s^2\le T^2\), the same proof under \(R\delta^2\to0\) gives \(O_T(\exp[-R+O_T(\sqrt R)])\), hence every power \(\overline r^{1-\zeta}\), \(0<\zeta<1\).

## Length and separation regime

Take indicator profiles on ordered intervals

\[
J=\{1,\ldots,m\},\qquad
K=\{m+D,\ldots,m+D+n-1\},\qquad D\ge1.
\tag{25}
\]

Here \(D\) is the minimum site separation; \(D=1\) means adjacent intervals. Equations (6) and (9) yield

\[
r\le\frac1{16\kappa\sqrt{mn}}
\sum_{a=0}^{m-1}\sum_{b=0}^{n-1}\frac1{(D+a+b)^2}
\le\frac1{16\kappa}
\min\left\{\frac{H_{m+n-1}}{\sqrt{mn}},
\frac{\sqrt{mn}}{D^2}\right\},
\tag{26}
\]

\[
\delta^2\le\frac1\kappa
\max\left\{\frac{(2H_m-1)^2}{m},
\frac{(2H_n-1)^2}{n}\right\}.
\tag{27}
\]

For the harmonic bound in (26), at most \(a+b+1\) pairs have a given sum \(a+b\), and \(D+a+b\ge1+a+b\). The distance bound follows term by term.

The physical amplitude condition is explicitly

\[
(2\beta b_E)^2(m\theta^2+n\phi^2)\le c^2R.
\tag{28}
\]

This supplies the following concrete windows.

* **Unequal growing interval.** Let \(m=\lfloor L^a\rfloor\), \(n=\lfloor L^b\rfloor\), with fixed \(a,b>0\), and allow any \(D\ge1\). Use the first bound in (26), giving \(R=((a+b)/2)\log L-\log\log L+O(1)\). Then \(R\delta^2=O((\log L)^3/L^{\min(a,b)})\to0\), and (21) holds uniformly on (28). The respective lattice amplitudes have scale \(\sqrt{\log L}/L^{a/2}\) and \(\sqrt{\log L}/L^{b/2}\), subject to the joint quadratic constraint. Neither reflection symmetry of the two profiles nor equality of their laws is used.
* **Equal block with polynomial separation.** Let \(m=n=L\). Adjacent blocks permit \(R=\log L-\log\log L+O(1)\). If \(D=\lceil L^p\rceil\) with fixed \(p\ge1\), the second bound gives \(R=(2p-1)\log L+O(1)\). In either case the lattice amplitudes have scale \(\sqrt{R/L}\), while the exact connected logarithm tends to zero at the explicit rate in (22).
* **Equal block with stretched exponential separation.** Let \(m=n=L\), \(D=\lceil\exp(L^\gamma)\rceil\), and fix \(0<\gamma<1\). Taking \(\overline r=L/(16\kappa D^2)\) gives \(R=2L^\gamma-\log L+O(1)\) and \(R\delta^2=O(L^{\gamma-1}(\log L)^2)\to0\). Thus the allowed physical amplitudes satisfy

    \[
    \sqrt{\theta^2+\phi^2}
    \le\frac{c\sqrt R}{2\beta b_E\sqrt L}
    \asymp L^{(\gamma-1)/2},\qquad 0<c<1/\sqrt2,
    \tag{29}
    \]

    and the connected logarithm is \(O(R\exp[-(1-\sqrt2c+o(1))R])\). For example, \(\gamma=1/2\) permits lattice amplitudes of order \(L^{-1/4}\), larger than the \(\sqrt{\log L/L}\) scale of adjacent blocks.
* **Explicit logarithmic lattice amplitude.** For \(L\ge2\), take \(m=n=L\) and

    \[
    D=\left\lceil\exp\!\left[\frac{\kappa L}{256(\log L)^2}\right]\right\rceil,
    \qquad
    R=\log(16\kappa D^2/L).
    \tag{30}
    \]

    The norm bound (27) gives \(\limsup4R\delta^2\le1/8\), so eventually (23) holds with \(\eta=1/4\). Choose \(c=1/4\); then \(\gamma=1-7/(12\sqrt2)>5/12\) in (24). Consequently (21) holds uniformly for

    \[
    \sqrt{\theta^2+\phi^2}
    \le\frac{\sqrt R}{8\beta b_E\sqrt L}
    \sim\frac{\sqrt{\kappa/128}}{8\beta b_E\log L},
    \tag{31}
    \]

    with error \(O(R e^{-5R/12})\). The required separation is large but explicit, and both the growing block size and vanishing coupling amplitude are controlled.

General shapes obey the same theorem. For arbitrary disjoint supports at distance \(D\), (6) gives

\[
\overline r\le
\frac{\|w\|_1\|v\|_1}
{16\kappa D^2\|w\|_2\|v\|_2}.
\tag{32}
\]

For ordered profiles supported on intervals of lengths \(m,n\), the first bound in (26) acquires the factor \(\|w\|_\infty\|v\|_\infty/(\|w\|_2\|v\|_2)\) in place of \(1/\sqrt{mn}\). Thus bounded, nondegenerate sampled shapes, with \(\|w\|_2\asymp\sqrt m\), \(\|v\|_2\asymp\sqrt n\), have the same displayed windows up to fixed constants.

## Fixed lattice amplitude at a larger separation

Boundedness supplies a simple all-amplitude complement, with no determinant radius restriction. Equation (12) directly gives

\[
|C(t,s)|\le |ts|r
\exp\bigl(|t|\|X\|_\infty+|s|\|Y\|_\infty\bigr).
\tag{32a}
\]

The centered spins satisfy \(|a_j|\le2\). Combining (4), (6), and (32a), for profiles at minimum distance \(D\), yields

\[
\boxed{\begin{aligned}
|C(t,s)|\le E_{\rm bd}:={}&
\frac{16\beta^2K_{\rm IR}^2|\theta\phi|
\|w\|_1\|v\|_1}{D^2}\\
&\times\exp\left[4\beta\left(
|\theta|\|w\|_1+|\phi|\|v\|_1\right)\right].
\end{aligned}}
\tag{32b}
\]

Equations (17)–(18) again give \(|e^{\mathscr D}-1|\le E_{\rm bd}\) and \(|\mathscr D|\le E_{\rm bd}/(1-E_{\rm bd})\) when \(E_{\rm bd}<1\). For equal indicator blocks of length \(L\), fix \(\Theta>0\) and \(\varepsilon>0\). Uniformly for \(|\theta|,|\phi|\le\Theta\), a gap satisfying

\[
D\ge\exp[(4\beta\Theta+\varepsilon)L]
\quad\Longrightarrow\quad
E_{\rm bd}\le16\beta^2K_{\rm IR}^2\Theta^2L^2e^{-2\varepsilon L}
\longrightarrow0.
\tag{32c}
\]

In particular \(\Theta=1\) covers \(\theta=\phi=1\), the two exact finite segment rung flips, with an explicit vanishing connected free energy. The price of using boundedness alone is a gap exponential in the full segment length. The determinant estimate is what permits substantially smaller separation for weak amplitudes.

## Meaning and limit

The result is an exact statement about physical finite-source partition ratios. Equivalently, if \(d\mu_t=e^{tX}d\mu_0/M(t,0)\), then

\[
\frac{\mu_t(e^{sY})}{\mu_0(e^{sY})}
=e^{\mathscr D(t,s)}\longrightarrow1
\tag{33}
\]

through the stated simultaneous length, distance, and amplitude regimes. The two finite free-energy responses become additive although neither response need be small. In the equal-block examples one may choose both normalized amplitudes to diverge. The energy central limit argument already supplied in [the moderate-amplitude note](../work/segment-moderate-amplitude.md) then shows that each individual full Gibbs tilt is asymptotically singular relative to \(\mu_0\), while (21) still holds for their connected partition ratio. That singularity argument uses the nondegenerate energy block central limit theorem and boundedness of finite tilts; it does not require a moderate-deviation theorem.

The proof invokes association only in the original straight state and uses finite Gaussian matrices only as moment bounds. It does not compare tilted-state covariances, identify intermediate couplings with geometric line translations, or establish total-variation factorization of arbitrary observables supported on the two full regions. Fixed nonzero lattice amplitude is covered by (32c) only at a separation exponential in the segment length; it is not reached at polynomial separation by these estimates. The controlled output is the signed connected logarithm (3), with the explicit parameter regimes (28)–(31) and (32c).

For geometric amplitudes whose complete two-source interpolation stays within \(|\kappa_e|\le\beta_c\), the subsequent [general signed energy theorem](../work/signed-energy-product.md) and [improved shape-response bound](../work/critical-modulus.md#separated-shape-response) directly give an inverse-square separation bound for this normalized connected logarithm. In particular, unit flips on length-\(L\) blocks need only \(D/L\to\infty\) for their interaction free energy to vanish. This improvement does not apply automatically to the negative amplitudes above, which strengthen the original negative rungs beyond critical magnitude.

## Verification

The derivation was checked directly against the existing energy convex-order and Gaussian bilinear normalizations: the factor \(4\) in the energy comparison cancels \(b_E=4\sqrt{\mathcal B}\); the cross-covariance constant is \(4K_{\rm IR}^2/b_E^2=1/(16\kappa)\). The signed derivative product in (12), anchor scaling in (15), separate \(2t/\lambda\) and \(2s/\lambda\) moment radii, and denominator lower bounds in (17) were retained explicitly. The explicit logarithmic-amplitude example has \(R\sim\kappa L/[128(\log L)^2]\), \(\delta^2\le(4/\kappa+o(1))(\log L)^2/L\), giving the stated radius limit \(1/8\). The completed [independent review](separated-profile-review.md) checked every equation, the common covariance-space embedding, both sign cases in the sharper anchor, all length and separation regimes, and the fixed-amplitude fallback. It required no mathematical correction; a presentation-only extra parenthesis was removed. No numerical experiment or continuum input is used.
