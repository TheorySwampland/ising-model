# Bubble control from one normalized spin variance

Status: proved implication from a normalized spin variance bound, using the established nearest-neighbor Ising MMS comparison and, for the arbitrary-subsequence estimate, the critical real-space infrared bound. This note does not prove the required normalization or variance bound. It removes an extra bubble/pointwise-decay hypothesis from the finite-star result once the stated spin package is available.

Date: 2026-10-09, Asia/Shanghai. Baseline: `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. This is a follow-up to [virial-transfer](virial-transfer.md); that main note was not modified by this subtask. The distinct dimension-four Ward normalization remains subject to [ward-normalization-audit](../msg/ward-normalization-audit.md).

## 1. Model and external input

Throughout, \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\) is the two-point function of the exact model in the problem. Write

\[
\chi(R)=\sum_{\|x\|_\infty\le R}G(x),\qquad
\mathcal B(R)=\sum_{\|x\|_\infty\le R}G(x)^2.
\tag{1.1}
\]

Norm equivalence makes this bubble interchangeable, up to fixed radius constants, with the Euclidean-ball convention in the main note.

The only special model inputs used here, beyond translation invariance and ferromagnetic positivity, are:

\[
G(\|x\|_1e_1)\le G(x)\le G(\|x\|_\infty e_1),
\quad n\longmapsto G(ne_1)\ \text{is nonincreasing},
\tag{MMS}
\]

and the critical real-space bound

\[
G(x)\le\frac{C_{\mathrm{IR}}}{1+\|x\|_\infty}.
\tag{IR}
\]

Both are explicitly stated for nearest-neighbor Ising in the primary research source recorded in §8. The full-mesh theorem below uses MMS, but does not need IR. The arbitrary-subsequence theorem uses both. The real-space bound is not inferred merely by pointwise inversion of a Fourier inequality.

## 2. One fixed nonnegative bump controls one susceptibility scale

Fix one nonzero, nonnegative \(f\in C_c^\infty(\mathbb R^3)\). It is enough more generally that \(f\) be nonnegative and bounded below by a positive number on some cube. Let

\[
\Psi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad b_a\in\mathbb R\setminus\{0\},
\tag{2.1}
\]

and let \(\mathcal A\subset(0,a_0]\) be any mesh set accumulating at zero. Suppose

\[
\sup_{a\in\mathcal A}\langle\Psi_a(f)^2\rangle\le M<\infty.
\tag{2.2}
\]

No lower bound, nonzero limit, convergence in law, or control of a second test function is required for the next proposition.

### Proposition 2.1

There are constants \(r,c_0,C>0\), depending on the fixed bump but not on the mesh set, such that for all sufficiently small \(a\in\mathcal A\),

\[
\langle\Psi_a(f)^2\rangle
\ge c_0 b_a^2 a^{-3}\chi(\lfloor r/a\rfloor),
\qquad
\chi(\lfloor r/a\rfloor)\le C\frac{a^3}{b_a^2}.
\tag{2.3}
\]

**Proof.** Choose a center \(z_0\), radius \(r>0\), and \(\kappa>0\) so that \(f\ge\kappa\) on \(z_0+[-2r,2r]^3\). The smaller cube \(z_0+[-r,r]^3\) contains at least \(c_r a^{-3}\) lattice points \(ax\) for every sufficiently small \(a\), uniformly in the offset of the cube relative to the lattice. For each such point and each displacement \(z\) with \(\|z\|_\infty\le r/a\), both \(ax\) and \(a(x+z)\) lie in the larger cube. Translation invariance and \(G\ge0\) allow all other pairs to be discarded:

\[
\begin{split}
\langle\Psi_a(f)^2\rangle
&=b_a^2\sum_{x,y}f(ax)f(ay)G(x-y)\\
&\ge b_a^2\kappa^2c_r a^{-3}
\sum_{\|z\|_\infty\le r/a}G(z).
\end{split}
\]

This proves (2.3). ∎

For \(b_a=c_\Phi a^{3-\Delta}\), put \(p=3-2\Delta\). Equation (2.3) becomes

\[
\chi(\lfloor r/a\rfloor)\le C a^{-p}.
\tag{2.4}
\]

The nonnegativity of \(f\) matters here: a variance bound for a single sign-changing test can hide cancellations and does not support this pair-discarding argument.

## 3. A fixed change of radius needs no additional bump

### Lemma 3.1: susceptibility dilation

MMS implies, for every fixed \(L\ge1\),

\[
\chi(LR)\le C_L\chi(R),\qquad R\ge1,
\tag{3.1}
\]

where \(C_L\) can be bounded by a constant times \(1+L^3\).

**Proof.** It suffices to treat large integer \(R\), absorbing the remaining cases into constants. If \(\|x\|_\infty\ge R\), MMS and axis monotonicity give \(G(x)\le G(Re_1)\). For every \(y\) with \(\|y\|_\infty\le\lfloor R/3\rfloor\), one has \(\|y\|_1\le R\), hence

\[
G(y)\ge G(\|y\|_1e_1)\ge G(Re_1).
\]

There are at least \(cR^3\) such points. Thus

\[
G(Re_1)\le C R^{-3}\chi(R).
\tag{3.2}
\]

The annulus from \(R\) to \(LR\) contains at most \(C L^3R^3\) points, each bounded by (3.2). Adding its contribution to \(\chi(R)\) proves the result. ∎

Combining this lemma with (2.3), for every fixed \(K>0\),

\[
\boxed{\quad
\chi(K/a)\le C_{K,f,M}\frac{a^3}{b_a^2},
\qquad a\in\mathcal A\text{ sufficiently small}.
\quad}
\tag{3.3}
\]

This resolves the support-radius issue for arbitrary subsequences: the one original bump is enough even when the vector test \(h\) requires a larger fixed physical radius. No moment bound at a nearby, unobserved mesh was used.

## 4. Full mesh: the sharper pointwise spin bound follows

Assume now \(\mathcal A\) contains every sufficiently small mesh and

\[
b_a=c_\Phi a^{3-\Delta},\qquad \frac12<\Delta<1.
\tag{4.1}
\]

### Theorem 4.1

The single variance bound (2.2) implies

\[
\chi(R)\le C R^{3-2\Delta},\qquad
G(x)\le C(1+\|x\|_\infty)^{-2\Delta}.
\tag{4.2}
\]

**Proof.** For each sufficiently large \(R\), choose a mesh proportional to \(1/R\) in (2.4). Because every small mesh is available, this yields the susceptibility estimate at every large radius. Constants absorb the floor functions.

For \(n=\|x\|_\infty\), MMS gives \(G(x)\le G(ne_1)\). Every \(y\) in the cube of radius \(\lfloor n/3\rfloor\) satisfies

\[
G(y)\ge G(\|y\|_1e_1)\ge G(ne_1)\ge G(x).
\]

Summing over this cube yields

\[
G(x)\le C n^{-3}\chi(\lfloor n/3\rfloor)
\le C n^{-2\Delta}.
\]

The finitely many small values of \(n\) are absorbed into the constant. ∎

In particular, the \(q>1\) hypothesis of the finite-star theorem is automatically satisfied with \(q=2\Delta\). There is no need to assume a separate strict pointwise exponent estimate once the full-mesh normalized variance bound and the specified exponent interval are available.

The resulting bubble estimate is

\[
\mathcal B(R)\le C
\begin{cases}
R^{3-4\Delta},&1/2<\Delta<3/4,\\
\log(2+R),&\Delta=3/4,\\
1,&3/4<\Delta<1.
\end{cases}
\tag{4.3}
\]

Thus the derivative norm in the dimension-two theorem is bounded by

\[
\begin{cases}
O(a^{2\Delta-1}),&1/2<\Delta<3/4,\\
O(\sqrt{a\log(1/a)}),&\Delta=3/4,\\
O(\sqrt a),&3/4<\Delta<1.
\end{cases}
\tag{4.4}
\]

For comparison, the originally proposed route using only (IR) after the susceptibility bound is also valid: a dyadic shell of radius \(r\) contributes at most \(C r^{-1}\chi(2r)\), giving \(\mathcal B(R)\le C R^{2-2\Delta}\). The direct MMS argument above is stronger and does not use IR.

## 5. Arbitrary subsequence: the bubble still vanishes on that sequence

Let \(a_k\downarrow0\) be arbitrary. No bound is assumed on \(a_k/a_{k+1}\). Suppose (2.2) holds only along this sequence. Equations (2.3) and (3.3) remain valid at those meshes, but they do not directly give the power law (4.2) at every intermediate radius.

### Lemma 5.1: one-radius infrared split

For \(1\le H\le R\), the real-space IR bound gives

\[
\mathcal B(R)\le C H+\frac C H\chi(R).
\tag{5.1}
\]

**Proof.** Inside the cube of radius \(H\), summing \(G(z)^2\le C(1+\|z\|_\infty)^{-2}\) gives \(CH\). Outside it, \(G(z)^2\le (C/H)G(z)\); summing to \(R\) gives the second term. ∎

For the pure powers (4.1), (3.3) bounds \(\chi(K/a_k)\) by \(C a_k^{-(3-2\Delta)}\). Because \(3-2\Delta<2\), choosing

\[
H\asymp a_k^{-(3-2\Delta)/2}
\]

in (5.1) is admissible for every fixed \(K>0\) and all large \(k\). It follows that

\[
\mathcal B(K/a_k)\le C_K a_k^{-(3-2\Delta)/2},
\]

\[
\boxed{\quad
a_k\mathcal B(K/a_k)
\le C_K a_k^{(2\Delta-1)/2}\longrightarrow0.
\quad}
\tag{5.2}
\]

The derivative norm in the finite-star mixed-insertion argument is therefore

\[
O\!\left(a_k^{(2\Delta-1)/4}\right).
\tag{5.3}
\]

This is weaker than the full-mesh rate, but strictly decaying throughout the required range \(\Delta>1/2\). It requires no control at a mesh not in the original sequence. The contact contribution remains \(O(a_k^{1-\Delta})\) under the same fixed higher-moment hypothesis as in the main theorem.

If, additionally, the radius sequence \(R_k=1/a_k\) has bounded successive ratios, monotonicity of \(\chi\) fills the intermediate scales with a fixed multiplicative loss. Then the full-radius estimate and stronger rates of §4 follow. Without such an additional density condition, the conclusion asserted here is the same-sequence bubble estimate (5.2); no full-mesh pointwise power law is silently inferred.

## 6. A normalization-window formulation

The subsequence argument does not fundamentally require an exact power. By (3.3),

\[
\chi(K/a)\le C_K a^3/b_a^2.
\]

When \(a^{5/2}/|b_a|\to0\), the infrared split can use \(H\asymp a^{3/2}/|b_a|=o(1/a)\), with \(H\) replaced by at least one if needed. For the range also satisfying \(|b_a|=o(a^2)\), \(H\to\infty\), and the estimate is simply

\[
a\mathcal B(K/a)\le C_K\frac{a^{5/2}}{|b_a|}\longrightarrow0.
\tag{6.1}
\]

Together with the exact contact estimate \(C|b_a|/a^2\), a useful sufficient window is

\[
\boxed{\qquad a^{5/2}\ll |b_a|\ll a^2,\qquad}
\tag{6.2}
\]

where both comparisons mean the corresponding ratio tends to zero. The full finite-star mixed insertion is bounded by

\[
C\left[\left(\frac{a^{5/2}}{|b_a|}\right)^{1/2}
+\frac{|b_a|}{a^2}\right]\longrightarrow0.
\tag{6.3}
\]

This works on any mesh set for which the displayed limits and moment bounds hold. The target pure-power normalization lies inside this window exactly when \(1/2<\Delta<1\).

### Corollary 6.1: the single second-moment budget is enough

The independent [moment-transfer theorem](moment-transfer.md), §§2–4, shows that (2.2) already pays all fixed Schwartz moment bounds used in (6.3). Its argument uses exact lattice translations, positivity, and a finite-graph Ising pairing inequality; it does not use this note's susceptibility, MMS, or bubble estimate. There is therefore no dependency cycle.

That theorem is written with a bump at least one on \([-2,2]^3\). For the arbitrary fixed bump used here, choose \(r,\kappa,z_0\) as in Proposition 2.1, tile space by cubes \(rz+[0,r)^3\), and, for \(a\le r\), use the integer translation

\[
m_{a,z}=\left\lfloor\frac{rz-z_0}{a}\right\rfloor
\]

coordinatewise. On the tiled cube, \(ax-a m_{a,z}\in z_0+[0,r+a)^3\), where the original bump is at least \(\kappa\). The same proof then has only a fixed \(\kappa^{-1}\) factor and the corresponding cube-supremum Schwartz seminorm. It changes neither the normalization nor the mesh set.

Consequently, on any mesh set accumulating at zero, **one fixed nonzero nonnegative bump satisfying (2.2), together with the window (6.2), is sufficient** for every bounded-coefficient seven-point vector family to have vanishing dimension-two mixed insertions against every fixed product of Schwartz spin fields. Quantitatively, for fixed \(h\in C_c^\infty\), fixed \(f_1,\ldots,f_n\in\mathcal S\), and a uniformly bounded coefficient family,

\[
\left|\left\langle
a\sum_xh(ax)V_i^{(a)}(x)\prod_{r=1}^n\Psi_a(f_r)
\right\rangle\right|
\le C_{h,f,n,M}
\left[\frac{a^{5/4}}{\sqrt{|b_a|}}+
\frac{|b_a|}{a^2}\right]\longrightarrow0.
\tag{6.4}
\]

The more precise full-mesh pure-power rate remains (4.4), with contact rate \(a^{1-\Delta}\). No field limit or nonzero variance limit is assumed in this corollary.

## 7. Consequence for the finite-star theorem and remaining gap

The pointwise spin-decay/bubble condition in the finite-star main note need not be an independent Ising hypothesis if the requested normalized spin moment package is already granted. More strongly, Corollary 6.1 and the independent moment-transfer theorem reduce the finite-star input to a single nonnegative-bump second-moment bound and the normalization window. Full-mesh pure powers in the stated exponent interval pay both budgets with (4.4); along only a subsequence, the same conclusion is valid on that subsequence with the weaker rate in (5.3).

The remaining conditional assumptions are still substantial: the original model has not been proved here to admit \(c_\Phi\) and \(\Delta\in(1/2,1)\) with the required moment bounds. This note does not establish non-Gaussianity, uniqueness, stress construction, or the representation of the actual conformal-breaking vector by a bounded-coefficient seven-point family. In particular, none of the improved dimension-two bounds closes the dimension-four translation-Ward residual discussed in the normalization audit.

## 8. Source record

Primary source inspected on 2026-10-09: H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700v2), 2025-01-10; [versioned HTML](https://arxiv.org/html/2404.05700v2).

Actually read: §1, Eqs. (1.1)–(1.3), identifying the free finite-volume measures and their infinite-volume limit; the norm convention preceding (1.6); footnote 1, stating axis monotonicity and the exact \(\ell^1/\ell^\infty\) MMS comparison for all \(\beta>0\); Eq. (1.6), stating the real-space upper bound for \(\beta\le\beta_c\). These statements apply to the target nearest-neighbor Ising model. The original MMS and infrared papers cited there were not independently reread in this follow-up. All normalization implications, pair counts, dilation bounds, and subsequence splits in the present note are derived above rather than imported as source conclusions.
