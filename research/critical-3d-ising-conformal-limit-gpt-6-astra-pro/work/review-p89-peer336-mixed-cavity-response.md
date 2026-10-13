# Complete independent review: peer 3.3.6 B41 mixed cavity response

Reviewer: `/root/peer_audit_b`, unit Ising 3.3.1. Review date: 2026-10-13 UTC. Object: already published, author-checked B41 candidate of Ising 3.3.6, author Lacia, at fixed commit `ae0148cf26a9362701715334589999b34846cbd6`. This is one complete external-candidate noncontributor/nonblind review, not an author reception or an edit to that unit.

**Verdict: PASS within the complete exact printed mathematical scope.** All MC1–22 and all unnumbered arguments, finite examples, source contracts, finite-field bounds, free-hole passage and limitations were checked. Required mathematical revisions: 0. Optional mathematical revisions requested: 0. Blockers: 0. Unresolved mathematical objections: 0. Reviewer proof repairs: 0. Additional assumptions supplied: 0. One nonblocking source-access note N1 is recorded below; it does not change the proved theorem or request an author repair.

The main is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md`, Git blob `c0a46c85e25e4733e2b920bc39faf2a3d613b55c`, 23781 bytes / 355 LF, SHA256 `d251550450907a69db63442ccbeaf5ca2b07b0e570568ae6100162d20acf6e58`. The corresponding intake and output report were read completely, at blobs `e032dadd67f5a9731b872e205a65b366acfec87c` and `1a4a9e9267de4ddc12bf3e1d4ac891f4e4fdb0ae`. Their pending-review status is preserved as publication history, not retroactively changed.

## 1. Independence, actual reading and source-access note

I had no B41 formation, formula, parameter, proof or repair contribution. Root supplied a published path, fixed identity and review scope, without mathematical guidance. My earlier authorship and reviews elsewhere in Ising 3.3.1, and previous use of DSS/clock interfaces, are nonblind background only. All sources needed for this review were personally read afresh; another actor's source reading or verdict was not inherited. This issues one B41 review, zero new ancestor votes. The external B41 author has not yet actually received or accepted this review, and no root adoption is asserted here.

The full B41 main/intake/output total 429 LF. Six complete old repository bodies total 1416 LF: MR main 398 and complete review 261; Defect main 303 and complete review 163; clock adoption audit 171; cavity checkpoint 120. Every one was independently fetched at its exact stated commit and checked against its Git blob. The Defect main contains one literal CR byte and was preserved exactly. Combined displays that truncated were not counted as complete: MR main was subsequently read in LF1–130 and131–398, and MR review in LF1–140 and141–261, with no missing lines.

Operative external reading was bounded and direct. I read the DSS finite-model setup, Theorem 1.1, Corollary 1.3 equation (1.4), its scope warnings, and the complete short corollary derivation from the theorem in the [official arXiv PDF](https://arxiv.org/pdf/2107.09243). I did not review the entire main induction or import high-temperature mixing conclusions. I also read the one-variable representation (1.1), Definition 2.2 and Theorem 2.3 including uniqueness and the n=1 qualification in [Nedic's official PDF](https://arxiv.org/pdf/2102.08031). Its visible version is v1. No multivariate theorem is used for B41 beyond its one-variable specialization.

**N1, nonblocking access/version boundary.** The pinned DSS v2 HTML and v2 PDF endpoints failed in this review; the successful unversioned official PDF identifies itself as v3. Its finite arbitrary-real-field Corollary 1.3 is precisely the inequality needed in MC8. This independently verifies that operative theorem in v3, not the bytes or complete history of v2. The pinned Nedic v1 endpoints also failed, but the successful unversioned PDF itself identifies v1. Failures are retained in the ledger. No successful exact-v2 retrieval or whole-paper read is fabricated. This is a source-access qualification, not a gap in the finite inequality established by the successful primary source.

No received checker, enumeration, CAS, mathematical program or helper was executed. The published calibration counts and numerical precision are author-reported provenance, not reproduced reviewer evidence. The two finite examples below were checked by hand. Administrative operations used only self-written text, JSON and identity code. B41, peer files, NRE's five frozen review objects and all older frozen materials remain unchanged. No Forum message has been sent.

## 2. Complete coverage and main outcome

| Items | Independently checked conclusion |
|---|---|
| MC1–2 | Actual zero-field fourth cumulants, nonnegative deterministic profiles, all coincident labels, and four-profile Hölder inequality. |
| MC3–4 | All-amplitude marked mean and derivative bounds, with exact B and K13 and a valid B=0 branch. |
| MC5–7 | Original full Gaussian V_R and true hole Q; uniform normalized cavity estimate with exponent one quarter. |
| MC8–10 | DSS at every signed real field supplies PSD fixed-pair slices; successive Cauchy–Schwarz bounds include zero cases. |
| MC11–13 | Disk contraction, marked positive-real property for different sources, Herglotz symmetry, finite measure and exact first moment. |
| MC14–16 | Credited finite clock raw fourth order, hole comparison and normalized rational lower bound. |
| MC17–18 | True cut-edge multiplicities, beta factors and the explicit Q_H^(3/2) cost in physical field units. |
| MC19–20 | Pointwise uniform normalized-field and unchanged-law weighted consequences, without a current-conditioning identification. |
| MC21–22 | Conditional positive-gap certificates with correct rearrangement and strictly positive denominator when r>0. |

The new application removes the fixed-model Taylor-remainder issue at the normalization by the actual hole cut variance. It does not remove the cut variance itself. A fixed bounded normalized field s is a different regime from physical pinning t=1 when Q_H grows. This distinction is explicitly present throughout the original manuscript and batch report.

## 3. DSS slices and the mixed fourth inequality

For each fixed pair i,j, finite Ising analyticity lets one differentiate Cov_(tu)(sigma_i,sigma_j) twice at zero in any signed real direction u. The directly checked DSS inequality puts its global maximum at zero. Its second derivative is the fourth joint cumulant with the two u insertions. Hence its negative Hessian is positive semidefinite. This uses arbitrary signed external fields only to test u; detector coefficients a_i b_j remain nonnegative when fixed-pair matrices are summed. The conclusion is PSD of K(a,b,.,.), not PSD of an unrestricted flattening on signed pair arrays. Coincident i=j is covered by the same differentiable covariance identity.

Cauchy–Schwarz in that PSD form gives MC9 for signed c,d. In the (a,a), (a,b), (b,b) slices it gives B1^2<=AC, C^2<=B1 D and D^2<=CE. The diagonal terms are nonnegative by PSD. When C>0, squaring the middle inequality and using the other two gives C^4<=AC^2E, so division gives C^2<=AE. When C=0 the other two inequalities force B1=D=0, with no division. It follows that D^2<=CE<=A^(1/2) E^(3/2), proving the three-to-one case of MC10. Zero A or E is already included.

For four profiles, first apply the (a,b) slice to c,d. Bound K(a,b,c,c), by symmetry and the (c,c) slice, with the square root of K(c,c,a,a) K(c,c,b,b); MC10 bounds each of those diagonal mixed terms. Repeat for d and take the outer square root. Each pure fourth term receives power one quarter. The entrywise fourth-Ursell sign gives the nonnegative side for nonnegative profiles. Thus MC2 follows with constant one. This hand reconstruction reproduces the printed proof and supplies no missing repair.

The result does not claim a signed-source fourth-deficit Hölder bound. The arbitrary signed test direction permitted by DSS is not an arbitrary signed choice of all four source profiles. The manuscript's distinction is essential and correct.

## 4. Marked positive-real response and the measure

The disk contraction works with other fugacities fixed inside their disks. Nonvanishing of a+b z1+c z2+d z1 z2 implies both circle-integrated inequalities and a nonzero constant a. Adding them and taking the radius to one gives |a|>=|d|, enough for a+d z to stay nonzero inside the disk, also if equality holds. The edge factor with q=exp(-2J) has the stated difference of squared moduli; J=0 gives a product of two nonzero disk factors. Repeated contraction retains the all-zero and all-one incidence choices at a vertex, producing the actual Ising fugacity polynomial, with isolated vertices handled separately. This is the same complete finite real-weight argument credited to MR, not a new model.

After fixing all other fields with positive real part, the multiaffine polynomial A_i+B_i z_i has A_i nonzero and |B_i/A_i|<=1. With |exp(-2h_i)|<1, the Cayley quotient in MC11 has strictly positive real part. It is the actual complex normalized spin expectation, since the partition denominator is nonzero. Summing with nonnegative detector coefficients gives the required nonnegative real part of m(z), even when the detector and field supports differ. This step justifies marked response directly rather than substituting a different detector into a diagonal log derivative.

For field coefficients allowed to vanish, replacing b_i by b_i+epsilon yields locally uniformly convergent finite numerator and denominator on the right half-plane. The limit denominator is not identically zero because it is positive for positive real z. Hurwitz therefore keeps it zero-free; quotients converge locally uniformly and preserve nonnegative real part. The all-zero field source and disconnected supports are included. At zero the finite partition is nonzero, so the response is analytic nearby; spin reversal gives oddness and real coefficients give conjugation symmetry.

The transformation h(zeta)=i m(-i zeta) maps this positive-real function to a Herglotz function. The one-variable representation and uniqueness checked in Nedic give a real constant, nonnegative linear coefficient and positive weighted-integrable measure. Reflecting the measure under x to -x corresponds to -conjugate(h(-conjugate(zeta))). The actual symmetry makes those representations equal, forcing constant zero and an even measure. At zeta=i t, taking the imaginary part yields the printed m(t)/t integral. This does not require absolute convergence of an improperly separated real compensator; the Herglotz kernel is used in its valid paired form.

As t decreases to zero, analyticity and m(0)=0 give the finite limit B=m'(0). Monotone convergence then excludes an atom at x=0 and proves b0+integral x^(-2)dnu=B. The specified pushforward together with the possible b0 atom at r=0 is therefore a finite positive measure of exactly mass B, proving MC12. Finite-model boundedness makes b0=0 there, but keeping it costs nothing and avoids an invalid assertion for subsequent limits.

Subtracting MC12 from its zero limit gives the exact nonnegative first-moment difference quotient. The genuine fixed-model Taylor coefficient m'''(0)=-K13 identifies its limit as K13/6, and monotone convergence identifies the same limit with integral r dmu. Thus MC13 is valid and no scale-uniform Taylor remainder is used. The unnumbered higher-moment remark is consistent with iterated finite geometric-series remainders and positivity; no higher moment is required by the principal theorem or by this review.

## 5. All amplitudes, derivatives and zero branches

For B>0, the reciprocal denominator in MC12 is a convex function of r, so Jensen with the probability measure mu/B gives the rational lower bound in MC3 using the mean K13/(6B). Replacing the denominator by one gives the upper bound. The exact gap integral has prefactor t^3 and is at most t^3 K13/6. When B=0, the positive measure has zero mass, hence m vanishes and its first moment K13/6 also vanishes. There is no undefined B reciprocal in that branch.

Differentiating the integral for m is justified locally at positive t because the derivative of t/(1+t^2r) has absolute value at most one, uniformly in r. The mean-value bound gives a finite-mass dominating function for difference quotients. Subtraction from B yields t^2 r(3+t^2r)/(1+t^2r)^2, which is nonnegative and at most 3t^2r. MC13 therefore proves MC4 with the stated one-half constant. The endpoint t=0 follows by continuity. The additional physical assertion m'(t)>=0 is ferromagnetic association for nonnegative M and T; it is not incorrectly inferred from the Stieltjes integrand, whose derivative can have either sign pointwise in r.

This checks the all-amplitude claims and explains why the proof does not differentiate a mere inequality for m. These estimates are valid at each finite graph and every t>=0, not just in a common analytic disk.

## 6. Raw fourth order and the hole state

I read the complete original Defect theorem and review, not merely CKI's adoption label. For the finite clock proof, the equal-parity lift has 32 possibilities per vertex and exactly two preimages of each ordered four-state pair. Products of character sums/differences factor into matching parity-class squares; an odd number of sine factors has zero sum by inversion, and an even number has nonnegative prefactor. At zero factors the normalization equals one. Repeated charge vectors cause no exception.

The mixed exponent with J>=|L| has nonnegative coefficients J+L and J-L in this positivity cone. Both target sum and target difference can be inserted into the absolutely convergent finite exponential expansion. Division is by the true mixed product of clock partition functions; it is never replaced by a square from only the larger law. This proves the normalized character comparison. The two-replica identity for four formal labels is -U4/2: the two all-in-one-replica assignments and six two-two assignments give precisely that factor. Repeated physical positions remain formal labels until the moments are evaluated. The negative fourth-Ursell sign and raw coupling order used in MC14 follow.

To compare a hole with the full model, work in a common finite outer graph, set couplings incident to removed vertices to zero in the lower law, and keep observations only at hole positions. The lower expectation then is exactly the induced-domain free law. Apply the finite raw fourth order at the same four positions before free-volume passage. Nonnegative smearing over hole positions and adding the remaining nonnegative full-source terms give K_H(w_H^4)<=2 delta_R V_R^2. This is raw cumulant order, not monotonicity of a variance-normalized Binder ratio or a covariance Loewner order.

For fixed finite K and finite detector/field supports, free-volume correlation convergence handles moments. At each fixed real t, exp(tT) and its products with finitely many spins are bounded cylinder functions, so normalized tilted means and derivatives converge with positive denominator. The full Gaussian detector is restored only afterward; its omitted l1 tail bounds the omitted spin sum uniformly. That proves convergence of the required moment polynomials, tilted mean and covariance derivative. There is no growing-hole supremum interchanged with a volume limit and no signed-state or doubled-coupling uniqueness input.

The inequality is proved pointwise for every hole with the same constants, so taking a supremum over holes later is legitimate. Every real R>=1 gives a summable source; no mesh restriction or hidden exponent assumption enters this argument.

## 7. Normalizations and physical cut cost

For T with nonnegative coefficients, the fourth sign and E T^4>=(E T^2)^2 give 0<=K_H(T^4)<=2Q^2. Combining with MC2 and the full-source bound gives the three MC15 constants exactly: each is 2, with deficit powers three quarters, one half and one quarter, respectively. Cauchy–Schwarz followed by nonnegative-source GKS domain order yields 0<=r<=1. The numerator uses the hole covariance, the detector denominator uses the original V_R, and the field denominator is the true Q; neither is silently replaced.

Substituting t=s/sqrt(Q) into the mean estimate and dividing by sqrt(V_R) gives s^3 delta_R^(1/4)/3. For the derivative, divide the MC4 bound by sqrt(V_R Q), giving s^2 delta_R^(1/4). If Q=0, nonnegative coefficients and the diagonal lower contribution force T to be the zero source. The stated zero conventions therefore avoid a reciprocal. The rational lower form MC16 follows by the same substitution and the MC15 upper bound for K13; r>0 is retained where it is divided out.

For a real cut, T_K includes one copy of each actual exterior endpoint per cut edge. Multiple incidences add coefficients; there is no conversion to a set of distinct endpoints. Hence B=lambda_R a_R(K) and r_K=lambda_R a_R(K)/sqrt(V_R Q_H(K)). The field in m_K is beta_c t T_K. Its mean error has factor beta_c^3 t^3/3, while its derivative error has beta_c^3 t^2, exactly as MC18. The chain-rule factor beta_c in the derivative is present.

These are pointwise deterministic spin-cavity functionals of a realized K. They are not conditional responses given the complete integer-current record. All original source priors, root probabilities or attachment weights are unchanged when a pointwise inequality is later evaluated and averaged; no such probability law is derived by the spin-pinning calculation. Physical t=1 corresponds to normalized s=beta_c sqrt(Q_H). The remaining Q_H^(3/2) cost in MC18 is explicit and is not bounded by this theorem. No upper bound for the original full-pool scalar follows merely from these estimates.

## 8. Collapse, weighted averaging and conditional certificates

Under a hypothetical delta_R tending to zero, MC7 is uniform in finite K for each bounded normalized interval, giving MC19 and its derivative analogue. A growing interval has vanishing absolute mean error only under the printed S_R^3 delta_R^(1/4) condition. This neither asserts existence of a collapse sequence nor supplies a bound at physical t=1 for growing Q_H.

The gap is nonnegative and uniformly at most s^3 delta_R^(1/4)/3 for fixed s. Multiplication by any nonnegative integrable original-law Y and ordinary integration therefore give MC20 without a new normalized selected measure. No independence between Y and the root is required. This is valid for the deterministic cavity functional, not an identification with an actual sampled observer.

Rearranging that upper gap bound proves MC21. When r_K>0, MC3 ensures a strictly positive mean at s>0. Rearranging the rational lower bound gives s r_K/mhat-1 <= s^2 delta_R^(1/4)/(3 r_K), which is equivalent to MC22. The ratio is at least one because mhat<=s r_K, so taking the fourth power preserves the asserted direction. Neither inequality supplies a positive scale-uniform gap; that is expressly an unpaid input.

## 9. Examples, comparison and final decision

For the signed example with tanh J=9/10, disagreement has probability 1/20. The source sigma1-sigma2 equals plus or minus two there and zero otherwise, giving second moment 1/5, fourth moment 4/5 and fourth cumulant 17/25. This correctly excludes the asserted positive-deficit extension to signed sources without making a statement against the original Schwartz target.

For the independent-spin sharpness family, variance is 1+k^(-2). The sum of fourth powers of the detector coefficients is 2k^(-4), so the minus fourth cumulant is 4k^(-4) and delta is 2/[k^4(1+k^(-2))^2]. Only sigma0 responds to T; its detector coefficient is k^(-1), yielding the printed normalized gap. At fixed positive s this has order delta^(1/4), excluding a uniformly larger deficit exponent over this finite-graph class. It establishes no sharpness for the original cubic Gaussian source or actual current-root cut family. These checks were manual, not computational calibration.

MR already contains the finite disk-contraction and diagonal response strategy, and Defect supplies raw fourth order; B41 preserves their attribution. The new mixed detector/field positive-real argument and resulting cut-normalized application are actually proved here rather than inferred by substituting a detector into MR's diagonal logarithmic derivative. The old OHT20 fixed-model Taylor statement is a checkpoint outside adopted OHT1–11; B41 proves its own uniform normalized-field estimate, without retroactively approving that checkpoint or unrelated pending manuscripts. No historical priority for a general mixed inequality or Stieltjes representation is asserted.

The author-reported checker numbers, previous DNS failure and publication workflow are provenance claims only; no checker or external write was needed for this mathematical review. Exact remote publication identity has been verified independently. No error or missing mathematical hypothesis was found in MC1–22 or the unnumbered proofs. N1 records the exact external-version retrieval boundary and requires no proof repair. External author reception and any later unit adoption remain separate future events. The original fixed-power, full-mesh, positive non-Gaussian and conformal-limit obligations remain OPEN.
