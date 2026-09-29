# The round spectral cone from finite polynomial mirrors

Written 2026-09-29. Complete independent written reviews passed. The [coordinate cone theorem](polynomial-coordinate-cone.md) can be strengthened to the full round cone on the entire coordinate-time polynomial OS space:

\[
\boxed{\qquad H_i\ge\sqrt{P_j^2+P_k^2},
\qquad \{i,j,k\}=\{1,2,3\}.\qquad}
\tag{1}
\]

The operator inequality means joint spectral support in \(E\ge|p|\). The extra step propagates the two-sided normal continuation around a spatial momentum circle. Throughout the proof the observable and its finite cubic orbit are fixed. No identity under continuous rotation of an observable, or invariance of its spectral weights, is assumed.

## Retained input

Use exactly the hypotheses, OS construction, finite polynomial orbit, and auxiliary Yukawa regularization from the coordinate-cone note. In particular, fix a compact-test polynomial \(B\), its finite orbit, a support margin \(A>2R\), and \(m>0\). Write

\[
F_m(q,p_1,p_2)
=\mathcal F\bigl[C_B(x)G_m(x)\bigr](q,p_1,p_2).
\tag{2}
\]

This is a continuous matrix density. Its two normal half-plane branches have the delayed Cauchy-transform representation in that note, with a positive matrix spectral measure. The bound

\[
\|F_m(q,p)\|\le
C e^{A|\Im q|}(1+|\Re q|^{-1})
\tag{3}
\]

holds when any inherited normal is used as the complex coordinate, uniformly in the other real momentum coordinates. Its separate logarithmic strips give a joint diamond

\[
|\arg q_1|+|\arg q_2|<\frac\pi2,
\qquad \Re q_1,\Re q_2>0,
\tag{4}
\]

for every orthogonal inherited pair, with the third coordinate real. All compact-set bounds are uniform in that third real coordinate. Either sign of either coordinate is available, by using the corresponding normal half-plane branch.

For fixed real \(p>0\) and real \(u\), the diagonal diamond produces a single germ on \(|q|<p\) for \(F_m(q,p,u)\). It agrees with both original normal branches on their half-disks. This is the two-sided disk conclusion already proved in the coordinate-cone note; the proof below uses this germ, not just the resulting support inequality.

## Entire spatial angle at real normal momentum

Fix a spatial radius \(r>0\). For real \(q\), consider

\[
f(q,\theta)=F_m(q,r\cos\theta,r\sin\theta).
\tag{5}
\]

This has a single entire, \(2\pi\)-periodic continuation in \(\theta\). Moreover, for every compact \(K\subset\mathbb C\),

\[
\sup_{q\in\mathbb R,\ \theta\in K}\|f(q,\theta)\|<\infty.
\tag{6}
\]

To prove this, use the diamonds (4) in the purely spatial coordinate frame and in the spatial frame turned by \(\pi/4\). Both frames consist of inherited normals. In a given chart, write \(\theta-\phi=a+ib\), where \(\phi=0\) or \(\pi/4\), and choose signs \(\varepsilon_1,\varepsilon_2\) so that the coordinates \(q_1=\varepsilon_1r\cos(a+ib)\), \(q_2=\varepsilon_2r\sin(a+ib)\) have positive real parts. If \(a\) lies strictly inside the corresponding real quadrant, their argument magnitudes satisfy

\[
\tan|\arg q_1|\,
\tan|\arg q_2|
=\tanh^2 b<1.
\tag{7}
\]

Their sum is therefore below \(\pi/2\), exactly as required in (4). Coordinate and \(\pi/4\)-turned charts cover every finite complex \(\theta\). Each overlap is a connected vertical strip and contains a real interval, so its continuations agree by the identity theorem. The same argument proves periodicity.

The uniformity in (6) is substantive. After reducing real angles modulo \(2\pi\), one of the two frames can always keep the real angular coordinate at least \(\pi/8\) from its quadrant boundaries. On a compact complex angular set, (7) then has a uniform strict margin. The two complex momentum coordinates stay bounded and bounded away from zero. The log-diamond bounds are thus uniform on finitely many compact charts, and their untouched real transverse coordinate is precisely \(q\). Bound (3) and its diamond construction were uniform in that coordinate. This proves (6), without rotating \(B\).

## A common normal disk on a real angular interval

Choose

\[
0<p_*<r,
\qquad I=[-a,a],\quad 0<a<\frac\pi2,
\qquad r\cos a>p_*.
\tag{8}
\]

For every real \(\theta\in I\), the coordinate-cone disk for the positive spatial component \(r\cos\theta\) supplies a holomorphic function of \(q\) on

\[
D=\{q\in\mathbb C:|q|<p_*\}.
\tag{9}
\]

These functions are uniformly bounded for \(q\) on any compact subset of \(D\), uniformly in \(\theta\in I\). Indeed, on such a compact subset the diagonal coordinates

\[
q_\pm=\frac{r\cos\theta\pm q}{\sqrt2}
\]

stay bounded away from zero and remain in a compact subdiamond, since \(|q|<p_*<r\cos a\). The untouched real coordinate \(r\sin\theta\) does not affect the uniform estimate.

The disk germs depend continuously on real \(\theta\). If \(\theta_\ell\to\theta\), their uniform holomorphic bounds give a normal family on \(D\). Every subsequential limit agrees with the intended germ on a real \(q\)-interval by continuity of the original Fourier density. Uniqueness therefore gives locally uniform convergence on \(D\). This avoids presuming joint analyticity in \((q,\theta)\) at this stage.

## Propagating arbitrary angular decay

Take the Chebyshev coefficients of those disk germs on \(I\):

\[
\begin{aligned}
b_0(q)&=\frac1\pi\int_0^\pi f(q,a\cos t)\,dt,\\
b_\ell(q)&=\frac2\pi\int_0^\pi
f(q,a\cos t)\cos(\ell t)\,dt,
\qquad\ell\ge1.
\end{aligned}
\tag{10}
\]

Each coefficient is holomorphic on \(D\). For every compact \(K\subset D\), its norm is bounded by a constant \(M_K\) independent of \(\ell\).

For real \(q\), the entire angular continuation and (6) give arbitrarily fast exponential coefficient decay: for every \(T>1\),

\[
\|b_\ell(q)\|\le C_T T^{-\ell},
\qquad q\in D\cap\mathbb R.
\tag{11}
\]

Here use the Bernstein ellipse \(\theta=a(\zeta+\zeta^{-1})/2\), \(|\zeta|=T\), and absorb the usual factor two into \(C_T\). That ellipse is a compact subset of the complex angular plane, so (6) makes \(C_T\) uniform in real \(q\).

Fix a target compact \(K\subset D\). Choose radii \(\sup_{q\in K}|q|<\rho<\rho'<p_*\), a nontrivial closed positive real interval \(J\subset(\rho,\rho')\), and a concentric disk \(D'\) with \(J\cup K\subset D'\Subset D\). In particular \(K\) is disjoint from the slit. For each scalar matrix entry of \(b_\ell\), apply the maximum principle for the subharmonic function \(\log|b_\ell|\) in \(D'\setminus J\). If \(\omega(q)\) is the harmonic measure of the slit \(J\), the two-constants estimate gives

\[
|b_\ell(q)|
\le M^{1-\omega(q)}(C_TT^{-\ell})^{\omega(q)}.
\tag{12}
\]

The constants may be increased to be at least one. The slit has positive capacity; its harmonic measure is positive and harmonic in the slit disk. Compactness and the strict separation from its boundary give \(\omega(q)\ge\beta_K>0\) on \(K\). It follows that

\[
\sup_{q\in K}\|b_\ell(q)\|
\le C_{K,T}T^{-\beta_K\ell}.
\tag{13}
\]

Because \(T\) is arbitrary, this is still arbitrarily fast exponential decay on every \(q\)-compact. The Chebyshev polynomials \(T_\ell(\theta/a)\) grow at most exponentially in \(\ell\) on every compact complex angular set. Consequently

\[
\widetilde f(q,\theta)
=\sum_{\ell\ge0}b_\ell(q)T_\ell(\theta/a)
\tag{14}
\]

converges normally on \(D\times\mathbb C\) and is jointly holomorphic there.

For \(\theta\in I\), Chebyshev completeness and continuity identify (14) with the original disk germ. For each real \(q\in(-p_*,p_*)\), both (14) and the function constructed in (5) are entire in \(\theta\) and agree on \(I\). They therefore agree for every complex \(\theta\).

## Killing the actual jump at every spatial angle

Fix any real \(\theta\). Formula (14) now gives a single holomorphic \(q\)-disk \(|q|<p_*\). On its positive real interval it equals the right normal branch (3), and on its negative real interval it equals the left normal branch. The identity theorem identifies both half-disks with the same continuation. Matrix Stieltjes inversion, exactly as in the coordinate-cone proof, therefore gives

\[
M_A((0,p_*),r\cos\theta,r\sin\theta)=0.
\tag{15}
\]

Letting \(p_*\uparrow r\), the regularized measure has no mass with \(0<E<|p|\). Its original support \(E\ge m>0\) handles zero energy. Thus the entire joint regularized spectral measure lies in the round cone.

The positive-convolution recovery from [the coordinate-cone note](polynomial-coordinate-cone.md#removing-the-auxiliary-yukawa-factor) applies unchanged. If the original measure had positive mass on a compact set with \(E<|p|-\delta\), adding a sufficiently small positive Yukawa shell neighborhood would retain a strict round-cone violation, by the reverse triangle inequality. This contradicts the regularized conclusion. Forward translation preserves spectral support, and compact polynomial vectors are dense, so (1) holds on the full OS Hilbert space.

## Consequence and limit

For every pair of polynomial OS vectors, and in fact every \(A,B\in\mathcal H_n\), the common translation matrix element is holomorphic on the round tube

\[
\Re z_0>|\Im z_\perp|,
\qquad
\left|\langle A,e^{-z_0H_n}e^{iz_\perp\cdot P_n}B\rangle\right|
\le\|A\|\,\|B\|.
\tag{16}
\]

The combined multiplier is defined by joint functional calculus. The round cone bounds its modulus by one, with an exponential margin on compact subsets of the tube. This controls the nonlinear sector as well as the linear one, including translations of fixed pair clusters.

This is a spectral support theorem. It does not show that a simultaneous continuous rotation acts unitarily on the full hierarchy, or that the spectral matrix weights are invariant under such rotations. The analytic continuation around momentum circles used above was continuation of the same matrix function, not a covariance identity. The subsequent [point insertion theorem](point-operator-rotation.md) uses the additional global contact-free bound \(C(x)\le A|x|^{-p}\), \(1<p<2\), to construct ordered joint tubes and prove \(S_n\) rotations when \(np/2<4\). That conditional result includes four points for every target-range pure-power limit. All-order rotations and special conformal covariance remain unproved.

## Review

Two independent collaborating reviewers and the research lead read and passed the complete proof. Checks covered spatial chart gluing for the fixed orbit, uniformity in the untouched real momentum, the common diagonal disks, Vitali continuity, Chebyshev normalization and identification, slit-domain propagation with arbitrary exponential rate, both normal branches, matrix jump cancellation, positive-convolution recovery, dense-state passage, and the full translation tube. The proof is restricted to coordinate-time OS spaces and does not assert rotational covariance of the hierarchy.
