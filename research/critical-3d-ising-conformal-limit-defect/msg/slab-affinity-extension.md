# Quadratic finite-amplitude affinity on the physical slab

Research date: 2026-10-08. Baseline: b444987a37356be98330f050861fc3360ba8e2fd. This note proves an unrestricted extension of the complete physical slab affinity estimate, promoted to [the canonical theorem](../work/slab-affinity-response.md). The central mechanism is a finite transfer comparison with a physical mixed-amplitude model. The finite-segment pressure cancels the comparison's linear central-source term, leaving a quadratic thickness cost and a bounded remainder. The established Fisher estimate is used only to handle the small-distance regime and absorb that remainder.

## Statement

Use the notation of [tilted-slab-response.md](../work/tilted-slab-response.md):

\[
E_k=2\beta\alpha_{q_k},\quad
\mu_{N,\theta}\propto e^{\theta\sum_{k=-N}^{N}E_k}\mu_0,\quad
P_{N,h,\theta}=\mu_{N,\theta}|_{\mathscr S_h},
\quad \beta=\beta_c,
\tag{1}
\]

where \(\mathscr S_h\) observes all physical spins in \(|z|\le h\). Put

\[
n=N-h,\qquad d=|t-s|,\qquad
D=8\beta^2K_{\rm IR}^2,\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K_{\rm IR}^2\right).
\tag{2}
\]

The existing actual-state Fisher bound is \(I_{N,h}(\theta)\le W_{N,h}\le C_W[h+\log(2N)]\), uniformly for \(\theta\in[0,1]\). Also write

\[
L_n=\beta^2\left[1+\frac{4\pi^2}{3}K_{\rm IR}^2+
8K_{\rm IR}^2\log(2n)\right].
\tag{3}
\]

**Theorem.** There is a finite constant depending only on the fixed critical model such that

\[
\boxed{\quad
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le C_{\mathcal A}(t-s)^2[h+\log(2N)],
\quad s,t\in[0,1],\quad N\ge1,\quad0\le h<N.
\quad}
\tag{4}
\]

All observations retain physical spin orientations. The argument first proves transfer and partition inequalities uniformly on finite transverse strips. Those inequalities pass through finite observed marginals to the canonical full slab. Only after that passage is the canonical Fisher bound used.

## Transfer representation and a preliminary bound

At fixed transverse width, let \(T_0\) be the symmetric positive physical transfer matrix, with normalized positive Perron vector \(\psi_0\) and eigenvalue \(\lambda_0\). The same letter \(E\) denotes the diagonal one-slice observable taking values \(\pm2\beta\). Define

\[
M_\theta=e^{\theta E/2},\qquad
T_\theta=M_\theta T_0M_\theta,\qquad
v_\theta=M_\theta\psi_0,\qquad
a_\theta(k)=T_\theta^k v_\theta.
\tag{5}
\]

The endpoint factor \(M_\theta\) is essential. For a uniform source on \([-k,k]\),

\[
\mu_0e^{\theta\sum_{j=-k}^{k}E_j}
=\lambda_0^{-2k}\|a_\theta(k)\|_2^2,\qquad
P_{k,0,\theta}(x)=
\frac{a_\theta(k,x)^2}{\|a_\theta(k)\|_2^2}.
\tag{6}
\]

For \(u=\sqrt{a_s(n)a_t(n)}\) pointwise, the complete-slab affinity is exactly

\[
\mathcal A(P_{N,h,s},P_{N,h,t})
=\frac{\langle u,T_{(s+t)/2}^{2h}u\rangle}
{\|a_s(N)\|_2\|a_t(N)\|_2}.
\tag{7}
\]

The [independent transfer calculation](slab-affinity-swap-extension.md) proves

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le4\beta(s+t)h+\frac32L_nd^2,\qquad h\le N/2.
\tag{8}
\]

For clarity, its two ingredients are the pointwise growth bound
\(\lambda_0e^{-2\beta\theta}a_\theta(k)\le a_\theta(k+1)\le
\lambda_0e^{2\beta\theta}a_\theta(k)\), and the positive-vector interpolation

\[
\langle\sqrt{ab},a\rangle^2
\ge \|a\|_2^3\|b\|_2
\left(\frac{\langle a,b\rangle}{\|a\|_2\|b\|_2}\right)^3.
\tag{9}
\]

The latter follows from Hölder with exponents \(3/2\) and \(3\), after normalizing \(a,b\). A spectral Cauchy–Schwarz test with \(a_s(n-h)\), taking \(s\) to be the smaller amplitude, gives (8). This proof supplies an unrestricted \(O(h+d^2\log N)\) bound; it does not yet make the thickness cost quadratic.

## Length increment of the actual partition function

At the same fixed width, let

\[
F_\theta(\ell)=
\log\mu_0\exp\left(\theta\sum_{j=1}^{\ell}E_j\right),\qquad
p(\theta)=\lim_{\ell\to\infty}\frac{F_\theta(\ell)}{\ell}.
\tag{10}
\]

Here \(p\) is the finite-width transfer pressure. Its derivative is the homogeneous softened mean of \(E_0\), and it is convex. No transverse-width limit of its derivative is needed below.

Starting with a source of length \(\ell\), add a source of amplitude \(\theta\) at each of its two adjacent endpoints. Translation invariance makes the two singly extended partition functions equal. The double logarithmic difference is therefore \(\Delta_\ell^2F_\theta(\ell)\). The two added rungs are separated by \(\ell+1\). Integrating their covariance over their two amplitudes gives

\[
|\Delta_\ell^2F_\theta(\ell)|
\le\frac{D\theta^2}{(\ell+1)^2},\qquad \ell\ge1.
\tag{11}
\]

All four fields and every intermediate field are admissible. This is a response bound on the actual contiguous source, not a formal differentiation of its length.

The differences \(\Delta F_\theta(\ell)\) have a limit by absolute summability of (11). Their Cesàro limit is the pressure in (10), so the limit is \(p(\theta)\). Consequently

\[
|\Delta F_\theta(\ell)-p(\theta)|
\le D\theta^2\sum_{j=\ell}^{\infty}(j+1)^{-2}
\le\frac{D\theta^2}{\ell}.
\tag{12}
\]

In particular, for integers \(q\ge1\) and \(\ell>q\),

\[
\begin{aligned}
|F_\theta(\ell+q)-F_\theta(\ell)-q p(\theta)|
&\le\frac{D\theta^2 q}{\ell},\\
|F_\theta(\ell-q)-F_\theta(\ell)+q p(\theta)|
&\le\frac{D\theta^2 q}{\ell-q}.
\end{aligned}
\tag{13}
\]

These constants are independent of transverse width. A sign for the second difference is unnecessary.

## Central mean and variance

Define the weighted central observable

\[
H_c=\frac12E_{-h}+
\sum_{j=-h+1}^{h-1}E_j+\frac12E_h,\qquad h\ge1.
\tag{14}
\]

Its nonnegative weights sum to \(2h\). For \(h=0\), set \(H_c=0\), as required by the empty central transfer power in (7). The signed energy comparison gives, in every admissible field,

\[
\operatorname{Var}(H_c)\le2C_Eh.
\tag{15}
\]

Indeed, every weight is at most one, and the absolute covariance row sum is at most \(C_E\).

Under \(\mu_{N,b}\), compare the mean of \(H_c\) with the longitudinally homogeneous amplitude-\(b\) strip state. Raise all amplitudes outside \([-N,N]\) from zero to \(b\), first on a finite set and then exhaust the exterior. For every central position \(i\in[-h,h]\),

\[
\sum_{j\notin[-N,N]}|i-j|^{-2}
\le\frac1{N-i}+\frac1{N+i}\le\frac2n.
\]

The finite-width infinite-line limit is the unique homogeneous transfer state. The covariance bound therefore yields

\[
\left|\mu_{N,b}(H_c)-2h p'(b)\right|
\le\frac{4Dbh}{n}.
\tag{16}
\]

This is a direct finite-source comparison to the homogeneous state. It does not require a convergence rate for the bulk magnetization or exchange a longitudinal limit with a transverse one.

## A physical model with a common central amplitude

Orient the two amplitudes as \(a,b\), without yet prescribing which is larger. Let \(Q_b^{(a)}\) be the complete slab law of the physical model having amplitude \(b\) on \([-N,N]\), followed by the additional central tilt \(e^{(a-b)H_c}\).

For \(h\ge1\), the interior positions \(-h<j<h\) have amplitude \(a\), the two boundary positions have amplitude \((a+b)/2\), and the exterior source positions retain amplitude \(b\). At \(h=0\), the central change is empty and \(Q_b^{(a)}=P_{N,0,b}\). Every coupling is admissible. Its unnormalized transfer weight has boundary vectors \(a_b(n)\) and central kernel \(T_a^{2h}\).

Put

\[
u=\sqrt{a_a(n)a_b(n)},\qquad
Z_b^{(a)}=\langle a_b(n),T_a^{2h}a_b(n)\rangle.
\]

Because both \(P_{N,h,a}\) and \(Q_b^{(a)}\) now have central kernel \(T_a\), their exact affinity is

\[
\mathcal A(P_{N,h,a},Q_b^{(a)})
=\frac{\langle u,T_a^{2h}u\rangle}
{\|a_a(N)\|_2\sqrt{Z_b^{(a)}}}.
\tag{17}
\]

Assume \(h\le N/3\), so \(n\ge2h\). Cauchy–Schwarz with \(a_a(n-h)\), followed by (9), gives

\[
\langle u,T_a^{2h}u\rangle
\ge
\frac{\langle u,a_a(n)\rangle^2}{\|a_a(n-h)\|_2^2}
\ge
\frac{\|a_a(n)\|_2^3\|a_b(n)\|_2}
{\|a_a(n-h)\|_2^2}\,\mathcal A_n^3,
\tag{18}
\]

where \(\mathcal A_n=\mathcal A(P_{n,0,a},P_{n,0,b})\), and set \(\Phi_n=-\log\mathcal A_n\le L_nd^2/2\).

Let \(L=2n+1\), and let \(F_b^{(a)}(L+2h)\) be the physical log partition ratio with uniform amplitude \(b\) on the length-\(L+2h\) segment and central tilt \((a-b)H_c\). Converting every transfer norm in (17)–(18) using (6), with all powers of \(\lambda_0\) cancelling, yields

\[
-\log\mathcal A(P_{N,h,a},Q_b^{(a)})
\le3\Phi_n+\Psi,
\tag{19}
\]

\[
\Psi=
F_a(L-2h)+\frac12F_a(L+2h)-\frac32F_a(L)
+\frac12\left[F_b^{(a)}(L+2h)-F_b(L)\right].
\tag{20}
\]

No estimate on a nonphysical geometric boundary variance has been used: (18) is a positive transfer test, while all four free energies in (20) are ordinary physical partition functions.

## Cancellation of the linear term

Write \(\delta=b-a\), so \(d=|\delta|\). Along the central interpolation from \(b\) to \(a\), (15) gives

\[
F_b^{(a)}(L+2h)
\le F_b(L+2h)-\delta\,\mu_{N,b}(H_c)
+C_Eh\delta^2.
\tag{21}
\]

The initial mean in this formula is retained; it is not assumed zero. Use (13) for the three length increments in (20), with \(q=2h\), and use (16) for the central mean. The result is

\[
\Psi\le
h\left[p(b)-p(a)-(b-a)p'(b)\right]
+\frac12C_Ehd^2+R_{N,h},
\tag{22}
\]

where a uniform convenient remainder is

\[
R_{N,h}
=\frac{2Dh}{L-2h}+\frac{2Dh}{L}+\frac{2Dh}{n}
\le\frac{5Dh}{n}\le\frac52D,
\qquad h\le N/3.
\tag{23}
\]

For the mean replacement, the absolute error is at most
\(\frac12|\delta|\cdot4Dbh/n\le2Dh/n\). The first two terms of (23) bound the backward \(a\) increment, half of the forward \(a\) increment, and half of the forward \(b\) increment. The bound \(L-2h\ge n+1\) uses \(n\ge2h\).

Convexity of the physical pressure implies

\[
p(b)-p(a)-(b-a)p'(b)\le0
\tag{24}
\]

for either orientation of the pair. Therefore (19)–(23) prove

\[
\boxed{\quad
-\log\mathcal A(P_{N,h,a},Q_b^{(a)})
\le3\Phi_n+\frac12C_Ehd^2+R_{N,h},
\qquad h\le N/3.
\quad}
\tag{25}
\]

The bound remains valid at \(h=0\), where \(H_c=0\) and the remainder vanishes.

## An admissible change of central amplitude

Suppose \(0<d\le1/3\). At least one orientation \(a,b\) satisfies \(2a-b\in[0,1]\). Otherwise, writing \(x=\min(s,t)\), \(y=\max(s,t)\), the simultaneous inequalities \(2x-y<0\) and \(2y-x>1\) would imply \(3(y-x)>1\).

For this orientation, \(Q_b^{(a)}\) is the tilt of \(P_{N,h,b}\) by the slab-measurable source \((a-b)H_c\). Its double tilt also remains admissible: for \(h\ge1\), the interior amplitude is \(2a-b\) and its endpoint amplitude is \(a\); at \(h=0\) there is no change. The bound (15) on the second derivative of the central log partition function gives

\[
D_2(Q_b^{(a)}\Vert P_{N,h,b})
 :=\log\mathbb E_{P_{N,h,b}}
 \left(\frac{dQ_b^{(a)}}{dP_{N,h,b}}\right)^2
\le2C_Ehd^2.
\tag{26}
\]

This uses the exact second difference \(f(2u)-2f(u)+f(0)\), with \(u=a-b\), whose integral weights have total \(u^2\). It does not extrapolate a source beyond the critical interval.

For any positive probability densities \(P,Q,R\), two Cauchy–Schwarz inequalities give

\[
\mathcal A(Q,R)^2
\le\mathcal A(P,R)
\left(\int\frac{Q^2}{P}\right)^{1/2}.
\tag{27}
\]

Indeed,
\[
\mathcal A(Q,R)
=\int (PR)^{1/4}
\left[Q(R/P)^{1/2}\right]^{1/2}
\le\mathcal A(P,R)^{1/2}
\left(\int Q\sqrt{R/P}\right)^{1/2},
\]
and the final integral is at most \((\int Q^2/P)^{1/2}\).

Apply (27) with \(P=P_{N,h,b}\), \(Q=Q_b^{(a)}\), and \(R=P_{N,h,a}\), then use (25)–(26). The resulting finite-width bound is

\[
\begin{aligned}
-\log\mathcal A(P_{N,h,a},P_{N,h,b})
&\le6\Phi_n+2C_Ehd^2+2R_{N,h}\\
&\le3L_nd^2+2C_Ehd^2+5D,
\qquad h\le N/3,\quad d\le1/3.
\end{aligned}
\tag{28}
\]

This is the needed finite-strength estimate up to a uniform additive constant.

## Canonical passage and the two regimes

First pass (28) from the finite strips to each finite observed physical slab set. Data processing increases affinity, and local convergence passes the bounded source tilts and all finite observed probabilities. Exhausting the slab passes affinity through conditional likelihood martingale convergence. Thus (28) holds for the canonical complete physical slab.

Now use the independently established canonical Fisher theorem. Put \(x=W_{N,h}d^2\). If \(x\le4\), its distance bound gives

\[
\mathcal A(P_{N,h,s},P_{N,h,t})\ge1-x/8\ge1/2,
\qquad
-\log\mathcal A(P_{N,h,s},P_{N,h,t})\le x/4.
\tag{29}
\]

If \(x>4\), the constant in (28) obeys \(5D\le(5D/4)x\). Thus for every \(d\le1/3\) and \(h\le N/3\),

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le d^2\left[
3L_n+2C_Eh+\frac{1+5D}{4}W_{N,h}\right].
\tag{30}
\]

The common right side is a convenient upper bound in both regimes. The Fisher estimate has only been used where the affinity is already bounded away from zero; no global exponential bound was inferred from Fisher path length alone.

If \(d>1/3\) and \(h\le N/3\), use (8):

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le d^2\left[72\beta h+\frac32L_n\right].
\tag{31}
\]

Finally, if \(h>N/3\), data processing and the full-source variance bound give

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le\frac18C_E(2N+1)d^2
\le\frac18C_E(6h+1)d^2.
\tag{32}
\]

Equations (30)–(32), together with \(L_n=O(\log(2N))\) and \(W_{N,h}=O(h+\log(2N))\), prove (4).

## Consequence and scope

The theorem bounds the order-one-half Rényi divergence of every complete physical slab by \(2C_{\mathcal A}d^2[h+\log(2N)]\), at arbitrary admissible amplitudes. In particular, a unit-strength segment through a fixed-thickness slab has affinity bounded below by a power of \(N\). The explicit preliminary bound remains useful:

\[
\mathcal A(P_{N,h,0},P_{N,h,1})
\ge e^{-4\beta h}
\exp\left[-\frac{3\beta^2}{2}
\left(1+\frac{4\pi^2}{3}K_{\rm IR}^2\right)\right]
[2(N-h)]^{-12\beta^2K_{\rm IR}^2},
\qquad h\le N/2.
\tag{33}
\]

This bound tends to zero with segment length and therefore does not establish a nonzero overlap of the entire translated line states or a uniform Perron overlap. No sharper relative-entropy window is claimed.

The transfer representation is finite-width only. The central changes and every free-energy difference are actual admissible physical source changes. The pressure used in the cancellation is the finite-width transfer pressure and never requires an infinite-width Markov identity. The final small-distance absorption takes place after the canonical inequality passage.

The preliminary transfer estimate has an independent written check in [slab-affinity-swap-extension.md](slab-affinity-swap-extension.md). The independent [reference audit](slab-affinity-reference.md) and [final written-file review](slab-affinity-extension-review.md), supported by the [pressure-cancellation derivation](slab-affinity-pressure-review.md), passed all 33 equations and all parameter regimes. The research lead also read and reconstructed the complete proof. The empty central-source convention at \(h=0\) and the corresponding qualification of the two-boundary amplitude description were incorporated. No previous proof check was rerun, and no navigation file or commit was changed.

## Uniform-width interface

The subsequent [canonical addendum](../work/slab-affinity-response.md#uniform-width-and-exterior-swap), equations (34)–(36), strengthens the result to a width-independent finite-strip theorem and bounds the exact exterior-swap affinity. The new [signed-row moment corollary](../work/signed-spatial-third-response.md#uniform-score-moment), (13c), supplies the uniform fourth moment that the original slab proof deliberately did not assume. Substitution into its existing boundary-variance calculation gives uniform finite-width Fisher information; the same final regime split can therefore be performed before the width limit. The exact finite-strip swap factor then obeys \(-\log\mathcal A(Q_{s,t},Q_{t,s})\le C_{\rm swap}(t-s)^2[h+\log(2N)]\), and this inequality passes to the canonical physical slab. The exact factorization itself remains a finite-width identity.

The actual addenda passed the independent [uniform-width review](slab-affinity-reference.md#uniform-width-interface-review), the [moment interface check](tilted-slab-swap-factor.md#uniform-moment-interface-check), and the research lead's reconstruction.
