# Complete independent review of twin activity response and contact cancellation

Adopted in Ising 3.3.3, batch 67. Root's complete nonauthor VT review is distinguished from prior CA/PD/PS authorship and direction/contact-scope guidance. All author285/review162 and full source/freeze records were read. Historical no-publication statements refer to the frozen review stage. [Exact frozen objects](../input/twin-activity-intake/frozen-manuscripts.json).

2026-10-08 UTC. **Ising 3.3.3**. Reviewer: **root**. Mathematical author of the reviewed VT v1: **current_six_degree_continuation**.

**PASS for VT1–VT15, the complete fixed-scale countable-plane construction, the conditional implication in VT16?, and the exact finite calibration VT17–VT18. No mandatory mathematical revision was found.** VT16? itself is explicitly unproved. The manuscript proves an upper response budget and a compulsory local contact cancellation; it does not prove the lower response needed for mean-screen decay or solve the original conformal-limit problem.

## RVT1. Exact object, hypotheses and independence

I reviewed the entire 285-LF manuscript frozen at **2026-10-08 10:05:39.369014 UTC**: **19,667 bytes**, SHA-256 `d70d407f411554fb9280edf2d3cc2bd62740eb320a301cb6a0adc3fa1b5e7130`, Git blob `318c21a0c23902b3f3242205eca93d7eb59b30aa`. I also read the full 319-LF author source ledger and 203-LF freeze. All 22 listed objects, the receipt, and 20 original/source-copy pairs were checked; exact snapshots are retained separately. The new algebra below is my independent reconstruction after that freeze.

Root requested investigation of the activity response and emphasized the need to retain the microscopic strong-coupling contact. Root did not supply the VT displayed derivation or finite example before the author's freeze. Root is the author of antecedent CA and an author of earlier PD/PS contributions; those roles are not relabeled as independent reviews of those antecedents. This is a nonauthor review of the new VT argument. The author independently reviewed AV before deriving VT. The already published AV and CA each have their own complete independent reviews; their status is not a substitute for the present proof audit.

The finite hypotheses are a zero-field finite pair ferromagnet, arbitrary nonnegative source coefficients including eligible-site sources, activities in [0,1], and a uniform incident-coupling sum L at eligible physical sites. The fixed-scale extension uses the actual critical free state, a countable plane with summable precision, summable positive sources, and a bounded dose interval satisfying Aq*≤1. The SQ conclusion uses exactly the prescribed Gaussian envelope and plane normalization.

## RVT2. Forced-site partitions and the two actual branches: VT1–VT4

At the chosen eligible site i the reference measure is the convex combination of an ordinary fair spin, of weight 1/(1+r_i), and a vacancy, of weight r_i/(1+r_i). Summing the ordinary spin contributes cosh H_i, including its factor 1/2. Thus

\[
\Xi_{\mathbf r}=\frac{\Xi_i^++r_i\Xi_i^-}{1+r_i},\qquad
\frac{\Xi_i^+}{\Xi_i^-}=E_{\mu_i^-}\cosh H_i.
\]

The minus model deletes i and its incident interactions. It retains the original three-valued references at every other eligible site. Since |H_i|≤L, the ratio varrho_i belongs to [sech L,1]. Neither forced partition nor either forced law depends on r_i. Conditioning the full law on occupancy gives exactly the normalized plus law, and conditioning on vacancy gives exactly the normalized minus law. Its occupancy probability is u_i=(1+r_i varrho_i)^{-1}.

All means of linear sources vanish by global spin flip. The minus source has zero coefficient contribution at i through S_i=0, so the same observable is well-defined on both branches. Their covariance mixture is A_i^-+u_i(A_i^+-A_i^-). The activities of the other sites have not been independently reweighted or held at an artificially fixed outside-mask law. In particular, varrho_i is a ratio of two annealed partitions; it is not the random-mask cavity ratio used in CA before averaging. This distinction is respected throughout VT.

## RVT3. Ordinary-site deletion, repeated labels and endpoint bounds: VT5–VT7

Split every other eligible site with positive activity into AV's two twins. All internal couplings -log(r_j)/2 are finite and nonnegative. Physical edges become the appropriate J/2 or J/4 edges, while each source coefficient at a split site is divided by two. The chosen site i remains an ordinary vertex in the plus graph. Removing that one ordinary vertex gives exactly the expanded minus graph with all other references unchanged.

For distinct surviving physical labels x,y, zero-field spin flip gives

\[
E[\sigma_x\mid\sigma_i]=G(x,i)\sigma_i,
\qquad E[\sigma_x\sigma_y\mid\sigma_i]=G(x,y).
\]

Consequently the conditional covariance is G(x,y)-G(x,i)G(y,i). Applied on the surviving graph with the actual pin-induced fields, the established finite DSS covariance comparison bounds this by its free zero-field covariance. This proves the upper direction in VT5. GKS supplies the lower direction. If a label is i, zero extension makes the upper bound an equality, also when both labels are i. If x=y≠i, the deletion difference is zero. These cases exhaust all physical coincidences.

Positive summation on the expanded graph yields 0≤Delta_i≤F_i^{c,+}F_i^{d,+}; no source-on-plane exception is required. Increasing every remaining internal twin coupling to infinity is a finite-volume GKS comparison. Its normalized limit identifies each pair and recovers the original graph with its original source. It therefore proves the original endpoint envelope for each F_i^{c,+}. Occupancy disintegration separately gives F_i^c=u_iF_i^{c,+}. No bounded-degree assumption on the expanded graph is needed for this use of DSS or GKS.

## RVT4. Coordinate derivative, full dose derivative and mask score: VT8–VT9

At fixed other activities, only u_i depends on r_i in the two-branch expression, with derivative -varrho_i u_i^2. Thus

\[
-\partial_{r_i}\mathcal A_{\mathbf r}
=\varrho_i u_i^2\Delta_i.
\]

On the ray r_i=alpha q_i the ordinary chain rule sums q_i times these coordinate derivatives. Other-activity dependence of the forced quantities is already accounted for by their own coordinate terms; it must not be added again to the i-th partial derivative. The identity 1-u_i=r_i varrho_i u_i then gives both expressions in VT9, including their constants.

For a finite eligible set the mask law has weights proportional to alpha^{|B|}(product over B of q_i) times the normalized free partition on the actual complement. The rational-mask denominators cancel from the normalized law. Differentiating this finite normalized sum gives alpha A'_alpha=Cov(C_B,|B|), with C_B the true deleted-domain covariance. This is the annealed mask score, not the derivative under the original independent mask. Zero-precision sites have zero vacancy probability and contribute no score term.

## RVT5. The two factors of two and the compulsory contact: VT10–VT12

In the full finite twin representation, exchange of the twins at i preserves the Hamiltonian and both split sources. Hence E[X_c tau_i]=E[X_c tau_i']=F_i^c. Global spin flip gives zero means. With T_i=tau_i tau_i', the fourth-cumulant formula is

\[
\operatorname{Cov}(X_cX_d,T_i)
=2F_i^cF_i^d-\mathcal K_i.
\]

This is an algebraic cumulant identity, valid even when a source includes one or both of those same physical labels. Occupancy is equivalent to T_i=1; vacancy to T_i=-1. The covariance of an observable with that binary variable is twice u_i(1-u_i) times the difference of its two conditional means. Substitution gives exactly VT10.

Differentiating the internal coupling K_i=-log(alpha q_i)/2 supplies the other factor, dK_i/dalpha=-1/(2alpha). This proves VT11 and independently checks the sign and normalization of the direct forced-site derivative. The resulting subtracted contact is

\[
D_i:=F_i^cF_i^d-\tfrac12\mathcal K_i
=r_i\varrho_i u_i^2\Delta_i\ge0.
\]

The ordinary-site comparison gives Delta_i≤F_i^{c,+}F_i^{d,+}. Using F_i^c=u_iF_i^{c,+} therefore yields

\[
0\le D_i\le r_i\varrho_i F_i^cF_i^d
\le r_iF_i^cF_i^d.
\]

It follows that 2(1-r_i)F_i^cF_i^d≤Kcal_i≤2F_i^cF_i^d, exactly VT12. Here Kcal denotes the manuscript's fourth-cumulant deficit, not the internal coupling. The independently established finite CLK all-label fourth inequality also gives its nonnegativity. No higher-order monotonicity or arbitrary-spectator inequality enters. Small activity makes the contact close to twice the two-point product, so its cancellation has the leading size required by the exact response.

## RVT6. Bounds and the zero-activity endpoint: VT13–VT14

From varrho_i≥sech L and u_i≥1/2 one obtains the lower multiplier (sech L)/4 in front of the unestimated sum of q_i Delta_i. From varrho_i,u_i≤1 and the original endpoint envelopes one obtains the deterministic upper budget B_q. This proves both bounds in VT13 without changing the actual response or dropping its slack.

At alpha=0 the forced plus model is the original graph and the forced minus model is that graph with i deleted. The right derivative of the finite mixture is therefore exactly VT14. No infinite internal edge is used as an ordinary finite Ising coupling. A zero-precision site is simply retained as an ordinary spin and contributes zero. At the upper endpoint Aq*=1 all finite formulas extend continuously from within the interval; the three-valued model itself has a smooth finite partition expression there.

In the homogeneous infinite cubic graph the activity-zero forced quotient is the single-hole free-state ratio of CA, independent of i. This checks the factor rho against the earlier constant-dose calibration. It is a fixed-scale derivative statement; it does not differentiate an unproved scale-limit function.

## RVT7. Fixed-window outer passage and summable sources: Section 4

Keep the original infinite-state q,c,d fixed while taking free outer boxes. For finitely many eligible sites and finite source support, the annealed mixture is a finite sum over actual finite masks. Each conditional spin law is the free law on the corresponding deleted graph. AV's finite-hole passage gives all finite coefficients and local cavity expectations. The plus construction sets only q_i to zero; the minus construction uses the fixed base graph with i removed. Both preserve the same normalized spin-reference convention.

Because the relevant sums over masks are finite, their coefficients converge and their denominators remain positive uniformly on a compact activity interval. The bounded local cosh H_i observable has expectation at least one, so its reciprocal is also controlled. These facts give uniform convergence on that interval for each fixed-site forced quantity. For the source passage, the uniform bounds |X_c|≤||c||_1 and |X_d|≤||d||_1 control truncation under every actual finite-deletion law. Thus unbounded spatial support at fixed scale introduces no extra volume-dependent normalization.

## RVT8. Complete-mask convergence and the C1 passage: Section 4

Write Q=sum q_i<infinity. The independent empty-mask probability is the product of 1/(1+alpha q_i), at least exp(-AQ), uniformly over finite windows and alpha in [0,A]. The true deletion weight R(B) is in (0,1]; hence the annealed normalizer is bounded below by that empty-mask probability. Under the coupling B_n=B intersect I_n, the unweighted probability of a discrepancy is at most A times the omitted q mass.

On the event with no omitted vacancy, the finite-hole weight and the free spin kernel are exactly the same. Normalizing the two bounded weighted measures therefore bounds their total variation by a fixed-scale constant times the omitted q mass. This argument also applies to each fixed forced-plus and forced-minus model. It is a total-variation statement for the mask mixtures with their correct common finite-hole kernels; it does not compare a finite-volume full spin law with an infinite-volume full spin law in total variation.

Thus, for every fixed i, the forced quantities converge uniformly in dose after the complete-window passage. Each nonnegative derivative summand is bounded by q_i F_c^0(i)F_d^0(i), and

\[
\sum_iq_iF_c^0(i)F_d^0(i)
\le Q\,\|c\|_1\|d\|_1<\infty.
\]

Retain finitely many indices, use their uniform convergence, then bound the omitted indices by this deterministic summable series. This gives uniform convergence of the derivative series. Passing the identity A(alpha)-A(0)=-integral of the series proves that the limiting full-plane covariance is C1, with a right derivative at zero. Each fixed-index term is continuous, and the summable bound proves continuity of the sum. The manuscript does not require the empty-mask lower bound to remain uniform as R grows.

## RVT9. Infinite twin interpretation and the inseparable raw sums

The explicit extension from the actual annealed spin law is sufficient: at an occupied site both twins equal S_i; at a vacant site choose either opposite orientation independently with probability 1/2. The finite expanded Hamiltonian depends on the orientation only through S_i and T_i, so those orientations are indeed fair conditional on the complete three-valued configuration. This extension is the fixed-scale ordered limit of the finite representation. It makes no unproved uniqueness claim for a separate infinite inhomogeneous twin Gibbs model.

Bounded twin variables and summable sources permit passage of their moments and fourth cumulants. For alpha>0, VT10 bounds the already subtracted term by alpha q_i F_c^0(i)F_d^0(i). Therefore the full-plane version of VT11 is a convergent sum of those nonnegative differences. The two unweighted sums of products and fourth contacts are not separately asserted finite. This ordering is essential; it avoids an infinity-minus-infinity expression.

## RVT10. Unchanged SQ normalization and the conditional Riccati implication

For c_R≤C_c w_R/sqrt(V_R) and d_R≤C_d w_R/sqrt(V_R), the original potential envelope gives sup F_c^0≤C C_c lambda_R/sqrt(V_R), and similarly for d_R. Multiplication by sum q_R≤C R^3/lambda_R yields

\[
\mathcal B_{q_R}(c_R,d_R)
\le C C_cC_d\,\frac{R^3\lambda_R}{V_R}
\le C_0 C_cC_d.
\]

Together with q_R*≤C R^{-1/2}, this proves VT15 for every fixed bounded dose interval on its eventual SQ tail. The constant in the derivative upper bound does not grow with the interval; the point after which Aq_R*≤1 can depend on A. This statement needs no small-Binder assumption. It covers the stated Gaussian envelopes, not arbitrary Schwartz sources without such an envelope.

VT16? is presented as an additional assumption, with a strictly positive gamma independent of A and an error tending to zero uniformly over each fixed interval. If supplied, the already proved monotonicity, bounded initial covariance and uniform derivative bound give compactness on every bounded interval. Passing its integrated form shows that every subsequential mean satisfies -a'≥gamma a^2 almost everywhere. For positive a this integrates to a(alpha)≤a(0)/(1+gamma a(0)alpha); a zero value stays zero by nonnegative monotonicity. Subsequences attaining a fixed-dose limsup give the same upper bound without assuming uniqueness of the limiting mean.

Sending R first at fixed dose and then the dose to infinity gives a zero annealed mean tail. The established AV sandwich transfers it to the original independent screen, and CA refines the comparison at the calibrated dose s/rho. This is a correct conditional implication. Neither compactness nor the already proved upper derivative bound supplies its premise.

The exact slack decomposition is also correct: S_i=F_i^{c,+}F_i^{d,+}-Delta_i≥0, so the response is the weighted full-potential budget minus the weighted slack. No positive fraction of the former, and no lower comparison of that budget with A_R squared, is established. The review therefore leaves VT16? and the original recovery problem open.

## RVT11. Exact induced-cubic path calibration: VT17–VT18

The chosen vertex set consists of n disjoint three-vertex paths: the spacing of three in the second coordinate prevents unwanted nearest-neighbor edges. It is a legitimate finite induced subgraph of the cubic lattice at one fixed J>0. It is not the prescribed infinite critical graph or its original SQ Gaussian source.

For one path, the normalized occupied partition is cosh(J)^2 and the vacant partition is one. Thus varrho=sech(J)^2 and u=(1+r varrho)^{-1}. In the occupied branch the endpoint covariance is t^2, with t=tanh J, and each endpoint-to-center correlation is t. In the vacant branch the endpoint spins are independent. Independence across paths and the coefficients n^{-1/2} now give A=t^2 u and the product sum t^2 u^2. The derivative is q varrho t^2 u^2. From the exact contact identity, half of the contact sum is t^2[u^2-u(1-u)]=t^2u(2u-1). These reproduce all of VT17.

For the original two-endpoint source in one path, write Y=sigma_x+sigma_y and p=t^2. Then E Y^2=2(1+p), E Y^4=8(1+p), and

\[
3(EY^2)^2-EY^4=4(1+p)(1+3p).
\]

The normalized sum of n independent Y variables has the same variance and this fourth deficit divided by n. Division by twice its variance squared gives exactly the delta_n in VT18. Meanwhile, for fixed 0<r<1 and fixed J>0, u>1/2 and the contact sum stays strictly positive independently of n. As r tends to zero, its half-contact tends to the product sum, as required by the general identity. These calculations are exact analytic checks; no simulation or parameter scan was used.

This demonstrates why a small averaged-source fourth deficit alone cannot erase that unweighted contact trace in the general finite pair-Ising class. It neither disproves VT16? nor gives a counterexample to the original critical scaling-limit conjecture. Both limitations are explicit in the manuscript.

## RVT12. Sources, retained reading scopes and final decision

For this review I freshly read all of VT285, its ledger319 and freeze203. I retain actual complete prior reads of AV284/ledger366/freeze162 and independent AV148/ledger476/freeze274; CA348/ledger215/freeze132 and independent CA320/ledger588/freeze209; finite CLK303 and its complete review163; PD234 and complete review285/ledger323; PS162 and its complete frozen independent review139; and QT374 with complete independent QTR300. All 20 source copies declared by VT were independently rechecked against their original bytes. Retained reading is not represented as another fresh remote fetch or a new recursive audit of every ancestor.

The main published antecedents are [AV, batch64](https://github.com/TheorySwampland/ising-model/commit/540de4fb2558ecc9e31bb53c843087e7de01a8b0), [CA, batch65](https://github.com/TheorySwampland/ising-model/commit/afd9d8302e086817aa26ab05be7eeca040e4d7e2), and [PD, batch61](https://github.com/TheorySwampland/ising-model/commit/f25a5e38b935f20502377a2b375220786aa8ff9a). The finite CLK proof and complete review are bound to the identified source objects at commit `29b0c25b8764898bb24a2923ecec48dee1841edc`. Their all-physical-label finite result is the only fourth-order sign input here.

For [DSS v3](https://arxiv.org/html/2107.09243v3), root's actual earlier primary reading covered the finite theorem assumptions and Corollary 1.3 statement at renderer 45–82, the entire finite Theorem 1.1 proof including Lemma 2.1 at 115–262, and both derivative/pinning proofs of Corollary 1.3 at 263–286. The exact original scope record is copied into this review. Its capture is a saved tool-return record, not the complete original paper. No new whole-paper read or use of the separately calibrated alternative Appendix-C normalization is claimed. Finite GKS and the already established critical free-state/finite-hole interface remain stated antecedents; no new general higher-cumulant, spectator or Gaussian Schur theorem is assumed.

The review itself introduced no change to the author's frozen manuscript, source files, other units, or earlier reviews. Snapshot and identity scripts do not perform a numerical experiment. Independent reconstruction found no mandatory correction. Adoption may preserve the exact mathematical body with a separate status banner, while retaining the nonauthor role and the scope qualifications above.

**Accepted:** the actual forced-site response, local twin-contact cancellation, complete fixed-R C1 passage, bounded-dose SQ upper response budget, and finite path calibration. **Not proved:** VT16?, the R-first mean-screen zero tail, native/hard recovery, original positive Binder amplitude, or the fixed-power all-real-mesh non-Gaussian conformal limit.
