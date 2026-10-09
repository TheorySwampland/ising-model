# Stopped original-current bridge-cancellation check

Ising 3.3.2, batch 85. Author: /root/batch85_current_core. Frozen author note, 2026-10-09 UTC. This is a bounded stopped investigation, not a new paid theorem or an independent review. Root requested the original-current investigation and its exact scope; no developing RS manuscript or proof notes were read or supplied to this author.

The source snapshot is main 2b63a3ed6ada2947a7ee7d42574695effad34a52, tree 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d. Every peer path was read-only. The root guide was read; AGENTS2 was not read. No blob, path, tree, commit, ref or Forum write is part of this note.

## 1. Same laws, sources and stop

Use the actual P, four-mark finite measure Gamma, initial density xi, proper first-shift prefix density R_k, FD alive density L_k, and original CR observation nu from CED/FQD. In particular P first draws independent ordered generating and target pairs from the full Gaussian pair prior; its first current has boundary ab and its second current is vacuum. The proper first shift has first-current boundary ab triangle xy and retains the same nominal ab/empty synchronous NS policy. All physical labels, both colors, original Gaussian weights and original denominators remain.

For the calculation below adopt RI's normalized augmentation P^star: conditional on the original marks and physical currents, independently add one current n^sharp with source ab triangle xy. Its original-coordinate marginal is exactly P. Let M_k say that its parities agree with the original first current on every earlier queried edge.

At a common prefix, conditional on M_k and that original prefix, the actual remaining first and extra currents have law
\[
 J_k^{1,\sharp}
 =P_{H_k}^{S_k}\otimes P_{H_k}^{S_k\triangle xy}.
 \tag{SC1}
\]
This conditional product law is RI2. It is not assigned to the extra current conditional on the original prefix alone.

## 2. Preserve the signed bridge cancellation exactly

Let B_k be the event that deleting the next queried edge from the positive support of the total of these two remaining currents separates the physical targets x,y. Write eta and eta^sharp for their next edge parities, and
\[
 b_k^+=J_k^{1,\sharp}(B_k,\eta=0,\eta^\sharp=1),\qquad
 b_k^-=J_k^{1,\sharp}(B_k,\eta=1,\eta^\sharp=0).
 \tag{SC2}
\]
RI's complete distinguishable-copy allocation cancels the surviving-cycle contributions and gives
\[
 q_k-p_k=b_k^+-b_k^-,
 \qquad v_k=|b_k^+-b_k^-|.
 \tag{SC3}
\]
Here p_k,q_k denote the first-bit probabilities, and the common second-color kernel contributes no additional total variation.

Define the auxiliary marked thinning
\[
 h_k=
 \begin{cases}
 \dfrac{b_k^--b_k^+}{b_k^-}\,
 \mathbf1_{\{(\eta,\eta^\sharp)=(1,0)\}},&b_k^->b_k^+,\\[4pt]
 \dfrac{b_k^+-b_k^-}{b_k^+}\,
 \mathbf1_{\{(\eta,\eta^\sharp)=(0,1)\}},&b_k^+>b_k^-,\\[4pt]
 0,&b_k^+=b_k^- .
 \end{cases}
 \tag{SC4}
\]
Its coefficients are predictable functions of the original marked prefix; its orientation indicator is an auxiliary query outcome. Each denominator is used only when strictly positive. Direct substitution proves
\[
 0\le h_k\le1,\qquad
 E_{J_k^{1,\sharp}}[h_k\mathbf1_{B_k}]=v_k.
 \tag{SC5}
\]
No random auxiliary information has become an original stopping test.

Let kappa be the first original query with unequal first and extra parities, with infinity if none occurs before nu. RI9 defines the exact independent-matching correction
\[
 W_k^{\rm match}
 =\prod_{j<k}\frac1{\max(p_{j,\eta_j},q_{j,\eta_j})},
 \qquad
 L_k=\mathbf1_A\xi\,Q_kW_k^{\rm match},
 \tag{SC6}
\]
where Q_k=P^star(M_k | complete original prefix) is the conditional matching probability. Only the first-color probabilities enter the product; the original second current is shared.

For every original predictable mask f_k in [0,1], SC5 and the conditional product law give
\[
 \boxed{
 \mathfrak D_A(f)
 =E_{P^\star}\!\left[
 \mathbf1_A\xi W_\kappa^{\rm match}f_\kappa h_\kappa
 \mathbf1_{\{\kappa<\nu\}}\mathbf1_{B_\kappa}
 \right].}
 \tag{SC7}
\]
To prove it, sum first over matching prefixes and then condition on the next two first-color bits. On M_k, B_k forces those bits to disagree, so only k=kappa contributes. The conditional expectation SC5 supplies v_k; SC6 supplies L_k. The resulting sum is exactly E_P sum_(k<nu) L_k f_k v_k. Nonnegative convergence handles the original finite almost-sure lifetime without a mean-lifetime assumption.

SC7 is a direct bookkeeping consequence of RI and FD, reconstructed here. It is not an additional current-source payment.

## 3. The precise unresolved factor

On the initial event A, RI14 retains
\[
 W_k^{\rm match}
 =\frac{g_0G_0L_k}
 {t^{o_1}\zeta_{F_k}\,g_{H_k}(S_k\triangle xy)} .
 \tag{SC8}
\]
Here g_0=G_G(a,b), G_0=G_G(x,y), o_1 is the earlier first-color odd count, and zeta_F is the actual vacuum parity-cylinder normalizer. The shifted inverse source has not disappeared.

Keeping h_k preserves the unknown signed bridge imbalance and returns precisely the already finite FD measure. Discarding h_k<=1 leads to RI13:
\[
 E_{P^\star}[
 \mathbf1_A\xi W_\kappa^{\rm match}f_\kappa
 \mathbf1_{\{\kappa<\nu\}}]
 =\mathfrak D_A(f)+T_f,\qquad
 T_f=E_P\sum_{k<\nu}L_kf_k\,
 2\min(p_{k,0}q_{k,1},p_{k,1}q_{k,0}) .
 \tag{SC9}
\]
The nonnegative T_f remains unpaid. The UI matching supermartingale controls net loss, not its total upward variation or the weight just before killing. The first mismatch is observed after the answer; optional stopping at that observed time gives the post-killing value and cannot bound the preceding selected weight.

Likewise RI4's total-current reallocation retains the source-feasibility condition and its normalization g_H(xy)/(s s_prime). SG's original prefix annealing leaves s_2/s, and the FD common mask leaves G_0 L s_2/s_prime. These are compatible descriptions of the same missing source-conditioned control.

The new original-Q spatial clocks in SO/LG/POS do not bound SC8 or SC9. POS's combination with the unsigned source-square account correctly retains s^(2 theta); removing it would require its explicitly unproved inverse-source occupation moment. No estimate here forces the late all-core-weak mass to vanish, creates a positive residual-spin energy, or gives a quantitative query delay.

## 4. Passage, provenance and completed reading

SC1-3 and SC6 are RI's stated fixed-prefix and normalized-augmentation results; FD supplies the finite common measure. The finite-graph identity SC7 passes by working directly in RI's constructed actual critical augmentation, using its conditional finite-prefix identities and nonnegative sums. No new full-support convergence assertion, source-free replacement law or uniform source denominator is inserted.

Complete fresh main-body reading covered CED530 LF, FQD580 LF, SG326 LF, RI246 LF, SO166 LF, LG226 LF and POS299 LF at the fixed snapshot. Their exact source identities and read scopes are in the companion registry. Existing reviews, their recursive ancestors and primary papers were not freshly fully reread in this investigation. Consequently this note creates zero independent review votes.

The author's net-orientation thinning SC4-7 answers the bounded cancellation question. It does not improve RI's actual upper payment. The direction is stopped at SC8-9 rather than entered as another pending theorem route. Mathematical programs, simulations, enumerations, symbolic checkers and old-checker executions: zero. Operations were immutable source retrieval, exact text/digest checks and in-memory preparation of this note; no external write was authorized or performed.
