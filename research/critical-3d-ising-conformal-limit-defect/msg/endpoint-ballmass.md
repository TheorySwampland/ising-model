# Almost volume-order spread of a conditioned source

Research date: 2026-10-08. The state is the prescribed homogeneous critical free state on the three-dimensional nearest-neighbor Ising lattice. All four profiles \(f_i\in C_c^\infty(\mathbb R^3)\) are fixed, nonnegative, and nonzero. Their supports may be taken pairwise disjoint as in the research task. Radial monotonicity is unnecessary for this result.

## Result

Write
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad
D_R=\sum_{x_1,\ldots,x_4}\prod_{i=1}^4w_{i,R}(x_i)Q(x_1,x_2,x_3,x_4),
\]
where \(b_R>0\) and \(Q=-U_4\ge0\). The collision-conditioned first-source marginal, defined directly through finite critical spin-moment sums, is
\[
\pi_{1,R}(x)=\frac{w_{1,R}(x)Q(\sigma_x,M_{2,R},M_{3,R},M_{4,R})}{D_R}.
\tag{1}
\]
For every integer \(k\ge1\), there are constants \(C_k,R_k<\infty\), depending only on the fixed profiles, the critical state, and \(k\), such that
\[
\boxed{\quad
\|\pi_{i,R}\|_\infty
\le C_k R^{-3+18/(k+3)},\qquad R\ge R_k,\quad i=1,2,3,4.
\quad}
\tag{2}
\]
In particular, for every \(\varepsilon>0\),
\[
\boxed{\quad
\sup_z\pi_{i,R}\bigl(z+[-r,r]^3\bigr)
\le \min\{1,C_\varepsilon(1+r)^3R^{-3+\varepsilon}\}.
\quad}
\tag{3}
\]
Thus, for every fixed \(\delta\in(0,1)\),
\[
\sup_z\pi_{i,R}\bigl(z+[-R^{1-\delta},R^{1-\delta}]^3\bigr)
\longrightarrow0.
\tag{4}
\]
For two independent draws \(X,X'\) from the same marginal,
\[
\mathbb P(\|X-X'\|_\infty\le r)
\le C_\varepsilon(1+r)^3R^{-3+\varepsilon},
\qquad
\sum_x\pi_{i,R}(x)^2\le C_\varepsilon R^{-3+\varepsilon}.
\tag{5}
\]
Since each marginal is supported on at most \(CR^3\) sites, the reverse bounds \(\|\pi_{i,R}\|_\infty\ge cR^{-3}\) and \(\sum_x\pi_{i,R}(x)^2\ge cR^{-3}\) follow from normalization and Cauchy–Schwarz. Therefore both quantities have the exact logarithmic exponent
\[
\|\pi_{i,R}\|_\infty=R^{-3+o(1)},
\qquad
\sum_x\pi_{i,R}(x)^2=R^{-3+o(1)}.
\tag{5a}
\]
The Shannon entropy likewise equals \(3\log R+o(\log R)\), using \(-\sum_x\pi(x)\log\pi(x)\ge-\log\|\pi\|_\infty\) and the support-cardinality upper bound.

This substantially improves the previously proved \(C/\chi_R\) one-site estimate and its volume-counting ball bound. The proof uses translation invariance, smoothness of all four unchanged profiles, and the polynomial source-transport inequality. It assumes no positive normalized fourth-cumulant limit. It does not prove macroscopic nonconcentration: a concentration radius such as \(R/\log R\) is not ruled out by (3).

## Finite source comparison

The exact finite-graph input is the previously proved [marked-source transport inequality](shifted-source-transport.md):
\[
Q(a,b,c,d)\ge G(a,z)Q(z,b,c,d).
\tag{6}
\]
It holds for marked occurrences, including coincident labels, and can be applied separately to any coordinate. At each fixed \(R\), pass (6) and all finite source sums through free outer boxes before using translation invariance. No translation comparison between finite free boxes is made.

Let \(K_i=\operatorname{supp}f_i\), and define the finite relative-coordinate set
\[
\mathcal U_R=
\left\{(u_2,u_3,u_4)\in(\mathbb Z^3)^3:
u_j/R\in K_j-K_1,\ j=2,3,4\right\}.
\]
Its cardinality is at most \(CR^9\). It includes every relative tuple that can contribute to any derivative of the smooth product used below, because derivatives of a smooth compactly supported function are supported in its support. Put
\[
Q_{*,R}=\max_{\mathcal U_R}Q(0,u_2,u_3,u_4),
\qquad
A_{i,R}=\sum_xf_i(x/R)\asymp R^3.
\]
For sufficiently large \(R\), \(\mathcal U_R\) is nonempty and \(Q_{*,R}>0\). Positivity follows, for example, from (6), the exact repeated-label identity, and positivity of two-point correlations along finite lattice paths.

Fix a constant \(L<\infty\), depending only on the four supports, large enough that
\[
\|x_j-(x_1+u_j)\|_\infty\le LR
\]
whenever \(x_i/R\in K_i\) and \(\mathbf u\in\mathcal U_R\). Let
\[
\tau_R=\min_{\|v\|_\infty\le LR}G(0,v)>0.
\]
Translate a maximizing tuple by \(x_1\), then move only its other three coordinates using (6). Every original source tuple satisfies
\[
Q(x_1,x_2,x_3,x_4)
\ge\tau_R^3Q_{*,R}.
\]
Independent summation of the four weights gives the exact finite-smear estimate
\[
\boxed{\quad
D_R\ge b_R^4\tau_R^3Q_{*,R}\prod_{i=1}^4A_{i,R}.
\quad}
\tag{7}
\]
Both the unknown fourth-cumulant amplitude and \(b_R\) will cancel. The all-direction critical lower bound already used in the transport note is
\[
G(0,v)\ge\frac{c}{(1+\|v\|_\infty)^2},
\qquad\text{hence}\qquad \tau_R\ge c_LR^{-2}.
\tag{8}
\]
Its primary source is [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2). No critical power-law asymptotic is substituted for this bound.

## Smooth extension

Set \(u_1=0\). Define, for \(t\in\mathbb R^3\),
\[
H_R(t)=\frac{R^3b_R^4}{D_R}
\sum_{\mathbf u\in\mathcal U_R}
Q(0,u_2,u_3,u_4)
\prod_{i=1}^4 f_i(t+u_i/R).
\tag{9}
\]
This is a finite sum of nonnegative smooth functions, with support contained in the fixed compact set \(K_1\). Translation invariance gives the exact sampling identity
\[
H_R(x/R)=R^3\pi_{1,R}(x),
\qquad
R^{-3}\sum_{x\in\mathbb Z^3}H_R(x/R)=1.
\tag{10}
\]
Derivatives act only on the fixed profiles, never on a spin correlation. For every multi-index \(\alpha\), the product rule, \(|\mathcal U_R|\le CR^9\), and (7) imply
\[
\begin{aligned}
\|\partial^\alpha H_R\|_\infty
&\le C_\alpha\frac{R^{12}b_R^4Q_{*,R}}{D_R}\\
&\le C_\alpha\tau_R^{-3}
\le C_\alpha'R^6.
\end{aligned}
\tag{11}
\]
This is the structural estimate at finite \(R\). Its middle form requires no critical exponent; (8) supplies the last form. In particular, arbitrary smallness of the actual \(D_R\) does not worsen the bound.

## Continuous mass comparison

The lattice normalization in (10) must be compared to the continuous integral before applying interpolation. Here the fixed support and the availability of every derivative order are essential.

Use the Fourier convention \(\widehat H(\xi)=\int e^{-it\cdot\xi}H(t)\,dt\). For every integer \(m\ge1\), integration by parts with \((1-\Delta)^m\), fixed support, and (11) gives
\[
|\widehat H_R(\xi)|\le C_mR^6(1+|\xi|^2)^{-m}.
\]
Poisson summation for the smooth compactly supported function \(H_R\) and (10) yield
\[
1=\sum_{n\in\mathbb Z^3}\widehat H_R(2\pi Rn).
\]
For \(m\ge4\), the nonzero modes are absolutely summable and satisfy
\[
\left|\int H_R(t)\,dt-1\right|
\le C_mR^{6-2m}\sum_{n\ne0}|n|^{-2m}
\le C_m'R^{6-2m}.
\tag{12}
\]
Taking \(m=4\) proves \(\|H_R\|_1\le2\) for all sufficiently large \(R\), since \(H_R\ge0\). This passage controls the discretization error independently of the unknown deficit amplitude.

## Interpolation proof

Fix \(k\ge1\). Choose a real Schwartz kernel \(K\) with integral one and with all moments of orders \(1,\ldots,k-1\) equal to zero. Such a kernel is obtained by taking its Fourier transform to be a real even smooth compactly supported function identically one near zero. Positivity of \(K\) is not required.

For \(K_h(t)=h^{-3}K(t/h)\), Taylor's theorem and the vanishing moments give
\[
\|H_R-K_h*H_R\|_\infty
\le C_kh^k\max_{|\alpha|=k}\|\partial^\alpha H_R\|_\infty
\le C_k'h^kR^6.
\tag{13}
\]
The continuous mass comparison gives
\[
\|K_h*H_R\|_\infty
\le \|K_h\|_\infty\|H_R\|_1
\le C_kh^{-3}.
\tag{14}
\]
Choose \(h=R^{-6/(k+3)}\). Combining (13) and (14) gives
\[
\|H_R\|_\infty\le C_kR^{18/(k+3)}.
\]
Equation (10) proves (2) for the first endpoint. Relabeling the four fixed profiles proves the same statement for every endpoint. For any prescribed \(\varepsilon>0\), choose a fixed \(k\) with \(18/(k+3)\le\varepsilon\), then let \(R\to\infty\). No derivative order or profile is changed as a function of \(R\).

Counting lattice sites proves (3). To obtain (4), choose \(\varepsilon<3\delta\); its upper bound is \(C_\varepsilon R^{-3\delta+\varepsilon}\). Averaging (3) over the independent center \(X'\) gives (5).

## Scope

The finite-volume first-source law conditioned on joining is exactly the finite-box version of (1), by switching. At fixed \(R\), its numerator and denominator are finite spin-moment sums and converge through free outer boxes; (7) ensures that the limiting denominator is positive. Equations (2)–(5) concern this resulting critical endpoint law. No convergence of a nonlocal current event or growing-volume component law is asserted.

The four probes and their normalizations remain unchanged. This proof neither supplies a nonzero standardized fourth cumulant nor converts endpoint diffusion into a lower bound for occupation of a specified source-excluding shell. It gives almost volume-order one-endpoint spread: all polynomially submacroscopic balls have vanishing mass, while a uniform \(CR^{-3}\) one-site bound and fixed-fraction macroscopic separation remain open here.

## Review

The source-transport input and critical all-direction lower bound were previously audited in the linked note. The complete new proof passed an [independent written review](endpoint-ballmass-review.md), including the three-source comparison, derivative-support accounting, exact lattice sampling identity, Poisson normalization with growing seminorms, signed high-order mollifier, and the entropy and collision corollaries. Minor inline-math formatting was repaired. No numerical scan, new test suite, or Git commit was used.
