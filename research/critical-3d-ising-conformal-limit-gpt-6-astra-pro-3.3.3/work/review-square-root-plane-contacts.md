# Independent review of the square-root plane-contact corollary

Reviewed 2026-10-07 by the old-unit/proof-audit investigator, unit Ising 3.3.3. I read and independently recalculated the complete frozen [square-root-plane-contacts.md](square-root-plane-contacts.md), Sections 1–5 and equations SQ1–SQ19.

| Frozen author object | Value |
|---|---|
| Bytes | 12087 |
| Lines | 245 |
| SHA256 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 |
| Git blob | 77a199ed444beac95363118679e9e1748b455c94 |

**Verdict: accepted as stated.** The logarithmic lower bound for the actual bubble forces nonvanishing axial amplitude at exponent \(3/2\). Treating bounded and unbounded amplitude sequences separately produces the uniform past-scale envelope required for the plane second moment. It follows that the original source-plus-vacuum total component has at least \(c\sqrt{R_j}\) plane contacts with probability at least \(c'>0\), on a deterministic sequence of radii, uniformly in all displayed endpoints and their deterministic probability mixtures. No mathematical revision is required.

Root proposed the endpoint argument and its two cases. Before this final manuscript was written, I independently checked that proposal and recommended keeping it separate from the susceptibility-only contact theorem. The present review then checks the actual final file, its additional bubble dependency, and the complete moment and limit arguments. It is not described as blind review. The companion author file and [its contact review](review-markov-boundary-contacts.md) remain unchanged.

## 1. The stronger input is the bubble itself

Use only the prescribed infinite-volume critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Write

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\rm f},
\qquad q(r)=G(re_1),\qquad
\mathcal B_R=\sum_{z\in\Lambda_R}G(z)^2.
\tag{SR1}
\]

The proof needs the actual all-radius inequality

\[
\mathcal B_R\ge c_H\log(2+R),\qquad R\ge1.
\tag{SR2}
\]

I reopened the complete [critical-bubble-hardy-growth.md](critical-bubble-hardy-growth.md), its [review](review-critical-bubble-hardy-growth.md), and directly recalculated the part proving H2. The author source has SHA256 `3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669` and Git blob `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da`, matching the source recorded at the initial checkpoint [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c).

For clarity about the strength and provenance of this input, its proof starts with the native three-dimensional inequality

\[
c_0\le q(n)\left[\chi_{4n}
+n\sum_{k=0}^{4n}(k+2)q(k)\right],\qquad n\ge n_0,
\tag{SR3}
\]

where \(\chi_R=\sum_{z\in\Lambda_R}G(z)\). I reopened [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, (1.13), and the definition of its sharp length](https://arxiv.org/html/2404.05700v2). At the fixed \(\beta_c>0\), that length is infinite and its fixed inverse-temperature factor is absorbed into \(c_0\). The own-unit adoption retains the audited positive-quadratic spectral repair of the off-axis shorthand in the primary derivation; it does not require a positive spectral measure for the isolated cross matrix element.

Here is the actual strengthening from (SR3), independently checked rather than inferred from the review label. Set \(a_k=(k+1)q(k)\) and

\[
K_{nk}=n^{-1}\mathbf1_{\{k\le4n\}},
\qquad 1\le n\le N,\quad0\le k\le4N.
\]

With \(w_j=(j+1)^{-1/2}\), the row and column sums satisfy

\[
\sum_kK_{nk}w_k\le Cw_n,
\qquad
\sum_nK_{nk}w_n\le Cw_k.
\tag{SR4}
\]

The first comparison sums \((k+1)^{-1/2}\) through \(4n\) and divides by \(n\). For the second, sum \(n^{-3/2}\) from \(\max(1,\lceil k/4\rceil)\) to infinity. Its \(k=0\) column is finite. Weighted Cauchy–Schwarz consequently gives an \(N\)-independent norm \(\|K\|_{2\to2}\le C\).

MMS shell counting bounds the bracket in (SR3) above by \(Cn\sum_{k\le4n}a_k\). Hence

\[
\frac c n\le q(n)\sum_{k\le4n}a_k
\le a_n(Ka)_n.
\]

Summing this unsquared inequality and using the operator norm gives

\[
c\log N-C
\le\sum_{n=n_0}^{N}a_n(Ka)_n
\le C\sum_{k=0}^{4N}a_k^2.
\tag{SR5}
\]

The opposite MMS comparison on the \(\ell^1\) sphere of radius \(k\) gives

\[
\mathcal B_{4N}\ge
1+\sum_{k=1}^{4N}(4k^2+2)q(k)^2
\ge\sum_{k=0}^{4N}a_k^2.
\tag{SR6}
\]

The spheres are disjoint and contained in \(\Lambda_{4N}\); the onsite term and the inequality \(4k^2+2\ge(k+1)^2\) have the correct direction. Choosing \(N=\lfloor R/4\rfloor\), using monotonicity, and adjusting the positive constant on bounded radii proves (SR2). This verifies the complete numerical input needed for the new corollary. The annular history estimate and observation-matrix consequence in the source file are not inputs here.

The primary paper's Theorem 1.8 proves bubble divergence. Its Remark 1.9 displays \(\mathcal B_{16n}^2\ge c\log n\) in three dimensions. I checked those locations directly. Neither statement alone is being substituted for (SR2), and the author's distinction is accurate. No susceptibility lower bound or near-critical uniform statement is needed for the new endpoint step.

## 2. From a harmonic average to a positive limsup

Define the nonnegative finite sequence

\[
F(r)=(r+1)^{3/2}q(r),\qquad r\ge0.
\tag{SR7}
\]

At radius \(r\ge1\), the \(\ell^\infty\) shell has exactly \(24r^2+2\) vertices. Applying the upper MMS comparison and including the origin gives

\[
\mathcal B_R\le
26\sum_{r=0}^{\lfloor R\rfloor}(r+1)^2q(r)^2
=26\sum_{r=0}^{\lfloor R\rfloor}\frac{F(r)^2}{r+1}.
\tag{SR8}
\]

The numerical constant 26 is valid for every shell, including \(r=0\). The extra factor \((r+1)^{-1}\) after introducing \(F\) is exact, not a dimensional approximation.

If \(L=\limsup_{r\to\infty}F(r)<\infty\), then for every \(\varepsilon>0\) there is a finite cutoff beyond which \(F(r)^2\le L^2+\varepsilon\). Divide (SR8) by \(\log R\). The fixed initial contribution vanishes and

\[
\frac1{\log R}\sum_{r=0}^{\lfloor R\rfloor}\frac1{r+1}\longrightarrow1.
\]

Combining with (SR2) gives \(c_H\le26(L^2+\varepsilon)\), and then

\[
\limsup_{r\to\infty}F(r)\ge\sqrt{c_H/26}.
\tag{SR9}
\]

An infinite limsup already satisfies the conclusion. This verifies SQ8 with its displayed constant. The argument controls a limsup, not a liminf, and cannot supply the needed endpoint amplitude at all large radii.

Fix \(\eta=\tfrac12\sqrt{c_H/26}>0\). There are infinitely many arbitrarily large integers with \(F(r)\ge\eta\). That fact alone does not make them exact record points. The two-case construction in the next section is therefore necessary at the endpoint.

## 3. Both amplitude cases produce one fixed envelope constant

If \(F\) is unbounded, choose successively larger finite maxima. Their indices \(n_j\) diverge, and after discarding a finite beginning they obey

\[
F(n_j)\ge\eta,\qquad
F(r)\le F(n_j)\quad(0\le r\le n_j).
\]

If \(F\) is bounded, set \(A=\sup_{r\ge0}F(r)<\infty\). Use (SR9) to choose increasing \(n_j\to\infty\) with \(F(n_j)\ge\eta\). Then

\[
F(r)\le A\le\frac A\eta F(n_j)
\qquad(0\le r\le n_j).
\]

In this case \(A\ge\limsup F\ge2\eta\), so \(A/\eta\ge1\). Thus both cases give a deterministic sequence and a **single finite** \(C_{\rm rec}\ge1\) such that

\[
F(n_j)\ge\eta,\qquad
F(r)\le C_{\rm rec}F(n_j)\quad(0\le r\le n_j).
\tag{SR10}
\]

The bounded-case constant need not have a known numerical value. It is a fixed property of this one actual model, independent of \(j\), the source endpoints, and the deterministic mixture weights. The theorem's constants are allowed exactly that dependence. There is no claim of a common constant for an unknown parameter family.

Put \(R_j=\lfloor n_j/16\rfloor\) and \(h_j=q(n_j)\), and remove repeated and bounded initial radii. A divergent integer sequence cannot remain in finitely many such floor blocks, so the remaining \(R_j\) still diverges. Writing \(n_j=16R_j+s_j\), \(0\le s_j\le15\), gives

\[
16R_j\le n_j,\qquad
n_j+1\le16(R_j+1).
\tag{SR11}
\]

The exact two estimates supplied by (SR10) are

\[
q(r)\le C_{\rm rec}h_j
\left(\frac{n_j+1}{r+1}\right)^{3/2}
\quad(0\le r\le n_j),
\qquad
h_j\ge\eta(n_j+1)^{-3/2}.
\tag{SR12}
\]

They concern only the chosen history and its selected endpoint. This is sufficient; no all-scale two-sided power law, growing sequence of exact records in the bounded case, or eventual \(r^{-3/2}\) lower bound has been assumed.

## 4. Shell sums, endpoint legs, and the two-current moments

Fix one retained \(j\) and abbreviate \(R=R_j\), \(n=n_j\), \(h=h_j\). The square shell in the separating plane has \(8r\) points when \(r\ge1\). The upper MMS comparison and (SR12) give

\[
\begin{aligned}
\chi^{\rm pl}_{2R}
&:=\sum_{\substack{z_1=0\\\|z\|_\infty\le2R}}G(z)\\
&\le C C_{\rm rec}h(n+1)^{3/2}
\sum_{r=0}^{2R}(r+1)^{-1/2}\\
&\le C' C_{\rm rec}h(R+1)^2.
\end{aligned}
\tag{SR13}
\]

All summed radii are at most \(n\), and (SR11) is used only after the sum has been bounded by \(C\sqrt{2R+1}\). The onsite term is included. At \(r=0\), (SR12) itself gives \(1\le C_{\rm rec}h(n+1)^{3/2}\), so the envelope covers it.

The three-dimensional shell sum instead has summand \((r+1)^{1/2}\) after inserting the same envelope. Its sum is at most \(C(R+1)^{3/2}\). The lower MMS comparison gives \(G(z)\ge h\) for every \(z\in\Lambda_R\), because \(\|z\|_1\le3R\le n\). These prove

\[
\chi_R\asymp (R+1)^3h,
\tag{SR14}
\]

with constants depending only on \(C_{\rm rec}\). This auxiliary comparison is consistent with the subsequent source calculation and does not replace its denominator.

For every \(x\in A_R^+=3Re_1+\Lambda_R\), \(y\in A_R^-=-3Re_1+\Lambda_R\), and \(z\in\Pi_R\), the endpoint-plane displacements have \(\ell^\infty\) norm at least \(2R\) and \(\ell^1\) norm at most \(8R\). The source displacement has corresponding bounds \(4R\) and \(12R\). All upper bounds are at most \(n\). Consequently

\[
h\le G(x-z),\ G(y-z),\ G(x-y)\le K h
\tag{SR15}
\]

holds for some fixed \(K\), for example \(K=16^{3/2}C_{\rm rec}\). This follows separately from the lower and upper MMS inequalities; it is uniform even at the boundaries of the two source boxes.

The current law is the independent product \(\mu_{\{x,y\}}\otimes\mu_\varnothing\), and \(C_x\) is the total component in their sum. The one-hit identity and two-hit inequality are the exact source-normalized formulas in SQ16. I directly reopened [ADC, arXiv:1912.07973v4, Proposition A.3, (A.10)–(A.11)](https://arxiv.org/html/1912.07973v4#A1.SS2) and its finite proof while reviewing the companion, and reconstructed that proof in [review-markov-boundary-contacts.md](review-markov-boundary-contacts.md), (RC9)–(RC12). They involve precisely this sourced-plus-vacuum total, with denominator \(G(x-y)\). The diagonal case has a right side twice the one-hit probability and is valid as an upper bound.

Put \(s_R=(R+1)^2h\). Summing the one-hit identity and using (SR15) gives

\[
b s_R\le E M_R\le B s_R
\tag{SR16}
\]

with fixed positive \(b,B\). Each two-hit probability is at most \(2K^2hG(z-v)\). Summing over all ordered plane pairs, retaining \(z=v\), and then using (SR13), gives

\[
E M_R^2
\le2K^2h\,|\Pi_R|\,\chi^{\rm pl}_{2R}
\le B' s_R^2.
\tag{SR17}
\]

The constants may depend on \(C_{\rm rec}\) but not on \(j,x,y\). No independence of the plane-hit indicators and no higher-point current inequality is used. This fully checks SQ13–SQ17 with the endpoint exponent and its retained envelope constant.

## 5. Probability, square-root threshold, mixtures, and exhaustion

Paley–Zygmund applied to (SR16)–(SR17) yields

\[
P^{xy,\varnothing}(M_R\ge\tfrac12 b s_R)
\ge\frac{b^2}{4B'}.
\tag{SR18}
\]

Indeed, \(\tfrac12 b s_R\le\tfrac12 E M_R\), so the usual event at half the mean is contained in the displayed event. The lower bound on its probability has the correct direction.

The selected amplitude and the exact floor ratio then give

\[
s_R=(R+1)^2h
\ge\eta\frac{(R+1)^2}{(n+1)^{3/2}}
\ge\frac\eta{16^{3/2}}\sqrt{R+1}
\ge\frac\eta{16^{3/2}}\sqrt R.
\tag{SR19}
\]

Thus SQ3 follows with, for example, \(c_1=b\eta/(2\cdot16^{3/2})\) and \(c_2=b^2/(4B')\). This explicitly tracks why the constants are uniform despite the bounded-case \(C_{\rm rec}\).

Every endpoint pair satisfies this same lower bound before averaging. Any deterministic probability mixture therefore satisfies it. In SQ4 the source boxes are finite, both nonnegative weight arrays are nonzero, and every source-pair correlation is positive. The weighted denominator is consequently finite and positive and the displayed weights sum to one. Arbitrarily spiky arrays or arrays varying with \(j\) cause no loss of the constants. They do not have to be reflected copies. Signed or current-adaptive weights are not included.

For the infinite current law, the precise limit order is the same as in the companion review, Section 7. Fix \(j,x,y\) first. In sufficiently large finite free boxes, all finitely many positive endpoint-plane correlations and the source denominator approximate their infinite values within fixed factors. Finite numerators are bounded above by their infinite counterparts. The lower first moment and upper second moment, with the source denominator retained, therefore hold uniformly in that fixed-scale tail of boxes. MMS is applied to the infinite covariances, not asserted for a changing finite domain.

The full integer-current laws converge locally under free exhaustion. At this critical point, the fixed-source total component is almost surely finite, as recorded in ADC Section 3.2, footnote 3. To pass a probability concerning all of \(C_x\), restrict first to the event that this component lies in a fixed large finite box. That event and its intersection with the desired contact event are cylinder events after retaining the zero crossing counts. Their probabilities converge. Almost sure component finiteness makes the omitted probability arbitrarily small as the cutoff grows, both in the limit and eventually in the finite approximants. Taking the outer-volume limit at fixed scale and then the cutoff limit proves the infinite contact probability statement.

This is stronger justification than local weak convergence alone. It does not require a box size proportional to \(R_j\), a volume convergence rate uniform in growing \(j\), or truncation of positive current counts. Since only finitely many endpoints are present at each fixed \(R_j\), the finite-volume cutoff could also be chosen simultaneously for them; the final theorem already has constants uniform in all endpoints.

## 6. Scope, novelty, and final verification

The accepted threshold is \(c\sqrt{R_j}\) with a fixed positive probability on a deterministic unbounded sequence. The amplitude can be bounded, so the proof does not force \(M_{R_j}/\sqrt{R_j}\) to diverge. The sequence can differ from the companion's \(q\in(5/3,2)\) record sequence. No density, bounded-gap, all-radius, or high-probability conclusion is implicit.

A law of the complete contact set supported on at most \(K_j=o(\sqrt{R_j})\) points has probability zero for the event \(\{|D|\ge c_1\sqrt{R_j}\}\) for all sufficiently large \(j\). The actual contact law assigns this event probability at least \(c_2\). Their total variation distance is therefore at least \(c_2\). This verifies the precise obstruction to approximating the full contact record by retaining only that many contacts. It does not obstruct a different compressed record that need not retain the entire contact set.

The marked total component can include vacuum paths attached to its source component. It is not the unaugmented single-current component. Contact vertices are not proved to be odd normal bonds or conditional-current parity sources. This corollary supplies no signed gluing residual bound, no uniform microscopic-plane regression theorem, no trace sufficiency, and no exclusion of a Gaussian scaling subsequence. The original fixed-power non-Gaussian conformal-limit target remains open.

The new deduction is the use of the already established logarithmic bubble to reach the endpoint envelope exponent \(3/2\), with its bounded/unbounded split, and the resulting square-root contact threshold. The Hardy bubble proof, plane second-moment method, and primary one/two-hit formulas keep their own provenance. In particular, the companion susceptibility-only theorem is neither retroactively strengthened under its former assumptions nor replaced by this corollary.

For this review I read the complete final author object, the complete bubble source and its review, the relevant primary locations above, and the companion contact calculation already independently reviewed in this continuation. I recalculated the required H2 proof, the exact shell factors, the harmonic-limsup step, both record cases, the floor ratio, the repeated-marker contribution, the moment constants, the mixture normalization, and the global-event volume passage. No simulation, count cutoff, or automated theorem checker was used. Hashes were recomputed from actual bytes. Only this new review was written for this task; both frozen author objects, the earlier review, peer units, and indices were left unchanged.
