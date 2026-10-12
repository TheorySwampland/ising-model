# FEP complete formula, proof-block and request coverage

Reviewer /root/selected_spin_route. Target: the immutable 337-LF FEP-v1 main with SHA256 add5266a5bb951cd8170ee34be85e5504f5098fd18763463101ec9d6e9fb0795. This is an independently authored analytic coverage record, not a program-generated proof checklist. No formula was omitted, and no author's self-check is counted as my analysis. The main review contains the connected proofs and scope assessment.

## A. Every numbered formula

Each row records the actual analytic reason for accepting the corresponding printed statement. “Accept” always means within the finite/source/critical and selection restrictions printed in the main.

| Formula | Main LF | Independent check and result |
|---|---:|---|
| FEP1 | 11–18 | Accept. The source is nonzero and nonnegative, so V is positive. Two independent replicas give E H=1 and E H²=2−δ; their covariance vanishes. Wick and Jensen put δ in [0,1]. μ is the physical law, not q's law. |
| FEP2 | 20–27 | Accept. Conditional physical-spin eligibility requires simultaneous agreement in both replicas; independent base coins use 1−exp(−4J). The old current augmentation uses 1−exp(−2J). The main keeps those probabilities and kernels separate. |
| FEP3 | 29–39 | Accept. The complete base-FK component masses, including isolates, give the old conditional expectation of H. Both larger fields contain Q and are not otherwise nested. Conditional towers give the displayed common density and physical density; m is not a retained scalar mass. |
| FEP4 | 41–50 | Accept. These are hidden-output marginals of the old sourced-plus-vacuum experiment with both full ordered priors. The second prior and ordinary future integrate to one only without a selector. The full integer-current law receives no new RN claim; both actual residual sectors are retained. |
| FEP5 | 52–60 | Accept. Expand H^k using physical replica independence, apply the nonnegative-source Wick domination and the two Gaussian-square moment convolution, then use conditional Jensen. This yields k!, the needed third moments ≤6 and the variance contractions, without reversing a field inclusion. |
| FEP6 | 64–73 | Accept. Direction and initial vertex modulo 3 partition all present edges into 81 classes. A nonzero multiple-of-three displacement, changed by zero or one orientation unit, has endpoint distance ≥2. Each class is induced, excluding every cross-pair nearest-neighbor edge. |
| FEP7 | 75–82 | Accept. Once the exterior is fixed, one pair has at most five exterior neighbors at each endpoint. All four exponentials have exponent between −11β and 11β. Its conditional atom probability is therefore at least exp(−22β)/4, including graph-boundary pairs. |
| FEP8 | 84–94 | Accept. Off-class score terms involving a pair reduce to arbitrary linear coefficients A and B. The variance is an infimum over centering constants; the four-atom lower bound and uniform Walsh orthogonality retain c²+A²+B². The lower bound is unaffected by signed score coefficients. |
| FEP9 | 95–103 | Accept. Under the fixed exterior the distinct pair variables are independent and there are no cross-pair score terms. Conditional variance adds, total variance gives one estimate for each class, and summing 81 such inequalities gives the exact constant exp(−22β)/81. |
| FEP10 | 105–112 | Accept. At fixed finite c, bounded local first and second moments pass to the prescribed critical free state. Old LTS25 identifies Q=q_*Σc². β_c is finite and positive, so C_*=q_*/κ is finite. Nonzero c has τ>0; c=0 gives both zero. This is original-law coercivity, not selected-law or asymptotically vanishing noise. |
| FEP11 | 116–124 | Accept. H is S-measurable and ρ is its G projection, hence E hH=E ρH=E ρ². The common m projection subtracts exactly Em². The Q-orthogonal covariance is E(ρ−m)²=v−a on the same joint, without G⊂S. |
| FEP12 | 126–134 | Accept. Apply Cauchy to the preceding covariances and use the variance contractions. Zero Var H forces H=ρ=m=h=1; zero Var(H−m) forces H=ρ=h=m. Numerators then vanish and the stated zero convention avoids all division by zero. |
| FEP13 | 136–144 | Accept. The two upper contractions and denominators bounded above by one give both vanishing equivalences. They require one source/probability family, not a uniform positive denominator, and do not relate different subsequences or laws. |
| FEP14 | 146–152 | Accept. h and m have mean one, and conditioning h on Q gives m. Their q marginals match. E hH−E H=v and E hH−E mH=v−a. The q-matched reference remains a physical measure and is not a terminal fresh law. |
| FEP15 | 154–162 | Accept. Weighted Cauchy uses absolute density differences and H≥0. Hölder with the actual third-moment budget bounds hH² and mH² by six, while EH²≤2. The factors eight and twelve yield TV constants 16 and 24 under the half-L¹ convention. |
| FEP16 | 166–174 | Accept as credited old LTS definitions. The coefficients are deterministic finite real energy coefficients, V is original, T uses the base coin p, and no selected score or moving normalization is differentiated. The exact conditional mean, variance and covariance are the old LTS contract. |
| FEP17 | 176–183 | Accept as the old LTS16/19 witnesses. The common-Q score subtraction retains the true a and Var u≤2τ. Cauchy and the triangle bound give the positive part shown. The old c=0 quotient convention remains in force. |
| FEP18 | 185–193 | Accept. Divide the denominator by 2τ, apply Q/τ≤C_* and A_*=1+2C_*, then apply FEP12. The physical bound squares the colored bound. Cov(H,L)=D yields d²≤1−δ, including d=0 in the zero-Var H branch. |
| FEP19 | 195–202 | Accept. The normalized numerator is (d−√a)_+²; the next projection gives its fourth power and the gap denominator. If the denominator vanishes, the old witness and zero-gap identity force a zero numerator. No inverse a was introduced. |
| FEP20 | 204–215 | Accept. Substitute the colored lower bounds into the exact H mean responses and the direct TV estimates. All powers, constants and A_* factors match. This removes an additional noise-ratio assumption from a sufficient theorem; it does not establish d>0 at large scale. |
| FEP21 | 219–226 | Accept. γ belongs to Q, and b=E_Bγ differs from n=E_Pγ=E_Bγm. Both are explicitly finite and positive. θ=n/b is retained. A zero selected mass gives no selected probability law; fixed-source boundedness only supplies weighted moments when b is finite. |
| FEP22 | 228–237 | Accept. γ is measurable in each conditioning field, so bounded tests and γ truncation preserve all three original projections under Bγ on its support. Fixed-source boundedness justifies passage from truncations. All common means are θ, not one. |
| FEP23 | 239–249 | Accept. Select P and project: its spin density is γh/n=(h/θ)ηγ. The matched-q density is γm/n=(m/θ)ηγ. Both normalize with n and have the same selected q marginal. This claims neither general-j measurability nor unchanged conditional laws under arbitrary selection. |
| FEP24 | 251–264 | Accept. Center at θ under Bγ, then repeat the covariance/Cauchy argument. The denominators are sγ and sγ−aγ; zero cases force coincident projections. H means divide by θ and normalized density variance by θ². No uniform weighted moment ceiling or postselection replica independence is used. |
| FEP25 | 268–280 | Accept. The actual critical free profile is exp(−|z|²/(2R²)), with original V_R and both complete ordered priors for each real R≥1. Complete-component construction and full summable-source restoration are old exact contracts; no terminal normalization or cylinder-only connectivity passage is substituted. |
| FEP26 | 282–289 | Accept as an explicit unpaid hypothesis. Each c_R is deterministic and finite with positive τ. One named unbounded real family has a positive liminf d_*. This input is not inferred from the newly proved coercivity or pointwise positivity. |
| FEP27 | 289–301 | Accept conditionally. Pointwise inequalities and 1−δ≤1 imply the stated liminf bounds on exactly the same family. The beyond-q conclusion uses a_R→0 on that family. Mean-response constants follow from FEP20; no intersection of unrelated scale sets is taken. |
| FEP28 | 303–310 | Accept. Divide the old error 2√[Q(v−v_spin)] by √(2τ) to obtain the printed square root. The new fixed bound controls its size but does not force it to vanish. No super-volume energy variance is derived. |

## B. Every line and every unnumbered proof block

The consecutive blocks below partition LF1–337 without a gap. Their coverage is analytic reading; any later metadata check of interval completeness verifies only the recorded line inventory.

| Block | Entire main range | Unnumbered material actually assessed |
|---|---:|---|
| B01 | 1–8 | Title, sole-author/pending history, abstract and claim scope. The proof pays an interface and does not assert a positive critical ratio or native response. |
| B02 | 9–39 | Finite graph/source definitions; means/variance; physical versus q law; distinct coin parameters; complete component/isolate convention; three nonnested fields and density notation. |
| B03 | 40–60 | Output-only RN scope, two full priors, repeated/diagonal marks, both residual sectors, integer answers, policy/proper stop/ordinary completion, Wick convolution and conditional moments. |
| B04 | 61–82 | Restriction to uniform nearest-neighbor coupling; signed finite deterministic c; 81 induced classes; endpoint-distance proof; conditional product structure and four-atom lower bound. |
| B05 | 83–104 | Arbitrary off-class linear terms; variance infimum; Walsh orthogonality; pairwise conditional variance sum; 81-inequality sum; explicit nonoptimal constant and unselected restriction. |
| B06 | 105–113 | Fixed finite-c free-box passage; exact homogeneous LTS noise budget; critical constants; nonzero versus zero c; no reweighted or vanishing-ratio assertion. |
| B07 | 114–144 | Two covariance identities; common-Q centering; correct tower uses; Cauchy, upper contractions, both degenerate branches, and same-family vanishing equivalences. |
| B08 | 145–163 | H as an original physical witness; matched q marginals; both exact source means; distinction from terminal freshening; weighted Cauchy/Hölder TV proof and unselected moments. |
| B09 | 164–194 | Old LTS score and likelihood credit; exact noise factor; common-Q witness; c=0 convention; new A_* substitution; physical fourth power; d²≤1−δ and zero consistency. |
| B10 | 195–216 | Positive-part common-Q bounds and their zero case; response/TV consequences; exact scope of removing vanishing additional noise while d positivity remains unpaid. |
| B11 | 217–237 | γ's information field; two nonidentical masses; n=0 exclusion; fixed-source deterministic moment bound; projection preservation via truncated tests and common mean θ. |
| B12 | 238–265 | Original selected physical and q-matched output densities; support and both normalizers; centered variances; zero branches; normalized density variance; no arbitrary-j extension or weighted replica independence. |
| B13 | 266–282 | Original critical free model and full Gaussian profile; exterior V; both ordered priors and diagonal/collision cases; old complete raw/current/base-FK construction; summable tails; four-mark square; fixed finite local coefficient order. |
| B14 | 283–310 | One real-scale family, named unpaid liminf, bounded d, conditional liminf consequences, same-family a decay, no family intersection, correctly normalized old thermal error and separate nonvanishing/super-volume limitations. |
| B15 | 311–327 | GCV priority, bounded B23/B25 comparison and true experiment, SSG33 old all-site signal, B26–29 title-only author contact, thermal numerator remaining unpaid, even H versus odd U and exact legal observer/selection gap. |
| B16 | 328–337 | All old/new contributor roles, sole-author proof list, elementary methods, metadata versus mathematical-program distinction, complete-review requirement, OPEN status and both exact fixed-ref source URLs. |

## C. Response to each complete independent request

### R1 — Original law, information fields and old densities

Satisfied. I reconstructed the original P with two ordered π priors and the sourced first/vacuum second current, retained both revealed integer answers and the actual residual S₂, and checked the output-only marginal densities. I separately checked B's physical replicas and coin parameter, the three fields and all moment/variance assertions. The main never asserts h=H in general or uses a full-current vacuum density. Complete request LF5 and FEP1–5 are covered by review Sections2 and8 and blocks B02–B03/B13.

### R2 — The complete finite-energy proof

Satisfied. The 81-way partition is an induced matching, the conditional pair variables are independent, and all off-class score contributions are linear after exterior conditioning. The pair-field and four-atom constants, centering infimum, Walsh orthogonality and 81-inequality summation were all checked. This is a signed deterministic-score proof, not an FKG sign shortcut. Covered by FEP6–9, B04–B05 and review Section3.

### R3 — Critical locality and paid constant

Satisfied. At fixed finite c the moments are bounded local observables, so their prescribed free-box passage proves the original critical bound. The homogeneous LTS q_* is the correct base-coin coefficient. The constant is positive/finite, all nonzero/zero c cases are controlled, and neither postselection coercivity nor a vanishing Q/τ ratio is asserted. Covered by FEP10, B06/B13 and review Sections3/8.

### R4 — Nonnested projection and common-q gap

Satisfied. I checked E hH=Eρ², the common-Q subtraction and the exact variances before applying Cauchy. Both zero denominators imply the requisite coincident conditional projections. The two vanishing equivalences concern one family, and the reference mη is a matched-q physical measure. No field nesting or fresh reference is introduced. Covered by FEP11–14, B07–B08 and review Section4.

### R5 — Direct TV constants and moment scope

Satisfied. The independent two-replica Wick convolution supplies H³≤6, then Jensen supplies h³ and m³. Weighted Cauchy with absolute density differences, H≥0 and Hölder give mixed-moment bounds six, eight and twelve in the precise positions used. TV=half L¹ gives constants 16 and24. These are original physical distributional estimates, not Gaussian-channel estimates or weighted moment claims. Covered by FEP5/FEP15, B03/B08 and review Section5.

### R6 — Exact thermal-score combination

Satisfied. The old local score, its variance \(2\tau+4Q\), D covariance and conditional-Q subtraction match the fully read LTS contract. After Q≤C_*τ, the normalized colored lower bound is quadratic in d and the physical one quartic. The positive part and every denominator are retained; d²≤1−δ resolves the degenerate case. No new score/likelihood theorem or paid positive d is claimed. Covered by FEP16–20, B09–B10 and review Section6.

### R7 — Common-q weights and selection normalizers

Satisfied. γ's membership in Q is used at every preservation step. The base mass b and selected source mass n are different expectations; θ=n/b is never dropped. The output densities divide by n, the H means by θ and the normalized physical-density variance by θ². Integrable γ is justified at fixed source, all zero cases are explicit, and arbitrary j or replica independence under weighting is excluded. Covered by FEP21–24, B11–B12 and review Section7.

### R8 — All limits, real-scale family and the old energy error

Satisfied. I checked the finite graph, fixed source, complete-current/complete-FK critical contract, full summable Gaussian source and then named real-scale family, with no cylinder-only nonlocal argument. Both full ordered priors yield the squared finite-source mass. The pointwise local coefficient proof does not differentiate priors or interchange derivatives with scale limits. The same-family a assumption remains explicit, and FEP28 is only a bounded error. Covered by FEP25–28, B13–B14 and review Section8.

### R9 — Source ownership, dedup and remaining target

Satisfied. The exact old main/review identities were personally read or reused from my own frozen preparation, with contributor roles retained. GCV's saturation, LTS's score/noise/projection interface and SSG33's existing unselected full-Gaussian signal retain credit. B23/B25 are ordinary independent-FK, one-prior comparison sources and give no missing physical/native theorem. The author's later title-only contact and bounded primary reading are not upgraded. d_*, actual selected mass/cost, legal pool capture, Binder and the original theorem remain unpaid. Covered by B15–B16 and review Sections1/9.

### R10 — Complete packet, chronology, execution and nonauthor disposition

Satisfied in the explicitly recorded direct scope. The entire final main, request, current role/source/formation/execution/self-check/readback, all 30 current source records and 57 candidate bindings were read or structurally checked as documented. The two actual pauses, the earlier pre-peer formation, the later TV/γ formation and exact historical peer prefixes remain distinguishable. Root supplied no proof or repair; this reviewer supplied no candidate repair. Own metadata checks and the single recovered current metadata display clip are recorded separately from all author and preparation history. Received scripts were only read inertly; mathematical programs and all old/peer/remote writes are zero. All ten requests are accepted within stated scope, with no mandatory change or unresolved objection.

## D. Disposition of precision and zero-case questions

I explicitly checked the potentially degenerate FEP18 display when τ_c>0 but \(1-\delta=0\). FEP12's already stated zero convention applies to this combination, and main LF193's \(d_c^2\le1-\delta\) forces d_c=0. No extra hypothesis or author repair is required. Likewise c=0 in FEP17 is covered by the complete old LTS zero-quotient convention, and the current main supplies d_c=0 where it introduces that variable.

The phrase “retaining the same physical kernel” in the restricted selection paragraph is read with the exact displayed selected law: one weights the originally constructed P by γ(q), then projects. It is not a claim that every conditional kernel after arbitrary selection stays equal to the unselected conditional kernel. The mathematical formulas and explicit common-field restriction settle the intended probability law.

These are verification explanations of the printed proof and its stated old contracts. They are not reviewer-created substitute proofs, new FEP claims, mandatory edits or repairs. The accepted conclusion remains one complete scoped PASS, with the original problem OPEN.
