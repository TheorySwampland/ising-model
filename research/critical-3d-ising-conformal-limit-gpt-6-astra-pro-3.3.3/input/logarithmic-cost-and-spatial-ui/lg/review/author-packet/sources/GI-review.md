# P32 independent review: guarded whole information and rare-answer tail

Unit: Ising 3.3.1. Reviewer: `/root/p26_review`, independent nonauthor. Date: 2026-10-09 UTC. **Final mathematical verdict: GI PASS, TP v2 PASS, overall PASS in the exact scopes below.** No mathematical correction was required. The two manuscripts prove finite actual guarded information, explicit scale-dependent upper bounds and a genuine common-answer tail payment. They do not prove an o(log(1/delta)) bound, uniform non-Gaussian amplitude or the original conformal scaling limit. All original O1–O5 remain open.

## 1. Complete manuscripts and exact final identities

| Label | Scratch author file | Canonical destination | Final identity |
|---|---|---|---|
| GI | `p32-covariance-guarded-information-bound.md` | `work/ns-covariance-guarded-information-bound.md` | **19,680 bytes / 303 LF; SHA256 `4f08f8279f0ff05c446938100d8e76bb2c983dea4b176ccaebc4435939086fb0`; Git blob `64d5907b3ae86b2619c66254aa01853b12004d9c`** |
| TP v2 | `p32-tail-rare-answer-entropy-v2.md` | `work/ns-rare-answer-tail-information.md` | **22,767 bytes / 321 LF; SHA256 `0061a47d5524fc9a819c328459fa029405b4d47cebbc2268b06930a6b15d4da8`; Git blob `78ffedfca7b07a3f1cd54fd532e886618cd248ae`** |

GI was freshly read completely in ranges 1–165 and 166–303: all GI1–29 and every untagged proof, scope, passage and attribution paragraph. TP v2 was freshly read completely in ranges 1–175 and 176–321: all TP1–27 and every untagged argument, limit and source paragraph. The entire 48-LF TP v2 author ledger was read at both the initial and final versions.

GI remained byte-for-byte unchanged. The initial TP v2 freeze was 22,692 bytes / 321 LF, SHA256 `97a28399c406e4416ec812c83fe91abbdbe86c33a48737333d8238a26a6229bd`, blob `4d8fa3433ed09fa77f5cce4b24bf8a0c5c09e9cd`. The author made exactly three changes: a spacing backslash in TP9, another in TP20, and an explicit sufficiently-small-delta qualification so the CR-family application satisfies its already required K>2log2. Reversing only these three changes reconstructs the exact initial SHA256 and byte count. The final reviewed scope retains the K restriction; no fixed-K theorem or mathematical formula changed. The final TP ledger is 2,674 bytes / 48 LF, SHA256 `644aa9d34454256cb36baa216ef5fd3fa19bbb7e488b47a9931b8de1558ec523`, blob `66beb3e3c05c810322137c5a2f76769740872d67`.

Root authors GI and contributes the reverse-GKS/guarded marked bound to TP. p26_native authors the tail partition calculation, tangent-potential decomposition, common-answer payment and full TP v2 application. Their checks are author-side and are not counted as independent review. I supplied no new theorem, extension or proof repair. All reconstruction below checks what the supplied proofs already state. No mathematical program, graph enumeration, simulation, symbolic calculation or proof checker was run. Metadata hashing and exact editorial comparisons are not mathematical verification. Canonical, peer and previous frozen review/manuscript files were not edited.

## 2. GI: observation class, proper density and the marked ceiling

**GI1–5.** The experiment remains the original full Gaussian P with ordered generating pair and independent ordered target pair, including every repeated label. N1 is the existing proper finite first-source measure of mass c, with initial mark marginal Γ=ξP_U; the conditional likelihood at fixed U is Z/ξ, not Z or Z/c. GI applies to any legitimate common stopped observation sigma≤T with the original local kernels and actual terminal covariance ratio kappa_sigma≥rho. Since edge deletion only decreases kappa, the same bound holds at every prefix up to sigma. This is a genuine restriction on the observation class, not an assertion about the unguarded old T.

Applying GKS first to S and xy and then to S△xy and xy gives GH(x,y)≤gH(S△xy)/gH(S)≤1/GH(x,y). The second use has the correct direction: its left product source is S. Source and target ratios are positive on the retained feasible component; other feasible even-source components cancel. Repeated endpoints, including x=y, cause no exception. The proof does not bound the source partition gH(S) itself below. Dividing by the original G0 and using the actual covariance guard gives rho≤Z≤Bxy=1/(rho G0²) along the entire observation, including its endpoint. At time zero kappa=1 yields 1≤ξ≤G0⁻²≤Bxy and hence log ξ≥0.

For CR's nu, the prospective guard tests the post-deletion covariance before either parity answer; the graph after deletion does not depend on that answer. Thus every answer that is actually read has post-covariance at least rho G0 even if it immediately crosses the likelihood threshold. A guard stop keeps the prior graph, and T stops before a separating deletion. Initial and terminal crossings are covered. Bxy is a bound depending on initial marks, not a numerical bound by Λ. The historical statement that crossing can overshoot Λ remains intact.

The finite GKS proof passes to fixed-source, fixed finite-deletion critical prefixes through KS with positive limiting denominators. The original-lattice MMS/H envelope is never applied to an adaptive H. GI3 is imposed on the already constructed actual observation, so no threshold-indicator weak convergence is needed.

## 3. GI: fixed-scale finite whole entropy before any entropy subtraction

**GI6–11.** The original conditional entropy chain has only the first-colour Bernoulli term: the second-colour kernel is unchanged and observation flags are deterministic. The complete chain is the already proper stopped-law extension of the finite-cylinder identity. At fixed U=u, the RN density of the changed conditional law is Z_sigma/ξ. Its pointwise bound Bxy/ξ gives D(hatK||K)≤log(Bxy/ξ), with nonnegative finite right side because ξ≤Bxy. No conditional probability is accidentally normalized by the full mass c.

I checked the full Gaussian integration explicitly. Γ(a,b,x,y)=w_aw_bw_xw_y g(ab△xy)/V² with its actual even spin correlation in [0,1]. Original path GKS gives log(1/G0(x,y))≤bt|x−y|_1. The distance sum is bounded by 2W_R³ M_(1,R); multiplication by 2bt produces exactly the coefficient 4bt in GI10. The log(1/rho) term uses the exact Γ mass c, not the crude W_R⁴/V² domination. W_R is Gaussian coefficient mass and remains distinct from susceptibility Theta_R. V is strictly positive, and all these Gaussian sums are finite at each fixed real R. This establishes the required marked integrability without H or a query-count/detour moment.

Therefore the complete nonnegative history cost is finite at fixed R for every initial event A and every observation in GI3's class. This is an upper bound on the whole cost, so each nonnegative allocation in CR32 is then finite as well. Neither summability nor this finiteness implies a uniform large-R bound.

**GI12.** Only after GI10–11 is it legitimate to expand the entropy difference. The negative part of Z log Z is bounded pointwise by 1/e; its positive part is at most Z log Bxy. Proper change of measure transfers the latter to the already finite initial integral of log Bxy against Γ. Likewise 0≤log ξ≤log Bxy under Γ. Thus both terms in GI12 are finite and the identity is not infinity minus infinity. The conditional-chain proof and the direct expansion give the same initial subtraction, with ξ retained as a genuine nonconstant density.

## 4. GI: old normal-completion domination and the successful-mass coefficient

**GI13–17.** UF's dominated submeasure is the old full-T normal-completion measure zP, 0≤z≤1. Pushing it to sigma gives f_sigma=E_P[z|F_sigma]∈[0,1]. The remainder h_sigma=Z_sigma−f_sigma is the positive pushforward of old N1|E, with initial marginal Γ_E and mass m. This is a decomposition of an already defined measure for the estimate; it neither observes future E at sigma nor conditions the active query kernels on E.

The scalar inequality f log r≤r/e for r>0, 0≤f≤1 is correct. For r≤1 its left side is nonpositive; for r>1, log r/r is maximized at r=e. In the application f_sigma≤Z_sigma as well, so its negative logarithmic part is bounded by Z_sigma log⁻Z_sigma≤1/e. For the successful part h_sigma≥0, log Z_sigma≤log Bxy gives h_sigma log Z_sigma≤h_sigma log Bxy. The latter integrates exactly to Γ_E's marked log Bxy integral. Combining these with GI12 gives GI16, including Γ(A)/e and the nonnegative initial entropy subtraction. No probability normalization or source mass is lost.

The leading marked logarithm consequently has old successful mass m_A=Γ_E(A), not the full c mass and not CR's new crossing mass n_A. On the full mark space m≤2 on the stated small-deficit family. The remaining normal-completion part costs at most Γ(A)/e. This does not apply a UF entropy bound to CR's new failure flag; it uses the dominated old completion submeasure only, pushed to the same sigma. These distinctions are essential and are correctly maintained.

## 5. GI: Gaussian tails, exact H-family rate and late moments

**GI18–25.** The all-label four-spin Lebowitz upper bound is used before integrating any marks. For each of its three pairings, summing the other three physical labels gives exactly w_R(z)F_R(z)/V_R. Hence every one-coordinate Γ marginal is bounded by 3varrho_R; independence under Γ or Γ_E is not assumed. IM4/7 give varrho_R(z)≤CR⁻³ exp(−|z|²/(2R²)) at all real R≥1. The inequality exp(s(u+v))≤(exp(2su)+exp(2sv))/2 and Gaussian completion of squares give the joint exponential moment stated in GI20 without needing joint independence. Its linear-distance consequence and original path lower bound prove the unconditional O_t(R) ceiling in GI21, retaining m_A and Γ(A)/e.

The sharper bound uses exactly IM-H. I additionally reread IP's displayed envelope and surrounding scope (LF89–106): it is the same inner/outer bound with F0=Theta_R and one fixed constant on one family. No new scale list, intersection with an arbitrary collapse sequence, or all-real uniform H assertion is inserted. IM13 lower-bounds only the original G0 by c_H(Theta_R/R³) exp(−C_H|x−y|/R). With S_R=log(2+R³/Theta_R), this gives log(1/G0)≤S_R+C_H′+C_H|x−y|/R, including possible bounded scales; S_R avoids an unjustified sign assumption on log(R³/Theta_R).

Combining this with GI20 and m≤2,c≤3 yields GI24 with **2m_A S_R**, plus m_A log(1/rho) and a constant uniform over initial events and admissible observations. The whole-space coefficient is 2m≤4. The constant bounds use only nonnegative Gaussian moment domination when dropping event restrictions. IM's all-orders double-mark initial moments are not substituted for the four-mark density; the proof uses its original covariance envelope and Gaussian marginal estimates directly.

**GI26–27.** The late p-moment identity uses the proper terminal RN measure: E_P 1_A Z_sigma^p=∫1_A Z_sigma^(p−1)dN1^sigma≤∫_A Bxy^(p−1)dΓ. For any fixed R and p>1, the original path lower bound and Gaussian four-mark domination make that integral finite. On the exact H family, IM13 and GI20 produce the explicit scale loss rho^(1−p)(R³/Theta_R)^{2(p−1)}, with constants depending on the fixed p and H envelope. At p=1 the exact mass is c. These are actual stopped moments, including the crossing overshoot, justified by the path-uniform marked ceiling. They are not uniform all-scale moments of the unscaled likelihood and do not assert a p=2 endpoint for the distinct IP initial-density theorem.

## 6. GI application and its remaining rate limitation

**GI28–29.** Applying GI24 to CR's unchanged nu makes all four original nonnegative allocation pieces finite at each R. The lower obligation remains theta n_A J_R−O(1), while the upper ceiling on core plus tail uses 2m_A S_R+m_A log(1/rho)+C_H. The old successful initial mass m_A=m eta_A and new crossing mass n_A have not been identified with each other. Their definitions and the original source-routed core matrix remain unchanged.

There is no established relation in the manuscript forcing this O(S_R) ceiling to be o(J_R). Fixed-R finite total information is a new genuine conclusion, but it does not contradict CR's logarithmic lower obligation. GI29's terminal-crossing functional obeys h(Z/Λ)≤[log(Bxy/Λ)]_+ on the crossing, and dropping the event before projecting a nonnegative mark function to Γ is legitimate. Its finite right side includes possible initial crossings if the indicated subset includes them. It is not a small-mass payment or a proof of the needed uniform rare-tail rate.

The theorem does not cover low-kappa regions or unguarded old T merely because those observations are defined on the same record. It does not make MC's earlier residual or AC's low-kappa part small. The full result keeps its all-real fixed-scale versus same-H uniform-rate distinction.

## 7. TP: actual two-answer law and the original rare/common classification

**TP1–10.** TP retains exactly CR's P, proper finite N1, original four marks and nu. It does not normalize N1 to a crossing-selected probability. The stopped density is a uniformly integrable P martingale of mean c, with initial density ξ; the text does not call it mean one. On an observed query, Z≤Λ and both current and prospective kappa are at least rho. Initial crossings at nu=0 produce no query and are excluded from last-answer events.

The tail is the actual original predictable first-colour KL sum on nonbridges with alpha>K. Its classification is made from the original p: if p<1/2 the rare answer is odd, otherwise it is even. On the tail with K>2log2, omega=min(p,1−p)<epsilon=exp(−K/2)<1/2, so no p=1/2 ambiguity occurs. The common answer is its opposite. This is not classification under changed q or a post hoc terminal-density selection.

The finite source partitions yield exactly p=tb/N, Z=(a′+tb′)/(NG0), z0=a′/(aG0), z1=b′/(bG0). All are positive on a retained feasible nonbridge. The second-colour answer does not enter these first-source post-densities; its unchanged conditional kernel causes no extra likelihood factor. The identities Z=(1−p)z0+pz1 and q=pz1/Z establish the true martingale update and the entropy identity Z d(q||p)=(1−p)f(z0)+pf(z1)−f(Z).

Forward GKS and the prospective guard give both post-densities at least rho. Therefore z_r≤[Λ−(1−omega)rho]/omega and z_c≤Λ/(1−omega). The rare upper allowance grows as 1/omega, as the text states; small original probability is not yet a paid rare contribution. TP10 is the distinct ordinary covariance decrement, and no unsupported comparison of its size with the rare source ratio is inserted. Equal labels and the nominal source-parity update are consistent with the displayed ratios.

## 8. TP: positive tangent-potential allocation and the unique overshoot

**TP11–15.** Phi equals f(z)=z log z through Λ and its tangent line thereafter. Its derivative increases to 1+logΛ and then is constant, hence phi is convex, has at most linear growth and is bounded below by −1/e. Psi=f−phi is the nonnegative displayed excess, zero for z≤Λ. Every queried pre-density is in that zero-psi region. Conditional Jensen for the actual martingale therefore gives j_k≥0, and the exact local identity splits the actual KL into j_k plus the conditional post-psi contribution.

For each fixed threshold Λ, the linear-growth bound makes phi(Z_(n wedge nu)) uniformly integrable because the stopped density itself is proper/UI. Finite telescoping followed by this L1 convergence proves the total j budget. Initial events A are measurable before all these increments, so their weighted version also telescopes; the pathwise phi difference need not be nonnegative, but its expected value is. Initial GKS ξ≥1 ensures phi(ξ)≥0, and phi(z)≤(1+logΛ)z yields the exact source-mass factor Γ(A)(1+logΛ). There is no expected-duration assumption under P or N1.

Any queried post-density above Λ immediately triggers C at the next reached prefix, including when that prefix is T. Thus at most one queried psi excess occurs. The last-query tail and original rare/common flags are observable at nu. Summing the local nonnegative identity and using Tonelli gives TP14 exactly, with only J_A, Omega_A,r and Omega_A,c. Initial crossings are correctly excluded from this queried-psi sum. A terminal density equal to Λ has zero psi and causes no strict crossing. No crossing answer is erased and no infinite history entropy is subtracted.

Proper terminal change of measure converts each overshoot to ∫h(Z_nu/Λ)dN1 with h(u)=log u−1+1/u. N1 retains its full finite mass and initial marginal Γ; there is no missing c, m or crossing-mass factor in TP15.

## 9. TP common-answer payment and limits of the detour comparison

**TP16–18.** On a common-answer crossing, Z_nu/Λ≤1/(1−omega)≤1/(1−epsilon). For u≥1, h′(u)=(u−1)/u²≤u−1 gives h(u)≤(u−1)²/2. Integrating over its unique terminal N1 submeasure bounds Omega_A,c by Γ(A)epsilon²/[2(1−epsilon)²]≤2Γ(A)e^(−K). This uses a terminal source mass, not a small per-query bound multiplied by an assumed finite number of queries. It covers common odd answers near p=1 and common even answers near p=0. The finite-source factor is Γ(A), not the old successful or new crossing normalization.

**TP19–21.** For a rare crossing q_r=omega z_r/Z and Z_pre≤Λ give Z_nu/Λ≤1/omega. The actual-cycle odds interval from AD gives the stated coarse lower bound on omega for either rare orientation. Therefore its terminal-detour first-moment comparison is valid as an extended upper inequality. It involves only the actual last-query detour, but that moment is not proved finite and is not assumed in v2's subsequent argument.

When both post-densities lie in [rho,Λ], the bound f″≤1/rho gives the Jensen gap at most the actual binary variance divided by 2rho, exactly TP21. Summing a small omega over an uncontrolled number of queries would be invalid; the manuscript instead uses the proper convex-potential telescope. Its O(logΛ) rate remains of the same order as CR's required logarithmic information. The final asymptotic application explicitly takes sufficiently small delta to respect K>2log2.

## 10. TP rare-answer integrability without a terminal-detour moment

**TP22–27.** TP supplies its own complete reverse-GKS proof and applies the actual prospective guard to the terminal graph and both feasible answer branches. This is the same credited root mathematical observation as GI4–5, but TP does not rely on GI's whole-history entropy theorem or IM's sharper H rate. The resulting uniform-in-path marked bound Z_nu≤Bxy is valid even for an unbounded crossing overshoot relative to Λ. It is not an initial Lp estimate mistakenly applied to a later density.

On the rare terminal crossing, h(Z_nu/Λ)≤log(Z_nu/Λ)≤[log(Bxy/Λ)]_+. Dropping that terminal event under N1 for a nonnegative function of initial marks gives exactly the Γ integral in TP24. The full initial density and original path GKS estimate in TP25–26 reproduce the finite coefficient c log(1/rho)+4bt W_R³ M_(1,R)/V². Since Λ>1 and Bxy≥1, the positive-part integrand is at most log Bxy. Thus the rare mean is actually finite at every fixed positive real scale without H, a terminal detour moment or any expected lifetime. The new argument supplies the integrability that the earlier finite-energy comparison alone could not provide.

Combining the finite marked integral, the tangent-potential bound and the exponentially small common-answer term proves TP27 as an upper bound for the actual full tail. The proof is standalone with respect to GI's stronger conclusions; there is no source cycle between the two manuscripts. The exact decomposition remains stronger than its summed upper bound about the individual components. It does not imply that the marked rare bound or J_A is o(J_R), nor does it prove that such an improved rate is impossible in the actual model.

The actual critical passage first fixes marks and a finite deleted prefix, passes positive spin-ratio identities and reverse GKS, and only then uses the already constructed proper nu law. Alternate paths are finite and eventually appear in boxes. Full target/query sums use Tonelli, phi uses proper UI, and psi is bounded directly in the actual terminal measure by an integrable marked function. No unproved finite-volume entropy convergence, new p=2 input or restart of source priors occurs.

## 11. Exact source-reading scope and historical boundaries

The paired JSON lists exact identities for all source objects below. Their stated prior full readings are reused only where current bytes match, not relabeled fresh P32 readings.

| Source | Actual reviewer scope for this review |
|---|---|
| IM, `initial-gaussian-source-response.md` | Fresh complete P32 intake reading of all 303 LF, full IM1–24 proof and original IM-H. Its source ledger 118 LF, author ledger 133 LF and P25 review 194 LF were also read completely and their exact proof/review bindings verified. |
| CR, `ns-likelihood-crossing-information.md` | Complete independent P31 reading of all 323 LF reused at its final two-symbol editorial identity, rechecked in P32; prospective guard and crossing-answer priority retained. |
| IH, `ns-predictable-prefix-information.md` | Complete independent P27 reading of all 420 LF reused; proper finite N1, fixed-mark conditional normalization and complete original KL chain. |
| UF, `ns-normal-completion-information-budget.md` | Complete independent P27 reading of all 170 LF reused; old normal-completion domination only, not the new failure flag. |
| KS, `killed-source-critical-passage.md` | Complete P27 reading and complete fresh P28 rereading of all 146 LF reused; finite-deletion/source feasibility, proper stopped laws and declared current/ADS ancestry. |
| IP, `ns-conditional-prefix-information.md` | Complete P26 reading and complete fresh P29 rereading of all 490 LF reused. Displayed IP-H and surrounding LF89–106 freshly rechecked here against IM-H. No new PR/SL/IM-primary ancestor audit. |
| AD, `ns-articulation-detour-information.md` | Complete independent P27 reading of all 405 LF at final editorial identity reused for the actual-path odds proof and nonseparating-bridge boundary. |
| TK, `ns-transverse-query-information.md` | Complete independent P30 reading of all 331 LF at final editorial identity reused for the actual min coefficient, original-p chord bound and long-AND-extreme tail. |
| AC, `ns-retained-amplification-clock.md` | Complete independent P31 reading of all 233 LF reused for proper predictable-score transfer and source-law normalization context. No AC clock is mistaken for query count. |
| MC, `ns-matched-likelihood-censoring.md` | Complete independent P29 reading of all 370 LF reused as declared proper-law ancestry; the new application is CR nu, not MC's old success or S. |
| SP, `single-stop-prediction-budget.md` | Complete fresh P28 reading of all 278 LF reused as the ordinary-loss input already used by CR; no fresh full-source or primary rereading asserted. |

The IM proof has SHA256 `64d693ccc44777172d3e1449c64e7a8e40a3f5ad7730210f38c0495f3666316c`, blob `dcce50b03e3d44554820b73cd6cbe53f2b8e82dd`, and is unchanged. Its existing P25 review, SHA256 `f914a6fa318a624f468c65dd024c680165f600f869587ccf3163f1c975c3097c`, required no IM correction. Historical ADC v4 targeted source reading remains limited to the recorded MMS, scalar axial positive-spectrum and GKS/four-point material. This reviewer did not newly reopen ADC or claim a whole-primary audit, new NB/CIC/RHC proof reading, off-axis Fourier-positive spectrum, arbitrary-field DSS input or the 4D main theorem. The needed IM13 deduction itself was completely read and checked as the adopted own proof.

The P32 source-intake record, SHA256 `0bec2b7f2a917499846e5d64400604e737e2237039b31235c67d540d1ac33657`, explicitly had no prospective manuscript PASS. The full GI and TP arguments have now been independently checked above. Previous P31/P30 mathematical reviews remain at their frozen identities and are not rewritten by these new results.

TP v1 and its original ledger were locally identity-checked only for preservation: proof 16,178 bytes / 243 LF, SHA256 `ee1b99495cdedb1fc214f0f9cf666bc24075583c436cf18332b2f29264b21ef2`, blob `00e51e385dbf5d5e7cb7103fc826e61d8f1e8448`; ledger 2,930 bytes / 55 LF, SHA256 `bbb6ec4c89b83ed058c53d0673e4602fadd8c62f1346a5d6b100c28da065a0c1`, blob `bf47f4d2c68b9ea0df03ca77982d361e3c6275c5`. No new complete reading of v1 or independent verdict on its other historical claims is asserted. TP v2 is fully self-contained for the reviewed conclusions and preserves those old files.

## 12. Final verdict and exclusions

GI proves a finite ceiling for the whole actual information of every original observation satisfying its terminal covariance guard, with an O(R) all-real bound, an O(log(2+R³/Theta_R)) ceiling on exactly IM/IP-H, and explicitly scale-dependent late moments. Its H-scale leading coefficient uses the old successful mass. TP v2 proves an exact nonnegative tail allocation, exponentially small common-answer overshoot, finite O(logΛ) tangent-potential cost and finite explicit marked rare-answer overshoot. It correctly removes a terminal-detour-moment requirement from fixed-R tail integrability without resolving the uniform rate problem.

Neither bound has been promoted to o(log(1/delta_R)), an all-real uniform H assertion, a positive uniform fourth-defect floor or any original O1–O5 completion. The original fixed-L plane fine-count entropy challenger is unchanged. The separate PI author-scoped intake is not part of this mathematical verdict; neither its unseen full ancestry nor any new PI claim is certified here.

**Final status: GI PASS; TP v2 PASS; overall PASS at the exact final identities in Section 1.** This verdict excludes later canonical assembly, navigation/plan/source-ledger statements, checker output, remote leases, commits, publication and exact readback receipts. Root-reported publication pins are source context, not this reviewer's independent remote receipt. Any later mathematical or scope revision requires a separately identified review delta. No future manuscript inherits this verdict automatically.
