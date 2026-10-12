# Independent review of articulation native-domain baseline comparison

Reviewer: **/root/peer_survey_recent**, Ising **3.3.6**. Date: **2026-10-12 UTC**. BG author: **/root/peer_survey_early**. Development contributor: **/root**.

## Verdict and exact scope

**PASS within the stated scope. Mandatory mathematical or source corrections: 0. Blocking objections: 0. Unresolved objections: 0. Reviewer proof repairs: 0.**

This review covers the entire frozen BG manuscript: **BG1–BG30**, both named theorems, every unnumbered proof, the disconnected and degenerate cases, the actual finite-exterior normalization, the fixed original critical specialization, the separately GS-dependent complete native-loss interpretation, and all source, role and scope statements.

The proved new structural statement is closure of the complete native pair-kernel even-even coefficient property under articulation gluing. Its concrete application includes finite square cacti with arbitrary-strength bridge edges and a uniform finite strength within each four-cycle, with different strengths permitted in different squares. Every permitted finite zero-field ferromagnetic exterior is compared with the fixed original free core. The exterior may connect branches or create cycles in the full graph.

The verdict does not prove the coefficient property for a general multiply connected block, an inhomogeneous square without a separately proved local property, order between two arbitrary nonconstant exterior multipliers, dense-cube or full-Gaussian native retention, a positive Binder floor, or the original non-Gaussian conformal scaling limit.

The four author objects were read completely and their actual bytes independently checked against the delivery and freeze:

| Author object in block-gluing-investigation/ | LF / bytes | SHA256 |
|---|---:|---|
| articulation-native-baseline.md | 365 / 26522 | 49f2b657fe015caacd0cb6c80baca8ff2fc246480aa5bfef11f4788eea69879e |
| source-ledger.md | 42 / 9177 | 32de28fcf939124851fd8451312aedbb980120b68182fa3bf1b8cc239213cba4 |
| source-manifest.json | 284 / 14104 | affb8234f39fa0b85b2e0bb70922669782ebcda7bdba2025e09bc3c83a0ff213 |
| author-freeze.json | 163 / 6293 | c353e38717df16ce7dbaf9930f8c214e85c211026ea8c8604f8e3bcb1badfd29 |

The main Git blob is **8f09d70e527aeccf4803ec6a4460bee506260c3b**. The author freeze is dated **2026-10-12 11:14:23 UTC**. No author or source object was modified.

## 1. Independence, previous roles and actual source reading

I did not develop BG's articulation construction or proof, receive its unfrozen candidate or historical checkpoint, or supply a repair. I first read those objects after receiving the exact BG freeze. Root and the author are development contributors and provide no independent vote here.

My previous roles are material and are retained. I authored GS with root and was the earlier independent AD reviewer. Immediately before BG, I was developing a separate general-cycle coefficient question with root. That work had used classical duplication, the conditional native pair-kernel projection and the universal equal-character identity. It did not contain BG's articulation construction or proof. Its unreviewed checkpoint, **general-cycle-coefficient-investigation/checkpoint-01.md**, is separately fixed at SHA256 **839bf38ca0d2293f3f011efdcdd9577df66c558d7c6054de3cab8b9ed5a65256** and remains unchanged. It is not a BG theorem input or an independent verdict. Familiarity with those elementary identities is disclosed; the new gluing proof has been independently reconstructed here.

I am not an independent reviewer of my own GS source. Its earlier complete independent review was written by the present BG author in a separate development chain. SQ was written by the BG author and independently reviewed by **/root/conformal_os_bridge**. The full source proofs, actual assumptions and their exact receptions are used at the scopes below. None of those earlier verdicts, my prior AD review, root's reception, or unit labels creates an extra BG vote.

All **eleven** author-retained sources were independently checked against the manifest's SHA256, Git blob, LF, byte and CR counts and compared byte-for-byte with their declared existing originals. All comparisons agree. Their aggregate is **2019 LF / 160813 bytes**. Exact per-file identities and origin paths are in the accompanying review receipt.

| Retained source | Actual reading in this review chain | Use |
|---|---|---|
| SQ main, 313 LF | Complete fresh reading, following the immediately preceding complete reading in the separate cycle task | The full pair-kernel property for a uniform square, including both opposite pairs and every even-even test |
| SQ source ledger, 40 LF | Complete fresh reading | Precise earlier AD/GKS/GS scope and developer roles |
| SQ original paired report, 254 LF | Exact original bytes checked; its complete mathematical body was read through the full publication copy, with the entire-file two-byte transformation verified | The existing complete SQ verdict, preserved under its original identity |
| SQ review receipt, 323 LF | Complete fresh reading | Exact author/source/reviewer bindings and the actual scope of the old review |
| SQ publication paired report, 254 LF | Complete fresh reading, in addition to complete reading immediately before BG | Full existing SQ proof review; it adds no separate vote |
| SQ typography Markdown and JSON, 15 and 82 LF | Both read completely | Separate publication identity, with no mathematical alteration |
| SQ author acceptance, 19 LF | Complete fresh reading | Acceptance of the exact original SQ review and separately identified typography |
| GS main, 366 LF | Same-version complete prior author and later source readings retained; LF1–155 freshly reread here, including the entire conditional-sector Section 2 | Only the full conditional native state used in BG28–30 |
| GS complete published review, 224 LF | Complete fresh reading, in addition to earlier complete acceptance/source readings | Existing full review of precisely that conditional-state construction |
| Historical BG checkpoint, 129 LF | Complete fresh reading after delivery of the BG freeze | Development history only; its then-pending SQ review statement remains historical |

The original SQ review is SHA256 **ab0865b246631c9abc27a63cc170dfeb199850252c51a17f7839d7f33f46b38f**. Its publication copy is SHA256 **e53e3b24411760ce9cfff1d37dc71964fdcbaa928fb304fe01384e09f3b18a00**. I verified that replacing exactly the original CR bytes at zero-based offsets **8808** and **11242** by literal backslash-plus-r gives the whole publication file, with every other byte unchanged. The original still has two CR bytes; the publication copy has none. The two source versions, their receipt and their complete typography acceptance remain separate exact objects. No frozen source was normalized by this reviewer.

The SQ theorem is adopted at the exact local accepted freeze **1a78dffe…**, with its actual full paired review and acceptance. No later repository pin is silently assigned to that intake. The GS main and review retain canonical B25 commit **caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c**, with respective blobs **dc26c44fdff95b5c325edf3e6a3b2cbfaa74887a** and **8bcdfa867da68e2745340174b73ee2b22fa293b6**. They match this reviewer's previous canonical intake and the current author copies. No fresh remote fetch is claimed for BG.

The classical input is finite original GKS for nonnegative pair couplings at zero field. I previously read the complete returned [Lebowitz 1974 Rutgers renderer](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), source lines 0–201, including the duplicate-variable and partition-lemma portions, during the source preparation recorded in **blue-association-review/source-reading-ledger.md**. That preserved ledger was freshly read here and its SHA256 **988e2af542ce45270c0f2a3117e83735090827a2b05b4c9ce795227127bf6477** rechecked. Its complete renderer reading is reused as an actual prior primary read. Some rendered indices are damaged; no PDF-byte identity, visual page inspection or new complete proof of the original GKS theorem is claimed. BG's required duplicate normalization, articulation identity and exterior expansion are independently reconstructed below. No finite-FK/blue-association theorem or additional ancestry is required as a new premise.

The first combined BG author display was truncated. It was replaced by separate, complete displays of both stored tool results before any full-reading claim. All later claimed complete reads were untruncated. The initial review checkpoint records the then-incomplete stage; this report supplies the complete disposition.

## 2. Actual original law and finite duplication: BG1–BG9

The distinction between the two coupling systems is maintained throughout. The probability law is the product of two independent **original free-J** Ising laws on the fixed core. The function F_G uses exactly the retained induced original core edges at **2J**. Summing a physical exterior changes the law of the retained original replicas; it does not insert an effective exterior edge into F_G.

The extended kernel k_ij vanishes if either required mark is absent and also vanishes if present marks lie in distinct zero-field native components. The two terms of K_ij occupy the two complementary sectors. At most one can be nonzero for distinct marks, so 0≤K_ij≤1. Its diagonal is the sum of the two membership indicators and equals one. Reversing every overlap sign exchanges the two sectors and preserves K_ij.

The q/t substitution is bijective on a finite graph. At each site precisely one of q,t is a sign and the other is zero. Direct expansion gives BG7 with coefficient **2J**, including edges meeting different sectors, whose contribution is zero. Conditional on D, the two remaining sign systems have independent free zero-field induced laws. This is an exact finite change of variables and needs no infinite conditional-limit statement.

With Q=(X−X')/2 and EX=0, independence yields
\[
 E F_G=E Q^2=\tfrac14(2E X^2)=C_G/2.
\]
This verifies BG8 and the factor one half. At the fixed finite source, F_G is bounded by \((\sum_x w_x)^2\).

For any subset A, η_A is measurable in D, including all repeated labels reduced modulo two. Expanding Q² and using independence separately in the two replicas gives
\[
 E(Q^2\eta_A)
 =\tfrac12 g_G(A)E(X^2\chi_A)
   -\tfrac12[E(X\chi_A)]^2 .
\]
This is exactly BG9. Both square terms contribute the same first expression; the two cross terms contribute the negative square. This identity does not require nonnegative weights. Its later sign does.

## 3. Equal tests, odd parity and local inputs: BG10–BG13

For even A, spin flip makes E(Xχ_A)=0 and Eη_A=g_G(A)². Subtracting the mean product from BG9 proves BG10. The sign follows by original finite GKS:
\[
 \operatorname{Cov}(X^2,\chi_A)
 =2\sum_{i<j} w_iw_j
     \operatorname{Cov}(\sigma_i\sigma_j,\chi_A)\ge0,
 \qquad g_G(A)\ge0.
\]
The diagonal terms of X² are constants. This checks the source restriction, the factor two in the unordered pair expansion, the overall one half, and the empty-set case.

For odd A, g_G(A)=0, so Eη_A=0 and BG9 gives exactly the negative square in BG11. It is not generally zero. The physical exterior expansion has even subsets in each replica, so this odd/odd identity is outside its needed coefficient family. The manuscript does not use it as a counterexample to property P or discard a needed physical test.

BG12 is also exact. Independence gives the displayed product of shifted moments. Finite GKS bounds each shifted even moment below by the product of its two unshifted moments. Every factor is nonnegative, so the two numerical inequalities may be multiplied. This establishes the stated covariance sign even when some moments vanish.

For a single edge, the retained native correlation is tanh(2J) if its two overlaps agree, and zero otherwise. Hence BG13 is its exact symmetrized kernel. BG12 proves its full property P; diagonal and singleton kernels are constant. No strength lower bound or division is needed.

The SQ input is genuinely the **complete pair-kernel** property needed by BG-B. It is stronger than a lower bound for one fixed source. I checked that SQ10–12 establish the diagonal and adjacent cases, and SQ17–22 establish every even-even covariance for both opposite pairs, retaining the negative full-cycle correction. The complete main, all twelve table types, the full paired review and its acceptance have been read at the scopes above.

The physical parameter relation is retained in that input: with t=tanh(2J), original square adjacent and opposite/four-spin moments are respectively t/(2−t²) and t²/(2−t²). SQ's less immediate compensation uses \(a^2=b(1+b)/2\) and \(d=4b^2/(1+b)^2\); its critical bracket reduces to \(2b+8b^3/(1+b)^2\ge0\). Thus an arbitrary independent choice of original and native moments is not substituted. The group/coset classification covers all 64 ordered even-even tests. Uniformity within each square is an actual hypothesis; it is not generalized by the gluing proof.

## 4. Incidence tree and the exact block coordinates: BG14–BG18

The stated block–vertex incidence tree condition is sufficient and unambiguous. A single cyclic block contributes one incidence node attached to all its vertices; its internal physical cycles do not create cycles in the incidence tree. Grafting a new block at one old vertex introduces all its other vertices and preserves that tree. Conversely, orienting the incidence tree from a vertex gives one parent vertex for every block. In particular
\[
 |S|=1+\sum_b(|B_b|-1),
\]
consistent with the coordinate count.

The map from σ to its root sign and all nonparent relative spins is bijective by outward reconstruction. Every physical edge remains within its original block and its energy depends only on that block's relative coordinates. Therefore the exact free partition factors as \(Z_G=2\prod_b(Z_{B_b}/2)\), and the normalized law is precisely BG14. Each ν_b is the free original block law conditioned on **one** root spin being plus. The second replica has an independent copy. No extra plus boundary or external field is introduced.

For each marked x, multiplying relative spins along its unique incidence path gives BG15. Multiplying over a global even A cancels the global root sign. A given block coordinate occurs according to the parity of the corresponding outgoing path steps. The rule adjoining r_b when the remaining local set is odd makes \(\widehat A_b\) even and changes no relative character, since \(\tau^b_{r_b}=1\). This proves BG16 with marked articulation vertices, a marked global root, empty local sets and repeated visits included.

An even character is invariant under global flip of its own block replica. K^B is invariant under flipping either replica separately because either flip reverses all overlaps and exchanges the two native sectors. Their full joint product is therefore separately flip-invariant. Averaging the four possible original root signs proves BG17 in the free block pair; it is not an application of property P under a new positive-field boundary condition.

The actual overlap prefix needs this check:
\[
 \eta_x=\eta_{r_b}\tau^b_x\tau'^b_x.
\]
Although η_{r_b} may depend on earlier blocks, it is a common sign over the entire block and disappears from the symmetrized K^B. Hence the local kernel really is a function of the independent block coordinate pair. This eliminates a potential hidden dependence in BG21.

Finally BG18 is a product of nonnegative even original block moments. It is the numerical expectation e_b which is nonnegative; the local signed character Y_b remains signed. This distinction is used correctly below.

## 5. Native factorization and the common color: BG19–BG20

For two free zero-field graphs meeting only at a, fixing s_a leaves a partition sum on either side which is independent of that sign by simultaneous spin flip. Thus attaching the other side preserves the first side's free marginal. Conditional on s_a, the two sides are independent, and the conditional one-point mean at x is \(s_a\langle s_xs_a\rangle^{\mathrm f}\). Multiplying and averaging proves BG19, including x=a or y=a. The argument is valid at the doubled native strengths and uses zero field essentially.

For a retained native color, off-path branches meet the path graph at a single articulation. If that articulation survives, its branch factor is sign-independent and cancels from the path marginal. If it is deleted, the detached branch is an independent free factor. Induced deletion may split a block; portions not contributing to the marked connection still contribute only such free partition factors. A missing required articulation or missing within-block connection makes the colorwise marked correlation zero. Repeating BG19 therefore gives the full colorwise path factorization with all membership indicators retained.

The product of **symmetrized** local kernels is not allowed to choose unrelated colors in successive blocks. In its expansion, a nonzero factor of one color requires both of its actual marks to have that overlap sign. Consecutive factors share an actual vertex. Thus all nonzero factors have the same color throughout the path. Exactly the two consistent colorwise products survive. Their sum is the full K^G, proving BG20 pointwise.

This check applies also to zero native correlations, since no correlation is divided out. For a path of one block the formula reduces to that block kernel. For a diagonal mark the separate constant-one case applies; for marks in different connected components the kernel is zero. No alternate path through an off-path block exists under the incidence tree hypothesis. Two squares sharing an edge or two vertices fail that hypothesis and are correctly excluded.

## 6. Multiplying the complete coefficient property: BG21–BG22

BG16 and the overlap-prefix cancellation just checked turn every factor into a function of its own independent block-coordinate pair. The global original root signs no longer occur in either even test. Therefore all three factorizations in BG21 are exact.

For a path block, local property P, the free/pinned joint-moment equality and e_b≥0 imply
\[
 E(K_bY_b)\ge (EK_b)e_b\ge0.
\]
For a block off the path K_b=1 and this is equality. Both sides are nonnegative numbers for every factor. Their finite products yield BG22 and the full covariance inequality. No pointwise inequality is multiplied by Y_b; no division by a possibly zero even moment is made. This proves BG-B for connected assemblies.

For a disconnected core, a cross-component kernel is zero. With both marks in one component, flipping one original replica in any single component preserves K and changes the sign of a test whose subset is odd in that component. In that case both its weighted expectation and unweighted test mean vanish, so the covariance is zero. Otherwise every component test is even-even, and independence multiplies the marked component's coefficient inequality by nonnegative even moments from the other components. This proves the claimed disconnected extension, including isolated vertices.

Arbitrary-strength edges and uniform squares therefore give property P for every stated square cactus. The proof also gives the abstract closure for any other blocks whose complete property P is separately proved. The equal-test identity alone is insufficient as a block input; the manuscript does not use that substitution.

## 7. Actual exterior and all nonnegative sources: BG23–BG26

For fixed core spins, the physical exterior multiplier is its finite positive Boltzmann sum with the core energy excluded. Expanding every outside-touching edge gives products of nonnegative tanh strengths. Summing outside spins kills selections with odd exterior degrees. Total-degree parity forces the remaining core odd-degree set to have even cardinality. All resulting coefficients c_A are nonnegative; the empty selection contributes a strictly positive constant. Pointwise positivity of ψ follows directly from the finite Boltzmann sum.

This argument allows arbitrary exterior attachments and geometry, including components disconnected from the core. The full exterior can join different cactus branches. Only the unchanged **core** must satisfy the articulation structure. No sign property of interactions in log ψ is used.

The actual one-replica core marginal is ψμ_G/Eψ. Independence makes the pair density exactly
\[
 \frac{\psi(\sigma)\psi(\sigma')}{(E_{\mu_G}\psi)^2}.
\]
This checks BG24 and the squared original normalization. Its denominator is neither a single-copy factor nor E(ψ²); it is strictly positive.

For even-even Y, flipping the second full core replica preserves both the free pair law and Y while replacing D by its complement. Therefore each k covariance is one half of its K covariance. Expanding F_G over ordered pairs proves BG25. The ordered sum already contains both off-diagonal orientations, and its prefactor one half is correct. Diagonal K covariances vanish. All weights w_iw_j are nonnegative, as required for the sign.

Expanding both copies of ψ gives the exact BG26 numerator. The subtracted baseline multiplies \(E_P[\psi(\sigma)\psi(\sigma')]=(E\psi)^2\), which accounts for the entire normalization correction. Using EF_G=C_G/2 proves BG6. A constant exterior multiplier gives equality. Zero source and zero-strength cases are included without singular denominators.

Property P has been proved under the **free original core law**. BG26 supplies a comparison with that baseline. It does not prove the same property after an arbitrary previous tilt and cannot by itself compare two arbitrary nonconstant exterior multipliers. This boundary is explicit and correct.

## 8. Fixed original critical passage and native loss: BG27–BG30

In BG27 the induced finite cactus core and source are fixed before the original outer free cube grows. F_G depends only on the finitely many overlaps in S and is bounded by the fixed squared total weight. Local convergence of each original replica implies convergence of the product cylinder law and passes the finite baseline inequality directly. This needs neither finite critical susceptibility nor a conditional law on an infinite doubled-coupling domain.

BG28 then explicitly adds the separate full conditional-state input from GS Section 2. That theorem identifies every finite q monomial given (D,t), retaining all used vertices, odd multiplicities, positive even powers and missing labels. Its boundary comparison takes the original outer free-volume limit at fixed inner box and only afterward removes the error by actual typed-blue nonpercolation. Its specified kernel is the free native 2β_c exhaustion state and depends only on D. It does not assume uniqueness of all Gibbs states at 2β_c.

Because that is a complete conditional-law theorem, it applies to the present finite source without a Gaussian shape or tail estimate. Conditional expectation and original replica independence give
\[
 E_{\rho_\infty}F_\infty
 =E\bigl((X-X')/2\bigr)^2=C_\infty/2.
\]
All quantities are bounded at this fixed source. This is the actual ordinary two-replica domain law, with no source-current or endpoint reweighting.

For each deterministic D, the specified free exhaustion adds native vertices and nonnegative edges. Every retained pair correlation increases by native GKS. The source cross weights are nonnegative and missing marks remain missing, so BG29 holds pointwise. The existence of the free exhaustion is the specified state construction, not a choice of a new doubled-coupling state on each domain.

Subtracting the fixed-core inequality from the complete-domain identity yields exactly
\[
 0\le E(F_\infty-F_G)
 =C_\infty/2-EF_G
 \le (C_\infty-C^{\mathrm f}_{G,\beta_c})/2.
\]
This verifies both signs and the factor one half in BG30. The right-hand side uses the **original β_c variance loss**, and is itself nonnegative by original free-volume GKS. The doubled native comparison is used only inside the fixed-domain pointwise inequality.

The quantified statement is for every prescribed finite cactus core with its fixed source. It gives no useful fraction of full Gaussian variance retained by a growing family of such cores. Dense cubic boxes do not have this block incidence tree. No growing-core conditional-limit interchange, source-tail removal, positive-field extension or scale-uniform Binder statement is hidden in BG27–30.

## 9. Source attribution, scope disposition and preservation

The genuinely new BG structural proof is the articulation closure of the complete coefficient property and its actual exterior consequence. Equal-test positivity is separately and explicitly derived from classical duplication and original GKS; it does not resolve all distinct-even tests on a general block. The local edge/forest cases were already available in AD, while SQ supplies the complete uniform-square input. These scopes agree with the full accepted source records.

Finite duplication, original GKS, the zero-field articulation partition factorization and the nonnegative exterior edge expansion are classical ingredients. Only BG28–30 require the accepted infinite GS conditional state. No blue-FKG law, source-current distribution, arbitrary conditional signed-field system or externally chosen domain law replaces the actual original pair law.

There are **no mandatory amendments** to the frozen main, source ledger, manifest or freeze, and no proof repair has been supplied by this reviewer. The source originals and the original SQ review's two CR bytes remain untouched. The historical BG checkpoint correctly records SQ as awaiting review at its earlier time; the final BG packet has the complete accepted reception and does not rewrite that history.

Every mathematical check was analytic. No mathematical program, symbolic checker, finite-configuration enumeration, parameter scan, simulation, fit, old checker or Actions run was used. Python was invoked only through uv for file equality, bytes/LF, hashes and JSON metadata. No AGENTS2 file was read. The author packet, its eleven originals/copies, earlier review freezes, the separate general-cycle checkpoint, repository, Forum and other units were not changed. Only **block-gluing-review/** was written for this review.

The complete report and final receipt are read back after saving. The receipt binds all four frozen author inputs, all eleven retained sources and their actual origins, the source-reading modes, prior-role disclosures, the mathematical coverage, this report and the historical review checkpoint. Its own checksum is reported externally to avoid a recursive identity.

This is **one complete nonauthor BG review** and **zero additional independent GS, SQ, AD or general-cycle votes**. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

