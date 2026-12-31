# B53 independent review: whole-cut FK identity and fresh-RI pivotal bound

Reviewer: /root/batch45_review_recovery, unit Ising 3.3.10. This is the sole new review by this reviewer of the B53 frozen object below. Verdict: **scoped PASS; 0 mathematical R1 findings**. The original non-Gaussian conformal-limit problem and the macroscopic critical-geometry input remain OPEN.

## R0. Exact object, actual intake, independence

Reviewed object: Git blob 0eef8bd9e09edaf19c7d22c2b10b890a1ec87062 in TheorySwampland/ising-model; 13,678 UTF-8 bytes, 13,678 characters, 155 LF; SHA256 770c8aec4bd6a90648d34be523dfc9253d10b6cf28a4ef69398ed701cddad7e0. Title: Whole-cut FK severing identity and an exact fresh-RI pivotal-capacity lower bound. Scope is its complete C0-C9, equations C3-C8, and every unnumbered definition, calculation, example, limit qualification and source/formation paragraph.

I actually fetched and read the entire original 155-LF text at 2026-10-13 04:33:19 UTC; the exact byte identity was independently computed from that returned text. Independent reconstruction was completed at 2026-10-13 04:36:40 UTC. No root judgment was used as a substitute for reconstruction. The invitation reported the author's 04:28:12 self-reading; that is the author's reported act, not an act witnessed or inherited by me.

I did not read, advise on, discuss or form this B53 candidate before its frozen invitation. I am the formation author of the separate earlier finite pair-FK object and ladder counterexample, and of the separate coefficient-one thermal compensation note. Those objects do not constitute B53 independent votes; my authorship of them is disclosed. I gave no whole-cut or pivotal-bound advice to this author or root. Root and critical_profile_quantitative are formation-side on B53 and have zero independent votes on it. This review evaluates this new object afresh; no earlier review vote is inherited.

No candidate change is requested. I did not modify its blob, any earlier frozen object, any branch, any other unit, shared navigation, or the Forum. This review records my judgment; future root or author acceptance is not prefilled.

## R1. Finite source and exact closed-edge conditioning: C1-C2

Fix the supplied finite graph H, deterministic cut C and nonnegative z vanishing on C. In zero field, independently assigning a fair Ising sign to every free FK cluster makes the conditional second moment of U equal to A, the sum of squared cluster source masses. Thus G_H(z,z)=phi_H(A).

Let E_C be all edges incident to C. On B_C={omega_e=0 for every e in E_C}, each cut vertex is isolated. The factor 2^{|C|} from those isolated clusters and all incident closed-edge weights are independent of the remaining edge configuration. After cancellation against the normalizer, the restriction is precisely free q=2 FK on H-C, with all original retained couplings. Consequently G_{H-C}(z,z)=phi_H(T_C | B_C). There is no hidden wired boundary or conditioning of the spin source.

B_C has strictly positive probability because all couplings are finite, hence all p_e<1, and the all-closed finite configuration has positive weight. Zero-coupling edges are deterministic closed edges and cause no division problem. Disconnected graphs and isolated vertices obey exactly the same factorization.

I checked the parameter convention: the Ising weight exp(kappa sigma_x sigma_y) is, up to a spin-independent factor, the q=2 Potts weight with J=2 kappa. Therefore p=1-exp(-2 kappa) is correct. This conditioning argument is finite; no positive probability for an infinite closed-cut event is assumed.

## R2. Identity, signs, ordered pairs and degeneracies: C3

Adding and subtracting phi_H(T_C) gives
\[
d_C^H(z)=\phi_H(A-T_C)
+\phi_H(T_C)-\frac{\phi_H(T_C1_{B_C})}{\phi_H(B_C)}
=\phi_H(A-T_C)-\frac{\operatorname{Cov}_{\phi_H}(T_C,1_{B_C})}{\phi_H(B_C)}.
\]
This reconstructs C3 with its displayed minus sign and denominator.

Within each original cluster, the retained pieces have nonnegative masses a_i and retain all its source mass because z_C=0. Its contribution to A-T_C is 2 sum_{i<j}a_i a_j. Thus the first term is nonnegative pointwise. T_C is increasing: changing an incident-cut edge has no effect, while opening a retained edge either does nothing or merges two masses, adding their product twice. B_C is decreasing. Applying finite FK positive association to T_C and -1_{B_C} proves Cov(T_C,1_{B_C})<=0. Thus the second term is independently nonnegative; the argument does not merely recover their nonnegative sum.

Expanding both squared cluster masses gives the ordered-pair expression C4. Restricted connectivity implies original connectivity, so the difference of indicators is exactly the indicated severing event. An ordered pair x=y has a zero contribution, since a retained point is connected to itself by the zero-length path. There is no missing factor of 2: both (x,y) and (y,x) are present.

Algebraic C3 still holds for signed sources, but the two positivity proofs need nonnegative masses. The candidate makes that boundary explicit. For C empty, B_C is certain and A=T_C. For zero source or C=V, all masses vanish. For a single nonzero retained source, A=T_C is the constant squared source, the covariance term vanishes, and loss is zero, as required by sigma_x^2=1. Retained source pairs in originally different components contribute zero to severing. These checks agree with the formulas.

As an additional finite check, on the three-vertex path x-c-y with C={c} and source only at x,y, T_C is deterministic and the covariance term vanishes. C3 reduces to the exact variance loss 2 z_x z_y G_H(x,y), supplied by the sole original-connectivity event. This verifies the normalizations in a nontrivial cut case without a translation-invariance assumption.

## R3. Fresh increment and cut-dependent source: C4

The order is essential and is correctly respected. For each fixed realized C=I intersect V, first substitute z=w 1_{V\C} into the deterministic identity. The conditional FK sample retains the original law phi_H and is independent of I, given the past. Only then average over the increment and exchange finite sums/expectations. Expanding C4 yields C5 with the two endpoint-vacancy indicators and the fixed weights w_x w_y.

This does not average a cut-dependent observable under a falsely cut-conditioned FK law. It also does not identify a law inside an already explored increment with a fresh RI law. When H and w depend on the past, the proof applies conditional on their realized values and uses the stated independent next increment. Arbitrary previously updated finite induced graphs are therefore permitted. The source coefficients are observable weights, not external magnetic fields.

The RI process is ambient full-lattice RI. It is never replaced by interlacements on the finite graph H. All finite sums are nonnegative and bounded, so their exchange here requires no unproved integrability assertion.

## R4. Internal pivotal event and capacity difference: C5-C6

For connected distinct x,y, every vertex in P_xy is internal and its deletion alone disconnects x and y in the sampled finite open graph. If the increment avoids the endpoints and hits any such vertex, deleting the entire increment also disconnects them: further deletions cannot recreate a path. Pivotal hitting is therefore a sufficient severing event.

With E={x,y} and finite P=P_xy, the exact event equality is
\[
\{I\cap E=\varnothing,\ I\cap P\ne\varnothing\}
=\{I\cap E=\varnothing\}\setminus\{I\cap(E\cup P)=\varnothing\}.
\]
Applying the declared original avoidance law gives exactly
\[
e^{-u\operatorname{cap}_g(E)}
-e^{-u\operatorname{cap}_g(E\cup P)}.
\]
There is no independent-site approximation, missing endpoint-vacancy factor, or extra normalization factor. The law uses the stated g=(-Delta)^{-1} with rate one per directed nearest-neighbor edge throughout. P is frozen together with the independent FK configuration before applying that law. If P is empty the difference is exactly zero; if x,y are disconnected the explicit connectivity indicator in C7 removes their contribution. The diagonal is omitted consistently with C4.

Thus C7 is a valid finite lower bound on the supplied graph. I do not interpret it as an equality. In the four-open-edge square example, neither intermediate corner is an individual pivotal between opposite endpoints, but deleting both disconnects them. This is a valid positive-probability FK configuration for strictly positive finite couplings. It proves the omitted simultaneous-separator contribution exists at the deterministic finite level, without requiring an unsupported RI probability claim for that cut. Hitting an entire cluster or a high-potential set is not a replacement for the event proved here.

## R5. Free-box passage and expectation order: C7

Fix R first. The complete Gaussian is nonnegative and summable. For a fixed D and the same ambient increment I in every box, H_N=D intersect J_N and H_N\I exhaust D and D\I respectively. At each fixed retained pair, finite ferromagnetic correlation monotonicity gives increasing correlations to the adopted free-domain limits. Combining this with increasing pair-index sets and nonnegative weights proves separate convergence of the two quadratic forms to their stated infinite-domain values.

Their difference d_N therefore converges, even though it need not be monotone. Each form is bounded by (sum_x w_R(x))^2. In the original critical ambient model, the stronger uniform domination 0<=d_N<=V_R follows because d_N is a nonnegative retained-source loss and its first form is bounded by the ambient full-source form. Hence dominated convergence applies both for each conditional past/domain and after averaging a random past. No uniform N-versus-R rate, simultaneous limit exchange, or critical susceptibility summability is used.

Write A_N(D)=E_I d_N and B_N(D) for the finite C7 bound. For every N, 0<=B_N(D)<=A_N(D), while A_N(D) converges to E_I d_infinity. Taking scalar limsup yields C8. After averaging the past, E B_N<=E A_N and the latter expectations converge, giving
\[
E_{\mathrm{past},I}d_\infty\ \ge\ \limsup_N E_{\mathrm{past}}B_N(D).
\]
This uses the order printed in the candidate. It does not replace the right side by an expectation of a limsup, nor require B_N to converge or be monotone. All FK pivotal sets remain finite objects at their respective N. No assertion about convergence to a global infinite FK pivotal event is needed.

The adopted domain correlations are expressly the free induced-box limits. This matters: another infinite-domain state would need a separate identification, and the candidate acknowledges that interface.

For D equal to the surviving domain after a previous increment, the final source z_infinity is common to the total-cut and incremental responses. Their difference is G_E(z_infinity,z_infinity)-G_D(z_infinity,z_infinity)>=0. Thus the transfer to the original total response is pointwise valid by domain comparison. It does not compare local thermal responses on different graphs.

## R6. Claimed novelty, source intake and boundaries: C0, C8-C9

The object supplies a finite whole-cut identity, a sufficient fresh-RI pivotal-capacity bound, and a controlled finite-object limit. It does not prove a positive lower bound of order V_R. The source-pair-weighted capacity difference and the possible simultaneous-separator geometry remain unpaid. Nothing in the proof derives a critical exponent, local-response monotonicity, RI-level concavity, or inverse-covariance property.

The B51 “paid pre-increment pair-leading event” appears only as a status reference locating an unconverted input. I did not inspect or certify B51 in this review, and no B51 theorem is needed in the reconstructed C1-C7 proof. I am the author of the earlier 235-LF pair-FK object and had actually read its complete final original previously; I do not claim a new full reading of it here. Its pair response identity is not used as an unproved premise for C3. Its earlier author/reviewer acts add no votes on B53.

Primary source freshly reopened and actually read for this review: Grimmett, Correlation inequalities for the Potts model, arXiv:0901.1625v2, https://arxiv.org/pdf/0901.1625, displayed lines 0-505, completed 2026-10-13 04:34:00 UTC, web reference turn354view0. Section 2, lines 44-128, supplies the finite nonnegative, nonuniform-coupling setting, FK weights, independent cluster coloring, and the stated FKG interface. Theorem 3.5 and its proof, lines 162-342, supply the correlation-monotonicity interface; q=2 yields Ising. I do not claim reading the undisplayed final lines 506-526 or independently proving the general FKG theorem from its original 1971 paper. The finite closed-cut conditioning and all B53 calculations were reconstructed above.

The ordinary-RI avoidance identity in C4 is treated here as the explicitly stipulated, already normalized law of the original model. I verified every use and algebraic consequence in this object. I did not freshly audit a PPP construction, canonical section, or normalization conversion from another convention. Accordingly this review does not enlarge any earlier RI primary-source reading scope. The result is valid with precisely the avoidance law printed in C4.

## R7. Final scoped judgment

All C0-C9, all numbered and unnumbered statements, the finite degeneracies, the square omission example, the finite-to-free-domain passage, and the source/formation boundaries were examined. I found no mathematical R1 requiring a correction. **PASS** applies to these finite identities, sufficient bounds and stated limit transfers within their explicit hypotheses. It is not a completion certificate for the macroscopic critical input or the original non-Gaussian conformal scaling-limit problem.

This is one independent review. The new thermal compensation note remains a separate formation object and is not smuggled into the B53 proof. No author/root acceptance, publication, or future readback is asserted in this review.
