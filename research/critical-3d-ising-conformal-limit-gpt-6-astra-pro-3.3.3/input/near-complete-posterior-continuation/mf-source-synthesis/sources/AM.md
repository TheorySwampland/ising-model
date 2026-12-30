# Automatic moment and normalization bounds along any spin tangent

Written 2026-10-06. This note isolates a consequence of standard zero-field Ising inequalities that removes auxiliary hypotheses from the current contact-field discussion. It applies **along an already convergent subsequence** and proves neither existence of a spin tangent nor full-sequence convergence.

Use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Let \(a_n\downarrow0\) be any real mesh sequence and let \(d_n>0\) be arbitrary deterministic numbers. Set
\[
X_n(h)=d_n\sum_xh(a_nx)\sigma_x,\qquad h\in\mathcal S(\mathbb R^3).
\tag{1}
\]
The sums are absolutely convergent at each fixed \(n\).

**Theorem.** If \(X_n\) converges in law in strong \(\mathcal S'\) to \(U\), then:

1. Every fixed finite family of Schwartz evaluations has uniformly bounded absolute moments of every finite order. All its mixed moments, and mixed absolute moments of positive real orders, converge to those of \(U\).
2. For every fixed finite family of tests, their finite-source moment-generating functions are locally uniformly bounded on complex source sets and converge locally uniformly to the corresponding entire transform of \(U\).
3. The normalizer necessarily satisfies \(d_n=O(a_n^2)\). In particular \(d_na_n^{-3/2}=O(a_n^{1/2})\to0\).

Only continuity of fixed test evaluations is used from distribution-space convergence in the proof. The first assertion is a standard tightness-to-moment consequence of Ising pairing bounds, restated here with general scalar normalizers and explicit Schwartz majorants. The third assertion uses the actual critical lower two-point bound, not a scaling exponent.

The peer [axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md), §3, already states the switching recursion with repeated labels and upgrades its susceptibility-normalized tangents to all mixed moments and exponential moments. That section was reread at verified blob `b370be55b0198bf6c3e97caa23de5a71c0ee1732`. Those mechanisms are reused here; neither Wick domination nor law-to-moment upgrading is claimed as a new Ising theorem. The purpose is to expose which hypotheses are automatic for the arbitrary normalizers appearing in this unit's contact and bounded-source Ward statements.

## 1. Ordinary Wick domination, including repeated labels

For a finite free zero-field ferromagnetic Ising graph, write
\[
g_A=\mathbb E\prod_{x\in A}\sigma_x,\qquad G_{uv}=\mathbb E\sigma_u\sigma_v.
\]
All even \(g_A\) are nonnegative, including \(g_\varnothing=1\). For every even set \(A\) and \(a\in A\),
\[
g_A\le\sum_{b\in A\setminus\{a\}}G_{ab}g_{A\setminus\{a,b\}}.
\tag{2}
\]

Here is the complete current argument. Let \(Z_A\) be the current partition sum with sources \(A\), so \(g_A=Z_A/Z_\varnothing\). In a pair of currents with sources \((A,\varnothing)\), the component of \(a\) contains another vertex of \(A\): every finite component contains an even number of odd-degree vertices. Pair switching gives
\[
Z_AZ_\varnothing\,
\mathbb P^{A,\varnothing}(a\leftrightarrow b)
=Z_{A\setminus\{a,b\}}Z_{\{a,b\}}.
\tag{3}
\]
For completeness, fix the total current and label its parallel edge copies. Its allocations to two colors carry their binomial multiplicities. On the event of a path from \(a\) to \(b\), choose a path and edge copies using only this fixed total current, and reverse their colors. This is an involution that toggles the two endpoint source parities in each color and preserves the total weight. In the switched source configuration, the \(\{a,b\}\)-current itself guarantees the path event. This proves the unnormalized identity underlying (3). If \(Z_A=0\), (2) is immediate without defining a conditional current law. Otherwise the union bound over possible \(b\) proves (2).

This is the two-source specialization of Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3, Eq. (3.6). No high-dimensional result or all-order truncated-correlation estimate from that paper is used.

The labeled version of (2) is
\[
\mathbb E\prod_{\ell=1}^{2m}\sigma_{x_\ell}
\le\sum_{j=2}^{2m}G_{x_1x_j}
\mathbb E\prod_{\ell\notin\{1,j\}}\sigma_{x_\ell}.
\tag{4}
\]
If \(x_1=x_j\) for some \(j\), that summand equals the entire left side because \(G_{x_1x_1}=1\) and \(\sigma_{x_1}^2=1\); the other summands are nonnegative. Otherwise reduce all other repeated labels modulo two, apply (2), and choose one original label for every surviving source. The sum in (4) contains those terms and possibly more nonnegative terms. This proves (4) for every labeled tuple, without a separated-sites assumption.

Induction on \(m\) gives ordinary Wick domination:
\[
0\le\mathbb E\prod_{\ell=1}^{2m}\sigma_{x_\ell}
\le\sum_{\pi\ {\rm matching}}\prod_{\{r,s\}\in\pi}G_{x_rx_s}.
\tag{5}
\]
For any nonnegative summable coefficient family \(t_x\),
\[
\mathbb E\left(\sum_xt_x\sigma_x\right)^{2m}
\le(2m-1)!!\left(\sum_{x,y}t_xt_yG_{xy}\right)^m.
\tag{6}
\]
Each matching contracts to the same variance power. First prove the statement for finite support, then pass by absolute convergence; infinite-volume free limits first pass each finite spin correlation. These orders also justify (6) for the Schwartz sources in (1).

## 2. Tight positive probes force bounded variances

Fix a nonnegative Schwartz function \(H\) and put
\[
Y_n=X_n(H),\qquad V_n=\mathbb EY_n^2.
\]
The scalar laws of \(Y_n\) are tight because evaluation at \(H\) is continuous. Spin-flip symmetry makes \(\mathbb EY_n=0\), and (6) gives
\[
\mathbb EY_n^4\le3V_n^2.
\]
For \(V_n>0\), Paley–Zygmund applied to \(Y_n^2\) yields
\[
\mathbb P(|Y_n|\ge\sqrt{V_n/2})\ge1/12.
\tag{7}
\]
If \(V_n\) were unbounded, the fixed positive probability in (7) would contradict scalar tightness. Thus
\[
V_H:=\sup_n\mathbb E X_n(H)^2<\infty.
\tag{8}
\]
The case \(V_n=0\) causes no exception.

This elementary step is already explicitly used and called standard in the peer [endpoint-tightness-gaussian-alternative.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md), §1, verified blob `22bb380e2a8fdfb0ec1fcd5533ce9530972b5555`. That file's later arbitrary-normalizer Gaussian theorem assumes an all-scale endpoint envelope. No such envelope or Gaussianity conclusion is used here: (8) uses the tightness of each fixed positive probe on the selected tangent subsequence.

## 3. Fixed Schwartz majorants and moment convergence

Given finitely many real Schwartz tests \(h_1,\ldots,h_r\), one can choose a single nonnegative \(H\in\mathcal S\) with
\[
H\ge\sum_{j=1}^r|h_j|.
\tag{9}
\]
An explicit construction avoids treating \(|h_j|\) as smooth. Cover space by unit cubes \(Q_k=k+[-1/2,1/2]^3\), \(k\in\mathbb Z^3\). Take a fixed nonnegative compact smooth bump \(\psi\) which is at least one on \(Q_0\), and put
\[
c_k=\sup_{u\in Q_k}\sum_j|h_j(u)|,\qquad
H(u)=\sum_{k\in\mathbb Z^3}c_k\psi(u-k).
\]
The sum is locally finite with uniformly bounded overlap. The coefficients decay faster than every power of \(|k|\); every derivative of \(H\) has the same rapid decay. Thus \(H\) is Schwartz and satisfies (9). The majorant is fixed, independent of \(n\).

Nonnegativity of each even spin correlation, followed by (6), gives
\[
\mathbb E|X_n(h_j)|^{2m}
\le\mathbb E X_n(H)^{2m}
\le(2m-1)!!\,V_H^m.
\tag{10}
\]
There is no pointwise inequality \(|X_n(h_j)|\le|X_n(H)|\); none is needed. The comparison is at the expanded even-moment level. It retains repeated lattice labels by §1.

Hölder gives uniform higher absolute moments of every fixed mixed monomial. Finite evaluation vectors converge in law by the continuous mapping theorem. Uniform integrability then gives convergence of all their mixed moments and absolute moments of any fixed positive real orders. In particular the tangent has these moments, and the second moments themselves converge.

Spin-flip symmetry and (10) also imply, for real \(t\),
\[
\mathbb E e^{tX_n(h_j)}\le e^{V_Ht^2/2}.
\tag{11}
\]
For any fixed finite real source combination, (9) supplies the analogous bound with a quadratic constant times the square of its coefficient norm. Exponentials of absolute values are bounded by the sum of the positive and negative real exponentials. This gives uniform integrability of complex-source exponentials on every compact source set, and equicontinuity there by applying the same bounds with an extra polynomial factor. Hence their entire transforms converge locally uniformly. This is a consequence of moment control along the given subsequence, not a proof selecting that subsequence.

## 4. The critical normalizer budget

For this exact critical model the established lower bound is
\[
G(z)\ge c(1+\|z\|_\infty)^{-2}.
\tag{12}
\]
It follows from ADC Corollary 5.8, Eq. (5.39), at infinite critical correlation length; its Simon–Lieb/MMS proof and the nearest-neighbor \(d=3\) hypotheses were reread. The same input is recorded in [adaptive-spectral-regularity.md](../../../../work/adaptive-spectral-regularity.md), §1. The value at zero is handled by \(G(0)=1\).

Choose a fixed nonnegative compact smooth \(H\) which is at least \(h_0>0\) on a physical ball of positive radius. On every sufficiently fine real mesh that ball contains at least \(c_Ha_n^{-3}\) lattice sites, and the distance between any two is at most \(C_H/a_n\). Positivity of all terms and (12) therefore give
\[
\mathbb E X_n(H)^2
=d_n^2\sum_{x,y}H(a_nx)H(a_ny)G(x-y)
\ge c_H d_n^2 a_n^{-6}a_n^2
=c_Hd_n^2a_n^{-4}.
\tag{13}
\]
Combining with (8) proves
\[
d_n=O(a_n^2),\qquad
d_na_n^{-3/2}=O(a_n^{1/2})\to0.
\tag{14}
\]
All bounds in (14) concern the assumed convergent subsequence. An arbitrarily chosen nonconvergent normalizer family need not satisfy them.

Consequently the small-singleton condition in [vector-contact-white-noise.md](../../../../work/vector-contact-white-noise.md) is automatic along every spin tangent of the form (1); its mixed-moment independence statement also needs no separate moment hypothesis on that subsequence. If an exact bounded-source Ward estimate has remainder
\[
O(d_n/a_n+d_n^2/a_n^3+d_n^3/a_n^3),
\]
then (14) makes that remainder \(O(a_n)\). This last statement substitutes into an independently proved estimate; it does not itself supply the finite-flip or matrix cancellation proof of that estimate.

Nothing here determines a pure power, its amplitude, a nonzero tangent, uniqueness of the spin law, a positive fourth deficit, or the vanishing of a conformal response. The deductions clarify what is automatic **if** the original spin convergence is obtained.
