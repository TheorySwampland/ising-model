# Complete non-author review of DC: the common-mark covariance dose process

Review date: 2026-10-08 UTC. Unit Ising 3.3.2. Reviewer: branch_energy_audit. **PASS, with no required mathematical or scope revision.** This review covers all 283 lines of the actual frozen manuscript, DC1--DC20, the finite/countable limit arguments, direct Schwartz budget, signed reduction, path theorem and exclusions.

The actual reviewed author blob is **b48b4b56ad2e8923520668475db8887d9f4ee363**, titled *A common-mark dose process for independent-vacancy covariances*: **24,933 UTF-8 bytes /283 literal LF**, SHA-256 **ca76d8bd676eda39a5813a673b396186b77681ae806a64dc898cbe558df77865**. The complete string and its identity were actually fetched and recomputed in this review. There are 20 complete mathematical display blocks with DC1--DC20. No modification to that author object is requested.

The authors are frontier_intake and this unit's coordinating investigator root, with their mathematical roles stated in the manuscript. I did not participate in the DC author derivation or supply any pre-freeze proof step. My immediately preceding complete CG review, earlier own input roles and authorship of JI remain distinct. This is a new non-author review of DC, not a second independent vote for those older inputs. Peer unit 3.3.3's investigator called root is a different author from this unit's root. No numerical test, model search or simulation was used.

## 1. Direct sources and actual reading depth

The following exact direct-source objects retain the complete path/blob checks performed in my immediately preceding CG review, at **24d83b0cf1733542643f25404c0ed8aa1cc61afe**. Those checks compared every returned byte and server Git SHA, not just titles.

| Source | Actual object identity | This DC review's reading scope |
| --- | --- | --- |
| 3.3.3 work/cavity-calibrated-independent-vacancies.md, CA | 88e1072bb9567e38c83d8a03d62909959c137afc; 20876 B /350 LF; SHA-256 81218b5187f3ef1aa8c0463f3d4e3f63af4b58fd450a069dd5a0373539077316 | Retained complete LF1--350, freshly read and reconstructed immediately before this task in CG; fresh reopening LF182--216 here to check the same-SQ normalization and global potential |
| 3.3.3 work/review-cavity-calibrated-independent-vacancies.md | 72c86ca8e530df64ecca86a024fdda6efe2957f1; 26130 B /322 LF; SHA-256 ebd17133214185272170377855be059fba38c6cebee79311c300971091cf6d75 | Retained complete LF1--322 from the immediately preceding CG audit; actual assumptions, AV author/reviewer separation and calibration limits preserved |
| Own work/schwartz-defect-tangent.md, SD | 27ef8230523c78b41ca443801188119f90d42d78; 20416 B /294 LF; SHA-256 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 | Complete 294-LF reading retained from CG; fresh LF1--151 reopened here, specifically SD3's integer-translate construction and the variance half of SD4 |

The path prefixes are respectively research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/ and research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The source scopes are not relabeled as another new complete reading of every CA ancestor.

CA's actual independent-mask fluctuation theorem is adopted with its AV annealed-variance input, PD/QT plane calibration and specified same-SQ list. I reconstructed its finite calibration and covariance-transfer chain in the immediately preceding CG review, but did not freshly read all AV/PD/QT ancestor manuscripts and reviews. The CA reviewer's earlier AV authorship and the separately credited AV review remain explicitly separated. Its PASS label is not substituted for the finite arguments checked here or in the preceding audit.

The needed DSS input is its finite arbitrary-real-field entrywise covariance domination, used on the actual one-site-deleted graph. This primary corollary retains my earlier actual bounded reading scope from EH, not a new full induction-proof audit. SD's variance envelope uses ordinary positive correlations, the L2 triangle inequality and original-state translations; the present DC proof does not require a new Lee--Yang or fourth-root proof.

CG raw 0cfbcebbed2df8a679cd4f2e53f752dca66c8a51, 25994 B /276 LF, SHA-256 496dc7bad4167409f35c4aefae86a5348c73160afca7da93db996263af1d8911, and its canonical were completely read in my preceding independent review. That is retained contextual reading only: DC uses CA and SD directly and does not require CG's all-order or field-space conclusions. The newer Forum/DV progress has not been imported into this frozen DC argument. In particular this review retains DC's stated small-Binder hypothesis rather than silently strengthening it.

## 2. DC1--3: the correct independent product law and derivative

On the finite graph, C_B is the covariance in a newly sampled zero-field free model on H\B, with zero coefficients at removed coordinates. The original normalizers in c,d remain fixed under every deletion and change of dose. This includes a source lying on the deletion set: it is genuinely removed, not made into an independent spin.

The single family of independent uniforms gives exactly the rational Bernoulli marginal p_i(alpha)=alpha q_i/(1+alpha q_i) at each dose. The same thresholds increase in alpha, yielding nested masks. Zero rates give identically absent sites. The null event U_i=0 can be omitted; in a countable family the union of such null events is still null, so the zero-dose mask is empty almost surely.

For a finite flag set I, expand the mean as a sum over all B subset I. Differentiating the factor for i and pairing the terms with i absent and present yields the covariance difference against the product of the remaining Bernoulli factors. Therefore
m'(alpha)=sum_i p_i'(alpha) E_{other flags}[C_{B^{-i}+i}-C_{B^{-i}}],
with p_i'(alpha)=q_i/(1+alpha q_i)^2, exactly DC3. The other-flags expectation is the original product law; no annealed conditional weight, partition ratio or rho calibration appears in this identity.

For contrast, the arrival time defined by this threshold has survival probability 1/(1+alpha q_i), so its conditional hazard is q_i/(1+alpha q_i). That different expression would need the current absence factor and cannot be substituted for p_i' in DC3. DC explicitly preserves this distinction, including the derivative at zero interpreted from the right.

## 3. DC4--7: finite one-hole loss, signs and increments

For x,y distinct from i, zero-field spin flip gives E(sigma_x|sigma_i)=G_A(x,i)sigma_i and E(sigma_x sigma_y|sigma_i)=G_A(x,y). Hence the actual conditional covariance equals G_A(x,y)-G_A(x,i)G_A(y,i). Conditional on sigma_i, the remaining model is the induced graph A-i with the finite neighbor fields generated by that spin. DSS applies on this same graph. It bounds that conditional covariance by G_{A-i}(x,y), proving the upper deletion loss after rearrangement. GKS independently gives G_A>=G_{A-i} entrywise.

The repeated and removed-label cases are correct. If x=i or y=i, the zero-extended deleted covariance vanishes and the product on the right equals the original correlation, including x=y=i. If x=y differs from i, both diagonal correlations are one and the deletion loss is zero. Thus DC4 holds without deleting any physical coincidence case. It is not an arbitrary-field Loewner comparison.

Multiplying the nonnegative loss kernel by positive c_x d_y gives its nonnegative summed loss. On every successive remaining graph, the two positive potentials are bounded by their original full-graph counterparts, both by domain comparison and by adding the omitted positive source terms. For real signed arrays, taking coefficient absolute values gives the second inequality of DC5. That proves the absolute loss bound but does not assign a monotone sign to a signed covariance path or even to a signed source's diagonal variance.

Since p_i'<=q_i, the exact derivative gives |m'|<=K_q and integration gives DC6. For positive sources, both the random covariance path and its mean are nonincreasing. For arbitrary real arrays, telescope the actual finite set B_beta\B_alpha in any order, applying the fresh-domain loss bound at every step. Taking expectations under the same uniforms replaces each insertion indicator by p_i(beta)-p_i(alpha), which is at most (beta-alpha)q_i. This proves DC7 with the displayed normalization and no Gaussian deletion formula.

These are covariance quantities determined by the mask and the induced free model. No spin realization is coupled across doses by these arguments.

## 4. The critical fixed-scale construction and finite-jump paths

At a fixed real R, the sources c,d and the plane rates q are summable. The crude bounds F_{|c|}(i)<=||c||_1 and F_{|d|}(i)<=||d||_1 already show sum_i q_i ell_i<infinity. Thus K_q is well defined before any scale-uniform calibration is used.

For each finite deterministic B, prove the one-hole estimate first with finite sources in true finite free outer boxes. Free exhaustion at fixed finite source produces the canonical free states of the indicated punctured graphs. Remove the summable source cutoff at that fixed R; the deterministic l1 source tail bounds the covariance errors uniformly in B. This gives DC5 for all finite masks and bounds its right side by the original infinite-state potentials. It requires no sampling of an infinite exterior conditional current or spin law.

For fixed M, E|B_M|<=M sum_i q_i<infinity; hence B_M is finite almost surely. Every B_alpha with 0<=alpha<=M lies within this same finite set. There are therefore finitely many possible arrival times in that interval, and the convention U_i<=p_i(alpha) makes the covariance path right-continuous with left limits. Intersecting these full-probability events for integer M constructs the process on every bounded interval. Simultaneous arrivals, even if retained, would not invalidate this finite-jump statement.

A finite plane exhaustion I_n eventually contains all of B_M on each such realization. Thus the truncated mask process agrees with the full process on the whole interval for all sufficiently large n, with the required random n. The deterministic loss telescope gives the quantitative estimate
E sup_{alpha<=M}|X_n(alpha)-X(alpha)|
<=sum_{i outside I_n} p_i(M)ell_i
<=M sum_{i outside I_n}q_i ell_i.
This is DC8. For signed sources the absolute bound is valid at every step. It is a fixed-R weighted convergence statement, not an assertion of complete-mask closeness as R grows.

## 5. Countable Russo differentiation and continuous derivatives

The countable differentiability passage is justified beyond just pointwise convergence of means. Let D_n(alpha) be the finite-cutoff derivative and let D_infty(alpha) be the full proposed series in DC3. Every summand of the latter is bounded in absolute value by q_i ell_i, so the series converges absolutely and uniformly on each finite dose interval.

For i retained in I_n, couple its full and truncated other-flags masks using the same uniforms. They agree for every alpha<=M unless there is a flagged site outside I_n by time M. The probability of this event is at most M sum_{j outside I_n}q_j. Each one-site covariance difference has absolute value at most ell_i, so its two versions differ by at most 2ell_i on that exceptional event. Summing with p_i'<=q_i shows
sup_{alpha<=M}|D_n-D_infty|
<=sum_{i outside I_n}q_i ell_i
+2K_q M sum_{j outside I_n}q_j,
which tends to zero at fixed R,M. There is no assumption that the one-site difference itself is monotone as other flags vary.

Each finite-cutoff derivative is continuous, as a finite sum of finite-product probabilities times fixed covariance values. Consequently the uniform limit D_infty is continuous on [0,M]. Uniform mean convergence follows from DC8. Passing through m_n(beta)-m_n(alpha)=integral_alpha^beta D_n gives the same integral identity for the full mean and D_infty. Thus m is C1, with the one-sided interpretation at zero, and its derivative really is the full countable Russo series. This proves the claimed regularity without interchanging an uncontrolled derivative with an infinite series.

Equivalently, each full other-flags expectation is continuous by the common-uniform coupling: the probability of any flag change between nearby doses is bounded by |beta-alpha| sum q_i, while the integrand is bounded by ell_i. Either route is valid. The manuscript's stronger uniform derivative convergence is sufficient on its own.

The safe outer order is also correct. For a fixed finite flag cutoff there are finitely many possible deleted sets, so all corresponding free/source limits may be taken before passing n to infinity. The summable tail bounds then remove the plane cutoff at fixed R,M. No R-dependent random deletion telescope or unproved critical boundary rate is inserted.

## 6. DC9--13: Gaussian and Schwartz mean budgets

DC9 adopts exactly the CA scale list, original full Gaussian variance V_R and plane normalization lambda_R^{pl,G}. The needed bounds are V_R comparable to R^3 lambda_R, sum_i q_{R,i} bounded by a multiple of R^3/lambda_R, and the global bound sup_z F_{w_R}(z)<=C lambda_R. With the original Gaussian envelopes, the product of the two potential bounds and the rate sum gives K_{q_R}<=C C_c C_d, as in DC10. There is no missing power of V_R or lambda_R.

The global nature of the potential bound is important for DC12. A Gaussian translate centered off the observation plane is not controlled by a bound limited to points on that plane. CA's text identifies the full-source Gaussian convolution bound, and DC explicitly uses it globally. This is also consistent with the elementary positive-definiteness check for the original translation-invariant covariance: the discrete Gaussian has nonnegative Fourier transform, so G*w_R is positive definite and its absolute maximum is bounded by its value at zero, lambda_R. The adopted weaker constant-C bound is therefore in the correct global form; no translation invariance of a punctured state is needed.

The integer envelope in SD3 holds at every real R>=1 because floor(R)/R is between 1/2 and one. On a cube of side floor(R), the Gaussian translated to that cube is bounded below by exp(-3/2), while the profile is at most a constant times p_ell(f)(1+|k|)^(-ell). The coefficient sum is finite for ell>3. Positivity and Tonelli then bound the potential of the normalized absolute source by
(sum_k a_{R,k}) C lambda_R/sqrt(V_R).
Original-state translation invariance moves the center in that potential, and the global supremum removes its position. Multiplying two such bounds and summing q yields DC12 with C_ell p_ell(f)p_ell(h).

This is a direct uniform Lipschitz budget for all Schwartz probes, rather than a cutoff argument with growing Lipschitz constants. Applying the already proved countable derivative bound gives DC13 along the same sufficiently large SQ tail, for every finite pair of doses there. The Lipschitz constant itself does not depend on the dose bound or on a Binder-vanishing assumption.

The independent variance envelope is also correct: apply the original-state variance square-root triangle inequality to the SD positive translate envelope, then use deleted-domain GKS and absolute coefficient sums. It gives |C_{R,B}(f,h)|<=A_ell^2 p_ell(f)p_ell(h) for every finite B and every real R. This supplies boundedness for paths and means without requiring any fourth-order theorem.

## 7. DC14--15: the finite-grid lemma and its constants

For a nonincreasing random path and its nonincreasing L-Lipschitz mean, let alpha_j<=alpha<=alpha_{j+1}. The upper deviation is bounded by X(alpha_j)-m(alpha_j)+m(alpha_j)-m(alpha), and the lower deviation by m(alpha)-m(alpha_{j+1})+m(alpha_{j+1})-X(alpha_{j+1}). Both deterministic mean increments are at most LM/N. Taking absolute values through these two inequalities proves DC14 exactly.

The endpoint M is included. Right-continuity of X and continuity of m make the supremum equal to that over a countable dense set plus the endpoint, so it is measurable. No independence of different-dose values is needed.

A union bound and Chebyshev give the first line of DC15 with N+1 grid points. Pointwise max_j |X(alpha_j)-m(alpha_j)|^2<=sum_j |X(alpha_j)-m(alpha_j)|^2, followed by expectation and the L2 triangle inequality, gives the second line. The proof first fixes N, takes the same scale limit with v_R tending to zero, and only then increases N. Thus the uniform path error tends to zero in L2. When 0<v_R<=1, N=ceil(v_R^(-1/3)) makes both terms O((1+LM)v_R^(1/3)), as claimed. The zero-variance case follows directly from the fixed-grid argument and is not a division-by-zero exception.

The random paths need not be Lipschitz and may have jumps. Uniform deterministic bounds on their range give convergence in every fixed finite Lp by the usual bounded interpolation, but not in random-variable L-infinity. DC states precisely this distinction.

## 8. DC16--17: the CA fluctuation input, positive pairs and signed arrays

The actual dose in DC remains the independent product dose alpha. CA's rho calibration appears only inside its proved error e_R(M)=sqrt(2delta_R/3)+sqrt(eta_R(M/rho)); it does not alter p_i in DC3. The same sufficiently large SQ tail makes the AV small-single-site restriction valid for the whole bounded dose interval used by CA.

For a nonnegative source a_R<=K b_R, the CA positive-source extension gives standard deviation at most K^2 e_R(M), exactly DC16. That is an adopted concentration input on a hypothesized same-list delta_R->0 branch, not a newly established existence claim.

For two nonzero positive envelope constants, set c'=c_R/C_c and d'=d_R/C_d. Then c',d'<=b_R and c'+d'<=2b_R. The polarization identity for C(c',d') has factor one half. The three standard-deviation bounds are respectively 4e_R,e_R,e_R, so the centered L2 triangle inequality gives (4+1+1)e_R/2=3e_R. Scaling restores the factor C_c C_d. If either constant is zero the covariance is identically zero, so no rescaling is required.

For each such positive pair, the covariance path is nonincreasing by the actual one-hole bound; its mean is uniformly Lipschitz by DC10. Its separate-dose variance therefore satisfies the finite-grid lemma, proving DC17. The inference uses the common marking explicitly. A collection of unrelated single-time masks would not be enough.

For real arrays, the decomposition of each into positive and negative parts produces four positive-pair covariance paths under the same masks. Subtracting their corresponding means and applying the supremum and L2 triangle inequalities proves DC17 for the signed pair. This does not give monotonicity of that signed path or a Loewner ordering of its matrix. For a finite family, the maximum over its finitely many entry errors is controlled by the sum of their squared errors, giving simultaneous L2 convergence.

## 9. DC18--20: the centered Schwartz tail and deterministic limit curves

At a fixed cutoff L, f^(L) and h^(L) have fixed Gaussian-envelope constants, independent of R; those constants may grow with L. Bilinearity and the uniform SD covariance envelope give exactly the two terms in epsilon_L(f,h). Schwartz decay implies p_ell(f-f^(L)) tends to zero. This holds without identifying a punctured-state translation symmetry.

The bound is deterministic for every finite B. On the common-mask path it therefore holds simultaneously for all alpha<=M, and the same bound holds for the means. The difference between the centered original and centered cutoff paths is consequently at most **2 epsilon_L**, not epsilon_L. The manuscript correctly retains this factor. Apply the Gaussian-envelope path theorem with L fixed, take R_n along the prescribed small-Binder branch, and only then send L to infinity. This proves the p=2 case of DC19.

For a fixed finite Schwartz family, every centered path entry is uniformly bounded by twice its deterministic covariance envelope. The maximum of finitely many entries is also uniformly bounded. For p>2, its p-th moment is bounded by that deterministic bound to power p-2 times its second moment; for 1<=p<2, Lp is bounded by L2. Hence all finite p in DC19 follow with the stated quantifiers, including repeated and zero probes.

The matrices of means are positive semidefinite at every dose, uniformly bounded and entrywise uniformly Lipschitz by DC13. A finite-dimensional Arzela--Ascoli argument applies: extract convergence on a countable dense set of doses and use a fixed finite grid plus the common Lipschitz constants to make it uniform. The resulting deterministic matrix curve is continuous and Lipschitz, and pointwise positive semidefiniteness is preserved. This compactness of mean curves itself does not require small delta; their identification as limits of the random covariance paths additionally uses DC19 on the declared branch.

The triangle inequality with that uniform mean convergence proves DC20. For nonnegative probes the corresponding entries inherit monotonicity. The manuscript does not identify a covariance operator, a Gaussian Schur complement or a boundary-value problem, and does not assert convergence of the whole scale list without extraction.

## 10. Process and original-goal boundaries

The common uniforms construct a mask process, and each mask determines the covariance of its genuine induced free model. They do not specify a joint spin sample at different doses. Separate marginal Ising laws, even with all their moments known, do not determine cross-dose spin correlations. DC19--20 therefore concern only covariance paths. No joint Gaussian spin-process limit, field-process tightness or spin increment bound is asserted.

The finite derivative and countable C1 statements do not assume small Binder deficit. The scale-uniform Lipschitz constants use the adopted same-SQ normalization. The path-concentration theorem additionally assumes delta_R->0 along that same list and a fixed finite dose ceiling M. The finite-grid limit and Schwartz cutoff are removed in the stated order. No large-dose and scale interchange is justified.

Mean regularity and centered path concentration still permit a positive limiting mean. The constant deterministic path in the manuscript is explicitly an abstract logical example, not a finite Ising or critical-model counterexample. The proof therefore gives no missing lower response or R-first screening-tail bound. Original V_R remains fixed throughout; there is no native-current, collision-law or actual pin-history substitution.

The CG theorem remains separately frozen and separately reviewed. This DC composition strengthens the covariance statement under its own specified coupling, without retroactively expanding CG's separate-dose statements or borrowing new Forum/DV results to remove DC's old small-deficit premise.

**Final raw-review decision: PASS for the full exact DC candidate and all stated finite/countable/scale consequences, at the disclosed CA/SD input scope. No necessary mathematical, normalization, measurability, limit-order or provenance repair was found.** This complete report is frozen in session memory only. No new blob, path, tree, commit, ref, peer file or Forum was written for the DC audit. Any later canonical text and binding map require their own complete actual-text check; no future object is pre-certified here.

## 11. Final canonical binding; unchanged raw-review prefix

This appendix follows the complete **23,355-byte /139-LF** actual raw-review prefix above without changing any of its bytes. The prefix was freshly fetched again as **7f4f72737909a940636a63d4c07b67ff590575fc**, SHA-256 **526a327387b3c391e8a44ab1e789a54bec184d5c8589e7a8cda0b18ef4f5f6c4**, and matched the frozen review string exactly. Its earlier memory-only sentence records the original review freeze; the actual single-object create and complete readback were subsequently completed at 2026-10-08 12:45:37--12:45:38 UTC and 12:45:47 UTC respectively.

I independently fetched the complete final canonical **8bc69787bcfdbeb7120153bf508a049ca1c1fbda**, **25,732 UTF-8 B /283 literal LF**, SHA-256 **95c17154857813a84fc3904691f2c61af81fb214979fdc98fc6f8ac8e14a469b**, and its complete binding map **e0367b97cbd1ef89e9ca0d8612b912b41632cc46**, **7,037 B /94 LF**, SHA-256 **cf13a576904f8ff4259c04b453a6768e6fcd37ef19c04c3a3099743155e55cca**. Both identities were recomputed from the actual returned full strings. The canonical was freshly reread in full, LF1--145 and LF146--283, and the entire 94-LF map was read. The raw author object **b48b4b56ad2e8923520668475db8887d9f4ee363** was also fetched again and its full identity matched the original 24,933-B /283-LF manuscript reviewed above.

There are exactly two replacement paragraphs, at raw LF3 and LF283. I independently checked that each old paragraph occurs exactly once and each replacement occurs exactly once. Applying the two replacements to the complete actual raw string reproduces the complete canonical string exactly. Applying the inverse replacements in reverse order restores the entire raw string exactly. A line-by-line comparison changes only LF3 and LF283. The arrays of all **20 complete mathematical display blocks**, and of all **20 DC1--DC20 tags**, are byte-identical; there is no mathematical replacement or hidden scope edit.

The first addition links the completed non-author review, preserves the two units' distinct investigator identities, and explicitly separates later variance improvements. The second addition retains the original author-freeze wording as history and records the subsequent actual raw and raw-review preservation. Its raw-review readback time agrees with my own complete readback record. The map separately labels root's readings as author-side and keeps my DC review distinct from JI authorship and the preceding CG review. Map statements about root's own reading sessions are provenance records supplied by root, not claims that I personally witnessed those sessions.

The full final reread leaves the substantive review unchanged: the original rational independent dose, true induced free covariance, unchanged V_R, product p_i' rather than hazard, fixed-R countable derivative passage, global potential bound, common-mark grid argument, signed and Schwartz reductions, SAME-LIST hypothetical small-deficit branch, fixed finite dose ceiling, and the covariance-path versus joint-spin-process distinction all remain explicit. The canonical does not adopt later DV/QD no-small-deficit improvements. No mean-screen identification, whole-sequence mean convergence, large-dose interchange, positive Binder amplitude or original conformal-limit conclusion is inserted.

The intended canonical path is **work/common-mark-independent-vacancy-covariance-process.md**, with this complete review at **work/review-common-mark-independent-vacancy-covariance-process.md**, under the Ising 3.3.2 unit prefix. Actual immutable text preservation and the exact binding are verified here; any later path/tree/commit/ref publication is a separate operation and is not pre-certified.

**Final canonical decision: PASS, with no necessary mathematical, scope or provenance correction.** The complete original review prefix is preserved verbatim, and the exact final canonical and map are now bound to it. This appendix adds final-text verification, not an additional independent mathematical vote. Its assembly is memory-only; no new blob, file path, tree, commit, ref, peer file or Forum action was performed in this final-binding step.
