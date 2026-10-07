# Physical slab projection review

Research date: 2026-10-08. This independent derivation validates the proposed finite-strip route from exterior source profiles to the complete physical slab. It retains all physical spin orientations, and it does not assert a Markov property on an infinite transverse configuration space. It also validates the connected-partition removal of a central source and the entropy extension to the same growing-slab window.

The existing inputs are the finite-square-strip approximation and physical slice chain in [line-spectral.md](../work/line-spectral.md), the width-uniform energy covariance estimate in [physical-slice-response.md](../work/physical-slice-response.md), energy convex order in [finite-segment-amplitude.md](../work/finite-segment-amplitude.md), and the finite Gaussian determinant comparison in [segment-moderate-amplitude.md](../work/segment-moderate-amplitude.md).

## Finite-strip identity

Fix an integer \(h\ge0\) and a finite transverse square strip symmetric about the defect. Its physical slice chain \((S_z)_{z\in\mathbb Z}\) is stationary and reversible. Let \(F_+>0\) depend on finitely many physical spins at heights \(z>h\), and let \(F_->0\) depend on finitely many physical spins at heights \(z<-h\). Put

\[
g_+(S_h)=\mathbb E_W(F_+\mid S_h),\qquad
g_-(S_{-h})=\mathbb E_W(F_-\mid S_{-h}),\qquad
m_\pm=\mathbb E_WF_\pm.
\tag{1}
\]

For the sigma-algebra of the entire strip slab \(-h\le z\le h\), the stationary Markov property gives the exact conditional expectation

\[
\mathbb E_W(F_+F_-\mid S_{-h},\ldots,S_h)
=g_+(S_h)g_-(S_{-h}).
\tag{2}
\]

Thus the slab density of the normalized exterior tilt is

\[
D_W=\frac{g_+(S_h)g_-(S_{-h})}
{\mathbb E_W[g_+(S_h)g_-(S_{-h})]}.
\tag{3}
\]

Let \(\vartheta_h\) and \(\vartheta_{-h}\) denote physical longitudinal reflection about the two boundary slices. Conditional independence across the reflecting slice, together with reflection invariance, gives

\[
\operatorname{Var}_Wg_+
=\operatorname{Cov}_W(F_+,F_+\circ\vartheta_h),\qquad
\operatorname{Var}_Wg_-
=\operatorname{Cov}_W(F_-,F_-\circ\vartheta_{-h}).
\tag{4}
\]

An upper bound in (4) would suffice; physical site reflection positivity gives that upper bound even without the finite-strip equality. No association or monotonicity of \(g_\pm\) as functions of physical spins is needed.

## Product-density bound

Here is a useful elementary lemma, independently checked by a second reviewer. Let \(U,V\ge0\), \(\mathbb EU=\mathbb EV=1\), and \(C=\mathbb EUV>0\). For the density \(D=UV/C\), set \(a=\operatorname{Var}U\), \(b=\operatorname{Var}V\). Then

\[
\boxed{\quad
1-\operatorname{Aff}(D\,dP,dP)^2\le a+b,
\qquad
\operatorname{TV}(D\,dP,dP)\le\min\{1,\sqrt{a+b}\}.
\quad}
\tag{5}
\]

Indeed, \(Z=\sqrt{UV}\) lies between \(U\) and \(V\), so

\[
(Z-1)^2\le(U-1)^2+(V-1)^2.
\]

Projection of the constant function onto the span of \(Z\) gives

\[
1-\frac{(\mathbb EZ)^2}{\mathbb EZ^2}
=\inf_{q\in\mathbb R}\mathbb E(1-qZ)^2
\le\mathbb E(1-Z)^2\le a+b.
\]

This proves (5), including its normalization. If additionally \(C\ge1\), then

\[
1-\operatorname{Aff}
=\frac{\mathbb E(Z-1)^2-(\sqrt C-1)^2}{2\sqrt C}
\le\frac{a+b}{2}.
\tag{6}
\]

For (3), take \(U=g_+/m_+\) and \(V=g_-/m_-\). The condition \(C\ge1\), when used, follows from association of the original sources:

\[
\mathbb E_W(g_+g_-)=\mathbb E_W(F_+F_-)
\ge\mathbb E_WF_+\,\mathbb E_WF_-.
\tag{7}
\]

It is not necessary to prove association of the boundary conditional expectations.

## Nonnegative profile

Write \(a_k=\alpha_{q_k}-\mathbb E\alpha_{q_k}\), with the mean taken in the state currently used. For finite nonnegative profiles, define

\[
X_+=\sum_{i\ge1}w_i^+a_{h+i},\qquad
X_-=\sum_{i\ge1}w_i^-a_{-h-i},\qquad
F_\pm=e^{tX_\pm}.
\tag{8}
\]

Centering gives \(m_\pm\ge1\). Both positive and negative common signs of \(t\) satisfy (7), because the two exponentials are either both increasing or both decreasing functions of the associated allocation.

The reflected score covariances satisfy

\[
\begin{aligned}
r_\pm
&=\operatorname{Cov}(X_\pm,X_\pm\circ\vartheta_{\pm h})\\
&=\sum_{i,j\ge1}w_i^\pm w_j^\pm A(i+j)
\le4K_{\rm IR}^2\sum_{i,j\ge1}
\frac{w_i^\pm w_j^\pm}{(i+j)^2}.
\end{aligned}
\tag{9}
\]

Suppose \(\varepsilon_\pm\) bound the corresponding reflected exponential covariances. Equations (4)–(7) imply the nonasymptotic full physical slab bounds

\[
\boxed{\quad
\operatorname{TV}(Q_{\rm out},P_0)
\le\sqrt{\varepsilon_++\varepsilon_-},
\qquad
1-\operatorname{Aff}(Q_{\rm out},P_0)
\le\frac{\varepsilon_++\varepsilon_-}{2}.
\quad}
\tag{10}
\]

The omitted factors \(m_\pm^{-2}\le1\) can be retained for a stronger bound.

## Determinant and covariance

There is a useful sharpening of the exponential covariance anchor. For a nonnegative finite sequence \(w\), let \(X(w)=\sum_kw_ka_k\), and form

\[
K_{ij}=\frac{2K_{\rm IR}}{1+|i-j|},\qquad
T_w=4\operatorname{diag}(\sqrt w)K\operatorname{diag}(\sqrt w).
\]

The established convex-order and Gaussian comparison give

\[
\log\mathbb E e^{sX(w)}
\le-\frac12\log\det(I-s^2T_w^2)
\le\frac{s^2\tau_w}{2(1-s^2\delta_w^2)},
\tag{11}
\]

where \(\tau_w\ge\operatorname{Tr}T_w^2\), \(\delta_w\ge\|T_w\|\), and \(|s|\delta_w<1\). One may use \(\tau_w=b_E^2\|w\|_2^2\), with \(b_E=8K_{\rm IR}\sqrt{\pi^2/3-1}\). All matrices are finite.

Let \(X,Z\) be associated centered nonnegative weighted energy sums, let \(r=\operatorname{Cov}(X,Z)\), and bound the determinant for the combined profile \(X+Z\) by parameters \(\tau,\delta\). For \(s>|t|>0\), \(s\delta<1\), the positive Hoeffding kernel and Hölder give

\[
\boxed{\quad
\operatorname{Cov}(e^{tX},e^{tZ})
\le t^2r^{1-|t|/s}s^{-2|t|/s}
\exp\!\left[\frac{|t|s\tau}{2(1-s^2\delta^2)}\right].
\quad}
\tag{12}
\]

The anchor is \(s\operatorname{sgn}(t)\). Its exponential covariance is at most \(\mathbb E e^{s\operatorname{sgn}(t)(X+Z)}\), to which (11) applies directly. This is stronger than applying Cauchy–Schwarz to separate Laplace transforms at \(2s\). If \(r=0\), the Hoeffding kernel vanishes and the target covariance is zero; set the bound to zero also when \(t=0\).

## Infinite-width passage

First fix every source profile, its amplitude, \(h\), and a finite observed physical set \(D\subset\{|z|\le h\}\). Work on the symmetric square strip containing both the sources and \(D\). Total variation contracts and affinity increases upon marginalizing the full strip slab to \(D\). Hence (10) holds for the observed set \(D\), uniformly in strip width.

The source is bounded at this fixed stage. The original and tilted probabilities of each physical configuration on \(D\) are finite local sums involving the source support. Strip local convergence therefore passes their total variation and affinity to the canonical state. Strip centering tends to canonical centering; normalized tilts are unchanged by either deterministic centering.

Now exhaust the infinite physical slab by finite sets \(D_j\). Its full likelihood ratio is the conditional expectation of the bounded normalized full-state likelihood onto the slab sigma-algebra. Conditional expectations onto \(D_j\) converge in \(L^1\), so total variation converges. The inequality \((\sqrt x-\sqrt y)^2\le|x-y|\) also gives convergence of the affinities. Thus (10) holds for the complete physical slab. No limiting assertion about \(g_\pm\), and no conditional-independence identity at infinite transverse width, is required.

## Central source

Let \(Y\) be a centered nonnegative weighted energy sum supported inside the slab, and let \(X=X_++X_-\). Denote the exterior tilted full-state law by \(\nu\), and its slab marginal by \(Q\). The full source produces slab law \(P\). Since \(Y\) is slab-measurable,

\[
\frac{dP}{dQ}=\frac{e^{tY}}{Z},\qquad
Z=\mathbb E_Qe^{tY}=\frac{\mathbb E e^{t(X+Y)}}{\mathbb E e^{tX}}.
\tag{13}
\]

Define \(M_Y(t)=\mathbb E e^{tY}\) and

\[
\Gamma(t,u)=\log\frac{\mathbb E e^{tX+uY}}
{\mathbb E e^{tX}\,\mathbb E e^{uY}}.
\]

For \(tu\ge0\), association and centering give

\[
0\le\Gamma(t,u)
\le\operatorname{Cov}(e^{tX},e^{uY}),
\qquad
\mathbb E_Qe^{tY/2}\ge M_Y(t/2)\ge1.
\tag{14}
\]

The first upper bound uses \(\log(1+x)\le x\) and the two centered Laplace transforms being at least one. Therefore

\[
\boxed{\quad
\operatorname{Aff}(P,Q)
\ge\exp\!\left[-\frac{\log M_Y(t)+\Gamma(t,t)}2\right],
\quad}
\tag{15}
\]

\[
\operatorname{TV}(P,Q)
\le\sqrt{\log M_Y(t)+\Gamma(t,t)},\qquad
1-\operatorname{Aff}(P,Q)
\le\frac{\log M_Y(t)+\Gamma(t,t)}2.
\tag{16}
\]

These bounds also hold first for the full-state pair and then for its slab marginals. Both signs of \(t\) are valid; no energy spin-flip symmetry is used.

For comparison, a central coefficient profile \(w^0\ge0\) has range length \(2\|w^0\|_1\). The elementary range argument gives \(\operatorname{TV}(P,Q)\le|t|\|w^0\|_1/2\). Equations (15)–(16) replace that restrictive range cost by a variance-scale Laplace cost plus a controlled connected covariance.

The central unperturbed variance is at most \(\chi_A\|w^0\|_2^2\), and also at most \(b_E^2\|w^0\|_2^2\). The same finite-strip argument gives the useful projected-score bound

\[
\left\|\mathbb E[X_++X_-+Y\mid\text{physical slab}]\right\|_2
\le\sqrt{\operatorname{Var}Y}+\sqrt{r_+}+\sqrt{r_-}.
\tag{17}
\]

For finite observed sets, this follows from conditional-expectation contraction; taking the width limit and then an \(L^2\) martingale limit proves (17) for the complete slab.

## Uniform segment window

For the usual segment \([-N,N]\), let

\[
m=2N+1,\qquad p=2h+1,\qquad n=N-h,\qquad
\rho=p/m,\qquad 0\le h\le N,
\]

and put \(X+Y=(b_E\sqrt m)^{-1}\sum_{k=-N}^Na_k\), with \(X\) the exterior part. Use \(\kappa=\pi^2/3-1\) and the norm bound from the moderate-amplitude note,

\[
\Delta_N=\frac{2H_m-1}{\sqrt{\kappa m}}.
\tag{18}
\]

For \(n\ge1\), each reflected exterior score has

\[
r_\pm\le\frac{\log(2n)}{16\kappa m}.
\tag{19}
\]

There are two central/exterior interfaces, and each adjacent-interval sum obeys

\[
\sum_{i=1}^p\sum_{j=1}^n\frac1{(i+j-1)^2}
\le1+\log(p+n-1).
\]

Consequently,

\[
r_{\rm cent,out}:=\operatorname{Cov}(X,Y)
\le\frac{1+\log(N+h)}{8\kappa m}
\le\frac{1+\log(2N)}{8\kappa m}.
\tag{20}
\]

If \(n=0\), all exterior covariances are zero. The combined reflected exterior pair in (12) has \(\tau\le2n/m\le1\) and \(\delta\le\Delta_N\). The pair \((X,Y)\) has \(\tau\le1\), \(\delta\le\Delta_N\). The pair \((X,2Y)\), needed for entropy, has \(\tau\le1+3\rho\), \(\delta\le2\Delta_N\).

For one common upper bound, set

\[
r_* =\frac{1+\log(2N)}{4\kappa m},\qquad
R=\log(1/r_*).
\tag{21}
\]

This bounds (19), (20), and twice (20). Also \(R=\log N-\log\log N+O(1)\) and \(R\Delta_N^2\to0\). In (12), choose \(s=\sqrt{2R}\). Uniformly for

\[
|t|\le c\sqrt R,\qquad c<1/\sqrt2,
\tag{22}
\]

the exterior reflected exponential covariances, and the central/exterior connected covariance with equal parameters, are at most

\[
O_c(R)\exp[-(1-\sqrt2c+o(1))R].
\tag{23}
\]

The same estimate holds for \(\operatorname{Cov}(e^{tX},e^{2tY})\) if \(\rho\to0\); the \(o(1)\) then also contains \(\rho\). The central determinant gives

\[
\log M_Y(t)\le\frac{t^2\rho}{2(1-t^2\Delta_N^2)},\qquad
\log M_Y(2t)\le\frac{2t^2\rho}{1-4t^2\Delta_N^2}.
\tag{24}
\]

Equations (10), (16), and the triangle inequalities for total variation and \(\sqrt{1-\operatorname{Aff}}\) prove full physical slab decoupling whenever \(t^2\rho\to0\) in the allowed window. For uniformity over (22), a sufficient condition is

\[
\rho R\longrightarrow0,
\qquad\text{equivalently}\qquad h=o(N/\log N).
\tag{25}
\]

At bounded normalized amplitude, the same argument allows \(h=o(N)\). The constant \(1/\sqrt2\) in (22) is the improvement from the direct joint-profile determinant anchor in (12); retaining the older restriction \(c<1/2\) is also valid.

## Entropy in the same window

The following verifies the proposed stronger entropy extension without an extra logarithmic loss on (25). Let \(Q\) be the exterior slab law, \(P\) the full-source slab law, and \(R_{\rm out}=dQ/dP_0\). Exterior total variation has \(d_Q\le\exp[-\delta R+o(R)]\) for some fixed \(\delta>0\) in (22). Conditional Jensen and the determinant bound imply

\[
\mathbb E_0R_{\rm out}^2
\le\exp[(2c^2+o(1))R].
\tag{26}
\]

Choose a fixed \(\lambda\in(0,1)\) with
\(\lambda(2c^2+\delta)<\delta\). Interpolation gives

\[
\mathbb E_0|R_{\rm out}-1|^{1+\lambda}
\le(2d_Q)^{1-\lambda}
\big[\mathbb E_0(R_{\rm out}-1)^2\big]^\lambda
\longrightarrow0.
\tag{27}
\]

Hence \(\log\mathbb E_0R_{\rm out}^{1+\lambda}\to0\). Also, (13) and (14) give \(Z\ge1\), so the order-two Rényi bound gives

\[
\begin{aligned}
D(P\Vert Q)
&\le\log\mathbb E_Q(e^{2tY})-2\log Z\\
&\le\log M_Y(2t)+\Gamma(t,2t)
\longrightarrow0
\end{aligned}
\tag{28}
\]

under (25). The last connected term is bounded using the pair \((X,2Y)\) in (12).

Apply the entropy variational inequality under \(Q\) to \(\lambda\log R_{\rm out}\). Since \(P/P_0=(P/Q)R_{\rm out}\), this gives

\[
D(P\Vert P_0)
\le(1+\lambda^{-1})D(P\Vert Q)
+\lambda^{-1}\log\mathbb E_0R_{\rm out}^{1+\lambda}
\longrightarrow0.
\tag{29}
\]

For the reverse direction, \(Y\) is centered under \(P_0\), so the exact identity is

\[
D(P_0\Vert P)
=D(P_0\Vert Q)+\log M_Y(t)+\Gamma(t,t).
\tag{30}
\]

The exterior reverse entropy tends to zero from the existing density inequality, (17) without \(Y\), (23), and the determinant bound. More explicitly, if \(I_{\rm out}=\|\mathbb E[X\mid\text{slab}]\|_2^2\), then

\[
D(P_0\Vert Q)
\le d_Q[1+\log\mathbb E e^{tX}]
+|t|\sqrt{I_{\rm out}}\sqrt{d_Q},\qquad
I_{\rm out}\le(\sqrt{r_+}+\sqrt{r_-})^2.
\tag{31}
\]

Its bracket grows at most linearly in \(R\), whereas \(d_Q\) decays exponentially in \(R\). Equations (24), (25), and (30) prove reverse entropy convergence. Thus both entropy directions hold in the same slab window as affinity and total variation.

All density identities in this section concern physical slab measures. Association enters only through energy-source expectations in the original state; no association of the physical conditional density is assumed. This review establishes a weak-source slab theorem, not a fixed nonzero lattice-amplitude deformation.

The completed note received an additional independent audit. It passed the weighted determinant normalization, the improved amplitude constant, both signs in the central connected ratio, and the full entropy argument (26)–(31), including a separate check of the reverse density inequality. No substantive correction was required.
