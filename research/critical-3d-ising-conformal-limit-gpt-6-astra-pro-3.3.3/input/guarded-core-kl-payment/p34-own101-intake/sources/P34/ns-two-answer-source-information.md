# P34: a whole original-history two-answer source information budget

Ising 3.3.1, 2026-10-09 UTC. Complete author-stage manuscript by native and root, requiring its own independent nonauthor review. Native proves TB1–9 as a concrete original-source corollary of the already existing TP convex tangent potential; root composes that payment with the already published HC/CR nonnegative residual in TB10–12. Neither author claims a new underlying entropy theorem or a bound on the entire original information cost. The earlier 106-LF calculation is preserved, with two explicit small-deficit limit qualifications below; frozen P33 HC/SA and their review are unchanged.

## Actual law and selected answers

Use the unchanged original NS P and the proper first-shift finite measure N1 on its pre-separation/ordinary stop T. All full-Gaussian four marks stay fixed. Let R_k=r_k/G0(x,y) be the proper density, with E_P R_T=c and initial xi=R0>=1. At a queried prefix, write e=uv, D=H-e, S=S1. For a feasible first answer eta in {0,1}, put

\[
 S_\eta=S\triangle\eta\partial e,\qquad
 U_\eta=S_\eta\triangle xy,
 \qquad z_\eta=\frac{g_D(U_\eta)}{G_0(x,y)g_D(S_\eta)}.
 \tag{TB1}
\]

At an answered query before T, xy remains connected in D and the shifted branches have the same feasibility support. A forced nonseparating bridge has zero information and can be omitted. For a nonbridge both first answers are feasible. The second parity answer does not alter D or S_eta, so it does not change z_eta and its common conditional kernel adds no entropy.

Fix a deterministic epsilon in (0,1] after constructing the fixed-R law. Select a query only if

\[
 g_D(S_\eta)\ge\varepsilon
 \quad\hbox{for every feasible first answer }\eta.
 \tag{TB2}
\]

This tests both actual prospective source normalizers on the same deleted graph before the answer. It does not condition on which answer occurs. GKS applied to S_eta and U_eta gives

\[
 g_D(S_\eta)g_D(U_\eta)\le G_D(x,y).
\]

Consequently on the selected query

\[
 z_\eta\le\frac{G_D(x,y)}{G_0(x,y)g_D(S_\eta)^2}
 \le\varepsilon^{-2}=:M.
 \tag{TB3}
\]

Here only ordinary edge-deletion monotonicity was used, not a covariance-retention guard. The actual pre-density R_k is the original conditional mean of its two post-densities; hence R_k<=M as well.

## Exact use of the already paid TP potential

Let f(z)=z log z, with f(0)=0, and define the same tangent extension as TP, now at M>=1:

\[
 \phi_M(z)=
 \begin{cases}z\log z,&0\le z\le M,\\
 (1+\log M)z-M,&z\ge M.
 \end{cases}
 \tag{TB4}
\]

Phi is convex, is bounded below by -1/e, and has linear growth. It is **not** pointwise nonnegative on (0,1). Its conditional martingale drift is nonnegative. Since xi>=1, phi_M(xi)>=0; that is the specific initial nonnegativity used below.

For every queried prefix set

\[
 j_k=E_P[\phi_M(R_{k+1})\mid\mathcal F_k]-\phi_M(R_k)\ge0.
 \tag{TB5}
\]

The proper stopped density family is uniformly integrable. Linear growth and the bounded negative part make phi_M(R_{n wedge T}) uniformly integrable as well, so finite telescoping and the actual terminal limit give, for any initial-mark event A,

\[
 E_P\mathbf1_A\sum_{k<T}j_k
 =E_P\mathbf1_A[\phi_M(R_T)-\phi_M(\xi)]
 \le (1+\log M)\Gamma(A).
 \tag{TB6}
\]

The final inequality uses phi_M(z)<=(1+log M)z and proper terminal mass E_P[1_A R_T]=Gamma(A). It does not use E_P T or E_N1 T. The identity is a linearly growing potential identity, not subtraction of infinite entropy terms.

On a selected query, all post-densities and their mean are at most M by TB3. Thus phi_M=f at every value in that query's actual two-answer law. The exact local source-ratio entropy identity then reads

\[
 R_kd_{\rm Ber}(\widehat p_k\Vert p_k)=j_k.
 \tag{TB7}
\]

Since unselected j_k are also nonnegative, TB6 yields the genuine selected cumulative bound

\[
 \boxed{
 E_P\mathbf1_A\sum_{k<T}R_k\mathbf1_{\mathrm{TB2}}
       d_{\rm Ber}(\widehat p_k\Vert p_k)
 \le\Gamma(A)\bigl(1+2\log(1/\varepsilon)\bigr).}
 \tag{TB8}
\]

This applies on the **whole original pre-separation stop T**, not only a CR phase. Restricting it to a common earlier observation preserves the bound. At fixed epsilon it is O(1). For a sequence explicitly satisfying delta_R>0 and delta_R->0, hence J_R=log(1/delta_R)->infinity, take epsilon_R=exp(-sqrt(J_R)). The exact bound is Gamma(A)[1+2sqrt(J_R)], which is O(sqrt(J_R))=o(J_R) because Gamma(A)<=3. Merely assuming positive deficits without their vanishing would not justify this little-o assertion. This is not an assumption that TB2 holds often, and it gives no estimate of the complementary cost.

## A current-graph sufficient certificate and the precise limitation

Suppose D contains a finite edge set tau with boundary S, length at most L, and an actual u-to-v path gamma with length at most d. Then tau has boundary S, while tau symmetric-difference gamma has boundary S triangle uv and at most L+d edges. Repeated edge GKS on D gives both source correlations at least t^(L+d). Thus TB2 holds with epsilon=t^(L+d). With a deterministic bound L+d<=B_R, TB8 pays the entire selected cost by

\[
 \Gamma(A)[1+2B_R\log(1/t)].
 \tag{TB9}
\]

Along an explicitly assumed delta_R->0 sequence, so J_R->infinity, taking a deterministic nonnegative B_R=o(J_R) gives an o(J_R) budget. Both the constant one and the B_R term are then negligible relative to J_R. Both the source certificate and the alternate path must use edges remaining in D after this query's deletion. A short path on the original lattice, a certificate in H using the queried edge without a replacement, or a lower bound for only one post-source is insufficient.

In particular a large pre-source correlation alone does not bound the rare post-answer likelihood: the other feasible source normalizer may be tiny. In that case f differs from phi_M on a possible post-value and the unbounded overshoot term returns. The existing TP/GI marked bound proves finiteness of that term in the guarded phase, but not a sublogarithmic rate. This is the exact missing legal step in extending TB8 to a one-answer or pre-source-only test.

## Combination with the unchanged CR and HC residual

This section alone invokes exactly the original CR/IP-H family and its existing H envelope. Fix 0<theta<1, 0<rho<1 and 0<=alpha<1-theta/2. Assume explicitly delta_R->0 along that same family, and let J_R=log(1/delta_R), Lambda_R=delta_R^(-theta), and nu_R be the original CR crossing/guard observation. Define the original initial mark region and the actual predictable query test by
\[
 \begin{split}
 B_R&=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\},\\
 \mathcal G_{R,k}
 &=\{g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)
                   \ge e^{-\sqrt{J_R}}
          \text{ for every feasible first answer }\eta\}.
 \end{split}                                                        \tag{TB10}
\]
The second condition is the same two-answer test TB2, with no change to the original policy or kernels. It is evaluated before either answer. It does not select an answer or condition the generating law on the future.

For an initial mark event A, HC29 gives the old source-routed core plus jointly long-and-extreme residual on A intersect B_R-complement a lower bound theta n_A J_R-O(1)-o(1). Here n_A is the original crossing mass already retained by CR for A. Its source matrix, cutoff and target/history dependence remain. On the subset of queries passing the test G_R,k, those two nonnegative allocations together are bounded by their actual KL. The entire selected cost before nu_R is at most the corresponding TB8 cost before the **whole** original T, since nu_R<=T. Thus their total removal costs at most Gamma(A)[1+2sqrt(J_R)].

Define C_hard by the original nonnegative core/tail query sums with both additional masks, initial B_R-complement and predictable G_R,k-complement. Then
\[
 \boxed{\quad
 C_{\rm hard}(A)
 \ge \theta n_AJ_R-\Gamma(A)[1+2\sqrt{J_R}]-O(1)-o(1)
       =\theta n_AJ_R-o(J_R).
 \quad}                                                            \tag{TB11}
\]
The final equality denotes a possible sublinear loss in this lower bound, not an exact identity for C_hard. The original n_A is not renamed as a captured mass on the new masks. If the chosen initial A retains positive crossing mass, a leading logarithmic requirement therefore persists. No newly selected success event or source-law normalization is used. The payments can overlap: first restrict the original allocation to B_R-complement, then remove its G_R,k portion bounded above by TB8. No independence or disjointness premise is added.

At every nonzero-cost query remaining in C_hard the following necessary conditions hold:
\[
 \begin{gathered}
 G_0(x,y)<\delta_R^{\alpha+\theta/2},\qquad
 g_{H_k}(S_{1,k}\triangle xy)<\delta_R^\alpha,\\
 \text{there exists a feasible }\eta\in\{0,1\}\text{ such that}\quad
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)<e^{-\sqrt{J_R}}.
 \end{gathered}                                                       \tag{TB12}
\]
The first two are exactly HC23/29 on the same pre-query graph; the third is the logical complement of TB10's two-answer test. The third statement does **not** say that the bad answer is the answer actually exposed, nor does it give its probability or information contribution. The pre-query shifted source and the possible post-query original source are distinct objects on H_k and H_k-e_k. They cannot be replaced by a single source or a single graph.

HC also excludes its stated log-size current-graph shifted-source boundary certificates there. TB9 excludes only a sufficiently short two-post-source certificate as specified, not every short pre-source path. These deterministic tests identify the remaining required mean; they neither bound its occupation nor prove it small. A uniform upper bound on C_hard sufficient to contradict TB11 is still missing. All original O1–O5 and the separate fixed-L original-plane fine-count entropy rate remain open.

## Fixed-scale passage, exact source identity and review boundary

The local inequalities pass at fixed physical source, finite deleted prefix and finite certificate through the already adopted KS construction. TB6 is applied to the actual critical proper density; no mean lifetime is required. At each fixed real R the original full Gaussian is retained, with the established order of fixed source truncation, outer critical free volume, and cutoff removal at that R. The actual nonnegative query drift sum is evaluated under the limiting proper law. Uniform integrability is used only for the linearly growing potential, not to assert entropy continuity under the volume limit or finiteness of the uncensored full entropy. The exact fixed-epsilon payment TB8 is valid without H, delta collapse, a covariance guard or an original first-likelihood cap. These assumptions occur only in the explicitly identified rate/composition applications.

The unchanged own sources are:

- IH, blob 20a46f1520944cf769ff1b7f05be05c2660df841: proper original stopped finite source measure, its UI density and actual Bernoulli information identity.
- [KS](../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md), blob 4a6364627a0be2342d4c55373f211c8c0470926e: fixed-source critical passage on the actual original record.
- [TP](../../../review/source-preparation/sources/ns-rare-answer-tail-information.md), blob 78ffedfca7b07a3f1cd54fd532e886618cd248ae: the convex tangent potential and its proper-UI payment. Its whole P32 proof and independent review remain at their original scope. TB1–9 explicitly reconstruct the particular source criterion and extend the potential application to the whole T without borrowing a CR guard.
- CR, blob 1d0474096ce27079b33dad2f3cb36385c39ef168, and HC, blob 51892ecb052aeeb4425f578de005673434b52054: only the original same-family observation, exact nonnegative core/tail allocation and HC29 complement for TB10–12. The initial mass n_A and all original normalization conventions are preserved.

All these inputs are the published bytes at P33 receipt 2b2f02e2ebb0c7ef913926a6fa0612bdb2e4d53d. Generic finite GKS and edge monotonicity are the same adopted Ising inputs; the proof does not invoke an uninspected source-conditioned theorem, current-policy transfer or fresh primary result. Native authored/read the complete TP v2 previously and freshly located its potential discussion for the calculation; root previously authored/read the complete TP/HC/CR interfaces and read the entire 106-LF calculation. Their actual historical versus fresh source scopes are not relabelled as new independent or whole-primary audits.

Native is the author of the whole-T two-answer payment and its current-deleted-graph certificate. Root is an author of its explicit HC/CR residual composition and the complete P34 assembly. A nonauthor reviewer identified that the two little-o applications in the earlier memo must explicitly state delta_R->0 (equivalently J_R->infinity); this scope clarification is retained above, with the generally valid exact bounds. The reviewer supplied no new estimate or proof repair. No other mathematical content of TB1–9 changed. A complete independent review of this entire manuscript, including the new composition, is required before adoption; a review of the earlier memo alone does not suffice.

No mathematical program, simulation or enumeration was used. This is a specific cumulative original-law payment by the already credited TP mechanism, not a new general entropy theorem. The original whole source-information cost and its remaining hard complement are not paid.

