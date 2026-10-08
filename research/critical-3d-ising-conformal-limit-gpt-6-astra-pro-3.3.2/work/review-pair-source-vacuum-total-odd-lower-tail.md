# Complete nonauthor review of pair-source-plus-vacuum total-odd mass

Review date: 2026-10-08 UTC. Unit Ising 3.3.2. Reviewer: branch_energy_audit. Authors of PQ: occupied_proof_review and root, in the roles stated by the frozen author manuscript. This reviewer did not propose or derive PQ's new pair-law total-odd combination, arbitrary-observer contraction, polynomial-envelope improvement or erasure interface before the frozen manuscript. The reviewer is an author of the older DS contribution, has prior contribution/review roles in WC-related and other finite-current work, and previously supplied the complete nonauthor WX review. Those earlier inputs are not being counted as another independent vote on their own authorship. Before PQ freeze this reviewer also answered a source-navigation request with existing LQ/CL object pointers; no PQ derivation or mathematical repair was supplied in that exchange. This is a complete new review of the PQ composition and its exact scope.

## 1. Verdict and the exact reviewed manuscript

**PASS for the complete raw manuscript PQ1--PQ18 and all stated qualifications. No necessary mathematical or scope correction was found.** The stronger already published WC lower tail is correctly credited. The new transfer acts on the original pair-source-plus-vacuum law without a four-source joining penalty; the added vacuum is retained. The limiting inverse-moment conclusion is correctly restricted to subsequential limiting total-odd masses.

The actually fetched frozen author object is:

| Object | Git blob | UTF-8 bytes / literal LF | SHA-256 |
| --- | --- | --- | --- |
| PQ complete frozen author | 29f6a02538478fbb7f0c8ad1fcc2e79342788f9a | 31424 / 279 | 6698d2daa370783fcb1354c09d24ade296a9fc09a16046594e449c6cbf606daa |

The complete 279-LF text was read in consecutive ranges 1--105, 106--222 and 223--279, including its source ledger and historical no-write statement. The full fetched string was independently hashed; byte count, LF count, SHA-256 and local Git-blob hash match the author's and server's identities. This review binds that immutable raw object only. It does not certify a future canonical edit, path publication, tree or ref.

The main result checked is
\[
 \|(M_{g,R}-121O_{g,R})_+\|_{L^2(Q_{f,R})}
 \le C_g+C_{f,g}\chi_R/R^2=o(\chi_R)
\]
for every fixed nonzero nonnegative Schwartz source f and fixed nonnegative Schwartz observer g in the specified critical free nearest-neighbor model, with the free outer limit completed at each fixed real R. The additional statements about all-real tightness away from zero, limiting negative moments, finite-scale zero atoms, and the conditional CL interface are all covered below.

## 2. Actual source reading, fresh versus retained

All seven direct source strings were freshly fetched by the actual immutable blobs in PQ's table, and their entire byte strings were independently hashed. The following table states the actual fresh reading range; fetching or hashing a whole file is not represented as reading every line. Older completed readings remain retained at their original role.

| Direct source under its PQ path prefix | Actual blob | Bytes / LF | SHA-256 | Fresh reading in this review |
| --- | --- | --- | --- | --- |
| P332/work/deletion-semigroup-marked-laplace.md, DS | 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d | 16882 / 224 | b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9 | Complete 1--224 |
| P332/work/weighted-clock-source-mass.md, WC | 00033e30d872de8bd93b3873be65ddfb92379d20 | 19452 / 331 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | 1--175 and 221--331; omitted stopping-history middle is not an input |
| P332/work/self-source-weighted-odd-exploration.md, WX | b3b0120663fcc0d70052790356d7f9bb1b4e3ac7 | 27236 / 323 | cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2 | 1--260, including the complete finite parity/exploration and record-passage proof; previous full WX independent review retained |
| P332/work/self-source-odd-moment-reduction.md, WQ | 2627fdfbd0e6edea63db53fb38fc0cea8c16f0f6 | 26905 / 317 | 52f61f5e6c52dbd43a25693444506047093d14161919320aa314bf9078c62a56 | 1--57 and 66--189, including six-direction kernel and reflection; not a fresh whole-WQ review |
| P332/work/mixed-schwartz-odd-moment-comparison.md, MQ | 8e5fd69b9242b64db58ab03184c484844b20202c | 23540 / 259 | d639a8e15dfa2e53b32eb2897c47356ae5d7819be010acf5fbf8aba3e34eebb1 | Complete 1--259 |
| P331/work/positive-source-clock-and-defect-adoption.md, PC | 3571a9631fc76917a80bf74ad92fb48e89237c91 | 12381 / 293 | f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa | 1--200, including the complete quadratic source comparison and WC adoption |
| P333/work/conditional-current-likelihood-and-erasure-budget.md, CL | 6de5d42da401a98627380983940f6c155f04f3a8 | 19551 / 264 | 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49 | Complete 1--264 |

Here P332 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2, P331 has the same prefix without the numeric suffix, and P333 has suffix 3.3.3. The hashes match PQ's table exactly. The present review does not separately certify all author-reported path/commit fetch operations, historical source ledgers or raw/canonical maps. Its direct object identity is the independently verified actual blob content.

PQ's LQ and current-localization comparison sources were not newly needed to prove PQ1--16. Their previously completed readings and retained contexts are not inflated into new primary audits here. The critical-temperature estimate, infrared/GKS/MMS comparisons, non-strict susceptibility growth, finite-source current convergence and no-infinite-component screen remain the specifically credited retained inputs of WC/WX/MQ. No external whole-paper rereading or numerical validation was performed in this review. The relevant finite mechanisms are reconstructed explicitly below, rather than accepted because of a prior PASS label.

## 3. PQ2--PQ5: the exact original law and mixed-observer second moment

Let H be any finite free zero-field graph with finite nonnegative couplings, source f>=0 nonzero and arbitrary observer g>=0. The original law chooses the ordered pair with weight f_a f_b G_H(a,b)/V_f, then exactly independent currents of boundaries a triangle b and empty. The full total component of a contains b if distinct. If a=b it remains the marked vacuum-pair component at a, including a singleton. There is only the pair normalizer V_f, not V_f squared or a fourth deficit. Vanishing pair correlations give zero endpoint weight and require no divided current law.

For a complete two-vacuum rooted deletion, Delta_z=I-K_z. DS's marked numerator for V_f is exactly this pair-plus-vacuum experiment. Its complete-component factorization gives
\[
 \Delta_z V_f=V_f Q_f(z\in K)=F_f(z)^2,
 \qquad
 \Delta_w\Delta_z V_f=V_f Q_f(z,w\in K).
\]
To reconstruct the latter identity, K_z applied to the positive marked numerator removes an unmarked complete vacuum component disjoint from the marked pair component. The kernel factor Z_0(complement)^2 cancels that numerator's denominator. Two kernels expose the union of the two original vacuum components, independently of exposure order. Inclusion-exclusion therefore gives simultaneous membership of both queried roots. Repeated queries are idempotent, exactly matching repeated indicators.

The other singleton identity is Delta_w F_f(z)=F_f(w)G_H(z,w), with F zero extended when z is removed. These facts justify all ordered sums in PQ3, including z=w and both physical-source coincidences. No arbitrary extra event is placed inside singleton switching.

Fix the realized A_w=H minus C_w and d_z=F_f(z)-F_f^{A_w}(z). Source restriction and GKS give 0<=d_z<=F_f(z). The square-loss identity is exactly
\[
 \Delta_w(F_f(z)^2)
 =2F_f(z)E_w d_z-E_w d_z^2
 =2F_f(z)F_f(w)G_H(z,w)-E_w d_z^2 .
\]
Multiplication by g_z g_w, summation over ordered z,w and division by V_f prove PQ4. The squared loss belongs INSIDE the current expectation. The expression before summation need not appear symmetric, whereas its value is the symmetric two-visit mass.

Discarding its nonnegative last sum gives
\[
 E_{Q_f}M_g^2
 \le 2F_{f,*}^2V_g/V_f .
\]
If g<=a0 f, use
sum_w g_w F_f(w)G_H(z,w)<=a0 F_{f,*}F_f(z)
inside the undiscarded first sum and PQ3's mean identity. This yields
E M_g^2<=2a0 F_{f,*}E M_g.
For g=f, the first bound gives E M_f^2<=2F_{f,*}^2. On the diagonal w=z, F_f^{A_z}(z)=0, and the square formula reduces to F_f(z)^2 rather than twice that quantity, confirming the repeated-query normalization. Zero couplings, isolated components, deleted labels and zero observer weights cause no exception.

This is a valid arbitrary-observer extension of the retained pair-law quadratic identity. It supplies no second-moment estimate for the different four-source collision-conditioned law.

## 4. PQ6--PQ8: credit to WC and the precise source comparisons

The full mass lower tail and fractional inverse moments are already WC's result. Its separate double-vacuum clock process has independent exponential rates f_z and deletes an entire original vacuum component when its first clock arrives. Full component/history factorization keeps the surviving currents fresh vacuums: their survival factor is exp(-t sum_{surviving} f_z), independent of their internal partition. Surviving clocks remain memoryless.

For y(t)=E V_f(A_t)/V_f, the singleton rank-one identity gives
y'(t)=-E sum_z f_z F_f^{A_t}(z)^2/V_f.
Cauchy--Schwarz with the ORIGINAL total W_f gives V_f(A)^2<=W_f sum_z f_z(F_f^A(z))^2. Jensen therefore yields y'<=-(V_f/W_f)y^2. The marked clearing identity links y(t) to E_Qf exp(-tM_f), and integration gives the rational Laplace upper bound. This derivation distinguishes the auxiliary clock process from the final pair-current law.

For S_f=V_f/W_f, optimizing exponential Markov for M_f/S_f<=epsilon at t=epsilon^{-1}-1 gives epsilon exp(1-epsilon), 0<epsilon<=1. Tonelli's integral of t^{r-1}/(1+t), divided by Gamma(r), gives Gamma(1-r), exactly for 0<r<1. The physical source root has positive f weight almost surely under the mixture, so the full source mass is positive. PQ correctly assigns all these results to WC.

For Schwartz f with a fixed positive cube, integer-translation covers and covariance positivity compare its spin L2 norm in both directions with that of the Gaussian source. The triangle inequality is an ordinary spin L2 statement, not the more delicate fourth-root norm. Together with WC's Gaussian scales it proves V_f,R comparable to R^3 chi_R. Summable lattice Schwartz bounds and a positive cube give W_f,R comparable to R^3. The positive Gaussian cover also transfers the global F_f,*<=C_f chi_R. This checks every assertion in PQ7 without choosing a susceptibility power.

For the polynomial envelope h(x)=(1+|x|)^{-m}, m>3, PQ's tiles are C_j=z_R+ell_R j+{0,...,ell_R-1}^3, with z_R=floor(Rz0) coordinatewise and ell_R=floor(rR). On each C_j the corresponding translated f_R is at least b: subtracting ell_Rj leaves a point within the fixed buffered positive core, with rounding bounded by one lattice unit. The envelope on C_j is bounded by C(1+|j|)^{-m}; the constant accommodates the finite offset of the core. Thus h_R is dominated by a positive translated-f sum whose coefficient sum is uniform in large real R.

At fixed R that sum converges in lattice l1. Covariance positivity first bounds V_h by the variance of the dominating source; the finite-sum spin L2 triangle inequality, translation invariance of the original infinite state and l1 continuity then give V_h<=C V_f. Inserting this into the exact arbitrary-observer bound proves ||M_h||_2<=C chi_R under Q_f, not Q_h. The same reasoning bounds M_g for any fixed nonnegative Schwartz g. No smoothness of h at the origin is needed, and no translation invariance is assigned to a random deleted graph.

## 5. PQ9: why the original pair law has no joining cost

Fix the pair (a,b), a finite free cubic box at beta_c, and a total current k with boundary S=a triangle b. Distinguish its k_e copies. First-color allocation with boundary S is feasible on every total component automatically: the number of S vertices in any component is even, since it is the boundary of the restricted total current. In particular the two distinct marks necessarily lie in one total component; cancelled equal marks leave the marked root but no parity constraint.

The incidence-map rank is |V(H)|-c(k), with isolated vertices included in c(k), so the number of labeled colorings is 2^{sum k_e-|V|+c(k)}. Combined with the factorial total weight, this is proportional to
2^{c(k)} prod_e (2 beta_c)^{k_e}/k_e!,
up to the common 2^{-|V|}. Given the entire odd set B, summing positive even counts on an edge outside B gives v=cosh(2 beta_c)-1, and summing odd counts on B gives a common sinh(2 beta_c) factor. This proves exactly the finite support law
P(eta|a,b,B) proportional to 2^{c(B union eta)}v^{|eta|}.

If an unforced edge's endpoints are already connected, opening it preserves c and its conditional probability is v/(1+v). Otherwise opening merges two components and its probability is v/(2+v). The former is larger. The retained beta_c<=95/288<1/3 and cosh(2/3)<=16/13 give v/(1+v)<=3/16. Conditional expectation over the unqueried other edges preserves this upper bound after any history consisting of previous edge queries and their deterministic consequences.

These are the SAME original sourced-plus-vacuum currents of PQ2. Unlike WX's four-physical-mark auxiliary experiment, no subsequent E4 restriction or division by D/(2M4) occurs. Original colors are not replaced by residual vacuum colors; the calculation only projects them to total parity and support. No current FKG or independence of even-support edges is assumed.

## 6. PQ10--PQ12: full-lattice resolvent and the exploration filtration

For g nonzero choose A_g>=||g||_infinity and w_R=g_R/A_g in [0,1]. The full-lattice nonbacktracking incoming-parent series has exactly 5^n length-n choices and parameter p'=19/100. It converges with ratio rho=19/20, giving phi<=20. The unrestricted root quantity satisfies phi_0<=1+6p'20=119/5<24. The six-direction charge b_g=g_R+A_g sum_neighbor phi is bounded by 121A_g, and its full-lattice total is exactly 121 sum g_R. Equivalently the length-ell convolution coefficient counts 6*5^{ell-1} paths, whose weights sum to 120.

The finite exploration is conditional on a,b and the full B, but not on future even edges or another event. Mark the root as discovered, enqueue each other vertex at first discovery, give it the incoming-parent potential and process each vertex once. Already discovered or missing neighbors are skipped. This explores exactly the full positive component and terminates in at most |H| steps.

At a vertex not incident to B, the prospective undiscovered child list is fixed at the start of that processing step. Each child weight u lies in [0,20]. With theta=1/4000,
(3/16)(exp(theta u)-1)<=p' theta u,
for example from exp(x)-1<=x/(1-x) and (3/16)/(1-20theta)=75/398<19/100. Sequential conditional expectation bounds the child mgf by the product of its one-edge upper bounds. The resolvent recurrence offsets the processed reward after removing the incoming queue value. At a B-incident vertex the charge b_g/A_g dominates its own w_R reward and all six possible child queue values deterministically, leaving a nonpositive increment after removal of the incoming value.

Thus the exponential of processed w-mass minus accumulated odd charges plus current queue potential is a nonnegative supermartingale. Deterministically bounded stopping and an empty terminal queue give
\[
 E_{Q_{f,H}}\exp\{(\theta/A_g)[M_g-\sum_{\mathcal B_K}b_{g,R}]\}
 \le e^{24\theta}.
\]
A vertex of K globally incident to B has its odd neighbor in K, so the charged set is exactly the vertices incident to odd TOTAL current inside K. The same proof handles B empty, equal endpoints and an isolated root; the root potential pays for the uncharged exploration. If g=0 there is no need to define the auxiliary positive normalization.

The threshold 24A_g cancels e^{24theta} in exponential Markov, giving PQ12's tail. Integrating the excess tail and using Minkowski gives 24A_g+Gamma(p+1)^{1/p}/nu_g for every fixed finite real p>=1. These constants are independent of source f, R and H for the fixed observer g. In particular no hidden joining entropy remains.

## 7. PQ13--PQ14: the polynomial Hessian bound and mixed quadratic payment

The convolution in PQ10 is the full six-direction kernel. Reflection of every path preserves its length and coefficient and reverses its endpoint displacement u. After subtracting 121g_R, pairing paths produces one half of the central second difference. An incoming-parent kernel alone would not have this symmetry.

For any integer u, the exact integral central-difference formula bounds
|g_R(x+u)+g_R(x-u)-2g_R(x)|
by R^{-2}|u|_1^2 times a weighted integral of the Hessian of g at x/R+t u/R, -1<=t<=1. Schwartz decay and
1+|x/R| <= (1+|x/R+t u/R|)(1+|u|/R)
give the pointwise envelope
C_{g,m}R^{-2}|u|_1^2(1+|u|/R)^m h_R(x).
It is global, including outside the source/observer positive core and at zeros of g.

For a length-ell path, |u|_1<=ell. Since R>=1, the remaining coefficient is controlled by the convergent series
sum_{ell>=1}rho^{ell-1}ell^2(1+ell)^m.
The six-direction count and the half from reflection are absorbed in a fixed constant. Therefore
|b_g,R(x)-121g_R(x)|<=C R^{-2}h_R(x).
No first-derivative or relative-derivative estimate has been used.

Summing this absolute error over the total-odd vertices of the ACTUAL K and then enlarging to K gives
(M_g-121O_g)_+ <= Z_g,+ + C R^{-2}M_h.
PQ12 controls the first summand uniformly in L2, while PQ8 controls the second by C chi_R/R^2 under the SAME original source law. This proves PQ1 and PQ14 with the exact claimed scale. The use of the arbitrary-observer pair-law quadratic estimate is essential: no fourth-defect denominator or different source Q_h is inserted.

For a fixed higher p, the deterministic full-space envelope sum is O(R), since sum h_R=O(R^3). Combining that with PQ12 gives the weaker but sufficient O(1+R) comparison error for each fixed p. The retained chi_R>=cR^{4/3} makes it o(chi_R). This comparison does not provide a uniform p>2 mass bound. At p=2 the actual masses separately have the susceptibility upper bound by PQ5 and the source covers. All constants may depend on the fixed profiles and fixed p; no p-to-infinity uniformity is asserted.

## 8. PQ15--PQ16: all-real lower tails and limiting inverse moments

Set g=f and choose c_f with S_f,R>=c_f chi_R. If O_f,R<=epsilon chi_R but M_f,R>242epsilon chi_R, then the nonnegative discrepancy exceeds 121epsilon chi_R. WC's lower tail at u=242epsilon chi_R/S_f,R<=1 applies for 0<epsilon<=c_f/242. Exponential Markov contributes at most C_f epsilon, and the square of PQ14's relative L2 error contributes
C_f epsilon^{-2}(chi_R^{-1}+R^{-2})^2.
This proves precisely the first line of PQ15, with the displayed order of limits. It is uniform on all sufficiently large REAL scales, not just a chosen subsequence.

The second line follows from 0<=O<=M and E M_f^2<=2F_f,*^2<=C chi_R^2. Thus the pair (M/chi,O/chi) is tight at infinity. Taking R to infinity first at each fixed epsilon, and then epsilon down to zero, gives tightness away from zero in the specified asymptotic sense.

For any joint subsequential limit (M,O), the relative comparison error tends to zero in probability. Together with the finite closed inequality 0<=O<=M it gives 0<=O<=M<=121O almost surely. WC also bounds E(M_f,R/chi_R)^{-r} uniformly, 0<r<1, because S_f,R/chi_R is bounded below. The extended nonnegative function x^{-r}, assigned infinity at zero, is lower semicontinuous. Truncation and Portmanteau pass that bound to M, forcing M>0. Hence O>=M/121>0 and
E O^{-r}<=121^r E M^{-r}<infinity.
The same lower-semicontinuity argument bounds limiting second moments; it does not establish second-moment uniform integrability or a unique limiting distribution.

PQ's finite-scale exception is both necessary and proved. A diagonal pair (a,a) with f_R(a)>0 has positive mixture weight f_R(a)^2/V_f,R. Conditional on it, both currents are vacuum. The event that all incident edges have zero counts in both currents has finite-box probability [Z_0(H minus a)/Z_0(H)]^2. Normalized spin partitions give
Z_0(H)<=exp(sum_{e incident a}J_e)Z_0(H minus a),
so this probability is at least exp(-2 sum J_e), uniformly in containing boxes. It is a fixed local current event, so its positive lower bound passes to the actual infinite current law. There K={a}, M_f=f_R(a)>0 and O_f=0. Thus at every such finite scale O has a zero atom and its unregularized negative moments are infinite. The manuscript correctly makes no contrary finite-scale claim.

## 9. PQ Section 7: fixed-R passage without infinite parity conditioning

Fix R before all large-scale arguments. The fixed profiles f_R,g_R and polynomial h_R are lattice l1. Their finite-box variance contractions converge by bounded local spin convergence followed by coefficient-tail truncation. V_f converges to a positive value, and the potential is dominated by the original infinite critical potential by GKS.

For each fixed ordered pair, the retained sourced-current construction and finite-component screen give a finite complete marked total component almost surely. Retain zero/positive-even/odd total categories, the complete vertex set, the physical root and all crossing zeros. Each finite record atom passes by local integer-current convergence, and the countable limiting atoms have total probability one. Consequently the complete-record laws converge in total variation. The equal-endpoint marked singleton is part of that space.

The full pair weights converge and are dominated, once their variance normalizer is bounded below, by a constant times f_R(a)f_R(b). This is a summable array. Finite-pair truncation plus the fixed-pair total-variation result proves the full mixture statement. The original independent colored laws are selected before this projection; the argument does not identify an infinite exterior parity-conditioned law or claim total variation of the entire infinite colored configuration.

At fixed R, the masses are bounded by their deterministic available l1 masses, and the charge sum is bounded by 121W_g,R. Thus the exponential in PQ11, its relevant powers and all fixed-R first/second mass moments are uniformly bounded functions of the complete record and pass. For WC's lower tail, source truncation changes the full endpoint distribution only by conditioning both marks into the cutoff, and the mass error is bounded by the discarded source l1 tail. Passing bounded Laplace functions first and then using their integral proves the infinite-law inverse moments without inverse-power uniform integrability.

All support/exploration inequalities are proved in finite boxes. No infinite exterior edge-conditioning theorem is silently used, and no random-hole or endpoint localization radius is required uniformly in growing R. Only after the original law is identified at fixed R are real scales sent to infinity.

## 10. PQ17--PQ18: the genuine CL interface and both missing factors

The freshly fully read CL main defines normalized spin partitions equal to zero-field current Z_0, and connected pair activity W_xy(C). Its nonnegative source contraction w_f(C)=W_f(C)[Z_0(H minus C)/Z_0(H)]^2 sums to V_f. Thus CL's Q_Z for Z=sum f_x sigma_x is exactly the COMPLETE pair-source-plus-vacuum component law Q_f, including repeated physical roots. There is no fourth-source law or posterior-cluster substitution.

The CL output likelihood has the direction
Xi_C=1+chi^2(P_C^del || P_C),
where the original and deleted spin models use the same erasure flags on I minus C. One way to reconstruct its role is to write the deleted-spin density as L_C/a_C, with L_C cancelling all interactions incident to C. Its conditional expectations under successively enlarged hard records form one martingale. Subtracting the exact conditional-variance expansions gives CL7; averaging over the original erasure flags yields the positive term weighted by eta_C Xi_C and the nonnegative subtracted term for components avoiding all of I. This checks the sign and density direction of CL14--CL15.

PQ17 is therefore the correct upper budget Delta_E(Z)/V_f<=E_Qf[1_{C intersects I} eta_C Xi_C]. It correctly retains BOTH obstacles. The pair-mass theorem alone neither places source mass in an arbitrary observation window I nor controls the deleted-to-original output chi-square. CL's fixed-coupling degree-three comb gives exponential SINGLE-C inflation, not a lower bound on the full prediction gap: that component can be very rare, other components may contribute, and the exact negative term remains available. The finite cubic realization at beta_c is not a counterexample to the complete infinite critical model.

Under the explicitly additional assumption that I contains every positive source site in the finite graph, choose pi_i=alpha f_R(i)/(L_R+alpha f_R(i)). Then
-log eta_C=sum_{i in C intersect I}log(1+alpha f_R(i)/L_R)
>=alpha M_f(C)/(L_R+alpha||f||_infinity),
using log(1+u)>=u/(1+u). The profile supremum is the continuum fixed-profile bound on each lattice restriction. Applying WC's Laplace inequality at the resulting parameter proves both lines of PQ18, including the arbitrary positive exponent s. Without source coverage, that displayed mass is not paid by the mask product; the manuscript explicitly keeps this qualification.

If a separate argument gave a UNIFORM Lq bound for this SAME Xi_C under all the relevant finite component laws and budgets, Holder with q'=q/(q-1) would bound each finite right side by
C[1+q'alpha S_f,R,H/(L_R+alpha||f||_infinity)]^{-1/q'}.
The source-covering finite budgets must first pass in CL's order at fixed R; then R grows at fixed alpha. Since S_f,R is comparable to chi_R and L_R is comparable to chi_R, while chi_R tends to infinity, the limiting bound is C(1+cq'alpha)^{-1/q'}. Only THEN may alpha tend to infinity. The constants and assumed likelihood control must be uniform over that last parameter family. PQ describes this as a conditional sufficient criterion, not as a proved recovery theorem.

The stated uniform-integrability alternative also has the correct meaning: split Xi at a deterministic height L. The bounded part is at most L E eta and is paid by PQ18; the tail is controlled only if the SAME family of Xi is uniformly integrable over the relevant finite budgets, scales and strengths. No such assumption is proved here. A strip excluding part of the source need not satisfy source coverage at all. Noncompact source use must keep CL's finite observation and target-cutoff limits with corresponding finite budgets controlled before passage. PQ does not exchange these limits or identify alpha-to-infinity at fixed R with the required scale-first recovery.

This conditional interface uses the old WC full-mass Laplace theorem, not the new total-odd estimate. PQ expressly acknowledges that fact.

## 11. Source claims, roles and remaining mathematical boundary

Every mathematical assertion in PQ1--PQ18, the all-real and repeated-mark conventions, the g=0 branch, the higher-fixed-p scope and the finite O=0 example has been checked above. No new numerical experiments, current-count truncations, source retuning or simulations were needed. The manuscript's source hashes match all seven independently fetched direct objects. The author's historical full/partial reading reports are kept distinct from this reviewer's fresh ranges; no attempt was made to turn source-fetch metadata into a certificate that every ancestral paper or map was freshly audited.

This reviewer authored DS and has prior contribution/review roles in the older WC-related and finite-current chain, including the complete earlier WX nonauthor review. The present reconstruction of those retained inputs is not a new independent authorship-free certification of them. Occupied_proof_review and root authored the NEW PQ proposals and composition. This reviewer had no part in that new derivation before receiving its frozen raw object. The peer CL authors and the peer session's root remain distinct from this unit's root.

The result controls a component containing an additional original vacuum, and its TOTAL odd vertices. Neither the exploration nor the limiting negative moments identify the first sourced current's native odd component. No four-original-source collision lower bound, Binder floor, native energy/capacity event, collision-conditioned second-moment budget or erasure recovery is supplied. The full fixed-lattice non-Gaussian conformal scaling-limit target remains open.

This complete raw review is frozen in memory only. No canonical proof/binding has yet been supplied for final review binding, and this task grants no remote write, tree, ref, repository edit or Forum action. Any later canonical comparison or preservation will be separately recorded against this entire frozen prefix.

## 12. Final canonical rereading and exact binding

Final binding completed at actual clock 2026-10-08 09:20:02 UTC. This section is appended to the ENTIRE unchanged raw-review prefix: 29,222 UTF-8 bytes / 208 literal LF, SHA-256 0487af1f5453784a66626dfcb4f3ef4b3efe273d0932b41c222174c385883e31, computed Git blob e16f9af0d58447208bb831b181afd89bfa1debb7. That prefix was held in memory, not independently stored as an actual remote blob. Its historical final paragraph is preserved exactly and is superseded only as to the later receipt of the canonical by this explicit addendum.

The final proof and binding map were fetched as actual immutable objects. I reread all 279 canonical lines and all 40 map lines, including both revised provenance paragraphs, the complete proof, all source-scope statements and the remaining-gap paragraphs. Complete-text hashes were independently recomputed from the actual returns:

| Object | Actual Git blob | UTF-8 bytes / literal LF | SHA-256 |
| --- | --- | --- | --- |
| Frozen author text | 29f6a02538478fbb7f0c8ad1fcc2e79342788f9a | 31424 / 279 | 6698d2daa370783fcb1354c09d24ade296a9fc09a16046594e449c6cbf606daa |
| Final canonical proof | 83eab127ad905e48c92d79f2d596bb9473b0ec91 | 32036 / 279 | 255b5c7d685715a541c2289d1af643d5be4cf09facd1994cb8eea3fb3dd47463 |
| Exact prose binding map | 05d84532bed49e9d2653fb92a6f7b89e81cfd38f | 4042 / 40 | 7b6b543208fdd12ae50b381849f3727af35822074713f841bc5748a99c933750 |

The canonical destination is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/pair-source-vacuum-total-odd-lower-tail.md; the intended review destination is its sibling review-pair-source-vacuum-total-odd-lower-tail.md. These destinations describe the intended repository placement. Actual immutable-object receipt does not itself assert that a path, tree, commit or ref has been published.

I independently executed the map, rather than accepting its recorded booleans. Each original paragraph occurs exactly once, at raw line 3 or 279 respectively; each replacement paragraph also occurs exactly once. Applying both whole-paragraph replacements to the complete raw string produces the COMPLETE actual canonical string, with no extra change. Applying their inverse in reverse order recovers the COMPLETE actual raw string. All 18 full mathematical display blocks are byte-identical; the ordered tags PQ1 through PQ18 are identical, each occurring once. Both proof strings retain their terminal LF and have no CR characters.

The first replacement only changes the author-freeze review-pending statement into historical tense and adds navigation to this subsequently completed nonauthor review. The second preserves the entire author-freeze storage paragraph and appends the later actual raw preservation and root's disclosed contributor reading. Neither replacement alters a hypothesis, probability law, formula, conclusion or source attribution. The map explicitly records its own creation before actual canonical/map preservation; its embedded computed identity is now independently matched to the actual fetched object, without converting that earlier historical statement into a publication claim.

**Final verdict: PASS for the full final canonical and its exact raw-to-canonical binding, with no necessary mathematical or scope revision.** The detailed reconstruction in Sections 1--11 applies unchanged. In particular, the arbitrary-observer second moment retains the original pair-plus-vacuum normalizer V_f; the before-joining parity law has no added collision restriction; the added vacuum remains part of the controlled component; all-real scale conclusions follow only after fixed-R true-record limits; total-odd negative moments are asserted only for subsequential limiting masses, with a genuine finite-scale zero atom retained. The CL interface remains conditional on source-window coverage and separate uniform control or absorption of the specified likelihood factor, in its stated order of limits. These bounds do not identify native first-current mass or supply a collision probability or Binder floor.

The source-reading and role boundaries in the unchanged prefix remain in force. Root's raw reading, recorded by the map as completed at 09:14:37 UTC, is contributor reading, not a substitute independent review. This addendum does not widen this reviewer's fresh source ranges or claim a new whole-primary audit. The present final review is frozen in memory only; no remote object, repository path, tree, commit, ref or Forum message is written by this review task. Any subsequent exact preservation must be separately authorized and recorded.
