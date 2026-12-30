# Independent complete review of the conditional wiring and cavity bound

**Unit:** Ising 3.3.10. **Batch:** 37. **Reviewer:** /root/batch24_integration. **Date:** 2026-10-12 UTC.
**Verdict: scoped PASS, with no mathematical R1.** This is one complete new noncontributor review of the exact initial candidate identified below. Contributor receptions, earlier source reviews and subsequent integration are not additional votes. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact reviewed object, independence and actual reading

The reviewed object is [work/conditional-wiring-cavity-bound.md](../work/conditional-wiring-cavity-bound.md), initially frozen at **42,811 UTF-8 bytes / 455 LF**, Git blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**, SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**. Its scratch initial-freeze mirror has exactly the same bytes. This review binds those complete bytes, including all CWC1–35, every unnumbered argument and Sections 1–10. It does not bind an unspecified later revision.

I actually read the entire candidate in the complete, untruncated displays **1–160, 161–320, 321–455**. After reconstructing the arguments, I additionally reread **1–118, 120–221, 223–259, 261–312, 314–362, 364–455**. The latter are bounded rereads, not a claim of a second uninterrupted complete read.

I also actually read the full scratch source record **batch37-cwc-source-record.json**, **40,210 B / 335 LF**, blob **56dc4e921be5ce421e5926b9db3db4d46b5aea61**, SHA256 **21863a3f9830ebb522a500850d4e8343b74f15bf3ae4223c58c471ae09a22e91**, in **1–180 / 181–335**; and the full initial-freeze record **batch37-cwc-initial-freeze.json**, **3,630 B / 83 LF**, blob **626d167cd4929fa4bf5bf917d26342370ca9beaf**, SHA256 **58e7f8e6f8fede40f767353c40ea25b4714046ec93e9ebc32942bb3955d9b51a**, in **1–83**. The frozen time is **2026-10-12 21:55:29 UTC**. Embedded historical read records were read as records; they do not transfer another actor's underlying proof-reading depth to me.

The B37 formation contributors are **/root** and **/root/native_response_continuation**. I remained outside that formation until this exact freeze was delivered. I previously helped form own RWM32 and UMT34, including the latter's audit and transfer of peer UG41; I am not an author of the original peer UG41 theorem. Those historical roles, previous independent reviews and navigation work are disclosed and supply no B37 vote. This is an independent noncontributor review, not a claim of blindness to the broader research program.

I have made no edit to the candidate, its mirror, another mathematical source, a navigation file, another unit or a remote repository. The proofs below were checked analytically. File hashes and line counts are identity controls, not mathematical evidence; no numerical experiment, enumeration, simulation, CAS, test suite or proof assistant was used.

## 2. Complete claim coverage and the accepted result

| Candidate coverage | Independent check and accepted scope |
|---|---|
| CWC1–6; Sections 1, 7.2 and 9 | Original ordered-pair variance, ordinary obstacle, both positive conditional increments, pointwise minimum inside the obstacle expectation, scalar cutoff liminf afterward, actual retained-response upper comparison. |
| CWC7–10; Section 2 | Finite Edwards–Sokal and high-temperature identities with the true vacuum restriction weight; exact feasible support; common local plaquette repairs; fixed-finite-deletion infinite free-law passage. |
| CWC11–17; Section 3 | Positive all-open and saturation events, constant-density conditional identities, legitimate association of the actual full-FK marginal, source monotonicity, corrected quotient rank. |
| CWC18–20; Section 4 | Same-deterministic-component finite-path identity on saturation and the resulting full same-source loss bound; the fragmentation term for general sources is retained. |
| CWC21–24, CWC28; Sections 5 and 7 | Unique exterior component for finite vertex obstacles, covariance-weighted cavity fee, measurable quenched choices before fresh FK, and endpoint-removal fee with the original normalization. |
| CWC25–27; Section 6 | Ordinary capacity normalization, the stated positive-level vacant-percolation input, exact marginal union coupling, and all-positive-real zero-intensity limit without a rate. |
| CWC29–31; Section 7.1–7.2 | Uniform induced-domain estimate at fixed source, use of critical zero plus magnetization, decreasing-obstacle-cutoff passage only for the physical covariance, and legal limit order. |
| CWC32–34; Section 8 | Raw opening versus conditioning, exact finite NN cycle calculation, and actual cubic isolated-source cavity example with their stated limitations. |
| CWC35; Sections 9–10 | All-real source-family implication with cutoff taken first, attribution, source depth and all unpaid macroscopic conclusions. |

For each deterministic nonzero \(w\ge0\) in \(\ell^1(\mathbb Z^3)\), and the unchanged ordinary obstacle at fixed \(u\), the accepted conclusion is exactly
\[
0\le \frac{\mathcal I_w(u)}{V_w}\le 1-A_w(u)
\le \liminf_{N\to\infty}
\frac{\mathbb E\min\{C^P_{K(O_N)}(w\mathbf1_{O_N^c}),
                         C^J_{K(O_N)}(w\mathbf1_{O_N^c})\}}{V_w}
 +2[1-\theta(u)]+2[1-e^{-u/\gamma}],
\qquad O_N=\mathcal O^u\cap Q_N .
\]
The error tends to zero as \(u\downarrow0\). The budget is a genuine conditional FK increment, not a raw minimum-matching certificate or a deterministic-opening increment. No estimate making the budget small or making the actual loss positive is established by this comparison.

## 3. Finite model, exact density and fixed-deletion infinite law

At finite homogeneous \(\beta>0\), \(p=1-e^{-2\beta}\) and \(t=\tanh\beta=p/(2-p)\) are the same physical parameters. Every vertex of the spanning retained graph stays present; an induced deleted vertex is represented by zero incident couplings and zero source. Thus its diagonal does not silently disappear while it still carries source. For the original deterministic \(w\), the quadratic form uses ordered pairs and diagonal terms, is positive because some \(w_x>0\), and is bounded by \(W^2\).

I reconstructed CWC8 in two different finite representations. Summing the integer-current weights according to edge parity gives the even-edge high-temperature weight \(t^{|F|}\). For a fixed restriction \(B\subset K\), the retained parity partition sum has boundary \(\partial B\). Its ratio to the retained vacuum partition sum is the spin correlation \(g_{\partial B}=\phi_H(I_{\partial B})\). Consequently the label probability is precisely \(t^{|B|}g_{\partial B}/Z_K\), including zero weight for infeasible labels and including every feasible even label. There is no uniform-label replacement or posterior conditioned on the later FK sample.

For the second identity, integrate the \(H\)-edge Edwards–Sokal joint law after multiplying the spin weight by the missing-edge factors. The expansion of those factors contributes \((\cosh\beta)^{|K|}\sum_Bt^{|B|}\sigma_{\partial B}\). Independent symmetric retained-cluster colors give conditional spin product \(I_{\partial B}\), hence the density \(D_K/Z_K\). The common \(\cosh\) factor cancels. This is the actual restriction of the full FK measure, which is essential for the subsequent association step.

Feasibility is equivalent to even boundary in each deterministic retained component. Necessity follows by handshaking; sufficiency follows by finitely pairing the finitely many marked sites within those components and taking symmetric differences of finite paths. Requiring the repair edges open has positive FK probability. Conversely, an all-even open-cluster partition supplies finite pairing paths. This argument works with infinite deterministic or open components because the number of marks and all selected paths remain finite.

For fixed finite \(K\), finite free FK measures admit an increasing coupling under increasing boxes. For finite \(A\), the all-even event is witnessed by a finite collection of finite open pairing paths. Once present in the limiting configuration, such a witness is present eventually in the increasing coupling. The finitely many indicators and their bounded finite weighted sum therefore converge. Taking the density identity first against cylinder observables identifies the actual infinite \(H\)-edge marginal; bounded convergence also gives the finite-label restriction law. No assertion about a growing \(K\), an infinite all-open conditioning or a changed vacuum law is hidden in this step.

## 4. Common local repairs and the saturation event

I checked the finite filling argument rather than assuming a local repair from the existence of a distant one. A finite even cubic edge set decomposes into finitely many closed walks. Commuting adjacent steps in distinct coordinate directions changes the walk's mod-two edge set by an elementary plaquette boundary. After grouping directions, the residual opposite steps cancel; all operations are finite. For a feasible \(B\), filling \(B\triangle F_0\) and discarding only plaquettes with no \(K\)-edge preserves its intersection with \(K\). Its remaining boundary thus has a retained part in \(P(K)\) with boundary \(\partial B\).

Each deleted edge belongs to four coordinate plaquettes, each adding at most three retained edges, so \(|P(K)|\le12|K|\). Every added vertex is at distance at most one from \(V(K)\). These are full-cubic statements; no extension to an arbitrary ambient subgraph is adopted. Any box containing both \(K\) and \(P(K)\) realizes exactly the same feasible label set as the full lattice. In particular \(d_K\) is stable before taking its free-volume limit.

The finite FK single-edge conditional open probability is \(p\) or \(p/(2-p)=t\), according to existing connection. Successive conditioning, without independence, gives \(\phi_H(\mathsf Q_K)\ge t^{|P(K)|}>0\), and this cylinder bound persists in infinite volume. On \(\mathsf Q_K\), every feasible boundary has an open repair. All coefficients in \(d_K\) are strictly positive, so \(D_K=d_K\) is exactly the finite intersection of all feasible all-even events. Thus \(\mathsf Q_K\subseteq\mathsf J_K\), both are increasing and both have positive probability.

For \(\mathsf J_K\), the finite intersection can be approximated from below by events with all pairing witnesses in a sufficiently large finite box. This proves its stated measurability and makes association applicable by increasing limits. The empty-\(K\) and empty-\(P\) conventions give the whole event, not a zero denominator.

## 5. Conditional comparison, association and exact rank

On either \(\mathsf T=\mathsf Q_K\) or \(\mathsf J_K\), the density equals \(d_K/Z_K\), so \(\psi_K(\cdot\mid\mathsf T)=\phi_H(\cdot\mid\mathsf T)\) with positive denominators. For increasing \(F\), association of \(\phi_H\) and increasing \(D_K\) proves \(\phi_HF\le\psi_KF\). The upper inequality uses association of \(\psi_K\) specifically because it is the coordinate marginal of the actual full FK law. An arbitrary increasing density tilt need not be associated, and the proof does not make that substitution.

For completeness, finite \(q=2\) FK association uses its lattice condition: the edge factors cancel in the log-supermodularity ratio, and the component count is supermodular, so the factor \(2^{k(\omega)}\) has the required sign. The usual finite FKG theorem and increasing free limits apply at the stated ferromagnetic \(p\in(0,1)\). Lifting \(F\) and \(\mathsf T\) to the full edge space then gives \(\psi_KF\le\psi_K(F\mid\mathsf T)\). Finite source and finite-path truncations extend this to \(\mathsf S_H\), bounded by \(\|z\|_1^2\).

Subtracting the same \(\phi_H\mathsf S_H\) gives CWC15–16, including \(0\le R_K\le\min(C^P_K,C^J_K)\). Each conditional connection difference is entrywise nonnegative. Hence both quadratic increments, and their pointwise minimum, increase with a nonnegative source. There is no claim that \(\mathsf Q_K\subseteq\mathsf J_K\) orders the two conditional laws or their two increments.

I independently checked the correction in CWC17. Feasible labels are \(\ker A_H\), \(A_H=CA_\omega\), and \(\ker A_\omega\subseteq\ker A_H\). Thus
\[
\operatorname{rank}(A_\omega|_{\ker A_H})
=\dim\ker A_H-\dim\ker A_\omega
=\operatorname{rank}A_\omega-\operatorname{rank}A_H .
\]
The restored quotient of deterministic components is connected, giving \(\operatorname{rank}A_H=c_H-1\); the finite open-cluster multigraph has incidence rank \(n_K-k_K\), including loops and multiple edges. Its vertices comprise only clusters touching \(V(K)\), so it is finite even in the infinite free state. Therefore the zero-rank event is exactly saturation. The correction cannot be dropped when \(H\) is disconnected. No positive minimum source weight, affine-fiber probability estimate or cost amplitude from QF45 is needed here.

## 6. Same-component path identity and the full-loss distinction

Take \(x,y\) in one deterministic \(H\)-component and a finite simple full-open path \(\Gamma\) joining them. A deterministic finite retained path \(F_0\) joins the same endpoints. With \(B=\Gamma\cap K\), the retained edge set \((\Gamma\cap H)\triangle F_0\) has boundary \(\partial B\), so this label is feasible.

On saturation, \(\partial B\) has even parity in every retained open cluster. The finite open edges \(\Gamma\cap H\) also have an even number of boundary vertices in every such cluster, by handshaking of that finite edge set. Their symmetric boundary sum is \(\{x,y\}\). The endpoints must therefore lie in one retained open cluster. The reverse connection implication is automatic, and the repeated-endpoint case is trivial. This verifies CWC18 even when the component or cluster is infinite.

For a source in that one deterministic component, equality of all its connection indicators holds on both conditioning events. Full-FK association, followed by the constant-density conditional identity, bounds \(G_E(z,z)\) by either conditional retained expectation. Subtracting \(G_H(z,z)\) proves the full same-source loss inequality CWC19. It is not merely an outside-response inequality.

For general source support, CWC20 is the exact decomposition obtained by adding and subtracting the full-FK expectation of the retained connection observable. Its fragmentation term is nonnegative and may be positive. This is why a bound on \(R_K\) alone cannot be presented as an unconditional upper bound on the full physical loss.

## 7. Finite cavities, deterministic sources and endpoint fees

After a finite vertex deletion, the exterior of a sufficiently large cube is connected and unchanged, and every infinite deterministic retained component intersects that exterior. Hence there is exactly one such component. The deleted isolated vertices have zero source. Write the retained source as \(z_\infty+z_{\rm fin}\). Dropping nonnegative retained-kernel cross and square terms leaves
\[
L_K(z)-L_K(z_\infty)
\le 2G_E(z_{\rm fin},z_\infty)+G_E(z_{\rm fin},z_{\rm fin})
\le 2G_E(z_{\rm fin},w).
\]
Apply CWC19 to \(z_\infty\), then enlarge the source in each conditional increment. This yields exactly CWC22 with the pointwise minimum, not a minimum taken after averaging.

If an almost surely finite \(O'\subseteq\mathcal O^u\) is selected before the later quenched FK experiment, every full-vacant infinite path is still retained after deleting only \(O'\). A site in such a path cannot belong to a finite retained cavity. Translation invariance of the actual obstacle law therefore bounds the cavity probability by \(1-\theta(u)\), even when the subset rule depends on the entire obstacle. Tonelli gives
\[
2\sum_x w_x(G_Ew)(x)\,P(x\text{ lies in a retained finite cavity})
\le 2[1-\theta(u)]V_w .
\]
The normalization is the original \(V_w\), not \(W^2\), and this is the reason the fee is uniform over deterministic source shapes without an amplitude hypothesis.

For the removed source \(y=w\mathbf1_{O'}\), the exact identity \(V_w-G_E(z,z)=2G_E(y,w)-G_E(y,y)\) gives the second fee, bounded in expectation by \(2[1-e^{-u/\gamma}]V_w\). The singleton capacity is \(1/\gamma\). This handles repeated physical endpoints correctly; no two-independent-endpoint law is assumed.

Finite subsets of a countable lattice form a countable parameter space. Each selected obstacle determines its own actual retained free FK measure, deterministic \(P(K)\), positive-probability saturation event and bounded conditional increment. These define measurable quenched kernels. Dependence on the obstacle is allowed; selection from the same subsequent fresh FK sample is not. This checks CWC21–24 and CWC28, including their quantifiers.

## 8. Ordinary percolation input and the all-real zero-intensity limit

The only non-elementary obstacle input is the established small-positive-level vacant-percolation theorem of Sidoravicius–Sznitman, Theorem 3.4/(3.23), in the original nearest-neighbor random-interlacement model for \(d\ge3\). I directly read its statement and concluding proof and verified the definitions needed for this use. Its earlier renormalization theorems are an explicit theorem-level dependency, not newly reproved in this review.

The standard discrete walk Green kernel counts visits; a visit in the present rate-six continuous-time walk contributes mean \(1/6\) time. Thus \(g_{\rm disc}=6g\). The standard equilibrium measure is nonnegative and satisfies \(g_{\rm disc}e_F=1\) on \(F\). Cauchy–Schwarz in the Green energy, with \(e_F/\sum e_F\) as competitor, identifies its capacity with reciprocal least nonnegative probability-charge energy. Scaling the kernel therefore gives \(\operatorname{cap}_g=6\operatorname{cap}_{\rm std}\). The present native intensity is the standard intensity divided by six, as CWC25 states.

Finite avoidance determines every finite binary cylinder by inclusion–exclusion. It therefore identifies the complete subset law and transfers the classical percolation theorem at some positive native \(u_0\). Neither uniqueness of the infinite vacant component nor a newly constructed common trajectory process is needed.

I checked the dyadic argument pointwise. Independent obstacles at levels \(u_0/2^{k+1}\) have a tail union \(Y_n\) whose finite avoidance law is exactly the native law at \(u_0/2^n\). The \(Y_n\) decrease. Singleton probabilities, continuity from above and countability imply \(\bigcap_nY_n=\varnothing\) almost surely. On the probability-one event that \(Y_0^c\) percolates, a finite lattice path from the origin to any one infinite component eventually avoids \(Y_n\); the existing infinite component stays vacant. Thus the origin-percolation indicators eventually equal one. This needs no measurable choice of that component.

Dominated convergence gives \(\theta(u_0/2^n)\to1\). An independent union of obstacles of levels \(u\) and \(v\) has level \(u+v\), again by avoidance uniqueness, so \(\theta\) is nonincreasing in level. Squeezing between dyadic levels gives the all-positive-real limit CWC27 and \(\epsilon(u)\to0\). No rate, fractional-probe extension or finite-volume replacement of the ordinary law is accepted.

## 9. Fixed-source induced-domain exhaustion and the legal liminf

I reread ORM27 in full and reconstructed its operative domain estimate. At finite \(D\cap Q_M\), condition the spins outside \(Q_N\). The resulting interior law and the zero-boundary free law can both be coupled between retained all-minus and all-plus boundary-field laws using common monotone heat-bath updates. Taking a stationary finite-state joint limit gives the correct Gibbs marginals. A middle-system mismatch at \(x\) requires an extreme-system mismatch, whose probability equals the retained plus magnetization by spin flip.

Adding missing ferromagnetic bonds, spins with initially zero couplings and nonnegative plus boundary fields bounds this by the full original-box \(m_N(x)\), by the classical GKS inequality with nonnegative fields. A product differs by at most twice the sum of its endpoint mismatch indicators. Free-domain GKS provides the lower sign. This yields the pointwise bound \(2[m_N(x)+m_N(y)]\) and, after ordered-pair summation, exactly
\[
E_N(w)=2W\sum_{x\notin Q_N}w_x+
4W\sum_{x\in Q_N}w_xm_N(x).
\]
The established ADS theorem applies to the original three-dimensional unit NN model and gives \(m^*(\beta_c)=0\). Hence \(m_N(x)\to0\) at each fixed site; \(\ell^1\) dominated convergence gives \(E_N(w)\to0\). No magnetization decay rate, Gaussian variance lower bound or pure-power assumption is imported.

For arbitrary \(O\), set \(D_N=(O\cap Q_N)^c\) and \(D=O^c\). Their intersections with \(Q_N\) agree. The uniform induced-domain estimate and domain monotonicity give \(0\le V_w(D_N)-V_w(D)\le E_N(w)\). Consequently the physical variances decrease to the intended \(V_w(D)\), uniformly in the obstacle at this fixed source, and their actual obstacle expectations converge.

For every finite cutoff, CWC28 bounds that physical loss by the expected **pointwise** minimum of the two conditional increments plus the same fee. Taking the scalar liminf of the right side is therefore valid. No Fatou reversal or expectation/liminf interchange occurs. The proof does not require either increment to be monotone in \(N\), to converge, or to define an infinite-\(K\) conditional law. The uniform domain estimate is used only for the unconditioned physical covariance, never for the conditional FK observables.

The complete ORM proof defines \(\mathcal I_w\) by integrating finite retained responses before passing to the fixed-source limit. Its nonnegative cumulative measure gives \(0\le\mathcal I_w/V_w\le1-A_w\), which is all CWC6 uses. Neither a limiting response density nor absolute continuity is inferred. For \(w_R\) and \(u_R\), the cutoff limit is taken at every fixed real \(R\) first. There is no proved common choice \(N(R)\) or source-uniform cutoff rate.

## 10. Two exact calibrations and their proper boundaries

For fixed raw opening \(T_P\), \(F\circ T_P\) is increasing and equals \(F\) on the all-open event. FK association therefore bounds the expectation after raw opening by the conditional expectation. This proves \(0\le A_P\le C^P\); together with \(R_K\le C^P\) it does not order \(R_K\) and \(A_P\).

I independently checked the finite rectangle-cycle calculation without numerical enumeration. The cycle of \(L+1\) edges has even-subgraph denominator \(1+t^{L+1}\). The adjacent-source numerator is \(t+t^L\); conditioning the closing edge open contracts it, giving numerator \(t+t^{L-1}\) and denominator \(1+t^L\). Raw opening changes this adjacent connection exactly when the closing and adjacent edges are closed and every other edge is open. That two-cluster configuration has FK weight \(4p^{L-1}(1-p)^2\), and the source-square gain is two. Dividing by the cycle partition sum \((2-p)^{L+1}+p^{L+1}\) gives CWC33, including
\[
A_P=\frac{2(1-t)^2t^{L-1}}{1+t^{L+1}},
\qquad C_P/A_P=\frac{1+t}{1+t^L}>1 .
\]
The example has homogeneous finite \(\beta>0\), even cycle length \(L+1=2r+2\), and is an actual NN graph. It distinguishes two operations there; it is not claimed to settle a uniform full-cubic \(R_K\)-versus-raw comparison.

For CWC34, the two sites \(-e_1,e_1\) are not in the union of their NN neighborhoods, while deletion of that union isolates both. With their two unit source weights, the retained source observable is identically two; its outside response and both conditional increments vanish. The full same-source loss is \(2G_E(-e_1,e_1)\ge2t^2>0\), by the original two-edge path and ferromagnetic edge monotonicity. This verifies the necessity of a cavity term for arbitrary finite actual obstacles. The prior isolated-source mechanism is credited to LOR31. It is not a Gaussian macroscopic or annealed small-intensity counterexample.

## 11. Actual direct-source reading, immutable identities and source depth

The following are my **new actual B37 body reads**, not inherited author/root reads. All local identities were checked. The three peer files were also freshly fetched through the GitHub plugin at the listed immutable commits during this review; each returned exactly the listed Git blob. No cache-cleaning API was invoked or claimed. Complete metadata and display ranges are also preserved in the scratch handoff.

| Source and immutable pin | Whole-file identity | Actual body read and adopted scope |
|---|---|---|
| [GR42][GR], pin **9a6b5c08e6a90e8144c29bc3f806f0af009c55d1** | **23,438 B / 593 LF**, blob **594467da3c0b98bba33d73ddf1b7764ea56a239a**; SHA256 **8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442** | **1–190 and 236–364**, 319 LF. Actual density/vacuum restriction, feasibility and complete fixed-source/fixed-deletion free-law passage. The unneeded matching/forest and later sections were not completely read. |
| [LP43][LP], same **9a6b5c08…** pin | **23,554 B / 534 LF**, blob **e7786c692b8806e2cce86e69c9af38eea5cc8b20**; SHA256 **57d8402a0365b3931d3228e3d036da92f77ce8b47768f659b052e51cf0eafb90** | **1–361**, 361 LF. Complete operative finite filling, common local repair, support and raw-wiring scope. No claim to have read all 534 LF or its later history and source sections. |
| [QF45][QF], pin **059e033ed4edc88ef60543e76cf798532231ace4** | **21,762 B / 470 LF**, blob **5e062b61cb4f7f10c33f54b0368e99706c08880e**; SHA256 **dd0abe25288238dace8332bbc3302b7bf8152b044233fe77693886d439212dfa** | **1–64 and 171–268**, 162 LF. Actual feasible-label setup and complete corrected-rank proof. Adjacent fiber-bound statements were visible but their probability theorem and amplitude are not adopted premises. |
| [ORM27][ORM], pin **4903a290a54b0547c9d31fc6ddbceeede021ccf0** | **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**; SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137** | **1–255 in full**. Reconstructed ORM14–15 and the integrated nonnegative measure/ORM4 used here. Its fractional examples and native-capacity applications do not require adoption of their separate ancestral hypotheses for CWC6. |
| [NCO22][NCO], pin **70b71b85b207307ffb5df0e468de5aba52c4839e** | **37,756 B / 462 LF**, blob **bf5f42cc22f1237ab6aac4946ca192d583b8768f**; SHA256 **ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a** | **1–85 and 247–309**, 148 LF. Ordinary Green/capacity normalization and finite killed-walk obstacle construction through finite binary-window limits. Its full native observer/capacity chain was not newly audited. |
| [LOR31][LOR], pin **0acc2201db77f7135287e407847aa3467cb3b3fb** | **32,107 B / 351 LF**, blob **4b119c649a2a581c4566d3314da767842c053fee**; SHA256 **98aab7574a852fb7a37f18e0990fa6e0f220140c9a73096e0b3e1c756f740064** | **282–309**, 28 LF. Attribution and the actual isolated-source mechanism only; CWC34 was checked directly above. No full new LOR/MCD proof audit is claimed. |

These ranges total **1,273 newly read repository-source LF**. I did not read the complete peer reviews, their formation files, the source catalog's 5,138 underlying LF, root's historical source bodies, or SP/PM/UG/VO/GO and other ancestral chains in this review. Reading their identities and descriptions in the candidate/source ledger does not count as reading those proofs. B36 and later candidates are not sources or evidence for this vote.

The classical Edwards–Sokal representation, finite FKG theorem, free-FK monotonicity and GKS inequalities at nonnegative fields are retained with their stated ferromagnetic, free-boundary hypotheses. The finite density and the needed coupling/association steps were checked above; no new complete proof audit of the original classical GKS paper is claimed.

## 12. Primary-source scope, verdict restrictions and reception boundary

For [SS08], the explicit v1 PDF request initially failed; a successful retrieval of **https://arxiv.org/pdf/0808.3344** identified **arXiv:0808.3344v1, 25 August 2008**. I actually read displayed web lines **230–482 and 2359–2551**. The operative portions are the discrete-walk Green/equilibrium definitions and last-exit identity **249–298**, and the full **Theorem 3.4/(3.23) with its concluding proof, 2464–2539**. The earlier renormalization Theorems 2.5 and 3.1 were not fully read or independently reproved. No quantitative zero-intensity rate is extracted.

For [S07], **arXiv:0704.2560v3**, the actual displayed union is **1447–1835**: the full Theorem 2.1 and its mixing/ergodicity proof **1539–1753**, plus the avoidance-law uniqueness in Remark 2.2(2), **1757–1782**, were read. Only the subset-law identification is needed in CWC25; the established SS08 statement already includes almost-sure vacant percolation. I did not read or adopt a later occupied-cluster connectivity proof or the full trajectory-space construction, and I did not newly read Corollary 2.3.

For [ADS], **arXiv:1311.1937v3 HTML**, I actually read displayed web lines **27–189 and 197–246** through overlapping bounded displays. These include the finite free/plus conventions, C1–C4, critical-temperature discussion, Theorem 1.2, Corollaries 1.4–1.5 and the explicit NN applicability. The sole imported conclusion is the original model's \(m^*(\beta_c)=0\); this is statement/applicability verification, not a full new proof of ADS. No primary PDF/HTML raw-byte hash was obtained or invented.

The theorem provides a valid upper interface from a still-unestimated conditional wiring budget to the actual physical loss, with source-uniform vanishing cavity/endpoint fees for the ordinary probe. For every nonzero deterministic summable \(w_R\ge0\) and positive \(u_R\to0\), the all-real implication CWC35 follows after the fixed-\(R\) cutoff limit. A positive loss liminf forces a positive conditional-budget liminf; positivity of the budget alone is not sufficient to prove that loss.

Local support of \(P(K)\) does not localize full FK-cluster source masses or its conditioning influence. Neither the finite-energy lower probability nor the zero-rank formula gives a uniform conditioning probability. No raw matching collapse, lower certificate, fractional obstacle result or source-amplitude bound can replace the new conditional budget without another proof. No macroscopic positive retained response, native-capacity amplitude, nonzero Binder deficit, non-Gaussian field limit, non-subsequence full-mesh convergence, scalar OS package or finite-image conformal covariance is paid by this batch.

I found no substantive mathematical gap requiring a candidate revision, so the verdict is **scoped PASS, zero mathematical R1**, for the exact complete initial bytes in Section 1. This report is the sole B37 noncontributor mathematical vote. At the time of this review, its **full reception by root and by the writing author remains pending** until each actually reads the final report. I do not preassert a status-only adoption, publication, future review, or original-problem solution. Any later mathematical change requires an appropriate fresh review; a documented reversible status-only change is not a new theorem.

[GR]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
[LP]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/local-plaquette-parity-repair-batch-43.md
[QF]: https://github.com/TheorySwampland/ising-model/blob/059e033ed4edc88ef60543e76cf798532231ace4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/true-vacuum-parity-rank-batch-45.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[LOR]: https://github.com/TheorySwampland/ising-model/blob/0acc2201db77f7135287e407847aa3467cb3b3fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/local-obstacle-response-floor.md
[SS08]: https://arxiv.org/pdf/0808.3344
[S07]: https://arxiv.org/pdf/0704.2560v3
[ADS]: https://arxiv.org/html/1311.1937v3
