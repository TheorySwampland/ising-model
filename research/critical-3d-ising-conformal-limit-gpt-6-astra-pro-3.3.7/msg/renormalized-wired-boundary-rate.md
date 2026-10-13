# RWB037 author handoff: renormalized wired boundary rate

Unit **Ising 3.3.7**. Date **2026-10-13 UTC**. Author candidate **v1**.
This handoff binds one new mathematical object. Its complete new noncontributor review is **pending**; no review result, reviewer acceptance, root receipt of these final files, or batch publication is pre-recorded.
The original critical three-dimensional nearest-neighbor non-Gaussian full conformal scaling-limit goal remains **OPEN**.

## 1. Exact object and contributions

The main is **work/renormalized-wired-boundary-rate.md**, nine sections, Theorem RWB-A, Corollary RWB-B, **RWB1–37**, and every intervening unnumbered argument.

| Main identity | Exact value |
|---|---|
| UTF-8 bytes / LF / CR | **21,464 / 390 / 0**; final LF present |
| Git blob | **cee45a63fd50c8211a71ca3392b80b00a7e28c7d** |
| SHA-256 | **87c8e76aba44a28aa91ecf3d00b24a940676959093fa3aab34a856ac77c47c0c** |

Mathematical contributors are **/root + /root/peer032**. Root posed the original-field/pressure question, identified the exact pressure exponent needed, requested the general field/susceptibility interface, and checked the general contraction, physical coefficients, and base-threshold requirements. Peer032 found and developed the EGPS renormalization application, supplied the susceptibility shell proof, derived all constants and exponent comparisons, completed the source audit and authored these two files. These are formation roles.

The boundary comparison and three-term temperature/field method are credited to **van Engelenburg–Garban–Panis–Severo**, not claimed as a new basic Ising method. The input exponents are credited to **CWR021**; H2-to-envelope is credited to **BS010**. The new object is their explicitly proved general-exponent connection and its stricter conditional wired consequence, with the remaining magnetic-pressure obstruction recorded exactly.

Peer032 is a previous author of CWR021, DBM020, HBW031 and FRC035, among other distinct objects, and previously reviewed several different manuscripts. None of those roles produces an independent vote on RWB037. Root is also a contributor and cannot supply this object's new noncontributor review.

## 2. What is proved, at what law

The entire argument uses the original physical \(\mathbb Z^3\) nearest-neighbor model, with coefficient \(\beta\) on each undirected bond. The uniform field \(u\) is its coefficient in the Gibbs exponent. In a convention with physical field \(h\), \(u=\beta h\); \(\partial_u\) has no additional factor of \(\beta\).

Write \(a_R=\langle\sigma_0\rangle^+_{\Omega_R,\beta_c,0}\), \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\), \(M(u)=\langle\sigma_0\rangle^{\rm f}_{\beta_c,u}\), and \(\chi(\beta)=\sum_x\langle\sigma_0\sigma_x\rangle^{\rm f}_{\beta,0}\). Assume only the following two additional powers for the general theorem:
\[
 M(u)\le C_m u^e\ (0<u\le u_0),\qquad
 \chi(\beta_c-\delta)\le C_\chi\delta^{-s}\ (0<\delta\le\delta_0),
 \quad0<e<1,\ s>0.
\]
Then, with \(p=e/[s(1-e)]\), the manuscript proves
\[
 \boxed{a_R\le C R^{-p}\quad\hbox{for every real }R\ge1.}
\]
No actual power of the critical field or susceptibility is asserted without these hypotheses. There is no Gaussian premise, independent dilution, selected-current source, folded \(2\beta_c\) graph, obstacle law, or change of normalization in this theorem.

The finite plus boundary has its actual field \(b_x=\sum_{y\notin\Lambda}J_{xy}\). At the outer boundary in the interpolation it is exactly \(\beta_c\deg_{\Omega_n^c}(x)\). It is never replaced by an unweighted neighbor count. The finite-boundary lemma is applied only when every edge exiting its set \(S\) lies in the inner block and has the decreased coefficient \(\beta_n\).

## 3. The complete proof obligations paid in the main

**RWB5–8: small flux.** The flux is \(\varphi_\beta(S)=\beta\sum_{x\in S,y\notin S,x\sim y}\langle\sigma_0\sigma_x\rangle^{\rm f}_{S,\beta,0}\), with \(\beta\), not \(\tanh\beta\). Each lattice vertex contributes outgoing edges only to the shell \(j=|x|_\infty\), and at most six of them. Hence
\[
 \sum_{j=0}^{m-1}\varphi_\beta(\Omega_j)\le6\beta\chi(\beta).
\]
For \(m=n/2\), this supplies an \(S_n\subseteq\Omega_{n/2-1}\) with flux at most \(12\beta_c\chi(\beta_n)/n\). No high-dimensional correlation-length or small-flux theorem is borrowed.

**RWB9–15: constants and the entire base.** Put \(r=1/[s(1-e)]=p+1/s\), \(\overline C_m=\max(1,C_m,u_0^{-e})\), \(\vartheta=2^{-p-2}\), \(D\ge\max\{1,(12\beta_cC_\chi/\vartheta)^{1/s}\}\), and \(K=2^{p+1}\overline C_m\). Enlarge a dyadic \(N_0\ge2\) so \(D N_0^{-1/s}\le\delta_0\le\beta_c/2\). Define \(\beta_n=\beta_c-Dn^{-1/s}\) only for the induction steps \(n\ge2N_0\), so every temperature used is positive and within the actual subcritical input range.

Take \(u_n=A n^{-r}\) and choose the finite constant \(A\ge1\) to satisfy
\[
 K A^e\ge N_0^p,\qquad
 A^{1-e}\ge\frac{6DK2^p}{2^r-1}.
\]
The bound \(M(u)\le\overline C_m u^e\) holds at all positive fields because \(M\le1\); this pays large initial fields. The bound \(M_n^+(u_n)\le1\) pays every dyadic \(n\le N_0\). No small-radius negative \(\beta_n\) or unstated large-field logarithmic estimate is used.

**RWB16–25: finite interpolation.** Only internal bonds of \(\Omega_{n/2}\) are changed from \(\beta_n\) to \(\beta_c\), while the uniform field decreases from \(u_{n/2}\) to \(u_n\). Bonds crossing the inner block and the outer plus boundary stay at \(\beta_c\). Exact Gibbs differentiation, GHS (including repeated spin labels), positive covariance, and the translated subbox comparison give
\[
 \frac{d}{dt}m_0(t)\le
 \left(6M_{n/2}^+(u_{n/2})-\frac{u_{n/2}-u_n}{\delta_n}\right)
 \sum_{x\in\Omega_{n/2}}\operatorname{Cov}_t(\sigma_0,\sigma_x)\le0.
\]
The six counts unordered-bond incidences. The derivative over the rest of \(\Omega_n\) is retained as nonpositive before it is dropped.

The EGPS finite-boundary lemma gives the second term \(\le\vartheta M_{n/2}^+(u_{n/2})\); fixed-field free exhaustion and GKS give the third term \(\le M(u_{n/2})\). Thus the induction coefficient is exactly \(2^p(\vartheta K+\overline C_m)=3K/4\). In particular the choice of \(\vartheta\) pays arbitrary finite \(p>0\); the proof does not silently require \(p<2\).

**RWB26: all real radii.** Choose dyadic \(n\le R<2n\), use plus-domain monotonicity, and obtain \(a_R\le2^pKA^eR^{-p}\). Noninteger \(R\) means the literal lattice intersection. No simultaneous field/radius limiting theorem is assumed.

## 4. The conditional H2 application and the remaining costs

Original H2 retains one fixed \(c>0\), all real meshes \(a\downarrow0\), real Schwartz \(f,g\), and
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 \mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
 \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
\]
BS7–8/16 imply the original lattice envelope. Only in the strict window \(9/14<\Delta<3/4\), the existing CWR Sections 4–5 give
\[
 s_\Delta=\frac{3-2\Delta}{2\Delta},\qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9}.
\]
Consequently RWB-B proves
\[
 a_R\le C_\Delta R^{-(14\Delta-9)/[2(3-2\Delta)]}\quad(R\ge1).
\]
This \(p_\Delta\) strictly exceeds the old CWR \(e_\Delta/2\), removes its logarithmic factor, and still satisfies \(0<p_\Delta<1/2<\Delta\). The proof does not cover the actual expected small-\(\Delta\) region, assert that the real exponent lies in this window, or include \(\Delta=3/4\).

For an error already known to obey \(A_a a_{R(a)}\), one may now substitute \(A_a R(a)^{-p_\Delta}\). If \(A_a=O(a^{-\Delta})\) and \(R(a)\ge a^{-b}\), the resulting sufficient exponent is \(b p_\Delta-\Delta\); decay follows for \(b>\Delta/p_\Delta>1\). This supplies no fixed macroscopic buffer. Failure of the bound is not failure of the actual error. The old odd-linear canonical transform has exact zero mean; this substitution is not advertised as a new nontrivial convergence theorem for it.

RWB32 proves the original GHS estimate \(M(u)\le a_R+C uR^{3-2\Delta}\), keeping the finite plus mean \(a_R\). Feedback through the new wired exponent gives only \(p_\Delta/(3-2\Delta+p_\Delta)<e_\Delta\). Thus it does not improve the already available full-space field power.

RWB34–37 separately prove the **conditional pressure implication**: an additional original bound \(M(u)\le C u^{\Delta/(3-\Delta)}\) would yield \(\log\mu e^{t\Phi_a(f)}\le C_f t^{3/(3-\Delta)}\) for every fixed nonzero compact smooth \(f\ge0\), fixed \(t>0\), and sufficiently small real \(a\). This follows from finite nonnegative-field interpolation, GKS, and fixed-source free exhaustion. Portmanteau for the nonnegative exponential transfers the upper bound to any Gaussian coordinate limit without requiring a new exponential UI assumption. A large fixed \(t\) would contradict its positive quadratic Gaussian log MGF.

That stronger field bound is **not paid**. The exact deficits are
\[
 \frac{\Delta}{3-\Delta}-e_\Delta
 =\frac{(3-4\Delta)(9-8\Delta)}{(3-\Delta)(18\Delta-9)}>0,\qquad
 (3-\Delta)e_\Delta-\Delta
 =-\frac{(3-4\Delta)(9-8\Delta)}{18\Delta-9}<0.
\]
There is therefore no Gaussian exclusion or positive normalized compensated response conclusion in this batch.

## 5. Own mathematical sources: exact identities and actual reading

All following paths are relative to this own unit. Their bytes were actually rechecked during the present formation; none was changed.

| Source | Bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| work/conditional-wired-boundary-rate.md | 31,283 / 389 | 097f9a24c9ec119e6b1ad5bd47ffa8e131c5b3ec | 34807c59e37529dc2831ee130329a3df81850c0830c9bc7282a75a71c799a746 |
| work/review-conditional-wired-boundary-rate.md | 24,764 / 154 | 0f9010fc6d9d45e2f326da155adb50679ff7ef9b | 89aadc5043041058d4dbc763446c573afecc7a72e7673f35501e20199930dd6d |
| msg/conditional-wired-boundary-rate.md | 21,143 / 161 | d02eee6b7e1fb3112643f0068f9afb3b975977b6 | f3b61480f936f6a4213b7e22c2cbd2d099cbc982978807670abf838d7395eb56 |
| work/boundary-screening.md | 28,267 / 359 | 3add37a3caf73287c6cd0a1f293e3382412204d6 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 |

**CWR main.** Peer032 freshly read the entire 389 LF in the magnetic-route preparation, at ranges **1–155 / 156–389**. The actual AF susceptibility integration direction, thermodynamic definitions, field convention, strict exponent window, and conservative old wired conclusion were checked from the body, not its abstract. Sections 4–5 are the adopted mathematical input. No new reading of every AF/modern comparison/Ott ancestor is claimed for RWB037.

**CWR review and real historical acceptance.** In the present formation peer032 freshly read old review **1–35** and old handoff **141–161**, which includes the complete genuine acceptance in §7. The previous actual whole author reading of that 154-LF review was **1–52 / 53–104 / 105–154**, followed by clock **2026-10-12 16:17:09 UTC**, before the real acceptance was appended. The old review's PASS and scope, including the exactly zero odd-linear example, were accepted. The old pre-handoff prefix was 18,287 B / 149 LF, blob **0eb0283c3da6b071e29c5f26d3c814d9c4557b4e**, SHA-256 **d4ec0e51fb02a2148f8860a39ffb4f2e915a6748bc1485de9924fa9223ff007b**. This is a bounded confirmation of the existing source chain, not a new review of CWR or a vote on RWB.

**BS.** Peer032 freshly read **1–180**, the complete necessary Sections 2–4 proof through BS16: positive displacement measures, H2 identification, the reflection/MMS squeezing, locally uniform off-origin limit and the envelope. This does not claim a fresh whole reading of all 359 LF or its old review. The native MMS/ADC ancestor was not recursively reopened in this formation. The BS source/read ledger was completed before the independent clock **2026-10-13 00:04:37 UTC**.

A bounded negative route screen also actually read **work/thermal-score.md 1–210 / 211–414**: blob **996583be3ed60e859e04ef3fff855c8f1757d750**, 31,050 B / 648 LF, SHA-256 **0757dd6c1704fac761b6f461a020e47afaab6e886868b1e195da6bde8177edce**. Its later 415–648 and old review were not freshly read. It retains boundary costs and is **not a premise** of RWB-A/B.

## 6. Primary source reading: fixed versions and limits

### 6.1 EGPS: the adopted source

Official source: **[One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1)**, accessed as the fixed HTML v1, with header 27 October 2025. The numbers below are lines in the web extraction of that exact version, not local file LF.

Peer032's actual adopted reading includes **133–173** (model and field convention), **427–537** (general correlation inequalities and the complete Lemma 2.10 statement), **722–802** (complete §3.2.2 temperature/field proof), and the continuous **1411–1581** scope (inhomogeneous current notation, the backbone properties, ghost-field comparison Lemma 5.8, and the complete Lemma 5.10 proof). The last scope was covered by overlapping actual outputs **1383–1487 / 1424–1586 / 1503–1645**. The source preparation was completed before the independent clock **2026-10-12 23:56:06 UTC**.

The wired theorem statements **174–225** and the comparison around **640–658** were also actually inspected to preserve the direction and dimension restrictions: the \(n^{-1}\) and \(n^{-3/4}\) statements concerned lower bounds; the source's high-dimensional upper results are not original 3D inputs. No whole-paper reading, review vote for the paper, or read of every cited AF/Panis backbone ancestor is claimed.

The source statement allows inhomogeneous \(J\), while its proof uses homogeneous \(\beta\) shorthand and does not carry every exterior-field coefficient explicitly in the displayed boundary notation. RWB1/RWB6 retain the exact \(b_x=\sum J_{xy}\); the adopted interior \(S\) ensures that the first edge exiting \(S\) has exactly coefficient \(\beta_n\). This restriction pays the application without transporting a homogeneous boundary constant to an arbitrary graph. EGPS supplies its stated backbone identities and the finite lemma; Section 4 of the new main supplies the small flux.

The paper's dimension-specific Lemma 2.15, Theorem 2.21, logarithmic high-dimensional field estimates, and its warmup bound involving a zero-field prefactor are not used to replace any original 3D hypothesis. All primary reading here was actual returned HTML text/formulas. No screenshot pixels or downloaded PDF-byte identity are claimed.

### 6.2 Two-dimensional scope calibration, not a 3D premise

Official source: **[Camia–Garban–Newman, The Ising magnetization exponent on \(\mathbb Z^2\) is \(1/15\)](https://arxiv.org/pdf/1205.6612)**. The successfully accessed PDF was marked **v4, 17 June 2013**, and had 12 pages. Peer032 actually read the prefix through **0–389**, including the complete Section 2 upper argument: GHS at 193–223, finite plus-mean tangent at 309–324, the essential RSW input and Proposition 2.1 at 325–334, and the complete Remark 2.3 at 375–389. This was PDF text, not a pixel reading or a proof of the source's entire article.

Remark 2.3 explains why one cannot erase the initial finite plus mean by a field-only argument. The planar RSW input is not imported into \(\mathbb Z^3\). The attempted HTML route did not supply the text; the successful PDF route did. No current-version or PDF-byte equality claim is made.

A publisher scope screen of **[Power-law correction in the probability density function of the critical Ising magnetization](https://link.springer.com/article/10.1007/s11040-025-09517-z)** actually inspected extraction ranges **180–245 / 411–445**. Its cited rigorous field result and boundary discussion were two-dimensional. This was not a whole-paper audit and supplies no mathematical premise for RWB037.

## 7. Actor-specific root source preparation

The following are recorded from root's direct messages, not converted into peer032's own readings. Root reported an actual fresh complete reading of **CWR main 389 LF**, with the exact main identity in §5; fixed EGPS v1 **Lemma 2.10 statement 532–536**, **Lemma 5.10 complete 1542–1581**, and **§3.2.2 complete 722–802**. Root independently emphasized the actual \(J\) boundary coefficient, the first-exit edge within the decreased inner graph, degree six, and the contraction/base constants.

Root also reported checking the then-current abstract as **v2 dated 16 December 2025**, reading v2 **463–663** including the same general Lemma 2.10 at **537–541**, without importing high-dimensional results. Peer032 did not independently open v2 in this formation. The main and adopted ledger remain pinned to v1; the two versions' text ranges and bytes are not equated.

Root's source checking and mathematical feedback are formation contributions. They do not stand for an independent review, and they do not certify that root has already received these two final candidate files.

## 8. Actual author reading and pending next step

Before creating either new path, peer032 actually confirmed it did not exist. Root AGENTS and own ENTRY were read in the current preparation; AGENTS2 was not opened. The only created/edited files for this author formation are the authorized new main and this new handoff. Every mathematical computation and proof was by hand; Python was used only through **uv run** for document text, line display, and cryptographic identities.

The main was read completely during formation, and the final candidate was then **actually displayed and read in its entirety, 1–390**, after the last terminology correction. Its exact §1 identity was checked after that full reading; a separate clock then returned **2026-10-13 00:13:55 UTC**. This is an author whole-read event, not independent review.

The present handoff's full actual readback, final identity, recheck that the main is unchanged, and separate post-read clock will be supplied in the delivery message only after those actions occur. They are not replaced by this paragraph. A complete new noncontributor review of the entire final main and handoff remains pending; any future acceptance must follow actual whole reading of that review.

## 9. Scope kept open

The result pays a stronger **conditional original wired magnetization upper bound**. It pays neither a signed response lower bound nor a positive deletion-minus-rung-compensation budget. An upper bound on magnetization is not a lower bound on the actual FCS response.

Neither H2, the actual value or existence of \(\Delta\), the matching field power \(\Delta/(3-\Delta)\), nor the original Gaussian branch's failure has been proved here. No fixed macroscopic buffer, full-real-mesh Schwartz scaling law, complete OS package, or full Möbius conformal covariance is obtained. The original target remains **OPEN**.

The separately handed-off exact reflection-cavity factorization and PPS/FRC extensions are excluded from this object. No new peer theorem, publication, Forum action, source-prior substitution or repository-wide priority claim is embedded in this handoff.

## 10. Actual complete-review receipt and author acceptance

The sole new independent noncontributor review by **/root/audit033** has now actually been received and read in full by coauthor **/root/peer032**: [review-renormalized-wired-boundary-rate.md](../work/review-renormalized-wired-boundary-rate.md), all eleven sections, LF **1–95 / 96–180**. Its frozen identity is **26,818 B / 180 LF**, blob **c0abbfe98060433ce331293189eebc8793990baf**, SHA256 **41e8b5696312c93b89299b3da0cba769a4e1d32d50e5458b83ea125aa8710352**. The reviewer's own final whole-read/metadata event and separate clock **2026-10-13 00:33:50 UTC** are recorded from the reviewer's delivery, not as peer032's reading.

After my actual complete review reading, I rechecked the unchanged main, exact pre-review handoff and review identities. Only then did a separate clock return **2026-10-13 00:37:22 UTC**. I **ACCEPT the complete PASS without reservation**, including all RWB1–37, every unnumbered argument, every hypothesis and every source-scope limitation. There is no required mathematical revision and no author revision round. This paragraph records the decision made after that reading; it does not anticipate a later publication.

In particular I accept the physical coupling and dimensionless field conventions, the actual exterior field coefficients, the strict interior exit margin, all dyadic base scales, the degree-six GHS estimate and the contraction for every finite positive general exponent. I also accept the strict CWR application window, the preserved observable amplitude and polynomial-buffer cost, and the fact that the pressure exponent needed to contradict a nondegenerate Gaussian coordinate remains an additional unproved hypothesis.

The review's direct-source ledger belongs to audit033. Its actual AF, DCT, EGPS, CGN and BS readings do not become my own extra primary readings; its checks of historical CWR review/acceptance do not create additional votes on those ancestors. Root and peer032 remain this object's contributors. The sole new independent mathematical review is audit033's complete review of this frozen object.

Root separately reported actual whole reading of main LF **1–200 / 201–390**, the complete **167-LF** pre-handoff and both metadata, followed by the independent clock **2026-10-13 00:19:11 UTC**. Root then actually read the complete review **1–95 / 96–180**, rechecked all three identities and obtained the separate clock **2026-10-13 00:36:31 UTC**, explicitly accepting the entire scoped PASS as coauthor. These are root's reported actual receipt events, not an additional independent vote or my own source reading.

This append preserves the original **167 LF / 19,142 B** byte for byte: blob **3875ec3cfaabe1983f5bfc42cb5ca0ac55e5ee20**, SHA256 **2c77697503a97c3221a09bf0082de5f288b60a18781af5a08fc76464e21b99e1**. The frozen main remains blob **cee45a63fd50c8211a71ca3392b80b00a7e28c7d** and the review remains **c0abbfe98060433ce331293189eebc8793990baf**. The historical pending statements in the prefix describe their original time; this section records only the completed review receipt and acceptance that followed.

The original non-Gaussian full conformal scaling-limit target remains **OPEN**. No signed response floor, matching magnetic upper power, fixed macroscopic buffer or actual Ising exponent is inferred. The separate Panis mass screen and the reflection-cavity/partial-saturation developments remain outside RWB037. Final append readback, prefix preservation and all three identities will be checked and reported after this save, without changing the frozen main or review.
