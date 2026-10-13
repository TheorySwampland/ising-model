# Finite thermal response compensation with coefficient one

Unit Ising 3.3.10. Formation author: /root/batch45_review_recovery; root received and discussed the intended scope before this note. Both are formation-side, 0 independent review votes.
This is a separate finite compensation object. It does not modify the frozen FK or ladder objects and is not part of any whole-cut FK candidate.

## T0. Statement

Let H be a finite zero-field ferromagnetic graph, K=H−A its induced graph after deleting A, and v∈K. Fix a nonnegative source w on H, independent of the variable coupling below, and put \(w^v_x=w_x\mathbf1_{\{x\ne v\}}\). In both H and K, set every existing edge incident to v to the same s>0, keeping all other couplings fixed and nonnegative. Write H_s,K_s and
\[
 L(s)=V_{H_s}(w^v)-V_{K_s}(w^v1_K),\qquad
 m=\deg_H(v)+\deg_K(v).
\]
All expectations are fresh finite zero-field Ising expectations on their stated graphs. In particular, changing s does not change the deleted set or source. Then
\[
 \boxed{-mL(s)\le L'(s)\le m\coth(s/2)L(s).} \tag{TC1}
\]
Thus, at the common physical star coupling β>0,
\[
 \boxed{\tau_{K,v}(w^v1_K)
 \ge\tau_{H,v}(w^v)-m\coth(\beta/2)
 [V_H(w^v)-V_K(w^v1_K)].} \tag{TC2}
\]
Here \(\tau_{H,v}\) means the derivative with respect to the common existing-star coupling at s=β; both sides are actual graph responses. The coefficient of the pristine thermal response is exactly one. No response monotonicity under background deletion is asserted.

For nearest-neighbor induced subgraphs of \(\mathbb Z^3\), m≤12. The source may be the original complete Gaussian restricted to the finite graph: \(w=w_R|_H,\ w_R(x)=e^{-|x|^2/(2R^2)}\). No compact replacement of this Gaussian is made.

## T1. Positive restricted-current numerator, including deleted source terms

Use current partition sums
\[
 {\cal Z}_G(B)=\sum_{\partial n=B}\prod_{e\in E(G)}J_e^{n_e}/n_e!,
 \qquad {\cal Z}_G={\cal Z}_G(\emptyset).
\]
These are current partition sums; physical spin partitions are \(2^{|V(G)|}{\cal Z}_G\). Correlations are \({\cal Z}_G(x\triangle y)/{\cal Z}_G\), with symmetric-difference sources.

Define \(I_{xy}(n_1,n_2)\) as follows, with n_1 on H_s and n_2 on K_s. If x,y∈K, it is the indicator that x and y are NOT connected in the union current restricted to edges of K. If at least one of x,y is in A, it is identically one. Let
\[
 {\cal N}(s)=\sum_{x,y\in H}w^v_xw^v_y
 \sum_{\substack{\partial n_1=x\triangle y\\\partial n_2=\emptyset}}
 w_{H_s}(n_1)w_{K_s}(n_2)I_{xy}(n_1,n_2).
\]
Then the exact identity is
\[
 L(s)=\frac{{\cal N}(s)}{{\cal Z}_{H_s}{\cal Z}_{K_s}}. \tag{TC3}
\]

For x,y∈K, restricted finite switching proves this by subtracting the two-point partition products. In the product with n_1 sources x△y and n_2 empty, the portion where x connects to y using K edges is mapped by switching along a K path to n_1 empty and n_2 sources x△y. The latter product automatically has a K connection. At each fixed total current the usual colored multiedge switching is a weight-preserving bijection; it never moves a current onto a missing K edge. Thus the subtracted product is precisely the connected portion, leaving the displayed nonconnection indicator. For a source pair involving A there is no K correlation term in \(V_K(w^v1_K)\), so the entire H correlation product remains. This is why the original deleted Gaussian source terms need not be separately approximated.

If x=y∈K, the zero-length connection is always present and the numerator contribution vanishes. If x=y∈A, the indicator is one, and its quotient contribution is the constant \((w^v_x)^2\). These conventions cover all repeated source labels. No impossible conditioned-current probability is defined.

## T2. Support classification proves the logarithmic derivative bounds

For each varied edge in each of its available current copies, classify its integer value as zero, positive even, or odd. The corresponding summed weights are respectively
\[
 1,\qquad \cosh s-1,\qquad \sinh s.
\]
Source parity and the event I depend only on these classes and the other current variables: parity distinguishes odd from even, and support distinguishes zero from positive. After all unvaried current variables and source labels are summed, \({\cal N}(s)\) is a finite sum of products of these three functions with nonnegative coefficients independent of s. There are at most m variable factors in each product: a common edge has two current copies, while an edge present in H but missing in K has only the H copy.

For s>0 the nonconstant factor logarithmic derivatives are
\[
 \frac{\sinh s}{\cosh s-1}=\coth(s/2),\qquad
 \frac{\cosh s}{\sinh s}=\coth s\le\coth(s/2).
\]
Therefore
\[
 0\le{\cal N}'(s)\le m\coth(s/2){\cal N}(s). \tag{TC4}
\]
All grouped coefficients are finite because the graphs and couplings are finite. Grouping is a positive absolutely convergent current sum, with only \(3^m\) possible class patterns.

The denominator satisfies
\[
 0\le\frac{d}{ds}\log({\cal Z}_{H_s}{\cal Z}_{K_s})
 =\sum_{a\sim_Hv}G_{H_s}(v,a)+\sum_{a\sim_Kv}G_{K_s}(v,a)\le m. \tag{TC5}
\]
This uses only 0≤G≤1. TC3–TC5 give TC1. If the numerator vanishes at some s>0, every nonnegative grouped coefficient vanishes because every basis factor is strictly positive; hence it is identically zero for all s>0 and TC1 holds with L=L'=0. No division by a zero loss is used. If m=0, both functions are constant in s. The estimate is not asserted uniformly through s=0.

Missing edges require no limiting procedure: their K current copy is absent throughout, and they contribute once to m, not twice. In particular the event support on H edges outside K is retained exactly.

## T3. Actual prior full loss pays the source restriction

For a finite graph G and a source q, \(V_G(q)=\sum_{x,y}q_xq_yG_G(x,y)\). Extend G_K(x,y) as zero when at least one endpoint is outside K, including diagonals outside K. Then
\[
 G_H(x,y)-\mathbf1_{\{x,y\in K\}}G_K(x,y)\ge0
\]
by finite ferromagnetic correlation monotonicity for retained endpoints and positivity otherwise. Since \(0\le w^v\le w\), at s=β
\[
 0\le L(\beta)\le {\cal L}:=V_H(w)-V_K(w1_K).
\]
Consequently TC2 also holds with the true prior full variance loss \({\cal L}\) on its right-hand side. This includes the source coefficients at previously deleted vertices. There is no assumption that the current source equals a fixed retained-only source chosen before the deletions.

The same calculation gives the reverse finite comparison
\(\tau_{K,v}\le\tau_{H,v}+m{\cal L}\), although neither thermal response need be monotone in the deleted background.

## T4. Comparison with the established compensation and its remaining limit

The earlier B47 BE29 comparison uses variance-loss monotonicity and a common source to give a site-deletion compensation. Combining its multi-site version with lower and upper star-thermal comparability gives a coarser thermal comparison with a ratio of those comparison constants multiplying the pristine response. TC1 instead differentiates the positive full-loss numerator and retains coefficient one on both thermal responses. It does not replace the current graph by the pristine graph without an explicit debit.

For a sequence of actual finite BFS histories, put H equal to the initial finite box and K equal to its current graph at each undeleted candidate v. The Gaussian source is fixed at that R. TC2 is valid pointwise for these deterministic graph/source objects, independently of the probabilities of the histories. It does not identify the original spin law conditioned on an occupation history with a fresh spin law, and makes no such conditioning claim.

Summing TC2 over queries still charges the cumulative prior loss repeatedly. With nonnegative test weights a_i, it gives a debit bounded by
\[
 12\coth(\beta/2)\left(\sum_i a_i\right){\cal L}_{\rm final}
\]
when all compared histories are within the same finite box and the final full loss dominates each prior loss. Setting \(\sum_i a_i\le1\) avoids multiplicity, but does not create a macroscopic certificate: the established B47 Gaussian single-site diffuseness makes every pristine thermal response \(o(V_R)\), so a unit-total-weight average is also \(o(V_R)\). An unweighted sum has no such normalization advantage. No control of this repeated debit is proved here.

## T5. Source and delivery boundary

This finite proof uses standard finite current switching, with its required restricted-graph event reconstructed in T1, and finite ferromagnetic correlation monotonicity. No new external current-paper reading is claimed. The partial reinspection of the existing B47 object at 04:22:08 UTC covered the displayed source definitions, BFS histories, BE17 compensation and the single-site thermal diffuseness; it was not a new full reading of B47. This note does not enlarge any earlier review scope.

The original Gaussian source and actual finite induced domain are preserved, but a positive macro BFS response is not derived. This is a compact formation checkpoint for a possible independent review, not a solution of the original non-Gaussian conformal-limit problem. No frozen FK, ladder, whole-cut candidate, repository branch, or Forum is modified. No future review or acceptance is prefilled.
