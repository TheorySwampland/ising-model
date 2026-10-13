# Batch141: complete-port cost and induced susceptibility

**Unit Ising 3.3.2. Original target remains OPEN.**
**Complete independent DPC review and separate independent conditional ISC review: PASS, zero required mathematical changes. Root actually read and accepted their complete reports at07:46:58 and08:20:26 UTC, respectively.** Canonical edits update status, source/read history and reception pointers only; the frozen mathematical statements and proofs are unchanged. The ISC review is not a second DPC vote.

## Result

This batch concerns DPB133's complete two-point amplitude, including correlations inside one original complement component. For any finite hole S in Z^3, retain its true induced complement D, the full Gaussian w_R, critical C_R, the original subcritical beta and chi=sum g_beta. Write F_0^beta=sum_z g_beta(z)w_R(z). For every choice of distinct genuine cut edges and every legal nonnegative weakening q_i, keep exactly
\[
 P_S=\sum_{i,j}q_iq_jG_S(p_i,p_j)F_D(a_i)F_D(a_j),\quad
 L_S=\sum_{i,j}q_iq_jG_S(p_i,p_j)G_D(a_i,a_j),\quad
 b_S=\frac{P_S}{C_R(1+2L_S)}.
\]
The new pointwise bound is
\[
 \boxed{\quad b_S\le
 \min\left\{\frac{V_\beta(w_R)}{2C_R},
             \frac{3\chi(F_0^\beta)^2}{C_R}\right\}.\quad}
\]
The first entry is the previously paid DPB19 estimate. The new second entry is uniform over every finite hole, edge selection and weakening. It uses the complete cost with its actual index diagonals; an exact response or a sharper alternative denominator is outside this ceiling.

## Proof and effect on the route

At each internal vertex, at most six distinct genuine cut edges occur. Thus the symmetric nonnegative matrix K_ij=G_S(p_i,p_j) has every row sum at most6chi. Applying 2v_i v_j<=v_i^2+v_j^2 to v_i=q_iF_D(a_i) gives
\[
 P_S\le6\chi\sum_iq_i^2F_D(a_i)^2
     \le6\chi(F_0^\beta)^2\sum_iq_i^2 .
\]
The last step uses GKS and OC25's same-beta Gaussian maximum. Meanwhile L_S>=sum_iq_i^2 because all its entries are nonnegative and the true index diagonal is one. Division by C_R(1+2L_S) gives the bound without any port-count factor. Repeated physical endpoints and zero transmissions are included.

The same proof can retain the actual correlation row bound printed in DPC2. Its significance is that the response amplitude needs sufficient internal correlation on the induced S, as well as exterior source potential. Merely adding cut edges does not give a free increasing factor in this completed-cost formulation.

If chi(F_0^beta)^2=o(C_R) along a specified family, b_S tends to zero uniformly over its finite holes and selections. The theorem does not assert that condition at the original bounded-s critical window. It provides no upper bound on the true total deletion or exterior response.


## Induced susceptibility and the critical source scale

The separate companion retains the actual induced susceptibility
\[
 \kappa_S=\max_{p\in S}\sum_{u\in S}G_S(p,u)
\]
in DPC2's row bound, yielding b_S<=3kappa_S(F_0^beta)^2/C_R. The already paid critical comparisons C_R>=W_(2,R)L_R, F_0^beta<=L_R and lambda_R<=K_lambda R^2, together with explicit Gaussian sums W_R<=c_G R^3 and W_(2,R)>=e^(-3)R^3, give
\[
 \frac{(F_0^\beta)^2}{C_R}\le\frac{K_\lambda c_Ge^6}{R},
 \qquad
 \boxed{b_S\le\min\{1/2,A_*\kappa_S/R\}},
 \quad c_G=(1+\sqrt{2\pi})^3,\quad A_*=3K_\lambda c_Ge^6.
\]
Thus a constant-order amplitude requires induced susceptibility of order R. This is a statement about the actual free graph on S, not an ambient chi or the susceptibility of a selected backbone.

If the full induced S is a path or disjoint union of paths, its exact tree correlation q^(graph distance), q=tanh beta, gives kappa_S<=(1+q_c)/(1-q_c), q_c=tanh beta_c<1. Hence b_S=O(1/R) uniformly in path length, position and subcritical beta. An arbitrary backbone selected inside a larger current component does not meet this hypothesis.

For the unchanged original Q and its complete-cut b, the same pointwise ceiling yields
\[
 Q(b_S\le t)\ge Q(\kappa_S\le tR/A_*),\qquad t\ge0.
\]
This pays an event inclusion, not the probability of the susceptibility event. All nu masses retain D_chi. Moreover b_S tending to zero by itself does not defeat a growing-field argument; the joint magnetic budgets remain necessary.

The [complete susceptibility companion](../work/internal-susceptibility-and-complete-port-amplitude.md) supplies ISC1--6 and every displayed step.

## Scope, sources and what remains

The [complete proof](../work/complete-port-diagonal-cost-ceiling.md) gives DPC1--6. Its separate susceptibility companion uses DPC's retained-row premise and the previously paid GT5/FCM8 critical source bounds. The [review and actual reception](../work/review-complete-port-diagonal-cost-ceiling.md) and [source index](../input/batch141-source-index.json) preserve exact roles and actual reading depths. The author-complete raw formation was checkpointed atc616e8203969c935b7207fc9cd41ae7f2b74d13d; it was not adopted at that checkpoint.

This proof uses the already paid DPB definitions, diagonal completion and old variance ceiling, plus OC25's Gaussian potential maximum. It does not rederive or claim novelty for the DPB complete covariance/loop theorem, original-Q occupation moments, capacity windows, or single-centre response identities. Bounded keyword/introduction comparisons with older work are navigation only, not an exhaustive priority survey. The complete original Gaussian, same temperature and critical normalization are retained.

The original-Q lower tail of b_S and a compatible magnetic schedule remain unpaid. A sufficient-certificate ceiling does not refute the model or imply that another response formulation fails. Positive Binder amplitude, fixed pure-power normalization, unique non-Gaussian full-real-mesh field limit and full OS/Mobius hierarchy remain OPEN. The paid conditional field-law-to-Schwartz-moment transfer is unchanged. Other13 units remain equal and read-only; no mathematical program, numerical work, simulation, enumeration, CAS or formal checker was used.
