# Author handoff: intensities, expected-energy threshold and non-determinism of the marked source limit

Unit **Ising 3.3.7**, batch **022**, 2026-10-12 UTC.
Author: **audit_020**. Mathematical contributors: **root / Lacia and audit_020**.
**Author v2 submitted for a complete new noncontributor review. The original problem remains OPEN.**

## 1. Exact complete author object

The manuscript is [work/marked-source-limit-intensity.md](../work/marked-source-limit-intensity.md), **30,560 B / 454 LF**, Git blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**, SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**. The object comprises all eight sections, **MSIL1–34**, Theorems MSIL-A, MSIL-B and MSIL-C, every unnumbered proof, the variance and extended-energy calculations and all provenance and scope statements.

The final v2 main was actually read back in full, without truncation, after the complete new §6 and all corresponding scope and formation changes were written. This readback included all of the unchanged v1 argument as well as the substantive expansion. A separate subsequent clock call returned **2026-10-12 16:45:45 UTC**. That observation follows the completed reading; it is not an asserted exact timestamp for any later review, acceptance or publication. The main's actual byte identity was recomputed from the local file. This handoff's own final identity will be reported outside the file after its complete actual readback. Historical v1 identities, completed reading and supersession are recorded in §6.

No noncontributor PASS or author acceptance of a prospective MSIL review is asserted. Both mathematical contributors are excluded from supplying this note's independent vote. The already completed MSC review has its own object and is recorded accurately in §5 below.

## 2. Exact finite-mesh law and the H2-only moment-measure theorem

Fix the original critical nearest-neighbor, unit-coupling, zero-field free state, the physical fold \(q_x=(\sigma_x-\sigma_{\theta x})/2\), one fixed \(c>0\), \(\Delta\in(1/2,1)\), and a nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\). For sufficiently small real \(a>0\), use the same actual FCS complete-component experiment as MSC:
\[
 w_{a,x}=ca^{3-\Delta}f(ax),\qquad
 z_a=\mu(Q_{w_a}^2)>0,\qquad
 \pi_a(C)=W_{a,C}^2\mathbb B(E_C)/z_a,\qquad
 \nu_a=\sum_{x\in C\cap\{f(a\cdot)>0\}}
       \frac{w_{a,x}}{W_{a,C}}\delta_{ax}.
\]
Here \(E_C\) requires an entire finite active q FK component. Its source-biased law has total mass one by the fixed-source infinite-state passage already completed in FCS. The source portion is nonempty under this law, and \(\nu_a\) is a probability on the fixed compact \(K=\operatorname{supp}f\).

MSIL7 pays the exact cancellation:
\[
 M_a:=E_{\pi_a}[\nu_a\otimes\nu_a]
 =\frac1{z_a}\sum_{x,y}w_{a,x}w_{a,y}\mu(q_xq_y)
                         \delta_{(ax,ay)},\qquad
 m_a:=E_{\pi_a}\nu_a=\text{a marginal of }M_a.
\]
The \(W_{a,C}^2\) cancels the two conditional mark denominators. Complete-component events partition only after the connected pair has been fixed. A repeated mark retains its q-activity requirement: its coefficient is \(\mu(q_x^2)=[1-G(x,\theta x)]/2\), not one. These are ordinary moment measures including the diagonal, not factorial moment measures. The fixed source is nonnegative; signed test functions do not replace it by a signed marking law.

Let
\[
 \kappa_\Delta(u,v)=|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta},\qquad
 z=\frac12\iint f(u)f(v)\kappa_\Delta(u,v)\,du\,dv>0.
\]
H2 is the full-real-mesh convergence of the bulk smooth two-point form to the normalized Riesz form, at the same fixed \(c,\Delta\). It gives \(z_a\to z\) and, in Theorem MSIL-A,
\[
 M_a\Longrightarrow M,\qquad m_a\Longrightarrow m,
 \qquad
 M(du,dv)=\frac{f(u)f(v)}{2z}\kappa_\Delta(u,v)\,du\,dv,
 \tag{MSIL-H1}
\]
along **all positive real meshes**. The density is locally integrable because \(2\Delta<3\). The reflected distance on \(K\times K\) is at least twice the positive distance of \(K\) from the plane. The distance-square difference \(4u_1v_1>0\) proves positivity of the kernel difference and of \(z\). The displayed Riesz normalization has already absorbed the chosen \(c\); there is no additional \(c^2\) in \(M\).

The proof first applies H2 to \(f\alpha,f\beta\), where \(\alpha,\beta\) are smooth near \(K\). The finite-mesh pairing is exactly \(\mu[Q_a^-(f\alpha)Q_a^-(f\beta)]/z_a\). It then constructs a finite smooth partition on a neighborhood of \(K\) and approximates every \(F\in C(K\times K)\) by finite sums of products. The total masses of both pair measures equal one, so uniform approximation controls the two errors. This pays the full weak-measure convergence without a pointwise lattice two-point asymptotic, a new collision estimate or an unbounded-kernel limit passage.

**The moment-measure identification, variance theorem and v2 expected-energy/limit-geometry conclusions use H2 alone**, in addition to the already established actual FCS/FSC construction and the deterministic covering lemma described in §4. The lattice envelope \(E_\Delta\) is not an additional input to any of those new proofs. Its appearance records the earlier MSC finite-mesh theorem's own scope.

## 3. Every limit law has these first two intensities and a common randomness witness

Let \(\lambda_a\) be the law of \(\nu_a\) on \({\cal P}(K)\). Different meshes may have different probability spaces. Compactness provides law-convergent subsequences. For **any** chosen subsequence \(a_n\downarrow0\) along which \(\lambda_{a_n}\) converges, let \(\nu\) have that limiting law. Theorem MSIL-B identifies
\[
 E[\nu\otimes\nu]=M,\qquad E\nu=m
 \tag{MSIL-H2}
\]
as Borel measures. For bounded continuous \(F\), the map \(\eta\mapsto\iint F\,d\eta\,d\eta\) is bounded and continuous on \({\cal P}(K)\), proved by the same finite-product approximation. Weak-law convergence and (MSIL-H1) therefore identify the expected pair measure; equality on continuous tests determines the Borel measure. The marginal has the explicit bounded density
\[
 m_1(u)=\frac{f(u)}{2z}\int_K f(v)\kappa_\Delta(u,v)\,dv.
\]
For bounded real Borel \(h,k\), the covariance is exactly \(M(h\otimes k)-m(h)m(k)\). Consequently all subsequential laws have the same **first two average measures and covariance form**. Equality of their complete laws is not claimed.

The variance proof chooses a point \(u_0\) where \(f(u_0)>0\), a ball on which \(f\ge b_0>0\), and a fixed nonzero smooth nonnegative \(\psi\) supported in the unit ball. Write \(h_r(u)=\psi((u-u_0)/r)\), \(p=2\Delta\), and
\[
 J_{p,\psi}=\iint\psi(\xi)\psi(\eta)|\xi-\eta|^{-p}\,d\xi\,d\eta>0.
\]
The manuscript gives every constant explicitly. The bounded first density yields \(E\nu(h_r)=O(r^3)\). The unreflected second-intensity term is at least \(A r^{6-p}\), with \(A=b_0^2J_{p,\psi}/(2z)>0\); the reflected term is at most a constant times \(r^6\). Thus MSIL23 gives
\[
 \operatorname{Var}(\nu(h_r))\ge A r^{6-p}-B r^6.
\]
For one sufficiently small fixed \(r\), the same smooth test witnesses
\[
 \operatorname{Var}(\nu(h_r))\ge\tfrac12 A r^{6-2\Delta}>0
\]
for **every** subsequential law. No such law can be a Dirac mass at a deterministic probability measure. This is a non-determinism theorem for the source-marked geometry measure.

There is also the full-real-mesh statement MSIL25:
\[
 \operatorname{Var}_{\pi_a}(\nu_a(h_r))
 \longrightarrow V_r=M(h_r\otimes h_r)-m(h_r)^2>0.
\]
The test and radius are fixed before \(a\downarrow0\); the proof supplies neither a simultaneous shrinking choice \(r(a)\) nor a mesh rate uniform over changing sources. This is variance of geometric source mass under \(\pi_a\). It is not variance of an original spin smear or a positive Ising response floor.

## 4. The exact expected-energy threshold, deterministic MSC lemma and OPEN scope

Theorem MSIL-C is the substantive v2 addition. For every \(s>0\), define \(I_s(\eta)=\iint |u-v|^{-s}\eta(du)\eta(dv)\), with the kernel infinite on the diagonal. The Borel moment-measure equality (MSIL-H2), followed by nonnegative truncation and monotone convergence, gives the **extended-value identity**
\[
 E I_s(\nu)
   =\iint |u-v|^{-s}\,M(du,dv)
   =\frac1{2z}\iint f(u)f(v)|u-v|^{-s}
                   \kappa_\Delta(u,v)\,du\,dv .
 \tag{MSIL-H3}
\]
All sides are allowed to be infinite. The proof applies the already established equality to the bounded continuous kernels \(\min\{L,|u-v|^{-s}\}\), then increases \(L\). It does not pass an unbounded collision kernel directly through mesh weak convergence or assume finite energy in order to prove this identity.

Writing \(d_*=3-2\Delta\), MSIL28 proves the exact threshold under H2:
\[
 0<E I_s(\nu)<\infty\quad(0<s<d_*),\qquad
 E I_s(\nu)=+\infty\quad(s\ge d_*).
 \tag{MSIL-H4}
\]
For the finite side, the density is bounded above by a constant times \(|u-v|^{-2\Delta}\), and the radial power \(r^{2-s-2\Delta}\) is integrable exactly in the strict range. The compact source volume and the complete constant are given in MSIL29.

For the divergent side, the proof uses a fixed ball where \(f\ge b_0>0\), integrates its first variable over a smaller concentric ball, and restricts the separation to \(\delta<|u-v|<\varepsilon\). The choice \(\varepsilon\le\min\{R_0/2,2d_0\,2^{-1/(2\Delta)}\}\) keeps both points in the positive source ball and gives the **pointwise** estimate \(\kappa_\Delta(u,v)\ge\frac12|u-v|^{-2\Delta}\). The resulting lower bound is a positive constant times \(\int_\delta^\varepsilon r^{2-s-2\Delta}\,dr\). It diverges logarithmically at \(s=d_*\), and by the displayed power formula above that threshold. Bounding the positive difference kernel first avoids subtracting two divergent integrals.

MSIL32 separately proves non-atomicity directly from \(M(\mathcal D_K)=0\): for each probability measure, its product mass on the diagonal is the sum of the squares of its atom masses. This nonnegative quantity has expectation zero. All atoms are therefore absent almost surely.

For dimension, the only imported geometric proof is **MSC §6, MSC26–28**, the complete deterministic implication \(I_s(\eta)<\infty\Rightarrow\dim_{\rm H}\operatorname{supp}\eta\ge s\). That already reviewed potential-sublevel covering lemma uses no lattice envelope. The finite side of (MSIL-H4) gives finite energy almost surely for each rational \(0<s<d_*\); their countable intersection is one common event on the same limiting probability space. The lemma gives dimension at least \(d_*\), and comparison with a larger rational exponent gives finite energy for every real strict exponent on that event. Thus MSIL33 supplies **H2-only** finite strict energies, no atoms and support dimension at least \(3-2\Delta\) for every law subsequence, without another extraction or a mesh coupling.

The infinite expectation for \(s\ge d_*\) does **not** say that \(I_s(\nu)=+\infty\) almost surely. It also gives no dimension upper bound, exact support dimension or full-law uniqueness. These limitations are stated in the theorem's immediate discussion and in the main scope section.

MSC's earlier finite-mesh capacities, endpoint logarithm and original regularized-energy passage retain their explicit H2-plus-\(E_\Delta\) scope and their original contribution record. Old BS16's implication from H2 to the envelope is recorded as background, but is not needed for (MSIL-H3)–(MSIL-H4) or the new H2-only geometry. The present proof imports MSC's deterministic covering lemma, not MSC's lattice expectation bound. The old endpoint logarithm did not itself prove the new infinite expected critical energy. No convergence of random finite-mesh capacities is claimed.

The underlying experiment remains the actual one-copy physical fold and actual complete-component source prior. No independent q/r geometry is substituted after averaging over the physical disagreement set. The resulting measure is source weighted and normalized within the marked component; it is not a full-cluster volume measure, a complete FK configuration limit or a bulk spin field.

FCS's original plane response remains the difference between deletion loss and compensation from the actual positive reflection edges. Neither the geometric variance nor its square root is compared to that difference or to a pivotal response. No Gaussian spin-field branch is excluded, and the geometric non-determinism theorem is not promoted to evidence proving the original spin-field non-Gaussian target.

The original same fixed pure-power normalization and exponent for every real mesh, a non-Gaussian \({\cal S}'\) limit, all real Schwartz mixed moments, full OS/clustering, smooth separated kernels, normalized Riesz two-point law and complete finite-image Möbius/SCT covariance remain **OPEN**. H2 itself remains an unproved input.

## 5. Actual reading, exact old sources and the completed MSC review

The FCS/FSC/BS/PK readings in the following table were completed during MSC formation, not newly claimed as full independent MSIL source reviews. Their cached byte identities were then recomputed and matched through read-only GitHub path queries at immutable commit **8897389c4e1ba1f33a049bcbfcd231d00ff4c590**. Those first-line metadata queries bound the source identity; the mathematical readings were the actual full or explicitly sectional local text. No fresh remote retrieval is claimed for this MSIL handoff.

| Source | Actual reading and identity |
| --- | --- |
| [FCS019 main](../work/folded-cluster-source-law.md) | Complete eight sections, FCS1–37 and all proofs; **37,217 B / 422 LF**, blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, SHA-256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**. Actual marked source, global denominator, complete-component mass one, repeated marks, outer-volume order and deletion/compensation scope. |
| [FCS019 review](../work/review-folded-cluster-source-law.md) | Complete sixteen sections; **31,378 B / 191 LF**, blob **0a83c267d18bdbc3d37c4587a95098a71feafd70**, SHA-256 **5138e37f8dd9b544ca5e2ab0b8623b95a4cafa78384a1c941bf4b50b28854c7d**. Historical audit_geometry review, not an MSIL vote. |
| [FCS019 final handoff](folded-cluster-source-law.md) | Complete six sections including the old author's acceptance; **15,034 B / 97 LF**, blob **219997d17c91841e126631146b33494f38429536**, SHA-256 **321cb2eea1797b9028e6f8a0cb436f9850437d8b5c3081150ef15a54a6e52f8b**. Reading the provenance did not establish reading of every external source it names. |
| [FSC017 main](../work/folded-sector-completion.md) | Complete six sections and every proof; **22,279 B / 232 LF**, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**, SHA-256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**. Actual conditional product, canonical free FK laws, finite complete components and fair-coloring reconstruction. |
| [BS010 main](../work/boundary-screening.md) | Lines **1–226**, complete §§1–5; **28,267 B / 359 LF**, blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, SHA-256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**. Exact H2 and BS16 envelope interface. The off-diagonal and plane covariance proofs were read, but their estimates are not new premises of MSIL-A. |
| [PK013 main](../work/positive-kernel.md) | Lines **1–111**, complete §§1–2; **35,888 B / 605 LF**, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**. Fixed normalization and H2/G distinction; later Gaussian conditional-kernel conclusions are not used. |
| [MSC021 main](../work/marked-source-capacity.md) | Coauthored and actually completely read back: eight sections, MSC1–30, the unnumbered endpoint estimate and all proofs; **29,176 B / 372 LF**, blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, SHA-256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**. MSC7 supplies the prior source calibration. The deterministic covering lemma MSC26–28 is used for MSIL33; no MSC lattice energy estimate is used for MSIL27–31. Lines **250–340**, including the complete deterministic proof, were actually reread during v2 formation. This frozen body's identity was rechecked during both MSIL author stages. |

During MSIL formation, peer032 delivered the formally frozen [MSC021 noncontributor review](../work/review-marked-source-capacity.md), **20,205 B / 215 LF**, blob **afa0b21b29d98da4a4209cf5da611d6b728b294a**, SHA-256 **c0ef610d82b79c0222b8c5c9a3cf10f5acc4152fe8c6f01037b2c284ba92ecb8**. MSIL author work paused to prioritize that review. audit_020 recomputed the byte identity and actually read all eleven sections, lines **1–215**, including all calculations, source-reading boundaries and role disclosures. After complete reading a separate clock call returned **2026-10-12 16:26:25 UTC**; the subsequent append-only acceptance record explicitly distinguishes that observation from an exact acceptance timestamp.

The author accepted **PASS/no required changes without reservation**, then appended only §9 of [MSC's handoff](marked-source-capacity.md) and actually read back the entire final nine-section handoff, **19,236 B / 134 LF**, blob **e297eec7197fa5f7d755c613ac6ae8d6d3de37a3**, SHA-256 **b336b5ee4087422f8da146cd05c91464af3e0e00d196421e0aa3801ba2a7bb07**. The historical pre-review handoff, **16,066 B / 120 LF**, blob **2ea60e71916f6c8c0f8b6d875d28a8e908d59717**, remains its unchanged prefix. Both MSC main and review were rechecked unchanged. The completed acceptance was reported to root and peer032. This is an MSC event only: the review expressly excludes the deferred continuum intensity/non-determinism extension and does not certify MSIL.

No new external mathematical theorem is imported by MSIL. MSC's classical energy/capacity/dimension source, Mörters–Peres's author-hosted *Brownian Motion*, remains credited through MSC's precise actual original-PDF readings and its explicit proof. This MSIL task does not claim a fresh book reading, a whole-book audit or a new converse Frostman, Brownian hitting, Green-function or electrical-capacity theorem. Reading peer032's source table is not counted as new primary-source reading by the author. The complete root rules and own original problem had already been read; AGENTS2.md was not read.

## 6. Formation and mathematical contributor boundary

While MSC was still unfrozen, Lacia proposed exact continuum second intensity from the finite FCS cancellation, its first marginal and a small smooth ball whose variance is positive. That extension was expressly deferred so that MSC021's object remained capacity and finite-energy geometry. After MSC's formal author freeze, Lacia authorized these two separate MSIL022 paths and requested a complete new author object. No MSC proof or prospective review was edited to insert the extension.

audit_020 supplied the complete MSIL plan, checked that H2 and fixed mass one suffice for all continuous pair tests, developed the explicit smooth finite-partition argument and Borel identification, and wrote the local variance proof with its constants and full-real-mesh fixed-test consequence. Lacia confirmed the H2-only versus inherited-envelope distinction and required that the first two average measures not be promoted to full-law uniqueness. Both **root / Lacia and audit_020** contributed mathematically.

The complete **historical v1** author object was frozen as follows:

| v1 file | Exact historical identity |
| --- | --- |
| Main | **23,908 B / 354 LF**, blob **47c0a11b619a9860176b25d1927d6c220b5c58bf**, SHA-256 **25038291ecd7b15a1bd7acd3342ccdf1ad73308317623f9d28eb96984fe5a4c7**. |
| Handoff | **19,631 B / 149 LF**, blob **ad3aacbaee18d51779e09190b320d18689d068ba**, SHA-256 **2b8a4122955afb6a8f5fed365352b502f5cb4f08df59e54901a798a79f06f4f9**. |

audit_020 actually read both v1 files in full before reporting those identities; a separate clock after both readings returned **2026-10-12 16:30:45 UTC**. Lacia subsequently reported actual complete v1 reading of main **1–180 and 181–354**, and handoff **1–75 and 76–149**, with no issue found in the existing argument. That is a contributor's completed reading, not a noncontributor vote. No new MSIL independent review had begun when Lacia authorized the v2 expansion.

The v2 proposal came from Lacia: use the already identified Borel pair measure to compute expected energies with infinity allowed, prove the exact expectation threshold, derive non-atomicity from zero diagonal mass, and use only the deterministic MSC lemma for the H2-only dimension lower bound. audit_020 checked the complete nonnegative truncation/Tonelli argument, supplied the fixed-ball pointwise kernel estimate and both radial divergence calculations, and wrote the full new theorem and same-law conclusions. The author reread MSC lines 250–340 to identify the precise deterministic proof being cited. Both **root / Lacia and audit_020** remain mathematical contributors to v2.

The v1 section that invoked MSC-C in its explicit H2-plus-envelope scope is superseded by the complete direct limit argument in v2 §6. That supersession does not change the historical MSC result, rewrite the old v1 reading record, or supply a new independent approval. All summaries, numbered references, source interfaces and scope statements in this handoff describe v2 unless explicitly labeled historical v1. The new review must cover the entire v2 object, not only the added equations or a patch.

The author's earlier FPO020 independent review and 020 assembly scope check have different frozen objects. The completed MSC author acceptance is also a separate role. Neither those historical activities nor any old FCS review can supply this manuscript's noncontributor vote. The new reviewer must disclose any prior contribution to relevant premises while independently checking this entire new object. No blind-review claim is made.

## 7. Requested complete new noncontributor review

The review object is the exact full main bound in §1 and this complete handoff. The review should check all numbered and unnumbered material, particularly:

- The actual physical folded law, fixed nonnegative source, complete finite component, retained global \(z_a\), source portion and activity of repeated marks.
- The exact finite pair measure, the cancellation of \(W_{a,C}^2\), and the distinction between a fixed source and signed tests under that same source law.
- The four-term reflected covariance expansion, factor \(1/2\), fixed H2 normalization and strict positivity and finiteness of \(z\).
- The finite smooth-partition approximation, both probability masses, and the all-real-mesh continuous-test passage under H2 alone.
- The bounded continuity of product-measure evaluation on \({\cal P}(K)\), arbitrary weak-law subsequences, Borel moment-measure identification and absence of an unproved pathwise coupling or full-law uniqueness.
- The first-density row bound, exact covariance form, local Riesz power \(r^{6-2\Delta}\), reflected \(O(r^6)\) term, mean-square bound, strict positive variance and order of fixing \(r\) before varying \(a\).
- The fact that all limiting laws share one fixed smooth non-determinism witness and that the finite-mesh variance converges along all real meshes, without a shrinking-ball or response-floor claim.
- The extended-value expected-energy identity from the Borel pair measure, bounded truncation and monotone convergence, with no presumption of finite expectation.
- The finite-side radial bound, the positive-source-ball pointwise lower bound, the exact endpoint logarithmic divergence and the higher-exponent divergence without subtracting divergent integrals.
- The zero-diagonal-mass proof of non-atomicity; the common rational-exponent event; and the deterministic MSC covering lemma's precise role in the H2-only support-dimension lower bound.
- The distinction between infinite expected energy and almost-sure infinite energy, absence of a dimension upper bound or full-law uniqueness, and retention of MSC's old H2-plus-envelope finite-mesh scope.
- The source-marked geometric object, still-subtracted positive compensation, lack of q/r geometric independence and continued OPEN status of the original non-Gaussian spin-field conjunction.
- Exact source identities, actual read domains, completed MSC chronology, historical v1 freeze and actual root reading, substantive v2 supersession and the distinction between the two contributors, previous reviewers and the prospective new review.

No mathematical program or old checker exists to rerun for this note. If a mathematical correction is needed, the frozen passage and issue should be identified before an author amendment. The requested review is of the complete object, not merely of the highlighted intensity formula or the small-ball estimate.

## 8. File, freeze and publication scope

The MSIL author task creates and amends only **work/marked-source-limit-intensity.md** and **msg/marked-source-limit-intensity.md** in the own unit. During v1 formation, the separately authorized MSC event appended its completed acceptance only to the existing MSC handoff. **No MSC file is changed for v2**; MSC main/review, all 020 files, other units, root/shared files and original inputs remain untouched by this expansion. The separately forming MIO candidate was not opened or contributed to. All Python invocations used **uv run** for byte/LF/SHA-256/Git-blob metadata only. No mathematical program, simulation, enumeration, CAS, formal checker or old test was run.

No Git commit, push, ref update, remote publication or Forum action was performed by this branch. Formal **v2** author freeze identities for the two complete files are to be reported only after the complete handoff readback. Root coordinates a new noncontributor review of the entire v2 and any later adoption. No prospective MSIL review, author acceptance or publication is pre-recorded.

## 9. Completed full-review reading and author acceptance

Peer032 delivered the frozen [complete MSIL022 v2 noncontributor review](../work/review-marked-source-limit-intensity.md): **25,281 B / 222 LF**, blob **f445530590561444b94f858061ee716d50fa97b8**, SHA-256 **2db0f26527744b1553f8cbb97310d01eacbb61585732f6a5a65c2f31f1b7a949**. The review has thirteen sections and concludes **PASS, no required changes**. Its complete-object coverage is the v2 main, **30,560 B / 454 LF**, blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**, SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**, and the historical pre-review handoff, **26,016 B / 189 LF**, blob **fd89e2589de827786c4e36f689905d1135e687b7**, SHA-256 **cef1b6f595958bb30f1c8efc7dab11bf835823fe4513591973be65bf0bdfc83d**. All three identities were actually recomputed and matched before acceptance.

audit_020 actually read the entire frozen review, lines **1–112 and 113–222**, including every calculation, all thirteen sections, source-reading scopes, contributor disclosures, historical v1/v2 boundaries and final limitations. After that complete reading a separate clock call returned **2026-10-12 17:01:03 UTC**. The author then accepted the review without reservation and recorded that completed acceptance here. This is an observation after the completed reading, not an assertion that the acceptance action itself occurred at that exact timestamp.

The acceptance includes the exact actual FCS complete-component source law and global denominator; repeated-mark activity and full pair mass one; the two reflected factors of one half and absence of an extra limiting factor of c squared; the finite smooth-partition argument; and H2 alone as sufficient input for the all-real-mesh pair and marginal intensity limits. It also includes the Borel moment-measure identification for any fixed subsequential law and the one fixed smooth small-ball witness whose variance is positive for every such law, with the finite-mesh variance tending to that same positive number along all real meshes.

The author also accepts the complete v2 energy audit: nonnegative truncation and Tonelli allow infinite values; the exact expected-energy threshold is finite for every strict exponent below **3 − 2 Delta** and infinite at and above it; the endpoint uses its own radial lower bound. Zero diagonal intensity gives simultaneous absence of atoms. The deterministic MSC26–28 covering lemma, on the same law's common rational-exponent event, gives the support-dimension lower bound. This new limit argument uses H2 alone, while the frozen historical MSC finite-mesh capacity and endpoint statements retain their own H2-plus-envelope scope.

All limitations in the review are accepted. Infinite expected energy is not promoted to almost-sure infinite energy, a dimension upper bound or exact dimension. Shared first two average measures do not identify a unique full law. The non-deterministic source-marked probability measure is not the spin field, a full-cluster volume limit or an independent q/r geometric pair. No original deletion-minus-positive-compensation response floor, Gaussian contradiction, H2 proof or complete original conformal-limit result follows. The original problem remains **OPEN**.

The reviewer is a noncontributor to both MSIL author versions, with its earlier MSC review and separate MIO/DBM/CWR/FQE roles openly disclosed. Reading that source table does not add primary-source readings by audit_020 or create a second MSIL vote. The author's separate complete MIO review is a different object and supplies no acceptance evidence for this MSIL result. Root and audit_020 remain the two mathematical contributors; this acceptance does not change those roles.

Only this completed §9 is appended. The exact pre-review handoff remains the unchanged prefix, and the frozen MSIL main and review are preserved. The final handoff will be actually read back and its identity reported after that action; no self-referential hash or future publication is recorded here. This author acceptance involved no mathematical program, checker, simulation, remote write or Forum action.
