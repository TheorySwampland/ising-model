# A square-root plane-contact lower bound on selected critical scales

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. Initial remote-main checkpoint: [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). This is a separate consequence of the actual logarithmic bubble lower bound. The companion [markov-boundary-gluing.md](../../../../../../work/markov-boundary-gluing.md), including its \(R^{1/3}\) contact theorem and its original assumptions, remains unchanged.

The source-plus-vacuum component joining two opposite macroscopic blocks meets their separating plane at least \(c\sqrt R\) times with a fixed positive probability, on a deterministic unbounded sequence of radii. The statement requires neither a power-law exponent nor any spin-field limit. The radius sequence can be sparse, the probability does not tend to one, and contacts are not the source set of a conditional current law.

## 1. Model and theorem

Use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Write

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\rm f},
\qquad q(r)=G(re_1),\qquad
\mathcal B_R=\sum_{z\in\Lambda_R}G(z)^2,
\qquad \Lambda_R=[-R,R]^3\cap\mathbb Z^3.
\tag{SQ1}
\]

These are finite observations of the one infinite-volume critical state. Let \(\mu_{\{x,y\}}\) and \(\mu_\varnothing\) be its original free-exhaustion full integer-current laws. Under their independent product, let \(C_x\) be the component containing \(x\) in the positive support of their sum. It also contains \(y\).

For integer \(R\ge1\), put

\[
A_R^\pm=\pm3Re_1+\Lambda_R,\qquad
\Pi_R=\{0\}\times[-R,R]^2,\qquad
M_R=|C_x\cap\Pi_R|.
\tag{SQ2}
\]

**Theorem.** There are a deterministic sequence of integers \(R_j\to\infty\) and constants \(c_1,c_2>0\), depending only on this fixed model, such that, uniformly for \(x\in A_{R_j}^+\) and \(y\in A_{R_j}^-\),

\[
\boxed{
(\mu_{\{x,y\}}\otimes\mu_\varnothing)
\left(M_{R_j}\ge c_1\sqrt{R_j}\right)\ge c_2.
}
\tag{SQ3}
\]

Every sufficiently large \(j\) is included; an initial finite part may be removed. The same estimate holds for each deterministic probability mixture of these endpoint pairs.

In particular, let \(w^+,w^-\) be deterministic nonnegative arrays supported respectively in \(A_R^+,A_R^-\), neither identically zero. Then it holds under

\[
\sum_{x\in A_R^+}\sum_{y\in A_R^-}
\frac{w_x^+w_y^-G(x-y)}
{\displaystyle\sum_{u\in A_R^+}\sum_{v\in A_R^-}
w_u^+w_v^-G(u-v)}
\bigl(\mu_{\{x,y\}}\otimes\mu_\varnothing\bigr).
\tag{SQ4}
\]

The source-pair denominator is positive. No smoothness or reflection matching of the arrays is required. A rule selecting the weights from the sampled currents is not covered by SQ4.

## 2. The actual bubble lower bound forces a large axial amplitude

The existing [critical-bubble-hardy-growth.md](../../../../../../work/critical-bubble-hardy-growth.md), Theorem 1, proves

\[
\mathcal B_R\ge c_H\log(2+R)\qquad(R\ge1).
\tag{SQ5}
\]

Its complete finite Hardy estimate sums the native Duminil-Copin–Panis lower inequality before Cauchy–Schwarz. SQ5 is the lower bound for the bubble itself. The weaker primary statement \(\mathcal B_R^2\gtrsim\log R\) is not silently substituted for it.

Set

\[
F(r)=(r+1)^{3/2}q(r),\qquad r\in\mathbb Z_{\ge0}.
\tag{SQ6}
\]

MMS gives \(G(z)\le q(|z|_\infty)\). The shell of integer radius \(r\ge1\) has \(24r^2+2\) sites, so, including the onsite term,

\[
\mathcal B_R
\le26\sum_{r=0}^{\lfloor R\rfloor}(r+1)^2q(r)^2
=26\sum_{r=0}^{\lfloor R\rfloor}\frac{F(r)^2}{r+1}.
\tag{SQ7}
\]

Consequently

\[
\boxed{\limsup_{r\to\infty}F(r)\ge\sqrt{c_H/26}>0.}
\tag{SQ8}
\]

To check this implication, it is enough to consider a finite limsup \(L\). For every \(\varepsilon>0\), all sufficiently large \(r\) have \(F(r)^2\le L^2+\varepsilon\). Divide SQ7 by \(\log R\) and let \(R\to\infty\); the fixed initial sum contributes zero. Together with SQ5 this gives \(c_H\le26(L^2+\varepsilon)\). Then let \(\varepsilon\downarrow0\). An infinite limsup already satisfies SQ8.

Choose once and for all

\[
\eta=\tfrac12\sqrt{c_H/26}>0.
\]

There is an unbounded sequence \(n_j\) and one finite constant \(C_{\rm rec}\ge1\) such that

\[
F(n_j)\ge\eta,\qquad
F(r)\le C_{\rm rec}F(n_j)
\quad(0\le r\le n_j).
\tag{SQ9}
\]

Both possibilities for \(F\) must be retained:

* If \(F\) is unbounded, choose successive record points with \(F(n_j)=\max_{0\le r\le n_j}F(r)\), after discarding any records below \(\eta\). Then \(C_{\rm rec}=1\).
* If \(F\) is bounded, let \(A=\sup_{r\ge0}F(r)<\infty\). SQ8 provides arbitrarily large \(n_j\) with \(F(n_j)\ge\eta\). For any such increasing sequence, \(C_{\rm rec}=A/\eta\) works.

This second case does not assert infinitely increasing records. It only uses a uniform bound on the entire past relative to the selected value, which is the property the plane calculation requires.

Let

\[
R_j=\lfloor n_j/16\rfloor,\qquad h_j=q(n_j).
\tag{SQ10}
\]

Remove any repeated or zero radii. Then \(R_j\to\infty\), and SQ9 gives the two bounds

\[
\boxed{
q(r)\le C_{\rm rec}h_j
\left(\frac{n_j+1}{r+1}\right)^{3/2}
\quad(0\le r\le n_j),\qquad
h_j\ge\eta(n_j+1)^{-3/2}.
}
\tag{SQ11}
\]

Neither bound is a pointwise lower estimate at every large distance. The first is a past-scale upper envelope based at the selected \(n_j\); the second applies at those selected points.

## 3. The plane second moment at exponent \(3/2\)

Fix \(j\), write \(R=R_j\), \(n=n_j\), \(h=h_j\), and note

\[
16R\le n<16(R+1),\qquad
\frac{n+1}{R+1}\le16.
\tag{SQ12}
\]

The derivation of companion SG17–SG22 only needs a fixed multiplicative constant in the past-scale upper envelope and an exponent below two. SQ11 supplies exactly these hypotheses at exponent \(3/2\). The following calculations make that reuse explicit.

The two-dimensional shell count and SQ11 imply

\[
\begin{aligned}
\chi^{\rm pl}_{2R}
&:=\sum_{\substack{z_1=0\\|z|_\infty\le2R}}G(z)\\
&\le C C_{\rm rec}h(n+1)^{3/2}
\sum_{r=0}^{2R}(r+1)^{-1/2}\\
&\le C' C_{\rm rec}h(R+1)^2 .
\end{aligned}
\tag{SQ13}
\]

The onsite summand \(r=0\) is included. The sum has order \(\sqrt R\), and SQ12 absorbs the other \((n+1)^{3/2}\) factor. Similarly, the three-dimensional shell sum and the lower MMS bound give

\[
\chi_R\asymp (R+1)^3h,
\tag{SQ14}
\]

with constants depending on \(C_{\rm rec}\). For the lower bound, every \(z\in\Lambda_R\) has \(|z|_1\le3R\le n\), so \(G(z)\ge q(n)=h\). The upper bound follows by summing \((r+1)^{1/2}\) after using SQ11.

For \(x\in A_R^+\), \(y\in A_R^-\), and \(z\in\Pi_R\), every leg from an endpoint to \(z\) has \(\ell^\infty\) length at least \(2R\) and \(\ell^1\) length at most \(8R\). The source separation has \(\ell^\infty\) length at least \(4R\) and \(\ell^1\) length at most \(12R\). These are all within the history controlled by \(n\). The two MMS directions and SQ11 therefore give, uniformly in the endpoints and plane point,

\[
G(x-z)\asymp h,\qquad
G(y-z)\asymp h,\qquad
G(x-y)\asymp h.
\tag{SQ15}
\]

For the source-plus-vacuum total component, the exact one-hit identity and the two-hit bound from [ADC, Proposition A.3](https://arxiv.org/html/1912.07973v4#A1.SS2) are

\[
P(z\in C_x)=\frac{G(x-z)G(y-z)}{G(x-y)},
\]

\[
P(z,v\in C_x)\le
\frac{G(x-z)G(z-v)G(v-y)+G(x-v)G(v-z)G(z-y)}
{G(x-y)}.
\tag{SQ16}
\]

The second expression also bounds repeated markers \(z=v\). It is a sourced-plus-vacuum identity, not a statement for the single source current without its independent vacuum.

Sum SQ16 over the plane patch. By SQ13 and SQ15,

\[
\begin{aligned}
c_0(R+1)^2h
&\le E M_R\le C_0(R+1)^2h,\\
E M_R^2
&\le C_0 h\,|\Pi_R|\,\chi^{\rm pl}_{2R}
\le C_1[(R+1)^2h]^2.
\end{aligned}
\tag{SQ17}
\]

All constants are independent of \(j,x,y\). Paley–Zygmund gives

\[
P\left(M_R\ge\tfrac12c_0(R+1)^2h\right)
\ge\frac{c_0^2}{4C_1}>0.
\tag{SQ18}
\]

Finally, the second inequality of SQ11 and SQ12 yield

\[
(R+1)^2h
\ge\frac{\eta}{16^{3/2}}\sqrt{R+1}.
\tag{SQ19}
\]

Combining SQ18 and SQ19 proves SQ3. The probability bound is uniform before taking a deterministic endpoint mixture, so SQ4 follows by averaging.

The one/two-hit estimates originate in finite free graphs. For each fixed \(j,x,y\), finite correlations converge to the displayed positive infinite-volume ones. The finite source denominator is eventually bounded below by a fixed fraction of \(G(x-y)\), and finite numerators are bounded above by their infinite values. The first-moment lower estimate is likewise valid in all sufficiently large boxes. Thus the same moment argument holds uniformly on that fixed-scale tail. The prescribed infinite current law gives SQ16 directly; equivalently, at criticality its fixed-source total components are almost surely finite, and finite closed-component records pass the finite probabilities. No volume threshold uniform over growing \(j\) is required or asserted.

## 4. Scope and the boundary approximation problem

The theorem improves the sufficient contact threshold from \(R^{1/3}\) in companion SG23 to \(\sqrt R\) on a possibly different deterministic radius sequence. The new input is the already proved logarithmic bubble lower bound. The earlier proof and its susceptibility-only meaning are left intact.

The conclusion is \(M_{R_j}\ge c\sqrt{R_j}\) with probability at least \(c'>0\). It does not claim \(M_{R_j}/\sqrt{R_j}\to\infty\), a bound at all sufficiently large radii, or a probability tending to one. In the bounded case for \(F\), SQ19 supplies only a fixed positive coefficient, and no divergence can be inferred from it.

The marked component includes any vacuum paths attached to its source component; unrelated vacuum components are absent from the record. Its plane contacts are vertex visits. They need not be odd crossing bonds and are not automatically the residual sources after conditioning on a current record. Therefore SQ3 does not extend a many-source conditional theorem, and does not assert the same contact bound for the unaugmented single current.

It does show that recording every contact of this marked total component cannot, with an error tending to zero, be replaced by a record with \(o(\sqrt{R_j})\) contacts on these scales. A selective first-entry construction or an integration of many contacts remains possible. No conclusion about the signed boundary gluing residual or the original non-Gaussian conformal scaling limit follows from this counting statement alone.

## 5. Source and verification record

| Source | Immutable identity and use |
|---|---|
| [critical-bubble-hardy-growth.md](../../../../../../work/critical-bubble-hardy-growth.md) | Initial-main blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da; Sections 1–3 and the complete H2 proof reread here |
| [review-critical-bubble-hardy-growth.md](../../../../../../work/review-critical-bubble-hardy-growth.md) | Initial-main blob 1ac8e108bdd66cf4eb26aabae48a1ec70af15276; prior own-unit adoption, not a replacement for the H2 derivation |
| [markov-boundary-gluing.md](../../../../../../work/markov-boundary-gluing.md) | Same-batch frozen author SHA-256 7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772; SG15–SG23a supplies the plane-moment architecture, reproduced with its new envelope above |
| Aizenman–Duminil-Copin, arXiv:1912.07973v4 | Proposition A.3, (A.10)–(A.11), and its finite proof reopened in this investigation |
| Duminil-Copin–Panis, arXiv:2404.05700v2 | Theorem 1.3 is the primary native lower inequality behind H2; Theorem 1.8 and Remark 1.9 were also reopened, but their bubble statements alone are not quoted as SQ5 |

Root proposed the use of the actual logarithmic bubble to retain the endpoint \(3/2\), including the bounded/unbounded split for \(F\). The old-unit investigator independently reconstructed this endpoint argument, while the current-mixing investigator checked H2 and wrote the complete present proof. A final-file independent review is required before adoption. No current simulation, numerical estimate of \(\beta_c\), or automated theorem check was used. Only this new file was added; the companion, old files, indices and peer units were not changed.
