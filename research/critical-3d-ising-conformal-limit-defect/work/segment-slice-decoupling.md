# Decoupling of a weak segment from the physical slice

Research date: 2026-10-08. In the canonical straight critical twist state, a segment of length \(2N+1\) with coupling amplitude of order \(N^{-1/2}\) becomes invisible to the **complete physical spin plane** through its midpoint: total variation and both relative entropies tend to zero, and affinity tends to one. This improves the nonzero limiting remainder in [finite-segment-amplitude.md](finite-segment-amplitude.md). The proof uses allocation association for an exponential covariance estimate and physical site reflection positivity for the passage to the observed plane. It does not discard physical orientations or assume an infinite-width Markov representation.

## Statement

Use the canonical straight state \(\mu_0\), \(\beta=\beta_c\), the folded allocation \(\alpha=\sigma\tau\), and \(q_k=(0,1,k)\). Set

\[
a_k=\alpha_{q_k}-\mu_0(\alpha_{q_k}),
\qquad
b_E=8K_{\rm IR}\sqrt{\pi^2/3-1},
\qquad
L_N=2\beta b_E\sqrt{2N+1},
\tag{1}
\]

\[
B_N=2\beta\sum_{k=-N}^Na_k,
\qquad
\theta_N=\frac{t}{L_N},
\qquad
\frac{d\mu_{\theta_N,N}}{d\mu_0}
=\frac{e^{\theta_N B_N}}{M_N(\theta_N)},
\qquad
M_N(\theta)=\mu_0(e^{\theta B_N}).
\tag{2}
\]

For \(0\le\theta\le1\), this changes the indicated rungs from \(-\beta\) to \(-\beta+2\beta\theta\). Centering \(B_N\) has no effect on the normalized tilt. Let \(P_{\theta_N,N}\) and \(P_0\) be the marginals on the entire physical spin plane \(z=0\), on both sides of the spatial fold. Write

\[
d_N(t)=\operatorname{TV}(P_{\theta_N,N},P_0),
\qquad
\mathcal A_N(t)=\int\sqrt{dP_{\theta_N,N}\,dP_0},
\tag{3}
\]

with total variation normalized as half the \(L^1\) distance. For \(N\ge1\), define

\[
\overline r_N
=\frac{\log(2N)}{16(\pi^2/3-1)(2N+1)}<1,
\qquad
c_*=2\,2^{1/4},
\qquad
e_N(t)=c_*t^2\sqrt{\overline r_N}.
\tag{4}
\]

**Theorem.** For every \(N\ge1\) and \(|t|\le1/4\),

\[
\boxed{\quad
d_N(t)\le \sqrt{e_N(t)}+\frac{\beta|t|}{L_N},
\qquad
1-\mathcal A_N(t)
\le e_N(t)+\frac{2\beta^2t^2}{L_N^2}.
\quad}
\tag{5}
\]

In particular, uniformly for \(|t|\le1/4\),

\[
d_N(t)=O\!\left(\left(\frac{\log(2N)}N\right)^{1/4}\right),
\qquad
1-\mathcal A_N(t)
=O\!\left(\sqrt{\frac{\log(2N)}N}\right).
\tag{6}
\]

Both relative entropies tend to zero as well. More explicitly, for \(d=d_N(t)>0\), put

\[
C_2(t)=(1-4t^2)^{-1/2},
\qquad
u_N(t)=\frac{|t|\sqrt{I_N}}{L_N},
\qquad
I_N=\mathbb E\!\left[\mathbb E(B_N\mid\mathscr P)^2\right],
\tag{7}
\]

where \(\mathscr P\) is the complete physical plane sigma-algebra. Then

\[
\boxed{\quad
\operatorname{Ent}(P_{\theta_N,N}\mid P_0)
\le d\left[1+\log\frac{C_2(t)}d\right],
\quad}
\tag{8}
\]

\[
\boxed{\quad
\operatorname{Ent}(P_0\mid P_{\theta_N,N})
\le d\left[1-\frac12\log(1-t^2)\right]
+u_N(t)\sqrt d.
\quad}
\tag{9}
\]

When \(d=0\), both entropies are zero. The previously established bound

\[
I_N\le4\beta^2\left[
1+\frac{8\pi^2}{3}K_{\rm IR}^2
+16K_{\rm IR}^2\log(2N)\right]
\tag{10}
\]

and (5) imply, uniformly in this amplitude interval,

\[
\operatorname{Ent}(P_{\theta_N,N}\mid P_0)
+\operatorname{Ent}(P_0\mid P_{\theta_N,N})
=O\!\left[
\left(\frac{\log(2N)}N\right)^{1/4}\log(2N)
\right].
\tag{11}
\]

The source amplitude in (2) still tends to zero. No statement at a fixed nonzero lattice coupling change, at the unit-strength displaced segment, or for the two entire translated straight-line ground states follows from this theorem.

## Half-segment covariance

Separate the positive and negative parts of the score:

\[
X_+=\frac{2\beta}{L_N}\sum_{k=1}^Na_k,
\qquad
X_-=\frac{2\beta}{L_N}\sum_{k=1}^Na_{-k},
\qquad
Y=2\beta a_0.
\tag{12}
\]

Thus \(\theta_NB_N=t(X_++X_-)+\theta_NY\). Both \(X_+\) and \(X_-\) are increasing functions of the allocation and have mean zero. They are associated and identically distributed, and longitudinal site reflection exchanges them.

The actual endpoint energy estimate in [physical-slice-response.md](physical-slice-response.md) gives

\[
0\le A(n):=\operatorname{Cov}_{\mu_0}(\alpha_{q_0},\alpha_{q_n})
\le\frac{4K_{\rm IR}^2}{n^2},\qquad n\ge1.
\tag{13}
\]

Consequently,

\[
\begin{aligned}
r_N:=\operatorname{Cov}(X_+,X_-)
&=\frac{4\beta^2}{L_N^2}\sum_{j,k=1}^NA(j+k)\\
&\le\frac{4K_{\rm IR}^2}{b_E^2(2N+1)}
\sum_{j,k=1}^N\frac1{(j+k)^2}
\le\overline r_N.
\end{aligned}
\tag{14}
\]

Here the number of pairs with \(j+k=m\) is at most \(m-1\), and \(\sum_{m=2}^{2N}1/m\le\log(2N)\). Formula (4) follows after substituting \(b_E^2=64K_{\rm IR}^2(\pi^2/3-1)\).

Convex order for the nonnegative-weight energy sum, proved in [finite-segment-amplitude.md](finite-segment-amplitude.md), yields

\[
\mathbb E e^{sX_\pm}
\le\left(1-s^2\frac N{2N+1}\right)^{-1/2},
\qquad |s|<\sqrt{\frac{2N+1}N}.
\tag{15}
\]

In particular, \(\mathbb E e^{X_\pm},\mathbb E e^{-X_\pm}\le\sqrt2\). This uses a symmetric vector comparison for the Laplace bound; it does not assert symmetry of either energy sum.

## Exponential covariance interpolation

The following elementary version of the associated-variable covariance inequality is sufficient. If \(X,Z\) are associated bounded real variables, define

\[
K(x,z)=\operatorname{Cov}\big(\mathbf1_{\{X>x\}},\mathbf1_{\{Z>z\}}\big)\ge0.
\tag{16}
\]

For absolutely continuous functions \(f,g\) on an interval containing the two ranges, write each function as its value at the left endpoint plus the integral of its derivative times a threshold indicator. Fubini and covariance bilinearity give

\[
\operatorname{Cov}(f(X),g(Z))
=\int_{\mathbb R^2}f'(x)g'(z)K(x,z)\,dx\,dz.
\tag{17}
\]

The kernel is zero outside the range of each variable, so the extension of the integrals to \(\mathbb R^2\) is harmless. In particular,

\[
\int K=\operatorname{Cov}(X,Z)=r,
\qquad
C(t):=\operatorname{Cov}(e^{tX},e^{tZ})
=t^2\int e^{t(x+z)}K(x,z)\,dx\,dz.
\tag{18}
\]

The two identities in (18) remain true for square-integrable variables whenever the displayed exponential functions are square-integrable: use symmetric clamps, \(L^2\) convergence on the covariance side, and monotone convergence of the nonnegative integrands. At fixed \(N\), the sums (12) are bounded, so that extension is not needed for the application.

Apply (18) to \(X=X_+\), \(Z=X_-\). For \(t\ne0\), take \(s=\operatorname{sgn}(t)/2\). Reflection symmetry, Cauchy–Schwarz, and (15) imply

\[
0\le C(s)
\le\mathbb E e^{s(X_++X_-)}
\le\mathbb E e^{2sX_+}\le\sqrt2,
\qquad
\int e^{s(x+z)}K\le4\sqrt2.
\tag{19}
\]

Set \(p=t/s=2|t|\le1/2\). Hölder's inequality with respect to the finite positive measure \(K(x,z)\,dx\,dz\) gives

\[
\begin{aligned}
\varepsilon_N(t)
&:=\operatorname{Cov}(e^{tX_+},e^{tX_-})\\
&\le t^2r_N^{1-p}(4\sqrt2)^p
\le 2\,2^{1/4}t^2\sqrt{r_N}
\le e_N(t).
\end{aligned}
\tag{20}
\]

The second inequality uses \(r_N<1\). If \(r_N=0\), the nonnegative measure \(K\,dx\,dz\) vanishes and \(\varepsilon_N(t)=0\). The case \(t=0\) is immediate. Thus both signs of the source are covered without an energy spin-flip symmetry or a central limit theorem.

## Conditional physical reflection positivity

Here is the step that retains the physical orientations. Let \(\vartheta\) denote reflection about \(z=0\). The canonical physical state is invariant and site reflection positive on \(z\ge0\), including the shared plane, by [line-spectral.md](line-spectral.md). Its reflection positivity extends to all \(L^2\) observables on that closed half-space: approximate by conditional expectations on increasing finite half-space sets and use the \(L^2\) continuity of the reflection form.

More generally, let \(F\ge0\) be a nonzero \(L^2\) observable on the positive half-space. Put

\[
g=\mathbb E[F\mid\mathscr P],
\qquad
R_{\rm raw}=\mathbb E[F(F\circ\vartheta)\mid\mathscr P].
\tag{21}
\]

Reflection fixes every physical spin on the plane, so

\[
\mathbb E[F\circ\vartheta\mid\mathscr P]=g,
\qquad g\circ\vartheta=g.
\]

For every plane event \(E\in\mathscr P\), the function \(\mathbf1_E(F-g)\) is a half-space \(L^2\) observable. Applying site reflection positivity to it yields

\[
0\le\mathbb E\!\left[
\mathbf1_E(F-g)(F\circ\vartheta-g)\right]
=\mathbb E\!\left[\mathbf1_E(R_{\rm raw}-g^2)\right].
\]

Since \(E\) is arbitrary,

\[
\boxed{\quad R_{\rm raw}\ge g^2\quad\text{almost surely}.\quad}
\tag{22}
\]

This is a conditional reflection-positive inequality, not an assertion that the two infinite half-spaces are conditionally independent. In particular, it is valid directly for the entire physical plane sigma-algebra.

Let \(Q_F\) be the plane marginal of the paired tilt \(F(F\circ\vartheta)/\mathbb E[F(F\circ\vartheta)]\). Since \(g\ge0\), (22) gives

\[
\boxed{\quad
\mathcal A(Q_F,P_0)
\ge\frac{\mathbb EF}{\sqrt{\mathbb E[F(F\circ\vartheta)]}}
=\left[1+
\frac{\operatorname{Cov}(F,F\circ\vartheta)}{(\mathbb EF)^2}
\right]^{-1/2}.
\quad}
\tag{23}
\]

This lemma is a physical-plane statement. Its proof does not obtain a physical affinity from an allocation affinity.

For \(F=e^{tX_+}\), one has \(\mathbb EF\ge1\) by centering and Jensen, and the covariance in (23) is \(\varepsilon_N(t)\). Denote the resulting plane law, before adding \(Y\), by \(Q_{N,t}\). Thus

\[
1-\mathcal A(Q_{N,t},P_0)\le\frac12\varepsilon_N(t),
\qquad
\operatorname{TV}(Q_{N,t},P_0)\le\sqrt{\varepsilon_N(t)}.
\tag{24}
\]

The second bound uses \(\operatorname{TV}(P,Q)\le\sqrt{1-\mathcal A(P,Q)^2}\).

## Central-slice correction

The omitted variable \(Y=2\beta a_0\) is measurable on the physical plane and has range of length \(4\beta\). Therefore \(P_{\theta_N,N}\) is exactly the tilt of \(Q_{N,t}\) by \(e^{\theta_NY}\).

For any probability law \(Q\) and any variable \(Y\) of range length \(4\beta\), the log partition function \(f(s)=\log Q(e^{sY})\) satisfies \(f''(s)=\operatorname{Var}_{Q_s}Y\le4\beta^2\). Integrating twice proves, for either sign of \(s\),

\[
\operatorname{Ent}(Q_s\mid Q),\;
\operatorname{Ent}(Q\mid Q_s)
\le2\beta^2s^2.
\tag{25}
\]

Pinsker's inequality and \(\operatorname{Ent}(P\mid Q)\ge-2\log\mathcal A(P,Q)\ge2[1-\mathcal A(P,Q)]\) then give

\[
\operatorname{TV}(P_{\theta_N,N},Q_{N,t})\le\beta|\theta_N|,
\qquad
\sqrt{1-\mathcal A(P_{\theta_N,N},Q_{N,t})}
\le\beta|\theta_N|.
\tag{26}
\]

Total variation and \(\sqrt{1-\mathcal A}\) obey their triangle inequalities. Combining (24)–(26), and using \((a+b)^2\le2a^2+2b^2\), proves (5).

## Entropy convergence

Let \(P=P_{\theta_N,N}\), \(Q=P_0\), and \(R=dP/dQ\). The full physical plane density is exactly

\[
R=\frac{\mathbb E[e^{\theta_NB_N}\mid\mathscr P]}
{M_N(\theta_N)}.
\tag{27}
\]

The source is bounded for every fixed \(N\), so the density is strictly positive and both relative entropies are finite. The energy Laplace estimate in [finite-segment-amplitude.md](finite-segment-amplitude.md), conditional Jensen, and \(M_N\ge1\) imply

\[
\mathbb E_QR^2\le C_2(t)=(1-4t^2)^{-1/2},
\qquad
\log M_N(\theta_N)\le-\frac12\log(1-t^2).
\tag{28}
\]

For \(d=\operatorname{TV}(P,Q)>0\),

\[
\mathbb E_Q(R-1)_+=\mathbb E_Q(1-R)_+=d.
\tag{29}
\]

Set \(H(R)=R\log R-R+1\). When \(R<1\), \(H(R)\le1-R\); when \(R\ge1\), \(H(R)\le(R-1)\log R\). Jensen's inequality under the probability measure \((R-1)_+dQ/d\) gives

\[
\begin{aligned}
\operatorname{Ent}(P\mid Q)
&=\mathbb E_QH(R)\\
&\le d+d\log\frac{\mathbb E_Q[(R-1)_+R]}d
\le d\left[1+\log\frac{C_2(t)}d\right].
\end{aligned}
\tag{30}
\]

For the reverse entropy, set \(J(R)=-\log R+R-1\). When \(R\ge1\), \(J(R)\le R-1\); when \(R<1\), \(J(R)\le(1-R)(-\log R)\). Conditional Jensen in (27), with \(\ell_N=\mathbb E[B_N\mid\mathscr P]\), gives

\[
-\log R\le-\theta_N\ell_N+\log M_N
\le|\theta_N\ell_N|+\log M_N.
\tag{31}
\]

Since \(0\le(1-R)_+\le1\), Cauchy–Schwarz yields

\[
\begin{aligned}
\operatorname{Ent}(Q\mid P)
&=\mathbb E_QJ(R)\\
&\le d(1+\log M_N)
+|\theta_N|\sqrt{I_N}\,
\sqrt{\mathbb E_Q(1-R)_+^2}\\
&\le d(1+\log M_N)+u_N(t)\sqrt d.
\end{aligned}
\tag{32}
\]

Equations (28), (30), and (32) prove (8)–(9). In conjunction with (5) and (10), they prove the rate (11). These estimates treat the actual physical density (27) throughout.

The [determinant extension](segment-moderate-amplitude.md) and subsequent [growing-slab theorem](slab-shape-response.md) enlarge this amplitude and observation window. The latter proves both entropy directions for the complete physical slab using finite-strip boundary projections before the transverse limit.

## Scope and verification

The proof uses only results already obtained for the specified critical straight state: allocation association, the energy \(n^{-2}\) bound, convex-order Laplace bounds, complete-half-space site reflection positivity, and the physical-plane Fisher estimate. The exponential covariance estimate and conditional affinity lemma are proved above. No central limit theorem, tilted-state covariance estimate, continuum assumption, or color-kernel mixing premise is needed.

The conditional reflection-positive localization was independently checked, including the necessity that the reflected half-space contain its shared plane and the \(L^2\) extension from local observables. The constants and the two entropy directions were independently derived from the proposed argument; the detailed audit is recorded in [segment-rp-covariance-review.md](../msg/segment-rp-covariance-review.md). The independent [written-theorem review](../msg/segment-slice-decoupling-review.md) checked every displayed estimate, both entropy directions, the uniform rates, and the complete physical-plane scope, and passed without required corrections.
