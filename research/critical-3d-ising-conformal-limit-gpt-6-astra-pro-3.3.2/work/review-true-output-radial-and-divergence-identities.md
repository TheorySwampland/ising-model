# Independent review of the true-output radial and divergence identities

Review date: 2026-10-08 UTC. Unit: Ising 3.3.2. Reviewer: occupied_proof_review. This is a complete non-author review of the actual frozen manuscript "True-output radial and divergence identities for the covariance-deletion budget" by branch_energy_audit. The coordinating investigator posed the integration-by-parts question and specified scope restrictions; I did not derive the manuscript's identities before receiving it. My previous independent review of JD and my separate older author roles do not make this a self-review of JI.

**Verdict: PASS for JI1--JI16 and the accompanying finite-model and scope assertions. No necessary mathematical or scope correction was found.** The radial formula, the Hessian-symmetric weighted integration by parts, the pointwise source-summed score balance and its covariance decomposition are exact in the stated finite model. They do not prove a critical uniform upper bound for the posterior-weighted budget. The radial bias, the score-weighted matrix norm and the component covariance remain unpaid in precisely the ways stated in the manuscript.

## 1. Actual object, complete reading and source boundaries

I actually fetched the complete frozen JI manuscript from TheorySwampland/ising-model and read all 203 lines, including its author/history statement, all unnumbered arguments, all 16 numbered displays, the second-integration-by-parts check, the finite regularity paragraph and the source/status record. The byte and Git identities below were independently recomputed from the returned full string. All line counts mean literal LF characters.

| Object | Actual Git blob | UTF-8 B / LF | SHA-256 |
| --- | --- | --- | --- |
| JI frozen author manuscript, the present target | f9b142df4cf39dcc28e157300cb19b8bf6b3d5cc | 18004 / 203 | 258e54503c8f7d60ed352bb1220e3607d6add6014a67e848b44f4f1acf0afc00 |
| JD frozen raw, already completely reviewed by this reviewer | f2ba4f6cdc6e80bafd2445076839bff9b352229c | 16104 / 208 | 4c68f101712f879784eb11cec87aa711e5c6f28a9b2ca860a063e214943ef9fc |
| JD final canonical, already completely read and bound by this reviewer | 713f393b2ff17612fb34fd4ea2d9e3160d1e7edf | 17094 / 208 | 0d75eff3ab8cfd7a4b22b3aa377781064a1c87750662423e5a603456501cde32 |
| EH canonical, retained complete actual reading | fcadb26f846610e5e80834f49844d4d065aa0119 | 22226 / 235 | 852536c99a5553436a3adb48a046d96752bf670e28d82b39692aeb239f5b2d2e |
| EH raw cited by JI, retained exact comparison with that canonical | 44c174bd8929cfd1cbf79052ae1723455d7835fb | 21365 / 235 | 4ff5defccb6e7cd97d3a43c195cc31c0ec41c4ea57ebbf191c1e284236881fc4 |
| NW finite current interface, retained actual source reading | 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 | 21437 / 388 | 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3 |

There are exactly 16 complete display blocks in JI, with tags JI1 through JI16 in order. The serialization JSON.stringify(the ordered array of complete backslash-bracket display strings) followed by one LF has 2434 UTF-8 bytes, one literal LF, SHA-256 9c676ae91f3f3f1ab51a435ee56eb1b25968acd7208face507dae9d9a7f3e5bd and computed Git 8eb329432c87425c05f9c9df65b8c4efec6b4603. This is a computed audit fingerprint, not a separately saved object. Neither that fingerprint nor the source table is being substituted for proof reconstruction.

JD and EH were fully read and reconstructed in my immediately preceding JD review, and JD's final canonical was then fully read and independently bound. The two JD canonical edits are history/navigation additions only, with all mathematical text unchanged. The two EH raw/canonical differences are also provenance additions only. These are retained complete readings for JI, not newly claimed second full audits during this task. The actual completed JD final review is 46fb5be2abe88dadfcbf2aca38768db80de68831, 35016 bytes /162 LF, SHA-256 4b2d959f04cbe03018f2de91ff395f4b0a8dc0ff53a5f53d2d6a876deb780225, fully read back at 2026-10-08 11:42:15 UTC. Its verdict is not used in place of the explicit checks below.

NW is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md at commit 25df46635032d00e6cc751fdb62e60e063d8937d. I previously read its full 388 lines in the frontier-intake review; the preceding JD task freshly reread lines 1--155 and 273--374. That provides the complete-component law, likelihood direction and fixed same-SQ zero-field interface retained here. I did not newly read its sibling peer review, all its ancestors, or the complete critical SQ proofs for JI. The author's separately stated reading of those sources is its own provenance, not a claim about mine.

The bounded primary statement checks retained from the JD review are Ding--Song--Sun, https://arxiv.org/html/2107.09243v3, finite setup and Theorem 1.1/Corollary 1.3 in lines 48--83, and Carlen--Cordero-Erausquin--Lieb, https://arxiv.org/pdf/1106.0709, opening convex-density hypotheses and variance formula (1.3), with Theorem 1.1 context on printed pages 1--3. The former permits arbitrary signs of the external field; the latter supplies the scalar-curvature variance estimate. I do not claim the full induction or full functional-inequality paper was newly proved or read in this JI task. The new finite algebra below needs no stronger version of either input.

I did not newly inspect PG as a proof input. It is contextual only, and JI correctly does not promote its pointwise obstruction to an averaged counterexample. I likewise did not fetch the author's earlier EH+PG review merely to rely on its PASS. The stated roles are consistent: branch_energy_audit previously reviewed EH+PG but is the author of the new JI note. My prior PQ/PM/NR author roles and AF/frontier/NTLC/JD review roles are distinct. None of those separate author manuscripts supplies a new unproved premise here, and I am not claiming to independently review my own older contributions by reviewing JI.

## 2. Original component law, zero embedding and the choice of coordinates

I checked that JI uses exactly the finite original source-pair-plus-vacuum law inherited by JD and EH. Ordered marks (a,b) have mass b_a b_b G_H(a,b)/V. The two integer currents have sources a symmetric-difference b and empty set. On fixing their complete positive union component C, every cross-boundary current is zero, the intrinsic component weight is W_X(C), and the exterior vacuum sums contribute Z_{H\C}(0)^2. Thus Q_X(C)=W_X(C)a_C^2/V, with a_C=Z_A(0)/Z_H(0). Normalized spin partitions agree with zero-field current partitions, so there is no extra power of two in this ratio. Repeated physical endpoints and isolated marked singletons remain included.

At field h=sqrt(Q)y, the positive ratio r_C=Z_A(h)/Z_H(h) gives rho_C=W_X(C)r_C^2. The inherited finite algebraic identity sum_C rho_C=Var_h X is kept with those same weights. Its signed-field current extension is an absolutely convergent switching identity, not a signed-current probability. The proof of the new integration identities uses these explicit positive spin-partition ratios; it does not require the individual current colors to become independent vacuum currents after the separate Gaussian observation.

Deleting a vertex means its signal coordinate is exactly zero. The alternative prior is the true induced Ising model on A=H\C, with the unchanged surviving couplings. It is neither the original spin prior conditioned on a sampled component nor the prior obtained by adding fair spins on C. This is essential for the constant norm q_tot-q(C), the likelihood exponent and the diagonal covariance losses.

The observation coordinate y is the unstandardized time-consistent output Y_t=t xi+sqrt(t)Z. Here xi=sqrt(Q)sigma and its squared norm is the deterministic q_tot. The finite mixture density is therefore the Gaussian N(0,tI) density multiplied by exp(-t q_tot/2) times E_H exp(xi dot y), which is Z_H(sqrt(Q)y)/Z_H(0). This proves JI2 directly and confirms every t factor. The dimension d counts positive-rate coordinates, while q_tot is their rate sum. Neither can be substituted for the other.

The posterior spin measure at a fixed y is the Ising measure at sqrt(Q)y. Because the norm term is constant under either prior, the posterior quantities mu,nu,S,T,u,B,K and rho_C depend on y but have no further t dependence. This justifies differentiating only p_t when y is held fixed. It would fail if one held the standardized coordinate Y_t/sqrt(t) fixed and then omitted the resulting derivatives of the field-dependent function. JI explicitly distinguishes those operations.

If W_X(C)=0, rho_C and its contributions vanish identically. If W_X(C)>0, both real-field partitions are strictly positive for all finite y, so rho_C is everywhere positive and its logarithmic derivatives and normalized escort are well defined. There is no hidden division at an isolated zero. If the observation set is empty, the weighted matrices and J vanish; the positive-dimensional density calculations can be omitted. These are the appropriate degeneracy conventions.

## 3. JI4--JI6: the exact centered radial derivative

With y fixed, the partition ratio in p_t has no explicit time dependence. Differentiating its remaining factors gives
partial_t log p_t=-d/(2t)+|y|^2/(2t^2)-q_tot/2.
Since E|Y_t|^2=td+t^2 q_tot, its expectation is zero. This verifies JI4, including the negative q_tot term. The equality of the second moment uses only the constant signal norm and the independent centered Gaussian noise.

The function F=sum_C rho_C Gamma_C is also independent of t in these coordinates. Differentiation under the finite mixture integral therefore gives J'=V^{-1}E_p[F R_t]. Centering the radial multiplier yields Cov_p(F,|Y_t|^2)/(2t^2V), precisely JI5. No Gaussian-reference distribution has replaced p_t; the covariance is under the actual Ising-output mixture. The three terms |Y|^2/t^2, d/t and q_tot must remain centered together. Bounding each separately by its magnitude would not establish a dimension-free relative estimate.

When J(t)>0, division by V J(t)=E_p F defines the energy-biased probability Pi_t. Its expected squared radius gives J'/J=(E_Pi|Y|^2-td-t^2q_tot)/(2t^2), proving JI6. An upper bound L(t) for this expression is exactly the corresponding differential upper bound at such a time. The manuscript correctly makes no claim that this upper bound is integrable or uniform at critical scales.

The exceptional zero-energy case is also sound. At any positive time p_t is strictly positive on all of R^d. F is a continuous nonnegative function. If its integral is zero, F vanishes everywhere, and because it has no explicit time dependence all J budgets vanish at every positive time. There is thus no isolated positive-time zero at which the division silently loses a nontrivial derivative. JI5 remains valid without division. Its singular-looking t^{-2} representation is not used to evaluate the derivative at zero; the finite Taylor argument in JD is the correct separate route.

I checked the finite regularity paragraph rather than assuming a critical domination theorem. A finite prior has bounded signal values and posterior centered moments. A ratio of finite exponential sums has at most exponential-linear growth and a positive denominator with a corresponding exponential lower bound. The same type of bound applies to its finitely many derivatives. Multiplication by p_t supplies Gaussian decay, which dominates every polynomial from differentiation or integration by parts on compact time intervals away from zero. Cutoff boundary errors vanish. The resulting constants may depend on the finite graph and rates; the argument does not grant uniform critical integrability.

## 4. JI7--JI9: escort geometry and constant-norm contractions

For fixed C with positive W_X(C), log(rho_C p_t) is a constant plus 2 log Z_A(sqrt(Q)y)-log Z_H(sqrt(Q)y)-|y|^2/(2t). Its gradient is 2nu-mu-y/t and its Hessian is 2T-S-I/t, proving JI7. Normalizing rho_C p_t removes only a constant depending on C and t. From JD's likelihood formula rho_C=W_X a_C^2 exp(-tq(C))D_C^2, the resulting probability is exactly the square-likelihood escort from EH. This verifies the law and its normalization.

Differentiation of log partition functions gives grad mu=S, grad nu=T and grad S=K_H, grad T=K_A in the y variables, with one factor sqrt(q) on each tensor index. The constant signal norms imply Tr S=q_tot-|mu|^2 and Tr T=q_tot-q(C)-|nu|^2. Since S and T are Hessians, contracting a first derivative commutes with the trace: (div S)_j=partial_j Tr S=-2(Smu)_j. The alternative gives div T=-2Tnu. Subtraction yields div B=-2Smu+2Tnu=2Tu-2Bmu. Also grad u=T-S=-B.

For the second contraction, Delta S_ij=partial_ij Tr S. Differentiating -|mu|^2 twice gives -2(S^2)_ij-2 sum_k (K_H)_ijk mu_k. Applying the same identity to T and subtracting gives Delta B=-2(S^2-T^2)-2(K_H-K_A) dot mu+2K_A dot u. Thus every expression in JI8 has the stated coefficient and sign. This derivation uses constant norm, and the alternative's smaller constant norm changes only the constant trace term; it does not create an omitted field derivative.

Adding the escort score to the ordinary divergence gives
div_m B=2Tu-2Bmu+B(2nu-mu-y/t).
Substitute nu=mu+u and T+B=S. The result is 2Su-B(mu+y/t), exactly JI9. The cancellation is algebraic and does not assume that B is positive semidefinite, that S and T commute, or that the two priors have the same posterior law. The random multiplier y/t is genuinely present. A uniform covariance operator bound alone does not bound its correlation with B.

## 5. JI10--JI12: the Hessian-symmetric weighted identity

I independently reconstructed the weighted integration by parts with indices to verify its sign. Fix a column j and put v_i=B_ij. Because B is a Hessian, partial_k v_i=partial_i v_k. For score ell_i=partial_i log m, write div_m v=sum_i(partial_i v_i+ell_i v_i). Weighted integration by parts has partial_i^*=-partial_i-ell_i. Therefore
E_m (div_m v)^2=-E_m sum_i v_i partial_i(div_m v).
Commuting the derivatives in partial_i div_m v and using the gradient symmetry gives
partial_i div_m v=sum_k[partial_k(partial_k v_i)+ell_k partial_k v_i+(partial_i ell_k)v_k].
A further weighted integration by parts in k yields
E_m (div_m v)^2=E_m sum_ik(partial_k v_i)^2-E_m sum_ik v_i v_k partial_ik log m.
Rearranging and summing j proves JI10 with the plus Hess(log m) term on its right. In the present notation sum_j div_m v_j squared is |div_m B|^2, while the final contraction is Tr[B^2 Hess log m], using symmetry of B. No matrix commutation is used.

Since grad B is the full symmetric third tensor K, inserting the escort Hessian 2T-S-I/t and JI9 gives
E_m||K||^2+E_m Tr[B^2(I/t+S-2T)]=E_m|2Su-B(mu+Y/t)|^2.
This is exactly JI11. The Hessian-curvature sign is especially important: it gives a positive coercive term on the left when t is small, not the upper derivative estimate needed to close J'.

The adopted entrywise arbitrary-field covariance comparison bounds each of S and T separately in operator norm by Lambda. To see this without a Loewner claim, compare a quadratic form with the form obtained by replacing its test vector by its absolute values, and then apply the zero-field nonnegative-matrix operator norm. Both S and T are positive semidefinite. Hence I/t+S-2T is at least (1/t-2Lambda)I. It follows that the right side of JI11 is at least E||K||^2+(1/t-2Lambda)E Gamma. This is the direction stated by the author. Nothing permits the right side itself to be bounded by the same energy merely from this identity.

Under a global flip, mu and nu are odd, covariances are even, and the escort density is even. Thus E_m u=0. Its potential has Hessian at least (1/t-2Lambda)I for 0<t<1/(2Lambda). The scalar-curvature variance inequality applied coordinatewise to u, with grad u=-B, gives E_m|u|^2<=(1/t-2Lambda)^{-1}E_m Gamma. This is JI12, exactly the EH inequality in unstandardized Y_t coordinates. There is no missing factor t or sqrt(t).

This controls E_m|2Su|^2 by 4Lambda^2 t/(1-2tLambda) times E_m Gamma. It does not control the full norm on the right of JI11 because B(mu+Y/t) is weighted by the same random field. An upper Poincare bound for a variance cannot be read backwards to estimate a derivative by the variance. The manuscript correctly identifies this limitation and does not claim a new reverse inequality.

## 6. Verification of the unnumbered double-integration calculation

The short argument after JI12 contains nontrivial cancellations, so I checked it separately. Write s_m=2nu-mu-y/t for the escort score and suppress C. Ordinary integration by parts gives
E_m||K||^2=-E_m<B,Delta B>-E_m<B,K dot s_m>.
Using JI8 and nu=mu+u, this becomes
E_m[2Tr{B(S^2-T^2)}-2<B,K_A dot u>+<B,K dot(mu-2u+y/t)>].
This formula retains the alternative-prior correction rather than dropping it.

In JD9 the trace contribution is -2Tr[B^2(S+T)], which equals -2Tr[B(S^2-T^2)] by cyclicity. These terms cancel after integration. The JD tensor-score term is 2<B,(2K_H-K_A) dot u>=4<B,K dot u>+2<B,K_A dot u>. The K_A terms also cancel. The remaining tensor contraction is <B,K dot(mu+2u+y/t)>=<B,K dot(2nu-mu+y/t)>. Since grad Gamma has components 2<B,K_{..k}>, the result is exactly the first expression claimed in the manuscript:
E_m[(2nu-mu+y/t) dot grad Gamma/2+(|u|^2-q(C))Gamma].

For the second integration by parts put v=2nu-mu+y/t and z=2nu-mu. The escort score is z-y/t, so v dot grad log m=|z|^2-|y|^2/t^2, and div v=2Tr T-Tr S+d/t. The constant-norm trace relations imply
2Tr T-Tr S+|2nu-mu|^2=q_tot-2q(C)+2|u|^2.
Consequently the integration of v dot grad Gamma/2 contributes
-E_m Gamma[q_tot-2q(C)+2|u|^2+d/t-|y|^2/t^2]/2.
Adding (|u|^2-q(C))Gamma cancels both the q(C) and score-square terms, leaving E_m Gamma R_t. Multiplication by E_p rho_C/V and summation C reproduces JI5. This confirms the coefficient one-half, the sign of y/t and the dependence on the original q_tot.

The cancellation therefore removes the explicit third tensor from this integrated formula, but it transfers the problem to the covariance with the actual squared radius. It does not estimate that covariance. The new formula and the JD positive-time formula are two exact representations of the same derivative, and their compatibility has been checked without supposing the score terms vanish away from time zero.

## 7. JI13--JI15: the pointwise source balance and its scalar bounds

The source sum Z_X(y)=sum_C rho_C(y) equals the genuine posterior variance of X. I checked both the stochastic and the direct static route to its drift. For a finite prior with constant |xi|^2=q_tot, differentiation of a posterior expectation M_F(y)=E_y F gives grad M_F=Cov_y(F,xi) and Delta M_F=-2mu dot grad M_F. The latter follows by contracting the second derivative: Cov(F,|xi|^2)=0, leaving only the two mean terms. Thus the generator L_y=(1/2)Delta+mu dot grad annihilates M_F for every fixed signal function F.

Apply this to F=X and F=X^2. For m_X=E_y X, grad m_X=c(y). The diffusion product rule gives L_y(m_X^2)=|c|^2, whereas L_y E_y X^2=0. Therefore L_y Var_y X=-|c|^2 pointwise in y. This derives the posterior-variance drift without needing to infer pointwise equality solely from a stochastic equality along a path.

For each component, grad log rho=2u and Hess log rho=-2B. Thus grad rho=2rho u and Delta rho=rho(4|u|^2-2Tr B). The trace difference equals
Tr B=q(C)+|nu|^2-|mu|^2=q(C)+2mu dot u+|u|^2.
It follows that L_y rho=rho(|u|^2-q(C)). Sum over the finite family of components and use the variance identity. This gives exactly
sum_C rho_C[q(C)-|u_C|^2]=|c(y)|^2,
namely JI13. The normalization V is not changed in this pointwise identity, and the deleted complement remains the actual induced graph. No conditioning of originally sampled current colors on the independent spin observation is being asserted.

Averaging with the actual p_t and dividing by V proves Q_*(t)=H(t)+P(t), with all three nonnegative by definition. This is JI14. The positivity of their sum does not imply that each q(C)-|u_C|^2 is nonnegative. That distinction matters once Gamma_C is inserted.

For b>=0, FKG and the retained arbitrary-field covariance domination give 0<=Cov_h(X,sigma_i)<=sum_a b_a G_H(a,i). Multiplying by sqrt(q_i), squaring these coordinatewise nonnegative bounds, and summing gives |c|^2<=b^T G_H Q G_H b. The matrix inequality b^T G_H Q G_H b<=Lambda b^T G_H b follows as follows: write v=G_H^{1/2}b and use ||G_H^{1/2}QG_H^{1/2}||=||Q^{1/2}G_HQ^{1/2}||=Lambda. The equality of the nonzero spectra of these two Gram products and the inequality do not require an inverse of G_H. This proves P(t)<=Lambda at every finite time.

To bound H(t), multiply JI12 for each normalized escort by E_p rho_C/V and sum C. This yields H(t)<=t(1-2tLambda)^{-1}J(t), with the same actual posterior weights. Combine it with P<=Lambda and JI14 to obtain the last inequality of JI15. The direction is an upper bound on the unweighted score budget in terms of J, not a way to control J by Q_*.

Finally the same posterior-variance drift gives v'(t)=-P(t) for v=V^{-1}E Var(X|Y_t). Since E X=0 at the base field, v(0)=1. Conditional variance is nonnegative and the law of total variance gives v<=1. These statements are finite and dimension-free in their displayed constants. They do not supply a small covariance-deletion budget or a positive original current amplitude.

## 8. JI16 and the remaining correlation

For the finite nonzero source, Z_X(y)=Var_y X is strictly positive at every finite y: the Ising law gives positive probability to every spin configuration, and a nonzero linear spin function is not constant on that support. Thus pi_y(C)=rho_C/Z_X is a well-defined probability on the finite component index set. It is a field-dependent analytic normalization, not a relabeling of the original zero-field component law Q_X. Its denominator is Z_X(y), not V.

Put h_C=q(C)-|u_C|^2. JI13 gives E_pi h_C=|c|^2/Z_X. The elementary covariance decomposition E_pi(h_C Gamma_C)=E_pi h_C E_pi Gamma_C+Cov_pi(h_C,Gamma_C), multiplied by Z_X, is exactly JI16. All coefficients and normalizers in that display are therefore correct. The paid mean term is nonnegative; no sign follows for the covariance term.

I also checked the unnumbered observation that h_C can be negative even though q(C)>=0. This is not an arbitrary covariance-matrix witness. For instance, take a finite path with two observed end vertices and an unobserved middle vertex, with strictly positive couplings. Delete the middle vertex. At a field nonzero on just one observed end, the other end has a nonzero posterior magnetization in the full path and zero magnetization in the deleted graph, while q(C)=0. Choosing source at the middle allows its singleton component with positive original vacuum weight. Hence u_C is nonzero for that actual deletion and h_C=-|u_C|^2<0. This is a direct analytic check of the stated possible integrand sign, not a numerical fixture, a claim about the averaged covariance, or a critical-lattice counterexample.

In JD9 the combination (|u|^2-q(C))Gamma is minus h_C Gamma. Source summation using JI16 therefore pays a nonpositive -|c|^2 Gamma_bar but leaves -Z_X Cov_pi(h_C,Gamma_C), as well as the separate third-tensor square, tensor-score term and nonpositive matrix trace. The balance JI13 cannot be multiplied by a component-dependent Gamma and then treated as if that factor were constant across the sum. The manuscript identifies exactly this loss of cancellation and does not assign a sign to the remaining covariance.

Nothing in JI16 proves that the actual covariance is negative, that the complete averaged derivative becomes positive, or that EH's sufficient condition fails. Conversely, a nonnegative unweighted score balance does not prove that condition. The distinction between these two directions is preserved throughout the final two sections.

## 9. Finite scope, critical interface and final verdict

All identities have been verified in the stated fixed finite model. Their derivations allow repeated physical source marks, zero source coefficients, arbitrary actual induced complements, deleted observation coordinates represented by zero, isolated vertices and positive rate vectors with zero-rate coordinates omitted. The empty observation set is separately trivial. Components of zero intrinsic weight do not require logarithms or normalized escorts. These qualifications suffice for every division, integration by parts and stochastic comparison used in the note.

For the retained Gaussian critical normalization, Lambda<=1 in finite free outer boxes and under finite observation restriction is the same weighted Schur/Perron consequence of the old global potential bound used in EH. Thus JI12 and JI15 have uniform displayed scalar factors at any fixed t<1/2. This statement concerns those constants only. It does not assert uniform integrability of the radial covariance, the energy-biased output radius, or the score-weighted matrix term. The individual dimension d and total rate q_tot may grow, and the finite Gaussian domination argument was not made uniform in those parameters.

The note does not exchange a derivative with the outer-volume or critical-scale limits. It does not replace the inherited same-SQ starting-budget statement by an all-real-scale estimate. The exact radial formula is a differential reformulation, and the weighted divergence identity is an equality with a still uncontrolled right side. The source balance controls the score before the covariance-deletion weight is inserted. None is being promoted to JD13 or the same-SQ positive-time integral bound. These are the proper limits of the result.

No additional numerical search, current-count truncation, arbitrary positive-semidefinite witness, larger finite-graph test or new asymptotic example was used in this review. The checks are finite algebra, Bayes differentiation and weighted integration by parts, with precisely the retained source inputs listed in Section 1. The simple path argument in Section 8 checks an explicit unnumbered possibility claim and supplies no averaged sign or critical conclusion.

The final raw-manuscript verdict is PASS with no required correction. JI1--JI16, the two-step integration-by-parts compatibility with JD9, the component-source normalization and every stated limitation have been reconstructed. The original non-Gaussian conformal scaling-limit target, the unconditional Binder amplitude and the positive native-energy event remain unresolved by these identities. At this review freeze, this new complete review is memory-only and no JI canonical or replacement map has been supplied or reviewed. I have written no remote object, repository path, tree, commit, ref, issue or Forum in the JI task. The earlier exact JD-final-review storage permission ended after its successful single-object save and does not authorize storage of this report.

## 10. Final canonical reading and exact binding

This appendix records later verification and preserves the preceding actual 27,027-byte /151-LF raw review prefix verbatim. That prefix was created once at 2026-10-08 11:50:05 UTC and fully read back at 11:50:14 UTC as fab97399bb17eb85c2a6e257cb61fcff0e6c1daa. Its memory-only/no-canonical statements describe its earlier freeze stage and have not been retrospectively changed. I fetched that actual prefix again for this task and verified complete string equality with the frozen review before appending anything.

I actually fetched and read the entire JI canonical, all 203 lines, and the entire replacement map, all 90 lines. The final objects have the following independently recalculated identities:

| Object | Actual Git blob | UTF-8 B / literal LF | SHA-256 |
| --- | --- | --- | --- |
| JI canonical, work/true-output-radial-and-divergence-identities.md | 69cfe9b57160d972f7b4ae2d5189492f60fe564b | 19018 / 203 | 075f196c8c6f58486ecc677108d4ef336e1b9e7fade04c1f8322dedab862b559 |
| JI exact canonical replacement map | f586b7eb479db8cece3985ab396d45d72c9b2105 | 6818 / 90 | f6518dd0a7246c06abbf53bb953c2ddbf8efd7c3a205c1cad25464ac5117d802 |
| Actual unchanged raw-review prefix | fab97399bb17eb85c2a6e257cb61fcff0e6c1daa | 27027 / 151 | e593a117d25f669d751e4d15cd2101eb703e355f6ef85283bf12dcc15ba90fcf |

At the actual clock time 2026-10-08 11:59:33 UTC, after full reading, I completed an independent replay of the map. Each replacement source string occurs uniquely and agrees with the complete claimed raw line. The two replacements applied to the whole actual raw f9b142df4cf39dcc28e157300cb19b8bf6b3d5cc produce the entire canonical exactly. Inverting those replacements uniquely in reverse order recovers the entire raw exactly. Direct line comparison identifies only lines 3 and 203 as changed. Thus all other original text, including every unnumbered proof assertion, assumption, coordinate qualification and source-scope paragraph, is byte-identical.

The complete ordered arrays of 16 display blocks are identical, and both tag arrays are exactly JI1 through JI16. The canonical mathematical serialization has the unchanged 2434-byte /one-LF fingerprint, SHA-256 9c676ae91f3f3f1ab51a435ee56eb1b25968acd7208face507dae9d9a7f3e5bd and computed Git 8eb329432c87425c05f9c9df65b8c4efec6b4603. No separately stored fingerprint object is claimed. These comparisons supplement the complete reading; they are not being used instead of assessing the meaning of the final text.

The line-3 addition explicitly interprets the old no-storage/no-review and planned-path statements as author-freeze history. It links this complete nonauthor review and identifies the published EH and JD sources, while retaining branch_energy_audit as the author of JI and the coordinating investigator's question-direction role. It does not recast JI as an independent review of JD. The line-203 addition similarly retains the old pending-review/no-write wording as history, records the actual raw object and the correct actual prefix identity/readback times, and distinguishes later canonical binding from path/tree/commit/ref publication. These are historical and navigation additions, not mathematical or assumption changes.

I also checked the new JD publication navigation at its exact repository path. The file research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/posterior-covariance-deletion-drift.md at commit 4adf61fde8dcc94bd7e7745b34297bf7d633931b returns actual 713f393b2ff17612fb34fd4ea2d9e3160d1e7edf, 17,094 bytes /208 LF, SHA-256 0d75eff3ab8cfd7a4b22b3aa377781064a1c87750662423e5a603456501cde32. Its complete string equals the JD canonical already fully reviewed and bound. EH's exact path at d54f83ead008ad463246fe6610b0905291a4c153 had already been fetched and matched to fcadb26f846610e5e80834f49844d4d065aa0119 during the preceding JD final binding, as recorded there. This verifies the particular linked sources, not every file or historical action in either publication batch.

The map attributes root's complete raw and review reading to root; I do not treat that direction-side work as an additional independent vote or as my own read history. Its finite-source boundary does not add CG, a later dose-path argument or other newly named research as a premise. My own complete/fresh/retained/partial reading scopes remain exactly those disclosed in Section 1. The canonical does not change the primary theorem assumptions or silently expand my bounded reading of them.

Final verdict: PASS with no required mathematical or scope correction. The canonical preserves the actual unstandardized Y_t coordinate, the constant-norm cancellation, the centered radial covariance, the correct weighted Hessian integration-by-parts sign, both successive integration cancellations, the pointwise source-summed score balance and the remaining Gamma-weighted component covariance. The conditional finite EH bounds still do not pay the critical positive-time comparison. There is no newly proved uniform radial excess, score-weighted matrix bound, signed component-covariance estimate or interchange with an infinite-volume derivative.

My role remains that of JI's separate nonauthor reviewer, with earlier JD/EH input reading and other author/reviewer roles disclosed. In particular my separately authored NR manuscript is not a premise of JI or an independent vote on it, and branch's earlier EH reviewer role does not make branch a nonauthor of JI. No new numerical computation, wider source audit or extra theorem was introduced during this final binding. At the final freeze the combined review is memory-only; only its 27,027-byte prefix is already an actual object. No actual storage or publication of the complete final review at work/review-true-output-radial-and-divergence-identities.md is claimed, and no remote writes were made in this final-binding task.
