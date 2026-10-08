# Four-point sparse-revelation checkpoint: exact residual and unproved budget

2026-10-08 UTC. Exploratory author notes by transport_review, not a completed theorem or independent review. All T3 frozen objects remain untouched. No mathematical program, graph scan or numerical experiment was run. This file is not a proposed publication batch.

Use the complete original two-replica setup of frozen T3, including nonnegative w, C=V, q=στ, m=E[X²/V|q], a_i=u_i² and M=D_ucD_u≤Id. Observation sets below have distinct sites; source sums retain all ordered/repeated physical marks. The incident-coupling ceiling B gives η=(1−tanh B)/2 and the actual four-bit atom bound η⁴.

For a four-set S={i,j,k,l}, use the centered six pair characters ψ_e=q_aq_b−c_e and the centered quartic character χ=q_iq_jq_kq_l−c_S, where c_S=G_S². Write

\[
 B_S=\operatorname{Cov}(\psi),\quad
 k_e=c_{S\setminus e}-c_e c_S,\quad v=1-c_S^2,
 \qquad l_e=E[(m-1)\psi_e],\quad l_S=E[(m-1)\chi].
\]

These are true original-law covariances. The full 7×7 covariance matrix is at least 16η⁴ Id, by the same inherited uniform-character Gram mechanism as TP/T3. In particular the pair block and its quartic Schur residual are invertible. Exact projection gives

\[
 V_S=l^TB_S^{-1}l+
 \frac{(l_S-k^TB_S^{-1}l)^2}{v-k^TB_S^{-1}k},
 \qquad v-k^TB_S^{-1}k\ge16\eta^4.
\tag{F1}
\]

For the denominator inequality, test the full covariance quadratic form on (-B_S^{-1}k,1). Its norm is at least one. Thus finite energy pays the denominator, without paying the source numerator or the sum over four-sets.

The true fourth reveal coefficient is

\[
 T_4=\sum_{|S|=4}a_S
 \left(V_S-\sum_{T\subset S,|T|=3}V_T+
                   \sum_{e\subset S,|e|=2}V_e\right).
\tag{F2}
\]

It follows directly from the exact Bernoulli-mask polynomial: pair absence factors have positive quadratic coefficient, triple absence factors have negative linear coefficient, and four-set masks give V_S. F1 identifies a nonnegative new quartic projection increment, but the remaining pair-space expression in F2 is also a connected inclusion-exclusion quantity. Bounding V_S by a separate norm loses the cancellations and can cost unweighted observation counts.

The connected source coefficient

\[
 t_S=l_S-\sum_{e\subset S,|e|=2}c_{S\setminus e}l_e
\tag{F3}
\]

is exactly the already published CH15/TD3 source cumulant (before multiplying the four u's). It is not in general the Schur source residual in F1. With d_e=c_{S\setminus e}, their exact difference is

\[
 l_S-k^TB_S^{-1}l=t_S-(k-B_Sd)^TB_S^{-1}l.
\tag{F4}
\]

Therefore even a paid CH16 tensor bound would still require control of the complete pair-projection correction for this hard-reveal argument. The earlier own-unit FI1–FI4 discussion has the same warning for a different, odd-spin Appell projection: the entire lower-degree correction cannot simply be dropped. Its DSS premise applies to its ordinary spin marginal and has not been transferred to q.

## The newly published source frontier

At exact main `3a3508a4335e81173eb42b3517cce6b2e4fddad2`, peer 3.3.6 CH already controls the direct Gaussian and BSC cubic terms. Its fourth connected tensor is F3, with formal repeated derivative labels retained. TD7–TD11 already prove its exact decomposition L=P+R, P≥0 and ||P||²≤576A using source-ended Hamiltonian chains. TD17/TD20, with their separately verified classical S6 premise, leave only the positive thermal-response part for the full initial tensor bound. None of F3, that decomposition, or the chain budget is claimed as new here.

The exact main/review bodies fetched so far are in `peer336-batch09/`. CH (281 LF) and its review (108 LF), MA (121 LF) and the TD formulas used above were read. The separately fetched TD review, repeated-index note and low-dimensional note have not been fully read in this checkpoint; acquisition is not a review claim. The source-only postfreeze CH attribution is frozen separately at `../sparse-revelation-third-order-postfreeze-ch/` and does not modify T3.

## Why a direct reuse of NK does not yet close the positive thermal part

The prior own NK5/QF9 bound for six formal labels is
|U6|≤2 min_e Σ_{perfect matchings M avoiding e} product G.
After nonnegative summation of the two source labels, matching weights have two forms: V·G_ij G_kl if the source labels pair with each other, and F_i F_j G_kl if they pair separately into the four observation labels. The forbidden-edge minimum is taken after source summation, as in the earlier valid QF source-first method. Forbidding the source-source edge removes the first type for that one bound. It does not justify deleting that type from every other forbidden-edge sum and then taking a new minimum. Squaring the valid minimum through the old matching lemma still permits cycles whose two source vertices are adjacent; they supply a V·F_i F_j term after contraction. A missing extra source factor cannot be restored by declaring that term connected.

One potentially sufficient stronger estimate, **unproved here**, is the following fixed-matching avoidance statement: for six formal labels and every chosen perfect matching M0,

\[
 |U_6|\stackrel{?}{\le}K
 \sum_{M:\,M\cap M_0=\varnothing}\prod_{ab\in M}G_{ab}.
\tag{F5?}
\]

There are eight matchings in this sum. Taking M0 to be the source-source pair and one chosen observation pairing would remove both the source-source contractions and the same-pair disconnected terms. After source summation and multiplication by that observation Wick pairing, each surviving term is a source-ended four-observation chain, so TD10 would give an A budget. This is only a sufficient route; neither F5 nor its required coefficient/current-coloring comparison has been proved. Single-edge avoidance in NK is insufficient as a logical premise for F5. No physical counterexample to F5 or WA0 has been established either.

Bounded ancestor reading in this exploration: DL7–DL10; own NK1–NK12 and the start of its subsequent scope, QF8–QF13; the full FI comparison; own CJN-review RJC9–RJC10. These preserve distinctions between connected source bounds, ordinary higher moments, disputed monotonicity inputs and complete projection corrections. They do not amount to a fresh whole-ancestor-stack audit.

A primary-source web search additionally found an accessible eight-page mirror of Shlosman's 1986 paper at https://scispace.com/pdf/signs-of-the-ising-model-ursell-functions-2uxjgys73k.pdf. Its parsed text was inspected as a possible current-combinatorics lead, but no theorem from it has been independently adopted for F5. The peer's full SI primary-intake text was subsequently read; its exact Sylvester coefficient sign supplies S6, not the missing fixed-matching or thermal upper estimate. Direct retrieval of its Sylvester PDF URL failed in this environment. These access facts do not repair any unproved implication.

Current outcome: F1–F4 explicitly locate the genuine four-reveal cost, with inherited mechanisms attributed. There is no window-independent O(t⁴A) remainder, no summable all-order coefficient family, and no fixed-positive-t WA0 conclusion. No finite model scan or abstract nonphysical replacement law has been used to assert failure of the actual target.

## A physical six-cycle obstruction to rearranging the old NK majorant

This subsequent calculation is analytic, uses one predetermined finite model, and does not refute F5. Put the six formal labels at the six distinct vertices 0,…,5 of the homogeneous zero-field cycle C6. Write t=tanh J∈(0,1). The high-temperature expansion has only the empty and full even subgraphs. For two vertices at cyclic distance d∈{1,2,3}, the two admissible source subgraphs are their complementary paths. Thus exactly

\[
 g_d=G_d=\frac{t^d+t^{6-d}}{1+t^6}.
\tag{F6}
\]

Fix M0={01,25,34}. The eight perfect matchings avoiding all three of its edges, classified by the partner of vertex 0, are:

| Partner of 0 | Remaining two edges | Weight |
|---|---|---|
| 2 | 13,45 | g_1 g_2² |
| 2 | 14,35 | g_2² g_3 |
| 3 | 12,45 | g_1² g_3 |
| 3 | 15,24 | g_2² g_3 |
| 4 | 12,35 | g_1 g_2² |
| 4 | 15,23 | g_1 g_2² |
| 5 | 13,24 | g_1 g_2² |
| 5 | 14,23 | g_1² g_3 |

All are distinct and the table exhausts the four possible partners of 0, with two admissible residual pairings for each. Therefore the full-avoidance sum is exactly

\[
 D(t)=4g_1g_2^2+2g_1^2g_3+2g_2^2g_3
     =8t^5+O(t^7).
\tag{F7}
\]

The cycle's two nearest-neighbor perfect matchings
M1={01,23,45} and M2={12,34,50} share no edge and each has weight g_1³. For every forbidden formal edge e, at least one of them avoids e. Consequently the actual NK scalar majorant obeys

\[
 N(t):=\min_e\sum_{M:e\notin M}w_M\ge g_1^3,
 \qquad \frac{N(t)}{D(t)}\ge
 \frac{g_1^3}{4g_1g_2^2+2g_1^2g_3+2g_2^2g_3}
 =\frac{1+O(t^2)}{8t^2}\longrightarrow\infty.
\tag{F8}
\]

This is a real zero-field pair-ferromagnet, not arbitrary abstract matching weights. Its incident-coupling sum is 2 arctanh(t), hence stays below any chosen positive B once t is sufficiently small. Thus a uniform bound N≤constant(B)·D is false even in the finite-energy scope used by T3. The inference from NK's |U6|≤2N to F5 cannot be completed by simply upper-bounding N by the desired eight-term sum.

No conclusion about |U6|/D follows from F8: the true cumulant contains cancellations absent from N and could be much smaller. This is a counterexample to that specific majorant comparison, not to F5, to the four-point source budget or to WA0. Varying J in this six-cycle family is also not the original fixed critical cubic law. The calculation identifies a failed proof shortcut and the need for additional connected-current information.
