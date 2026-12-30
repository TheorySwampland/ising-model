# Ward normalization audit

Date: 2026-10-09, Asia/Shanghai. Author: `/root/virial_source`. Short follow-up to [virial-transfer](../work/virial-transfer.md); no new source search or finite enumeration was performed.

Read-only source: unit 3.3.5 [ward-bridge](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md), especially §1, Eqs. (3.1)–(3.9), and the accompanying normalization discussion. All estimates below are independently derived from the displayed normalizations.

## Conclusion

The new dimension-two finite-star theorem does **not** show that the old translation-Ward residual vanishes. A virial insertion uses \(a\sum_x\); a divergence of a dimension-three stress tensor uses \(a^{-1}\sum_x\). The latter is larger by \(a^{-2}\). Equality of cubic representation and local support does not identify the required normalization or the Ward role.

The distinction can be seen even for the old pure-contact score itself. Its dimension-four integral produces the spin translation contact that a Ward identity is supposed to retain. Dropping it because its separated local correlations vanish would erase the required Ward action.

## 1. The old score belongs to the contact space

The pinned old note defines

\[
m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),
\quad q_x=1-m_x^2\ge\operatorname{sech}^2(6\beta)>0,
\]

\[
P_j(x)=\frac{\sigma_x-m_x}{q_x}
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,
\qquad
\mathcal P_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)P_j(x).
\tag{1.1}
\]

Thus \(P_j=(\sigma_x-m_x)g_j\), with \(g_j=d_j/(2q_x)\) bounded at fixed \(\beta_c\) and independent of \(\sigma_x\). It is a seven-point, spin-flip even, cubic-polar observable in \(\ker P_x\), where \(P_x\) here denotes conditional expectation, not the score component. It is therefore genuinely included in the finite-star classification; the obstruction is not a missed local observable.

An optional explicit identification with the new basis makes this exact. Let \(C=\cosh^2(2\beta)\) and let \(E_0,\ldots,E_3\) be the residuals in the new note. Then

\[
P_i=\frac14\left[
(C^2+1)E_{0,i}+C(C-1)E_{1,i}
+(C-1)^2E_{2,i}+C(C-1)E_{3,i}
\right].
\tag{1.2}
\]

To derive (1.2), where \(d_i\ne0\) the \(i\)-pair is opposite, so its contribution to the local field is zero. The identity

\[
\cosh^2\!\bigl(\beta(s_j+s_k)\bigr)
=\frac{C^2+1}{2}
+\frac{C(C-1)}2(p_j+p_k+s_js_k)
+\frac{(C-1)^2}{2}p_jp_k
\]

follows by expanding the four-neighbor even exponential. Multiplication by \((\sigma_0-m_0)d_i/2\) gives (1.2); where \(d_i=0\), both sides already vanish.

## 2. General normalization and contact budget

Use \(\delta\) only as the label of a chosen normalization; no existence of an operator of that scaling dimension is assumed. For a fixed bounded contact residual \(E_x=(\sigma_x-m_x)g_x\), define

\[
\mathcal E_a^{(\delta)}(h)
=a^{3-\delta}\sum_x h(ax)E_x,
\qquad
\Psi_a(f)=b_a\sum_x\sigma_xf(ax).
\tag{2.1}
\]

Write \(\Psi_a(f_r)=F_{r,x}+\sigma_x b_af_r(ax)\). The exact conditional expansion has only odd contact multiplicities \(k\). Under the same fixed-moment bounds used in the new theorem, bounded \(g_x\), and compact support of \(h\), a term of multiplicity \(k\) is bounded by

\[
C a^{3-\delta}a^{-3}|b_a|^k
=C a^{-\delta}|b_a|^k.
\tag{2.2}
\]

For \(|b_a|\le1\), the leading general bound is therefore

\[
\left|\left\langle\mathcal E_a^{(\delta)}(h)
\prod_r\Psi_a(f_r)\right\rangle\right|
\le C a^{-\delta}|b_a|.
\tag{2.3}
\]

In the prescribed pure-power normalization \(b_a=c_\Phi a^{3-\Delta}\), this is

\[
\boxed{\quad O\!\left(a^{3-\delta-\Delta}\right).\quad}
\tag{2.4}
\]

The higher odd terms have exponents \(k(3-\Delta)-\delta\). At \(\delta=4\) and \(\Delta<1\), the triple-contact term still vanishes as \(O(a^{5-3\Delta})\); it is the single-contact term that the generic bound fails to control.

The sufficient generic contact threshold is \(b_a=o(a^\delta)\), or \(\delta<3-\Delta\) for pure powers. At \(\delta=2\), \(\Delta<1\) supplies it. At \(\delta=4\), the generic budget is \(b_a/a^4=c_\Phi a^{-1-\Delta}\), which does not tend to zero. This is an upper-bound failure, not a proof that the actual matrix element diverges.

## 3. General derivative variance budget

Let \(D_i=\sum_\rho k_\rho(1-\tau_{z_\rho})Q_\rho\), where the \(Q_\rho\) are fixed bilinear observables and the coefficients and shifts are bounded independently of \(a\). Let

\[
\mathcal B(R)=\sum_{|z|\le R}G(z)^2.
\]

After summation by parts, each term of \(a^{3-\delta}\sum h(ax)D_i(x)\) has weight \(a^{3-\delta}[h(ax)-h(a(x-z))]\), hence one additional factor \(a\). Centering the bilinear primitive is exact because the weight sums to zero. The four-spin bound and a translated Cauchy–Schwarz estimate then give

\[
\boxed{
\left\|a^{3-\delta}\sum_x h(ax)D_i(x)\right\|_2^2
\le C_h a^{5-2\delta}\mathcal B(C_h/a).
}
\tag{3.1}
\]

The power follows independently from \(a^{2(4-\delta)}\) for the squared prefactor and \(a^{-3}\) for the first lattice-point sum. The remaining relative-coordinate sum is the bubble.

If \(G(z)\le C(1+|z|)^{-q}\), the standard-deviation bound is

\[
\begin{cases}
O(a^{1+q-\delta}),&q<3/2,\\
O\!\left(a^{(5-2\delta)/2}\sqrt{\log(1/a)}\right),&q=3/2,\\
O(a^{(5-2\delta)/2}),&q>3/2.
\end{cases}
\tag{3.2}
\]

For the full derivative-plus-contact argument, a convenient strict sufficient threshold is

\[
\delta<\min\{1+q,\;5/2,\;3-\Delta\}.
\tag{3.3}
\]

The endpoint logarithm is retained in (3.2). The dimension-four Ward application is far outside this range. Even a finite bubble does not make the generic bound (3.1) vanish at \(\delta=4\). Extra cancellations, subtractions, or source matching are indispensable if this approach is to handle that normalization.

## 4. The two applications side by side

| Normalization | Integral prefactor | Single-contact budget | Bilinear derivative variance budget |
|---|---:|---:|---:|
| Virial candidate, \(\delta=2\) | \(a\sum_x\) | \(b_a/a^2=c_\Phi a^{1-\Delta}\) | \(a\mathcal B(C/a)\) |
| Translation/stress-divergence score, \(\delta=4\) | \(a^{-1}\sum_x\) | \(b_a/a^4=c_\Phi a^{-1-\Delta}\) | \(a^{-3}\mathcal B(C/a)\) |

For the very same lattice observable,

\[
\mathcal V_a^{(2)}(h)=a^2\mathcal V_a^{(4)}(h).
\tag{4.1}
\]

Consequently a dimension-two \(o(1)\) result cannot be divided by \(a^2\) to obtain a dimension-four \(o(1)\) result. Such a transfer would require dimension-two mixed matrix elements to be \(o(a^2)\). The new generic rates do not give that.

For \(P_j\), the old exact identity is stronger than the crude contact budget and shows why zero is the wrong general target. For external smears with pairwise disjoint supports, old Eq. (3.5) reads

\[
\left\langle\mathcal P_a(\xi)\prod_r\Phi_a(f_r)\right\rangle
=-\sum_r\left\langle
\Phi_a\!\left(\sum_j\partial_{j,a}^{\rm sym}(\xi_jf_r)\right)
\prod_{s\ne r}\Phi_a(f_s)\right\rangle.
\tag{4.2}
\]

Whenever the requisite spin and derivative convergence is available, this is a finite Ward action and is generally nonzero for local \(\xi\). An overall translation in a translation-invariant correlation can of course cancel the sum; that special symmetry is not a local score estimate. Multiplying (4.2) by \(a^2\) is compatible with the new dimension-two vanishing theorem. There is no contradiction.

## 5. Gap-ledger implication

The old stress candidate is normalized as \(T_a(k)=\sum k_{ij}(ax)Q_{ij}^a(x)\), i.e. dimension three. A physical derivative contributes \(a^{-1}\), so its divergence and the score have dimension-four normalization. The actual residual is

\[
r_j^a=P_j+\sum_i[Q_{ij}^a(x)-Q_{ij}^a(x-e_i)],
\qquad
\mathcal R_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)r_j^a(x).
\tag{5.1}
\]

What is needed is cancellation between the correctly normalized score, stress divergence, and any explicitly specified source/contact counterterm. The new finite-star theorem does not establish that cancellation. In addition, the actual \(Q^a\) may have larger support or mixing coefficients outside the bounded finite-star assumptions.

A useful sufficient criterion could be formulated as an additional \(a^2\) suppression of the **renormalized residual insertion**, followed by the dimension-two theorem. It must be proved in the relevant mixed-insertion topology. It should not be asserted as a bare polynomial identity: the old nonzero translation-orbit obstruction for \(P_j\) prevents turning \(P_j+\operatorname{div}_{\rm lat}Q^a\) into \(a^2\) times a bounded fixed-star polynomial merely by a finite local divergence.

Suggested ledger entry: **Seven-point dimension-two virial exclusion does not close dimension-four translation Ward. Remaining input: a normalized mixed-insertion estimate for \(\mathcal R_a\), with its source/contact cancellation explicit.**
