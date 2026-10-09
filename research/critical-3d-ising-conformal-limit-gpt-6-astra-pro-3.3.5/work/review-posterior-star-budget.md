> Publication encoding note — natural batch 26, Ising 3.3.5.
> The complete independent mathematical review below binds the original frozen author body,
> 14752 bytes / 313 LF, SHA256 ac7e4f50f2347c709cebd9a20a2d7913091c63809097d3896c40f81d5a1cf4c6.
> The canonical main repairs exactly three accidental carriage-return bytes in TeX roman-type
> distinct-index subscripts: each CR is replaced by the two ASCII bytes backslash and r.
> Its publication body is 14755 bytes / 313 LF,
> SHA256 ab1fa73c8b3593b3cfe947986c223658262d9927412e50b6530da5571876960c, Git blob c4bac92f95b8f8b638c1c2a0da2d10adceeeca20.
> No other author-body byte, hypothesis, formula, label or conclusion changes.
> The original main and review remain preserved byte for byte in the batch26 source record.
> This prefatory publication note is by root; the review below is unchanged.
> Exact encoding and identity checks are recorded by the separate report/source review,
> without being counted as an additional mathematical-review vote.

# Complete independent review of the posterior star budget

2026-10-09 UTC. Ising 3.3.5, batch 26. Reviewer: scale_review24 (/root/scale_review24). This is a complete independent, nonauthor, nonblind mathematical review. The authors are posterior_budget25 and root; root's occurrence-classification and collision-payment checks are author contributions.

## 1. Verdict and frozen object

**PASS for ST1–ST25 in the exact frozen body, with the stated model, source, field and observation restrictions. No mandatory mathematical amendment was found.**

The reviewed manuscript is [batch26-posterior-star-budget.md](posterior-star-budget.md), intended for adoption as work/posterior-star-budget.md. This review's relative target already uses that canonical name.

| Identity | Value |
|---|---|
| UTF-8 bytes / literal LF | 14752 / 313 |
| SHA256 | ac7e4f50f2347c709cebd9a20a2d7913091c63809097d3896c40f81d5a1cf4c6 |
| Git blob SHA-1 | 903aea26fe4ea2005c82b47e1d2161a4227821c2 |
| Freeze receipt | batch26-posterior-star-freeze.md |
| Receipt bytes / LF | 3536 / 33 |
| Receipt SHA256 | ca95f3a44b58b34ca04cb0363ed927be37f65cb3c20cf594fce5d1c6cea47ddd |
| Receipt Git blob | 183dd041a2c726143e92ad19090bafeac202b37c |

I personally read the complete manuscript, LF 1–313, and complete freeze receipt, LF 1–33. Both outputs were complete and untruncated. I had no batch26 author contribution and did not read an unequal-rate development or other developing author draft. I independently recomputed the partition representation, every collision class and source-leg contribution, both class sums, and the arithmetic yielding 1030.

This result closes an actual positive-time budget for the specified finite star family. It does not close the corresponding budget on a general graph, with unequal leaf rates, or with a positive-rate observed center. The original three-dimensional Gaussian-source PF18, the original moving-source criterion PM22, and the original critical non-Gaussian conformal full scaling-limit problem remain OPEN.

## 2. Exact scope: ST1–ST6

The model is a finite star with finite \(J_i\ge0\), so \(0\le r_i=\tanh J_i<1\). Its source \(X=w_0S+\sum_i a_iL_i\) has deterministic nonnegative coefficients. All \(n\) leaves, and all ordered triples of those leaves, occur in \(\mathcal T(h)\). A central source coefficient \(w_0\) and an arbitrary central external field \(h_0\) are allowed. The center is excluded from the tensor's three observed-coordinate slots.

The theorem is pointwise in every finite real field vector \(h\in\mathbb R^{n+1}\). It is stronger than an averaged statement within this same finite family, and its proof does not use a covariance spectral or source-adaptation hypothesis. Finite couplings can approach infinity without deteriorating the constant, but the statement itself is for finite couplings; no hard-constraint limiting model is silently substituted.

For the Gaussian observation, the posterior likelihood is
\[
\exp\left\{\sqrt{uq}\sum_iY_iL_i-\frac{uq}{2}\sum_iL_i^2\right\}.
\]
The last term is \(-unq/2\), independent of the spins. Thus the posterior retains the exact same star and couplings, with physical fields \(h_0=0\) and \(h_i=\sqrt{uq}\,Y_i\). The latent center's mean still changes through the leaves; the physical field statement \(h_0=0\) does not assert that its posterior mean is zero.

Multilinearity gives
\[
\kappa_4(X,\sqrt qL_i,\sqrt qL_j,\sqrt qL_k)
=q^{3/2}\kappa_4(X,L_i,L_j,L_k).
\]
The two complete squared tensors therefore receive the same factor \(q^3\). Dividing by the unchanged prior \(6V\), for \(V>0\), and integrating the pointwise ST4 inequality in the actual output law proves ST6. The fields need not be independent, Gaussian, bounded, or of one sign. The pointwise bound is uniform, so it supplies a finite deterministic upper bound for the integrand before this expectation.

The result holds for every finite strength \(u\ge0\). There is no curvature restriction \(u\rho<1\) in this proof. Common rate is essential to this particular deduction from the unweighted complete tensor: an unequal-rate tensor has nonconstant weights \(q_iq_jq_k\), which cannot be factored out of the two sides.

## 3. ST7–ST12: latent representation and all-field derivatives

For one leaf,
\[
\sum_{L_i=\pm1}e^{(h_i+J_iS)L_i}
=2\cosh J_i\cosh h_i(1+Sr_i\tanh h_i).
\]
Writing \(1+Sb=\sqrt{1-b^2}\,e^{S\operatorname{arctanh}b}\), with \(b=r_i\tanh h_i\), and then summing the center proves ST7–ST8, including the one-half coefficient in \(g_i\) and the constant
\[
C_J=(n+1)\log2+\sum_i\log\cosh J_i.
\]
Every logarithm and inverse hyperbolic tangent is well defined because \(|r_i\tanh h_i|<1\). This is an exact finite positive partition function, not an approximation valid only at small fields.

Applying \(D_X=w_0\partial_{h_0}+\sum_i a_i\partial_{h_i}\) gives
\[
E_hX=\sum_i a_i g_i'(h_i)+
\left(w_0+\sum_i a_i p_i\right)\tanh H,
\]
which verifies ST9–ST10. In particular \(C(h)\) already includes the source contributions from the center and from leaves outside any selected observed triple.

The useful derivative representation is
\[
p_i(h_i)=
\frac{\sinh(2J_i)}{\cosh(2h_i)+\cosh(2J_i)}
\quad(J_i>0).
\]
It is nonnegative, is maximal at zero, and has maximum \(\tanh J_i=r_i\). For \(b_i=\log p_i\),
\[
b_i'=-\frac{2\sinh(2h_i)}{\cosh(2h_i)+\cosh(2J_i)},\qquad
b_i''=-4\frac{1+\cosh(2h_i)\cosh(2J_i)}
{(\cosh(2h_i)+\cosh(2J_i))^2}.
\]
These imply \(|b_i'|\le2\) and \(|b_i''|\le4\), uniformly over all the stated fields and couplings. Hence \(|p_i'|\le2p_i\le2r_i\) and \(|p_i''|\le8p_i\le8r_i\). For \(J_i=0\), \(p_i\) and its derivatives vanish directly; no logarithm of zero is used. Since the source is nonnegative, \(0\le C(h)\le c=w_0+\sum_i a_ir_i\). This verifies every part of ST11 without an unbounded factor \((1-r_i^2)^{-1}\).

For \(z=\tanh H\), ST12 is the exact binary-center cumulant calculation:
\[
K_2=1-z^2,\quad K_3=-2z(1-z^2),\quad
K_4=-2(1-z^2)(1-3z^2).
\]
The last absolute bound follows, for example, by putting \(x=z^2\in[0,1]\): \(1-4x+3x^2\) lies between \(-1/3\) and \(1\). Thus \(|K_4|\le2\), and the other stated bounds are immediate. A mixed-field fourth cumulant is allowed to have either sign; no zero-field fourth-order sign is imposed here.

## 4. ST13–ST16: covariance and the diagonal class

Conditional on the center, the leaves are independent and
\[
E_h[L_i\mid S]=g_i'(h_i)+p_iS.
\]
This identity follows by differentiating the one-leaf conditional partition function in Section 3. Therefore
\[
\operatorname{Cov}_h(S,L_i)=p_i\operatorname{Var}_hS,\qquad
\operatorname{Cov}_h(L_i,L_j)=p_ip_j\operatorname{Var}_hS
\quad(i\ne j).
\]
At zero field this gives \(E_0[SL_i]=r_i\) and \(E_0[L_iL_j]=r_ir_j\) for distinct leaves, while \(L_i^2=1\). Thus
\[
F_i=a_i+r_i\left(w_0+\sum_{j\ne i}a_jr_j\right)
=cr_i+a_i(1-r_i^2),
\]
as in ST13.

For arbitrary fields, expand the source covariance using the diagonal variance and the two conditional formulas:
\[
\operatorname{Cov}_h(X,L_i)
=a_i\operatorname{Var}_hL_i+
p_i\operatorname{Var}_hS
\left(w_0+\sum_{j\ne i}a_jp_j\right).
\]
Every term is nonnegative. Using variances at most one and \(p_j\le r_j\) proves ST14. This is a self-contained star calculation. Neither DSS nor a general external-field covariance theorem is needed as a new premise.

For ST15, condition \(X\) on the binary \(L_i\). At fixed other fields, \(E_h[X\mid L_i]=A+B L_i\), where \(A,B\) do not depend on \(h_i\), since the \(h_iL_i\) factor cancels in each conditional law. Consequently \(E_hX=A+Bm_i\), \(m_i'=1-m_i^2\), and
\[
m_i'''=(6m_i^2-2)(1-m_i^2).
\]
Three field derivatives give
\[
\kappa_{4,h}(X,L_i,L_i,L_i)
=(6m_i^2-2)\operatorname{Cov}_h(X,L_i).
\]
The coefficient has absolute value at most four. Combining this with ST14 proves the complete diagonal-square bound \(16D\). This step retains the single-leaf \(g_i\) contribution that would be lost by applying only the mixed-derivative formula to diagonal entries.

## 5. ST17–ST18: all zero-field source legs and occurrence counts

I independently checked each source leg before summing the nonnegative source coefficients. At zero field all single-spin means are zero, so the fourth cumulant is its fourth moment minus the three pair products. Conditional leaf independence and \(L_i^2=1\) suffice for each entry.

For the all-equal observed triple \(i,i,i\), the source legs are
\[
\kappa_4(S,L_i,L_i,L_i)=-2r_i,\qquad
\kappa_4(L_i,L_i,L_i,L_i)=-2,
\]
\[
\kappa_4(L_\ell,L_i,L_i,L_i)=-2r_\ell r_i\quad(\ell\ne i).
\]
Their source contraction is exactly \(-2F_i\).

For the observed pattern \(i,i,j\), with \(i\ne j\), the complete source-leg table is:

| Source spin | Zero-field fourth cumulant with \(L_i,L_i,L_j\) |
|---|---|
| Center \(S\) | \(-2r_i^2r_j\) |
| Repeated leaf \(L_i\) | \(-2r_ir_j\) |
| Unique leaf \(L_j\) | \(-2r_i^2r_j^2\) |
| Other leaf \(L_\ell\), \(\ell\notin\{i,j\}\) | \(-2r_\ell r_i^2r_j\) |

Summing gives
\[
-2r_ir_j\left[
a_i+r_i\left(w_0+\sum_{\ell\ne i}a_\ell r_\ell\right)\right]
=-2F_ir_ir_j.
\]
The covariance label is the repeated index \(i\), not the unique index \(j\). The \(a_i\) and \(a_j\) contributions differ and have both been retained.

For three distinct observed leaves \(i,j,k\), put \(P=r_ir_jr_k\). The center-source entry is \(-2P\), and every leaf-source entry is \(-2r_\ell P\), including \(\ell=i,j,k\). For example, if \(\ell=i\), the entry is \(-2r_i^2r_jr_k\); its fourth-moment term cancels the pair product containing \(E[L_i^2]\), leaving the other two pair products. Contracting all source legs therefore gives \(-2cP\). This verifies all three formulas in ST17 without excluding collisions between the source and observation labels.

Their squared occurrence counts are:

| Observed class | Ordered multiplicity used in the sum | Initial contribution |
|---|---|---|
| \(i,i,i\) | One per \(i\) | \(4D\) |
| \(i,i,j\), \(i\ne j\) | Three placements of the unique index, for every ordered repeated/unique pair | \(12\sum_{i\ne j}F_i^2r_i^2r_j^2\) |
| \(i,j,k\) distinct | The sum already contains all six permutations | \(4c^2S_3\) |

This proves the exact ST18 decomposition. It is the complete observed-leaf tensor, not just its off-diagonal portion.

## 6. ST19–ST20: controlling the growing leaf sum

Let \(x_i=r_i^2\in[0,1]\) and \(k=\sum_i x_i\). The scalar inequality \(k^2\le2k+S_3\) holds for every real value of \(k\), not just for an integer count of leaves.

If \(k\le2\), \(k^2\le2k\). If \(k\ge2\), then
\[
S_3=\sum_{i\ne j}x_ix_j(k-x_i-x_j)
\ge(k-2)\sum_{i\ne j}x_ix_j
\ge(k-2)(k^2-k)
\ge k(k-2).
\]
The second bound uses \(\sum_i x_i^2\le k\), and the last uses \(k^2-k\ge k\) for \(k\ge2\). The boundary \(k=2\) is included, with no reversal of a sign when multiplying by \(k-2\).

Source positivity and ST13 give the two independent payments
\[
D=\sum_iF_i^2\ge c^2\sum_i r_i^2=c^2k,\qquad
\sum_i a_i^2r_i^2\le\left(\sum_i a_ir_i\right)^2\le c^2.
\]
These are exactly the hypotheses needed later. In particular \(k^2\) is not assumed bounded and is not discarded as a harmless dimension factor. Its contribution is controlled by the initial diagonal and distinct-label budgets. Signed sources would invalidate these payments and are outside the theorem.

## 7. ST21–ST24: all-field source differentiation and squared sums

For three distinct leaf labels,
\[
\partial_i\partial_j\partial_k\log Z=p_ip_jp_kK_3.
\]
Applying \(D_X\) differentiates either \(K_3\), through all source legs represented in \(C\), or one of the three leaf coefficients. This gives exactly ST21:
\[
U_{ijk}=Cp_ip_jp_kK_4+
K_3(a_ip_i'p_jp_k+a_jp_j'p_ip_k+a_kp_k'p_ip_j).
\]
There is no derivative of \(\sum_\ell g_\ell\) in this mixed expression, since its terms depend on only one leaf field.

ST11–ST12 imply
\[
|U_{ijk}|\le[2c+4(a_i+a_j+a_k)]r_ir_jr_k.
\]
After squaring, \((b+d)^2\le2b^2+2d^2\) supplies \(8c^2+32(a_i+a_j+a_k)^2\), and the three-term square bound supplies \(8c^2+96(a_i^2+a_j^2+a_k^2)\). Each of the three source-index sums is equal after relabelling. Moreover
\[
\sum_{i,j,k\ {\rm distinct}}a_i^2x_ix_jx_k
\le k^2\sum_i a_i^2x_i\le c^2k^2.
\]
Thus the coefficient is \(96\cdot3=288\), proving ST22:
\[
\sum_{\rm distinct}U_{ijk}^2\le8c^2S_3+288c^2k^2.
\]

For \(i\ne j\), the preliminary leaf derivative is
\[
\partial_i^2\partial_j\log Z=p_i'p_jK_2+p_i^2p_jK_3.
\]
Applying the source derivative yields three groups:
\[
C(p_i'p_jK_3+p_i^2p_jK_4),
\]
\[
a_i(p_i''p_jK_2+2p_ip_i'p_jK_3),
\]
\[
a_j(p_i'p_j'K_2+p_i^2p_j'K_3).
\]
These are ST23. The center and all other source leaves occur through \(C\); the repeated source leaf \(i\) and unique source leaf \(j\) each have their separate coefficient-derivative terms. The factor two in the repeated-leg term comes from differentiating \(p_i^2\). No source leg has been omitted.

The six terms in these three groups have bounds, after extracting \(r_ir_j\):

| Group | Bounds from its two terms | Total |
|---|---:|---:|
| \(C\) | \(4c,\ 2c\), using \(r_i^2\le r_i\) | \(6c\) |
| \(a_i\) | \(8a_i,\ 8a_i\) | \(16a_i\) |
| \(a_j\) | \(4a_j,\ 4a_j\) | \(8a_j\) |

Therefore \(|U_{iij}|\le(6c+16a_i+8a_j)r_ir_j\). Squaring three terms and including three placements of the unique index gives the factor nine in ST24:
\[
3\sum_{i\ne j}U_{iij}^2
\le9\sum_{i\ne j}(36c^2+256a_i^2+64a_j^2)x_ix_j.
\]
The \(c^2\) part is at most \(324c^2k^2\). The two source sums have coefficients \(2304\) and \(576\); relabelling \(i,j\) in the latter makes them the same sum. Their total is
\[
2880\sum_i a_i^2x_i(k-x_i)
\le2880k\sum_i a_i^2x_i
\le2880c^2k.
\]
This verifies the last coefficients and both inequalities of ST24.

## 8. ST25 and the constant 1030

The three classes are disjoint and exhaustive. Adding their bounds gives
\[
\mathcal T(h)\le16D+(288+324)c^2k^2+2880c^2k+8c^2S_3.
\]
Using ST19 yields coefficients \(2\cdot612+2880=4104\) for \(c^2k\) and \(612+8=620\) for \(c^2S_3\). Using ST20 then yields
\[
\mathcal T(h)\le4120D+620c^2S_3.
\]
Since \(4120=4\cdot1030\) and \(620\le4\cdot1030\),
\[
\mathcal T(h)\le1030(4D+4c^2S_3)\le1030\mathcal T(0).
\]
The final inequality uses the nonnegative two-equal part of ST18. It is legitimate not to spend that additional initial contribution. The constant is loose but correct, uniformly in dimension, fields, couplings and nonnegative source coefficients. No claim that it is optimal has been made.

This closes the budget itself, through an explicit pointwise inequality. It does not reason backwards from a response lower bound, assume PF18 or PM22, or infer fourth-derivative bounds by differentiating a covariance inequality.

## 9. Degeneracies and the adapted algebraic-rate subfamily

The proof never divides by \(c\), \(k\), a coupling parameter, \(q\), or the initial tensor. Zero couplings and source coefficients therefore pass directly through the argument. The only logarithmic derivative divides by \(p_i\) on the explicitly separate case \(J_i>0\); the zero-coupling case was proved directly.

For \(n=0\), the observed tensor is an empty sum and both sides are zero, even if \(X=w_0S\) is nonzero. For \(n=1\), both mixed classes are empty; for \(n=2\), the distinct class is empty. If \(\mathcal T(0)=0\), the same nonnegative inequalities force \(\mathcal T(h)=0\), without a ratio argument. For \(q=0\), all weighted observed spins vanish and both normalized budgets vanish whenever \(V>0\). At \(u=0\), the observation is independent noise, so the normalized posterior budget equals \(J_{3,I}\). If all source coefficients vanish, the unnormalized statement is valid and the normalized statement is correctly withheld by the condition \(V>0\).

For the displayed algebraic-rate subfamily, \(n\ge1\), \(w_0=0\), and \(a_i=a>0\). The center source covariance is \(F_0=a\sum_i r_i\), and
\[
F_i=a\left(1+r_i\sum_{j\ne i}r_j\right)\ge a.
\]
Thus \(\lambda=\max_xF_x\) is positive and finite. The prescription \(q_x=w_x/\lambda\) gives \(q_0=0\) and the common leaf rate \(q=a/\lambda\). It gives source adaptation \(q_xF_x\le w_x\) at the center as well as at every leaf.

The observed-leaf covariance matrix has diagonal one and off-diagonal entries \(r_ir_j\). The row sum of \(qG_I\) at leaf \(i\) is exactly \(F_i/\lambda\le1\). It is a positive semidefinite, entrywise nonnegative symmetric matrix, hence its operator norm is at most one. Adding the zero-rate center adds a zero row and column and changes neither this norm nor the tensor. The source has positive variance because \(a>0\), \(n\ge1\), and the finite zero-field model has positive probability on every spin configuration.

The role of the center is therefore consistent throughout: it may be part of the source and have an arbitrary external field in ST4, but cannot be an additional positive-rate observed coordinate in ST6. The algebraic-rate subfamily obeys that restriction exactly. It is a finite-star family with a uniform leaf source, not the original three-dimensional lattice Gaussian source.

## 10. Sources, reading boundaries and independence

The proof of ST4–ST6 is self-contained. Every analytic input used for it is derived from the finite star partition function, binary-spin identities, elementary differentiation, and scalar inequalities in ST7–ST25. The source references provide notation and distinguish the still-open original targets; their unpaid criteria are not premises.

I freshly read the following context ranges and verified their byte identities:

| Source | Fresh reading in this task | Bytes / LF | SHA256 |
|---|---|---:|---|
| Own posterior-fourth-budget.md | LF 1–75 and 125–224, including PF12–PF13 normalization and PF18 scope | 16351 / 251 | faeb3f00d8b2aead4a1ed4ec728edf70f35e81b3c51af4d7d565d121230f954c |
| Frozen batch25-posterior-martingale-budget.md | LF 360–421, including PM21–PM24 and the moving-source distinction | 44596 / 857 | bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e |

PF had previously been read completely during the batch25 background task; PM had previously been read completely during its independent review. Those are historical complete reads, not fresh complete rereads in batch26. The companion source ledger records their Git blob identities, the current limited ranges, and this distinction. No new remote pin authentication was performed.

PF12–PF13 confirms the \(1/(6V)\) normalization and the actual-output expectation used in ST6. PF18 concerns the original full Gaussian lattice source and finite observation windows on \(\mathbb Z^3\). PM22 concerns the terminal- and window-dependent moving-source cumulative budget in that original setting. A complete budget on the present finite family does not establish either original criterion.

I did not freshly read primary papers, peer bodies or reviews, CV, FD, UC, PT, PE, their ancestors, a batch24 scale manuscript, or any unequal-rate exploration for this task. No primary or peer theorem is added as an unverified mathematical premise. This is not a repository-wide or literature-wide priority audit. All research units have equal standing as mathematical sources.

The reviewer had no batch26 authorship. Root's checks are explicitly counted as author work. A read-only local cross-check by star26_collision_audit was commissioned specifically for source legs, collision multiplicities and the constant; its final outcome and actual read scope are recorded in the source ledger. It is a bounded cross-check under this complete review, not an additional full-review vote.

## 11. Final disposition and execution record

**Required amendments: none.** ST4 and ST6 are accepted as complete positive-time fourth-square budgets for the precise finite star family. All common-rate, source-positivity, center-observation and finite-coupling restrictions remain in force. The result includes every observed-leaf collision class and pays the growing leaf sum with existing initial entries. It does not assert an entrywise fourth-tensor comparison or entrywise positivity of a source Gram matrix.

General graphs, positive-rate observation of the center, unequal leaf rates, signed sources, the original Gaussian-source PF18, PM22, and the original non-Gaussian conformal full scaling-limit target remain OPEN. There is no critical-scale limit passage or replacement of the original lattice law in this manuscript.

The root AGENTS.md was fully read earlier and its unchanged identity was verified again here; AGENTS2.md was not read. Mathematical programs, enumeration, simulations, quadrature, symbolic calculations, and legacy checker runs: zero. Python was invoked only through uv for source parsing and byte/LF/hash identities. These metadata operations are not evidence for the mathematical inequalities.

Only the authorized batch26 review and source-ledger scratch files were written. The author manuscript, frozen batch25 artifacts, repository, peers, and remote state were left unchanged. The ledger binds the finalized review hash; this review does not contain a ledger hash, and the ledger does not hash itself.
