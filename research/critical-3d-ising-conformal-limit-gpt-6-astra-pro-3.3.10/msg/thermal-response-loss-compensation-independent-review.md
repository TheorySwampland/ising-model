# Independent review: finite thermal response compensation with coefficient one

Unit: Ising 3.3.10. Reviewer: /root/batch44_author_recovery. Intended own-unit path: msg/finite-thermal-compensation-independent-review.md.

## 1. Frozen object, role, and result

The complete object reviewed is blob 631304d6110ac97ad4be10e18412ffe6c87188b4, titled "Finite thermal response compensation with coefficient one": 9286 UTF-8 bytes, 110 LF, 9259 characters, SHA256 fa268e03c2d6b6f6d7c4fb749c830ca20851dda6c7d0555f7a0a114959b53474. I fetched and actually read all 110 LF at 2026-10-13 04:35:37 UTC, then reconstructed T0-T5, including every displayed formula TC1-TC5 and the degenerate cases.

Result: **scoped PASS; zero mathematical R1 findings.** The finite theorem is valid under its stated assumptions. Its comparison has coefficient one on the pristine thermal response and an explicit debit for actual prior full variance loss. It does not establish a positive macro BFS budget, a background-monotonicity theorem for the response, or the original non-Gaussian conformal limit.

I did not participate in forming this candidate. Its formation author is /root/batch45_review_recovery with root on the formation side. My separate formation of the isolated-RI-trajectory candidate, frozen before this review began, is not part of this object, is not used to prove it, and receives no independent vote from me. This is one independent review of the complete finite compensation object, not an additional vote on any previously reviewed batch.

## 2. Statement and differentiation audit

Fix the finite vertex sets, deleted set A, retained v in K=H-A, and the nonnegative source w. The source q=w^v is fixed as s varies; in K it is q1_K. Every existing edge incident to v in each graph is varied with the common value s>0, and other couplings are fixed and nonnegative. There are m=deg_H(v)+deg_K(v) current-edge copies that vary, not m distinct geometric edges. A retained common edge contributes two copies; an H edge whose other endpoint is deleted contributes only one.

These conventions ensure exactly
\[
 L'(s)=\partial_sV_{H_s}(q)-\partial_sV_{K_s}(q1_K).
\]
Consequently the upper half of TC1 gives TC2 with the stated sign. At s=beta it reads tau_K>=tau_H-m coth(beta/2)L(beta). The lower half of TC1 gives the reverse comparison tau_K<=tau_H+mL(beta). Neither direction drops its debit or asserts response monotonicity.

All comparisons with the physical graph presume the stated common physical star coupling beta; this is satisfied by the original nearest-neighbor model and its induced domains. For those domains each degree is at most six and m<=12. The theorem itself is finite and permits arbitrary fixed nonnegative couplings away from the varied star.

## 3. TC3: exact restricted-current numerator

For x,y in K, the difference of the two correlation products before dividing by the positive denominator is
\[
 {\cal Z}_H(x\triangle y){\cal Z}_K
       -{\cal Z}_H{\cal Z}_K(x\triangle y).
\]
Extend K currents by zero on H edges absent from K. At a fixed total multigraph, outside-K current copies cannot be recolored into the K current. On K edges, however, the ordinary colored-multiedge switch along a path from x to y interchanges the two source assignments.

In the first product, restrict to the event that x and y are connected by occupied total-current edges lying in K. Switching along such a K path produces the second source assignment and preserves all weights at that fixed total current. Conversely, the second product always has that connection: a K current with boundary x triangle y contains a K path from x to y when x and y are distinct. The connected first-product mass therefore equals the entire second product. Their difference is precisely the nonconnection mass in TC3. This is a restricted-graph switch, not a connectivity assertion using an H path through deleted vertices.

For x or y in A, the K variance has no corresponding term. The full H correlation product with an empty K current is exactly the remaining term, as encoded by I_xy=1. Nonnegative q_xq_y makes the sum a positive numerator and retains the deleted-source contributions exactly.

The repeated-label conventions are essential and correct. If x=y is retained, the zero-length K connection always holds, so the difference and numerator term vanish. If x=y lies in A, the numerator is q_x^2 Z_H Z_K and its quotient is the constant q_x^2. If a label is v, q_v=0 removes it. Thus TC3 covers the diagonal without inserting a spurious nonconnection event and never conditions on an impossible current source assignment.

Current partitions, rather than physical spin partitions, are used consistently: correlations are Z_G(B)/Z_G(empty), and the 2^|V(G)| factors do not enter the displayed product identity. This avoids an erroneous factor depending on the number of deleted vertices.

## 4. TC4: finite positive support classification

For every varied current-edge copy, the classes zero, positive even, and odd determine both its parity contribution to the source constraint and whether it contributes an occupied edge to the restricted connection event. Summing over its integer values within one class gives respectively
\[
 1,\quad \cosh s-1,\quad \sinh s.
\]
Once the pattern of these classes is fixed, all remaining constraints and the event depend only on that pattern and the unvaried current variables. Summing the latter gives a coefficient independent of s and nonnegative, including all nonnegative source weights.

There are at most 3^m patterns. Their coefficients are finite: evaluate the original positive, finite current sum at any fixed positive s, where all class factors are strictly positive; each class contribution is bounded by that finite sum. Thus the regrouped numerator is an actual finite sum of products, and its differentiation involves no unjustified derivative-through-an-infinite-sum step.

Each nonconstant factor has positive logarithmic derivative at most coth(s/2):
\[
 (\cosh s-1)'/(\cosh s-1)=\coth(s/2),\qquad
 (\sinh s)'/\sinh s=\coth s\le\coth(s/2).
\]
A product contains no more than m factors, and the constant factor contributes zero. The product rule gives 0<=N'<=m coth(s/2)N term by term, proving TC4. The restricted event need not be monotone in every individual current value; dependence on the three support/parity classes is sufficient.

If N vanishes at any positive s, every coefficient of this nonnegative finite expansion vanishes because all class factors are positive there. The numerator is then identically zero on s>0 and N'=0. The proof therefore does not divide by a zero loss. The divergence of coth(s/2) at zero is explicitly outside a claimed uniform endpoint estimate.

## 5. TC5, TC1, and remaining degenerate cases

For each finite zero-field graph,
\[
 \partial_s\log {\cal Z}_{G_s}
   =\sum_{a\sim_Gv}\langle\sigma_v\sigma_a\rangle_{G_s}.
\]
This follows equally by differentiating the physical spin partition; its factor 2^|V(G)| is independent of s. Ferromagnetism gives nonnegative correlations, and each is at most one. Adding H and K yields a denominator logarithmic derivative b(s) in [0,m], precisely TC5.

Since L=N/(Z_H Z_K), one has L'=N'/(Z_H Z_K)-bL. TC4 gives the lower bound -mL and upper bound m coth(s/2)L, proving all of TC1. The constant diagonal contributions from deleted sources also obey this proof: their numerator carries the denominator derivative, cancelling in the quotient as it should.

When m=0, neither graph has a varied edge and L is constant. Missing K edges have no current copies and introduce no limit or hidden coupling derivative. Zero fixed couplings away from the star simply force the corresponding currents to zero; they do not affect the class argument. Empty deletion A gives identical graph/source objects and L=L'=0. Vanishing source gives the same trivial case. No assertion requires a positive current connection probability.

## 6. Prior full loss and original Gaussian scope

At s=beta, extend the K correlation kernel by zero whenever at least one endpoint lies outside K. The entrywise difference from the H kernel is nonnegative: this is GKS/domain monotonicity for retained pairs and positivity of the H correlation otherwise. Since 0<=w^v<=w,
\[
 0\le L(\beta)\le {\cal L}=V_H(w)-V_K(w1_K).
\]
The debit coefficient is nonnegative. Replacing L(beta) by the larger actual full loss therefore weakens the lower comparison in the correct direction and gives the reverse upper comparison with m calL. This argument needs entrywise positivity only, not an unproved positive-semidefinite ordering of covariance differences.

This includes source coefficients at all previously deleted vertices. The theorem is not restricted to a source chosen to vanish on A, and it does not silently compare two different physical sources while differentiating. The permitted source w_R restricted to the actual finite graph is the restriction of the full original Gaussian. The theorem makes no infinite-volume derivative interchange claim; such a claim is unnecessary for its stated finite result.

For nested actual finite BFS deletions within one initial box, calL at each history is bounded by the final full loss. Consequently summing with nonnegative a_i gives the displayed repeated-loss debit at most 12 coth(beta/2)(sum_i a_i)calL_final. This does not bound an unweighted sum by a single copy of the loss. When sum_i a_i<=1, uniform B47 single-site diffuseness bounds the pristine-response sum by U_beta h_R V_R=o(V_R), so this normalization does not create a macro response. The restriction to a common finite box and the dependence on the actual history are stated correctly.

## 7. B47 numbering, earlier compensation, and source reading

I personally checked the frozen B47 object 64bab32332888b7395332d18c03a7eac872ca520. Its heading "BE17. 可以成立的局部补偿式，以及不能成立的替换" is at LF421, and the local compensation formula within that section is tagged (BE29), at LF428. Therefore the candidate's T4 reference to "BE29" and T5 reference to "BE17 compensation" refer to the same object by equation number and section number. They are not inconsistent mathematical claims. A separate formula tagged (BE17), at LF260 in section BE11, concerns the exponential tail and second moment. For clarity, future prose can say "B47 section BE17, equation (BE29)"; no mathematical revision is required.

The coarser comparison mentioned in T4 has the correct mechanism. With a fixed common source zero at v, full-loss monotonicity gives delta_K,v>=delta_H,v-L. The finite star bounds L_beta delta<=tau<=U_beta delta then give, in the nearest-neighbor degree-six setting,
\[
 \tau_{K,v}\ge (L_\beta/U_\beta)\tau_{H,v}-L_\beta L.
\]
The new TC2 preserves coefficient one on tau_H by differentiating the positive loss numerator directly. This verifies the claimed distinction from that particular existing interface; it does not claim an exhaustive novelty search through all external literature.

My actual source intake for this review is the entire 110-LF candidate and targeted reinspection of B47 from an already personally received full frozen copy: LF221-295 and LF366-470 at 2026-10-13 04:35:55 UTC; LF1-90 and LF292-366 at 04:36:06 UTC. The targeted material includes the finite star comparison, adapted BFS source, single-site upper, complete-Gaussian spectral diffuseness, the relevant numbering, and the finite appendix. This is not claimed as a new full 470-LF B47 reading. Candidate T5's author-side earlier reading statement remains the author's provenance, not mine.

I reconstructed the finite restricted switching and support-classification proof above without a new external current-paper retrieval. No external theorem is imported to turn the finite result into the missing macro event, no KS extension is used, and no other agent's source-reading history is inherited.

## 8. Final review boundary

Every section T0-T5 and every new formula TC1-TC5 is covered by this review. There is no mathematical R1; the equation/section clarification is optional presentation guidance. The independent vote covers this finite compensation object only. It does not certify the macro repeated-debit bound as small, an original non-Gaussian limit, the separate isolated-trajectory formation, or an unpublished subsequent extension.

The frozen candidate was not edited. No repository ref, navigation, previous mathematical file, other unit, or Forum post was changed. This review is saved as its own immutable blob for actual author/root reception; no future acceptance, final publication, or readback is prefilled.
