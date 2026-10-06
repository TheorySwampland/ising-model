# Independent review of the two transport adoption audits

Research date: 2026-10-06 UTC. Reviewer: radial_batch16, independent unit 3.3.2. Root requested this additional review after the reflected two-current screen was reconstructed. All six texts below were read completely. No peer manuscript, old own-unit manuscript, or repository file was edited.

## 1. Verdict and exact scope

The bounded contact certificate and its source-resolved refinement pass independent reconstruction under the finite zero-field ferromagnetic hypotheses stated in the two root audits. The adopted material supplies lower certificates for the original physical fourth deficit, including the stated finite-free-buffer stability. It does not supply a positive critical geometric witness or establish the original non-Gaussian conformal limit.

The six complete readings are:

* Root, batch16-root-review-contact-transport.md.
* Root, batch16-root-review-source-resolved-transport.md.
* Pro author, contact-transport-certificate.md, blob bfe5613b2dc818fcaaf2b84bb9a2b4dcacec10a8.
* Its self-review, blob 11d8bead5d852c8813e18cd4a4cd4a97d0a51260.
* Pro author, source-resolved-contact-transport.md, blob ac0804da424816db22c3ac549c8279f7d3c612ee.
* Its self-review, blob 5ec420b1975427de59fd5c88354804463ced1cda.

The first pair of peer texts is pinned to the batch input ddff5bbf64b1068af6b1abfe727342a64bf02927; the latter pair was added at 03a9bfc31af54729b01497f79235d6822eb4cde6. The companion ledger records exact byte identities of all six local copies. The checker implementations and their reported fixture outputs were not independently executed or adopted as numerical evidence.

## 2. Common-source subcoupling and finite dual

Write Q for the vertex-set law of the complete marked component in one sourced current plus one vacuum current, with the actual pair-source weights w_a w_b G_ab/V. With delta=(3V^2-E M_w^4)/(2V^2), the finite component decomposition gives a disjoint subcoupling nu of mass 1-delta and marginal Q(S)V_(H minus S)/V. The deleted numerator is the variance of the restricted source in the genuinely deleted free graph. GKS makes this marginal no larger than Q. Its residual r has mass delta, so nu+r tensor r/delta is a true coupling with contact at most delta. At delta=0 use nu itself.

The transport optimization has finite support. A maximizing avoiding flow exists by compactness; the residual reachable-set cut proves the max-flow identity for real capacities without an algorithm-termination premise. Capacity two on each allowed middle edge exceeds the total unit flow and excludes such edges from a minimum cut. Consequently

\[
\mathfrak d(Q)=\max_{\mathcal A}
   [Q(\mathcal A)-Q(\mathcal N(\mathcal A))]\le\delta,
\]

where N is the disjointness neighborhood. Completing an optimal avoiding flow cannot put positive residual mass on an allowed pair, since that pair would admit more flow.

The intersecting-family reduction was checked separately. If F=A minus N(A), then F is pairwise intersecting and N(F) is contained in N(A) minus A. Thus the Hall objective for F is at least that for A. The three-valued witness 1_F-1_N(F) is admissible on every disjoint pair and attains that objective. No common vertex for F is required. The bounded-dual estimate costs twice probability TV; the two-singleton law attains this factor.

Certified observations may discard contacts, but every declared observed contact must force original-set contact. In particular an empty observation may allow a self-pair. The source-mass relaxation is at most twice its mean: using only z+z'>1 as certified contact, Markov already gives this bound under a product coupling. The one-visit identity gives E Z_a<=sup_x F_x^2/V. The peer's critical O(1/N) conclusion has the required fixed nonnegative smooth compact source, a positive plateau, and the retained susceptibility/infrared bounds; it is not asserted for arbitrary N-dependent source shapes. It only rules out that count-only relaxation.

## 3. Source-resolved normalization and exact classes

For a feasible channel ab|cd, the unnormalized disjoint weight is

\[
\nu_{ab|cd}(S,T)=
\frac{B_{ab}(S)B_{cd}(T)Z_{H\setminus(S\cup T)}^2}
     {Z_H^2G_{ab}G_{cd}}.
\]

Here S and T are two disjoint complete marked components of the original total of the two physical currents. They are not the native component of one color apiece. All crossing counts vanish; the two exterior factors remain. This directly reconstructs the weight and its mass 1-p, with p=D_4/(2G_abG_cd). Summing T gives

\[
\nu_1(S)=Q_{ab}(S)G_{H\setminus S}(c,d)/G_{cd}\le Q_{ab}(S).
\]

A deleted repeated mark has zero value in this marked correlation convention. A feasible repeated source has G_aa=1 and its mark remains. Zero pair-correlation channels carry zero source mass; factorization over positive-coupling components makes their fourth cumulant zero, so no undefined channel is normalized.

The residual product completion gives c_ab|cd<=p before averaging. The rectangular Hall formula does not inherit the same-law intersecting-family reduction. The two source pairs must retain their independent original probabilities and both conditional component marginals given both labels. These conditions yield d(Q_w)<=C_w<=delta. Since every Q_ab component contains a, the one-visit lower cost contracts to sum_a w_a F_a^3/V^2 with all three source sums and the channel denominator accounted for.

Each of the three pairing costs is bounded by the same symmetric D_4 after multiplication by its own 2G_abG_cd. Taking their maximum before the four-source contraction is therefore legitimate. It is not a change of pairing inside an old normalized probability.

The repeated-label, forest and disk-boundary calibrations also pass. On a tree the source path is compulsory and every other edge in the augmented component has independent opening probability tanh(J_e)^2. A disjoint pair of compulsory paths has one connector; visiting its far endpoint supplies exactly the physical contact lower bound. Alternating disk-boundary sources force the two appropriate connected sets to meet. Neither argument extends to arbitrary interior planar marks or projected three-dimensional paths.

For K4, the complete even and source-parity cosets contain eight edge subsets each, with polynomials

\[
z=1+4t^3+3t^4,\quad
h=t+2t^2+2t^3+2t^4+t^5,\quad
z_4=3t^2+4t^3+t^6.
\]

Only the complementary minimal endpoint components avoid each other. Their mass is t(1-t^2)^4/(zh). Substitution gives the displayed positive difference

\[
p-c=\frac{2t(1-t)^5}{(3t^2-2t+1)(1+t^2)^2}.
\]

The factorization was reconstructed algebraically, and its source contraction contains exactly the 24 ordered four-distinct-label terms. No reported large fixture calculation or contact-preserving cubic subdivision is used.

## 4. Marked-law stability and the true free buffer

The unnormalized rectangular Hall objective is n_beta U_alpha(A)-m_alpha V_beta(N(A)). At fixed V_beta it is an integral against U_alpha of a function bounded in absolute value by n_beta. Summing variation over labels, whose total masses are one, costs 2 TV in one argument and 4 TV in both. The three pairing permutations cost at most 12 TV. Vanishing label masses are allowed throughout; no rare-source denominator appears.

The deletion argument also passes. For normalized spin/current partitions,

\[
Z_{U\cup\{v\}}/Z_U
=E_U\cosh\!\left(\sum_{x\in U}J_{vx}\sigma_x\right).
\]

Its even-spin expansion has nonnegative coefficients. GKS under enlarging U, together with the new nonnegative boundary terms, proves vertex log-supermodularity. Hence for source-preserving D subset H and S subset D, the full marked mass U_H(a,b,S) is at most (V_D/V_H)U_D(a,b,S), and therefore at most U_D. Outside D the smaller law vanishes. The resulting marked-law TV is exactly the original full augmented-component exit probability.

This is also the required monotonicity of source-averaged finite-free exits under domain enlargement. It is derived from marked component coefficients and partition ratios; it is not an assumed stochastic ordering of arbitrary current events.

For the infinite critical bound, the independently reconstructed reflected screen applies to one sourced current plus one vacuum and retains H_ab/G_ab. Averaging its six face bounds with the exact common source law gives 12(sum w)^2 q(2(R-N))/V. The positive-source variance lower bound and sliding infrared inequality then give CN/(R-N). The fixed-source, fixed-radius passage is valid as established in the separate RS audit. Combining this bound with the 4/12 marked-law Lipschitz constants proves the stated finite-free-buffer errors.

Taking the outer limit through finite spin fourth moments does not require convergence of an optimizing coupling. The order remains fixed source scale, outer exhaustion, then any separately justified source-scale assertion. A positive limiting geometric certificate exceeding the buffer error is still missing.

## 5. Review boundary

The root's source-resolved audit originally used the phrase “two distinct source components” in its finite factorization paragraph. The reviewer requested the explicit “two disjoint complete marked components of the original total of the two physical currents” wording, and root made that clarification. No formula, hypothesis or conclusion changed. Exact reviewed versions and the wording revision are recorded in the companion ledger.

These arguments leave the original fixed pure-power normalization, full-sequence field convergence, persistent non-Gaussianity, OS completion and conformal covariance open. No graph enumeration, numerical fit or mathematical test program was run. Python via uv was used only for byte metadata.
