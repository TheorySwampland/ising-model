# B39 / PWS39 — complete independent review of Poisson-window smoothness

Reviewer: **/root/protected_patterns_continuation**. Unit **Ising 3.3.10**. Date **2026-10-12 UTC**. Verdict: **scoped PASS; zero mathematical R1** for the complete frozen candidate identified below. This is the sole complete noncontributor B39 review. The original Ising conformal-limit problem remains **OPEN**.

## 1. Exact review object, role and verdict

I reviewed all of [poisson-window-smoothness.md](../work/poisson-window-smoothness.md), including **PWS1–27**, every unnumbered definition and proof, and all source, contribution and scope paragraphs. The frozen object is **18,423 B / 299 LF**, Git blob **ca6dc794628a9d1d87166d81871df28f830f3633**, SHA256 **b8cdd41719198c4220e9da81e9fa804821735d2e8254a3e2e21232cfea38f17d**. The scratch poisson-window-smoothness-initial-freeze.md mirror is byte-identical. This review binds that mathematical version, not a future edited proof.

The only B39 formation contributors are **/root** and **/root/batch24_integration**. I received no B39 proposal or proof before the completed freeze. My first B39 mathematical access was the frozen candidate and its frozen source records. I made no B39 formation contribution, coedit or repair. The source capsules were read after assignment as review evidence; that does not turn their contributors' reasoning into an independent vote.

I previously formed B38 with root. During this B39 review I separately received the completed B38 independent review as a B38 author, adding zero B38 votes. Neither a B38 theorem nor that review is a premise for the present assessment. In particular, the strict first cavity coefficient, a single-trajectory representation and the Ising comparison from B38 are not used to prove or review PWS6–27.

The argument is valid in its stated small-level interval: the ordinary finite-window process supplies uniform fixed-order derivative bounds; one-sided interpolation upgrades the uniform finite-cluster approximation to derivative convergence; the fundamental theorem of calculus identifies the limits as actual derivatives. Every integer window radius and the right derivatives at intensity zero are handled. The coefficient integrals remain finite signed integrals, and the Taylor claim remains finite order. I found no mathematical R1. This assessment was completed before **22:46:55 UTC**; final report readback and unchanged-input checks are recorded separately in the handoff.

## 2. Actual complete readings and source attribution

These are my actual readings, not root's or the writing author's. Every display counted below was untruncated.

| Object | Exact identity and actual reading |
| --- | --- |
| Frozen candidate | **18,423 B / 299 LF**, blob **ca6dc794628a9d1d87166d81871df28f830f3633**, SHA256 **b8cdd41719198c4220e9da81e9fa804821735d2e8254a3e2e21232cfea38f17d**. Full LF **1–160 / 161–299**, completed by **22:36:06 UTC**. A further complete reconstruction reread displayed all **1–299** in one untruncated output, completed by **22:46:13 UTC**. |
| Frozen source record | batch39-pws-source-record.json, **38,312 B / 199 LF**, blob **863ccca7a43d1745cfce6f867b828f93222518ef**, SHA256 **296a705f0c425657c44b0727753d1aa508e3df62f1a7e9cc9e0ba51d5e59e3e1**. Full LF **1–70 / 71–155 / 156–199**, completed by **22:37:11 UTC**, with the three long embedded-body lines displayed completely as described below. |
| Initial freeze record | batch39-pws-initial-freeze.json, **4,146 B / 93 LF**, blob **0d83b38b411aae223198408f2ef347eb0c938497**, SHA256 **60ec792111bdaa84559000374ff175a7124ca1b9154e6c661171cb01e1ac7390**. Full LF **1–93**, completed by **22:35:51 UTC**. |
| Mirror and embedded originals | Read-only byte comparisons completed by **22:38:32 UTC**. Main equals mirror; all three capsule bodies decode exactly to their recorded original files. These identity comparisons are not claimed as additional textual readings. |
| Primary DRS input | Fresh successful web displays covered retrieval LF **15–235 / 242–702**, including every operative statement and definition at **91–165 / 279–531**. Complete operative reading was finished by **22:39:23 UTC**. Details and the source-depth boundary appear in Section 11. |

The source record's physical LF **156** has **9,816 characters** and was read in consecutive character pieces **1–4000 / 4001–8000 / 8001–9816**. LF **166** has **14,049 characters**, read as **1–4000 / 4001–8000 / 8001–12000 / 12001–14049**. LF **176** has **4,014 characters**, read as **1–4000 / 4001–4014**. Thus no tail of a long JSON line is inferred from its hash or omitted from the claimed source reception.

Those capsules preserve root's complete **108-LF** proposal, the writing author's complete **175-LF** formation check and the complete **105-LF** formation handoff. Their mathematical bodies were received in the full source record; the separate original paths were then compared byte-for-byte, not relabeled as a second body reading. All author/root reading times inside those capsules remain their histories. The initial root proposal's B38 contextual applications are explicitly excluded from the PWS candidate's premise set.

## 3. Actual law, finite event and uniform primary input — PWS1–5

The normalization is correct. Each discrete visit lasts mean time \(1/6\) when the six nearest-neighbor outgoing edges each have rate one. Consequently \(g=G_{\mathrm{SRW}}/6\), capacity and the trajectory intensity multiply by six, and native level \(u\) equals standard level \(6u\). The finite-set avoidance law in PWS2 is the ordinary random-interlacement law at that normalization. There is no substituted Ising kernel, vertex-independent obstacle or altered trajectory model.

The Poisson atom is a whole transient two-sided trajectory modulo time shift. Its complete range determines the finite trace, including repeated entrances to the same box. The set of trajectories hitting \(Q_L\) is measurable and has finite intensity \(c_L\). Trajectories outside that set affect none of the event's vertex indicators. This is sufficient to reduce the event to a finite-activity Poisson process without replacing one trajectory by several excursions.

I checked the local event in PWS3. In the finite graph \(Q_L\), connectivity can be tested over the finite set of simple paths; deleting loops from a path causes no change to the existence of a connection. The first segment of any full-lattice path to the internal boundary stays in \(Q_L\). Hence the finite-window event has exactly the indicated trace measurability and agrees with failure to reach that boundary in the full vacant set.

The direction \(q_L\uparrow q\) is correct: failure to reach a smaller boundary implies failure to reach a larger one. An infinite connected component on this locally finite lattice is unbounded and reaches every such boundary; a finite component fails to reach sufficiently distant boundaries. Occupied origin counts as failure throughout. Thus
\[
q-q_L=P(C^u(0)\text{ finite and reaching }\partial_{\mathrm{int}}Q_L)
\]
is exact. It excludes an occupied origin and forces sup-norm diameter at least \(L\). No uniqueness theorem for all infinite vacant components is needed to identify this origin event.

The actual [DRS] Theorem 1.1 supplies a fixed small standard interval, and Corollary 1.2 (1.4) gives the finite-component diameter tail with constants uniform on that interval. Dimension three lies in its \(d\ge3\) range. Replacing the standard level by \(6u\) gives a single interval \([0,b]\), \(b=u_1/6\), for PWS4. At zero both failure probabilities are zero, and the primary interval includes zero. The proof therefore has the required uniform control on the entire interval used for interpolation, not a pointwise-in-level estimate with uncontrolled constants.

For PWS5, the actual equilibrium measure is nonnegative, and the last-exit identity at \(0\in Q_L\) has left side one. The standard Green lower bound is at least \(c_*/(1+L)\) throughout that sum. It follows that \(\operatorname{cap}_{\mathrm{SRW}}Q_L\le (1+L)/c_*\), and multiplication by six and \(1+L\le2L\) give \(c_L\le A_0L\). The equality of trajectory mass and capacity follows directly from the equilibrium entrance measure. No generic positive-definite-matrix argument, exact capacity asymptotic or unproved monotonic comparison is used.

## 4. Finite Poisson differentiation without an endpoint singularity — PWS8–11

Conditioning a finite Poisson process of intensity \(u\mu\) on its count gives independent atoms with law \(\mu/c\). That law is independent of \(u\), because the intensity is a scalar multiple of one fixed finite measure. The coefficients \(a_n\) in PWS8 are consequently fixed numbers in \([0,1]\); the formula is not differentiating an unrecorded intensity-dependent mark distribution.

The series in PWS8 and all its fixed-order differentiated series converge absolutely and locally uniformly in complex \(u\). Bounded coefficients with factorial denominators establish this for the power series, and multiplication by \(e^{-cu}\) preserves it. Differentiation and reindexing once give
\[
\frac{d}{du}\left[e^{-cu}\sum_{n\ge0}a_n\frac{(cu)^n}{n!}\right]
=c e^{-cu}\sum_{n\ge0}(a_{n+1}-a_n)\frac{(cu)^n}{n!}.
\]
Iteration proves PWS9. Since
\[
(\Delta^m a)_n=\sum_{j=0}^m(-1)^{m-j}\binom mj a_{n+j},
\qquad |(\Delta^m a)_n|\le2^m,
\]
the nonnegative real Poisson weights sum to one and give \(|p^{(m)}(u)|\le(2c)^m\) for every \(u\ge0\). At zero they place all mass at count zero, so exactly the same bound applies. The zero-mass case is constant. No division by \(u\), limiting conditional law at zero or formal generator differentiation is required.

For \(\mu_L=\nu_g|_{W^*_{Q_L}}\) and the actual trace indicator \(F_L\), the expectation is precisely \(q_L\). The product labeled-trajectory measure makes the normalized atom law level-independent. With \(c_L\le A_0L\), one may take \(B=2A_0\) in PWS11. The bound is global in real nonnegative level for each finite window, although the later infinite-window comparison uses only the primary small-level interval.

The use of “up to label \(u\)” is consistent with the primary strict-label convention for every deterministic \(u\): the finite-intensity hitting region has zero intensity on the singleton level \(\{u\}\). All results here concern deterministic levels and scalar functions, so no random-level stopping or common-sample convention is being smuggled into this identification.

## 5. One-sided interpolation and the chosen scale — PWS12–16

The finite-difference identity PWS12 follows by \(k\) successive applications of the fundamental theorem of calculus. The largest argument of the integrand is \(v+kh\le b_0+(b-b_0)=b\), and the smallest is nonnegative. Thus no negative-level values are used when \(v=0\). The difference sum has absolute coefficient sum \(2^k\), giving the first error term \(2^k\epsilon h^{-k}\).

The derivative bound \(M\) makes \(f^{(k)}\) Lipschitz with constant \(M\) on \([0,b]\). Every integrand differs from \(f^{(k)}(v)\) by at most \(M(s_1+\cdots+s_k)\le Mkh\). Integrating and dividing by \(h^k\) gives the second term \(khM\) in PWS13. The coarser constant \(k\) is valid even though integrating the sum exactly would produce \(k/2\). The lemma is applied only to entire finite-window functions, before any smoothness of \(q\) is known.

For \(f=q_{2L}-q_L\), the increasing-window relation and PWS4 give
\[
0\le f(u)\le q(u)-q_L(u)\le A e^{-aL^\eta}
\quad(0\le u\le b).
\]
The triangle inequality and PWS11 give
\[
\|f^{(k+1)}\|_\infty
\le(2BL)^{k+1}+(BL)^{k+1}
\le2(2BL)^{k+1}.
\]
These establish the actual choices of \(\epsilon,M\) in PWS14. Positivity or monotonicity of the derivatives is not asserted.

With \(h_L=L^{-1}e^{-aL^\eta/(k+1)}\), the first interpolation term is \(2^kA L^k e^{-aL^\eta/(k+1)}\). The second is \(2k(2B)^{k+1}L^k e^{-aL^\eta/(k+1)}\). Their sum is exactly PWS16 with the stated \(C_k\). For each fixed \(k\) and strict margin \(b-b_0>0\), \(kh_L\le b-b_0\) holds for all sufficiently large \(L\). The constants and threshold may depend on that order and margin; the theorem allows this. Order zero is handled directly by PWS4.

This step is the essential quantitative upgrade: an exponentially small function difference is compared with a polynomial-in-window high-derivative bound. The chosen forward step is admissible at zero and balances the two errors at a summable scale. No interpolation of an already assumed infinite-window derivative is involved.

## 6. Derivative identification and arbitrary integer windows — PWS6, PWS17–19

For every fixed \(k\), the increments along \(L=2^j\) are bounded by a summable sequence \(C_k2^{jk}e^{-a2^{j\eta}/(k+1)}\), after finitely many initial indices. Hence \(q_{2^j}^{(k)}\) is uniformly Cauchy on \([0,b_0]\) and has a continuous limit \(g_k\). The order-zero limit is \(q\) by PWS4. Each order uses the same full dyadic sequence; a hidden choice of incompatible subsequences is unnecessary.

Uniform convergence of the functions alone would not identify derivatives, but PWS17 does. For any \(x,y\in[0,b_0]\), the finite-window identity holds exactly. The error in passing its integral to the limit is at most
\[
|y-x|\,\|q_{2^j}^{(k+1)}-g_{k+1}\|_\infty,
\]
which tends to zero. Thus \(g_k(y)-g_k(x)=\int_x^y g_{k+1}(s)\,ds\). Continuity of \(g_{k+1}\) gives the derivative in the interior and the compatible right derivative at zero. Induction starting from \(g_0=q\) proves \(g_k=q^{(k)}\) for every fixed order. A larger compact initial interval handles differentiation at any selected upper point \(b_0<b\), with agreement on overlaps by uniqueness.

The result is therefore precisely \(C^\infty([0,b))\) in the defined right-derivative sense at zero. It does not require a probability law for negative level or include the far endpoint \(b\). Although the tail estimate is available through \(b\), the proof deliberately leaves a positive forward-interpolation margin for each compact interval.

The passage from dyadic radii to every integer radius is also paid. For each integer \(L\), the sequence \(2^jL\) has the same zero-order limit \(q\). The preceding fundamental-theorem argument identifies each derivative limit with \(q^{(k)}\). For sufficiently large \(L\), telescoping then bounds the derivative error by the sum of the absolute increments. This uses a triangle inequality, not monotonicity of signed derivatives.

I checked PWS18 explicitly. With \(a_*=a/(k+1)>0\), the factor \(t^k\) is bounded by a fixed multiple of \(e^{(a_*/2)t^\eta}\) for \(t\ge1\). Also
\[
e^{-(a_*/2)2^{j\eta}L^\eta}
\le e^{-(a_*/4)L^\eta}e^{-(a_*/4)2^{j\eta}},
\]
because \(2^{j\eta}\ge1\) and \(L^\eta\ge1\). The remaining scalar series is finite. This gives a stretched-exponential bound with the same power \(\eta\), with constants allowed to depend on \(k,b_0\). The finitely many excluded integer \(L\) have finite errors by continuity of \(q^{(k)}\) on the compact interval and PWS11; increasing the prefactor covers them. This proves the full PWS6, not merely a dyadic or subsequential version.

## 7. Finite signed add-one integrals and their exact limiting scope — PWS20–22

At \(u=0\), the Poisson weights in PWS9 select count zero. The binomial forward-difference formula therefore gives PWS20 with coefficient \(c_L^m\), the sign \((-1)^{m-j}\), and multiplicity \(\binom mj\). This is an exact derivative of a finite-window scalar function, not a formal differentiation of an infinite-intensity process.

For PWS21, fix a subset \(S\) of size \(j\). Integrating its \(m-j\) unused coordinates gives \(c_L^{m-j}\); integrating the active coordinates gives \(c_L^j a_{L,j}\). Their product is \(c_L^m a_{L,j}\). There are \(\binom mj\) such subsets, giving precisely PWS20. This also covers \(j=0\), for which \(F_L\) is evaluated at the empty point measure. Repeated atoms are allowed by the point-measure formulation and do not require an atomless intensity assumption.

The integrand in PWS21 has absolute value at most \(2^m\), and the finite product measure has mass \(c_L^m\). Thus every displayed signed integral is well-defined and absolutely integrable at its fixed finite cutoff. PWS6 evaluated at zero gives its limit and the stated stretched-exponential coefficient error PWS22.

The candidate correctly stops there. The elementary absolute bound grows with \(L\). Neither signed convergence nor the derivative limit permits replacement of both the finite measure and the finite-window indicator by an unrestricted infinite-window integrand under \(\nu_g^{\otimes m}\). No such replacement, absolute-integrability theorem, interchange with an infinite product measure or coefficient-sign assertion is made.

## 8. Uniform finite Taylor remainders and the real scale — PWS7, PWS23–25

The derivatives identified in Section 6 are continuous and compatible at zero. Repeated integration, starting from \(q(0)=0\), gives the exact PWS23 remainder
\[
\frac1{m!}\int_0^u (u-t)^m q^{(m+1)}(t)\,dt.
\]
Its modulus is at most
\[
\frac{u^{m+1}}{(m+1)!}\sup_{0\le t\le b_0}|q^{(m+1)}(t)|,
\]
and the supremum is finite because the interval is compact. This establishes PWS7 uniformly for the whole displayed interval \(0\le u\le b_0\), for each fixed \(m\). No bare \(C^m\) Taylor expansion with an unjustified extra power is used.

For PWS24, replace the finitely many coefficients \(q^{(j)}(0)\), \(1\le j\le m\), using PWS22. The sum of their errors is bounded by
\[
\sum_{j=1}^m\frac{b_0^j}{j!}A_{j,b_0}e^{-a_{j,b_0}L^\eta}
\le D_{m,b_0}e^{-d_{m,b_0}L^\eta},
\]
where the minimum of the finitely many positive exponents is positive. Adding the Taylor remainder gives exactly the claimed finite-order approximation for every integer \(L\ge1\). There is no infinite-order summation hidden in this step.

For fixed \(\alpha>0\), the substitution \(u=\alpha/R\) lies in \([0,b_0]\) for every sufficiently large real \(R\). The remainder becomes \(O_{m,b_0,\alpha}(R^{-(m+1)})\), proving PWS25 without a mesh subsequence. This substitution is an evaluation of an already established scalar bound; it does not choose a physical cutoff \(L(R)\), exchange a pair of limits, or impose a common coupling of all real scales.

## 9. Finite-cavity subtraction — PWS26–27

The singleton equilibrium identity gives \(\operatorname{cap}_g\{0\}=\gamma^{-1}\). The actual avoidance formula then gives occupied-origin probability \(1-e^{-u/\gamma}\). The event defining \(q\) is the disjoint union of occupied origin and origin vacant in a finite component. PWS26 is therefore exact for the ordinary model.

Subtracting the explicit entire singleton term preserves the proved compatible right smoothness and fixed-order Taylor properties on \([0,b)\). Its \(j\)-th derivative at zero is \((-1)^{j+1}\gamma^{-j}\), which gives PWS27 with the correct sign. For example, the first correction is \(-\gamma^{-1}\) and the second is \(+\gamma^{-2}\). This calculation needs no B38 coefficient representation or positivity theorem.

The manuscript does not evaluate \(q^{(j)}(0)\), prove strict positivity of the first finite-cavity coefficient or infer signs for higher derivatives. Its explicit scope statement matches what this subtraction proves. The fact that a separate research batch addresses some of those questions is not a missing premise here.

## 10. Smoothness, analyticity and the complete claim coverage

The result is stronger than continuity of the probabilities or convergence of a few formal derivatives: every fixed derivative is identified through the fundamental theorem of calculus, including its compatible value at zero. Its quantitative approximation is uniform on each compact initial interval and valid at every integer window size.

It is not an analyticity proof. Although every \(q_L\) is entire, the window mass \(c_L\) grows and the derivative bound \((BL)^m\) is not uniform in \(L\). The interpolation step and the summation constants depend on the fixed derivative order. No common complex-neighborhood bound or suitable all-order factorial growth bound is established. Thus convergence of the infinite Taylor series, a positive analytic radius and estimates uniform in derivative order do not follow from the given proof. The candidate explicitly declines all of these claims.

| Complete candidate coverage | Review location and result |
| --- | --- |
| PWS1–2; full trajectory and marked-process definitions | Sections 3–4: actual normalization, avoidance law, finite hitting region, whole-trajectory atoms and intensity-independent conditional atom law accepted. |
| PWS3–5; all event, boundary, monotonicity and capacity arguments | Section 3: finite measurability, exact tail event, uniform range including zero, and actual nonnegative equilibrium estimate accepted. |
| PWS6; precise endpoint meaning | Sections 5–6: one-sided interpolation, compatible derivatives, all compact intervals and all integer windows accepted. |
| PWS7; theorem's finite Taylor claim | Section 8: actual continuous next derivative and uniform integral remainder accepted. |
| PWS8–11; finite-measure derivative lemma and application | Section 4: entire series, all fixed derivative identities, zero-mass case and nonnegative-level bound including zero accepted. |
| PWS12–16; unnumbered interpolation proof and scale choice | Section 5: every forward argument lies in range, both error terms and the displayed constant are correct. |
| PWS17–19; unnumbered limit identification and small-window extension | Section 6: summability, uniform FTC passage, overlap compatibility, arbitrary starting \(L\), polynomial absorption and finite exceptional radii accepted. |
| PWS20–22; all finite signed integral arguments | Section 7: dummy-coordinate factors, subset multiplicities, finite integrability and the restricted limit claim accepted. |
| PWS23–25; coefficient replacement and all-real-\(R\) substitution | Section 8: exact remainder, finite minimum exponent and deterministic level substitution accepted. |
| PWS26–27; all finite-cavity assertions | Section 9: exact disjoint partition and derivative signs accepted, without using a separate coefficient theorem. |
| Candidate Section 8 and every source/contribution/adoption statement | Sections 1–2 and 10–12: primary-input depth, formation roles, independent-review boundary, no B38 premise, no priority claim, and original OPEN status accepted. |

No numbered equation or unnumbered operative step is excluded from the verdict. The proof is a complete analytic deduction under its stated existing percolation input. This review does not establish literature priority, prove the imported renormalization theorem afresh, or extend the result beyond the stated model and level range.

## 11. Primary source depth and preserved formation records

The operative primary source is A. Drewitz, B. Ráth and A. Sapozhnikov, *Local percolative properties of the vacant set of random interlacements with small intensity*, [arXiv:1206.6635v3](https://arxiv.org/pdf/1206.6635v3). My fresh retrieval used the [base PDF URL](https://arxiv.org/pdf/1206.6635), yielding the 38-page text with 3,744 retrieval lines. The successful displayed ranges were **116–235**, **339–702**, **15–190**, and **242–496**; their union is **15–235 / 242–702**. The complete operative reading was finished by **22:39:23 UTC**.

The source portions actually needed and fully read are:

- **Theorem 1.1, retrieval LF91–114:** dimension \(d\ge3\), a fixed positive small-level threshold, and constants uniform for \(0\le v\le u_1\).
- **Corollary 1.2, LF150–165:** in particular (1.4), the stretched-exponential diameter tail for a finite vacant origin component in that same level range.
- **Norm, box and boundary conventions, LF279–339:** the sup norm, closed lattice boxes and the internal vertex boundary used by the manuscript.
- **Green and equilibrium identities, LF340–421:** especially the two-sided Green bounds in (2.5), the nonnegative escape-probability equilibrium measure, its total capacity, and last exit in (2.8).
- **Trajectory and marked Poisson definitions, LF422–531:** \(W^*\), the hitting region, the entrance-law restriction, its total mass, and the product labeled-trajectory intensity in (2.10)–(2.14).

These are direct primary statement/definition readings, with the operative normalization and applicability reconstructed here. I did not newly audit the whole later DRS renormalization proof or the full original construction of the trajectory measure from its earlier paper. The web coordinates are retrieval coordinates; no raw PDF hash is asserted. My earlier B38 readings of DRS and of the Sznitman C1 paper remain true historical readings, but C1 and the B38 results are not inputs to this review.

The complete source JSON was also checked for accurate formation attribution and preservation. Its three decoded capsules match their recorded originals exactly:

| Original capsule | Exact preserved identity and role |
| --- | --- |
| batch39-root-poisson-window-smoothness-formation.md | **9,687 B / 108 LF**, blob **766aadeff25681461237e265fff16a23265c8aa3**, SHA256 **d15ce17f94ff77a45b7529dc97d905b8f9059bfa8c8833020aea8d319564281c**. Root formation proposal; zero independent review votes. |
| batch39-poisson-smoothness-formation-check.md | **13,407 B / 175 LF**, blob **9ee113ad44efac77a9e239f934ca364743308b4a**, SHA256 **e21d5277fa82d2eadb38e4506ccc1b4b43eeb6e64bc223d16af8181f4be59e0b**. Writing author's proof reconstruction; zero independent review votes. |
| batch39-poisson-smoothness-formation-handoff.json | **3,739 B / 105 LF**, blob **8777e6f7e32f172759511f577b35df3524efe0ba**, SHA256 **81b80f9f76e339ef48395b3ede3a2610eac59578bc7622c3a54c3eba59e9fd0a**. Formation reading/identity handoff; zero independent review votes. |

The writing author's DRS displays LF0–417 and266–783, candidate/source readbacks, and root's source readings are recorded as those actors' work. They are not counted as my primary reading or as an additional noncontributor assessment. Root's earlier reception of the 175-LF formation check and 105-LF handoff is not relabeled as a complete reading of the later 299-LF main. The source record's historical review-pending status is correct at its freeze.

A later separate root candidate-reception record was actually received in full, **LF1–80**, by **22:50:37 UTC**: batch39-root-candidate-reception.json, **5,280 B / 80 LF**, blob **581c1a8c4918938947b0c0dbd728849d942a6d07**, SHA256 **759fdd123195adb6f933c831a54761a957e9b19fcf81494e14e1404ac3bf925b**. It records root's complete 299-LF main and 93-LF freeze reading by 22:43:07, and a compositional source reception through the fully read envelope, metadata and exact reconstruction of three previously fully read originals. It expressly does not claim a new full display of the 38,312-byte serialized source. Root accepted all PWS claims as a contributor with zero independent votes. The record also distinguishes the writer's later separate B38 documentation reading from the earlier truthful B39 formation history. None of this supplies an additional premise or changes my independent reconstruction.

The proof does not depend on the root proposal's additional B38 discussion. The candidate expressly adopts only its own complete analytic proof and the enumerated DRS inputs. No ORM, CWC, protected-window theorem, Ising estimate, coefficient-positivity theorem or prior peer review is needed as a mathematical premise. The separate B38 author-reception record created during this turn remains a separate role record and supplies no B39 vote or premise.

## 12. Final recommendation and unpaid interfaces

**Scoped PASS; zero mathematical R1.** I recommend accepting the exact frozen PWS1–27 manuscript within its stated ordinary three-dimensional model and fixed low-level interval. No mathematical edit or repair is requested. The finite-window Poisson differentiation, endpoint-safe interpolation, derivative identification, arbitrary-radius approximation, finite signed coefficient limits and finite Taylor remainders are all proved at the asserted level.

The accepted boundaries are part of this verdict:

- The scalar ordinary vacant-percolation probability and its finite-cavity subtraction are the objects of the theorem. It is not a theorem for arbitrary fractional, iid or synthetic obstacles.
- The result holds on the stated small interval and its compact initial subintervals. It does not establish behavior at a critical percolation level or throughout every subcritical regime.
- Every derivative order and every Taylor order is fixed before the constants are chosen. No estimate uniform in order, analytic continuation or convergent infinite Taylor expansion is obtained.
- Higher coefficients are limits of the finite signed integrals in PWS21. Unrestricted product-trajectory absolute integrability, higher-order signs and explicit coefficient values are not proved.
- The original all-real-\(R\) substitution concerns the scalar level \(u=\alpha/R\). It supplies no physical-cutoff rate, Ising response derivative or limiting-field differentiability.
- No conditional FK-budget estimate, positive macroscopic retained response, native variance amplitude, non-Gaussian field limit, conformal covariance or OS reconstruction is proved. The original target remains **OPEN**.

For B39 I wrote only this review and its scratch handoff. I did not edit the candidate, mirror, source record, initial freeze, navigation, another unit or any remote file. The separately authorized B38 author receipt is disclosed above and adds no B39 contribution or vote. All reasoning here is analytic; file hashes and byte comparisons are identity checks, not mathematical tests. No numerical experiment, enumeration, CAS or proof-assistant computation was used.

This report and its actual complete readback constitute one complete independent B39 vote. Root's and the writing author's later actual receptions, any status-only mapping, navigation integration and publication add zero independent votes. They must occur and be recorded separately; none is preasserted here.
