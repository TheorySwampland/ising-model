# Independent review of the fourth-clock registry scope repair

Ising 3.3.1, 2026-10-08. Reviewer: `survey_geometry`, not the author of the FC memorandum. This is a mathematical and declared-dependency review, not a repository mutation or a re-execution of historical tests. Only this scratch review and its adjacent JSON are written.

**Verdict: PASS for the revised manuscript, after one explicit range correction.** The finite zero-field fourth-order clock comparison supplies the missing premise in FC1–FC10 and in the five identified legacy claim chains. The proposed status `dependency_repaired` is accurate when it describes the stated implications with their surviving assumptions. It is not a proof of general-order CJN monotonicity, a theorem about arbitrary magnetic fields or pinned laws, or a positive original critical amplitude.

## 1. Frozen versions and correction

The reviewed final author file is [fourth-clock-registry-scope-revised.md](fourth-clock-registry-scope-revised.md), 22,130 bytes, 225 LF-terminated lines, SHA256 `12b38de4bb576bbeb8136aec3f284332af50b82d275476c7e7f816ccf8ab706b`, Git blob `70a0b5d54bd9924381e8bacd324b4741e585aaa2`. Its [manifest](fourth-clock-registry-scope-revised.json) is 16,593 bytes, SHA256 `d65c40c031d8508dc48e5e3e5d8f307f54358f7bb42115643fa820f1e2d3f289`, Git blob `b2b6627addbfc0d424258b2aaa0d951a76cfa613`.

I first read the entire original memorandum, SHA256 `0fbd385f4c570b3a504dbd5c1b1569ef8cb38a68707db5f73f7b59167a7726cc`, and its JSON, SHA256 `5bf16371c15c095bc1feb58f265a4c1da9a68df02b32e5a8d2cc198325984142`. I requested that the probability estimate in FC8 explicitly retain the old theorem's range $0<\varepsilon<1$. Without a stated range the literal fraction need not be a probability upper bound, for example when its denominator becomes negative. The author preserved the old files and supplied the revised pair.

The exact text difference adds that range and one revision-provenance paragraph only. The JSON changes its author binding and adds the old-version/revision record only. All 20 source entries are unchanged. I independently recomputed byte counts, SHA256 and Git blob identities for those 20 cached sources; every binding matches. Neither old version is retrospectively labelled an unqualified pass. The final review concerns the revised version.

## 2. Actual reading and reconstruction scope

I fully read the original FC author/manifest and read back the complete revision delta. I fully read these four peer files pinned to `96a3713d1d218cd7ff91208f6275fdaed3a4d859`:

| Peer path, under `research/critical-3d-ising-conformal-limit-defect/` | Git blob | Scope used here |
|---|---|---|
| `work/signed-energy-product.md` | `4b31d0e121b4678328a042b8ca4518afc62bb4b0` | Complete finite proof (2)–(16) independently reconstructed; (1), (17)–(19) read with their distinct dependencies |
| `msg/signed-energy-product-review.md` | `ea7d2b39e8d9b95ac7eef359b0dc595babf773ef` | Complete companion review read, not substituted for the reconstruction |
| `msg/clock-comparison-review.md` | `cf6744266139ccba8e8817be3c98dc5d2c19c6a8` | Complete normalized comparison review read |
| `msg/cjn-source-qualification.md` | `11b87a2a73af5ebfe9851ee611afed14aa34bb0a` | Complete general-order versus fourth-order qualification read |

I also fully read the eleven own cached texts: `ursell-monotonicity-domain-control.md`, `finite-bond-resummation.md`, `many-source-deletions.md`, `thermal-response-metric.md`, `weak-thermal-tilt-independence.md`, `ursell-resolvent-strengthening.md`, `signed-thermal-neighbourhood.md`, `transitive-thermal-bootstrap.md`, `nonuniform-thermal-bootstrap.md`, `free-state-local-thermal-window.md`, and the historical `reassessment-2026-10-04.md`. I checked their missing fourth-order steps and the hypotheses of the resulting implications. This does not re-certify every primary paper, the older full Hölder/Coulomb chain, or the computational evidence described in their final sections.

For the cached research plan I examined the relevant full records and independently traversed both main and supplemental declarations. For ENTRY I read the current source cautions and active-route paragraphs. For `check_research_consistency.py` I read lines 1–225, including dependency validation and the two status-only rejection fixtures; I did not run it. For the active CR/AP proofs I reread CR §§1–3 through the finite-prefix definitions, §§6–8, and AP §§1–2 and the final same-source/common-order scope. I was the earlier CR author and AP independent reviewer; this task is not a new independent review of my own CR theorem.

The adjacent review JSON records every input identity and these reading boundaries. File identities describe the specified cached materialization; they do not imply that a checkout HEAD alone identifies staged navigation or the newest peer text.

## 3. Independent reconstruction of the new finite theorem

Let $n$ be the number of vertices. Uniform matched-parity pairs $a,b\in(\mathbb Z/8)^n$, with $a_i\equiv b_i\pmod2$, form a set of size $32^n$. The map

\[
\theta_i=\pi(a_i+b_i)/4,\qquad
\phi_i=\pi(a_i-b_i)/4
\]

has two preimages per vertex onto two independent four-state angles. Its kernel at one vertex is $\{(0,0),(4,4)\}$. This verifies the covering multiplicity rather than assuming a product measure on half-angles.

For integer-charge cosine characters, a product of $m$ sums/differences with $r$ differences has uniform integral

\[
\frac{2^m(-1)^r}{32^n}
 \sum_{p\in\{0,1\}^n}
 \left(\sum_{a\equiv p\ (2)}F(a)\right)^2.
\]

When $r$ is odd, inversion $a\mapsto-a$ preserves its parity class and reverses $F$, so each inner sum is zero. For even $r$ the expression is nonnegative. This includes arbitrary repeated factors and integer charges; no distinct-label assumption is hidden here.

For $J_e\ge|\kappa_e|$, write the two-clock exponent as

\[
\sum_e(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
+\sum_e(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]

Every expansion coefficient is nonnegative. Multiplying by either target character sum or difference and applying the proved positivity term by term is justified by absolute convergence on the finite state space. The left normalization is exactly $\mathcal Z_J\mathcal Z_\kappa>0$. Consequently

\[
|\langle f_q\rangle_\kappa^{\rm clk}|
\le\langle f_q\rangle_J^{\rm clk}.
\]

I checked that normalization is not replaced by a positive-model partition function. With counting-measure Ising partition functions the replica correspondence has $\mathcal Z_L=(Z_L/2^n)^2$.

The map $z_i=e^{-i\pi/4}(\sigma_i+i\tau_i)/\sqrt2$ is a bijection of the two-spin states to the four clock states and satisfies $2\cos(\theta_i-\theta_j)=\sigma_i\sigma_j+\tau_i\tau_j$. For $\alpha=\theta_x+\theta_y$, $\beta=\theta_u+\theta_v$, direct multiplication gives

\[
F_--F_+=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v),
\quad
F_-+F_+=G_{xu}G_{yv}+G_{xv}G_{yu}.
\]

Therefore $F_+=-U_4/2$, with the author's zero-field fourth-cumulant convention. Applying the character comparison to this character proves the exact finite input

\[
|U_{4,\kappa}(x,y,u,v)|\le-U_{4,J}(x,y,u,v).
\]

Repeated physical vertices change integer charges but not the proof; in particular the fourfold diagonal correctly gives $-\kappa_4(\sigma_i)=2$. The coefficient-one energy bound follows by the triangle inequality for the two characters. Two disjoint dimers give equality in its nonzero crossing product and verify the sharp coefficient analytically.

This proof needs neither CJN (7), the refuted auxiliary (43), a current-connectivity monotonicity principle, nor an upstream Ginibre theorem left unstated. The complete original 1970 Ginibre article was not inspected in this review, and no novelty judgement depends on it. The peer's current-phase consequence (17) additionally uses its stated current identity; its canonical signed-state consequence (18) additionally uses its earlier uniqueness result. Neither extra consequence is needed for FC1–FC10. The positive reference in (19) remains the full coupled graph.

## 4. FC1–FC6: deterministic fourth-order consequences

**FC1.** Applying the finite result with $\kappa=K'$, $J=K$ and $0\le K'\le K$ gives entrywise $0\le\mathcal U_{K'}\le\mathcal U_K$. Contraction with the same nonnegative $w$ proves raw $D_{K'}(w)\le D_K(w)$. Finite partition sums are analytic; their nonnegative one-edge derivative follows from monotonicity, with the endpoint derivative interpreted one-sided or by continuity. No normalization or source is differentiated.

**FC2–FC3.** Turning off edges incident to a deleted set produces the induced free law times independent fair deleted spins. Hence its raw defect is $D_A+2\sum_{i\notin A}w_i^4$. This gives the displayed subtraction, not just an informal domain comparison. Ordinary GKS then bounds the fourth raw moment loss, and

\[
0\le m_4^H-m_4^A\le3(V_H^2-V_A^2)
\le6V_H^2(1-V_A/V_H).
\]

Deleted spins are not pinned. The assertion applies to fresh laws for each deterministic domain, and thus pointwise to externally selected domains. It does not bound the remainder's Binder ratio by the initial ratio.

**FC4–FC5.** Conditioning on one edge's spin product makes both $V$ and $m_4$ affine in that product's expectation. If the variance slope is nonzero, eliminating it gives $D(V)=3V^2-bV-c$. At the lower coupling $D_V\ge0$ by FC1. Thus

\[
D_+-D_-=D_V(V_-)(V_+-V_-)+3(V_+-V_-)^2,
\quad D_V(V_+)\ge6(V_+-V_-).
\]

Multiplication by the upper nonnegative variance response gives the second FC4 inequality. A zero slope is handled separately. Telescoping the first inequality proves FC5 along every admissible finite path, including a path whose next edge is chosen from its past; this is a pathwise deterministic inequality, not an optional-sampling assertion for a spin-selected law. Vertices and weights remain fixed during these edge changes.

**FC6.** This additionally retains the finite indexed Wick-deficit inequality. Its termwise constant satisfies

\[
\frac{(3/2)\binom{2n}{4}(2n-5)!!}{(2n)!}
=\frac1{16\,2^{n-2}(n-2)!}.
\]

For $|h|\le c w$, contracting that finite inequality with absolute coefficients, using the surviving-domain pair envelope and FC2, and summing the exponential series yields exactly $c^4t^4D_H e^{c^2V_Ht^2/2}/16$. This is an application of an independently retained all-moment inequality whose error is fourth-order; it does not require all-order coupling monotonicity. The comparison Gaussian has the actual remaining probe variance. If the RAW claim bundles this corollary, the existing `ISING_WICK_HIERARCHY` input should be explicit rather than attributed to the new clock result.

## 5. FC7–FC10 and the legacy implication boundaries

**FC7.** For the sourced-plus-vacuum component law, the intrinsic weight $k_w(S)$ and the exterior current partition factors telescope in the acceptance-weighted product. The accepted tuple is a subprobability with exactly exchangeable density. Its recurrences imply $L_{k+1}\le L_k+\delta p_k\le L_k+\delta$, with $L_0=0$, and $p_{k+1}=p_k-L_k$. This proves the constants $k\delta$ and $\binom{k}{2}\delta$. No replacement by native odd components or by an unweighted exchangeable process is made.

**FC8.** In the actual unweighted process, $2V_jE(\Delta_j\mid\mathcal F_j)=D_{A_j}$. Thus

\[
E(V_j^2-V_{j+1}^2\mid\mathcal F_j)
=D_{A_j}-E(\Delta_j^2\mid\mathcal F_j)\le D.
\]

The nondecreasing loss converts the maximum event to its final value. For the now explicit $0<\varepsilon<1$, the squared-variance loss on that event is at least $2\varepsilon-\varepsilon^2>0$. This proves the corrected probability bound. At source extinction all subsequent increments vanish. These finite proofs recover the old monotonicity-based derivation; the already adopted independent annealed proof of the same linear horizon retains its own credit.

The later occupation refresh and empirical-transform assertions of `many-source-deletions.md` still use the positive source platform, $3/2<a<2$ spatial envelope, and the lower bound on each fixed transform $|z_H(g)|$. Identification with the Gaussian candidate's resolvent law remains conditional on that candidate's assumptions. Nothing becomes uniform over microscopic contact tests or a growing tuple in total variation.

**FC9.** The amplitude hypotheses are those of the explicitly cited finite weakening theorem: $0\le a_e\le K_e$, and $a_e>0$ whenever $h_e>0$; zero changes contribute zero. Along $K-\theta h$, the profile $(1-\theta)a$ is admissible because $K-\theta h\ge(1-\theta)K$. Dividing the instantaneous bound by $1-\theta$, then using FC1, GKS and the nonnegative-entry operator comparison gives exactly the two terms printed in the memorandum. Weighted Cauchy–Schwarz and $\int_0^1(1-\theta)^{-1/2}d\theta=2$ give the coefficient $2\sqrt{2D_0}$. The finite endpoint is obtained by continuity with an integrable majorant; closing edges is permitted, deleting their spins is a different operation.

I checked the growing-window substitution $B_N\lesssim\chi_N^2/N^3$, $O(N^3)$ changed bonds and fixed normalization in the legacy theorem. It proves a stability implication under a small original normalized defect; it does not establish that bubble bound or a positive response at every critical scale.

For `weak-thermal-tilt-independence.md`, the finite potential-floor argument and the two endpoint characteristic comparison use only fourth-order domination at the missing steps. I independently checked the exponential-energy estimates: nonnegative bond coefficients permit indexed Wick domination of the positive exponential; the negative exponential follows from its log-second derivative bounded by $2\operatorname{tr}(\Gamma J\Gamma J)$. The matrix $J$ need not be PSD. The spectral bound and uniform integrability hold under the entire stated list (15). Laplace factorization on an open positive cone, a two-sided exponential neighbourhood, analytic uniqueness and Fourier uniqueness then imply independence of the limiting finite energy vector and dominated spin field. Splitting signed energy profiles into positive/negative parts is legitimate; treating a signed quadratic score as coefficientwise positive is not. A joint subsequential limit and the reference-source/tightness hypotheses remain necessary. This does not prove a nonzero energy limit or full-field uniqueness.

**FC10 and strengthening.** The exact fourth-tensor derivative has a negative sixth-cumulant contraction and four transported slots. The existing upper proof uses the separately retained entrywise sixth sign, then the finite positive tensor evolution. Its scalar condition $HF\le\lambda w$, with $w>0$ on changed endpoints and $\lambda<1$, yields $D_+\le D_0/(1-\lambda)^4$, $V_+\le V_0/(1-\lambda)$ and $B_+\le B_0/(1-\lambda)^2$. The Schur-product step concerns the Gaussian majorant, not a Loewner comparison of actual Ising covariance differences.

The previously excluded lower inequality $D_0\le D_t$ now follows separately from FC1, so restoring the whole scalar sandwich in old (9) is justified if its new source edge is recorded. This does not re-prove the sixth sign. For signed perturbations $|u|\le H\le K$, every physical coupling remains nonnegative. The lower-model potential estimate gives $V_-\ge(1-\lambda)V_0$. Therefore the actual ratio bound is $D_{K+u}/V_{K+u}^2\le(D_0/V_0^2)(1-\lambda)^{-6}$, with the printed exponent six. It is a ratio of two separate estimates, not Binder monotonicity.

The three downstream scale variants retain distinct premises:

| Legacy result | Premises that the clock proof does not establish |
|---|---|
| Transitive logarithmic window | Exact finite-graph transitivity, constant original source, reference coupling amplitude, bubble/susceptibility budget, small original defect; its periodic conclusion is not the specified infinite free state |
| Nonuniform double-log window | Fixed original variance normalization, positive source platform on changed endpoints, uniform square-row/potential and degree budgets, admissibility, small original defect; a bubble operator bound alone is insufficient |
| Actual infinite-free local window | The written all-inner exponent $3/2<\alpha<2$, fixed-dilation control and $\epsilon_N\to0$, with the finite-support tilt and outer-volume passage performed for each fixed $N$ first |

I checked the original infinite-state passage: at fixed $N$ the tilt is a bounded positive cylinder density. Passing its finite numerator and positive denominator through free exhaustion is valid. Finite-source moments and coupling costs pass in the same order. No observation-sized free box is identified with an infinite marginal. None of these selected premises is supplied by the newer endpoint record selector simply because both involve susceptibility.

## 6. Dependency graph and proposed live edits

I independently traversed all declared main and supplemental nodes, following `requires` edges. The exact affected closure is

\[
\{\mathrm{CJN7},\mathrm{RAW\_MONOTONICITY},
\mathrm{DELETION\_LINEAR},\mathrm{WEAKENING\_WINDOW},
\mathrm{ENERGY\_INDEPENDENCE},\mathrm{SIGNED\_WINDOWS}\}.
\]

No supplemental claim belongs to it. This confirms a five-claim repair, not a keyword-based promotion of everything called monotone. The source records, original proof warnings and historical reassessment are consistent with a new dated overlay: the 2026-10-04 audit had not verified this independent proof; that statement remains historically true.

The proposed source `CLOCK_FOURTH_COMPARISON` may accurately be established for the finite zero-field theorem actually proved above. Redirecting the fourth-order dependency and changing those five claim statuses to `dependency_repaired` is justified, provided their notes keep the surviving premises and retain the finite current/GKS and Wick inputs where used. `STRENGTHENING_UPPER` may either keep its old upper-only scope or add the new input and explicitly recover its formerly excluded scalar lower bound. Its `SIGNS` dependency must remain. `ADAPTIVE_RATE` needs no changed mathematical status; its own proof's missing raw comparison can be distinguished from the now available separate proof.

`CJN43` remains `refuted_auxiliary`, `CJN7` remains `proof_gap` as the general even-order theorem/proof, and the all-order `SIGNS` input remains separate. Neither an arbitrary external-field nor a pinned-boundary analogue follows. The memorandum's one-spin nonzero-mean fourth cumulant and its signed two-spin source are correct guards against those extensions. The original O1–O5 all remain open.

The two old negative fixtures mutate only the status of RAW or SIGNED. Once the dependencies have legitimately changed, those fixtures no longer instantiate their named bad premise. The proposed repair is mathematically appropriate: deliberately insert a genuine CJN7 dependency before testing an otherwise promoted direct or transitive claim, while preserving the unchanged validation rule and other controls. I reviewed that design only. I did not execute or alter the checker, and this report is not a claim that future fixture code has passed.

## 7. Original-gap boundary and final assessment

The clock theorem is about zero-field pair-spin cumulants with fixed source coefficients. The ordinary-fold retained connectors additionally require two FK components to stay separated, under a common allocation reveal record. CR20 still decreases from $c^2$ to $c^2(1-c^2)$ after adding the bridge vertex, with all required marks distinct. Neither the clock comparison nor allocation FKG makes those retained functions monotone.

The exact common-record loss $E[p(1-p)\Delta X\Delta Y]$ still has no useful proved sign. In AP7 the reflected deficit, discarded insertion terms and conditional-transport terms remain nonnegative contributions to the original fourth deficit. An upper comparison of raw deficits does not show that these remainders occupy less than a fixed fraction, or that the optimized connector $\Gamma$ has positive amplitude. The full model, common source law and outer-limit order have not changed.

The repaired legacy claims are therefore legitimate reusable theorems/conditional implications. They do not supply a positive source-scale response, special conformal covariance, pure-power normalization, or a unique full limiting field. This review found no remaining mathematical blocker in the revised FC memorandum within the precise input boundary above. No numeric experiment, primary-source status label, or metadata validator is being used as its proof.
