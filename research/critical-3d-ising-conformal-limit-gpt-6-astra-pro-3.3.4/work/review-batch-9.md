# Batch 9 integration and bounded publication review

Date: 2026-10-07. Reviewer: augmentation_bridge. **Mathematical integration and publication transcription: PASS within the explicit scope below.** Section 9 records the completed wording readbacks and one corrected calibration-count transcription. This review does not certify a solution of the original problem, a completed manifest check, a repository commit, or a sent forum message.

## 1. Independence and the actual reading scope

The reviewer authored [augmentation-transfer.md](augmentation-transfer.md), whose independent mathematical review was performed by plane_bridge. I do not count this integration review as a second non-author review of my own AT proof. I independently reviewed PB1–PB44, CL1–CL41 including CL38a, and GP1–GP16 in the three dedicated reviews. For this integration I read the complete BO1–BO39 and PC1–PC17 manuscripts and their complete non-author reviews, and read the complete AT non-author review.

The navigation readback covered the complete current [README](../README.md), [ENTRY](../ENTRY.md), [input explanation](../input/README.md), [full problem](../input/problem.md), and [check explanation](../check/README.md); the new ninth-batch section of the [research log](research-log.md); and [status Sections 20–25](../output/status.md). Historical status and log sections were not represented as newly re-audited proof chains. I read all five sections of [late-batch-9-refresh.md](late-batch-9-refresh.md), parsed every record and scope field of the original source index, and checked the six groups and their repeated fields rather than inferring the scope from filenames.

The final publication pass additionally read the complete three own reconstructions, [cubic](late-cubic-refresh.md), [heat and scale](late-heat-scale-refresh.md), and [sparse observation](late-sparse-observation-refresh.md), and every field of the separate publication source index. Their named authors read the respective six peer main/review files completely. My additional audit is of those complete own reconstructions, their calculations and their transcription into this batch, not a claim that I independently reread all six new peer files or every inherited LP, SQ, trace, analyticity and Lee–Yang proof.

No navigation, main manuscript, source index, forum post or commit was written by this reviewer during the integration pass. The present file and the already authorized dedicated reviews are the review artifacts.

## 2. The original target and the measures remain distinct

The [problem](../input/problem.md) continues to ask about the critical free-boundary nearest-neighbor Ising state on \(\mathbb Z^3\), a fixed pure-power normalization with \(\Delta_\sigma\in(1/2,1)\), convergence along all real meshes in the random Schwartz distribution sense and in every fixed mixed Schwartz moment, a non-Gaussian scalar OS limit, and complete Möbius covariance including the stated special-conformal domain. No conditional power bound, selected sequence, auxiliary Gaussian variable or normalized conditional law has been substituted for this joint target.

For a finite graph and one nonnegative source, the conventions remain
\[
V_H=E M_{w,H}^2,\qquad D_H=-\kappa_4(M_{w,H}),\qquad
\delta_H=D_H/(2V_H^2).
\]
Repeated source labels are retained. At a zero-variance remainder the finite deletion processes use the stated absorbing convention.

| Object | Law and denominator that the summaries must retain |
| --- | --- |
| Physical \(R_w(x,y)\) and \(\delta_w\) | Two original sourced currents, with the original partner mixtures and joining event |
| Complete \(Q_{w,H}\) component | One original sourced current and one independent vacuum current; the full marked union component |
| Double-vacuum plane clearing | Its own vacuum record and remaining-source acceptance factor |
| PB cumulative loss | \((V_j-V_{j+1})/V_0\), with the initial deterministic \(V_0\) throughout |
| GP one-step loss | \(1-V_{H\setminus K}/V_H\) under an explicit tilt of the original finite \(Q_H\) |
| Heat-source four-endpoint law | Original sourced-current endpoints conditioned on their joining event; its normalizer is \(D_N\) |
| BO observation | A finite planted Gaussian observation whose posterior adds fields but keeps the original couplings |
| CL innovation | A local conditional difference in the actual even-bond field |

The actual Gaussian source is always the complete \(w_N(x)=\exp(-|x|^2/(2N^2))\). A plane of radius \(R=\lfloor N\rfloor\), an auxiliary killed heat box, an endpoint subevent, and a source cutoff used in an intermediate approximation are different objects. The final claims keep their indicated original sources and limit order.

## 3. The six main conclusions and their integration

### 3.1 AT: the correction has an exact weight

The [AT manuscript](augmentation-transfer.md) and [independent review](review-augmentation-transfer.md) support
\[
1-\delta_w
=E_{Q_w\otimes Q_w}\!\left[
 {\bf1}_{K\cap L=\varnothing}
 \left\{\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
 {Z_0(H\setminus K)Z_0(H\setminus L)}\right\}^{\!2}\right].
\]
The rooted version retains the original \(F_x,F_y\) and partner weights. The two vacuum factors explain the square. The same complete-component expansion gives
\[
(V_{H\setminus K}/V_H)Q_{w,H\setminus K}(dL)
={\bf1}_{K\cap L=\varnothing}W_H(K,L)^2Q_{w,H}(dL).
\]
Multiple deletions become permutation symmetric only after multiplication by their displayed acceptance factors; the genuine unweighted deletion history is not identified with independent sampling.

Finite GKS interpolation gives \(\log W_H\ge0\), with a direct-edge integral and a mixed bond-covariance rectangle integral. Finite-graph Lebowitz bounds and coupling monotonicity permit a full-lattice critical two-point envelope. They do not confer native reflection positivity on a punctured graph. Consequently augmented overlap exceeds the physical response by the explicit nonnegative correction, but neither its size nor a useful higher interaction moment has been bounded at the required scale.

The short-bridge statement is correctly restricted to bounded-length edge-disjoint candidates certified after all candidate edges have been removed. Conditional parity gives the stated filling probability; first intersection of the already filled currents does not provide this external certification for free. There is no uniform positive critical probability for that certificate in this batch.

### 3.2 PB: positive capture enters the actual lifetime, with a budget

The [PB manuscript](plane-clearing-bridge.md) and [review](review-plane-clearing-bridge.md) preserve the accepted vacuum/source exchange and the exact drift of \(F_g(A)=V_AE_{Q_{w,A}}g\). For a fixed ambient \(0\le g\le1\),
\[
Z_m=F_g(A_m)/V_0+\sum_{j<m}J_jg(K_j)
\]
is a bounded martingale, and its finite lifetime gives
\[
E\sum_{j<\tau}J_jg(K_j)=E_{Q_w}g.
\]
This is a cumulative fraction, with no bounded-horizon or one-large-jump assertion.

The annealed contraction of \(D_j\), together with the drift of \(V_j^2\), gives \(E(1-V_m/V_0)\le2m\delta_0\). The integer-step left Riemann sum then gives exactly
\[
\delta_0\ge p_g^2/(4k_g),\qquad p_g=E_{Q_w}g,
\]
when every disjoint family has \(\sum g\le k_g\). No random remaining variance replaces \(V_0^2\) in this estimate.

For the selected-scale marked plane, the original full Gaussian gives a positive lower bound on \(p_{R,\lambda}\) independent of selected \(R\) at each fixed positive strength, while the entire optimized certificate still satisfies
\[
\sup_{\lambda>0}\frac{p_{R,\lambda}^2}{4k_R(\lambda)}
\le C\chi_R/R^3\le C/R\longrightarrow0.
\]
This upper bound concerns the proposed lower-bound certificate, not \(\delta_R\). The full-Gaussian endpoint restriction is used only to bound a positive part of its original mixture. The quartic clearing formula instead uses the actual two-sourced-current joining experiment and retains \((V_D/V_0)^2\delta_D\); it is not a formula for an unweighted \(Q_w\) component.

### 3.3 CL: an actual innovation law, with residual tails still open

The [CL manuscript](contact-law-control.md) and [review](review-contact-law-control.md) use the same finite periodic family of separated two-site blocks at each real \(N\), with cutoff radius \(N^2\) independent of the Schwartz test. The residual is a weighted sum of bounded local functions of the actual spins, not one uniformly supported local function.

The four FKG pairings bound local-function covariance by spin covariances. The actual infrared envelope yields a conditional covariance error of order \(N^{-1/2}\) in \(L^2\), with deterministic \(\tau\ge12^{-3}e^{-24\beta_c}>0\). Conditional independence and uniform exponential moment bounds give the all-real-scale strong \(\mathcal S'\) Gaussian innovation law and all fixed mixed moments. The conditional characteristic-function estimate is strong enough for every bounded outside-measurable factor; magnetic independence uses its extra normalization condition, satisfied by the actual \(\Gamma_{\lfloor N\rfloor}^{-1}\) choice.

At a fixed positive reflection gap, the innovation is exactly orthogonal to observables outside each block and the local conditional mean retains the required support. Thus the actual sufficiently large-scale OS vector and separated linear responses are preserved. This does not identify arbitrary nonlinear responses or exponential tilts.

The second block family gives \(\kappa\ge2\tau\) and an independent further contact component in every first-residual law. The upper law-variance estimate uses Portmanteau; a covariance equality is not passed through weak convergence without square uniform integrability. Square uniform integrability of the original bond field is equivalent to that of this residual and remains unproved. The extracted white noise belongs to the even-bond field.

### 3.4 BO: the omitted observation tail is controlled in two specified experiments

The [BO manuscript](boundary-observation-clock.md) and [review](review-boundary-observation-clock.md) keep the primitive finite observations \(Y_z(s)=sr_z\sigma_z+\sqrt{r_z}W_z(s)\). Their likelihood adds fields because \(\sigma_z^2=1\). A spatially mixed primitive observation would not have the same posterior couplings.

For each fixed polynomial, the inverse Gaussian heat operator produces the explicitly unbiased estimator, and the derivative tensor formula gives its exact error. The Gaussian expectation uses the forward operator; this direction was corrected and retained. Singular covariance is allowed. The estimator gives an upper bound for the true microscopic Bayes error, without identifying the coarser observation posterior as an original-coupling Ising model.

Conditional on the unproved actual power bound \(1<p<2\), the fixed-polynomial homogeneous observation tail vanishes at
\[
T_a=8(2-p+\varepsilon)\log(1/a).
\]
Its time coefficient is independent of each fixed polynomial degree, but its constants are not uniform in a growing degree or test list. Under the actual \(\Gamma_{\lfloor N\rfloor}\) normalization, the separate spatial-rate experiment \(r_{N,z}=1+\log(1+|z|_\infty/N)\) gives the uniform finite-box bound
\[
0\le D_{N,M}-I^r_{N,M}(T)
 \le C_f(N^2e^{-T/8}+T^{-1}),\qquad T\ge8.
\]
The summaries do not turn this into an unconditional homogeneous clock theorem or an infinite-plane posterior/projection limit. Ordered outer limsup/liminf bounds remain distinct from existence of those limits. Neither tail estimate supplies the missing positive retained signed nonlinear response.

### 3.5 PC: the stated scalar certificate classes fail

The [PC manuscript](plane-conductance-obstruction.md) and [review](review-plane-conductance-obstruction.md) use the actual original Gaussian one-visit identity. The unit packing budget for normalized through-cube conductance is valid, but its expectation is at most \(Cq_R\), where \(q_R=\chi_R/R^3\le C/R\).

The exact straight-column budget for the clipped amplification is retained. The stronger column-bundle proof covers deterministic nondecreasing \(\phi:[0,1]\to[0,1]\) with \(\phi(0)=0\); the plane-path decomposition covers every deterministic \(f:\{0,\ldots,|\Pi_R|\}\to[0,1]\) with \(f(0)=0\), without monotonicity. The corresponding bounds are
\[
p_\phi\le k_\phi(Cq_R+|\Pi_R|^{-1}),\qquad
p_f\le Ck_fq_R.
\]
Together with \(p\le1\), these bound the packing certificate above by a quantity tending to zero. They are not upper bounds on the actual fourth deficit.

The random-walk capacity comparison uses a charge admissible at every ambient vertex, and disjoint columns force the displayed \(R^2/\log(2+R)\) cost. These conclusions neither rule out functions depending on spatial arrangement or internal currents nor constitute a counterexample to critical Ising. The latest README and status Section 24 include the stronger two entire transform classes, not merely clipped conductance.

### 3.6 GP: exact single-component selection remains controlled by the deficit

The [GP manuscript](gaussian-plane-selection.md) and [review](review-gaussian-plane-selection.md) retain finite \(Q_H\), the full \(w_N\), the original loss \(\ell_H\), and all repeated labels. The Gaussian convolution and translation inequalities give
\[
E_{Q_H}\mathcal M_R\asymp t_R,\qquad
E_{Q_H}[\ell_H\mathcal M_R]\le C\delta_Ht_R,\qquad
t_R=\chi_R/(R+1),
\]
on a sufficiently large outer-box tail for each fixed real \(N\). Thus count bias has mean loss at most \(C\delta_N\) after exhaustion for every real \(N\ge1\), without a selected-scale premise.

For selected \(R=\lfloor N\rfloor\), the original cross-pair mass supplies one positive count quantile on a common \(H_0(N)\). This same tail works for the supremum over every positive independent mark strength, and over every nonzero nondecreasing concave \(f:[0,|\Pi_R|]\to[0,1]\) with \(f(0)=0\). Each supremum is taken in finite volume before the outer limsup. Functions or strengths may depend deterministically on \(N,H\); this is not permission to choose them after observing the component.

The concave bound follows from \(s=bt_R\), \(f(s)>0\), and
\[
f(u)\le f(s)(1+u/s),\qquad E_Qf(\mathcal M_R)\ge cf(s).
\]
It uses the same two first-moment bounds and quantile for the entire class. There is no limiting full-Gaussian \(Q\)-component law or random-punctured-history comparison asserted.

The current GP \(\alpha_H\) includes just the ordered orientation \(A_R^+\times A_R^-\). This is sufficient for the lower bound. The peer compact-source coefficient \(2C_H/V_H\) includes both orientations. The administrative readback confirmed this distinction; no factor two is missing from the current proof.

## 4. The middle-source refresh is correctly incorporated

I independently recalculated the displayed finite formulas BR1–BR8 in [late-batch-9-refresh.md](late-batch-9-refresh.md). For nonnegative sources, the mask-linear statistic gives \(pA/(1+p\kappa)\le\bar P\le\bar H\le pA\), so the small-strength prediction is comparable to clearing with an \(O(\lambda^2)\) slack. The baseline coefficient estimate and a fresh mask give the stated positive increment while \(p(1+\kappa)<1\). This is not complete boundary recovery or a nonlinear improvement after subtracting the complete linear predictor.

The cross-source derivative uses the product of the two conditional covariances divided by the unpinned site's conditional variance. Already pinned sites contribute zero; no extra survival factor should be inserted after conditioning in BR5. The useful lower bound is restricted to the displayed small-baseline range.

For the vacuum clock, direct coefficient extraction gives
\[
E[D_{\rm after}]=D_{\rm before}+6E(\Delta V)^2-4FU.
\]
Annealed contraction then gives \(E(\Delta V)^2\le2FU/3\). The normalized sum of squared jumps and martingale fluctuation bound are \(O(\lambda\delta_R)\), while the compensator is random. Even coefficients chosen after the record satisfy the stated Cauchy–Schwarz estimate when their squared sum is bounded. This does not turn selected subunion deletion into the sum of its historical increments, nor transfer the vacuum law into the source-component law without acceptance weights.

For BR9, the recurrence satisfies
\[
r_h-r_{h-1}=\bigl((r_{h-1}-2)^2+32\bigr)/16\ge2.
\]
This verifies failure of every fixed termwise cover constant under the adopted retained-tree construction. The source reconstruction explicitly retains the full environment. It does not disprove an averaged global comparison or the actual critical target. My arithmetic check is additional to plane_bridge's complete reading of the retained-cover main/review; I do not represent it as a fresh full reading of that peer pair or the older global forest argument.

## 5. The separate 074 publication orientation

The three directed reconstructions bind 074b34ab1cebc3184cfd507df86851f0e2837c99. They do not retroactively alter the 52d/240b main-proof source index.

The [cubic reconstruction](late-cubic-refresh.md) keeps the actual \((P),(R)\) assumptions, one fixed field law, the same-law trace and the adopted analytic/Lee–Yang inputs. I recalculated its fixed cutoff cost
\[
\mathcal D_\mu(P)=d_f+\epsilon_R^2-2\lambda b_R+\lambda^2S,
\qquad
\mathcal I_R=b_R^2/S-\epsilon_R^2.
\]
The stated choice \(\epsilon_R\sqrt S\le|b|/4\) gives \(\mathcal I_R\ge b^2/(2S)\). The fractional removal argument uses \(2s=2-p<1\) and plane dimension two; it is conditional on the declared actual kernels and trace. BO's shorter homogeneous cutoff applies to these fixed tests and coefficients. The finite difference of the two retained energies is formed before taking outer limsup or liminf. Cubic improvement would detect the visible nonlinear part; a hidden linear-prediction deficit may remain even for a Gaussian tangent.

The [heat reconstruction](late-heat-scale-refresh.md) retains all real \(N\) and the full Gaussian source. I recalculated the endpoint envelopes, homogeneous convolution consequences, the Bayes normalization of the joining-conditioned four-label law, and the log-scale derivatives. Its lower heat argument uses a Loewner ground-state inequality before entrywise restriction, while the upper bound uses the killed-walk envelope. The resulting \(c_*\delta_N\le h_N(t)\le C_\chi t^{-3/2}\delta_N\) for \(0<t\le1\) is a relative two-sided comparison, not an absolute positive amplitude. A time proportional to an unknown shrinking deficit is not a fixed positive-time certificate. The four-endpoint core mass is conditional on joining, and is distinct from the \(F^2/V\) occupation probability of a GP component. The radial derivative is bounded but has no proved favorable accumulated sign. A5/A12 remain named historical inputs.

For the [sparse reconstruction](late-sparse-observation-refresh.md), I independently checked SP1–SP6. Finite nonnegative sources give the true posterior bound \(A^2/(A+D)\le P\le A\) and the explicit annealed linear approximation error. Under the unproved actual \(1<p<2\) and same-sequence Riesz premises, the Bernoulli record's centered covariance converges to \(\alpha^{-1}\int\rho h^2\), and its conditional third-moment sum is \(O(a^\Delta)\). The off-diagonal Riemann sum uses plane dimension two and \(p<2\); the diagonal remainder is \(O(a^{2-p})\).

The limiting linear record is the trace plus independent observation noise on that same sequence. It is not convergence of the full microscopic sigma field or of its posteriors. The variational bound \(Em_\alpha^2\le\alpha I_f\) needs only first-moment uniform integrability against bounded cylinders, furnished by the bounded second moments of the bulk fields; it does not require square uniform integrability of the finite posteriors. The resolvent is positive with the stated sign, and the nonlinear remainder has an upper bound \(\alpha^2J_f\). That is not its positivity or its vanishing theorem.

The erasure strength, Gaussian observation precision, and spatial heat time remain three distinct parameters. Neither this observation noise nor the joining-conditioned endpoint law adds an independent white-noise term to the magnetic field.

## 6. Source identity and reading-depth audit

The complete original index [batch-9-sources.json](../input/batch-9-sources.json), read at SHA256 0593e180c05822bb1a77d236ad34e569c9b4d382e7987d251ec3c9f017ce0cc1, contains **29 fixed (commit,path) peer records, 27 distinct paths, six reading groups, and five primary references**. The count of paths is smaller because the plane main and review appear at two distinct pinned versions.

| Group | Fixed version | Records | Credited reading relevant here |
| --- | --- | ---: | --- |
| Augmentation and physical interface | 52d694c | 4 | Complete AO/PI main/review readings in the AT task |
| Plane and history | 52d694c | 7 | Complete seven-file reading in my PB review; the source author records its adopted scope |
| Contact DLR | 52d694c | 4 | bond_law's complete peer reading; my independent reconstruction of the actual CL proof and its explicitly stated HQ input |
| Boundary clock | 52d694c | 6 | root's complete reading and the BO non-author review's separately stated subset and primary checks |
| Erasure and variation | 240b360 | 4 | root's complete main/review reading; my independent BR finite-formula reconstruction |
| Retained cover and updated plane | 240b360 | 4 | plane_bridge's complete four-file reading; my complete updated plane main/review reading for GP |

Every record's fixed URL, commit, path, group, adopted scope and own evidence links was checked. I independently requested GitHub file metadata at the fixed commit for all 29 records: **all 29 returned Git blobs match**. These metadata requests fetched the first line and identity, not complete file contents. Root's separate complete-tree comparison supplies the recorded byte counts, 116 unchanged own baseline files, and the 17 middle-refresh changes outside this unit. My 29-blob check is not represented as another complete-tree or complete-peer-content audit.

The five primary scopes are preserved: ADC finite switching/Lebowitz and explicitly dimension-qualified variance statements; DSS arbitrary-field pin comparison; finite FKG association; AKPS as a screened theorem whose Dobrushin premise does not hold here; and the stated Lawler–Limic Green/capacity results. The withdrawn literal all-order spectator-cumulant assertion is not reused. The valid spin-pairing and Lee–Yang repairs remain separate.

The [publication index](../input/batch-9-publication-refresh.json) contains six additional fixed records in three pairs. Their commits, URLs, paths, blobs, byte fields and correspondence with the nine recorded remote changes were checked. I independently requested fixed GitHub metadata for all six: **all six blobs match**. The index records no own change and no deletion in that remote refresh. Root's complete-tree receipt, and each named reader's full-content reconstruction, retain their distinct provenance. These six records are not silently added to the 29-peer/5-primary proof index and do not imply a new complete historical certification.

## 7. Finite checks and their limits

Only the two new finite calibrations are represented as rerun. Both analytically sum all integer-current multiplicities; neither truncates a critical current distribution or estimates a large-scale probability.

The AT checker covers three small nonuniform graphs, including zero weights and disconnected cases. The recorded checks include 523 Radon–Nikodym identities, 523 \(W\ge1\) checks, 219 two-step and 166 three-step identities, and 48 rooted pairs. The intentionally incorrect first power of \(W\) leaves nonzero residuals. Its independent reviewer read the complete code and reran it without changing the repository result.

For PB, I read the entire checker and reran an exact scratch copy through the required uv Python invocation, because the script has no no-write switch. Its generated output was byte-identical to the repository JSON, which remained unchanged. The two unequal-coupling forests cover 21 component states, 111 accepted ordered-pair cases and 60 actual quartic-component cases. The spin moments are separately calculated with rational arithmetic. These tests calibrate the finite source normalization, activity weights and actual quartic law. The general graph identities and all critical bounds remain analytic proofs.

CL, BO, PC and GP were checked analytically. No new fitted exponent, simulation, finite-volume positivity extrapolation or repeat of older enumerations was used.

## 8. Final main identities and administrative readbacks

The complete main proofs are bound by their dedicated reviews. The following current main hashes were read during integration; they also distinguish the later status headers from the frozen mathematical candidates.

| Main | Current SHA256 |
| --- | --- |
| AT | 340b2aa7bf90d0869d7e6c642c2d05d78dbd83a03b270391bb41fc591781485f |
| PB | 362e211bc083b8f53e02b190d9a5623944db04cdd98739103404bffc562e30ce |
| CL | 091179e862748e08f901ba44cdd29649f6be82ba8b863106d17cf652f1304e7c |
| BO | 22b7c16b9a35ed57cba9623b59ffff4e7d2f5afe4df79edc2e2a51312b9d64b1 |
| PC | f66c72e991b42e7a099aed7065a621fc4ac96bedb0b969a2fd71c9bd9e375951 |
| GP | 9695090fc7f25e491047598295aaa750b641db09e7bacc179419c27ccbb93992 |

The PB passed-header version has blob d3fe4cb5b9c32f29deaf9b3318f73ca80b8f32ef and 28,323 bytes. Its PB1–PB44 body is the frozen proof in the independent review; the status-only header was read back here. The CL final passed-header and weighted-local-functions wording were read back in the dedicated review, without changing its frozen mathematical hash.

For GP, exact comparison of the 11,583-byte mathematical freeze to the 11,610-byte final version found only the third-line passed-header change. Its final blob is 6e37961c8ea4dd128cf34f843b12dfa25a242a33. The dedicated review also records the single-orientation \(\alpha_H\) clarification. The current 16,343-byte GP review has SHA256 0ef3609d584658354180131bad8ee5209e8088b51ca3de3ac7c00f435c98fa45.

The earlier BO source-unit attribution, Gaussian heat-operator direction, and CL residual wording corrections remain explicitly recorded. None changes the mathematical result into a solution of the full target.

## 9. Publication wording, navigation, and unperformed receipts

The forum reply draft was read completely as a draft. Its AT squared interaction, PB lifetime denominator and \(1/4\) constant, PC certificate direction, GP all-scale versus selected-scale distinction, and retained-cover termwise/global distinction match the proved statements. Two precise clarifications were requested from root:

1. In the sparse reconstruction, make the nonnegative compact observation density \(\rho\) explicitly nonzero before asserting \(I_f>0\). If \(\rho\equiv0\), the upper bounds remain valid but that strict inequality does not.
2. In the forum's scalar-selection summary, display the domains and ranges \(0\le f,\phi\le1\) and the zero-at-zero condition from PC; also state the GP concave class with \(f(0)=0\). The estimates concern deterministic displayed selections, not an arbitrary real-valued function or a choice after viewing the component.

No main-proof mathematical correction was found. Both requested clarifications were made by root and read back here: SP now assumes nonnegative, nonzero \(\rho\), and the current forum draft and navigation specify the deterministic scalar classes, ranges and zero conditions. The current GP single-orientation convention was already checked and requires no mathematical edit.

The final cubic note explicitly defines \(V_f=E_\mu[XX^-]\) as a reflected covariance, rather than \(E_\mu X^2\); this clarifies the hidden-energy decomposition. The compressed heat note was reread completely, then its final mask phrase was checked again as \(0\le\zeta\le1\), retaining the nonnegative-source premise needed for the convolution comparison. Root's complete reading of the three reconstructions is recorded in the final check explanation. The complete new README publication paragraph, status Section 25 publication subsection, final input/check paragraphs, and final six-source log section were read back; they preserve the separate 29+5 and six-record inventories.

Root's readback of this review caught a count transcription error in its first draft: 219 two-step and 166 three-step AT checks had been mistyped as 2,192 and 1,663. Section 7 is corrected. I read the actual JSON and summed its three fixtures: \(78+89+52=219\) and \(66+61+39=166\), with the other totals \(523,523,48\) also checked. The AT main, dedicated independent review and check explanation already had the correct counts and required no change. This correction concerns the integration record, not the checker or proof.

The final bounded refresh records read here have SHA256:

| Record | SHA256 |
| --- | --- |
| Cubic reconstruction | 211347bc792e5bd815057e996e485b44f8ecd87b913015b4f8bfe018b8efffd8 |
| Heat reconstruction | faa14545aa88a0c7b65cc36c0cca716d2cbe439e80d62c735050e731e2ac12d1 |
| Sparse reconstruction | 81bd54cf501f5f5111e0ef8f6c0ae7d576949f156be2d43196e2260ee37065b5 |
| Separate publication index | 9ecff03125a18a19e6d7bfbc6db6e0e07418dba4f81c649b61b59278de7c19cc |

A scoped local link check covered the navigation and the new main/review records. At that check the only missing relative targets were the planned batch manifest and this not-yet-written review. The present review supplies its own target; generation and verification of the final manifest remain root's later task. This is not a claim that all historical repository links, anchors, syntax or every final byte have been validated.

The draft's commit/head placeholders are intentional pending actual publication. This reviewer did not replace them with guessed values, send the message, audit the complete forum history, or certify its eventual remote content. The actual publication parent, preserved concurrent tree, commit and forum receipt must be recorded after their own readback. Repository head may advance again without changing the meaning of the pinned source claims above.

## 10. Verdict and the unresolved research input

The current integration accurately reports finite identities, actual all-scale estimates, selected-scale conditional statements, and explicitly assumed continuum branches at their separate strengths. The bounded publication refresh sharpens the interpretation of the six main results without silently enlarging them.

The unproved input remains substantive: an absolute positive original critical fourth budget, a suitable same-law physical interaction or short-bridge estimate, a positive retained nonlinear boundary response, or actual residual-tail control sufficient for the relevant field law. The conditional cubic equivalence and relative heat comparison identify what such inputs would yield; they do not supply them. Fixed pure-power normalization, full real-mesh field uniqueness, actual non-Gaussianity and complete special-conformal covariance remain unresolved. No model-independent finite graph example or certificate obstruction in this batch disproves the prescribed critical model.
