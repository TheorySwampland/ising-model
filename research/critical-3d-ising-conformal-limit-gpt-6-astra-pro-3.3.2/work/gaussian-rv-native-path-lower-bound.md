# Gaussian regular variation and the native-path Binder lower bound

Research date: 2026-10-06. Ising 3.3.2 law branch. This is a new short deduction and normalization audit. The existing native-path-capacity-anchor.md was read completely; no frozen or canonical file was changed. No numerical, symbolic, current-count, or graph test was run.

**Result.** In the prescribed critical free nearest-neighbor Ising state on the complete lattice \(\mathbb Z^3\), assume only the Gaussian variance regular variation specified below, with \(\alpha\in[3/2,2)\). Then the actual variance-normalized Gaussian Binder defect satisfies
\[
\boxed{B_N\ge c\frac{\mathcal H_N}{N^2}
=cN^{1-p}L(N),\qquad p=3-\alpha\in(1,3/2],\quad
L(N)=\mathcal H_N/N^\alpha.}
\tag{GP1}
\]
The bound holds for every sufficiently large real \(N\). In particular, its proof does not require a prior two-sided pointwise power envelope or a fixed pure-power amplitude. This is the slowly varying version of the path bound already proved under a pure power envelope in the old note.

## 1. Actual source and the two retained inputs

Write
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E(w_N\cdot\sigma)^2,\qquad
Y_N=(w_N\cdot\sigma)/\sqrt{V_N},\qquad
B_N=3-EY_N^4.
\]
Put
\[
\mathcal H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\quad
\pi_N(x)=\frac{G(x)e^{-|x|^2/(4N^2)}}{\mathcal H_N},\quad
M(R)=\sum_{|x|\le R}G(x).
\]
Here \(|x|\) is Euclidean, and cubes and path shells below use \(|x|_\infty\). These norm conventions are kept separate.

Assume
\[
V_{\lambda N}/V_N\longrightarrow\lambda^{3+\alpha}
\quad\text{for every }\lambda>0,\qquad \alpha\in[3/2,2).
\tag{GP2}
\]
The complete Gaussian square completion and Poisson sum, GM9–GM11, give
\[
V_N=\pi^{3/2}N^3\mathcal H_N(1+e_N),\qquad
|e_N|\le Ce^{-cN^2}.
\tag{GP3}
\]
Thus \(\mathcal H_{\lambda N}/\mathcal H_N\to\lambda^\alpha\), and the positive function \(L(N)=\mathcal H_N/N^\alpha\) is slowly varying.

For clarity, the radial measure in this deduction is a genuine positive measure. Exactly,
\[
E_{\pi_N}\exp\!\left(-s|x|^2/(4N^2)\right)
=\frac{\mathcal H_{N/\sqrt{1+s}}}{\mathcal H_N}
\longrightarrow(1+s)^{-\alpha/2}.
\]
The already proved tightness and uniqueness argument in GM43 identifies the gamma limit of shape \(\alpha/2\). For a fixed \(r>0\), the bounded test
\(e^\lambda\mathbf1_{\{\lambda\le r^2/4\}}\) has only a discontinuity at a non-atom of that limit. Consequently GM44 gives
\[
\frac{M(rN)}{\mathcal H_N}
\longrightarrow
c_\alpha r^\alpha,\qquad
c_\alpha=\frac1{2^\alpha\Gamma(1+\alpha/2)}>0.
\tag{GP4}
\]
No pointwise or angular asymptotic is asserted by GP4.

The second input is the actual all-real-scale source-distance lower bound (4.7) of native-path-capacity-anchor.md. For this fixed nonzero nonnegative Schwartz probe there are constants \(c,\rho>0\) such that
\[
\frac{B_N}{2}\ge\frac c{N^3}
\sum_{|z|_\infty\le\lfloor\rho N\rfloor}
G(z)\frac{1+|z|_\infty}
 {1+2\sum_{j=1}^{|z|_\infty}\Gamma(j)},
\qquad
\Gamma(j)=\sup_{|z|_\infty\ge j}G(z).
\tag{GP5}
\]
The source in that theorem is exactly \(w_N\), its normalizer is exactly \(V_N\), and its fourth defect is \(B_N/2\).

## 2. Summable path energy and the direct deduction from (4.7)

Let \(q(j)=G(je_1)\). Native MMS gives
\[
q(|z|_1)\le G(z)\le q(|z|_\infty),\qquad
\Gamma(j)=q(j).
\tag{GP6}
\]
The last equality uses the axis point \(je_1\) for the reverse bound and axial monotonicity for the supremum.

For sufficiently large integer \(j\), the cube
\(|z|_\infty\le\lfloor j/3\rfloor\) has at least \(cj^3\) sites, satisfies \(|z|_1\le j\), and has its Gaussian weight in \(\mathcal H_j\) bounded below by a fixed positive constant. Hence
\[
q(j)\le C\mathcal H_j/j^3.
\tag{GP7}
\]
This upper axial comparison needs no converse pointwise estimate.

Choose \(0<\varepsilon<2-\alpha\). By GP2–GP3, for all sufficiently large real \(r\),
\(\mathcal H_{2r}/\mathcal H_r\le2^{\alpha+\varepsilon}\).
Iterating on dyadic radii and using monotonicity of \(\mathcal H_r\) between consecutive dyadic radii gives
\(\mathcal H_r\le C_\varepsilon r^{\alpha+\varepsilon}\).
Thus GP7 implies
\[
\mathscr R_\infty:=
1+2\sum_{j\ge1}\Gamma(j)<\infty,
\tag{GP8}
\]
since \(\alpha+\varepsilon-3<-1\). The finite initial segment is harmless because \(0\le G\le1\). This proves the needed summability directly from Gaussian regular variation with \(\alpha<2\).

Choose fixed Euclidean radii \(0<r_1<r_2<\rho\), for instance
\(r_1=\rho/4,\ r_2=\rho/2\).
For sufficiently large real \(N\), every displacement in
\[
r_1N<|z|\le r_2N
\]
is included in the cube in GP5, including its integer floor, and satisfies
\(|z|_\infty\ge r_1N/\sqrt3\).
By GP4 its total two-point mass is
\[
M(r_2N)-M(r_1N)
\ge c_\alpha'(r_1,r_2)\mathcal H_N
\tag{GP9}
\]
for every sufficiently large real \(N\). GP8 makes the denominator in GP5 uniformly bounded, and the shell numerator is at least \(cN\). Restricting that positive sum to this annulus yields
\[
B_N\ge\frac c{N^3}\,N\,\mathcal H_N
=c\frac{\mathcal H_N}{N^2}.
\]
This is GP1. No assertion about a typical current event at infinite volume is needed for this route: the finite-current work and its outer-volume passage were already completed in the proof of GP5.

## 3. Direct check of the native endpoint sampling

The following independent organization verifies the probabilistic interpretation and the same-source normalization requested for this deduction.

At fixed real \(N\), the original native ordered-pair law is
\[
\mathbb P_N(a,b)=\frac{w_N(a)w_N(b)G(b-a)}{V_N}.
\tag{GP10}
\]
The sourced current is then sampled with boundary \(\{a\}\triangle\{b\}\). Its marked odd-edge component \(S\) connects \(a\) to \(b\) when the marks differ. This law has no survival weight or size bias beyond GP10.

Consider only the finite set of ordered pairs
\[
E_N=\{\,|a|_\infty\le N,\quad N<|b-a|\le2N\,\}.
\]
Both endpoints lie in a fixed Euclidean ball of radius \(AN\), for example any \(A>\sqrt3+2\), and
\(|b-a|_\infty>N/\sqrt3\).
Both Gaussian source weights are bounded below by a positive constant depending only on \(A\). There are at least \(cN^3\) admissible first endpoints. Translation invariance and GP4 therefore give
\[
\begin{aligned}
\mathbb P_N(E_N)
&\ge \frac{cN^3}{V_N}\,[M(2N)-M(N)]\\
&\ge c'\frac{N^3\mathcal H_N}{V_N}
\ge\eta>0
\end{aligned}
\tag{GP11}
\]
for all sufficiently large real \(N\), by GP3.
This proves a fixed positive native-pair probability of macroscopic separation with both endpoints in a source-scale region. It does not assume such a probability from connectedness alone. Repeated marks are included in the whole source experiment and simply excluded from this positive lower-bound subset.

Let \(F_N(x)=(Gw_N)_x\) and \(\ell_N(x)=F_N(x)/\sqrt{V_N}\).
The complete positive-Gaussian Fourier argument retained in PT29a gives
\[
0\le F_N(x)\le F_N(0)=\mathcal H_{N/\sqrt2}\le\mathcal H_N.
\tag{GP12}
\]
Indeed the Fourier transform of the lattice Gaussian is strictly positive by its all-index Poisson formula, and the spectral measure of \(G\) is positive; taking the absolute value of the convolution's spectral integral bounds it by its value at zero.

For every fixed \(C<\infty\), if \(|x|_\infty\le CN\), retain in the convolution only displacements \(|y-x|\le N\). The Gaussian source is at least a fixed \(c_C>0\) there. GP4 gives
\[
F_N(x)\ge c_C M(N)\ge c_C'\mathcal H_N.
\]
With GP3 this proves
\[
c_C\frac{\mathcal H_N}{N^3}
\le\ell_N(x)^2\le C'\frac{\mathcal H_N}{N^3}
\quad(|x|_\infty\le CN),
\tag{GP13}
\]
and the upper bound holds on the whole lattice. Thus the one-visit scale really is
\(\mathcal H_N/N^3=N^{-p}L(N)\), with one power of the same slow factor. Neither source is independently renormalized by a different moment.

## 4. Finite boxes, a random path query, and the second moment

Fix \(N\) first and take a finite free outer cube \(H_\Lambda\). Restrict the same Gaussian source to that cube, and let
\[
V_{N,\Lambda}=E_{H_\Lambda}(w_N\cdot\sigma)^2,\qquad
F_{N,\Lambda}=G_{H_\Lambda}w_N,\qquad
\ell_{N,\Lambda}=F_{N,\Lambda}/\sqrt{V_{N,\Lambda}}.
\]
Both the native and independent augmented experiment use the same ordered-pair density
\(w_N(a)w_N(b)G_{H_\Lambda}(a,b)/V_{N,\Lambda}\).
Only the independent experiment adds a sourceless current, on all of \(H_\Lambda\). Its marked positive-support component is denoted \(K\).

The complete finite formulas of the old note are
\[
\begin{aligned}
\mathbb P(x\in K)&=\ell_{N,\Lambda}(x)^2,\\
\mathbb P(x,y\in K)&\le
2G_{H_\Lambda}(x,y)\ell_{N,\Lambda}(x)\ell_{N,\Lambda}(y).
\end{aligned}
\tag{GP14}
\]
They include coincident marks and query vertices. They apply only to this augmented component; no one-visit formula is asserted for the native odd component.

At this fixed \(N\), finite moment convergence and Gaussian summability give
\(V_{N,\Lambda}\to V_N\), \(B_{N,\Lambda}\to B_N\).
The finite set \(E_N\) has pair probability converging to GP11.
For each fixed site \(x\), \(F_{N,\Lambda}(x)\uparrow F_N(x)\).
There are only finitely many sites in \(\{|x|_\infty\le2N+2\}\).
It follows that, for all sufficiently large outer cubes, with a threshold allowed to depend on \(N\), the following hold together:
\[
\mathbb P_{N,\Lambda}(E_N)\ge\eta/2,\quad
\tfrac12V_N\le V_{N,\Lambda}\le V_N,
\]
\[
c a_N\le\ell_{N,\Lambda}(x)^2\le C a_N
\quad(|x|_\infty\le2N+2),\qquad
a_N:=\mathcal H_N/N^3.
\tag{GP15}
\]
The upper bound follows globally from \(F_{N,\Lambda}\le F_N\) and GP12. This passage never assumes a finite-box correlation lower bound uniform in \(N\).

Condition on the entire native record and assume its endpoints lie in \(E_N\).
Select a path in its odd-edge graph from \(a\) to \(b\), by any fixed deterministic finite-graph rule. Put \(D=\lfloor N/(2\sqrt3)\rfloor\), and select the first vertex \(x_j\) of that path with \(|x_j-a|_\infty=j\), for \(0\le j\le D\).
Every such vertex exists because the endpoint radius is greater than \(N/\sqrt3\) and one nearest-neighbor step changes the radius by at most one. Moreover,
\[
|x_i-x_j|_\infty\ge|i-j|,\qquad |x_j|_\infty\le N+D<2N.
\tag{GP16}
\]
Only these selected vertices must be in the deterministic source-scale ball. The full native component and the rest of the chosen path may leave it.

The set \(T=\{x_0,\ldots,x_D\}\subset S\) is random through the native record, but is fixed before the independent augmented component is sampled. Independence therefore leaves GP14 valid conditional on that record. For
\(Z=\sum_{j=0}^D\mathbf1_{\{x_j\in K\}}\), GP14–GP16 give
\[
E(Z\mid\text{native record})\ge c(D+1)a_N,
\]
\[
\begin{aligned}
E(Z^2\mid\text{native record})
&\le C a_N\sum_{i,j=0}^D G_{H_\Lambda}(x_i,x_j)\\
&\le C a_N(D+1)\left[1+2\sum_{r=1}^D\Gamma(r)\right]\\
&\le C'a_N(D+1).
\end{aligned}
\tag{GP17}
\]
Finite free correlations are bounded above by the fixed infinite-state \(G\). This is the only correlation comparison in the energy bound. GP8 controls the complete path sum uniformly in \(D,N,\Lambda\).

The elementary second-moment inequality proves
\[
\mathbb P(K\cap S\ne\varnothing\mid\text{native record})
\ge\mathbb P(Z>0\mid\text{native record})
\ge c(D+1)a_N.
\tag{GP18}
\]
Averaging only over the event in GP15 gives
\(\theta_{N,\Lambda}\ge cNa_N=c\mathcal H_N/N^2\).

The adopted finite native/independently augmented comparison is
\[
\theta_{N,\Lambda}\le
2\delta_{N,\Lambda}-\delta_{N,\Lambda}^2
\le2\delta_{N,\Lambda}=B_{N,\Lambda}.
\tag{GP19}
\]
Its first component is the unaltered native odd-edge component, and its second component is the independent full-domain augmented positive-support component just used. Thus GP18 implies
\(B_{N,\Lambda}\ge c\mathcal H_N/N^2\).
Letting the outer box tend to infinity at this fixed \(N\) gives GP1. Only finite spin moments are passed to the limit; no infinite nonlocal component law, source-scale/box-limit interchange, or random deleted-domain normalization is needed.

## 5. Novelty and limits

The old note already proves the general source-distance bound GP5 and, in its Section 6, the consequence \(B_N\ge cN^{1-p}\) under a two-sided pure power envelope. The deduction here replaces that additional envelope by the actual Gaussian regular-variation hypothesis and retains its slow factor \(L(N)\). Its short proof uses GP5 and the new GM radial mass result; Sections 3–4 check independently that the proposed same-source random-path interpretation has exactly those normalizers.

The dyadic estimate above also gives \(\mathcal H_N/N^2\to0\) when \(\alpha<2\). Thus GP1 is a quantitative lower bound which still permits \(B_N\to0\). It gives no non-Gaussian limiting anchor, no convergence of \(B_N\), no full-sequence field limit, and no fixed pure-power amplitude.

At \(\alpha=2\), the required path majorant need not be summable; that endpoint is not covered. At all the allowed exponents, any conclusion about a vacuum response divided by \(B_N\) also needs a separately proved upper bound for that response. Such a comparison is not identified here with the signed macroscopic radial scale derivative.

## 6. Exact proof inputs and reading depth

| Input | Object and check |
| --- | --- |
| Native path theorem | Complete native-path-capacity-anchor.md, all Sections 1–8, SHA256 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3. In particular (1.3), the complete one-/two-visit derivation (2.2)–(2.5), conditional capacity (2.7), shell selection (3.2)–(3.3), and the full fixed-\(N\) outer-volume proof of (4.7) were checked. |
| Native/augmented distinction | Targeted complete Section 1 of review-native-collision-and-occupation.md, through its conditional corollaries; full-file SHA256 6f01d63d1b291d19724aacd7e1a9724666dd604dc045e5c97e2ca0f172ff81bf. Its finite comparison is already adopted, including the unchanged native law and common source variance. No new re-audit of the separate occupation theorem is claimed. |
| Gaussian radial result | Frozen batch12-amplitude-gaussian-radius-memory.md, SHA256 7a8f4501ce388170d3d6ccc8c21b43463e2ceac11dbba473b594151e4e8d88fd. The entire GM proof was independently reviewed previously; GM9–GM11 and GM43–GM44 were reread for this deduction. |
| Positive convolution maximum | The full all-index Fourier/Poisson paragraph ending at PT29a in positive-tilt-source-multiplicity.md was reread. Full-file SHA256 a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9. GP12 uses its exact maximum before its susceptibility bound. |
| Primary visit theorem | [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition A.3](https://arxiv.org/html/1912.07973v4#A2), A.10–A.16 and the complete finite-start proof reopened. The source-normalized one-/two-visit step is also fully rederived in the adopted native-path note; no \(k>2\) visit estimate is used. Web read references: turn319view0 and turn320view0. |
| Primary MMS location | The same paper, Proposition 5.1, (5.3), as retained and completely audited in the native-path and GM source proofs. Only the displayed native inequalities GP6 are needed here; no new pointwise asymptotic is imported. |

This file is the independent law-branch deduction. The concurrently prepared radial-to-pointwise comparison is not an assumption of GP1 and was not needed to establish it.

