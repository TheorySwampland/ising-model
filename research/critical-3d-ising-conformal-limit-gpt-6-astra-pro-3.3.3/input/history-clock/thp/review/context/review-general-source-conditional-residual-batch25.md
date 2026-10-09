# Independent review: arbitrary-source conditional transverse residuals

Ising 3.3.4; audit_response; 2026-10-09 UTC. Complete nonauthor review of audit_native's frozen GS manuscript. The reviewer did not develop its arbitrary-source envelope argument, component cancellation or all-source occupation comparison. No author manuscript, peer file or repository file was modified.

**PASS, GS1–GS18 and the stated fixed-source scope, with no mathematical revision requested.** The main result is a local all-feasible-source upper bound followed by its genuine original-policy occupation comparison. The right side retains a charge-potential sum and its component source denominator. No small-deficit upper payment, positive critical amplitude, or change of NS policy has been established.

## 1. Exact manuscript, roles and actual reading

Reviewed object: /workspace/scratch/8e5a123ef71e/next-batch-general-source-conditional-residual.md.

- 19,357 bytes, 240 LF, no CR.
- Git blob 891e9aea7c195dee5a48aff8e645fe466d5bc72a.
- SHA256 3c9650438685a383de55c5f54258ac8fd5cbaa51e82e3056b9cfeeac5a7cc79a.
- Fresh reading covers all eight sections, all GS1–GS18, every boundary/passage paragraph and the source/contribution ledger.

This review uses the following exact earlier inputs, whose complete reading or independent review was performed in the preceding tasks. They were not all reopened as a new complete ancestor audit for GS.

| Input | Exact identity | Reviewer scope reused |
| --- | --- | --- |
| P, next-batch-source-projected-nonbridge-payment.md | blob cfec67389d8d896345837722f4c12851c8750f0d; SHA256 6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9 | Complete prior nonauthor review of P1–P33. Canonical coefficients, actual source law and transverse normalization are reused. |
| T-v2, next-batch-transverse-nonbridge-payment-v2.md | blob de29179386c3c5e8e4a95217817c60acc0351d65; SHA256 febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9 | Complete prior nonauthor review, including original-law cancellation, all-source canonical payment and the determinant residual. |
| N-v2, next-batch-native-nonbridge-likelihood-v2.md | blob 9c0e770c037ee8761b78518038f82f69f725e84b; SHA256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8 | Complete main and root-review reading during P audit; N1–N6 were also freshly reopened during LB review. No new reconstruction of the critical current construction is claimed. |
| C, next-batch-two-source-conditional-residual.md | blob 596220c7b7f9cabc6f5112bc63f3229833c217b6; SHA256 727a28b12ce35c98443efb7d5516b6b9fba8d3c0564eb10c6742bf94dc8d25d6 | Complete immediately preceding nonauthor review, C1–C19. Actual pin regressions, conditional FKG and original sector limitations reused. |
| LB, next-batch-likelihood-band-localization.md | blob 52ccd2aee85aeecb176056c170f3a363aa086059; SHA256 41e30ac80935056fbe504cb9733aa64337c3a6d1d91004d022bcb6d4c13278e0 | Complete immediately preceding nonauthor review, LB1–LB24, its full TV input and full TV review. |

The existing C review is blob 01f2ca243794f5b1e6740359ada9a19c7d593c5d, SHA256 c12fbb86b37c6efde79146000683a6d802c46e0baae19edfe9d6b368d0920203. The existing LB review is blob 55cfbdbdb9e8d3964d0c10080b92c96e772c3e3a, SHA256 7e1d7923fd10ecf1a54b65d64c1b69cc049365e17c52dda3e27f0c4830bb4293. This new review gives neither work a duplicate independent-review vote.

C's authorial development included root and scale; response's role was nonauthor review. For GS, native developed the new envelope/component/source extension, while root requested a complete frozen proof and its scope. Response did not participate in that derivation. The new nonauthor role therefore covers the complete GS extension, including its composition with those credited inputs.

No new external theorem was adopted in this review. The established FKG/GKS facts are the same finite ferromagnetic inputs already used in the reviewed P/C arguments; the actual monotone functions needed here are checked explicitly below. DSS was personally read in the preceding C review within its stated primary scope, but it is optional in GS and no GS conclusion below requires it. No mathematical program, enumeration, simulation or old checker was run.

## 2. Component reduction and the cancellations in GS1–GS3

A nonbridge deletion leaves its positive-coupling query component C connected. Feasibility of the actual first source implies that S has an even number of vertices in every component; hence both S_C and S_C triangle {u,v} are feasible in D_C. Finite connected ferromagnetic graphs with positive finite edge weights have positive even-source correlations: an even source set can be connected in pairs by finite paths, giving a positive term in its current/high-temperature partition. Empty sources have correlation one.

Consequently a,b and the product alpha of all other component source correlations are positive. Components with empty sources contribute the factor one. The canonical denominator N=a+tb and 1−gamma² are strictly positive. Finite energy gives gamma<1, and a finite alternate u-v path gives gamma>0. These are pointwise positivity statements, without a uniform lower bound over histories.

For x,y in C, each full source-inserted correlation contains exactly the same exterior factor alpha. Since the canonical coefficients are linear in a,b, they also multiply by alpha. The actual and canonical target numerators, and hence E,F, multiply by alpha; W=aF−bE multiplies by alpha². The denominator N² has the same factor. Thus GS2 is exact.

The component cancellation also holds in the actual query kernels, not merely in a displayed upper estimate:
\[
 p_{\rm full}=\frac{t\alpha b}{\alpha(a+tb)}=p,\qquad
 q_{\rm full}=\frac{t\alpha b_{xy}}
                   {\alpha(a_{xy}+tb_{xy})}=q.
\]
The target source ratio r has the same cancellation. Thus the local determinant and cost really belong to the unchanged original graph/kernel. No inverse exterior source factor remains hidden in GS15.

If x,y lie together in a different component C', let rho be the target insertion ratio for its actual source, and g its ordinary two-point correlation. Full actual numerators are a_full rho and b_full rho. Because uv belongs to C, the canonical target numerators instead equal a_full g and b_full g. The actual and canonical determinants both vanish. Although E=a_full(rho−g) and F=b_full(rho−g) need not separately vanish, W=a_full F−b_full E does vanish. This verifies the manuscript's precise assertion; it does not mistakenly require zero projection errors for those targets.

Pairs currently in different components have already separated in the original deletion-only record and are not in the compared pre-separation kernel. Diagonal targets toggle no source and have zero residual. These observations justify retaining only C in the actual cost.

Finally GKS applied to the source monomial and the endpoint pair gives b≥a gamma; applied to the toggled source and the endpoint pair it gives a≥b gamma. This proves A,B≥0 in GS3 for every feasible source cardinality.

## 3. Even-source pin regression and the exact residuals GS4–GS6

The source product U is even under global spin flip. Therefore its conditional expectation on two endpoint spins has equal values at ++ and --, and equal values at +- and -+. Every such function has the form A+B V_e with V_e=sigma_u sigma_v. Taking its mean and its product with V_e gives a=A+B gamma and b=A gamma+B, which yields exactly GS3.

Full finite spin support ensures all four pin events have positive probability. At the ++ pin, E(U|pin)=A+B≤1 since U is a sign. The proof does not presume that a general high-order product is monotone, that U factors from Y, or that arbitrary source regressions on more endpoints are linear.

Using the endpoint-measurability of A+B V_e and the tower property gives
\[
 E_D\operatorname{Cov}(U,Y\mid uv)
 =E_D(UY)-E_D[(A+B V_e)Y]=E_{xy}.
\]
Multiplying that conditional covariance by V_e before averaging gives
\[
 E_D[V_e\operatorname{Cov}(U,Y\mid uv)]
 =E_D(V_e UY)-A E_D(V_eY)-B E_DY=F_{xy}.
\]
Therefore their actual determinant combination is
\[
 W_{xy}=E_D[(aV_e-b)\operatorname{Cov}(U,Y\mid uv)].
\]
Every coefficient and sign in GS6 is correct. In particular the even-source formula uses aV_e−b; it should not be confused with C's representation for an incident two-source spin after factoring its pinned endpoint sign. They agree when that special source is substituted.

## 4. Four FKG envelopes: signs, overlaps and repeated targets

Condition on an endpoint pin. The remaining model has the original nonnegative pair interactions and possibly mixed-sign external fields induced by the two fixed spins. FKG association is valid for this finite model regardless of those field signs.

After removing the pinned endpoint factors, U is a fixed sign times the product over the set S'. The fixed sign may be negative. If an unpinned source coordinate changes from −1 to +1, the sum F_S increases by two and U changes by either plus or minus two. Thus both F_S+U and F_S−U are nondecreasing on that coordinate; on other coordinates neither changes. The identical argument applies to F_T±Y using the reduced target set T'. Negative pin signs do not change this conclusion.

The argument allows S' and T' to intersect: monotonicity is checked for each function individually on the same spin cube, not by treating their supports as independent. If a support is empty its monomial is constant and the associated sum is zero; all four functions are still nondecreasing.

Write C_FG=Cov(F_S,F_T) and C_UY=Cov(U,Y) in that pin law. Association of the (++),(--) pairs and addition cancel the two cross covariances, giving C_UY≥−C_FG. Association of the (+−),(−+) pairs gives C_UY≤C_FG. Therefore
\[
 |\operatorname{Cov}(U,Y)|
 \le\operatorname{Cov}(F_S,F_T)
 =\sum_{s\in S'}\sum_{z\in T'}
      \operatorname{Cov}(\sigma_s,\sigma_z).
\]
Every summand is nonnegative by conditional FKG. This proves GS8 with coefficient one and without a sign assertion for the source-target covariance.

When x=y, the target symmetric difference is empty, so the exact GS8 right side is zero and the actual E,F,W vanish. If an endpoint is a target it is removed from T' after supplying its fixed sign. Repeated physical source occurrences are already reduced into S_C for the spin product, without removing their original weighted occurrence in the prior. These are the correct separate conventions.

## 5. The conditional covariance matrix and GS9–GS13

For a finite vertex list, K is an average of actual conditional covariance matrices. Hence K is symmetric and positive semidefinite. Separately, conditional FKG makes every entry nonnegative. Endpoint rows and columns are zero because those spins are fixed under the conditional law. These facts do not assert entrywise monotonicity for arbitrary Schur complements.

Each individual spin is odd under global flip, so its conditional expectation on two spins has exactly two basis functions sigma_u,sigma_v. Solving its two moment equations yields GS10:
\[
 (A_s,B_s)
 =(G_D(s,u),G_D(s,v))
   \begin{pmatrix}1&\gamma\\\gamma&1\end{pmatrix}^{-1}.
\]
Both coefficients are nonnegative by the same ordinary GKS path-product inequalities, including s=u or v. The total-covariance identity gives
\[
 K_{sz}=G_D(s,z)-A_sG_D(u,z)-B_sG_D(v,z).
\]
This independently verifies GS11. Since the subtracted correlations and coefficients are nonnegative, K_sz≤G_D(s,z). Its lower bound comes from conditional FKG, not simply from positive semidefiniteness.

Substituting the explicit coefficients produces exactly GS12. In particular the Schur formula is valid here because the conditional regression is genuinely linear on this two-spin conditioning set. It is not based on approximating the spin vector by a Gaussian. Endpoints included in the index list give zero rows as required.

Average GS8 over pins and use |V_e|=1 to obtain the E and F bounds. Using |aV_e−b|≤a+b gives
\[
 |W_{xy}|\le(a+b)\sum_{s\in S'}(K_{sx}+K_{sy}).
\]
If x=y this unreduced upper bound can be loose, but the preceding exact-support bound already gives zero. Keeping the nonnegative conditional two-point terms before averaging also justifies the stated refinement with |aV_e−b| inside their expectation.

If S' is empty, conditional U is deterministic and all residuals vanish. Because S_C is even, this includes exactly the empty and {u,v} endpoint-only source sets. For S_C={u,z} the fixed sigma_u factor yields the C bound. For two nonincident source vertices or a larger even source no two-source reduction is needed.

The optional deleted-vertex DSS domination is consistent with the already reviewed C input: after pins the remaining fields can have arbitrary signs. It is not needed for GS11's weaker K≤G bound or for the proved main occupation comparison, and this review has not expanded the primary theorem's scope.

## 6. Separator, local target sum and Schur energy

After removing u,v, the conditioned finite spin law factors between connected components, even with the induced fields. If every unpinned target is outside all components carrying S', the target product is measurable in independent components relative to the source product. Their conditional covariance vanishes. Endpoint signs do not affect this independence. This proves the stated sufficient separator sector; its frequency is not estimated and no converse is asserted.

For nonnegative target weights on C,
\[
 k_s=\sum_xw_xK_{sx}
     =h_s-A_sh_u-B_sh_v\ge0,\qquad k_s\le h_s.
\]
The definitions use ordinary two-point potentials on the actual component after the edge deletion. The active source set is an unweighted finite set of parity charges, so each s contributes once in this sum. It is not silently replaced by the original weighted source profile or by a fresh random mark.

Summing the two physical-label terms in GS13 over x,y gives two equal contributions:
\[
 \sum_{x,y}w_xw_y\sum_{s\in S'}(K_{sx}+K_{sy})
 =2\Big(\sum_xw_x\Big)\sum_{s\in S'}k_s.
\]
Multiplication by t(a+b)/N² proves GS15 with its factor two and component-only a,b. Source cardinality and all evolving charge locations remain explicit.

For the indicator vector v_S, positive semidefinite Cauchy–Schwarz gives
\[
 |v_S^TKw|\le(v_S^TKv_S)^{1/2}(w^TKw)^{1/2}.
\]
The left side is already nonnegative entrywise, so dropping its absolute value is valid. Applying GS12 to w gives the exact GS16 residual variance with h_u,h_v and the inverse endpoint block. This is not a variance drop from deleting the queried edge; neither its magnitude nor its time sum is paid by delta here.

Non-product target restrictions require care. If a predictable sector retains only some pairs (x,y), its sum is bounded by the full product sum because each w_xw_y|W_xy| is nonnegative. One cannot generally rewrite that selected set as a product window or apply the same formula to fictitious independent restricted marks. GS explicitly permits dropping those restrictions instead. It thereby loses localization but preserves the actual law and gives a valid, potentially larger bound.

## 7. The genuine all-source original occupation

At an actual original-policy nonbridge prefix, the observed first-current source is feasible. Its restriction to the query component satisfies exactly the finite hypotheses above, regardless of source cardinality or endpoint incidence. Dependence of the selected next edge on the second current does not alter the conditional first-current source correlation formula; the actual graph and both revealed histories are retained.

T/N's prefix RN cancellation gives W as V^-1 times the original mu expectation of the target-summed local transverse determinant. GS2 identifies its local full-graph term with the component term. Applying the proved GS15 at each prefix and Tonelli yields GS18:
\[
 \mathfrak W\le\frac1V E_\mu\sum_{\text{nonbridge }k}
 \frac{2t(a_k+b_k)}{(a_k+tb_k)^2}
 W_{C_k}^{\rm mass}\sum_{s\in S'_k}k_{s,k}.
\]
In the critical occupation t is the original fixed critical edge tangent. The local finite theorem itself allows different edge couplings, using the queried edge's t.

This is an upper comparison of actual original-law functionals, with a possibly infinite right side. It is not a bound obtained by averaging unweighted under P after forgetting the RN factor, nor a new response-conditioned query law. For LB's target-dependent first-exit sector, all terms are nonnegative. Dropping the pair restriction at each query gives this same full bound; retaining an indicator that at least one pair survives is an optional further restriction. The local all-source theorem applies regardless, so the old two-source incident-edge limitation has truly been removed at the local level.

Three uncontrolled features remain visible: the positive but potentially small source denominator, the size and location of the actual source set, and the accumulated changing conditional potentials. The band on r_k/(cG_G(x,y)) does not control a_k or b_k/a_k. A bounded Gaussian clock also gives no estimate for these charge-weighted potentials without an additional argument. The manuscript correctly leaves their ordinary-law time sum unpaid.

The four-envelope argument bounds an absolute source-target covariance. It does not supply favorable sign cancellations for W or turn disconnected Wick terms into the initial physical fourth cumulant. Thus GS18 is not already an O(delta) budget.

## 8. Infinite fixed-source passage and final disposition

At every fixed finite revealed prefix of the original critical construction the residual source set is finite. A nonbridge has a finite alternate u-v path, so sufficiently large free boxes contain that path. Feasible finite source sets in each component have positive correlations through finite paths. All endpoint pin probabilities remain strictly positive by finite energy. Conditional moments can therefore be written as ratios of finite local correlations and pass through the already established N/P/T free-box prefix limits.

If a residual graph has infinite components, its free state factors over those components. Only finitely many components contain source vertices at a finite prefix, so the exterior source factor is still a finite positive product. Empty-source components contribute one. This is the actual free component law; no artificial finite-box separation or new quenched specification is introduced.

The finite correlation/regression identities and conditional covariance inequalities pass in those limits. For a fixed summable Gaussian source, |K_sz|≤1 and S' is finite at a fixed prefix, so the spatial sums are dominated by finite multiples of its l1 mass. GS16 can be obtained first for finite weight cutoffs and then by the same domination, without constructing an inverse infinite covariance operator.

The accumulated query sums remain nonnegative extended sums. Tonelli is legitimate and no finite mean lifetime is required. Varying the width later does not create a uniform denominator, charge-count or occupation bound; H only retains the separately stated LB scope. No new all-real-scale small-deficit theorem is obtained by this passage.

**Final verdict: PASS without revision.** The manuscript extends the conditional-covariance upper interface to every feasible residual source in the genuine original nonbridge history and states the full unpaid charge-potential occupation. The complete proof, repeated/pinned/empty-source boundaries, component cancellation and non-product LB restriction are correct within that scope. The original positive critical non-Gaussian amplitude and full conformal scaling-limit problem remain unsolved.

