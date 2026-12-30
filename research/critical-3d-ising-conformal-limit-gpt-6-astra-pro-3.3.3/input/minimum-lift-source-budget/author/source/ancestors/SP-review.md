# P21 independent whole-manuscript review: EJ, SR and SP

2026-10-08 UTC. Unit **Ising 3.3.1**. Reviewer: `p21_peer_intake`. This report was written only in scratch. No research unit, historical peer snapshot, or instruction file was changed by this reviewer.

**Verdict: PASS for the final payloads identified below, with their written hypotheses and source depth retained.** There is no outstanding mathematical blocker in EJ1–EJ21, SR1–SR21, or SP1–SP19. The finite identities and inequalities are supported by the reconstructions in this report. Their critical applications use the previously adopted fixed-source localization input; this review does not reprove all of that input's primary ancestry. None of the three manuscripts proves a scale-uniform positive original capture mean or completes any original O1–O5 obligation.

This is a nonauthor whole-manuscript review. I did not propose or draft these three results before receiving their manuscripts. I independently reconstructed their laws, combinatorics, inequalities and limit order after receiving them. Root and the two authors supplied cross-checks to one another during derivation; those contributions are explicitly distinguished from this review. The companion identity JSON records exact final payloads, actual source-reading scope and the supplementary diagnostics. Hash agreement is an object-identity check, not mathematical evidence.

## 1. Final payload binding and correction history

Adoption targets in the same work directory are [EJ](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/exchangeable-source-shadow-bound.md), [SR](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-sequential-stopping-retention.md) and [SP](../../../review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md). The table below binds their exact author payloads by the scratch basenames under which they were reviewed.

Every line of all three final payloads was displayed and read after their last substantive or editorial revisions. Earlier complete reads were supplemented by complete final rereads, not merely a diff scan.

| Payload in scratch | Bytes | LF | SHA256 | Git blob |
|---|---:|---:|---|---|
| `p21-energy-exchangeable-joint.md` | 28188 | 483 | `cac9be5c50e34c3bf5f7ceb97e2458c25734246e20205dedb7191b8e91f44171` | `c65a2d48a1e56d2252b37fa60226bcbedddd4bf8` |
| `p21-retention-sequential-stopping.md` | 25461 | 347 | `34e90088be8bdf536d5dde0035ceddd0b5e8c7e2a840dbe1eb06d92c6d6c3064` | `ecea14ace7b36ac56cc5f0fa2f58147839f3c5be` |
| `p21-single-stop-prediction-budget.md` | 19713 | 278 | `b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9` | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` |

The only mathematical display defect identified during the batch was **root's** discovery that an earlier EJ20 chained its finite-k lower expression to an optimized cubic-root expression for every k. That comparison is false for sufficiently large k. The final EJ20a is the valid bound for every integer k, while EJ20b is a separate consequence of choosing k as in EJ10. I independently checked this repair; I do not claim discovery of the defect. EJ19 and its counting proof were unchanged.

Reviewer-requested final clarifications made the nonnegativity of the SR18 bulk probe explicit and updated stale references to the paused half-capture synthesis. The final EJ introduction also says that mutual exclusion is ruled out when its displayed lower bound is positive. SP added a correct trial-ratio sufficient formulation and attributed the finite diagnostics to root. These changes preserve the proofs. The paused half-capture manuscript is not a fourth reviewed or adopted payload.

## 2. The probability spaces remain distinct

The following distinctions are necessary to the verdict.

| Object | Actual sampling law | Information used |
|---|---|---|
| Complete augmented component K | One ordered pair with mass w_a w_b G(a,b)/V, its sourced current, and one independent vacuum | Complete physical positive component, with all multiplicities and repeated marks |
| Single stopped record beta | The same augmented experiment, stopped by the common NS4 two-parity algorithm | Both queried parities, including zeros; physical core A_beta; edge set F_beta; actual graph H_beta |
| Accepted complete packing nu_k | Sequential complete component laws, with original acceptance factors V_remainder/V | Intrinsic raw B2 decorations on disjoint components; original normalizer V^k |
| Original NS record alpha | Two independent original G-weighted ordered pairs and their original sourced currents | A common two-color stop; actual common graph H_alpha |
| Sequential stopped pair | beta on G, then a color-swapped single augmented stop gamma on H_beta | Its density needs V_Hbeta/V before it represents the original Far sublaw |

A repeated source pair can have an empty stopped trace and a singleton exposed core while its complete augmented component is larger. This alone prevents identifying stopped geometry with complete-component occupation. Physical nonmeeting is a complete-current event; it is not in general measurable from a stopped parity record. Both EJ and SR handle that distinction correctly.

All graphs in the NS applications are free, zero field, loopless, and have the common finite positive coupling stated by the manuscripts. All source and trial coefficients used in the positive tensor, GKS, cone and thinning steps are nonnegative. Removing vertices means induced deletion and zero extension of covariance. Removing queried edges preserves all vertices and all original source coefficients. In particular an edge-deleted graph has V_H(w) at least the sum of w_x squared, so the sequential stopped law never divides by a vanishing source variance.

## 3. Independent reconstruction of EJ's finite packing estimate

### 3.1 Raw exchange and accepted mass

The complete-component expansion in RC5 identifies the single augmented law as B2(K) W_(G minus K)/(V W_G). Consequently the product of each one-step law and its acceptance factor telescopes to

\[
 \nu_k(K_1,\ldots,K_k)
 =\frac{\prod_i B_{2,w}(K_i)\,W_{G\setminus\cup_iK_i}}{V^kW_G}.
\]

This is symmetric in its coordinates before normalization and includes repeated endpoint labels inside each intrinsic activity. A vanished source gives zero continuation mass; no normalized law on that remainder is required. The identities M_(k+1)=M_k−L_k and EJ4 follow by one further complete deletion. In the last term of EJ4, substitute the raw B4 expansion and sum first over the complete packing outside a fixed B4 component. The sum is the remainder's own V_remainder^k W_remainder M_k(remainder). This proves EJ6 with exactly its stated original powers of V.

Every factor V_remainder/V and every accepted mass is at most one. The B4 coefficients sum to delta, so T_k≤delta, L_k≤k delta and 1−M_k≤min(1, binom(k,2) delta). This reconstruction does not require deterministic fourth monotonicity. The old packing mass bound is already restored by FC7; EJ correctly attributes the old result and offers another derivation rather than claiming a new mass estimate.

Integration over any future accepted history has conditional mass at most one. Thus the one- and two-coordinate marginal submeasures are bounded by q_aug and nu_2. Exchangeability permits any designated coordinate(s). Intrinsic decorations and a deterministic function of such a decoration retain this symmetry only when the same rule is used at every coordinate without consulting other components.

### 3.2 Same-score counting

For 0≤f≤1 put Z=sum_i f(K_i), m=E_q f, b=E_q f². Marginal domination gives integral Z≥k(m−epsilon_k)_+ and integral f(K_1)²≤b. Cauchy–Schwarz on the subprobability gives integral Z²≥k²(m−epsilon_k)_+², since its mass is at most one. If the mass is zero, epsilon_k=1 and this statement has a zero right side. Expanding the square and using symmetry and nonnegative pair products proves

\[
 \int\nu_2 f_1f_2\ge
 \frac{k(m-\epsilon_k)_+^2-b}{k-1}
 \ge m^2-\frac{\operatorname{Var}_qf}{k-1}-k^2m\delta.
\]

The second step is precisely the elementary inequality (m−epsilon)_+²≥m²−2m epsilon. For delta≤1/8, k=ceil(delta^(−1/3)) gives the stated error below 3 delta^(1/3); for larger delta the optimized right side is negative and nonnegativity suffices. The final EJ20a/EJ20b distinction is valid. The bound is not a statement about two different functions, total-variation independence or arbitrary FKG correlations.

### 3.3 Conditional low-energy application

Under EJ11, Paley–Zygmund gives mass at least q0 for M≥a1/2, and Markov removes at most q0/2 for the energy failure. The normalized trial's energy is at most 8 a3 g_*/(q0 a1²). Applying the same-score estimate to this one event proves EJ12 for complete physical nonmeeting components in the same window. Since both trials have unit positive mass and the full kernel is at least g_* across that window, their full-G squared correlation is at least C_*^(−2).

The augmented one- and two-visit inputs of EJ13 are the ordinary sourced-plus-vacuum formulas. I freshly opened the primary [Aizenman–Duminil-Copin v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, A.10–A.16, and read its finite-proof neighborhood. Source smearing cancels the pair correlation denominator and gives F_x²/V and the upper bound 2G(x,y)F_xF_y/V. For the two-visit comparison, the source-free component of the visited vertex yields two restricted-correlation ratios in [0,1]; their product is at least their sum minus one. This reconstructs the comparison with the vacuum subtraction. Repeated observation labels also follow from the one-visit formula and its factor-two upper bound. No result about the four-dimensional scaling limit is used.

The bubble condition in EJ14 remains an additional spatial input. Shell summation of the stated envelope requires a>3/2; at its endpoint the logarithmic cost is real. The manuscript does not import a uniform energy bound from a numerical critical exponent, replace Riesz energy by G-energy without justification, or put a complete-component trial on a stopped port. I did not freshly audit all plateau and inner-scale ancestry; this part's unconditional content is the implication from EJ11 and the explicit summation formulas.

## 4. NS traces: both directions and all queried zeros

### 4.1 The single stop and its component shadow

At each NS4 query the origin is charged. Initially such a vertex is physically marked, and a newly read odd edge attaches its new charge to an existing marked positive component. A queried double-even edge produces no new charge. Therefore every query origin belongs to the final exposed marked core and every queried edge touches it. For one pair, final parity balance puts its two marks in the same exposed union component. If the pair repeats, there are no initial charges and the singleton is retained without queries.

Given a complete decorated B2 component, every edge crossing its vertex set has both counts zero. The single stop on the ambient graph reads only internal counts and these boundary zeros: it never reaches an outside charged origin. Its output is consequently a deterministic function of the complete component decoration and ambient adjacency. Unmarked external vacuum currents do not affect that function. This proves EJ15's exact pushforward law, and explains why the shadow may be attached independently at each packing coordinate. These are shadows in the same ambient G, not a claim that a stopped sequential process is exchangeable.

### 4.2 Forward and inverse interleaving

If final exposed cores have original graph distance at least three, their closed one-neighborhoods are disjoint. Every endpoint of every query lies in the appropriate one-neighborhood. Thus a query from one side does not change the other side's charged set, queried-edge status or incident-edge order. At any stage choose the smaller of the local next charged origins; this is exactly the global common NS4 rule and preserves the order inside each local trace. When one local trace stops, the other cannot reactivate it.

Conversely, split an original Far trace by the final core of each query origin. Each origin has a unique such core. Ignoring the other subsequence leaves the same first local charged vertex and incident list. The first local trace is a single stop on G. Removing its queried edges has no endpoint at any second local origin, so the second local trace is the same single stop on H1. The split is unique and includes empty traces for repeated pairs. This proves SR6's record bijection.

On physical nonmeeting records the same argument identifies these local traces with EJ15's decorated complete-component shadows. In particular, a queried-zero edge can have its external endpoint in the other complete component outside that other exposed core. This does not invalidate the argument: the endpoint is not charged, and Far places it outside the other core's one-neighborhood. Disjoint complete components alone would not imply these endpoint-set facts; the proofs correctly use exposed-core distance.

### 4.3 Exact original weights and active sets

Multiplication of the two single-stop parity densities and the actual factor V_H1/V gives

\[
 \frac{w_aw_b}{V}t^{N_1}\frac{\mathcal Z_0(H_1)^2}{\mathcal Z_0(G)^2}
 \frac{V_{H_1}}V
 \frac{w_cw_d}{V_{H_1}}t^{N_2}\frac{\mathcal Z_0(H_2)^2}{\mathcal Z_0(H_1)^2}
 =\frac{w_aw_bw_cw_d}{V^2}t^{N_1+N_2}
 \frac{\mathcal Z_0(H_2)^2}{\mathcal Z_0(G)^2}.
\]

This is the original NS stopping density, not a conditioned or retuned source law. The parity partition is not confused with the integer-current partition W. The reverse factorization follows by simultaneous exchange of source-pair and color labels; the query rule uses the union of charges, so it is invariant under that exchange.

On Far, the second queried edge set has no endpoint at any vertex of the first possible active pool. The degree test is therefore unchanged, and D_beta equals the corresponding AB7 active set in the actual common graph. Remote deletion can still alter covariance. EJ18 and SR17 assert the set equality, not kernel equality.

For SR8, the first-shadow subdensity r=v_beta times the second-stage Far probability lies in [0,1] and has mass 1−epsilon. This gives the measure domination, bounded-functional error, cemetery total-variation equality and conditional total-variation bound stated in SR9. Algebraically, epsilon decomposes into E(1−v) plus the accepted geometric rejection cost. For EJ19, the nonmeeting complete-current sublaw is exactly nu_2. Removing its non-Far records costs at most Q_NS(Far complement)≤p^(−2)delta. The remaining submeasure is part of original Far; it needs no additional delta subtraction and no assumption that physical nonmeeting is observable at stopping.

## 5. SR's mixed fourth and adaptive-retention proof

### 5.1 Inputs and their domains

I fully read the own two-source deletion proof, the FC overlay and defect's exact `signed-energy-product.md` payload. I also freshly opened [DSS v3](https://arxiv.org/html/2107.09243v3), reading its finite-ferromagnet setup, Theorem 1.1 and Corollary 1.3 including (1.4). This was a statement and applicability check, not a new full audit of the paper's proof. Corollary 1.3 allows arbitrary signed external fields in its covariance maximum. The zero-field Hessian therefore gives the positive semidefinite fourth slices used by the local proof; positive combinations and repeated Cauchy–Schwarz give the nonnegative four-source Hölder bound. It does not give a Loewner order between two edge-deleted covariance matrices.

The exact mixed component deletion identity is coefficientwise. Smearing its two test labels separately yields SR12 for different nonnegative f,g without postulating a new polarization identity. The queried edges touch a subset of that same complete augmented component, so G minus that component is an induced subgraph of the actual edge-deleted graph. Entrywise GKS and nonnegative probes give SR13 with the correct direction.

The freshly read four-state clock proof is self-contained in its finite algebra. Its Z8 matching-parity cover has the stated 2^n multiplicity and finite character sums; the normalized mixed comparison keeps its two separate partition functions. The all-plus fourth character is −U4/2, with physical repetitions retained. Its coefficientwise conclusion gives D_H1(w)≤D_G(w) for fixed nonnegative w at zero field. FC1 is the precise adopted scope. Neither normalized delta monotonicity, a general-order CJN theorem nor a field-conditioned deletion theorem enters SR15–SR16.

### 5.2 Acceptance cancellation in energy units

After beta is fixed, both a_beta and b_beta are selected before gamma. Conditional SR13 and fourth Hölder yield

\[
 E_\gamma L(a,b)
 \le\sqrt{\delta_{H_1}(w)}\sqrt{V_{H_1}(a)V_{H_1}(b)}.
\]

This uses D(a)≤2V(a)², which follows from the scalar fourth-moment lower bound. Multiplying by the actual sequential acceptance factor removes V_H1(w) from the normalized defect:

\[
 (V_{H_1}(w)/V)\sqrt{\delta_{H_1}(w)}
 =\sqrt{D_{H_1}(w)}/(\sqrt2 V)\le\sqrt\delta.
\]

The Far restriction may be dropped in this upper bound because the loss is nonnegative. This proves SR15, including arbitrarily sparse first-record probes and zero-probe conventions, without excluding small-V_H1 histories.

For 0≤f_beta≤c_f w, coefficientwise positivity gives D(f_beta)≤c_f^4 D(w). The accepted conditional mixed loss divided by sqrt(V_H1(a)V) is at most

\[
 \frac{c_f D_{H_1}(w)^{3/4}(2V_{H_1}(a)^2)^{1/4}}
 {2V\sqrt{V_{H_1}(a)V}}
 =c_f\left(\frac{D_{H_1}(w)}{2V^2}\right)^{3/4}
 \le c_f\delta^{3/4}.
\]

The constant is exactly the manuscript's constant. This cancellation fails if a probe is chosen using gamma and then moved inside the conditional expectation. SR does not make that substitution, does not bound the first adaptive probe's own G-to-H1 loss, and does not claim arbitrary two-sided adaptive contraction.

Expanding V(f−a) after deletion gives an increase at most twice the nonnegative mixed loss; the two individual nonnegative-probe variances decrease. The energy bound V_H1(a)≤C_a V proves SR18. For the unique positive-cone projection, scaling along its own ray gives C_H1(w,a)=V_H1(a)≤V_H1(w). SR20 follows from SR16 and V_H1(a)≤V. Its plus version uses the reverse factorization, and SR21 is an ordinary union bound, not independence. These are valid actual-common-graph statements.

## 6. SP's complete cloud, overlap and one-sided thinning

### 6.1 Same-law cloud identification

Given a single stopped parity record, the unqueried currents are independent vacua on H_beta and independent of all queried double-even padding. All positive queried edges belong to the one physical marked component T: odd edges are in the exposed core and every positive padded edge touches that core. The queried support has no second nontrivial positive component through which an additional remainder component could attach.

Consequently the original complete K is exactly the union of the remainder vacuum components meeting T, with all isolated seeds retained. This can be realized on the original conditional current space, not merely as a comparison to a newly augmented model. Every queried edge touches A subset T subset K. After K is removed, all those edges disappear automatically, proving the equality of induced graphs G minus K and H_beta minus the vacuum clear of T. The repeated-pair case gives an empty queried graph and T={a}, while K remains the full vacuum component of that seed. SP4–SP5 cover it correctly.

### 6.2 HP normalization and the exact budget

HP was freshly read in full, including its signed-field identity, actual boundary marginal, all partition-ratio variance terms, overlapping endpoints, clearing representation and finite-exhaustion cautions. Its current partition convention has no hidden spin-count factor. Conditioning on complete vacuum components meeting T leaves a squared vacuum partition on their complement. Multiplication by the zero-extended residual two-point function replaces exactly one vacuum factor by its sourced partition. The sum is the sourced avoidance mass, including the diagonal with its physical label. This proves the clearing identity used in SP7.

The original augmented complete-component deletion mean is delta. Add and subtract V_Hbeta, use the actual conditional cloud and the equality of surviving graphs, and then use HP12–HP14. This gives exactly

\[
 \delta=E_\mu\ell_\beta+
 E_{\mu,\xi}\frac{\mathscr H_{H_\beta,w}(T)}V
 =E_\mu\ell_\beta+
 E_{\mu,\xi}\frac{\mathscr P_{H_\beta,w}(T)}V+
 E_{\mu,\xi}\frac{\mathscr S_{H_\beta,w}(T)}V.
\]

The slack sign uses w≥0. No matrix-positivity claim for HP's slack, no lower comparison from prediction to hitting in the reverse direction, and no replacement of V by V_Hbeta is needed.

When an observed spin is isolated, it still directly predicts its own term in the full target M_w. Thus its contribution is w_z² to both prediction and hitting and zero to the slack. Independence removes all cross terms. SP11 is correct, and its explicit distinction from AB3 is essential: AB3 concerns disjoint-port prediction and could not delete this overlapping-target contribution. Empty, disconnected and repeated-source branches are retained throughout.

### 6.3 Independent vertex thinning on the actual active pool

For each exterior active-pool vertex, a deterministically selected queried anchor edge to A is double-even. Distinct exterior vertices have distinct anchors. Their genuine padding bits are independent Bernoulli(p). Active vertices already in A may receive independent auxiliary Bernoulli(p) bits, since discarding an available coefficient never removes a genuine port vertex from the actual law. These indicators are independent of the residual spin field and select a subset of the true active port.

For a nonnegative trial a, let C=C_H(w,a), E_a=V_H(a) and d_a=sum a_z². The thinning has E C_I=pC and E V_H(a_I)=p² E_a+p(1−p)d_a. Mean Cauchy–Schwarz, with the zero-vector ratio defined as zero, gives

\[
 E\frac{C_H(w,a_I)^2}{V_H(a_I)}
 \ge\frac{p^2C^2}{p^2E_a+p(1-p)d_a}
 \ge p\,\frac{C^2}{E_a}.
\]

The last inequality uses d_a≤E_a from nonnegative coefficients and nonnegative off-diagonal covariance. It is not true on that basis for signed trials. This is one-sided thinning of a fixed target's observer, hence the factor p rather than AB11's two-sided p². Projection on the nonnegative linear cone is at most full conditional prediction. Optimizing the unthinned ray proves SP16–SP18, including the retained nonnegative isolated-site term. A measurable arbitrary trial ratio is at most the cone optimum, so the final SP sufficient-form paragraph is also valid.

## 7. Fixed-source and full-Gaussian passage

The critical portions have the following justified order, with the inherited localization premise kept visible.

First fix a real source scale, a finite source cutoff and physical source tuple. The adopted critical localization gives almost surely finite complete marked records and complete-record total-variation convergence through genuine free outer boxes. Fixed-record query traces read only a finite neighborhood and stabilize. A fixed finite edge deletion is a strictly positive bounded local spin tilt; its finite spin moments therefore converge. For a feasible residual source pair the corresponding current law is conditioning to have zero counts on those finitely many edges, a positive-probability event. Zero residual correlations carry zero pair mass.

The passage for SP's cloud requires only finitely many fixed seeds or source-hit records, not a bound on expected cloud size. Its normalized hitting, prediction, slack and first-loss quantities are bounded by one. Its full prediction is a continuous function of the finite source/observation joint law, with zero-probability atoms extended continuously. For a fixed finite active set, strict positivity of the finite spin Gram gives a unique cone projection and continuity in the Gram and target covariance vector. Finite-record truncation then handles the random observation or active set.

The SR15 integrand is bounded by one, SR16 by c_f, and SR18 by 2c_f sqrt(C_a). Arbitrary finite first-record rules may be fixed on the limiting countable record space. The common-distance threshold depends on a finite neighborhood and stabilizes. The energy constraint passes with C_a(1+o(1)) if needed, since finite covariance is bounded by the same-deletion infinite covariance and the original deterministic variance converges.

EJ's k-packing is only a finite-graph algebraic extension. Its final one/two-current inequality can pass with k fixed without constructing an infinite-lifetime packing. A score that uses a covariance threshold can be fixed using the target infinite kernel and applied as the same bounded function of finite records; total variation then suffices. This differs from asserting automatic convergence of indicators at a changing threshold. Covariance-defined finite-volume projections require the separate finite-Gram continuity argument, as the manuscript states.

At fixed real L the Gaussian source is in l1. The original single-pair cutoff error is exactly 1−V_cut/V, and the double-pair analogue is 1−(V_cut/V)². The conditional current/query kernels do not depend on the source coefficients after the marks are chosen. Uniform covariance bounds control source-variance and fixed-moment tails on every deleted graph. Conditional expectation is an L2 contraction, so the prediction functional also converges uniformly in the observed set under the deterministic l1 target tail. In SR, f and w are cut off on the same boxes to preserve f≤c_f w. Finite-record continuity and boundedness suffice for the cone functional.

Only after these fixed-L constructions is L allowed to grow. This establishes the stated identities at all real Gaussian scales, subject to the adopted current localization. It supplies no uniform growing-component escape estimate, no passage from a selected positive scale class to an all-scale limit, and no proof of O1–O5. I did not freshly re-audit all primary papers behind the inherited localization or the unrelated spatial plateau assumptions.

## 8. Supplementary diagnostics: what was actually checked

I fully read root's scratch `p21_check_single_stop_budget.py` and `single-stop-prediction-budget-exact.json`. **Root executed them; I did not independently execute them.** I also fully read the peer NS stopping checker's code while considering a separate trace diagnostic, but abandoned that duplicate execution when root selected the more useful single-stop test. No new numerical or exact enumeration was executed by this reviewer.

The supplied result has two finite fixtures: a square with nonuniform source, including a zero-source vertex, and a three-leaf star. Both use J=log 2 and p=9/25, not beta_c. The reported totals are 193 raw single-pair current records, 43 parity records and 61 padded records. They include repeated sources, empty queries, positive double-even occupations and nonzero isolated-observer contributions. Direct rational spin sums and finite active-set cone optimization check the complete-cloud identity, actual surviving graph, stopping density, genuine padding law, HP budget and one-side cone bound. The square has a strictly positive HP slack; the star's reported slack is zero.

The raw edge classes sum all integer multiplicities rather than truncating counts. The new script deliberately loads only the definition prefix of the inherited NS oracle by AST, stopping before its historical unguarded fixture runner. I read that mechanism in the new code. I checked the identities of its two inherited oracle files against the fixed tree, but did not newly read both complete inherited implementations. Root reported that an earlier exploratory import had triggered the old runner and that its historical result remained byte-identical; this report does not turn that account into a new independent execution or an audit of its entire implementation ancestry.

These finite checks calibrate the new interfaces on their stated fixtures. They are not evidence of critical-scale positivity, an all-graph proof, or formal proof-assistant certification. The mathematical verdict rests on the analytic reconstructions above.

## 9. Source depth and identity accounting

The exact bytes of all local inherited sources listed in the companion JSON match their path blobs in the complete tree `d34b9ef9faf5deda3f35a91dc6e01a2bbbef22fd` of immutable commit `a90af0420fb0806ecde26ca486c8c398ee2bb63a`. That commit/tree was independently identified in the earlier P21 peer intake. This records the snapshot containing the bytes; it does not assert that the files originated in that commit. In particular the raw fourth clock source also matches the explicitly adopted 96a3713 payload.

Fresh full mathematical reads for this review were: own `two-source-deletion-stability.md`, `fourth-clock-registry-scope-revised.md`, `ns-active-boundary-padding-interface.md`, `ns-residual-covariance-budget.md`, `many-source-deletions.md`, `source-cluster-capacity-and-deletion.md`; peer `native-two-parity-stopping-batch14.md`, `signed-energy-product.md`, and HP `current-hit-prediction.md`. Full-file coverage includes finite proofs and each file's stated boundaries. A short combined-output truncation in an earlier FC opening and NS middle passage was explicitly repaired by rereading the missing ranges; no missing range is counted as read.

Fresh primary-web scope was bounded: DSS v3 setup through Corollary 1.3 and its remarks; ADC v4 Proposition A.3 and A.10–A.16's finite-proof neighborhood. Their entire articles and all cited proofs were not freshly read. The same applies to the NS localization ancestry, prior spatial plateau/envelope proofs and unrelated mixed-moment or conformal obligations. The authors' longer reading inventories are their own, not this reviewer's inventory. The earlier P21 peer delta audit is a separate bounded intake; it does not silently enlarge this whole-proof review into a repository-wide or literature-wide audit.

## 10. Research consequence and unresolved positive input

The shortest sufficient new interface in this batch is SP18:

\[
 \delta_L\ge p\,E_{\mu_L}q_\beta,
 \qquad q_\beta=
 \frac{\mathscr P^+_{H_\beta,w_L}(D_\beta)}{V_{w_L}}.
\]

Thus any fixed positive mean of the actual one-stop capture, or of a legal nonnegative trial ratio bounded by it, gives a positive fourth-deficit floor on the same scales. The exact identity has nonnegative first-loss, prediction and HP-slack terms; it is not an equivalence between delta and cone capture. A small cone mean could coexist with a positive deficit carried elsewhere.

EJ resolves a same-event intersection problem conditionally on a positive single-stop event. SR resolves the other core's adaptive deletion cost for probes already fixed before that exploration. SP makes those two stronger tools optional for this particular sufficient route. None supplies the missing mean. A complete augmented occupation estimate, a full-G core capacity, a bulk covariance-retention estimate or an upper tail for a different law cannot be substituted for that original actual-H positive input. The original non-Gaussian conformal scaling-limit problem remains open, and the appropriate adoption is a rigorously bounded P21 advance with this explicit remaining task.
