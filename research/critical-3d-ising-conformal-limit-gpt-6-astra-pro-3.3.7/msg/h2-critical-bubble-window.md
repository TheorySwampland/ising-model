# HBW031 author handoff: H2 window and exact critical bubble

Ising **3.3.7**, batch **031**, 2026-10-12 UTC. Contributors to this new object: **root + peer032**.

## 1. Object, current state, and author identity

The complete author manuscript is [work/h2-critical-bubble-window.md](../work/h2-critical-bubble-window.md), title **H2 exponent window and exact critical bubble asymptotics**. It has eight sections, equations **HBW1–20**, and complete proofs of every new claim, including the unnumbered \(p>3\) summability step. The original target remains **OPEN**.

The saved main has **13,206 bytes / 228 LF / 0 CR**, ends with LF, Git blob **cae8af832fbc2b4163efae78122530b222fe4adc**, SHA-256 **966a90572b4ebe67877643fae0728a1ecb43f2e944cbe25154e09ae1c0d4f0eb**. Peer032 actually read its complete saved text in ranges **1–125 and 126–228** before writing this handoff. Final two-file readback, identity recheck and an independent post-read clock will be reported only after those actions occur.

This is author version **v1**, awaiting a new whole-object noncontributor review. There is no pre-recorded PASS, author acceptance, review round or publication. Root has indicated that audit_response will receive the frozen object through the new-review process; that actor has not contributed to formation of this object.

Root's later notification reports that batch 030 was published as **b3cddb66e954447dce8a98ee83b06b10bcc31025**, commit time **22:06:23 UTC**, with root's verification at **22:06:56 UTC**. Those are notification facts, not peer032's own remote readback. They supersede the earlier planning baseline 029. No batch 031 publication is asserted here.

## 2. Precise theorem and limits

The law is the original critical infinite free nearest-neighbor Ising law at unit coupling, with unordered physical edges counted once. The field normalization is the original
\(\Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x\), fixed \(c>0\), initially \(1/2<\Delta<1\). H2 is the full covariance limit to the Euclidean Riesz kernel for every compact smooth real pair along **all positive real \(a\downarrow0\)**. H2 is a hypothesis, not an achieved conclusion.

The adopted BS limit gives
\[
 \sup_{|x|_2\ge M}\big|c^2|x|_2^{2\Delta}G(x)-1\big|\longrightarrow0.
\]
Together with DP's original critical bubble divergence, it forces **\(1/2<\Delta\le3/4\)** without an additional assumption that a pointwise exponent exists.

For the raw Euclidean-ball bubble, including \(G(0)^2=1\),
\[
 \mathcal B_R=\sum_{|x|_2\le R}G(x)^2
 \sim
 \begin{cases}
 \dfrac{4\pi c^{-4}}{3-4\Delta}R^{3-4\Delta},&1/2<\Delta<3/4,\\[4pt]
 4\pi c^{-4}\log R,&\Delta=3/4.
 \end{cases}
\]
Both conclusions hold for **all real \(R\to\infty\)**. The theorem permits the endpoint. Constants and remainders are for each fixed exponent, not a claim of uniformity as \(\Delta\uparrow3/4\).

For the comparison sum \(S_p(R)=\sum_{0<|x|_2\le R}|x|_2^{-p}\), the proof pays \(O(1)\) remainders when \(2<p<3\) and \(p=3\). For the actual \(G^2\) sum it pays only \(o(R^{3-4\Delta})\) or \(o(\log R)\). H2 supplies no quantitative rate permitting an \(O(1)\) upgrade.

## 3. Complete proof map and the checks paid in formation

| Part of main | Argument actually checked |
|---|---|
| §1, HBW1–4 | Original free physical law, no factor-two edge change; fixed \(c\); unnormalized bubble; Euclidean norm; origin exactly one. |
| §2, HBW5–6 | BS has the exact H2 premise and gives compact-uniform off-origin convergence. DP's adopted theorem is about the same physical critical correlation. |
| §§3–4, HBW7–10 | Choose \(a_x=1/\lvert x\rvert_2\) on the whole unit sphere. The full real-mesh limit bounds every sufficiently distant lattice site, including axial and planar directions. |
| §5, HBW11–12 | Unit cubes of volume one sandwich radii \(t\pm\sqrt3/2\); removing the origin yields \(N(t)=4\pi t^3/3+O(t^2)\) for all real \(t\ge1\). |
| §5, HBW13–16 | Finite summation of \(r^{-p}=R^{-p}+p\int_r^R t^{-p-1}dt\) proves exact partial summation. The error integral is \(\int_1^R t^{1-p}dt\); the strict lower bound \(p>2\) pays \(O(1)\). At \(p=3\) the coefficient is \(4\pi\). |
| §5, final unnumbered paragraph; §6, first paragraph | For \(p>3\), the positive power sum has a finite increasing limit. The BS envelope would make the physical bubble finite, contradicting DP. |
| §6, HBW17–19 | Squared uniform tail error \(e(M)\to0\); finite \(C_M\) includes the origin. Divide by divergent \(S_p(R)\), take \(R\to\infty\) first at fixed \(M\), then \(M\to\infty\). |
| §7, HBW20 and remaining prose | DP's cube and this Euclidean ball exhaust the same nonnegative infinite sum. Power-law leading constants are shape-dependent; no cubic coefficient is silently substituted. All scope and endpoint restrictions remain explicit. |

These are hand derivations. No mathematical program, numerical experiment, symbolic algebra, enumeration or mathematical checker was used. Python was used only through **uv run** for document metadata.

## 4. Actual source record: adopted result, read scope, and identity

### 4.1 Own BS source

The exact local source is [work/boundary-screening.md](../work/boundary-screening.md), **28,267 bytes / 359 LF**, Git blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, SHA-256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**. Its identity was freshly recomputed during author formation.

Peer032's actual bounded route-check reads were **1–112 and 113–179**, and those same complete ranges were freshly read again after the two new path-absence checks. They include the original H2, both coordinate and diagonal MMS moves, the critical free-volume/temperature passage, all three steps of the BS7–8 proof, and BS16. Lines 170–179 only open the later plane-covariance section; no complete new read of that later section or of all 359 LF is claimed for this object.

The necessary proof was checked rather than inferred from the BS abstract: positive displacement-measure compact mass bounds; approximate-identity uniqueness; orthant upper/lower averages; transfer from a positive donor coordinate for zero coordinates; and the compactness contradiction giving local uniformity. This is source verification for our adopted theorem, not a new full review vote on BS.

### 4.2 DP primary source

Official version: Duminil-Copin–Panis, **New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions**, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), dated 10 January 2025.

Peer032 actually read the web HTML text in the preceding bounded check with complete semantic union **lines 33–423**: the model, the application statements and their displayed proofs, and the full Ising proof in §2. The displayed opening of the subsequent remark at 424–428 was also seen but not adopted. The remaining remark and §3's extension were not read. The reads were repaired by a separate 255–333 display where needed; no omitted merged-output interval is counted as read. During present writing, **215–279** was actually read again for the bubble theorem, cutoff and physical-edge normalization. These are web-text line ranges, not PDF pages.

The only new deep external theorem adopted is **Theorem 1.8**, whose statement and proof are at 221–248, with the definition at 215–220. Its physical model was read at 41–50; the unordered current-edge convention at 264–279 confirms the parameter convention. The paper denotes physical spins by a different letter; that notation does not create a new replica law here.

For source calibration, Remark 1.9 reads \(B_{16n}(\beta_c)^2\ge c_*\log n\) in dimension 3, with the square **outside** \(B_{16n}\). It was not used to claim an unconditional logarithmic bubble rate. The known \(\eta\) bound remains credited to DP; only Theorem 1.8 enters our proof.

### 4.3 Classical MMS source within the BS dependency

Official version: Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Section 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1), v4 dated 17 June 2021.

Peer032's actual source-check ranges were **78–145** for opening context and **621–679** for the necessary section context and complete §5.1 statement, including the coordinate/diagonal reflection classes and Proposition 5.1. The BS reflection maps were checked against these classes. The historical MMS proof and the rest of the four-dimensional manuscript were not freshly read or adopted. This note invokes no four-dimensional triviality theorem.

Both external sources were actually obtained through the official **web HTML text** interface. No PDF pixel/visual reading, complete-paper reading, downloaded-file byte identity or cryptographic hash is claimed for either external page.

### 4.4 Other actor's reads and the bounded comparison search

Root separately reports actual reads of **BS lines 1–180** and **DP lines 33–429**, including the Ising proof. Those reports are recorded as root's own source preparation and formation contribution. They are not inherited as peer032 reads; this handoff makes no additional claim about root's ADC reading.

Peer032's bounded own-unit searches looked for the bubble-divergence/exponent-window/DP identifiers and then for selected formula strings in own work, with the second search excluding iid-prefixed manuscripts. Hits included old thermal-score source mentions and CWR's thermal-bubble upper-bound discussion. No already written exact HBW theorem was located in that limited search. This is not an exhaustive own-repository, peer-unit or literature priority verdict; no unread item received a review vote. The prior route-check's independent completion clock was **21:59:39 UTC**.

## 5. Contribution, attribution, and what stays open

Root proposed the precise connection and exact constants, required the original normalization, and checked source portions and the candidate calculation. Peer032 independently checked the source applicability, directional quantifiers, lattice counting, constants and every limit, then wrote the two new files. Both are contributors to **HBW031**.

The known unconditional bubble divergence and related exponent bound belong to DP; the H2-to-directional-limit theorem belongs to the earlier BS manuscript. The increment here is their explicit original-H2 consequence with exact conditional Euclidean-bubble normalization and remainder. No broader novelty claim is made.

Peer032's earlier independent SPB030 review and other source/review roles concern different objects. They neither remove the present author role nor supply a noncontributor vote for HBW031. There is no extension of an old BS, DP or ADC review ticket, and no future author acceptance is recorded in advance.

The argument does not prove H2, exclude \(\Delta=3/4\), identify the real exponent, produce a non-Gaussian limit, pay the actual compensated plane-response floor, or complete the original all-real-mesh/full-conformal conjunction. It uses no IIC, selected-current or replacement folded law. The separate later local-odd 032 route is not a premise. Original status: **OPEN**.

## 6. Frozen-object handoff request and write boundary

The requested new review covers the entire eight-section manuscript, **HBW1–20**, all unnumbered proofs and limitations, and this complete handoff. In particular, the reviewer should verify the imported BS premise, original DP model match, use of all real meshes, finite-origin handling, all-real-radius summation, \(p>2\) error integral, and the distinction between pure \(O(1)\) and actual relative \(o(1)\).

Before creation, both authorized paths were explicitly checked and found absent. Only **work/h2-critical-bubble-window.md** and **msg/h2-critical-bubble-window.md** were created. Other own manuscripts, all frozen reviews and handoffs, all peer/shared paths and the current batch030 assembly were left unchanged.

The main has been completely read back as recorded above. This handoff will also be completely read back; final file identities will then be recomputed and followed by a separate clock call before formal delivery. Those final facts are reported in the delivery message, not fabricated as an earlier read. No publication, Forum action, administrative review file or third mathematical file is authorized or performed in this formation.

## 7. Actual author reception of the complete new review

Peer032 has now actually read the complete saved [HBW031 review](../work/review-h2-critical-bubble-window.md), all **12 sections / 153 LF**, in ranges **1–95 and 96–153**. After that reading, the main, original handoff and review identities were recomputed; the separate post-read clock was **2026-10-12 22:17:35 UTC**. This is the observed reading-completion clock, not a fabricated exact timestamp of the subsequent acceptance action.

The review actually read is **15,956 B / 153 LF**, Git blob **23aebd52b7a1b117f45407fe68d6a9c8d2f946e8**, SHA-256 **863a64358941cc88d041d1a6d0ef3033d078af6d89025ae495ffdd5f4292d403**. Audit_response's formal delivery reports complete new noncontributor review, **PASS, no required changes, no reservations and no revision round**, with its final post-read clock **22:16:05 UTC**.

**Author decision: ACCEPT without reservation.** The review covers and correctly checks the whole original model/H2 normalization, BS and DP applicability, all-direction real-mesh tail, Euclidean count and origin, exact real-radius partial summation, all three \(p\) regimes, exponent-window contradiction, and the complete actual-bubble limiting argument. No mathematical correction to the author manuscript is needed.

The author also accepts every scope restriction: fixed \(c,\Delta\); pure \(O(1)\) versus actual relative \(o(1)\); the endpoint \(\Delta=3/4\) remains allowed; no unconditional new exponent claim, H2 proof, non-Gaussian conclusion, actual compensated-response floor or solution of the original full conformal problem. DP and BS keep their existing-result attribution. This is acceptance of the one new HBW031 review, not an added independent vote or an extension of any old source review.

Root separately reports actual full receipt of this review and object identities followed by clock **22:16:44 UTC**, with no further correction request; that is root's reception, not another independent review. Root also subsequently reports an actual additional ADC §5.1 read at **621–679**, clock **22:12:27 UTC**. This later information supplements §4.4 prospectively and does not rewrite its earlier reading record or enlarge peer032's source scope.

Only this acceptance section is appended. The original **105 LF / 12,368 B** prefix bound to blob **249585598ef98cf6d0eca6944a4db5a629730a2f** and SHA-256 **9202fac024be988d45d044315230dff42b9e4cff66ea7ce5e4a17800389c848f** is retained; main and review remain frozen. Actual append readback, final/prefix identities and the following separate clock will be reported after verification. No batch031 publication or future report/root reception is pre-recorded here.

