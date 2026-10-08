# Independent review of zero-crossing attachment and retained avoidance

> 第90批采用的完整非作者审查；所审作者原稿逐字保存在[冻结归档](../input/single-current-mass-and-attachment-intake/frozen-manuscripts.json)。本注记之外逐字保留审稿冻结稿；[来源与实际阅读范围](../input/single-current-mass-and-attachment-source-audit.md)不增加任何祖先结果的审稿票。

Ising 3.3.3. Reviewer: review_native_initial_cost. Reviewed authors: retained_profile_continuation and root. **PASS in the stated scope, with no mandatory mathematical correction.** This review reconstructs ZA1–ZA17, all unnumbered finite and limiting arguments, and the precise open status of ZA18?. It does not prove that the new clipped budget tends to zero.

## 1. Exact object, independence and actual reading

The reviewed author main is zero-crossing-attachment/zero-crossing-attachment-and-retained-avoidance.md, 16,650 UTF-8 bytes / 229 literal LF, SHA-256 e9a26f20ee92a02e0f8e2385f0f6f8d5b8e72888b8428324c1812a34ae0bf194, Git blob 1c64776a93771bc6b31b614f7acc81348d75b1d6. The final source ledger is v2, blob 50bdb71f8a4583b02d41be34fef6d60b099d80e6; the final protocol is v2, blob 43dbd68c1e9131904c1061976274b6ca3dbaaf18; the freeze is blob bac46e99d9fb749de28654ea43d8afc869c73235. All four complete strings were fetched, independently hashed and read. Their identities match the handoff exactly. Superseded metadata was not substituted.

Authors reported the final four-object readback at 2026-10-08 19:54:33 UTC. My first retrieval of this new proof was after that freeze, at 19:55:21 UTC. I received no ZA proof, supplied no proposed step or repair, and did not inspect an unfinished attachment manuscript beforehand. Root and retained are both author-side and do not supply independent votes. This is the one new complete nonauthor review of ZA.

My immediately preceding SMC manuscript used the older unit-2 ND finite conditional hitting theorem and general capacity methods. I am SMC's author and was PT's independent reviewer. Neither role is a contribution to ZA's new proof. In particular the earlier SMC work concerns the odd component and a mass/capacity lower certificate, whereas ZA fixes the entire positive first-current component and computes a different crossing kernel. Those roles do not create new review votes for their common ancestors.

Four predecessor objects were freshly read in full in this ZA pass: NDP366, NDPR102, MC343 and MCR136. PT's 239-LF author main and my old 218-LF PT review were freshly read completely; the latter is my own existing report, not a second independent review. Unit-2 ND's full 327-LF proof was already read during SMC and reread immediately before this task; its full 114-LF review was freshly reread here. CT's complete 243-LF canonical main and 296-LF review were read in SMC; this pass freshly reread canonical LF1–160, including the entire CT6/CT9 proof. HP's exact 474-LF original was previously fully read in the PT review; its complete needed finite argument, LF1–219, was freshly reopened here. FE/ID and their complete reviews retain the exact earlier PT full-reading scope. The source ledger separates those categories.

No new whole external paper was read for ZA. In particular my prior ADC and recent Aizenman–Burchard directional readings are not new ZA premises. The finite colored-link switch and partition calculation are reconstructed below; the prescribed critical complete-record existence theorem is adopted through the fully read FE/ID chain with its existing primary-source limits. The author's concurrent SC/VD scope comparison was read as part of the final metadata, but I did not separately audit those six concurrent files for this review and do not certify their theorem claims by proxy.

## 2. Original weights, complete record and independence: ZA1–ZA3

The current normalization is the spin partition divided by 2 to the power of the vertex count. Expanding the spin exponential shows that only even incident current parity survives. Thus an isolated vertex and the empty graph both have current partition one. Finite nonnegative couplings make every current sum absolutely convergent. Zero couplings use 0^0=1; zero-parity vacuum normalizers are always positive.

For nonzero nonnegative w, GKS and the diagonal give V_w at least the sum of w_i squared, so it is positive. Multiplication of the original ordered-pair probability w_a w_b G_ab/V_w by the conditional sourced-current law cancels G_ab and gives the raw law
\[
 \frac{w_aw_b}{V_wZ_H}{\sf w}_H(n_1)
 \mathbf1_{\{\partial n_1=a\triangle b\}}.
\]
It assigns zero mass to impossible zero-correlation sectors without dividing by their zero normalizers. The same statement applies to v. All ordered physical slots remain, including a=b or repeated labels across the two independent experiments.

For distinct first marks, parity forces them into one odd component and hence into the same positive first-current component T. If they coincide, the physical root is retained, including an isolated singleton. A complete positive-component record fixes its internal first-current counts and sets every first-color crossing count to zero. The source boundary is fully accounted for internally; the first current on D=U\T therefore has empty parity and conditional law P_D^empty. Its normalized law depends on the record only through T.

The independent full-domain vacuum m_H remains independent after conditioning on this first-color record. Likewise the second original v-sourced-plus-vacuum pair, determining C', is independent of the entire first pair and its retained record. This is not conditioning C' to avoid T. Both h_v(T) and pi_v,T(u) are probabilities in the unchanged original target law.

For u in D, K_u is defined by paths in D using n_D and the restriction of m_H. An excursion of m_H through T is not allowed in that defining connection. Such excursions are nevertheless present in the full second-color weight and must remain there during switching. This is exactly the common-domain convention needed in ZA3–ZA6.

## 3. Parity calculation and exact event kernel: ZA4–ZA6

Fix a crossing edge e=(x,y) with x in D, y in T. Removing only e leaves the induced D-current domain unchanged. Write H_0=H\e. Expanding the full vacuum partition by the parity of m_e gives
\[
 Z_H=\cosh J_e\,Z_{H_0}+\sinh J_e\,Z_{H_0}^{x\triangle y}
 =\cosh J_e\,Z_{H_0}(1+t g_0).
\]
This proves ZA5. The denominator 1+t g_0 is positive and is the actual full-domain vacuum normalizer ratio.

For a positive even m_e, its edge sum is cosh J_e−1, and the remaining second current has empty boundary on H_0. The raw connection sum on D is
\[
 \sum_{\partial n_D=0,\ \partial m_0=0}
 {\sf w}_D(n_D){\sf w}_{H_0}(m_0)
 \mathbf1_{\{u\leftrightarrow x\text{ inside }D\}}
 =Z_D^{u\triangle x}Z_{H_0}^{u\triangle x}.
\]
To justify this identity, distinguish copies at fixed total integer current. A deterministic path in the common-domain total support permits toggling colors along it. This preserves the total-current weight and gives a bijection between the two source assignments. Outside D every copy stays in the H_0 color. On the switched side, the D-current itself has boundary u triangle x and therefore already forces the restricted connection. No independent-edge assertion about m_e and K_u is made.

Multiplying by cosh J_e−1 and dividing by Z_D Z_H yields
\[
 P(E_{u,e},m_e\text{ positive even}\mid T)
 =\frac{(1-\operatorname{sech}J_e)G_D(u,x)a_0}{1+t g_0}.
\]
This is the first line of ZA4. The coefficient is 1−sech J_e, not t squared.

For odd m_e, the edge sum is sinh J_e and the H_0-current has boundary x triangle y. The identical common-domain path toggle changes the source sectors to (u triangle x,u triangle y), leaving all outside-D copies unchanged. The D-current again forces the restricted connection. Its raw sum is therefore Z_D^{u triangle x} Z_H0^{u triangle y}. Division gives the second line,
\[
 P(E_{u,e},m_e\text{ odd}\mid T)
 =\frac{tG_D(u,x)b_0}{1+t g_0}.
\]
This retains the true edge-deleted correlation b_0, which may include a detour from u to y. Replacing it with a direct-edge surrogate would not be the same event.

The calculation covers u=x: the first switched source then cancels, its partition is Z_D, and connectivity is reflexive. Since u is in D and y is in T, u=y does not occur. Physical first or second source repetitions do not change this conditional calculation. Disconnected domains and zero correlations cause products to vanish, without invalid division.

The ordinary edge expansions give
\[
 G_H(u,x)=\frac{a_0+t b_0}{1+t g_0},
 \qquad G_H(u,y)=\frac{b_0+t a_0}{1+t g_0}.
\]
Substitute these in the second expression in ZA6. With c=cosh J and k=sinh J, its coefficient of a_0 is kt−(c−1)=1−1/c, and its coefficient of b_0 is k−(c−1)t=t. Hence the difference formula is precisely the sum of the two positive parity contributions. Its negative term has not been dropped, and total nonnegativity follows from the first expression. At J=0 both parity sums and both forms of the bracket are zero.

A useful cross-check against NDP is the missing first-color even opening: NDP's odd-record identity has tG_D(u,x)G_H(u,y), because the first crossing count is independently even and can be positive. ZA has fixed that count to zero. The change of coefficient and retained subtraction are necessary consequences of the changed record, not inconsistent formulas for the same conditioning.

## 4. Edge bounds and first-crossing event: ZA7–ZA8

GKS gives G_H(u,y) at least G_H(u,x)G_H(x,y), and symmetrically G_H(u,x) at least G_H(u,y)G_H(x,y). Edge monotonicity gives G_H(x,y) at least t. For t>0 these imply
\[
 tG_H(u,x)\le G_H(u,y)\le G_H(u,x)/t.
\]
They remain meaningful when one of the correlations vanishes; no quotient by G_H(u,x) is required. Inserting these bounds in the exact bracket gives lower coefficient
sinh J times t minus (cosh J−1)=1−sech J
and upper coefficient
sinh J divided by t minus (cosh J−1)=1.
Multiplication by G_D(u,x) proves both sides of ZA7. The J=0 case is separately zero.

A path from u in D to T has a first edge crossing from D into T. Before that crossing its path lies in K_u. All first-color crossings are zero, so the crossing must carry positive m_e. Conversely, any E_u,e gives a D-path from u to x followed by that crossing, and the fixed internal first current then joins it to the marked root. This proves the event union in ZA8 in both directions.

The boundary sum J_T(u) is consequently the conditional expected number of accessible positive crossings, and bounds the attachment probability above by a union bound. Several such edges can serve the same attachment. Neither equality with the connection probability nor a reverse union bound is used. No covariance matrix order is inferred from the scalar bounds.

## 5. Actual avoidance measure and original denominator: ZA9–ZA12

The spanning internal coefficient W_xy(B) has the same two-color symmetry as PT8. Its raw sum is zero for disconnected B, retains x,y in B, and has W_xx({x})=1. Decomposing a genuine full target pair by its rooted positive component B makes both color crossings zero and leaves two vacuum exteriors on H\B. Thus for B avoiding T,
\[
 P_v(C'=B)
 =\frac{W_v(B)Z_{H\setminus B}^2}{V_v Z_H^2}.
\]
This is an unconditioned probability in the original v law. Summing these terms with u in B gives pi_v,T(u).

I independently checked the partition-ratio direction in ZA10. In the even-parity partition, insertion of a vertex sums nonnegative products of incident tanh couplings times old-domain even spin correlations. Enlarging the old domain increases those correlations by GKS and adds nonnegative terms. Successive insertion therefore proves log-supermodularity. For the sets D and H\B, their union is H and their intersection D\B, so
\[
 Z_{\rm ev}(D)Z_{\rm ev}(H\setminus B)
 \le Z_{\rm ev}(H)Z_{\rm ev}(D\setminus B).
\]
In the current-to-even partition conversion every cosh factor cancels except one inverse cosh on each T-to-B edge. Therefore the displayed ratio a_T(B) is positive and at most that product of sech factors, hence at most one. Internal edges and edges from B to D\B cancel; no edge is counted twice. This is precisely the earlier ND insertion argument, not a new signed-field likelihood theorem.

If V_v^D>0, the law Q_v^D is normalized by its own variance and two vacuum partitions. Multiplication gives the pointwise identity
\[
 \frac{V_v^D}{V_v}Q_v^D(B)a_T(B)^2
 =\frac{W_v(B)Z_{H\setminus B}^2}{V_vZ_H^2}.
\]
The two powers of a_T and the surviving original V_v are forced by this equality. Consequently ZA11 is exact; it does not drop target source mass in T, renormalize after avoidance, or replace the target law by Q_v^D.

For the one-visit identity on D, switch the first source mark x to the query u. The original sectors (x triangle y,empty), restricted to the event that the marked component visits u, become (y triangle u,x triangle u). Each switched sourced current forces its own endpoint to u, so the required union connection is automatic. The raw hit weight is Z_D^{x triangle u}Z_D^{y triangle u}. If x=y, or u equals either mark, cancellation and reflexivity give the same identity. Smearing all physical ordered marks yields Q_v^D(u in B)=F_v,D(u)^2/V_v^D.

Using a_T squared at most one in ZA11 now proves ZA12 with denominator V_v. On V_v^D=0, the diagonal and nonnegative terms force v to vanish on D. Both target marks are then in T almost surely, so h_v(T)=1, pi=0 and F_v,D=0. No deleted-source probability is defined on this branch. The case D empty is included.

## 6. Four-current budget and clipping: ZA13–ZA15

Fix the full first record. The independent target pair C' still has its original law, while attachment of u is determined by the mixed exterior (n_D,m_H). Consequently for each u in I\T,
\[
 P(u\in C',\,C'\cap T=\varnothing,\,u\in C\mid T)
 =\pi_{v,T}(u)P(u\in C\mid T).
\]
This uses independence of the two original experiments, not independence among crossings or among query vertices. A union bound over u and then ZA8 prove the first line of ZA13. ZA12 proves the second line with the original V_v and true free deleted-domain potential.

The same conditional event is bounded by P(C' avoids T)=1−h_v(T). Taking the minimum gives a nonnegative budget at most one. It is zero on the zero-deleted-source branch. Averaging under the original w first-current law proves ZA15. No bias by V_v^D, a partition ratio, or a selected crossing edge is inserted into that outer expectation.

Retaining pi_v,T in the sum indeed gives the stronger stated budget. Both estimates bound a hitting event by a count and may be very coarse. Their validity neither implies that the average count is small nor that clipping usually occurs in a useful branch.

## 7. Fixed-R infinite passage and summable sources

The finite theorem requires no dimension, SQ hypothesis, criticality or source-scale estimate. Its infinite extension is restricted to the prescribed critical free nearest-neighbor model and FE/ID's existing complete two-current records.

First fix finite physical source tuples and a finite query window. Each sourced-plus-vacuum record converges in total variation on its countable space of finite marked components with internal integer counts and zero crossings. Extracting T from the first color is a deterministic map of the first pair record. Taking a product of two independent pair laws preserves TV convergence. Thus the left event of ZA15, including avoidance and a nonlocal finite-component intersection, is a bounded function of genuine records. No complete component of the union of all four infinite currents is postulated.

For each fixed finite T, its lattice crossing set is finite. The correlations of H, H\T and H\e converge under the actual free exhaustion on their respective graphs. The nonnegative parity representation of A_e prevents any sign ambiguity in its limit. For a finite target, each F_v,D is a finite sum; h_v(T) and pi_v,T(u) converge by the independent target record's TV. Therefore the clipped finite-window budget converges pointwise for each T. No infinite partition function is used; its limiting edge kernel is defined by the finite spin-correlation formula.

The random T-law is tight on its countable family of finite vertex sets, as a consequence of record TV. Given an error tolerance, retain a finite family of such sets with large limiting probability. Pointwise convergence becomes uniform on that finite family. The bound 0≤budget≤1 controls its complement, both in finite volumes and in the limit. This proves convergence of the actual averaged budget, rather than attempting to pass an unbounded boundary-edge sum under TV.

Next fix nonnegative nonzero summable sources w,v. In the limiting state, truncating one source to J gives the exact original endpoint law conditioned on both marks lying in J, with omitted mass 1−V_b1J/V_b tending to zero. The fixed-endpoint current kernels are unchanged. Product TV treats the two independently truncated pairs, including all diagonal marks. Potentials converge by the deterministic l1 tail and 0≤G≤1, including on the true punctured graph for each fixed T. h_v(T) converges by the target record TV. The same finite-family argument and clipping pass the budget. The positive V_v normalizer is fixed in this limit and converges without needing a lower bound uniform in R.

Alternatively ID's direct summable-source free-box passage yields the same law. Neither route interchanges source width and outer volume, assumes a quantitative source-uniform TV rate, or constructs an extra infinite mixed exterior current law. The finite conditional proof is sufficient once its bounded consequence has passed.

## 8. Spatial tail and prediction/capacity: ZA16–ZA18?

Set both original sources equal to the full w_R only after the fixed-width construction. If C meets C' but has no intersection with it inside Q_MR, a meeting vertex is outside Q_MR and hence C is not contained in that cube. CT9 bounds this event by C/M for every sufficiently large real R and M≥4. This tail estimate belongs to the same full Gaussian sourced-plus-vacuum law; no SQ restriction or Binder vanishing was needed for CT9. Combining it with ZA15 proves ZA16.

The exact disjoint event decomposition is
\[
 P(C\cap C'\ne\varnothing)
 =P(T\cap C'\ne\varnothing)+\varepsilon_R,
\]
because T is a subset of C. PT5 gives the first term at most 2delta_R−delta_R squared. This does not identify either event with direct intersection of two separate sourced components.

For every realized C, HP's entrywise hit/prediction identity, smeared by nonnegative w_R, gives
\[
 {\mathscr P}_{w_R}(C)/V_{w_R}
 \le P(C'\cap C\ne\varnothing\mid C).
\]
The spin sample defining the deterministic functional is independent of the current record. To recheck the HP input: the finite signed-field component expansion writes averaged conditional covariance as current avoidance plus a sum of nonnegative component weights times variances of actual boundary partition ratios. Total covariance gives prediction=hit−that remainder. Boundary-observed endpoints have zero remainder, and repeated endpoints use the same variance switch. Nonnegative target smearing is indispensable; no positive-semidefinite matrix remainder is asserted.

The trial capacity is at most this normalized prediction by L2 Cauchy–Schwarz against the observed linear trial. It is monotone in its permitted support, so capacity(C\T)≤capacity(C). Averaging and applying the preceding disjoint decomposition, PT and ZA16 prove each of the three separate inequalities in ZA17. They are not a bound on the sum of its three left-hand quantities.

The proposed input ZA18? is sufficient only with its stated quantifiers. At each fixed M assume the actual averaged clipped budget tends to zero along the designated SQ branch. Together with delta_R tending to zero, ZA16–ZA17 first give a limsup bounded by C/M. Send M to infinity afterwards. The manuscript does not prove ZA18?, the existence of such a Binder-vanishing branch, any rate, or a nonvanishing native-capacity floor. The positive boundary sum and its retained avoidance weight remain an actual quantitative obstacle.

## 9. Source and scope disposition

| Author portion | Independent check | Disposition |
|---|---|---|
| ZA1–ZA3 and record prose | Raw ordered-source law; physical repetitions; zero crossings; two independent pair records | Pass |
| ZA4–ZA6 | Positive-even and odd count sums; legal common-domain switch; exact bracket and zero coupling | Pass |
| ZA7–ZA8 | GKS coefficients; reflexive and zero-correlation cases; first-crossing equivalence and upper count | Pass |
| ZA9–ZA12 | Component coefficients; vertex insertion direction; sech boundary ratio; a squared and original V_v; zero deleted source | Pass |
| ZA13–ZA15 | Actual target avoidance; conditional independence; both upper bounds and clipped original-law average | Pass |
| Fixed-width/full-source prose | Finite records, product TV, finite T families, true free punctured covariance, l1 endpoint/target limits | Pass |
| ZA16–ZA17 | Existing all-real CT tail; disjoint meeting split; HP nonnegative predictor and actual capacity | Pass |
| ZA18? and attribution | Sufficient but unpaid core budget; old ND/NDP/MC credit; no new Gaussian exclusion | Pass in declared open scope |

The unit-2 notation NC in ZA points to native-decoration-capacity.md, which I called ND in SMC. This is a label difference, not a different theorem. NDP's two-sided-power potential corollaries and MC's rooted contact bounds were fully read as predecessor context but are not imported as estimates for ZA's zero-crossing record. In particular the independent Bernoulli openings used for their odd-record lower contact bounds are absent here.

The final author metadata v2 records additional concurrent SC/VD comparisons after the main was first stored. It preserves the original main and the earlier metadata history. This review binds the final v2 package and certifies ZA's proof independently of those concurrent claims; it does not backdate source reading, certify their six files without reading them, or assign any extra independent-review vote.

All original author/source objects remain unchanged. No filesystem, numerical enumeration, simulation, mathematical helper, path/tree/commit/ref mutation, or Forum action was used. Only metadata identities were computed by my own previously frozen method. The four new reviewer objects are to be stored as exact strings, created as orphan blobs, and read back completely. The original non-Gaussian conformal scaling-limit problem remains OPEN.
