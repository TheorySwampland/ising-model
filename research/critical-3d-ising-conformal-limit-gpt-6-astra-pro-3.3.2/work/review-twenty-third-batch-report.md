# Independent report and scope review of research batch 23

Unit **Ising 3.3.2**. Review of the final batch-23 root reconstruction, source record, two complete main manuscripts, their two separate non-author reviews, and the newly added batch-23 portions of five overview files. The verdict is **PASS after two source/scope clarifications**, both adopted before the identities below were bound. Neither main proof required a mathematical change.

The reviewer is not an author of either main proof or its existing non-author review. The reviewer **is the author of the two peer intake files**. References to those intakes below are therefore author-scope and summary-consistency checks, not a second independent audit of the reviewer's own work. Their actual peer reading scopes remain those explicitly recorded in the intakes and source ledger.

## 1. Exact final objects and reading depth

Both main manuscripts, RT1–RT33 and CG1–CG34 with all prose, were read completely. Both separate non-author reviews, the root reconstruction and the resumption record were also read completely. The finite probability, tensor, projection and normalization arguments relevant to the summaries were independently recomputed. The CG top-degree theorem was used at its explicit reviewed interface: this report reader did not newly fetch and read the full TC source. Its complete direct reading and reconstruction by the CG author, its separate non-author reviewer and root remain attributed to those readers.

For README.md, ENTRY.md, output/status.md, work/source-audit.md and checks/README.md, the fresh semantic reading covers the entire newly added batch-23 section and the short preceding frame needed to locate it. The full historical bodies were checked by byte reconstruction, not freshly reread or recertified mathematically. Full-file hashes identify exactly the published candidates; they do not enlarge that reading scope.

| Bound file | Bytes | SHA256 |
|---|---|---|
| work/rare-three-site-selfsource-calibration.md | 16990 | 54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61 |
| work/review-rare-three-site-selfsource-calibration.md | 9787 | ed84a5458f4286c0e596428a5f83497324f2dd28129dd418d5932b1fa03bdd36 |
| work/complete-mask-cubic-gain.md | 22876 | 046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e |
| work/review-complete-mask-cubic-gain.md | 19476 | 7633e4faf7050559b1a0dd0012f0d59ce198619c7888aaf0bc37fffbba7ff7b4 |
| work/review-twenty-third-batch-root.md | 14656 | b857d60abe4f1847ff8577c227ebc0fc9afb499796a74be104d8a2e11cc60521 |
| input/batch23-resumption.md | 7881 | e1f670adab3a6a5582b5ccd286bcacad28e278d78d96415127072cc4eb411699 |
| README.md | 96826 | 4108a89f7f7bc76ff94b4a4d54dbd763bdf97e8130d2b3a0c90ae33240704e4a |
| ENTRY.md | 12368 | 03d858c7fa9e868ee0082a9e5ce44c3c46288b0c26a1b5b7e23e53c730fd9dde |
| output/status.md | 190975 | a4c5b45b56933050e92bb63aa8c807aa1592f1aab9718a80fe0313a443931bc4 |
| work/source-audit.md | 106338 | c8d36d6fb136a862b720e1d786b5d7bd65d8fffc3e93166af6020a5cfa6556a6 |
| checks/README.md | 25998 | 196d4cf32e702dc0ec66e25894a4108292a5ab7d651f49145dade6f79f0e2476 |
| input/batch23-peer-pruning-entropy-intake.md | 29705 | 78c0eeebe055edc8bd6cc0da90e6e83dcc170386e52c2e31baa5423aae8c61c4 |
| input/batch23-unit2-conditioned-linear-intake.md | 15523 | bd0340a4bdc962b37db616735669938a7a50c1d280b2604c153ffa62163fedec |

The root report's four-row main-proof/review table was separately parsed and matched to the actual bytes: all four entries agree. The two corrected files have the identities above, rather than their earlier report-draft hashes. The source record binds the final bounded unit-2 intake at bd0340a4bdc962b37db616735669938a7a50c1d280b2604c153ffa62163fedec; its final context-only wording change does not alter IL1–IL6.

## 2. Scope clarifications adopted during this review

**Rare variance range.** RT28 already required max_x t_x<=1 and alpha/gamma<=1. The initially frozen root summary R23.4 and status B23.1 displayed that variance expansion without restating this range. The next chosen schedule alpha_N=N^(-6) does satisfy it, but the isolated formula could have been mistaken for the entire small-strength interval. Root added the explicit conditions after R23.4 and next to B23.1, and the latter states that the chosen schedule satisfies both. The rare and uniform-strength theorems are now distinguished precisely. The main proofs were unchanged.

**Unit-2 source lines.** The exact 56,569-byte remote object, after removal of a scratch-only extra terminal LF, has 744 lines. Its two new supplements start at source line 559 and end at 744. The resumption table now uses that range and expressly denies a new whole-source reading, replacing its earlier approximate range and “745-line source” description. The byte identity, equations (39)–(49), and mathematical intake did not change.

No other necessary mathematical or scope repair was found. Neither clarification authorizes a wider source-chain audit or changes a theorem's hypotheses.

## 3. Rare self-source calibration reconstructed

The original Gaussian source, its infinite-state variance, gamma=lambda/W, r=V/(lambda W), and B=-kappa_4(X) stay fixed before the mask is sampled. In particular gamma is not set equal to V/W^2; that latter quantity is r gamma. The inherited weak Binder rate implies B^(-1)<=N^(3/4)log(2+N) on a full real tail. Every summary uses it only in this weaker eventual form, not as a positive limiting amplitude.

The full mask is independent of the spins, with pi_x=t_x/(1+t_x) and t_x=alpha w_x/lambda. Its finite-a.s. support is not replaced by an artificial exactly-three-site observation. The linear baseline is the complete mask-dependent projection L_B on every mask, including all absent-site flags. Those flags alone have no spin information. The inverse-inclusion ordered distinct cubic, after projection off that entire linear class, gives the exact one-direction gain b^2/S.

The signal calculation uses all three actual inverse-inclusion cancellations before estimation. For a forced triple I, the residual cubic correlation has absolute value at most one by Cauchy--Schwarz and projection contraction. The event of any extra observation has probability at most m, so summing with the positive original source coefficients gives the correct error

    |b-b_0| <= 2m(sum a)^3 <= C alpha gamma^(-5/2).

On exactly three sites the residual is orthogonal to each spin, canceling all disconnected pairings. The fourth-leg regression coefficients may be signed. Their absolute bound O(sqrt(gamma)), together with

    K_4(i,i,j,k)=2G(i,j)G(i,k),

gives the O(gamma) compensation after summation. Removing coincidences among the three cubic slots loses at most 6 sum_i a_i^2 F_i^2=O(N^(-3)). Thus the displayed negative-signal estimate |b+B|<=C(gamma+alpha gamma^(-5/2)) has the right sign and normalization.

For the variance, an unordered triple has six ordered copies and hence a factor 36 after squaring. There is one original mask probability, including one product of absent-site probabilities. The Gaussian triple weight sum contributes W^3/6, so the leading coefficient is 6r^(-3), not 36r^(-3). The original spin product's projection loss is bounded by eta^(-1) times the sum of its three squared correlations; the weighted infrared square sum makes the normalized correction O(N^(-2)). The absent probabilities and the factors 1+t_x cost O(alpha/gamma) in the expressly retained rare range.

For J>=4, the count bound uses E[J^6;J>=4]<=Cm^4 when m<=1. It does not substitute m^6 for a rare Poisson-binomial sixth moment. The resulting larger-mask variance correction is O(alpha/gamma) after multiplication by alpha^3. These computations verify the final R23.4 and B23.1 scopes.

At alpha_N=N^(-6),

    alpha_N/gamma <= C N^(-13/3),
    alpha_N gamma^(-5/2) <= C N^(-11/6).

After dividing the signal error by B, the powers are N^(-1/4)log(2+N) and N^(-13/12)log(2+N). Since

    [6r^(-3)alpha^(-3)(b^2/S)]/B^2
       =(b/B)^2/[alpha^3S/(6r^(-3))],

the relative gain calibration and its dN/N integrability follow. The overview statements correctly retain the physical cost: m_N tends to zero and S_N is comparable to N^18. They do not describe a bounded-variance estimator, a Gaussian record limit, or a positive macroscopic amplitude.

## 4. Uniform complete-mask gain reconstructed

The good event is a covariance-row condition on the original complete mask. It gates only the cubic addition. The original complete mask-linear optimum remains the baseline on bad as well as good masks. This is different from deleting observations and attempting to compare two complete polynomial spaces.

The finite-energy lower covariance bound gives G(i,j)<=1-eta for distinct sites. Thus a good-mask argument may permit one nearby neighbor. After forcing at most three sites separated by more than 4R, R=ceil(N^(1/12)), a local bad row must contain a rooted triple with two nearby selected neighbors. The count has either zero or one forced vertex, since two forced vertices cannot fit in that diameter. Its total bound is C(m+3)(alpha R^3/lambda)^2. The far row has mean at most alpha and jumps at most C/R, giving exp(-cR) by the displayed exponential-moment estimate. The union is over selected roots with their inclusion probabilities plus the forced roots, not over infinitely many potential lattice sites.

The resulting conditional whole-mask bound is uniform for all 0<alpha<=alpha_0 with one common large N_0. In particular no unspoken lower bound on alpha is used. The polynomial part is O(N^(-1/2)), with the smaller O(N^(-13/6)) contribution absorbed; the other part is O(N^(5/3)exp(-cN^(1/12))).

The near original source-triple mass is bounded using the crossed fourth-current channel

    K_4(X,i,j,k)<=2F_j G(i,k).

Summing i and using sum a_jF_j=1 gives CR^3/N^3, including repeated labels. On distant triples, the three-forced-site probability retains the positive first-leg tensor signal. For the signed inverse compensation, z outside the triple has a genuinely extra original inclusion probability pi_z, producing a relative O(alpha B) bound. A repeated fourth leg has no such probability and instead contributes O(gamma) by the exact repeated-label identity. The summaries preserve this distinction and do not use positivity of inverse coefficients.

The variance upper bound uses the exact fact that a projected odd cubic is zero on at most two spins. Hence J^3 1_(J>=3)<=(9/2)(J)_3 and S<=Calpha^(-3) even in the very rare range. The lower bound uses the separately reviewed degree-three quotient coercivity, after lower-degree cancellation. Its application yields factor 36 per unordered triple and therefore leading lower factor 6c_3r^(-3) after converting the distant ordered triple sum. It is not a lower bound for a combined raw linear-plus-cubic Gram matrix.

Together these estimates imply

    c alpha^3 B_N^2 <= b^2/S <= C alpha^3 B_N^2
    for every real N>=N_0 and every 0<alpha<=alpha_0.

The constants and scale threshold are uniform over the entire strength interval. Both sides apply to the stated particular predictor. The complete cubic optimum and full posterior inherit only its lower bound. Every new overview and the root report keep that direction correctly.

At alpha_N=N^(-1/4), the signal relative error is logarithmically integrable, the expected count lies between cN^(3/4) and CN^(17/12), and the maximum raw coefficient is O(N^(-1/4)). The batch-23 variance result remains comparability, not an exact leading constant in this many-observation regime. No central limit theorem or continuum polynomial transfer follows from the small coefficients.

## 5. Infinite support and source preservation

Both proofs construct their objects at fixed N and alpha before taking a scale limit. The independent count has exponential moments, the original Gaussian source has a deterministic l1 tail, and each selected coefficient is bounded at that fixed experiment. The cubic is controlled by a constant times J^3. Projection contraction controls its squared norm after conditioning on the mask; no pointwise domination of an orthogonal projection by its target is asserted.

Increasing deterministic mask windows eventually contain the full realized mask almost surely. Count-moment domination justifies the L2 and score passages; finite-a.s. support alone would not. In finite free-box approximations, the original V, lambda and inclusion probabilities remain unchanged. The source truncation is removed at fixed scale, and the observation window is subsequently enlarged. The good event uses the original infinite-state covariance, avoiding an unproved threshold-continuity claim when finite-box covariances converge.

These arguments support the all-real-scale statements after fixed-scale construction. They do not identify a limiting infinite nonlinear posterior, retune magnetic normalization, or exchange the volume and source-scale limits.

## 6. Intakes, authorship and exact source scope

The two intakes are authored by this report reviewer. This section checks that the root and overview summaries faithfully retain their statements; it is not a new independent mathematical acceptance of those same authored intakes.

The pruning/entropy intake's part I fully reads the two peer 3.3.1 main proofs at 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a. Its component-support identity, after forgetting endpoint orientation, gives

    Q_(u+v)=(V_u/V)Q_u+(2C_uv/V)Q_uv+(V_v/V)Q_v.

Only this projected support law is dominated; the statement is not promoted to every oriented marked record. The existing WC source-mass lower tails transfer with the displayed deterministic factor. They do not control all-support likelihood entropy or plane contact. The one-record plane-clock experiment and fresh source-averaged component deletion chain also keep distinct time parameters and kernels.

Part II fully reads the three CR/TR/TP main proofs and three reviews at 039ece100963c83ee62a17f93c3b258c1e325609. Root's own narrower scope—three main texts and full intake, without claiming to reread all three reviews—is accurate in the source ledger. CR has an unconditional covariance-adapted normalization, while TR retains its stated two-point power hypothesis and separation. Fixed-record transfer retains original inclusion coefficients and fixed strength. Neither posterior retention nor heat-bath contraction identifies raw polynomial degree. The nested-projection interface includes the missing retained polynomial-approximation term and its joint mask/spin L2 interpretation. The TP counterexample has a fifth-degree leaf target on a finite star, not the actual positive bulk Gaussian target.

The unit-2 intake is bounded to source equations (39)–(49), exact source lines 559–744 at the same 039ece... checkpoint. Its initial full-patch Gaussian-site cubic upper bound is distinct from a full erasure-mask cubic optimum. Its conditional restart uses actual finite site-field baselines, standardized covariance S>=eta_rel I and S_ij<=G_H(i,j), even when individual conditional variances are small. The relative fresh-mask linear error has no lower signal counterpart. It does not transport the original zero-field positive fourth tensor to arbitrary later signed-field conditional laws. The source record and new summaries retain each of these limitations.

Root's primary DSS reading is the reopened original theorem statement and permitted signed-pin interface, not a newly complete induction-proof audit. CG does not use that reopened primary reading as a new proof input. All unit sources retain equal status; exact hypotheses and calculations determine what is adopted.

## 7. Overview preservation and mechanical evidence

The frozen own baseline is the actual batch-22 publication a3514b234d3ada80f3469226d35216fef4c38659, tree 1e763cab8543c52336f938e16b725184bad1046f. The saved remote baseline list contains exactly 507 own paths. This reviewer recomputed every saved baseline file's Git blob using the correct blob header and compared it to that list: all matched.

Exactly five baseline paths differ in the current candidate:

    ENTRY.md
    README.md
    checks/README.md
    output/status.md
    work/source-audit.md

For each, removing the new batch-23 section and reversing the single historical heading change where applicable reconstructs the entire old file byte for byte. ENTRY's previous “Current continuation: batch 22” becomes the historical “Published continuation” heading; README's previous latest section becomes the retained batch-22 heading. These reversible heading changes are included in the preservation check. The remaining 502 baseline files are unchanged.

The batch-22 receipt records the same commit/tree, actual parent 039ece100963c83ee62a17f93c3b258c1e325609, sixteen published changed paths, full readback and 507 resulting own files. This is a past publication record. This report does not manufacture the next commit identity or count unpublished changes as successfully published.

The thirteen full-file hashes in section 1 were recomputed after the adopted source/range fixes. No unintended control characters were found in those files. These checks concern byte identity, scope and publication inputs, not numerical evidence for the critical Ising claims. No mathematical executable, critical simulation or old finite checker was run for this review.

The final batch source index and artifact report are assembled separately after this report. Links to them in the reviewed text describe the intended assembled publication. This review does not claim those later-generated records or a future remote readback had already run when the text was checked.

## 8. Batch boundary and original-goal verdict

The batch-24 relative leading-variance exploration, including complete-mask-relative-calibration.md, is excluded from this batch-23 review and publication boundary. Its presence in the shared workspace does not make it an adopted theorem or a proof dependency. The current many-observation claim remains a two-sided gain comparison and relative signal estimate. No later refinement is imported into its summary.

The new rare calibration gives a dN/N-integrable **relative observation error**, and the uniform-mask result gives a particular gain proportional to the existing B_N^2. Neither establishes that B_N remains positive at macroscopic scales. These estimates are not the signed drift condition GS12, do not establish its missing compensation sign, and do not supply the original fixed pure-power variance amplitude.

A positive gain of a complete nonlinear posterior also cannot be substituted into the upper bound proved only for this trial. Conversely, a generic upper bound on a gain cannot produce a positive lower bound for B_N. The report states these quantifier directions correctly. The normalized fourth tangent from batch 22 remains normalized by the possibly vanishing deficit and supplies no missing scalar amplitude.

The final root report and five new overview sections consistently leave the original positive non-Gaussian witness, fixed-power normalization, all-real-mesh full-field uniqueness/convergence and prescribed conformal/OS conjunction unresolved. Within the explicitly recorded source scopes and after the two adopted clarifications, the batch-23 report is faithful to its proved results and suitable for the separately authorized publication workflow.
