# Complete independent review of AV: annealed vacancies and variance collapse

Adopted in Ising 3.3.3, batch 64. Root read the complete author284/review148, both full ledgers/freezes, and CLK303/review163; current_six_degree_continuation supplies the complete independent review. Historical no-publication statements retain their frozen-stage meaning. [Exact frozen objects](../input/annealed-vacancy-intake/frozen-manuscripts.json).

2026-10-08 UTC. Ising 3.3.3. Reviewer: **current_six_degree_continuation**. **PASS; no required mathematical revision.** This review covers all of AV1–AV23? in the frozen author v1. The reviewer did not read or mathematically participate in the AV derivation before its author freeze. Earlier independent reviews of PD and PS do not constitute AV authorship. The author and source ledger attribute the new AV proof to review_native_initial_cost; root specified the subsequent checks without supplying a new AV proof step.

The reviewed author is `annealed-plane-vacancy/annealed-vacancy-comparison-and-variance-collapse.md`: **19,521 bytes / 284 LF**, SHA-256 **cc4ae3857d85f2f73899bb1c0d3f52fcae1d228cc047e4160638e199e77ac213**, Git blob **31cb47edfdf4ea05de4e0b85e5af24fa2b186188**. Its ledger and freeze were read completely and verified against the communicated identities. All 17 objects in the author freeze match; all 15 copied sources are byte-identical to their declared originals. None was changed.

The result is an exact comparison with an explicitly different annealed mask, together with an annealed variance bound conditional on the original Binder deficit being small. Its remaining large-dose mean is not estimated. In particular, this review does not promote AV23?'s two unproved zero-tail statements to conclusions.

## 1. The two finite mask laws and the direction of comparison: AV1–AV6

The normalized partition is essential. For \(U\ni i\), summing the fair reference spin at \(i\) gives
\[
\bar Z_U/\bar Z_{U\setminus\{i\}}
=E^{\mathrm f}_{U\setminus\{i\}}
\cosh\Big(\sum_{j\in U\setminus\{i\}}J_{ij}\sigma_j\Big).
\]
The factor \(2\) in the spin sum cancels \(1/2\) from the normalized reference. The interaction sum has absolute value at most \(L\), so the ratio lies in \([1,\cosh L]\). This proves AV3 and, by finitely many deletions, \(K_L^{-|B|}\le R_V(B)\le1\). There is no unnormalized-partition substitution.

For the independent law, the odds of deleting \(i\) are \(r_i=\alpha q_i\). Reweighting by \(R_V(B)\) multiplies these odds by exactly
\(\bar Z_{V\setminus(A\cup\{i\})}/\bar Z_{V\setminus A}\).
Thus every annealed full conditional has deletion probability between
\[
a_i=\frac{r_i}{K_L+r_i},\qquad b_i=\frac{r_i}{1+r_i}.
\]
Conditioning on only an initial segment of flags averages the full conditional by the tower property, and preserves these deterministic bounds. With an enumeration of \(I\), generate the annealed next flag using its actual sequential conditional and a new independent uniform \(U_i\). The events \(U_i\le a_i\) and \(U_i\le b_i\) give independent lower and upper Bernoulli masks on this same construction. They sandwich the annealed flag coordinatewise, regardless of its dependence on previous flags. This proves AV5 without association of the mask. Zero \(r_i\) gives three zero flags and causes no division.

For nonnegative \(c,d\), deleting further vertices removes nonnegative summands and decreases each surviving two-point function by zero-field GKS. Equivalently, cut incident couplings on a common graph and set the removed source coefficients to zero. Therefore \(C_B(c,d)\) decreases with \(B\). The more deleted independent mask at dose \(\alpha\) has the smaller covariance, so the correct direction is
\[
\mathcal D_{\alpha,V}\le\mathcal A_{\alpha,V}
\le\mathcal D_{\alpha/K_L,V}.
\]
This comparison permits arbitrary eligible \(I\), finite activities, and overlapping positive sources. Reflection and \(r_i\le1\) have not been used.

## 2. The actual annealed spin model and its pair representation: AV7–AV11

Under the three-valued product reference, specifying the zero set \(B\) leaves probability \(\Pi_\alpha(B)\) times a fair-spin reference on \(V\setminus B\). The interaction with a zero spin vanishes. Summing that reference proves
\[
\Xi=\sum_B\Pi_\alpha(B)\bar Z_{V\setminus B},\qquad
\mathbb P(B)=\widehat\Pi_{\alpha,V}(B),\qquad
S|_{V\setminus B}\mid B\sim\mu^{\mathrm f}_{V\setminus B}.
\]
This is the actual joint law used below. It is a mixture of zero-field deleted-domain laws, and is not a hard-pin posterior with fields. Global spin flip gives all linear conditional means zero.

For \(0<r_i\le1\), write \(K_i=-\tfrac12\log r_i\ge0\). A pair with internal weight \(e^{K_i\tau_i\tau_i'}\) gives
\[
\mathbb P(S_i=1)=\mathbb P(S_i=-1)
=\frac{e^{K_i}}{2e^{K_i}+2e^{-K_i}}
=\frac1{2(1+r_i)},\qquad
\mathbb P(S_i=0)=\frac{2e^{-K_i}}{2e^{K_i}+2e^{-K_i}}
=\frac{r_i}{1+r_i}.
\]
The two opposite configurations contribute the factor \(2\) to the latter numerator. Under the uniform two-spin reference the internal partition is \(\cosh K_i\). It follows that the expanded normalized Ising partition is exactly \(\Xi\prod_i\cosh K_i\), whose extra factor cancels from observables.

Expanding \(J_{ij}S_iS_j\) gives four interactions \(J_{ij}/4\) when both sites are paired, two \(J_{ij}/2\) when only one is paired, and \(J_{ij}\) for two ordinary sites. Hence AV11 is a genuine pair-ferromagnetic Ising interaction for the stated range. A source \(f_iS_i\) has coefficients \(f_i/2,f_i/2\) on a pair. This retains plane-supported source terms and every subsequent collision of physical labels. At \(r_i=1\), the internal edge is simply zero. At \(r_i=0\), the single-spin definition is exact and agrees with the aligned-pair limit. Nothing here supplies a ferromagnetic realization for \(r_i>1\).

## 3. The fourth-clock input and the finite variance identity: AV12–AV15

The complete 303-LF CLK primary and its complete 163-LF review were freshly read. I independently reconstructed the finite comparison actually needed, rather than taking the earlier PASS as a premise. On the matched-parity half-angle group, the map \((a,b)\mapsto(\pi(a+b)/4,\pi(a-b)/4)\) has exactly two preimages per vertex. A product of character sums and differences therefore integrates to a parity-class sum of squares with factor \(2^m(-1)^r/32^{|V|}\). For odd \(r\), inversion within each parity class makes the inner sum zero; for even \(r\), its sign is positive. This applies to arbitrary integer charges and repetitions.

For finite \(J\ge|\kappa|\), the normalized two-clock comparison keeps the product of the two distinct partition functions. Its exponent splits with nonnegative coefficients \(J_e+\kappa_e\) and \(J_e-\kappa_e\) in front of the character sums and differences. Absolute convergence on the finite state space justifies the expansion. Thus
\( |\langle f_q\rangle_\kappa^{\rm clk}|\le\langle f_q\rangle_J^{\rm clk}\).
The exact two-Ising-replica identity for the all-plus four-charge character is \(F_{+,L}=-U_L/2\), including all physical coincidences. It proves
\[
|U_\kappa(x_1,x_2,x_3,x_4)|\le-U_J(x_1,x_2,x_3,x_4).
\]
Consequently the finite fourth deficit is nonnegative and increases with nonnegative pair couplings. The graph need not be cubic, planar, or of bounded degree, and its finite internal couplings need not be bounded by \(\beta_c\). No general-order cumulant monotonicity or unread original Ginibre formulation is needed.

This is precisely the range required for the twin graph. Keep its nonnegative split source fixed and increase only the finite internal couplings. At finite size, sending them to \(+\infty\) suppresses every unequal pair. The aligned configurations biject with original spin configurations, the four physical interactions sum back to \(J_{ij}\), and the two source halves sum back to \(f_i\). The common leading exponential factors cancel before taking normalized moments. Bounded finite observables pass to this limit. It follows that
\(0\le D_{\rm ann}(f)\le D_\varnothing(f)\).
For a fixed \(B\), the same comparison first cuts the incident edges and keeps zero coefficients at deleted sites. Adding the omitted nonnegative four-source terms afterwards gives \(0\le D_B(f)\le D_\varnothing(f)\). This explicitly accounts for deleted-site and repeated-label contributions.

Let \(m=E_{\widehat\Pi}V_B(f)\). From the exact conditional spin law,
\[
D_{\rm ann}(f)
=3m^2-E_{\widehat\Pi}\big(3V_B(f)^2-D_B(f)\big)
=E_{\widehat\Pi}D_B(f)-3\operatorname{Var}_{\widehat\Pi}(V_B(f)).
\]
The square \(m^2\) must be outside the mask expectation. This proves AV14 with its sign and coefficient \(3\), and then
\[
0\le3\operatorname{Var}_{\widehat\Pi}(V_B(f))
=E_{\widehat\Pi}D_B(f)-D_{\rm ann}(f)
\le D_\varnothing(f).
\]
This is an annealed-mask variance, not an independent-mask variance. The zero source and empty-mask case satisfy the identity exactly.

## 4. Free-volume, source and complete-mask limits: AV16–AV17

Fix \(R\) first and keep the original infinite-state \(q\) and deterministic coefficients in all boxes. With a finite eligible set \(I\), each \(R_V(B)\) is a finite product of reciprocal local cosh expectations in successively deleted free graphs. Canonical ferromagnetic free limits give convergence of these bounded local observables. Each denominator is at least one, and each product stays in \([K_L^{-|B|},1]\). This establishes \(R(B)\) without an infinite partition function. Different finite deletion orders give the same finite quotient and therefore the same limit.

For \(f\ge0\) with \(W=\sum f_x<\infty\), the bound \(|X_{f,V\setminus B}|\le W\) is uniform in both volume and deleted set. If \(\epsilon=\sum_{\rm tail}f_x\), source truncation changes second and fourth moments by at most \(2W\epsilon\) and \(4W^3\epsilon\). The finite family of mask probabilities has a positive limiting normalizer. Hence the free limit and removal of the summable source cutoff pass the entire identity, not merely its individual cylinder events.

For full countable \(I=P\), \(\sum_i\pi_i\le\alpha\sum_iq_i<\infty\), so the independent mask is finite almost surely. Also
\[
\Pi(\varnothing)=\prod_i(1+\alpha q_i)^{-1}>0
\]
because \(\sum_i\log(1+\alpha q_i)<\infty\). Thus \(E_\Pi R(B)\ge\Pi(\varnothing)>0\), making AV17 an actual probability on the countable collection of finite subsets.

On the common independent-flag construction, \(B_n=B\cap I_n\) eventually equals \(B\) almost surely. In particular both the reweight \(R(B_n)\) and every bounded function of the output mask converge, with uniform bound \(R\le1\). The normalizers converge to a positive value. More concretely, before division the error in any bounded mask test is bounded by a constant times \(\Pi(B\not\subset I_n)\); the extra normalizer error obeys the same estimate. This proves total variation convergence of the annealed finite-window masks at fixed \(R,\alpha\).

After the outer free limit, every finite \(B\) has the same canonical conditional kernel \(\mu^{\mathrm f}_{\mathbb Z^3\setminus B}\). Mixtures using this common kernel inherit mask total variation convergence. This does not assert total variation convergence of full finite-volume spin fields to an infinite field. The \(W^2,W^4\) bounds then pass AV14–AV15 and, for summable nonnegative \(c,d\), AV6. Each finite twin representation is used before these limits. No infinite inhomogeneous pair-graph uniqueness theorem or uniform-in-\(R\) lower bound on the mask normalizer is required.

## 5. Original normalization and reflection constants: AV18–AV21

The original source is \(w_R\), its original variance remains \(V_R\), and the original Binder convention is
\(\delta_R=D_\varnothing(w_R)/(2V_R^2)\).
I checked this directly in UE's normalization and checked the same-plane calibration in PD16–PD17, with its QT source interface. In particular
\[
\lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R,\qquad
q_R^*\le CR^{-1/2},\qquad\sum_iq_{R,i}<\infty.
\]
These are on the existing SQ list. The full Gaussian plane is not silently exchanged for a compact patch or a bounded-height bulk profile.

Dividing the finite variance identity by \(2V_R^2\), with \(v_B=V_B(w_R)/V_R\), gives precisely
\[
d_{{\rm ann},R}=E_{\widehat\Pi}d_B-\frac32\operatorname{Var}_{\widehat\Pi}(v_B),\qquad
\operatorname{Var}_{\widehat\Pi}(v_B)\le\frac23\delta_R.
\]
The coefficient \(2/3\) is correct; replacing the original normalization by \(V_B\) would be a different claim. GKS supplies \(0\le v_B\le1\). For each fixed \(A<\infty\), \(Aq_R^*\le1\) on an eventual SQ tail, uniformly for \(0\le\alpha\le A\). AV20 follows on a hypothesized same-list Binder-vanishing sublist. It proves neither that such a sublist exists nor an all-dose ferromagnetic statement at fixed \(R\).

For AV21, every realized \(B\subset P\) is invariant under reflection, and the canonical deleted free state has equal left and right variances. Thus, for \(Z=Z_R\),
\[
C_B=\tfrac12V_B(Z+\theta Z)-V_B(Z).
\]
The strict half-space support matters: \(Z\) and \(\theta Z\) have disjoint sources, so both \(Z\) and \(Z+\theta Z\) are coefficientwise bounded by \(Cw_R/\sqrt{V_R}\), with no extra factor \(2\). Nonnegative original fourth kernels bound each of their original deficits by \(2C^4\delta_R\). AV15 gives variance at most \(2C^4\delta_R/3\) for each of the two \(V_B\)'s. Applying the centered \(L^2\) triangle inequality, with coefficients \(1/2\) and \(-1\), gives
\[
\sqrt{\operatorname{Var}_{\widehat\Pi}(C_B)}
\le\frac32\sqrt{\frac23C^4\delta_R},\qquad
\operatorname{Var}_{\widehat\Pi}(C_B)\le\frac32C^4\delta_R.
\]
The reported constant is therefore valid. This says concentration around its annealed mean; it neither computes that mean nor changes the mask law.

## 6. What AV22–AV23? do and do not close

For exactly this positive reflected target, AV6 gives
\(\mathcal D_R(\alpha)\le\mathcal A_R(\alpha)\le\mathcal D_R(\alpha/K_L)\)
at every finite dose, independently of the twin representation range. The independent screen decreases in dose by the shared flag coupling and GKS. Applying the sandwich at \(M\), taking the scale limsup, and only then sending \(M\to\infty\) proves equivalence of the two displayed zero-tail statements. No exchange of limits is made. In fact the two bounding independent-screen tails have the same limit under the constant dose rescaling; no separate annealed association or monotonicity is needed for this argument.

At each fixed dose, the eventual SQ tail lies in the ferromagnetic twin range, so this screen comparison and the conditional small-Binder variance bounds coexist. However, a random variable can concentrate at a positive deterministic value. AV15, AV20 and AV21 give no lower dose-response loss and do not bound the large-dose annealed mean. AV23?'s zero remains unproved. There is also no claimed independent-mask variance collapse, native-current law identification, positive Binder amplitude, unique full-scale normalization, or conformal-limit theorem.

## 7. Actual source depth and final disposition

The author body 284 LF, ledger 366 LF and freeze 162 LF were read completely. CLK 303 LF and its complete review 163 LF were freshly read; only the self-contained finite fourth-order comparison is a non-elementary fourth-order premise. CLK's signed thermodynamic uniqueness and phase-identity sources are outside the AV deduction. No new general higher-cumulant assertion is imported.

PD 234 LF was freshly reread in addition to this reviewer's earlier complete independent PD review. One combined tool result truncated the end of PD and the beginning of the UE excerpt; a separate read of PD216–234 and UE1–38 repaired it. QT was freshly read at 1–158 and 230–374. Its intermediate trace passage and full upstream chain are not represented as newly audited here, and AV uses its plane calibration through PD, not a new trace theorem. UE was freshly read at 1–38 solely for the original source, SQ and deficit normalization; no UE high-strength recovery result is used. PS remains previously completely reviewed context, with no fresh whole-source audit or use of PS5b in the AV proof. The existing LQ ledger's two CLK binding entries were extracted and read; the whole 692-LF ledger was not freshly reread.

The immutable CLK bodies are retained at commit `29b0c25b8764898bb24a2923ecec48dee1841edc`, as identified by the exact cached provenance records. This review rehashed those cached bytes and their original paths; it did not perform a new remote fetch or certify a new publication tree. Neither Forum summaries nor the peer15 intake are AV mathematical premises. No original Ginibre or full critical-continuity paper audit, numerical test, or finite-graph search is claimed in this review.

**Disposition: complete independent PASS for AV1–AV23? at exactly the stated finite, fixed-scale and scale-first scope.** The original author v1 and every earlier frozen file remain unchanged. Exact artifact identities, reader-specific ranges, and this review's separate freeze accompany this document.
