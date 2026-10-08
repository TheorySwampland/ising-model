# Complete reconstruction review of the symmetric-resolvent odd-mass reduction

Date: 2026-10-08 UTC. Reviewer: occupied_proof_review, unit Ising 3.3.2. The revised WQ derivation is by root and frontier_intake. I did not develop its weighted-exploration, symmetry/Hessian or moment-reduction arguments. After reading root's separate refinement proposal, I independently checked that argument before the revised manuscript froze and suggested spelling out that p is fixed and finite. Those were review activities, not an additional author proof. I previously authored CPB and TS/FS and completed SM/SB reviews; reuse of those inputs is disclosed and is not counted as another independent review of my own work. My earlier commuting-kernel hint for DS is unrelated to the present proof.

## 1. Verdict and exact objects

PASS for the complete revised WQ1–WQ20 argument and the exact canonical manuscript identified below. No mathematical correction is required. The result is a rigorous reduction of actual collision-conditioned mass moments to actual total-odd mass moments. The sharper quadratic error and the separate all-fixed-finite-p reduction are both established, with their different input requirements retained.

I read the entire first author version, the complete root refinement proposal, all 317 lines of the revised author version, and the complete final canonical version. The first version's valid but weaker first-derivative argument was not treated as a review of the new mathematics. I independently reconstructed the reflection cancellation, global Hessian estimate and deterministic total error in the revised text, as well as its unchanged scalar and current-law inputs.

| Object | Git blob | Bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| First WQ author version | fc507e81314e0b877b0624f397946e3104cf9d70 | 21152 / 273 | 2389e6da0640e6f0198e5d6baaeddc453ca29d80f7d331c1f3e3bdca56bbc58f |
| Root's refinement proposal | f220985667c3a2bc683f154dc6d65835b764f80a | 2872 / 19 | d701bfe9959aaa351ed80c3bf1b598363070faf6eac65d2b61ab44f41687f242 |
| Revised WQ author version | 05423dcf81ecbf66d66c6b6a760275769523a488 | 25685 / 317 | 8a9fce2d35be6f8706031f75109885f5c317cfd5a92aa43e62762a5b02d02f14 |
| Substantive revision record | 9bee16dd9603c2a93481dcb93972e7f9b33c6146 | 16983 / 142 | 0ce16004f86047a8a14db912274735e154fc4e7daacc1fec8d112a14ff225014 |
| Final canonical proof | 2627fdfbd0e6edea63db53fb38fc0cea8c16f0f6 | 26905 / 317 | 52f61f5e6c52dbd43a25693444506047093d14161919320aa314bf9078c62a56 |
| Revised-author-to-canonical map | 94d38cdef3b0fb1fc8e410e2a4394c65d1410331 | 6401 / 40 | e3093d7522d2d2468985981e2176171bd04beac7cbd8bf656e503070b08c14d7 |

The canonical path is work/self-source-odd-moment-reduction.md in this unit. All identities above were computed from actual fetched text. A session-store reset occurred during preparation. I restored the actual saved manuscript/map objects, rather than assuming an unwritten review had survived. There was no earlier frozen WQ review prefix to preserve; this is the first complete frozen written review.

The 17 sequential substantive replacements have exactly one applicable occurrence at each stage, produce the entire revised author text, and invert exactly to the entire first version. They change mathematical formulas and conclusions; mathematical-display identity between those two versions is not claimed. The separate three canonical replacements likewise have unique occurrences and reproduce all canonical bytes, with full inverse recovery. These three change only contributor/review navigation, the actual WX publication history, and revised-raw preservation history. All 21 displays and all 20 WQ tags are byte-identical between revised author and canonical versions. Text outside the displays was also read and compared.

## 2. Source reading and adopted assumptions

The table distinguishes complete-file binding from fresh reading scope. A full-file hash is not a claim that every result in that source received a new complete mathematical audit.

| Input | Actual blob | Bytes / LF | SHA-256 | Reading for this task |
| --- | --- | --- | --- | --- |
| WX canonical | b3b0120663fcc0d70052790356d7f9bb1b4e3ac7 | 27236 / 323 | cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2 | Complete text; reconstruction of the finite law, resolvent, exploration and fixed-scale passage |
| WX author version | 0eb10fe7c38d2d7dd369780d6ea7ca99247f4cbe | 26572 / 323 | c692913e0dfe41c3af36c092122f06efa435d8cfaa3b690286aaa110abde1178 | Full comparison with canonical; three prose-line differences, no change to the used exploration proof |
| FM | 0737ca3d32e3fbb2078b86e61830b2560bdb92c7 | 18060 / 307 | 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a | Lines 1–64 and 253–307: fixed-pair matrix proof and positive-source Minkowski |
| PC | 3571a9631fc76917a80bf74ad92fb48e89237c91 | 12381 / 293 | f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa | Lines 1–120: original-state positive-source comparison mechanism |
| SO | fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701 | 24186 / 294 | 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a | Lines 76–200: exact auxiliary law, repeated marks, conditional support, complete-record passage |
| EC | a6fb1ffd23f61bc497d38ae3ff9131dcc761cc63 | 17042 / 297 | 111fb52d234f1bd1ceb6abedc31cf4e470349d3fbdc94662345f6e82fae6bf1c | Complete text read; adopted conditional-support and exact coupling-bound arguments reconstructed |
| SG | 22771a99697143861cf82558d14db4f56ecc305f | 8468 / 164 | 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a | Lines 1–86: model, retained primary hypotheses and non-strict susceptibility lower bound |
| MS | 7561d5417e1bf8fe1140139ada40ab6290694c3d | 13754 / 314 | 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 | Lines 86–145: fixed-dilation and smooth-source comparisons |
| SM | c979d46cbec1fa60fd524d72a55d55d31984e2a8 | 22621 / 349 | 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07 | Its actual-law clearing/first-moment reconstruction from the immediately preceding fresh reading of lines 1–214 is retained |
| SB | 858e202d49151814556553d45359d31920710184 | 19282 / 258 | a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09 | Lines 182–221 freshly read here; lines 1–181 freshly read in the immediately preceding review and retained |

WX was additionally fetched at actual research commit 994eb50d57209c2b8093683e36805397c82ae1a6 and path research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/self-source-weighted-odd-exploration.md. Its complete-file digest matches the canonical row. The proof does not depend on the status label of its separate review, which I did not use as a substitute for reconstruction.

FM is this unit's work/fourth-cumulant-matrix-and-field-comparison.md; PC is unit 3.3.1's work/positive-source-clock-and-defect-adoption.md. Their adopted objects are identified from commit 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7. SO is the actually published work/self-source-total-odd-occupation.md at 6ef008bd3519a0889e1ad87d9b856daa484a16bb. SM/SB are the actually published batch32 inputs at 511bb633b9fea4a6377ec56cbca23174b99c7188. EC, SG and MS are the snapshots expressly identified in WX's source table through 33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a. Those exact blob identities fix the adopted text, without ranking units.

The primary Ding–Song–Sun arbitrary-real-field covariance theorem is an explicitly retained premise of FM. I reconstructed its finite differentiation and contraction here; I did not newly reopen or audit the whole primary paper. Similarly, the FSS infrared theorem underlying EC's critical coupling bound, the Duminil-Copin–Panis/infrared inputs of SG, and the fixed-source vacuum localization/local-current-convergence inputs of SO retain their stated earlier adoption scopes. My review does not silently promote a quoted theorem to a new primary-proof audit.

SD is credited as a source of the prior positive-source method in the author ledger. I did not freshly read SD for this review: WQ gives its needed integer cover and limiting argument explicitly, and FM/PC supply the adopted scalar principle. I also did not newly audit every result of OC, CPB, SV, the reflected screen, or the unrelated hard-window manuscript. The actual fixed-source construction is the one retained and reconstructed in SO's stated passage; it is not replaced by a new infinite-current assumption. No DS spectral supplement or general averaged-loss conjecture is an input.

## 3. The physical experiment and exact auxiliary change of normalization

The target is a fixed nonzero nonnegative smooth compact profile f, with f_R(x)=f(x/R), in the prescribed critical infinite free state. Its lattice support is nonempty for all sufficiently large real R because f has a fixed positive cube. All finite boxes used first contain its complete support and keep the same coefficients. The target Q samples four ordered physical marks with density product(f_R) G_ab G_cd/V_R squared and then two original sourced currents with boundaries a triangle b and c triangle d.

Parity cancellation does not erase physical marks. The event E_4 asks that all four occurrences' locations be in one complete positive-union component K. Its original probability is D_R/(2V_R squared). O_R counts f_R-weighted vertices incident to odd edges of the total current n_1+n_2 in K. It is a function of the total current, not either individual color's native component. Consequently 0<=O_R<=M_R pointwise.

For the auxiliary finite experiment, the endpoint density is product(f_R) G_S/M_{4,H}, where S is the symmetric difference of the four occurrences. The currents have boundaries (S,empty). For fixed total edge counts k, the incidence-map rank gives 2 to the power |k|-|V(H)|+c(k) allocations to any feasible first-color boundary. The original factorial weights supply exactly those labelled-edge-copy binomial counts.

On E_4, both original pair boundaries and the auxiliary boundary assignment are feasible: the one component carrying every physical mark has even cardinality for each relevant parity set, and every other component has no source. Thus their total-current numerators agree, including coincident and cancelled tuples. The conditional law of ordered marks and total current is identical, while the auxiliary joining probability is D_H/(2M_{4,H}). This is equality of the total-current law needed for M and O; it does not identify the two different colored source assignments before summing their allocations.

The all-equal fourth kernel equals two, and all fourth kernels here are nonnegative. Therefore D_H>=2 sum_x f_R(x)^4>=c_f R^3. Also M_{4,H}<=W_R^4<=C_f R^12. This proves the uniform cost 1<=2M_{4,H}/D_H<=C_f R^9. The original collision normalizer D_H/(2V_H squared) is retained separately and is never set to a positive constant.

## 4. Positive-cone fourth-root and mixed scalar comparison

FM starts from the finite arbitrary-real-field inequality Cov_h(sigma_i,sigma_j)<=G_ij. Along any signed field direction r, the analytic covariance has a maximum at zero. Its second derivative is the fourth cumulant, proving -kappa_4(sigma_i,sigma_j,M_r,M_r)>=0 for each fixed pair. Contracting that pair with a_i a_j for a nonnegative source a proves that the Hessian of D(a) is positive semidefinite on the positive cone.

Convexity of D alone is not enough to take a convex fourth root. Here the four-homogeneity and convex unit sublevel supply the correct argument: writing A=D(a)^(1/4), B=D(b)^(1/4), the source (a+b)/(A+B) is a convex combination of a/A and b/B. Its defect is at most one, proving Q(a+b)<=Q(a)+Q(b). Positivity for nonzero nonnegative sources follows from the diagonal fourth-kernel lower bound. Zero-source cases are immediate, and no signed-source norm is asserted.

The fourth root is monotone on nonnegative coefficients because the complete fourth kernel is entrywise nonnegative. Fixed-source free exhaustion and then l1 source truncation pass these statements to the infinite state: spin sums are bounded by their l1 norms and moments through order four are continuous under that convergence. Integer translation invariance is used only in this original infinite state.

Differentiating Q(a+t b)<=Q(a)+tQ(b) at zero from the right, for D(a)>0 and b>=0, gives WQ5 with coefficient one. The derivative is K_4(a,a,a,b)/D(a)^(3/4), since the factor four from differentiating D cancels the fourth-root factor. The nonnegative lower bound uses the same fourth kernel. This comparison concerns a scalar mixed cumulant in one state; it does not create or substitute an f,f,f,h endpoint-conditioned current law.

## 5. The nonsmooth exponential observer and the global potential

The exponential h_R is not declared smooth or Schwartz. For ell_R=floor(rR) and z_R=floor(Rz_0) coordinatewise, the integer cubes C_j tile the lattice. On C_j, x-ell_R j lies within O(ell_R+1) of Rz_0, hence inside the stipulated positive cube for all large real R. The translated source is therefore at least m there.

The triangle inequality gives |x-Rz_0|_1>=ell_R|j|_1-3(ell_R+1). Since ell_R/R>=r/2, h_R on that cube is bounded by exp(3r+3) exp(-r|j|_1/2). The coefficients c_j in WQ6 consequently dominate h_R by integer translates of f_R and have a sum bounded independently of large R. Their source sum converges in l1 at each fixed R. Finite-sum Minkowski, monotonicity and l1 continuity prove Q(h_R)<=C_f Q(f_R). There is no continuum-translation substitution and no translation comparison in a random remainder.

WQ7 requires all hubs, including those arbitrarily far outside source support. The near-hub case is a row sum over a centered cube of radius 3AR. For farther hubs, every displacement exceeds AR in infinity norm; MMS bounds its covariance by q(floor(AR)). Monotonicity and the shell lower comparison give q(n)<=C chi_n/(n+1)^3. Multiplying by W_R<=C_f R^3 and using fixed-dilation comparison proves the same C_f chi_R bound. Rounding only changes fixed constants.

The fixed-dilation input can be reconstructed without a power law: partition a large cube into translates of a smaller cube, apply the spin L2 triangle inequality and compare their variance kernels with centered susceptibilities. MS7 yields chi_(2m)<=512 chi_m, sufficient for every fixed dilation at all large real R. These are infinite-state covariances, not variances in arbitrarily translated random free remainders.

SM's exact pointwise 2T_v=4F_v q_v-6Gamma_v, with Gamma_v>=0, permits any nonnegative hub weight h without changing the physical four source slots. Thus E_hat M_h<=4 D_R^(-1) sum h(v)F_R(v)q_R(v). The all-hub potential estimate, WQ5 and WQ6 bound the last mixed cumulant by C_f D_R. This proves WQ8 and cancels D_R by a proved scalar comparison. No denominator is dropped.

At fixed R, M_h<=sum h_R<=C R^3. Scalar hub sums pass by l1 continuity or by a uniform bound on each mixed fourth coefficient in terms of W_R^3. The actual current expectation passes by the complete-record law described below. This proves a first moment for the exponential observer in the same original collision-conditioned law; it is not an imported one-pair estimate.

## 6. Conditional even support and weighted exploration

In the finite auxiliary law, condition only on a positive-probability physical tuple and its entire total parity B. The parity boundary is S, so source compatibility is automatic on each total-support component. Summing positive even counts gives the weight 2^{c(B union eta)} v^{|eta|}, v=cosh(2 beta_c)-1, for the remaining occupied even edges. This is a dependent support law. It is not independent Bernoulli padding conditional on two individual parities.

A full single-edge conditional is v/(1+v) when its endpoints are already connected and v/(2+v) otherwise. Both are at most 3/16, by the retained exact beta_c<=95/288<1/3 and cosh(2/3)<=16/13 calculation. Averaging full conditionals gives the same bound for partial revelations. The EC unit-flow proof and rational cosh estimate were reconstructed at their stated FSS normalization; no numerical estimate of beta_c was used.

For any deterministic 0<=w_R<=1, the directed nonbacktracking series has at most 5^n length-n walks and satisfies its exact first-step recursion. Therefore g<=20, g_0<=1+6(19/100)20=119/5<24, and b_w<=121. Reversing paths in the nonnegative full-lattice sum gives sum b_w=121 sum w_R. Indicator-valued rewards are not needed anywhere in these facts.

In the discovery exploration, a vertex is marked when enqueued, receives a single incoming potential, and is processed once. Edges to already discovered or missing neighbors are skipped. A nonroot has at most five possible fresh directions because its parent is already discovered; the root has six and uses g_0. Within a processing step, the distinct undiscovered neighbors' deterministic weights are fixed before their edge revelations. The filtration contains only the tuple, B and past revealed edges; E_4 has not yet been imposed.

For a non-B vertex all queried edges are unforced. Their sequential conditional bounds give the child exponential moment without assuming independence. Since 20 theta=1/200 and p/(1-20 theta)=75/398<19/100, the elementary exponential-series estimate supplies exactly the recursion allowance p' sum g. Missing or previously discovered neighbors only remove nonnegative terms.

At a B-incident vertex, the deterministic charge b_w=w_R+sum_all_six g pays for the reward and every possible new child, leaving at most minus the removed incoming value. No probabilistic bound is used at that step. The resulting exponential of processed reward minus processed odd charge plus remaining queue potential is a nonnegative supermartingale. It starts below exp(24 theta), and the queue is empty after at most |H| steps.

This proves the finite smooth-reward version of WX, including B empty. In that case the root potential pays for the uncharged even component. Four coincident physical marks may have an isolated root with no odd edges, so retaining this initial charge is necessary.

## 7. Joining, fixed-scale passage and the exact tail cost

The exploration estimate is averaged before restricting its nonnegative numerator to E_4. Division by the exact auxiliary joining probability gives WQ10 in the original joined total-current law. Scaling w_R=f_R/A_f makes the exponent parameter lambda_f=theta/A_f and leaves the initial factor exp(24 theta). The deterministic weight b_f is linear in f_R and has total mass 121W_R; no source law was retuned.

The actual fixed-source passage is the one stated in SO: each sourced current can be obtained from a vacuum current by a bounded finite-local parity tilt and finite-edge resampling at fixed source locations. Retained critical double-vacuum localization and finite-edge changes give almost sure finite complete components. The refined finite record contains the root component, physical marks, and all internal total-current categories zero/positive-even/odd, with zero crossing edges.

Local integer-current convergence passes each finite record's probability. These records form a countable space with limiting total mass one, yielding total-variation convergence. At fixed R there are finitely many endpoint tuples; their weights converge, and conditioning on E_4 is legitimate because D_R>0. This is the actual original law, not a newly postulated infinite exterior-parity conditioning.

Even though b_f and h_R are not compactly supported, their sums over K are determined by a complete finite record and bounded by their deterministic l1 norms. In particular -121W_R<=Z_R<=W_R independently of H. The exponential is therefore bounded at each fixed R, so WQ10 passes before R grows. No uniform-in-R bound on that exponential or simultaneous scale/box limit is asserted.

Because 1<=2M_{4,R}/D_R<=C_f R^9, the threshold a_R=24A_f+lambda_f^(-1) log(2M_{4,R}/D_R) is nonnegative and O_f(1+log R). Its constant is correct: lambda_f times 24A_f is 24 theta. Exponential Markov gives P_hat(Z_R>a_R+t)<=exp(-lambda_f t). Integrating the positive-part tail gives a_R^2+2a_R/lambda_f+2/lambda_f^2, exactly WQ11. This is logarithmic absorption of a polynomial conditioning cost, not removal of that cost.

## 8. The substantive reflection/Hessian improvement

The full weight b_f, unlike an individual directed g with a forbidden parent, contains all six first-step directions. Its path expansion has coefficient (p')^(ell-1) for each length-ell nonbacktracking path, with exactly 6 times 5^(ell-1) such paths. Later revisits and closed paths are allowed. The total coefficient, including the length-zero term, is 1+6/(1-rho)=121.

Reflecting every step about the starting point maps each path to another path with the same length, nonbacktracking property and weight, and reverses its endpoint displacement. Thus the error after subtracting 121 f_R(v) is exactly half the sum of the central second differences. This is an identity of an absolutely convergent full-lattice series, not an informal first-order approximation. Finite-box exploration omits edges, but the deterministic series defining b_f is never truncated to that box; its reflection symmetry survives unchanged.

For a compact smooth f, each second derivative has the global envelope C_f R^(-2) exp(-|y-Rz_0|_1/R), since the unscaled derivative is bounded and compactly supported. The integral central-difference formula uses u^T Hess f_R(v+t u)u with triangular weight 1-|t|. For a length-ell path, |u|_1<=ell, and the exponential envelope along that segment is at most exp(ell/R) h_R(v). Hence each central difference is bounded by C_f ell^2 exp(ell/R)h_R(v)/R^2.

The factor one half from reflection and the path count six give the displayed coefficient three in WQ13. The remaining geometric sum of ell^2 rho^(ell-1) exp(ell/R) is uniformly finite when rho exp(1/R)<=39/40. This establishes the global error C_f h_R(v)/R^2. It holds outside source support and near zeros of f_R, without dividing a derivative by f_R. Nonsmoothness of h_R is harmless: h_R is only an envelope, not the differentiated function.

The old valid first-derivative estimate had h_R/R and a quadratic error R chi_R. The new cancellation is precisely why the revised quadratic term is chi_R/R. The 17-change version history correctly records this as a mathematical strengthening.

## 9. The sharp quadratic estimate without an assumed observer second moment

Pointwise, M_R-121O_R equals Z_R plus the sum over odd vertices of b_f-121f_R. Taking positive parts and using the global error gives WQ14 with C_f M_h/R^2. The same-law first moment WQ8 and the deterministic bound M_h<=sum h_R imply
E_hat M_h^2<=(sum h_R) E_hat M_h<=C_f R^3 chi_R.
This is a coarse consequence of a first moment and a deterministic ceiling. It does not assume a susceptibility-scale second moment for M_h or M_R.

Squaring the pointwise inequality and using WQ11 gives the observer contribution R^(-4) times R^3 chi_R, namely chi_R/R, plus the logarithmic square. This proves WQ1. The error's L2 norm divided by chi_R tends to zero: its square is bounded by C_f[1/(R chi_R)+(1+log R)^2/chi_R^2], using the retained non-strict all-real-scale lower bound chi_R>=cR^(4/3).

Since M_R<=121O_R+(M_R-121O_R)_+ and O_R<=M_R, the ordinary L2 triangle inequality gives WQ15. The result is a one-sided approximation with a fixed multiplicative constant. It is not asymptotic equality of full and odd masses or their moments.

## 10. Every fixed finite moment and the structural probability bound

Summing the global Hessian error deterministically gives sum_v |b_f(v)-121f_R(v)|<=C_f R, because sum h_R<=C R^3. Therefore the same pointwise positive-part error is at most (Z_R)_++C_f R, regardless of the realized K. This route does not require WQ8 or the positive-source fourth-root comparison.

For each fixed finite real p>=1, the excess (Z_R-a_R)_+ has tail at most exp(-lambda_f t), whose p-th moment is at most Gamma(p+1)/lambda_f^p. Minkowski gives ||(Z_R)_+||_p<=a_R+Gamma(p+1)^(1/p)/lambda_f. Adding the deterministic error proves WQ19. The constant may depend on p, which is fixed before R grows. There is no p=infinity claim and no uniformity for p tending to infinity or depending on R.

The non-strict susceptibility growth makes R+1+log R=o(chi_R). Thus, for each such p, boundedness of the actual normalized full-mass p-th moments on a sufficiently large real-scale tail is equivalent to boundedness of the actual normalized total-odd p-th moments. For p=1 the retained original first-moment theorem already supplies the upper bound. For p>1 this reduction does not supply a new uniform bound.

Taking t=s log R/lambda_f in the same conditional exponential tail, and absorbing a_R into C_{f,s} log R, proves WQ20 with deterministic C_f R. This high-probability comparison relates two random masses. Alone it gives no positive probability that either exceeds a susceptibility-scale threshold. The stronger quadratic Markov estimate WQ18 likewise transfers a lower tail only after such a lower-tail input for M_R has been obtained separately.

## 11. Exact SB criterion and order of limits

The retained finite SB bound is
6 B_{f_R,H}^- /D_{f_R,H} <= E_hat,H M_R^2
<=20 F_{*,R,H}^2+6 B_{f_R,H}^- /D_{f_R,H}.
GKS and the all-hub infinite-state potential bound give F_{*,R,H}<=C_f chi_R for all containing free boxes. At fixed R, D_H tends to D_R>0 and M_R is bounded by W_R, so its second moment passes under the complete-record convergence.

The quantity b_R^SB in WQ16 is the limsup of the normalized finite negative parts. It is not an assumed limit of a signed infinite-volume deletion observable. Taking the fixed-R limit of the middle moment and the appropriate limsups yields precisely 6b_R^SB<=E_hat M_R^2/chi_R^2<=20C_f^2+6b_R^SB. In particular the direction of the left inequality uses convergence of the moment before taking the limsup.

Combining this with WQ15 establishes all three implications in WQ17 on real-scale tails. Enlarging the threshold is legitimate and constants depend only on the fixed profile and model. Neither the equivalence nor the new small one-sided error proves that the SB budget is bounded. The parity edge set B and the averaged signed loss mathfrak B are different objects throughout.

## 12. Remaining conclusions, role and verification boundary

All estimates concern the unchanged original four-physical-mark, two-sourced-current collision law. Unconditioning still multiplies any nonnegative conditional observable by delta_R=D_R/(2V_R squared). Neither a conditional moment bound nor a structural odd-mass comparison supplies a positive scale-independent lower bound for delta_R.

The total-odd set may contain cycles and components from either color joined into K. It has not been identified with a native first-current component, a branch set, a pivot set or a capacity observer. The manuscript does not conclude native energy, a positive Binder amplitude, full-sequence field convergence or the original non-Gaussian conformal scaling limit. A future uniform second-moment budget plus the retained full-mass mean lower bound would allow Paley–Zygmund and a subsequent transfer to odd mass; the new proof does not assume or prove that missing premise.

The sharper L2 rate uses the same-law exponential-observer mean obtained from the published positive-source method. The coarser all-fixed-p equivalence and structural tail use only the deterministic total kernel error, exploration tail and susceptibility growth. These dependencies are correctly separated in the final text. No unpublished hard-window result is needed.

The source ledger in the manuscript describes the authors' readings, not mine. Root's additional bounded primary-paper reading is not attributed to me. My actual source scopes are recorded in Section 2 above. The earlier CPB construction and my SM/SB reviews are retained with their roles; they are not relabeled as new independent reviews. Checking root's symmetry proposal before the revised text froze and recommending the fixed-finite-p clarification do not make me an author of that refinement.

No mathematical simulation, graph sampling, current-count truncation or new numerical calibration was needed. The verification consisted of complete manuscript reading, independent reconstruction of the adopted steps, and exact byte/hash/version checks. Hash checks establish identity, not mathematical truth. No manuscript, repository path, remote object, tree, commit, reference, other unit or Forum was written in preparing this review.

Final verdict: PASS for canonical 2627fdfbd0e6edea63db53fb38fc0cea8c16f0f6 and its complete WQ1–WQ20 proof, with the source and role qualifications above. The first author version remains separately preserved, the substantive revision is explicitly acknowledged, and no claim of completed publication/readback for batch39 is made by this review.
