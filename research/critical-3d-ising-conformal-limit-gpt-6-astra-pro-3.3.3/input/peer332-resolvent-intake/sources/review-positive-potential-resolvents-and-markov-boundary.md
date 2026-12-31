# Complete nonauthor review: Positive-potential resolvents and the Markov locality boundary

Reviewer: capacity_boundary_research, Unit Ising 3.3.2. Review date: 2026-10-08 UTC. This is a mathematical and source-scope review of the exact frozen author object identified below. The CMG authors/contributors are batch71_recovery, root and markov_fractional_sources. I supplied none of their CMG mathematics before its author freeze. I separately coauthored PB work with root; that distinct manuscript and its review are not CMG inputs or a reason to count an author as this reviewer.

**Verdict on the frozen raw: all claimed mathematical results pass the review; mathematical corrections required: 0; source-wording corrections required before canonical publication: 1.** The one correction is the precisely identified version-history phrase in Section 8. It changes no theorem, equation, example, hypothesis or proof. There is no independent confirmation of the original non-Gaussian conformal-limit target here. This review is neither a formal proof-assistant certificate nor a second author-side vote.

## 1. Exact object and complete review scope

The actual immutable author raw is Git blob 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e in TheorySwampland/ising-model: 27153 UTF-8 bytes, 270 literal LF, zero CR, terminal LF, SHA-256 a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8. The full content was fetched by its actual blob identifier and independently hashed. I semantically read every line, in complete consecutive ranges 1–135 and 136–270, and reconstructed all 22 numbered displays and the intervening arguments. Their tag sequence is exactly CMG1 through CMG22, each once and in order.

The text records its author freeze at 19:08:29 UTC. Root reported its unique subsequent creation at 19:11:37, author readback at 19:11:44 and root actual fetch at 19:12:05. These are attributed earlier events, not timestamps of actions I performed. My complete raw reading preceded my own 19:18:16 checkpoint, and the whole raw identity, LF/CR checks and tag inventory were checked again at 19:21:50.

My adopted repository-source readings are the entire OP canonical, 313 LF, and entire NPM canonical, 275 LF. I also read the actual 18-LF original problem. Source hashes, the narrower NPM binding checks and selected primary-source passages are separated below. I did not inherit another agent's primary-source reading, treat an ancestor review as my own proof reconstruction, or perform a repository-wide priority search.

## 2. The one required source-wording correction

Author raw line 250 says that the accessed arXiv v3 of [EF] “omits that section.” The accessed v3 still contains Section 5.3, entitled Totally positive Ising models with no external field. Its lines 1396–1433 include the no-field exponential-family description and algorithm simplification, followed immediately by Section 6. What it omits from the older author-uploaded copy is the cycle-specific passage and Proposition 5.3, including the preceding general-negative sentence.

The exact required canonical replacement is therefore:

| Location | Frozen raw substring | Required canonical substring |
|---|---|---|
| Raw line 250, Section 8 | omits that section | omits that cycle-specific passage and proposition |

I directly read the older author-uploaded passage, its complete Proposition 5.3 proof and the following paragraph, rendered lines 2137–2202, and directly read the accessed v3's complete corresponding Section 5.3, lines 1396–1433 and the transition to Section 6. The author-upload page identifies Piotr Zwiernik's upload on 4 June 2019. The current arXiv metadata gives v1 on 1 May 2019, v2 on 25 February 2020, and v3 on 26 July 2020. I am identifying the actual accessed older upload by its URL and contents; I did not perform a byte-for-byte equality check between that upload and an arXiv v1 PDF.

This is a source-description correction, not a mathematical repair. CMG expressly does not use the older general-negative sentence as a theorem; its mixed-field counterexample is established by its own integer sums and rational inverse. The old cycle proof is not an input to the new finite criterion. Root accepted this exact correction during this review. Any canonical mapping must record it as a source correction in addition to any author/history/navigation changes. A mapping containing it must not be described as history-only. No corrected canonical or final three-part binding is claimed at this review freeze.

## 3. Display-by-display outcome

| Display | Independently checked content | Outcome |
|---|---|---|
| CMG1 | Finite SPD precision, analytic coordinate-diagonal inverse and real source | Pass |
| CMG2 | First and second derivatives with no source-sign assumption | Pass |
| CMG3 | Chain rule on the positive diagonal ray and monotonicity of each squared potential | Pass |
| CMG4 | Large-parameter inverse expansion and nonnegative source limit | Pass |
| CMG5 | Strictly positive-source asymptotics and SPD Z-matrix necessity | Pass |
| CMG6 | Positive diagonal transform, generator, killing vector and probability initial law | Pass |
| CMG7 | Absorption-density Laplace formula, including zero killing coordinates | Pass |
| CMG8 | Reversible conductance/killing Dirichlet form | Pass |
| CMG9 | Constant-plus-resolvent mixture and exact complete-vector zero atom | Pass |
| CMG10 | Genuine site covariance, effective source and regression residual mass | Pass |
| CMG11 | Exact linear site-noise residual identity and CM criterion | Pass |
| CMG12 | Four-site Ising path covariance and site precision | Pass by proof and exact enumeration |
| CMG13 | Positive disjoint block covariance, inverse and positive off-diagonal precision | Pass by exact matrix arithmetic |
| CMG14 | Mixed-field K2,2 integer weights and two-spin marginal sum | Pass by exhaustive exact sums |
| CMG15 | Two conditional spin means | Pass in all four conditioning states |
| CMG16 | Centered covariance, rational precision and sign failure | Pass by exact inversion |
| CMG17 | Fixed-test finite differences of an actual limiting occupation law | Pass in OP/NPM's stated scope |
| CMG18 | Stable Green kernel and the original exponent-interval correspondence | Pass |
| CMG19 | Single normalized endpoint-weighted path law and positive occupation measure | Pass |
| CMG20 | Compatible bounded-profile Laplace representation and joint CM | Pass |
| CMG21 | Stable nonlocal Dirichlet form and separated-support obstruction to locality | Pass |
| CMG22 | Positive massive-resolvent integral and two-point reflection positivity | Pass in the stated two-point scope |

The table does not replace the proof review. The detailed checks below cover the unnumbered necessity argument, examples, continuity statements, source calibrations and application limits.

## 4. Finite criterion and the positive initial potential

For every closed-orthant d, A+diag(d) remains SPD. Thus its inverse exists and is analytic in a neighborhood of that point. Differentiating the inverse gives d_i R=-R e_i e_i^T R. This produces both formulas in CMG2, including the diagonal identity partial_i^2 F=2 h_i^2 R_ii>=0. The proof does not assume that u, G or h(d) have a sign at this stage.

Under condition (i), the derivative of g_i(t)=h_i(t)^2 is the negative sum of all partial_i partial_j F at d=t1. The diagonal term is nonnegative by positive definiteness; the remaining terms are nonnegative by the exact hypothesis. Hence g_i is nonincreasing and nonnegative. If h_i reached zero at a finite t_0, g_i would vanish on the whole later ray. The adjugate numerator is a polynomial, so vanishing on that interval makes it identically zero. Since det(A+tI)>0 throughout the ray, this contradicts h_i(0)>0. Continuity and the initial positive sign therefore give h_i(t)>0 for every finite t, without assuming u_i>0.

Consequently the mixed derivative sign really does recover every off-diagonal entry of (A+tI)^{-1} as nonnegative. Multiplying the off-diagonal expansion by t^2 gives -A_ij>=0. Separately, t h_i(t) tends to u_i and is nonnegative, allowing u_i=0. The proof uses the same finite fixed matrix throughout; no asymptotic statement about a critical covariance or moving dimension is substituted.

The converse uses precisely the additionally retained h=Gu>0 assumption in Section 2. In the strict u>0 version, the expansion of partial_i partial_j F has leading term -2 u_i u_j A_ij t^{-4}, so nonnegative large-t derivatives force the required sign even without assuming Gu>0 first. For an SPD Z-matrix, choosing s>=lambda_max(A) makes B=sI-A entrywise nonnegative and 0<=rho(B)=s-lambda_min(A)<s. The convergent Neumann series proves inverse entrywise nonnegativity. Its positive diagonal then gives Gu>0 for u>0. The manuscript's two versions and their hypotheses are consistent.

The unobserved-block example is a valid warning about dropping strict positivity of the initial potential. Its F sees only the first one-dimensional block, leaving the other SPD block unconstrained. It is not offered as an example with strictly positive entrywise G, and it does not contradict the positive-initial-potential criterion. This establishes the necessity of retaining an observability-type hypothesis for the claimed general implication; it does not assert that Gu>0 is the only possible replacement hypothesis.

## 5. Killed chain, zero coordinates and Green densities

With h=Gu>0 and H=diag(h), B=H^{-1}AH satisfies B1=H^{-1}u=k>=0, and Q=-B has nonnegative off-diagonal entries and row sums -k. The normalization F_0=u^T h is strictly positive because u is nonzero: u=0 would give h=0. The entries pi_i=u_i h_i/F_0 are therefore nonnegative and sum to one, even when some are zero.

Similarity to -A gives strict decay of the finite semigroup exp(tQ). Since Q is a finite sub-Markov generator with finite rates, its survival probability tends to zero from every starting state, with an exponential bound. There is no explosion and no atom at instantaneous absorption. This handles zero killing rates by eventual absorption, rather than silently imposing a strictly positive rate at every coordinate. No row-sum condition on -A itself is assumed.

The absorption-density integral is int_0^infinity pi^T exp[-t(B+D)] k dt. The spectrum and nonnegative killing/potential make it convergent. Since H commutes with D, (B+D)^{-1}=H^{-1}(A+D)^{-1}H; pi^T H^{-1}=u^T/F_0 and Hk=u then give CMG7 exactly. The exponential lifetime tail supplies all finite occupation moments, so the finite-dimensional derivatives are justified also at the boundary. Zero coordinates of u cause no division by u anywhere.

The unnumbered two-state example has Q=((-2,1/2),(2,-2)), k=(3/2,0), pi=(1,0), as claimed. An independent rational check with D=diag(0,2) gives both the killed-chain transform and F(D)/F_0 equal to 6/7. The separate example A=((1,-2),(-2,5)) has positive determinant one and A1=(-1,3), so it correctly distinguishes a positive diagonal transform from using -A directly as a sub-Markov generator.

For CMG8, m_i=h_i^2 gives m_i B_ij=h_i A_ij h_j, which is symmetric. Expanding the conductance form and using Ah=u yields exactly f^T H A H f, including its killing term. Thus the stated conductances, killing measure, reversible form and occupation Green matrix B^{-1}=H^{-1}GH are correctly normalized. Dividing its ij entry by m_j gives the Green density G_ij/(h_i h_j), not G_ij alone. Neither the transform nor these formulas impose geometric locality on the conductances.

The complete occupation vector has total mass zeta>0 almost surely, while any proper observed subset may be missed. In CMG9 the constant term therefore contributes exactly the mass c_0/(c_0+F_0) at the complete-vector origin; no further origin atom comes from this finite transient chain. The large-t limit of F(t1) is zero and gives the same mass. This does not eliminate zero mass for a separately restricted continuum plane measure.

## 6. Actual site-Schur noise and positive block compression

The covariance block in Section 3 is a genuine coordinate restriction of a finite centered random vector. Its regression residual is nonnegative because the covariance matrix of (X,sigma_S) is positive semidefinite and K is SPD: V-c^T K^{-1}c>=0. With c>0, u=K^{-1}c is nonzero and Ku=c>0, so the positive-initial-potential criterion applies even if the effective source is initially signed. The assumption is not replaced by an assertion that all regression coefficients for arbitrary Ising laws are nonnegative.

For Y=D^{1/2}sigma_S+N with independent standard Gaussian N, Cov(Y)=I+D^{1/2}KD^{1/2}. Linear regression therefore gives the residual in CMG11. The push-through identity converts the expression with D^{1/2} into D(I+KD)^{-1}; this remains valid with zero diagonal entries of D and does not involve D^{-1}. The identity K-KD(I+KD)^{-1}K=(K^{-1}+D)^{-1} then gives the stated p_0 plus quadratic resolvent. This calculation concerns optimal linear prediction, not the full nonlinear conditional variance.

The CM equivalence follows because Ku=c>0 is exactly the finite theorem's initial-potential condition, and adding a nonnegative constant changes no positive-order derivative. The occupation-law mixture has total mass one, constant mass p_0, and nonconstant mass u^T K u/V=1-p_0. The manuscript correctly credits OP's existing linear Gaussian-channel identity while supplying a criterion for this genuine finite site representation. It does not identify that Markov-chain occupation with the original current cluster, or identify the linear residual with free deletion.

As an independent exact zero-D check, take the four-site path from Section 4, the target X=sum_{i=1}^4 sigma_i, and the actual sites S={1,4}. Then K=((1,1/8),(1/8,1)), c=(15/8,15/8), u=(5/3,5/3), V=33/4 and p_0=8/33. At D=diag(0,2), the direct noisy-site formula and the p_0-plus-resolvent formula both give 63/88. This is a diagnostic of the stated finite identity, not an extra scaling-limit assertion.

For CMG12–CMG13 I exhaustively summed the 16 zero-field path configurations with integer weights product_{i=1}^3(2+sigma_i sigma_{i+1}). Their partition sum is 128. The covariance is 2^{-|i-j|}, and exact Gauss–Jordan inversion gives the stated tridiagonal site precision. The block observation map with rows (1,0,0,0), (0,0,0,1), (0,1,1,0) has positive coefficients and disjoint supports. Direct multiplication TGT^T gives precisely the displayed block covariance, determinant 63/32 and inverse.

The off-diagonal block cofactor is 3/16 and the corresponding precision entry is 2/21>0. The target sum has block coefficient u=(1,1,1), V=33/4 and zero regression residual p_0. The positive-source version of the criterion therefore disproves CM for this block-diagonal noise pencil. A separate exact finite witness at d=(1,1,1) is R_12=-4/885, h=(33/59,33/59,54/59), and partial_1 partial_2 F=-2904/1026895<0. No floating-point sign is needed.

This failure is a statement about block observations. The original site's SPD Z precision passes the site criterion. The manuscript keeps that distinction explicit: a positive block Gram compression is not an actual coordinate multiplication potential. The example neither refutes a site statement already proved for the same graph nor supplies a negative limiting finite difference for fixed physical critical profiles.

## 7. Ferromagnetic mixed-field diagnostic

I independently reconstructed Section 5 directly from its 16 spin weights, without using an author checker or inferring the sign from a literature statement. Since exp(J s) is proportional to 2+s for s in {-1,1} when tanh J=1/2, the six integer factors in CMG14 are exactly the four attractive edges and the fields (J,-J,0,0), up to a common positive normalization. All configurations have positive weight.

Summing the first two spins at fixed y=sigma_3,z=sigma_4 gives the factors 16+4yz+4(y+z) and 16+4yz-4(y+z). Their product is 240+96yz. Thus each equal-sign (y,z) state has weight 336, each opposite-sign state has weight 144, and the full partition sum is 960. I checked both conditional-mean polynomials in CMG15 in all four states.

The resulting means are (3/10,-3/10,0,0). The uncentered 12 moment is 1/4, the four edge moments are 1/2, and the 34 moment is 2/5. Subtracting the mean outer product produces every entry of CMG16. Its exact determinant is 513/2000, and exact inversion reproduces the displayed precision, including (C^{-1})_{12}=16/285>0 and (C^{-1})_{34}=0. Full support also independently implies strict positive definiteness of this covariance.

The accompanying residual explanation is consistent with the direct inverse. Given (y,z), spins 1 and 2 are conditionally independent. Their conditional means have opposite coefficients of yz. Because y,z have zero means and global sign symmetry in their marginal, yz-2/5 is orthogonal to 1,y,z. The nonlinear residual covariance is consequently -Var(yz)/49=-3/175. A linear partial covariance need not equal the expectation of a conditional covariance when those conditional means are nonlinear.

The MTP2 hypothesis is correctly verified from the attractive interaction parameters, regardless of the signs of the external fields. I directly checked [EF] Proposition 3.6, its proof, and the displayed Ising parametrization. Gaussian MTP2 is instead equivalent to a precision matrix with nonpositive off-diagonal entries, as explicitly stated in the accessed [TP] Gaussian subsection. The covariance of an arbitrary MTP2 Ising distribution need not satisfy that Gaussian criterion; this fixture provides the required independent proof.

The scope is appropriately narrow. The fixture has mixed nonzero fields, and the zero-field path fixture concerns block compression. Neither is a zero-field critical nearest-neighbor lattice counterexample. No unsuccessful finite zero-field search is used to claim a theorem, a counterexample, or the current status of a general finite-graph question.

## 8. What OP and NPM transfer, and what they do not

The relevant old-source attribution is accurate. OP's genuine site channel uses a noncommuting profile pencil K^{1/2}D_r K^{1/2}; its construction does not require an inverse of K. Its Section 8 defines an actual whole-space random measure before taking the scale limit. Tightness is unconditional in its stated SQ setting, while identification of the limiting joint Laplace functional uses the hypothetical defect-zero branch.

NPM separately normalizes the plane by lambda_(G,R), of order lambda_R/R. Its physical plane profile therefore corresponds to a diagonal multiplier of order R in bulk coordinates, so the plane is not automatically covered by OP's uniform fixed-height bulk statement. NPM's own operator cutoff and fixed-profile calibration support its bounded continuous plane-test conclusions. I checked the full source rather than treating its review's verdict as a theorem premise.

For a finite positive measure, the product identity CMG17 is obtained by expanding the finite product. Every summand is bounded, and no moment assumption is needed. For a fixed finite family of bounded nonnegative continuous g_j, the subset sums remain admissible fixed tests. OP24–OP25 and NPM12–NPM14 can thus identify each term along the same actual random-measure subsequence, on their stated defect-zero branch. Taking a finite sum is legitimate and avoids differentiating prelimit moments.

The manuscript does not try to couple independently chosen spectral exponential laws for different profiles. Joint consistency is inherited from the actual limiting measure. It does not promote scalar prelimit spectral comparison into an exact finite-R joint occupation identity, assume the operator pencils commute, or claim convergence for a moving microscopic block basis. NPM's prelimit mixed moment passage stops at the stated cubic layer; CMG17 does not need a stronger prelimit moment theorem.

The proposed obstruction is correctly conditional: a genuinely negative limiting finite difference for admissible fixed physical tests would contradict the positive measure representation on that branch. No such critical violation is supplied. To apply the finite precision criterion to a field one would additionally have to identify a physical covariance operator or form, its domain, compatible source pairings and multiplication potentials, with an appropriate positive cross-potential or a proved infinite-dimensional replacement. None of these requirements is paid merely by a finite block example.

The singular point-field warning and the distinction among coordinate restriction, positive block compression and a noncommuting pencil are necessary and properly retained. The manuscript does not eliminate a possible zero plane-mass outcome, infer a killed deleted domain, or transfer complete-component capacity to a native prediction lower bound.

## 9. Fractional occupation representation

The fractional comparison uses 0<alpha<min(2,d). The symmetric alpha-stable generator has Fourier symbol -|xi|^alpha, so its positive precision is A=(-Delta)^{alpha/2}. Transience for d>alpha gives the positive Riesz Green kernel of CMG18. With s=alpha/2, [FGF]'s covariance kernel exponent 2s-d is alpha-d. The original problem actually asks for Delta in (1/2,1); in d=3 the relation alpha=3-2Delta therefore covers precisely (1,2), within the comparison's range.

For u(x)=exp(-|x|^2), the quadratic form F_0 is strictly positive and finite: at low frequency the integrability criterion is d>alpha, and at high frequency the Fourier transform is rapidly decreasing. The manuscript deliberately defines F(V) by the time integral of the semigroup, rather than asserting a bounded L2 inverse of the massless operator at zero energy.

For bounded nonnegative Borel V, the bounded-potential Feynman–Kac formula is applicable to the stable process. Its signs agree with exp[-t(A+V)] and exp[-int V(X_s)ds]. Since u and the integrand are nonnegative, the endpoint-weighted measure CMG19 has total mass F_0/F_0 by Tonelli. Domination by V=0 also gives F(V)<=F_0. The duration is a finite t in (0,infinity) under this probability measure, not an atom at t=infinity.

Each path's occupation ell has finite positive total mass t. This yields one genuine random finite measure, shared across every test family, and CMG20 follows from the same Feynman–Kac identity. Interior derivatives of any fixed finite order are dominated because powers of each ell(g_j) are multiplied by exp[-z_j ell(g_j)] with z_j>0; zero-valued observations are harmless. Boundary moments may diverge and are expressly not claimed finite.

A fixed bounded nonnegative spatial weight a can be absorbed into the potentials a g_j. This preserves the comparison representation but does not identify its normalization, law or full theorem package with NPM. In particular the comparison does not equate an endpoint-weighted stable path law with the original Ising common-source current law.

## 10. Nonlocality and two-point reflection positivity

I directly checked the fractional Dirichlet form in [FK]'s Section 4.1 and the stable specialization. For nonzero nonnegative smooth f,g with separated compact supports, the cross-form in CMG21 is the strictly negative integral stated after the display. Its kernel is positive, the supports are separated and bounded, and the cross integral is finite. A local Dirichlet form would vanish on such disjoint supported functions. Hence the comparison form fails locality, not merely strong locality.

This conclusion agrees with the selected [FGF] passages: the noninteger fractional precision is nonlocal, and its conditional Gaussian decomposition is conditioned on the whole exterior. The survey's Section 5 specifically distinguishes the stronger boundary-neighborhood measurability available for positive integer s. Here s=alpha/2 lies strictly between zero and one, so there is no integer-locality ambiguity. An occupation Green representation for a Markov jump process does not supply a local spatial boundary-screen theorem for a Gaussian field.

CMG22 is the direct substitution lambda=q r in the displayed convergent integral, with 0<beta<1. The mass density is positive. For each lambda>0, the reflected-time form of the massive Euclidean Green multiplier is the nonnegative spatial-frequency integral of the square displayed in the manuscript. Positive integration over lambda retains this sign.

The relevant integral is well defined on the stated Schwartz test class. The Fourier multiplier |xi|^{-alpha} is locally integrable at zero because d>alpha, and rapidly decreasing Fourier tests control large frequency. Equivalently, the positive massive covariance forms integrated with the CMG22 weight are bounded by the corresponding fractional covariance form; reflection does not change that bound. This verifies the interchange and limiting interpretation needed for the stated two-point form.

The accepted conclusion is two-point OS reflection positivity of the comparison covariance. The manuscript does not upgrade this calculation to a proof of the original full OS package, non-Gaussianity, pure-power normalization, all-real-mesh convergence, all Schwartz moments, or conformal covariance. The fractional family is a counterexample to an inference from occupation CM to locality, within the stated parameter range, and is not a proposed solution of the original target.

## 11. Independent exact execution and its limits

An independent checker was written and executed in memory at 2026-10-08 19:19:33 UTC; the start and finish clock readings both gave that second. It uses BigInt rational arithmetic, exhaustive 16-state spin sums, covariance centering, exact determinants and exact Gauss–Jordan inversion. It performs no random simulation, asymptotic fitting or floating-point sign test. The author did not supply this checker.

| Independently executed item | Exact result |
|---|---|
| Zero-field path4 partition and site covariance inverse | Partition 128; full displayed covariance and precision matched; determinant 27/64 |
| Positive disjoint block covariance inverse | All entries matched; determinant 63/32; cofactor 3/16; precision entry 2/21 |
| Block resolvent at t=1 | Mixed derivative -2904/1026895 |
| Mixed-field K2,2 enumeration | Partition 960; all four conditional states and all centered covariance entries matched |
| Mixed-field precision | All entries matched; determinant 513/2000; precision entry 16/285 |
| Nonlinear residual covariance | -3/175 |
| Actual site-Schur with D=diag(0,2) | Direct and resolvent residuals both 63/88 |
| Zero-killing-coordinate chain | Transform and normalized resolvent both 6/7 |

The exact executed checker is 6819 UTF-8 bytes /61 LF, SHA-256 13cc0a3aa85a8ef6879c4717ba944a48fd83dfb94f171e591f3209e51f073676; its computed, uncreated Git blob identifier is c2c8abca2139140a453848f6044bc38bc6955524. The exact output, including the real execution clock readings, is 4673 bytes /286 LF, SHA-256 3dcaf3ca4e5af848e325a65ab7f1d939a9ccf1c209665e6cfd5c615379a7293e; its computed, uncreated identifier is 326355aa06003e221956a23253481c6321b751c2. Both exact strings are included in the proposed preservation bundle rather than represented as independently saved objects.

The checker's labels CMG8 Q and CMG8 zero-u killed chain refer to the unnumbered zero-u example just before the CMG8 form; their actual coverage is the Section 2 chain formulas. The CMG8 Dirichlet form itself was checked algebraically in Section 5 of this review. This label convention does not assert a separate automatic proof of that form.

These finite checks support the displayed arithmetic and an actual mixed derivative sign. They do not test a critical scaling limit, establish a source-operator identification, or resolve a general zero-field inverse-covariance statement. The remaining mathematical checks in this review are explicit analytic reconstructions, not simulations reported as proofs.

## 12. Exact repository-source and primary-reading ledger

P332 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The following are actual complete blob contents retrieved from TheorySwampland/ising-model. All full-string identities, literal LF counts, zero CR and terminal LF were checked. Full-body retrieval and hashing are distinguished from semantic reading.

| Source / path | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---|---|
| Reviewed CMG author raw; proposed P332 work/positive-potential-resolvents-and-markov-boundary.md | 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e | 27153 /270 | a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8 |
| OP, P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 /313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| NPM canonical, P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 /275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| NPM author raw | 8f47cef38cd8040a9eef4babc174332741aa3171 | 30112 /275 | e01108cc255dc23b3bb9f9299c4aa7e2fc406860b10a5e01e0fee39971538f63 |
| NPM original complete review prefix | c9ccc169ec89a62ef6e030ae8cb9630cc8ffb10b | 37441 /152 | c55b5592b37a4969de6d0c14f8743cd3fe670875670c55db50ad97aace7149bc |
| NPM combined review with signed binding appendix | 3e6cc0067204856283be5e39b8b79bd2dcb78910 | 44323 /183 | e9b4f2d70a69536e5e51e732b2cb70c19e529fbbf929708387e1a4ef0d749fec |
| Original problem, P332 input/problem.md | f6353098d2c237c8bab5945f08eb0496ab962083 | 2616 /18 | 21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816 |

OP was freshly read completely in consecutive ranges 1–110, 111–220 and 221–313. NPM canonical was freshly read completely in ranges 1–100, 101–200 and 201–275; the final range was read at the 19:18:16 checkpoint. Their exact adopted claims are the genuine site-noise identities, whole-space/plane calibration and actual limiting measure architecture described above. I did not fetch or read the OP independent review in this CMG task, and I did not re-audit OP/NPM's VW/OE/RC/VPR/MP ancestry here.

A complete recursive tree query at checkpoint 60be50e24f1e89a5ff4b94bcda71bd9b5473e02c returned 5023 entries with truncated=false. It maps the two OP/NPM canonical paths above to those exact blobs. This is a scoped path-binding check at that queried checkpoint, not a semantic read of all 5023 files and not a statement about a later main. CMG's own proposed path has not been verified as published by this review.

The actual NPM raw and canonical differ at exactly lines 3 and 275. I read both actual old/new paragraphs and checked the complete equality of all remaining text; the added text concerns author/review history and preservation. The actual combined review starts with the entire actual 37441-byte raw review prefix byte for byte. I read its complete signed binding appendix. The 152-LF original review prefix was fetched and hashed for this binding check, but was not freshly semantically read as a complete mathematical review in this CMG assignment. The whole NPM canonical proof, rather than an inherited reviewer verdict, is the adopted source here.

The actual original problem was read in full. It fixes the zero-field critical nearest-neighbor three-dimensional model and asks for pure-power, all-real-mesh convergence, complete Schwartz moment convergence, OS positivity, non-Gaussianity, off-diagonal regularity and full conformal covariance, with Delta in (1/2,1). The finite and fractional results above do not meet those original endpoints.

The primary readings below are selected passages actually opened in this task. I did not read any entire primary paper. Unversioned arXiv PDF URLs succeeded; their displayed first-page headers independently identify TP v2, EF v3 and FGF v2. Earlier version-specific PDF/HTML attempts returned DisabledError and supplied no mathematical reading credit. Rendered line numbers identify tool passages, not independently hashed PDF byte ranges.

| Primary source | Actual selected reading and use |
|---|---|
| [TP: Total positivity in Markov structures](https://arxiv.org/pdf/1510.01290), accessed v2 | MTP2 definition, rendered lines 126–142; Gaussian subsection, lines 296–308; first-page version/authors. Definition and inverse-M Gaussian criterion only. |
| [EF: Total positivity in exponential families with application to binary variables](https://arxiv.org/pdf/1905.00516), accessed v3 | Ising setup and complete Proposition 3.6 proof, lines 237–279; complete no-field subsection, lines 1396–1433 and its Section 6 transition; first-page version. |
| [EF older author upload](https://www.researchgate.net/publication/332832393_Total_positivity_in_structured_binary_distributions) | Upload attribution/date, lines 42–54; historical negative sentence, complete cycle Proposition 5.3/proof and following paragraph, lines 2137–2202. No deleted sentence is a proof input. |
| [EF arXiv version history](https://arxiv.org/abs/1905.00516) | Title, version and submission history, lines 8–32. A metadata check, not a second reading of its paper. |
| [S: Sokal 1982, Section 5, p.374](https://www.numdam.org/article/AIHPA_1982__37_4_317_0.pdf) | The inverse-two-point-matrix and Euclidean OS spectral discussion, principally lines 1468–1481, with adjacent context. Historical attribution only; no present-day open-problem conclusion. |
| [FGF: Fractional Gaussian fields: a survey](https://arxiv.org/pdf/1407.5598), accessed v2 | Section 1.3, lines 327–354; Theorem 3.3(i) and its 0<s<d/2 proof branch, lines 1408–1429 and 1512–1564; Section 4.2 with footnote 6, lines 1819–1872; selected Section 5 exterior/locality discussion through lines 2085–2288; first-page definition/version. |
| [FK: Stability of Dirichlet heat kernel estimates for non-local operators under Feynman–Kac perturbation](https://rsong.web.illinois.edu/pages/phkds.pdf) | Opening Hunt/Feynman–Kac definition, lines 14–28; setup lines 262–288; bounded-potential clause of Proposition 4.1, lines 2638–2641; complete Section 4.1 form, lines 2919–2984, and stable-process specialization, lines 2985–2997. |

For FGF I did not freshly read Proposition 2.2 or the whole Section 5; the listed statement/proof branch, footnote and selected exterior discussion are the actual scope. For FK I did not audit its full heat-kernel stability theorem. I did not newly open the additional 2010 JEMS stable-generator paper credited to markov_fractional_sources; the stable generator was checked against the accessed FK specialization. Those authors' wider reading claims remain their claims, not my personal source ledger.

The Sokal historical statement is supported by the actually read passage. The older EF upload's general-negative sentence supplies no displayed fixture at that passage, and the manuscript's independent mixed-field arithmetic is the relevant proof. Apart from the single Section 8 wording correction, the mathematical uses and precise OP/NPM distinctions agree with the adopted sources. No source's unit label, publication order or review status substitutes for its hypotheses and proof.

## 13. Freeze, publication boundary and remaining work

The exact reviewed raw is unchanged. The outcome is 0 required mathematical corrections and 1 required source-wording correction, as specified in Section 2. A later canonical should preserve all 22 displays and all mathematics, record any history/navigation changes separately, and explicitly record the line-250 source correction. Before any final binding verdict, the complete actual canonical and exact map must be fetched and checked against this raw; that future act has not occurred at this review freeze.

This review does not authorize or perform an object, path, tree, commit, ref or Forum write. The review, exact checker and actual output are frozen in memory only at 2026-10-08 19:27:37 UTC. Their computed identifiers are reported separately and are not called actual saved blobs. Any immutable preservation and any repository publication are distinct later acts.

The original critical three-dimensional non-Gaussian conformal-limit problem remains unsolved. CMG supplies a valid finite criterion, two exact finite diagnostic boundaries, and a compatible nonlocal fractional comparison. It supplies neither an admissible critical finite-difference violation nor the missing continuum identification or screening estimate. The scope of this complete nonauthor review ends with those claims and the one explicit source correction.

## FINAL BINDING APPENDIX — complete review preserved; three explicit canonical changes

Binding reviewer: capacity_boundary_research, Unit Ising 3.3.2. **Final binding verdict: PASS for the exact actual canonical and map below.** I am the same sole complete nonauthor CMG reviewer who wrote the preceding 217-LF review. This appendix is the completion of its requested canonical check, not a second mathematical review or an additional vote. CMG's authors remain batch71_recovery, root and markov_fractional_sources. My distinct PB authorship does not make me a CMG author.

The actual canonical implements exactly the one source-wording correction required in Section 2 of my original review. Required mathematical corrections remain 0; required source-wording corrections were 1, and that one correction is now implemented in this exact canonical. There is no outstanding correction from this review for these actual bodies. The original author raw and original review prefix remain preserved unchanged.

### Actual objects and my fresh reading

I newly fetched the following four complete actual immutable bodies from TheorySwampland/ising-model. Their independently recomputed UTF-8 lengths, literal LF counts, SHA-256 and Git blob identities match the table. Each has zero CR and a terminal LF. These fresh fetches completed at 2026-10-08 19:31:39 UTC.

| Actual object | Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---|---|
| Frozen CMG author raw | 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e | 27153 /270 | a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8 |
| Complete original nonauthor review prefix | 4d42127eaff850d5923a94bdd09a4ac3004935f7 | 36764 /217 | 635a329ab82f1b393a294324c3a63f215e93b1269b99882715ee02723c5e1859 |
| CMG canonical | f76aaa45a78d21e7945bff08bfd359a4f76eae20 | 28241 /270 | 89833a76cf0624811b21baf93df3865e49f9baee3410797d3724f652fc1a596d |
| Exact reversible canonical map | 096c45511305e30e45db646877ff6b29be8d44e3 | 11707 /135 | a2713444ebc7e340d9d4364f244f888c920e74c61fa3c8335d8c702f4c246123 |

I read the entire actual 135-LF map and all three complete changed canonical paragraphs, including their old and new text. The unchanged author mathematics retains my complete earlier 270-LF reconstruction, and complete string comparison confirms that it is precisely the same text. I did not claim a fresh second sequential mathematical review of those unchanged paragraphs, or a new reading of every antecedent or primary paper. The freshly fetched actual review prefix is byte-identical both to my entire frozen review and to review.text in my earlier actually fetched evidence bundle.

### Exact reversible mapping and change classification

At 2026-10-08 19:32:25 UTC, independent full-string replay verified that applying the three recorded replacements to the complete actual author raw reproduces the complete actual canonical exactly. Applying the three inverse replacements in reverse order reproduces the complete actual raw exactly. Every old/new map string occurs once in its respective complete body and equals the entire stated raw/canonical line.

The actual changed raw lines are exactly 3, 250 and 270. The raw and canonical each contain 22 complete displayed blocks; all whole blocks are byte-identical, and tags CMG1 through CMG22 each occur once in the same order. Every line outside those three is identical. The following classification is part of this binding verdict:

| Raw line | Exact type and verified content |
|---|---|
| 3 | The entire original authorship paragraph is retained as a prefix. Its appended history/navigation text links the complete review, accurately records 0 mathematical/normalization/scope corrections and 1 source-wording correction, and distinguishes the author freeze from later review and preservation. |
| 250 | The sole source-wording replacement is omits that section → omits that cycle-specific passage and proposition. No other character in this line changes. It implements exactly the correction approved in the original review, and changes no mathematical premise or proof. |
| 270 | The entire original author-freeze paragraph is retained as a prefix. The appended history records the actual raw and separately preserved complete raw-review prefix, their attributed readback times and the distinction between object preservation, canonical binding and later repository publication. |

The map explicitly records required_mathematical_corrections=0, required_source_provenance_corrections=1 and the one raw-line-250 correction. Its scope describes two author-freeze history/navigation appends plus that source correction. This is not a history-only mapping. There is no literal history_only Boolean field in this map; I do not invent one or misstate the map as containing only two history changes.

The source correction is accurately limited. The previously checked accessed EF arXiv v3 retains its no-external-field Section 5.3, while omitting the older cycle-specific passage and proposition. The frozen CMG proof already derived its mixed-field diagnostic from its own exact spin sums and inverse; no deleted older sentence becomes a premise. This canonical change therefore corrects a version-description phrase without repairing, extending or replacing a mathematical argument.

### Preservation chronology and unchanged reviewer status

The complete review and evidence bundle was frozen in memory at 2026-10-08 19:27:37 UTC. I personally performed its unique authorized create attempt at 19:29:07 and completed the actual full readback and identity checks at 19:29:17. Its actual blob is 31bbbe61eb5182f00019671549a477b92e7c000a, 56181 B /145 LF, SHA-256 8ee1fc3533756b79811548b1d683d0c742c09051821bf37d4e0a7386caf82821. That one-object write authority ended after preservation.

Root subsequently reported exact extraction and separate preservation of the unchanged review prefix at actual blob 4d42127eaff850d5923a94bdd09a4ac3004935f7, with its full readback completed at 19:31:05. Root reported actual canonical/map readback at 19:31:07. The map supplies the earlier author-raw creation/readback history. Those root/author actions are attributed history, not actions I claim to have performed. My four fresh actual fetches at 19:31:39 and full reversible checks at 19:32:25 independently establish the current bodies and their relation. The map's approximate source-correction message time is not promoted into an independently captured exact timestamp.

The original 217-LF review prefix is retained byte for byte, including its original memory-only freeze and then-pending canonical wording. Those statements describe the earlier review freeze. This signed appendix records the later preservation and the now-completed check of the exact corrected canonical. It neither rewrites the earlier review nor supplies new author mathematics after a freeze.

Root's reading of the complete raw and review remains an author-side check; this appendix does not turn it into an independent review. My original analytical reconstruction and exact finite checker remain the sole complete nonauthor CMG review. No additional numerical execution or new primary-source audit was performed for this binding.

### Accepted scope and publication boundary

The accepted mathematical scope is unchanged: the finite positive-initial-potential CM criterion with its killed-chain representation, the genuine site-Schur application, exact finite block/mixed-field diagnostics, fixed-test occupation finite differences within the adopted OP/NPM hypotheses, and the nonlocal fractional comparison with its stated two-point OS check. No critical Ising covariance operator, fixed-profile critical CM violation, native capacity lower bound, local screening theorem, positive Binder amplitude or original non-Gaussian conformal limit is established.

This appendix verifies four actual immutable bodies and their exact relationship. It does not verify a repository path in a tree, a commit/ref, current main, or a research publication. The map's proposed work/review paths and its publication-boundary statements are not path-binding evidence. No new object, path, tree, commit, ref or Forum write was performed under this final-binding assignment.

Appendix and combined-prefix freeze: 2026-10-08 19:33:28 UTC. The complete actual 36764-byte /217-LF original review prefix plus this appendix is frozen in memory only at this time. Its computed identity is reported separately and is not called an actual saved combined-review blob. Any later preservation or publication requires its own actual act. The original non-Gaussian conformal-limit problem remains open.
