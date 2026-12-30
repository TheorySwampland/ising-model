# Complete independent review: conditional current likelihood and erasure budget

Adopted in Ising 3.3.3, batch 58. Root read all 262 author LF, all 230 review LF and complete source/freeze records; root's comb and curvature contributions remain author-side. Historical no-publication statements below describe the frozen review stage. [Exact frozen objects](../input/conditional-likelihood-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: current_six_degree_continuation. The complete frozen author manuscript is `conditional-current-likelihood/conditional-current-likelihood-and-erasure-budget.md`, 18,938 UTF-8 bytes / 262 LF, SHA-256 e2126a40b21193c459fb9dfcd7b2a3c897472d1d225ebffacda02c8971bbae56, Git blob 18b7380020c9b75f5232b9bbb58e2967733d4610. Its full 89-LF source ledger and 60-LF freeze were read and independently checked. The author and every input remain unchanged.

**Verdict: PASS for the proved statements CL1–CL25 in their declared finite-graph, original-law and limiting scopes. No mandatory mathematical correction is requested.** The question-marked CL8? and CL9?, and the proposed nonpositive sign in CL18, remain unproved conditions. The finite comb rules out a graph-size-independent bound on a single component's relative likelihood inflation; it does not disprove the aggregate conditional comparison or recovery in the original infinite critical state.

The reviewer did not propose, derive, check or edit this CL manuscript before its freeze. Author retained_profile_continuation derived the likelihood martingale, exact conditional gain and erasure decompositions, and the comb argument. Root contributed the induced cubic realization and participated in the marginal-mean quadratic reconstruction. Both roles are author-side. This independent review is separate from the earlier current-localization manuscript, which also used the abbreviation CL, and from the reviewer's own four-source conditioned-current research. No identity between those source laws is assumed.

## RCL1. Normalized partitions, positive component weights and physical labels

The normalization in CL1 is essential. The zero-field partition is exactly the sourceless current partition, with no factor of \(2^{|U|}\). For a component \(C\), every crossing edge has occupation zero in both currents. Its internal current contribution is \(W_{xy}(C)\), and its remaining factor is \(Z_{V\setminus C}^2\). Thus
\[
 G_{xy}=\sum_{C\ni x,y}W_{xy}(C)
 \left(\frac{Z_{V\setminus C}}{Z_V}\right)^2.
 \tag{RCL1}
\]
This is an exact decomposition by the entire source component, not an approximation by an explored subset. The induced graph on \(C\) must be connected through the union support. The exterior partition is on the original induced complement.

When \(x=y\), the parity source is empty but the physical vertex remains in \(C\). In particular \(W_{xx}(\{x\})=1\). The diagonal is included in RCL1 and in all subsequent sums. When \(G_{xy}=0\), the corresponding nonnegative current weights are zero; no conditional current law with a zero partition is used.

Multiplication by \(b_xb_y\ge0\) and summation over ordered physical labels gives CL2 exactly. The mass normalizer is \(V_Z=\operatorname{Var}_\mu Z\), and the ordered endpoint law is \(b_xb_yG_{xy}/V_Z\). Its component is sampled from one pair-sourced current and one vacuum current. This is the original \(Q_Z\) of CL2; there is no fourth-cumulant normalizer, collision conditioning or factor \(\delta^{-1}\). If \(V_Z=0\), all nonnegative component weights vanish and the target's prediction gaps vanish. Nothing below divides by that zero case.

The positivity used is entrywise \(W_{xy}(C)\ge0\) and hence \(W_Z(C)\ge0\). Neither a positive semidefinite \(W(C)\) nor a positive budget for arbitrary signed \(b\) follows from that fact, and neither is claimed.

## RCL2. The signed-field input has the correct factor and interpretation

I read the complete immutable [HP source](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md), including its definitions, signed-field proof and all limiting qualifications. The actual input is
\[
 Z_U(h)^2\operatorname{Cov}_{U,h}(\sigma_x,\sigma_y)
 =\sum_{C\subset U:\,x,y\in C}W_{xy}(C)Z_{U\setminus C}(h)^2.
 \tag{RCL2}
\]
Here fields are only restricted after removing \(C\). A deleted spin creates no new boundary field.

The proof can be reconstructed directly with one ghost vertex. Expand each ghost coupling \(h_i\), allowing either sign. On a finite graph the absolute series is dominated by the series with couplings \(|h_i|\), so grouping is legitimate. At a fixed total current, the sign of the ghost-edge contribution is unchanged by switching. The switched magnetization product is the pair-plus-vacuum sum restricted to a connection from \(x\) to the ghost. Subtraction retains precisely the components avoiding the ghost, with factor one. Their internal nonnegative weight is \(W_{xy}(C)\); all crossing currents vanish, and their external signed sum is the square \(Z_{U\setminus C}(h)^2\).

The same switch works at \(x=y\), subtracting the two \(\{x,g\}\)-sourced currents from the vacuum pair. A one-vertex check is \(\cosh^2h\,\operatorname{sech}^2h=1\), confirming both the diagonal convention and the absence of a factor two. Thus RCL2 is valid for arbitrary finite real fields while assigning no probability law to signed currents. Positivity appears after the exact component grouping. This is the only signed-field interpretation used by CL.

## RCL3. CL3–CL6 use one observable under one original spin law

Fix \(C\) and a hard set \(A\) disjoint from it. In the conditional law given \(\sigma_A\), multiplication by
\[
 L_C=\exp\!\left(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e\right)
\]
cancels every original edge incident to \(C\), including edges within \(C\) and edges from \(C\) to pinned vertices. No edge is counted twice: the sum is over edges meeting \(C\). The normalized sum over the now free spins of \(C\) contributes one. The remaining conditional numerator is exactly the numerator of CL3, with only the fields induced by pins in \(A\) at vertices outside \(A\cup C\). Division by the unchanged conditional partition proves
\[
 r_C^A=E_\mu[L_C\mid\sigma_A],\qquad
 E_\mu L_C=Z_{V\setminus C}/Z_V=a_C.
 \tag{RCL3}
\]
This proof uses the same original \(\mu\) for every pin set. It does not compare independently resampled boundaries.

For \(A\subset B\), both avoiding \(C\), the tower property gives \(E[r_C^B\mid\sigma_A]=r_C^A\). Orthogonality of the conditional-expectation increment then gives CL5, including its precise squared increment rather than only variance monotonicity. The identity is not being applied to a ratio after \(C\) itself has been pinned.

Apply RCL2 in the conditional graph \(V\setminus A\), restrict the target coefficients there, and average over the actual marginal of \(\sigma_A\). This gives the first formula of CL6. A target term already pinned is conditionally constant, and the corresponding avoiding-\(A\) component sum is empty, so these cases are covered. Since \(E r_C^A=a_C\), subtraction from \(V_Z\) gives the second formula of CL6. In particular its remainder is a sum of actual variances, not a substituted square of a mean.

## RCL4. The conditional gain and its exact missing absorption

For disjoint \(A,T\), split the \(C\cap A=\varnothing\) sum into components hitting \(T\) and components avoiding \(A\cup T\). Subtract the two residual variances in CL6. On the second class, RCL3 and orthogonality identify the change of the second moment with \(E(r_C^{A\cup T}-r_C^A)^2\). This proves every term and sign in CL7.

The entire left side is nonnegative by orthogonal projection. The second displayed sum on the right has a minus sign and a nonnegative summand. Removing that sum supplies an upper bound, but it does not turn the first sum into an unconditioned hitting mass. Specifically,
\[
\begin{aligned}
 &P_Z(A\cup T)-P_Z(A)-H_Z(T)\\
 &=\sum_{C\cap A=\varnothing,\ C\cap T\ne\varnothing}
 W_Z(C)\operatorname{Var}r_C^A
 -\sum_{C\cap A\ne\varnothing,\ C\cap T\ne\varnothing}w_Z(C)\\
 &\quad-\sum_{C\cap(A\cup T)=\varnothing}
 W_Z(C)E(r_C^{A\cup T}-r_C^A)^2.
\end{aligned}
 \tag{RCL4}
\]
The partition of \(H_Z(T)\) is exhaustive, including repeated endpoints. Thus CL8? is exactly equivalent to CL9?. Both remain questions. Paying the inflation by the first negative term alone would be a sufficient stronger result, not an established consequence of RCL4.

For \(A=\varnothing\), every ratio is constant. For a singleton \(A\), \(L_C\) is globally spin-flip invariant and the two boundary values are interchanged by the original zero-field spin flip. Their conditional expectations therefore agree, again making the left variance sum zero. This does not extend to multiple pins. Nor does the variance increase of a fixed surviving \(C\) imply increase of the full remainder: components meeting a newly pinned vertex disappear from its index set.

## RCL5. The envelope comparison permits exterior, nonmonotone targets

The assumption on \(F\) implies that \(Z+F\) and \(Z-F\) are increasing functions on the full spin cube. Given \(\sigma_A\), the remaining Ising measure has nonnegative pair interactions and possibly signed finite fields. Its conditional laws are monotone in the subsequently fixed \(\sigma_T\). A monotone coupling therefore makes
\[
 u(\sigma_T)=E[Z+F\mid\sigma_A,\sigma_T],\qquad
 v(\sigma_T)=E[Z-F\mid\sigma_A,\sigma_T]
\]
increasing. The actual \(T\)-marginal conditioned on \(A\) is associated. Its nonnegative covariance \(\operatorname{Cov}(u,v\mid\sigma_A)\) equals
\[
 \operatorname{Var}(E[Z\mid\sigma_A,\sigma_T]\mid\sigma_A)
 -\operatorname{Var}(E[F\mid\sigma_A,\sigma_T]\mid\sigma_A).
\]
Averaging proves CL10. The conditional variances are exactly the corresponding differences of squared posterior energies; no centering or oddness of \(F\) is needed. The proof does not require its support to lie within either observed set. The bound retains the specified nonnegative envelope \(Z\) and its normalizer; it does not supply the same positive budget with arbitrary signed coefficients.

## RCL6. CL11–CL13 retain all flags and the correct density direction

The erasure set \(B\) is independent of the original spins. Given its full flags, the available spin information is exactly \(\sigma_B\), so the channel energy is \(E_B P_Z(B)\). The hard-minus-erasure gap CL11 is nonnegative by adjoining the independent flags to the hard record and using conditional projection.

Deleting all incident-\(C\) edges on the original full vertex set leaves a free induced model on \(V\setminus C\) and independent fair spins on \(C\). Its normalized partition on that full set is \(Z_{V\setminus C}\), because the free-spin factors are one under CL1. Dividing densities gives \(d\mu^{\setminus C}/d\mu=L_C/a_C\), exactly CL12.

For the same channel kernel on \(I\setminus C\), pushforward of this density gives
\[
 \frac{d\mathsf P_C^{\rm del}}{d\mathsf P_C}
 =E_\mu[L_C/a_C\mid\mathsf E_{I\setminus C}].
 \tag{RCL5}
\]
Consequently its second moment is \(1+\chi^2(\mathsf P_C^{\rm del}\Vert\mathsf P_C)\). Reversing those two measures would give a different quantity and would not represent the positive term in CL7. Since the finite original spin law has full support and the channel is identical under both laws, the permitted outputs have common support and these second moments are finite. Probabilities \(\pi_i=0\) or \(1\) merely remove impossible flag configurations under both laws; they cause no change of density on the remaining support.

## RCL7. The exact erasure identity and its endpoint checks

For each deterministic realization \(B\subset I\), use CL7 with \(A=B\) and \(T=I\setminus B\). Its positive components are precisely those with \(C\cap I\ne\varnothing\) and \(B\cap C=\varnothing\). The probability of the latter event is \(\eta_C\). Conditional on it, the flags on \(I\setminus C\) retain their original independent law. Given such an outside success set, the density in RCL5 is \(r_C^B/a_C\). Thus
\[
 E_B\big[\mathbf1_{\{B\cap C=\varnothing\}}E_\mu[(r_C^B)^2]\big]
 =\eta_C a_C^2\Xi_C.
 \tag{RCL6}
\]
For \(\eta_C=0\) the left side is zero and the term is defined without conditioning on a zero-probability event. The surviving negative components avoid \(A\cup T=I\), so they are exactly the second line in CL14. This proves CL14 without an additional source switch, resampled boundary, or independence assumption about \(C\) and its likelihood.

Dropping this nonnegative subtractive term and dividing by \(V_Z>0\) gives CL15. Its expectation is under the original \(Q_Z\). Applying CL10 for each success set permits the \(F\) version with the same positive envelope and the same normalizer. This is a miss probability multiplied by a second likelihood moment, rather than a pure current-mass tail estimate.

At all \(\pi_i=1\), every positive hitting component has \(\eta_C=0\) and \(r_C^I-r_C^B=0\), so CL14 gives zero. At all \(\pi_i=0\), \(B=\varnothing\) and \(\Xi_C=1\); it reduces to the original HP remainder identity \(P_Z(I)=H_Z(I)-\sum_{C\cap I=\varnothing}W_Z(C)\operatorname{Var}r_C^I\). For \(I=\varnothing\), both sums vanish. These checks confirm that the negative term is necessary, including when only components avoiding all observation sites carry a nonconstant likelihood.

## RCL8. A single pin in arbitrary finite signed fields

The grouped function in CL16 is defined on the current finite graph and its restricted coefficients. For real fields it is a positive algebraic sum from RCL2, with no signed-current probability interpretation. After pinning \(i=\eta\), the conditional partition on the remaining graph receives \(h_j+J_{ij}\eta\); the coefficient at \(i\) and \(i\) in the hitting set are removed.

For \(i\notin C\), write \(p_\eta=(1+\eta m_i)/2\) and \(p_\eta^{\rm del}=(1+\eta m_i^{\setminus C})/2\). Expanding both normalized partitions by the spin at \(i\) gives the exact atom identity
\[
 p_\eta r_{C,h}^{i,\eta}=r_C(h)p_\eta^{\rm del}.
 \tag{RCL7}
\]
The factor \(e^{h_i\eta}/2\) occurs in both atom weights and cancels; this accounts for the partition normalization. Summing RCL7 over \(\eta\) also gives the affine mean formula for \(r_C(h)\). Directly,
\[
 \sum_{\eta=\pm1}\frac{(p_\eta^{\rm del})^2}{p_\eta}
 =1+\frac{(m_i^{\setminus C}-m_i)^2}{1-m_i^2}.
 \tag{RCL8}
\]
All denominators are positive at finite fields. Multiplying by \(r_C(h)^2\) proves CL17.

Subtracting the original \(\mathcal H_h(T)\) from the averaged post-pin expression has two effects: the surviving \(i\notin C\) terms gain exactly RCL8's excess, and the \(i\in C\) terms disappear. This yields CL18 with the stated restriction \(C\cap T\ne\varnothing\) in both sums. For \(i\in T\), the surviving restriction is equivalently a hit of \(T\setminus\{i\}\), so that case also matches the post-pin definition.

If the nonpositive sign held on every such descendant graph and real background, sequential conditioning on the actual pins in \(A\) would telescope it. The result would be the upper bound on CL7's positive part written after CL18, and hence CL8?. That implication is correct. The sign itself is not proved by CL17, positivity of the weights, or a bound on a total covariance. A restricted hit-\(T\) sum cannot be replaced by a total covariance without an additional argument.

## RCL9. The curvature variable is the marginal mean, not a field ray

Fix all fields other than \(h_i\), and write \(Z_\pm\) as in CL19. The normalization gives
\[
 Z_V(h)=\tfrac12(e^{h_i}Z_++e^{-h_i}Z_-),\quad
 m_i=\frac{e^{h_i}Z_+-e^{-h_i}Z_-}{e^{h_i}Z_++e^{-h_i}Z_-},\quad
 1-m_i^2=\frac{Z_+Z_-}{Z_V(h)^2}.
 \tag{RCL9}
\]
Thus varying \(h_i\in\mathbb R\) parametrizes all \(m_i\in(-1,1)\). For \(i\notin C\), RCL7 gives
\(r_C(h)=\frac12(1+m_i)r_C^++\frac12(1-m_i)r_C^-\), with \(r_C^\pm\) independent of \(h_i\). For \(i\in C\), \(Z_{V\setminus C}(h)\) is independent of \(h_i\), so RCL9 gives CL19. Every summand of \(\mathcal H_h(T)\) is consequently quadratic in \(m_i\).

At \(m_i=\pm1\), the terms containing \(i\) vanish and the others equal the corresponding pinned-graph terms. If \(H(m)=A_2m^2+A_1m+A_0\), the linear interpolation between its endpoint values minus its value at \(m\) is exactly \(A_2(1-m^2)\). This is CL18. Therefore its proposed nonpositive sign is equivalent to \(A_2\le0\), or concavity in this single marginal-mean variable. Concavity along an arbitrary ray in the fields is a different statement.

At \(h=0\), both original and deleted means vanish, leaving only the nonpositive removal term of CL18. For \(T=V\), RCL2 identifies \(\mathcal H_h(V)\) with the total variance of the linear target; the post-pin difference is minus the variance of its conditional mean. These special cases are valid and do not settle a general designated \(T\) in a signed background. The manuscript correctly keeps that remaining sign open.

## RCL10. The comb gives a genuine finite-law likelihood obstruction

The comb is a finite tree with \(n=2m\ge2\), fixed \(J_p,J_l>0\), and maximum degree three. Every full-spin conditional local field has absolute value at most \(2J_p+J_l\), including at endpoints and leaves. Its conditional variance is therefore at least \(\operatorname{sech}^2(2J_p+J_l)>0\), independently of \(m\). This is an actual Ising finite-energy statement.

The map from one root spin and the tree-edge products to all spins is bijective. The zero-field Gibbs weight factors over those products, so the root is fair, all edge variables are independent, and their means are the hyperbolic tangents of the corresponding couplings. Each \(Y_k\) in CL21 uses three edges disjoint from those used by every other \(Y_j\). Hence the original \(Y_k\)'s are independent with common mean \(\rho=t_pt_l^2\in(0,1)\). When all incident-backbone edges are deleted, there are no remaining edges and the leaf spins, and therefore the disjoint pair parities, are independent fair variables.

For one parity,
\[
 \sum_{y=\pm1}\frac{(1/2)^2}{(1+y\rho)/2}
 =\frac1{1-\rho^2}.
 \tag{RCL10}
\]
Independent products multiply second density moments. Mapping the full leaf configuration to its pair parities is a conditional-expectation contraction of the density in \(L^2\), so it can only decrease that moment. The full leaf likelihood thus has second moment at least \((1-\rho^2)^{-m}\). RCL3 identifies the full likelihood with \(r_C^A/a_C\), proving CL22 in the displayed direction.

The lower bound diverges exponentially while \(J_p,J_l\), the degree bound and the local variance floor remain fixed. It is therefore a concrete obstruction in an actual ferromagnetic current/spin model to a uniform single-component likelihood bound based only on those parameters. It is not a numerical extrapolation, a signed-weight example or an arbitrary abstract Gram matrix.

## RCL11. The current weight, erasure flags and cubic embedding prevent overinterpretation

On a zero-field tree, the normalized spin partition is the product of \(\cosh J_e\). In the component \(C\) consisting of the backbone, a current sourced at its two ends must have odd occupation on every backbone edge: cutting any such edge separates the two parity sources. A vacuum current on this path must have even occupation on every edge. Therefore the union is automatically connected and its exact weight is \((\sinh J_p\cosh J_p)^{n-1}\). This proves all three expressions in CL23, including
\[
 w_{xy}(C)
 =\frac{(\sinh J_p\cosh J_p)^{n-1}}
 {(\cosh J_p)^{2(n-1)}(\cosh J_l)^{2n}}
 =t_p^{n-1}\operatorname{sech}^{2n}J_l.
 \tag{RCL11}
\]
No occupation cutoff is involved. This actual original component mass decays with \(n\); an unbounded relative inflation does not give a positive aggregate prediction-gap lower bound. Other components and the subtractive variance term remain available to pay the inflation. The argument does not produce a counterexample to CL8?.

For leaf erasure, map each complete pair output to its two flags and include \(Y_k\) only when both flags succeed. The resulting pairs are independent under both models because their parities depend on disjoint edge variables and the flags are independent. On all branches except simultaneous success, the projected output law is identical in the two models. On simultaneous success its second density moment is RCL10. Averaging the common flags therefore gives
\[
 1+\pi_{2k-1}\pi_{2k}\frac{\rho^2}{1-\rho^2}
\]
for each pair. Product factorization followed by the same density contraction proves CL24. Zero and unit success probabilities are included. Fixed success probabilities bounded below by a positive constant retain exponential growth.

When only leaves are observed, \(C\cap I=\varnothing\); this \(C\) is not a positive hitting term in CL14 or CL15. The author explicitly retains that distinction. Adding an observed backbone vertex makes the hit condition hold, while its failure probability must still multiply the CL15 contribution. A lower bound on the remaining outside-output likelihood is still not a lower bound on the gap.

In CL25 every leaf is at distance one from exactly its matching backbone vertex. Its distance to every other backbone vertex is at least two. Adjacent-index leaves are at distance three, and distinct leaves at the same height have index separation at least two. Thus the nearest-neighbor graph induced by those vertices in \(\mathbb Z^3\) is exactly the stated comb. At \(J_p=J_l=\beta_c\), all edges have the original uniform critical parameter, \(\rho=\tanh^3\beta_c>0\), and the variance floor can be taken as \(\operatorname{sech}^2(3\beta_c)\).

This is a sequence of finite free induced subgraphs. It does not have the exterior couplings or exterior correlations of the full infinite critical state. It is also not the specified macroscopic Gaussian strip geometry. The manuscript accurately limits the obstruction to this finite family and a single component's relative likelihood.

## RCL12. Fixed-scale limits keep the finite budgets and complete records

For fixed \(R,\alpha\), finitely many target spins and finitely many observed sites, the free outer-box spin laws converge on the finite joint configuration space. The same erasure kernel, including failure flags, preserves this convergence. For a bounded target, an energy term at output \(o\) is
\[
 \frac{E[F\mathbf1_{\{O=o\}}]^2}{P(O=o)},
\]
extended by zero at a zero denominator. Its absolute value is at most \(\|F\|_\infty^2P(O=o)\), so the extension is continuous. The finite hard and erasure energies, and hence their difference, converge.

If this convergent gap is bounded by the finite unnormalized CL15 budget in each box, it is bounded by the lower limit of those budgets. No convergence of the individual component probabilities or their likelihood factors is needed. The normalizer cannot be dropped while changing the target or finite graph; the author's explicit instruction to retain the unnormalized right side is correct.

Next, in the already fixed infinite spin state, use a single independent flag family while increasing finite observation sets \(I_k\uparrow I\). The hard fields and complete erasure fields separately increase to their intended full records. Their conditional expectations converge in \(L^2\), so both energies converge and their difference converges. The difference need not be monotone in \(k\). Its valid upper bound is the stated \(\liminf_k\liminf_N\) of finite budgets, in that order.

For target approximation, contraction of conditional expectation gives uniformly in the record
\[
 |\mathcal P(O;F)-\mathcal P(O;G)|
 \le(\|F\|_2+\|G\|_2)\|F-G\|_2.
 \tag{RCL12}
\]
This pays a fixed-scale \(L^2\) truncation, with the associated positive envelope and its variance normalization still tracked. It supplies no bound on the limiting current budget by itself. Infinite component laws have not been introduced merely from local spin convergence.

Finally, the [CS canonical source](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-channel-sandwich.md) is used only for its already stated channel-tail interface. I read all 220 LF and the complete 344-LF frozen independent CS review. Its hypotheses include one uniform positive local variance floor, the same original \(q_{R,i}\), \(q_{R,*}\to0\), uniformly bounded target variances, and the same final hard record within each scale. Under them CS11 gives, for each fixed strength on sufficiently large \(R\),
\[
 \Delta_E(2\alpha)\le\Delta_G(\alpha)\le\Delta_E(\nu\alpha).
\]
Channel monotonicity makes the strength-tail supremum equal to its value at the lower endpoint. Taking \(R\)-limsup at each fixed endpoint and then taking that endpoint to infinity proves equality of the two large-strength tails. It does not force their common value to vanish. CL neither discards these hypotheses nor exchanges that order with a fixed-\(R\) infinite-strength limit. The unrelated comb-length limit cannot replace the required scale estimate.

## RCL13. Exact inputs, actual reading and frozen review boundary

The accompanying source ledger records every exact object, its role and this review's reading scope. The complete author manuscript, source ledger and freeze were read. The complete 474-LF HP primary note and complete 220-LF canonical CS note were freshly read; the complete 344-LF prior CS independent review was also read. The 218-LF raw CS author is bound byte-for-byte to the canonical object by deleting exactly the declared adoption-banner line and one blank line after its second LF. This reversible binding was executed and checked, so the canonical reading covers that unchanged mathematical body. It does not turn its author into an independent reviewer.

The CL metadata builder was hashed as a frozen administrative input and was not executed or represented as a mathematical proof. The current review did not newly retrieve or audit the complete ancestor papers, programs or reviews cited by HP or CS. HP's signed switching identity was reconstructed at the exact stated finite scope, and the full CS review was checked for the tail interface actually invoked here. Those source-depth boundaries are recorded rather than silently expanded.

The eight frozen inputs, including the author freeze itself, match their supplied byte lengths, LF counts and SHA-256 values; all eight Git object hashes were independently computed. The seven objects bound inside that freeze were independently asserted equal to the manifest. The CS banner relation and absence of unexpected control characters in the author text were checked computationally. All Python used `uv run --no-project python -B`. No numerical current search or truncated current enumeration was needed for this review; the normalization and finite-comb calculations above are exact analytic reconstructions.

The proved addition is a same-original-law conditional likelihood martingale, its exact hard and erasure decompositions, a precise one-pin curvature reduction, and a finite critical-parameter obstruction to a componentwise constant likelihood budget. The sign needed for the aggregate absorption, a scale-uniform erasure budget, hard-strip recovery, microscopic-plane CP17, a positive Binder amplitude and the complete non-Gaussian conformal scaling limit remain open. This PASS does not promote any of those missing statements to a theorem. Only this new review directory was written; no author, peer, old frozen artifact, repository path or Forum object was changed.
