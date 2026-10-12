# Independent full review: sparse plane information, SPI034

Unit **Ising 3.3.7**, batch **034**. Reviewer: **`/root/audit033`**. Authors of the reviewed object: **`/root` and `/root/audit_response`**. Date: **2026-10-12 UTC**.

## 1. Verdict and identity of the complete object

**PASS for the complete frozen v1 manuscript, SPI1–SPI38, every intervening proof, and the complete pre-review handoff.** This is one new independent, nonblind, noncontributor review. I did not form or edit SPI034, did not read an unfrozen candidate, and did not provide a candidate proof. My preceding DSS and Galicza–Pete work was independent primary-source preparation. This review does not count authors, a previous batch's review, or a source-preparation message as additional votes. There was no mathematical revision round and there is no unresolved mathematical objection.

| Frozen object | Bytes / LF / CR / final LF | Git blob | SHA256 |
|---|---|---|---|
| `work/sparse-plane-information.md` | 25,389 / 355 / 0 / yes | `9434edadeeabb56c7d8e378f505c80ddf2611f01` | `72d9ff2664996990373f71f0c9c67156f73f2ea326a53cb759d9e43152c9d81d` |
| `msg/sparse-plane-information.md`, pre-review object | 17,102 / 90 / 0 / yes | `e148034a737fbda2774def6086781e31ee2ce4e6` | `4a89d84ed2960f5c9da711db16c84611cc83ceaf2ab1bca89f08afea49af7f4d` |

I actually read the entire main as lines 1–180 and 181–355, with its identity checked, followed by the independent clock **23:04:23 UTC**. I actually read the entire pre-handoff as lines 1–55 and 56–90, followed by the independent clock **23:05:42 UTC**. Neither read was a title, search hit, summary, clipped output, or another actor's report. The needed predecessor/source checks below were completed before the independent clock **23:09:57 UTC**. The original `input/problem.md`, root `AGENTS.md`, and this unit's `ENTRY.md` had already been actually read in this continuing reviewer session; I did not read `AGENTS2.md`.

All mathematics was checked by hand. Python, when used, was invoked with `uv run` only for file existence, text bytes, line endings, and hashes. No mathematical program, spin enumeration, numerical experiment, CAS, simulation, or mathematical test was run. I wrote only this new review. No source pixels were inspected, and no pixel or complete-paper claim is made below where only text or selected sections were read.

## 2. Original state, finite mixed pins, and the exact constant: SPI1–SPI9

The basic theorem concerns the prescribed zero-field critical free state on the original nearest-neighbor three-dimensional lattice, an absolutely summable real source, and a deterministic finite set of observed plane sites. The quantity called information is the unnormalized prediction energy \(E[E(U\mid\sigma_A)^2]\). When divided by \(\operatorname{Var}U\), it is the existing statistical clue; it is not Shannon information merely by notation. The theorem before the H2 application is unconditional relative to this specified original model.

The use of DSS Theorem 1.1 is correct. In a fixed finite free graph, already revealed signs are common background fields \(g_j=\pm\infty\), with increment zero there; at the new site \(i\), the background is finite and the increment is \(+\infty\). Thus the source's compatibility requirement \(\min\{|g_j|,h_j\}<\infty\) holds at every vertex. The common mixed pins are removed in the comparison while the underlying free graph is retained. Spin-flip symmetry of that comparison graph gives the exact upper bound

\[
0\le E(\sigma_x\mid\sigma_B=\tau,\sigma_i=+1)-E(\sigma_x\mid\sigma_B=\tau,\sigma_i=-1)\le 2G_V(x,i).
\]

The lower bound is finite-graph FKG, including arbitrary linear fields. The cases \(x=i\) and \(x\in B\) are included: their jumps are respectively 2 and 0. This is a two-point **difference** bound with constant 2, not the differentiated truncated-covariance inequality and not a field-strength monotonicity statement.

The fixed-pattern free-volume passage is paid. Six neighbors and the actual physical bond normalization give \(\epsilon_\beta=(1+e^{12\beta_c})^{-1}\); every fixed pattern on \(B\cup\{i\}\) has probability at least \(\epsilon_\beta^{|B|+1}\), uniformly in the free boxes. Conditional means therefore converge as bounded cylinder ratios with positive limiting denominators. Only after this passage does the manuscript sum source coefficients, taking absolute values and then uniform \(\ell^1\) truncations. The resulting bound \(|d_i(U)|\le 2b_i(U)\) holds for every finite preceding pattern. No uniqueness assertion for an arbitrary infinite signed-field Gibbs state is used, and there is no exchange between a growing pin set and the free-box limit. **PASS.**

## 3. Conditional martingale calculation: SPI10–SPI13

For any fixed order of the distinct observed sites, let \(p_j=E(\sigma_{i_j}\mid\mathcal F_{j-1})\), \(v_j=1-p_j^2\), and let \(d_j\) be the difference of the two next conditional source means. The manuscript's exact binary identities are

\[
M_j-M_{j-1}=\frac{d_j}{2}(\sigma_{i_j}-p_j),\qquad
E[(M_j-M_{j-1})^2\mid\mathcal F_{j-1}]=\frac{v_jd_j^2}{4}.
\]

Here \(M_0=EU=0\), \(v_j\le1\), and \(|d_j|\le2b_{i_j}\). Orthogonality of these martingale differences proves \(I_A\le\sum_{i\in A}b_i^2\), with constant 1 and no pin count hidden elsewhere. The empty set is covered. The conditional covariance identity \(c_j=v_jd_j/2\) is also correct.

The comparison with the older covariance-only argument is precise. PSB8 gives \(|c_j|\le b_{i_j}\), while conditional total variance and the full-complement one-site DLR law give \(v_j\ge\nu_\beta=\operatorname{sech}^2(6\beta_c)\). These imply the weaker \(\nu_\beta^{-1}\sum b_i^2\) bound. Deleting that factor within the weaker argument would be invalid; the actual sharper proof uses the DSS jump bound and does not perform that deletion. **PASS.**

## 4. All real exponential parameters, fixed moments, and complex parameters: SPI14–SPI17

The conditional support of a martingale difference has **length** \(|d_j|\le2b_{i_j}\). Its absolute amplitude need not be bounded by \(b_{i_j}\), and the manuscript correctly uses the range instead. Under an exponential tilt a variable in an interval of length \(2b\) still has variance at most \(b^2\); integrating the second derivative of its log moment generating function proves the displayed conditional bound for either sign of the real parameter. Iteration yields

\[
E e^{tM_{|A|}}\le e^{t^2 C_A/2},\qquad C_A=\sum_{i\in A}b_i^2.
\]

The Chernoff tails and their integral give exactly the stated, possibly nonoptimal, fixed moment bound \(E|M|^p\le p\,2^{p/2}\Gamma(p/2)C_A^{p/2}\); the separate sharper second-moment statement remains available. The zero-budget case is immediate from the second moment. These are genuine all-fixed-\(p\) consequences for this predictor, rather than the more limited interpolation assertion in LES033.

At each fixed mesh/source, the predictor is bounded and odd under global spin flip, with a symmetric law. Its odd moments vanish. The even Taylor series, absolute values, and the real exponential bound imply \(|Ee^{zM}-1|\le e^{|z|^2C_A/2}-1\) for complex \(z\). This argument neither infers coefficientwise Gaussian/Wick moment domination from an MGF inequality nor asserts a Gaussian predictor. **PASS.**

## 5. H2, all real meshes, and Schwartz tails: SPI18–SPI23

The additional premise is exactly the original fixed-\(c\), fixed-\(\Delta\), full-real-mesh covariance hypothesis H2, with \(1/2<\Delta<1\). The BS implication to the global lattice envelope is an already proved, explicitly identified predecessor. It is not silently replaced by a conjectured pointwise asymptotic.

The convolution argument keeps the exact contact. For \(p=2\Delta\), the three-dimensional near-row sum is bounded because \(p<3\), with the zero-displacement contribution \(a^{3-p}\) included. The inequality \((1+|s|)^p\le(1+|ax|)^p(1+|ax-s|)^p\), the near-row bound, and weighted Schwartz lattice summability pay the far tail uniformly for every \(0<a\le1\). Since the sampled center is a lattice point, the translated row estimate applies exactly. This proves

\[
b_i(U_a(f))\le C_f a^\Delta(1+|ai|)^{-2\Delta},\qquad
I_{A_a}(U_a(f))\le C_f a^{2\Delta}\sum_{i\in A_a}(1+|ai|)^{-4\Delta}.
\]

The resulting vanishing weighted cost implies convergence of every fixed scalar \(L^p\) norm and locally uniform convergence of the complex MGF to 1. No compact support, positive distance from the plane, or positivity of the real Schwartz source is required for this upper bound. The observed sets may have arbitrary deterministic finite shape and size at each mesh; the statement supplies no adaptive reveal rule. The unweighted count consequence is immediate because the displayed spatial weight is at most 1. **PASS.**

## 6. Full-plane baseline and the necessary observation cost: SPI24–SPI27

I checked the actual complete IF proof rather than treating infinite-plane conditional independence as a finite-volume Markov tautology. DSS removes the common signed plane field in finite half-boxes. After this removal all remaining fields are nonnegative, so adding the missing vertices/couplings and plus outer fields is a legitimate GKS comparison with the full box. ADS critical continuity makes the resulting sum of plus magnetizations vanish for every fixed finite target. The bound is uniform in the entire plane pattern and the outer pattern. It makes the half-space kernels uniformly Cauchy and permits the conditional product after averaging the potentially correlated remote exterior. The reflected kernels agree in the required manner.

For the compact smooth source strictly above the plane, the source sum is finite at each fixed mesh. IF consequently gives \(\|m_P\|_2^2=E(U_a\theta U_a)\). H2 applies to the separated reflected compact tests, producing the finite strictly positive \(r_f\) for the stated nonzero nonnegative \(f\). The tower property and Hilbert-space orthogonality give exactly

\[
\|m_P-m_{A_a}\|_2^2=\|m_P\|_2^2-I_{A_a}.
\]

Thus a set with \(|A_a|=o(a^{-2\Delta})\) leaves prediction error tending to \(r_f\); a positive limiting capture imposes the stated lower bound on the weighted cost. This is a statement about the conditional **mean** predictor and its squared norm. It is not a statement about fluctuations of a conditional variance or a proof that finitely many macroscopic plane observables exhaust all microscopic boundary information. **PASS.**

## 7. Finite sampling records, MSE, and deterministic extraction: SPI28–SPI33

For fixed sufficiently small real \(a\), \(S_a\) is finite and nonempty, \(p_z=h(az)/H_a\) is a probability law, and \(L_a=c a^{2-\Delta}H_a\) is exactly the normalizer of the plane sum. The auxiliary iid site choices are independent of the Ising sample. Crucially, the proof fixes the **entire tuple** \(D\) before using its decoder: multiplicities become deterministic coefficients of the same physical spin. This makes the decoder measurable with respect to the distinct-site record \(A_D\), with \(|A_D|\le N\). It does not treat repeated appearances as independent spins or replace a recorded tuple by an unrecorded random union inside a conditional expectation.

Conditioning first on the complete spin sample, iid sampling and \(\sigma_z^2=1\) prove the exact identities

\[
E_D\widehat T_D=T_a,\quad
E_D\|\widehat T_D-T_a\|_2^2=\frac{L_a^2-v_a}{N},\quad
E_D\operatorname{Var}(\widehat T_D)=\left(1-\frac1N\right)v_a+\frac{L_a^2}{N}.
\]

The averaged covariance is \(q_a\). Every fixed decoder is centered by spin flip and has strictly positive variance: its nonnegative coefficients are not all zero, diagonal variances are 1, and off-diagonal correlations are nonnegative. Conditional projection gives \(I_{A_D}\ge c_D^2/v_D\); finite-dimensional Cauchy–Schwarz then gives \(E_D(c_D^2/v_D)\ge(E_Dc_D)^2/E_Dv_D\). This holds even without imposing a sign on each covariance. Selecting one tuple from this finite design space proves exactly SPI33. A separate tuple may minimize MSE; the text correctly does not require the two selections to coincide. Existence and a fixed tie rule are sufficient here; no efficient algorithm or explicit optimal geometric design is claimed. **PASS.**

## 8. Matching scale and what it means: SPI34–SPI38

The needed BS3 plane and mixed covariance limits were actually checked. The plane diagonal contributes \(O(a^{2-2\Delta})\); the near tangential row is uniformly integrable because \(2\Delta<2\). Compact off-diagonal convergence and the stated tail bounds pay the passage to the relevant tests. In the present application the bulk source is separated from the plane, so its mixed kernel has no contact singularity. Positivity of the nonzero nonnegative profiles gives \(q_{f,h}>0\) and \(v_h>0\).

Ordinary real-mesh Riemann sums give \(a^2H_a\to\int h\), hence \(a^{2\Delta}L_a^2\to\ell_h=c^2(\int h)^2\). The exact finite design bound therefore implies

\[
\liminf_{a\downarrow0} I_{A_a}(U_a(f))\ge
\frac{q_{f,h}^2}{v_h+\ell_h/K}>0,
\qquad |A_a|\le\lceil K a^{-2\Delta}\rceil.
\]

If instead \(N(a)a^{2\Delta}\to\infty\), the MSE bound reconstructs this one smooth plane spin sum in \(L^2\); since \(\Delta<1\), such a budget can still be \(o(a^{-2})\). These are different conclusions, both correctly stated. Existence at each real mesh does not require a single probability-one event across uncountably many randomly sampled designs. Coupled with the universal upper bound, the fixed-\(K\) conclusion matches the exponent for **nonvanishing captured prediction energy**, not a sharp constant, complete full-plane prediction, or a non-Gaussianity certificate. Signed profiles can have zero mixed covariance, so the separate positivity assumptions in this lower bound are essential and retained. **PASS.**

## 9. Actual source and predecessor ledger; attribution

All entries below refer to my own actual reads. They do not inherit the authors' source access, other reviewers' reads, or pixels.

| Primary source | Actual text inspected and precise use |
|---|---|
| Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), revised 28 March 2022 | Complete HTML lines 24–308, including the finite model, full Theorem 1.1, Corollary 1.3, the complete Section 2 induction and Lemma 2.1 proof, and Section 3's proofs; the relevant gaps were explicitly repaired. PDF text 0–277 was also read, not the entire PDF. Preparation completed at 22:47:29 UTC. The theorem allows compatible infinite pins at every finite temperature. Corollary 1.3 is a truncated covariance bound. The later high-temperature spatial-mixing corollary is not used. |
| Galicza–Pete, [arXiv:2406.09232v2](https://arxiv.org/html/2406.09232v2), revised 20 June 2025 | HTML 94–185; complete Section 3.1 at 526–646, including Lemma 3.1's full proof, Proposition 3.2, **Corollary** 3.3 and Example 3.4; also 234–287 and 289–388 for surrounding positive/negative hypotheses. Preparation completed at 23:04:09 UTC before my candidate read. No complete-paper or later-theorem-proof claim. The iid sampling, conditional optimal-correlation step, and averaged Cauchy–Schwarz are established source methods. Product-measure clue bounds, high-temperature exclusions, and majority reconstruction cannot be imported without their own hypotheses. |
| Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), revised 29 June 2014; [author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf) | The author-PDF text 0–322 and overlapping 237–464 were actually read, covering the model convention, main statements and nearest-neighbor applicability. Official-v3 HTML statement/context excerpts include Theorem 1.2 and complete 153–247 through Corollaries 1.4–1.5. The invoked input is zero spontaneous magnetization at the original three-dimensional nearest-neighbor critical point. I did not read or reprove the complete ADS random-current/infrared proof. Its established theorem is an explicit external input, not an assumed critical exponent or a source of a quantitative rate. |
| Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) | In the same continuing reviewer session I actually read HTML 624–679 for the MMS coordinate/diagonal reflection comparison used by the BS predecessor. No claim to have independently read the full historical MMS proof. The previously read switching section is not a new SPI premise. |

The official GP title is **“Sparse reconstruction in spin systems II: Ising and other factor of IID measures.”** Pre-handoff line 38 uses an inexact shortened title (“factors of IID”), but its authors, arXiv identifier, version and URL identify the correct paper without ambiguity. This is a nonblocking bibliographic clarification, recorded here for an explicit author acknowledgment; it changes no theorem, proof, dependency or frozen-object identity and creates no mathematical revision round. GP Section 3.1, rather than an invented new sampling method, deserves the attribution already given in the main. Example 3.4 also prevents an automatic upgrade from this real-valued prediction energy to majority or a nondegenerate Boolean observable.

| Own predecessor | My actual scope | Independently checked current identity |
|---|---|---|
| `boundary-screening.md` | Earlier actual 1–170, then 171–295 in this review: all needed H2-to-envelope and plane/mixed covariance proofs. The older full 107-line BS review had already been read through the GitHub plugin at `fb22c4ebe822a3ba4c148fbdf56de3b2516a333e`. | 28,267 B / 359 LF; blob `3add37a3caf73287c6cd0a1f293e3382412204d6`; SHA256 `2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2` |
| `weak-channel.md` | 1–161 and 255–325: previous noisy-observation result and signed-field passage; complete adopted Schwartz envelope calculation. This is not a claim to re-review its filtering proof. | 38,221 B / 593 LF; blob `d180a5478cda0df5ca1f3f59d9f7151a3be67430`; SHA256 `05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30` |
| `plane-source-bayes-score.md` | 63–175: complete relevant finite-field/hard-pin comparison, finite energy, conditional covariance and its distinct later variance budget. | 35,648 B / 486 LF; blob `84eea3e0c63918bf4d0e652444211a74d2337c6c`; SHA256 `2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68` |
| `linear-screening.md` | 345–415, adopting only LS37 as an already attributed IF consequence; no adoption here of LS40's separate strict nonlinear-residual theorem. | 26,713 B / 483 LF; blob `9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53`; SHA256 `9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5` |
| `pin-frame.md` | 1–113, bounded attribution/context only: the three-pin residual family is a different object. Its later theorem is not a premise of this review. | 36,661 B / 562 LF; blob `1c3431ef1ba89c49c25bd6e791d315958bb4a4f9`; SHA256 `a3ff28b267d0f3b0620137a8e512e52d8f7417446e86f478436b4b78962311d6` |
| `information-flow.md` | Complete 159-line object, fetched through the GitHub plugin at immutable commit `9db468e0d56076985074c8eab732cbdee21574b1`; actual full IF1–IF3 proof and its original-model boundary-information limitations. | Plugin-returned blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`; returned text's 159 LF checked. No local file, local-byte hash or newly issued IF review is claimed. |

The local predecessor byte/hash checks above were completed at 23:09:02 UTC; they all have 0 CR and a final LF. None is treated as valid because of a unit's rank, authorship, or previous PASS. The actual adopted arguments and their hypotheses were checked. IF itself explicitly credits the already existing peer conditional-product theorem; I did not independently reread those peer manuscripts in this SPI review and do not claim otherwise. Other peer architecture, the different disagreement-reveal geometry, LES033, LOS032, HBW031, and a Gaussian hypothesis are not mathematical premises here.

## 10. Accepted scope and original unresolved problem

SPI034 establishes the finite deterministic hard-pin prediction bound and its exponential/moment consequences, and under H2 a weighted Schwartz-source bound together with a matching observation-count exponent for nonzero capture of a positive bulk source. The explicit finite mixed-pin passage, exact martingale range constant, and specialization to the original three-dimensional plane problem are checked in this complete object. The general sampling/projection mechanism and earlier plane/H2 interfaces retain their existing attribution; this review issues no global priority or literature-absence certificate.

The manuscript does not prove H2, remove possible slowly varying normalization, construct the required full real-mesh random-distribution limit, establish its non-Gaussianity, or prove full Möbius covariance. It does not show that the entire nonlinear full-plane predictor is recovered at the displayed point budget, nor that fixed macroscopic boundary observables contain all microscopic information. Its results are compatible with Gaussian covariance behavior. The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

**Final reviewer decision: PASS, with the explicit hypotheses and limitations above, and no mathematical revision requested.** At the time of writing this review, no future author acceptance, append-only handoff update, commit, or publication is asserted. This saved review's actual full readback and resulting metadata/clock are to be reported as completed actions, not predated inside the reviewed object.
