# Review of query morphology and retained cost

Research date: 2026-10-08. **The complete actual-file review passes.** The reviewer read [query-morphology-cost.md](query-morphology-cost.md), equations (QM1)–(QM12), in full. The fixed collar and exact capped staircase were checked against [fourth-monotone-response.md](../work/fourth-monotone-response.md). The retained-loss conversion was checked against the accepted plaquette floor and refunded observer. No mathematical correction was required.

## Review provenance

Before this complete-file review, the reviewer checked the single-edge binomial calculation, the lower homogeneous coefficient, the tangent-parameter conversion, and the final minimization in a preliminary message exchange. That earlier check took the proposed coordinate-array tradeoff as a premise. The present review separately reconstructs the complete geometric argument from the actual written file and checks its interaction with every later step. It is a distinct full-file verification, not a claim of independent discovery of the source manuscript.

## Crossing and coordinate array

The sampled source-1 mark lies inside the fixed \(RP\), and the sampled source-2 mark lies outside it. The complete record's active graph joins them using queried edges. A lattice edge crossing the physical boundary has a path endpoint at sup-norm distance at most one from that boundary, supplying the required \(z\in Z_R\).

Both source marks lie outside the radius-\(r\) cube about \(z\), since their boundary distance is at least \(10\eta R\), while \(r\le\eta R\) and the center is within one of the boundary. The initial path segment ending at its first sup-norm displacement \(r\) stays in that cube. At least one signed coordinate reaches \(r\), so the segment crosses each of its \(r\) unit coordinate intervals. Every crossing edge belongs to the corresponding array (QM3), even if the path backtracks.

Each array has exactly \((2r+1)^2\) edges. Distinct coordinate intervals give disjoint edge sets. All endpoints and all transverse connecting plaquettes remain inside the fixed cube, whose incident edges belong to the original \(W_R\). No enlarged collar is used.

If \(j\) arrays are full, they contribute at least \(j(2r+1)^2\) queried edges. Each other array contains both statuses. Connectivity of its transverse square grid gives neighboring queried and unqueried parallel edges; the latter shares a plaquette with the former. The retained edges obtained from different arrays are distinct. Hence \(B\ge r-j\), proving (QM4) and the alternative (QM5). Queried zero residues remain in \(F\) throughout; no filled collision component replaces it.

## Retained-loss conversion

The accepted pointwise plaquette bound \(\mathcal M_W^{\mathrm{ret}}\ge c_\square B_W^\square\) and the nonnegativity of retained loss give (QM6), including the positive part when the array lower expression is negative. The observer is an upper bound on that actual retained loss, in the direction written. Applying Jensen to the convex positive-part function gives (QM7). At fixed finite window all these quantities are bounded, so their actual-law expectations need no record-size moment.

## Single-edge coefficient and staircase

For one edge tangent, the finite even-subgraph polynomial is \(A+tB\). Squaring it gives degree probabilities proportional to \(A^2,2tAB,t^2B^2\), exactly a binomial law with two trials and parameter \(p=tB/(A+tB)\). This verifies both the normalizer ratio and (QM8). The parameter tends to \(p_c=v_c/2\) through the local spin-mean identity; no infinite vacuum-flow distribution is needed.

The homogeneous and single-edge perturbations have the same coupling at the displayed edge. Every other homogeneous coupling is no larger. GKS therefore compares the endpoint correlations, and multiplication by their common positive factor gives \(v_{\mathrm{hom}}\le\nu_{\mathrm{one}}\). The exact difference is
\[
v_c-\nu_{\mathrm{one}}(u)
=\frac{v_c(1-p_c)(1-e^{-u})}{1-p_c+p_ce^{-u}}.
\]
Its denominator is at most one, and \(1-e^{-u}\ge u/e\) for \(u\in[0,1]\). Averaging over \([0,\tau]\) gives precisely the coefficient \(v_c(1-p_c)/(2e)\) in (QM9). The lower linear estimate is compatible with the separately proved upper square-root estimate.

The source staircase really imposes \(n_R\le\lfloor R\rfloor\); consequently \(s_R\ge\beta_c/(2R)\). Along tangent cooling, \(s(u)=\beta_c-\operatorname{arctanh}(t_ce^{-u})\) has derivative \(a(u)\le a_c\). Thus \(s_R\le a_c\tau_R\), proving (QM10) with the stated direction. The proof does not replace or accelerate the existing staircase.

## Whole correction and scope

For \(Q=(2r+1)^2\), the function
\[
c_\square[r-N/Q]_++\epsilon N
\]
is linear on \([0,rQ]\) and on \([rQ,\infty)\). Its minimum is \(r\min\{c_\square,\epsilon Q\}\), attained at one of the two breakpoint values \(N=0,rQ\). This proves (QM11) without any assumption on the actual count beyond nonnegativity.

For large \(R\), the original \(\tau_R\) is at most one, \(r\ge\eta R/2\), and (QM9)–(QM10) give \(\epsilon_c(\tau_R)Q\ge c_1R\). This eventually exceeds the fixed \(c_\square\), so (QM12) follows pointwise with its displayed constant. Taking the unchanged original-law expectation preserves it.

The manuscript correctly limits the conclusion to a linear floor for the stated nonnegative correction after the homogeneous refund. It does not compare this correction with the positive entropy term \(S(\tau_R)\), and it does not bound the full signed entropy compensation before that lower comparison. In particular, no eventual sign of the refunded bracket or obstruction to the full compensated method follows. The actual retained-loss term and its observer are correctly distinguished.

The original source profiles, their normalization, the response window, and the staircase remain unchanged. No numerical experiment, source-file edit, navigation edit, canonical edit, or commit was used in this review.
