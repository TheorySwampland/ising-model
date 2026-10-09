# Independent complete review of B15 FI: original posterior, two FK layers, and overlap pins

**Reviewer:** GPT-6 Astra Pro 3.3.6, spatial branch; nonparticipant in the posterior branch's FI development.  
**Review date:** 9 October 2026.  
**Verdict:** PASS for the complete amended manuscript, with the exact scope and inherited inputs stated below. The only requested changes were the two source/scope corrections in the paragraph following FI31; the author implemented them after preserving the original freeze. No further mathematical correction is required. This is a complete review of FI0–FI31 and the unnumbered proofs, extensions, comparisons, and limitations, not a review of a selected finite-graph calculation.

## 1. Exact target, amendment, and independence

The reviewed current target is [work/batch15-posterior-fk-incidence.md](../work/batch15-posterior-fk-incidence.md):

- UTF-8 bytes: **32928**; LF count: **482**.
- SHA256: `38d0ad8189c1c9f8c6c9b2e9f4c07e96faed467a6807ce4f9012b171231857dc`.
- Git blob SHA1: `e7cf375ba75829283b56751de12981ef8940a61a`.

I first fully reviewed the author's frozen v1, 32836 bytes / 482 LF, SHA256 `1c692b6553172cae7a7ba1c8d09815df089b23506ecd785d9a482cb61a68efec`, Git blob `490b3e36da7c571974a05fb8a35145b9d84250bb`. The exact original string remains in `input/batch15-posterior-freeze.json`, under `original_frozen_main`. That manifest is unchanged: 56609 bytes, SHA256 `c26969659a5f91e4aa9119473a34f03571308eaa649b58deb5cba489c506c227`, Git blob `2ea3bc9b0e7962390602dac246289c65eda7968c`.

The single changed paragraph after FI31 now identifies the rational polynomial as **SOA6** and the complete-posterior budget as **SOA7**, and explicitly retains a common bound \(\kappa\le\bar\kappa<1\) when asserting the bounded-\(J\), \(O(R^{-1})\) consequence. In v1 the polynomial was incorrectly attributed to SOA15, and the uniform margin was implicit. These were the reviewer's requests, sent only after the author's freeze. The author, not the reviewer, made the change. I independently compared the entire v1 string with the entire current file; the diff is exactly that one paragraph, with no changed display or proof elsewhere.

I fully read [the amendment](batch15-posterior-scope-amendment.md), 3266 bytes, SHA256 `8bdb9f0981562163952a7a74e9f043084ea54c200519e2708f414f84ae7628e5`. I inspected all metadata in `input/batch15-posterior-revision.json` and verified that its `amended_main_content` is byte-for-byte the current manuscript. This revision archive is 35613 bytes, SHA256 `28a6da68851eea5ebb22a0b20ed9dedddbd1628196fa84267a0149b5dc55eae4`, Git blob `8bb63eee3297c8b8681d3aeb78f7892a9725169c`. The development note, checker, checker output, and peer intake retain their v1 hashes. The independently recomputed digest of the freeze's embedded original agrees with the v1 receipt.

My spatial MR manuscript had already been independently developed and frozen before the parent routed the FI body for this review. I supplied no FI formation step, lemma, proposed proof, code, or source contraction before its freeze. The parent assigned the review and supplied file identities; the parent did not participate in the FI proof. The post-freeze correction exchange is recorded above and does not become an additional review vote. I did not edit any author artifact. The present file is the independent review record.

## 2. What the manuscript proves

The main chain is mathematically valid in its stated experiment:

\[
\mathcal J_d(Y)
\le E_A\bigl\|E(H\mid q_A)\bigr\|_2^2
\le \bigl\|E(H\mid\omega,\omega',A,q_A)\bigr\|_2^2
=\mathfrak C_w(\varepsilon).
\tag{R1}
\]

The first step compares complete local symmetric channels with independent erasures under the original correlated prior. The second adds both original FK partitions. The equality requires the **squared source masses** and therefore a corresponding bias of the FK configuration. All expectations on the left retain the original pair-Ising law and its original variance \(C\). No unweighted reference numerator or modified overlap prior appears.

The occupation estimate then gives

\[
\mathcal J_d(Y)\le
\min\{1,\,3s_* (B^2+B)\},\qquad
B=\sum_x\varepsilon_x.
\tag{R2}
\]

Together with the inherited full-source critical estimate \(s_*(R)\le C_{\rm src}/R\), this controls the **entire** odd posterior, including every interaction between sites, for \(B_R=o(\sqrt R)\). It includes any prescribed \(o(\sqrt R)\) hard overlap sites. There is no small-strength, operator, or trace condition in this sufficient regime. The extension to countably many records and the restoration of the full positive Gaussian source are justified in the manuscript's stated order.

The connection experiment is an upper bound. Neither a positive marked connection probability nor a positive original Binder deficit by itself implies a positive certificate for an arbitrary chosen observer. FI30 identifies an actual information increase caused by partition revelation. The manuscript correctly leaves the macroscopic connection estimate and a lower reconstruction argument unpaid.

## 3. Actual source reading and provenance boundary

The entire FI v1 body, then the whole-file v1–v2 correspondence and the amended paragraph, were read. A first combined tool output truncated part of the main; I recovered the omitted range and read through the end. The amended main was subsequently read in complete contiguous ranges. No claim of full reading is based on a truncated display.

The following local main/review pairs were **fully read during this FI review**, including their actual proofs, not merely their statements or prior PASS labels. The hashes below were independently recomputed from the local bytes.

| Local source | Bytes | SHA256 |
|---|---:|---|
| `work/batch14-local-record-ceiling.md` | 19696 | `2b84e6b8eb1e019f8c662b9c02d41481bb644cbda38e59cdcd427e66c99767d0` |
| `msg/batch14-local-record-ceiling-review.md` | 22660 | `07aa3396dac4515b3812134a0b09e0ab77806fd51d7b775a929371d02d4eb136` |
| `work/allocation-directional-laplace.md` | 15735 | `8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36` |
| `msg/allocation-directional-laplace-review.md` | 15662 | `39792bc9b3b96169fd72a58be966c8920224d5ccfc31e8c79f005bc775f80074` |
| `work/batch13-posterior-marked-source-budget.md` | 22288 | `d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e` |
| `msg/batch13-posterior-marked-source-budget-review.md` | 22284 | `7af89c614fe2caf145ccd93e076f2d50e7e432b4134faa62cac126c243adf7d8` |

Their relevant roles are, respectively: LR's original source response and closed physical-site subspace, DL's repeated-label Wick estimate, and PS's physical q-only experiment. I reconstructed their adopted uses below. This does not claim a fresh full review of every ancestor cited inside those six files.

I also fully read the following four peer bodies from the author's exact fixed-ref intake, rather than making a new GitHub fetch. Each is archived in `input/batch15-posterior-peer-intake.json` at immutable ref `96ba7624f113684ccb593facf70e3261f019304d`. I recomputed bytes, SHA256, and Git blob SHA1 from each complete `content` string and checked agreement with both recorded blob fields.

| Peer 3.3.3 body under `work/` | Bytes | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| `squared-source-complete-odd-allocation-budget.md` | 20672 | `c94e23e1bc5511bd0c40f51cbfe7b39c2d2bac36c5e178d41f9521acdee65d6a` | `31d896cd687b9f8e6663331baf22ba59afbb2057` |
| `review-squared-source-complete-odd-allocation-budget.md` | 23518 | `a001aa5bca16093521e2fd3c8883c5d6afbea995f9d9ac0d606c1ebcfc12e887` | `20b4854f02d7490ac375aa840884103c702f085e` |
| `root-mass-fk-moments-and-current-attachment.md` | 16958 | `4d7ca766d80c371cb57b139bc56eca8c49d608f2fcc8bc5fc20fda01288ba195` | `9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c` |
| `review-root-mass-fk-moments-and-current-attachment.md` | 16966 | `a35a81fbf1c0ca879fbce811dcb315e76900bc8ddee06f48c594dac18f7ecf31` | `5e062f896365817984bbd469966f6e5516563a04` |

The intake itself is 585015 bytes, SHA256 `ac0c511d8aa872576514ef3620c059cf279e1b05a3f8797384eeac3669a8eedd`, Git blob `83bae049c4ae31cc2c6222cc604ba66dea0e73b0`. I do **not** claim a full reading of every other manuscript embedded in it. Those four bodies, their metadata, and the specified original/canonical correspondence were the actual peer intake for this review.

For SOA, removing only the canonical publication-navigation line and its following blank line produces the 20272-byte original main, SHA256 `83a4336eaf36162c2bed9321543766db292913215275e62f5639c0a104758ddc`, Git blob `409d09383bf636158121c8dabeb239501ee0ee38`. I independently checked that exact derivation against the original-body target named by its review. This derived body is not represented as a separately fetched object. I read the canonical main and complete canonical review, including the declared scope of the latter. FRA's full body and review were read, but only its rooted third-moment ingredient is used in FI20; I do not claim to have newly audited the outside IIC results or every current-attachment ancestor cited by FRA.

The primary synchronization source was also actually opened and read for this review: Emmanuel Abbe and Enric Boix, [*An Information-Percolation Bound for Spin Synchronization on General Graphs*, arXiv:1806.03227v2](https://arxiv.org/html/1806.03227v2), 11 June 2018. My scope was the model in Section 2, the definitions and main result in Section 3, and the **complete Section 6 proof**, including binary symmetric channels and the symmetric-metadata reduction. I did not read the entire paper or newly audit Appendix A. It supplies the prior information-percolation mechanism; the conditional calculation and source identities used here are independently checked below.

The infrared input attributed by LR to Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700v2), equation (1.6), remains an inherited external theorem. I had read that paper's introduction and full Ising Section 2 during the earlier spatial development, and have now fully read LR and its review, but this FI review does not furnish an independent proof of the infrared theorem. The local Gaussian convolution argument using it is checked in Section 8 below.

I fully read the author's B15 development note, checker source, checker output, and amendment. I inspected freeze/revision metadata and compared their embedded manuscript strings; a long initial display of the freeze JSON was truncated, so I do not claim that every character of its JSON wrapper was read as a standalone text. The author reports other full reading of CM and routing files. That is **the author's history**, not an additional fresh read by this reviewer. None of CM, `fk-source-information-sharpening`, or `soft-source-information-boundary` is a mathematical premise of FI16–FI30 here, and no fresh full review of those bodies is claimed.

## 4. FI1–FI5: the original source and the physical observer

For two independent zero-field replicas, \(EX=EX'=0\) and \(E[(XX')^2]=C^2\). Thus \(EH=0\), \(EH^2=1\). Also

\[
E(Hq_x)=C^{-1}E(X\sigma_x)E(X'\tau_x)=F_x^2/C=s_x.
\]

These identities use the original Ising law and the original variance. They require no conditional agreement-graph representation.

The q-only assumption is stated before inserting the source and before discarding any spin information. For the physical quotient of two raw Gaussian records, a simultaneous reversal of the two input spins and raw outputs fixes the retained quotient. Consequently input pairs with the same product induce the same quotient kernel. Under its balanced local reference the sufficient statistic is the product of the two one-spin posterior means, and the reliability is the product of the two one-spin squares, \(b(r)^2\). This is the PS/LR experiment. The direct overlap Gaussian channel instead has reliability \(b(r)\). Neither is restricted to infinitesimal strength, and a hard observation has reliability one.

The q-only Markov property justifies \(E(H\mid Y)=E(d(q)\mid Y)\). With a product reference measure the actual output density is \(D\); therefore the norm is exactly \(\int N^2/D\), not \(\int N^2\). FI5 handles null output atoms by restricting to \(D>0\). Because \(\|H\|_2=1\), the complete energy is bounded by one. These facts justify both the normalization and the initial scope in FI0.

## 5. Lemma 1 and FI6–FI8: arbitrary prior and side information

The scalar comparison is valid for any square-integrable real target \(U\), not only a spin and not only a balanced conditional prior. Given \(\mathscr F\), set \(a=E(U\mid\mathscr F)\), \(v=E(B\mid\mathscr F)\), and \(c=\operatorname{Cov}(U,B\mid\mathscr F)\). Conditional independence of the channel noise gives the predictive density \(1+vT\) and

\[
E(U\mid\mathscr F,Z)=a+\frac{cT}{1+vT}.
\]

The mixed term in its squared norm integrates to zero. Symmetry of the reference distribution of \(T\) gives

\[
\Delta_Z
=c^2\int\frac{T^2}{1-v^2T^2}\,d\mu
\le\frac{\varepsilon c^2}{1-v^2},\qquad |v|<1.
\]

The right side is exactly the erasure increment: full revelation of the binary input has conditional gain \(c^2/(1-v^2)\), and it occurs with independent probability \(\varepsilon\). When \(|v|=1\), the input is already known, \(c=0\), and both gains vanish. The inequality \(c^2\le\operatorname{Var}(U\mid\mathscr F)(1-v^2)\) gives the required integrable bound at these endpoints. No division by a zero prior probability or unproved interchange is hidden.

To tensorize the comparison, all other current records can be placed in \(\mathscr F\). Given the selected bit, its noise remains independent of the target and those records: the conditional output law depends only on that selected bit, even though the underlying spins and other bits are correlated. This remains true after any number of other records have been replaced by independent erasures. Thus the replacements leave the latent prior unchanged and give FI8 in the stated direction. The success and failure flags are retained; their independence of the spins makes the conditional experiment at a realized mask exactly the original hard-overlap experiment.

This proof establishes the necessary ordering of squared prediction norms. It does not claim a Blackwell domination of arbitrary symmetric channels by an erasure channel of reliability \(\varepsilon\). The distinction is correct and prevents an unjustified stronger experiment claim.

## 6. FI9–FI16: FK revelation, character orthogonality, and source bias

The single-replica Edwards–Sokal edge parameter is \(p_e=1-e^{-2J_e}\). Expanding the displayed edge factor and summing the fair component colors gives the original free Ising measure. Using \(1-e^{-4J_e}\) would represent a different model. The manuscript does not make that substitution.

Given two independent original FK configurations, the expansions \(X=\sum_Ka_K\alpha_K\) and \(X'=\sum_Lb_L\beta_L\) are exact. Independent fair colors give \(E_\phi\sum_Ka_K^2=C\). With hard pins, labels are products of left and right component colors. In each connected incidence component the labels fix all relative signs and leave one free fair orientation. Cycle constraints are automatically consistent for observed data. Consequently a product \(\alpha_K\beta_L\) is measurable when its endpoints are connected and has conditional mean zero otherwise. Isolated marked components are included in this statement.

For distinct ordered pairs \((K,L)\), the characters \(\alpha_K\beta_L\) are orthonormal before labels are revealed. The connection indicator depends only on partitions and pins. Squaring the full projected source and then averaging colors therefore leaves precisely the diagonal sum \(\sum_{K,L}a_K^2b_L^2\mathbf1_{K\leftrightarrow_A L}\). This proves FI12 even with parallel pins and incidence cycles. It also identifies why the projected target after partition revelation must be \(H\); the earlier q-only identity does not permit replacing it by \(d(q)\) in the enlarged sigma field.

FI13 is a normalized joint law on a configuration and a marked cluster:

\[
\nu_w(d\omega,K)=a_K^2\phi_J(d\omega)/C.
\]

Its configuration marginal is tilted by \(\sum_Ka_K^2/C\). Sampling an unweighted configuration and then choosing a cluster by normalized squared mass has a different law. The ordered-pair construction in FI14 is correct: summing \(w_xw_y\mathbf1_{x,y\in K}\) over ordered pairs produces \(a_K^2\), while the factor \(G(x,y)\) cancels the conditioning normalization. Diagonal pairs must remain, and they do. Pairs with zero weight can be omitted without conditioning on a null event.

Adding the two partitions increases the squared conditional mean by Hilbert-space projection. Combining this fact with FI8 and the exact source contraction proves Theorem 2. The final quantity is a probability under \(\nu_w\otimes\nu_w\) and independent pins. Its upper bound by one is consistent with the original normalization. This is the complete source posterior theorem, with the source and overlap law on its left unchanged.

## 7. FI17–FI18: every multisite component and the noisy intermediate identity

The LR physical-site space is a closed subspace of the actual output \(L^2\), consisting of the closure of sums of centered functions of complete same-site records. Orthogonal projection of \(E(H\mid Y)\) onto this space gives an exact Pythagorean decomposition. FI17 follows, including its subtraction by the exact \(J_{\rm site}\), without truncating the remainder at degree three or any finite degree.

If a specified channel certificate is \(\mathcal J_d-V_{\rm even}\ge\eta>0\), nonnegativity of \(V_{\rm even}\) implies \(\mathfrak C_w\ge\eta\). This is a necessary condition for that certificate. The manuscript correctly avoids inferring it solely from positivity of the original deficit and avoids reversing it to obtain a lower certificate.

For FI18, replacing an output by its sufficient statistic \(T_x\) is legitimate. Conditional on the partitions, flipping one component color and negating all incident statistics preserves the joint distribution because every balanced reference is symmetric. The corresponding posterior character changes sign precisely when that component is one of its endpoints. For two distinct ordered pairs there is a component incident to exactly one pair; this symmetry makes the cross expectation zero. The remaining diagonal terms give FI18. Applying the already proved scalar comparison to a single character, with the other records as side information, bounds its information by the hard-pin connection event. Thus both the simpler FI12 route and the optional noisy route have the same correct direction.

## 8. FI19–FI24: rooted moments, occupation, and all real critical scales

The occupation probability of the squared-mass mark is \(\zeta_x=E_\phi W_x^2/C\), with \(E_\phi W_x=F_x\). The conditional color expansion gives

\[
E(\sigma_xX^3\mid\omega)
=W_x^3+3W_x\sum_{K\ne K(x)}a_K^2\ge W_x^3.
\]

The repeated-label four-spin Wick inequality, including coincident indices, bounds the expectation above by \(3F_xC\) after summing nonnegative source weights. Cauchy–Schwarz applied to \(W_x^{1/2}\) and \(W_x^{3/2}\), followed by Jensen for the lower bound, yields

\[
(EW_x^2)^2\le EW_x\,EW_x^3\le3F_x^2C,
\qquad s_x\le\zeta_x\le\sqrt{3s_x}.
\]

The additional bound \(\zeta_x\le1\) is automatic from its probability definition. This reconstructs the actual \(k=2\) rooted-moment use of FRA and the already proved DL input. FRA's first-mass-rooted law is not the squared-mass law in FI13, and the manuscript explicitly maintains that distinction.

A connection between the marked clusters requires each to hit the pin mask. Conditional on a deterministic mask, the two marked configurations are independent, so the probability of both hits is \(h(A)^2\). The union bound \(h(A)\le\sum_{x\in A}\zeta_x\) and the exact Bernoulli second moment give

\[
E\Big(\sum_x\xi_x\zeta_x\Big)^2
=\Big(\sum_x\varepsilon_x\zeta_x\Big)^2
+\sum_x\varepsilon_x(1-\varepsilon_x)\zeta_x^2.
\]

This proves both lines of FI21, including the diagonal term and the cap at one. Bounding \(s_x\) by \(s_*\) proves FI22. For hard sites the diagonal variance term vanishes, giving the stated \(3s_*n^2\) improvement. No independence of the physical overlap bits is used in this step.

I also checked the local reasoning behind the inherited critical source estimate, to ensure that the full variance is retained. For the full Gaussian source write \(F_R(x)=E(X_R\sigma_x)\) and \(\lambda_R=F_R(0)\). Positive definiteness of the covariance and nonnegativity of the Fourier transform of the lattice Gaussian make \(F_R\) positive definite; hence \(F_R(x)\le\lambda_R\). Pairing \(z\) and \(-z\) gives

\[
F_R(x)=w_R(x)\sum_zG(z)w_R(z)
\cosh(x\cdot z/R^2)\ge w_R(x)\lambda_R.
\]

Therefore the **original** variance satisfies

\[
C_R=\sum_xw_R(x)F_R(x)
\ge\lambda_R\sum_xw_R(x)^2
=\lambda_R W_{R/\sqrt2}.
\]

The credited critical infrared upper bound gives \(\lambda_R\le CR^2\), and the Gaussian lattice sum is at least \(cR^3\) for every real \(R\ge1\). Thus \(s_*\le\lambda_R/W_{R/\sqrt2}\le C_{\rm src}/R\). This is the LR result, not a new FI exponent or a new proof of the infrared theorem.

FI24 now follows uniformly along all real scales after the fixed-scale source restoration. It permits position-dependent and scale-dependent strengths, including hard observations, within the prescribed independent local schedule. The sufficient condition \(B_R=o(\sqrt R)\) is valid for the full posterior and its remainder. No threshold at \(\sqrt R\) or claim at a macroscopic budget is proved.

## 9. FI25–FI27: the incidence matrix criterion

Conditional on the two partitions, sites in distinct cells \(I\cap K\cap L\) use disjoint pin variables. Collapsing parallel pins therefore gives independent cell edges with probabilities exactly \(P_{KL}=1-\prod(1-\varepsilon_x)\). For a finite observer, only finitely many components are incident; marked components that are absent from these sets are appended as isolated rows or columns.

Each connection contains a simple alternating path. A simple path's edge probability factors because its edges are distinct. The union of such path events is bounded by their summed probabilities. Enlarging this sum by all nonnegative alternating-walk monomials gives \(\sum_{j\ge0}(PP^{\mathsf T})^jP=P(I-P^{\mathsf T}P)^{-1}\) under \(\|P\|_{\rm op}<1\). A walk that repeats an edge is only an extra algebraic term; its monomial need not be the probability of a repeated independent edge use. The manuscript explicitly states this distinction, and FI26 is valid.

Splitting according to the stated partition-measurable good event gives FI27, with both terms averaged under **the squared-source-biased law**. A small bad-event probability under the unweighted FK pair measure would not suffice. No such substitution is made. The criterion is conditional: the author proves no critical estimate for either of its two terms. Infinite incidence graphs are approached by finite observation/path exhaustion; the manuscript does not assert an unproved infinite matrix inverse.

## 10. FI28–FI29 and Section 7: copies, infinite volume, and full source

### Repeated physical sites

Applying Lemma 1 separately to independent copies yields independent erasure flags. At a fixed physical site, the information relevant to the target consists of the union flag and the bit if at least one copy reveals it; the union probability is FI28. More detailed copy flags carry no additional spin information once that union status is known. Disjoint physical sites use disjoint independent flags.

Alternatively, the complete same-site product kernel is again binary symmetric. Applying the scalar comparison with balanced input and target equal to that input bounds its actual grouped reliability by the union-erasure probability, proving FI29. The grouping has to precede use of a physical-site budget. The distinction between pooling raw Gaussian records before taking a quotient and grouping already formed quotient records is correct; \(b(\sum_i r_i)^2\) does not describe the latter in general.

### Infinite free state

Under monotone free FK exhaustion, connectivity of a fixed finite vertex set stabilizes to the limiting connectivity partition. A connection in the union has a finite path, so it is already present at a finite stage. Coloring its components independently gives the prescribed free-state finite spin marginals. This argument does not require exclusion of infinite FK clusters.

For finitely supported source and finitely many observed sites, the enhanced expression only requires the partition of their finite union. Zero-source clusters can still mediate incidence connections, but they are represented through their observed vertices and are retained. This is enough for FI12 to pass to the infinite-volume measure. In the original hard-observer experiment, the finite q-atoms have positive limiting probabilities by finite energy, and their numerators and denominators converge. For a general finite local observer, the comparison may be made in the limiting original measure itself, or reduced through FI8 to these finitely many hard atoms. No approximation by a quenched agreement-graph law is involved.

### Full summable source

At a fixed scale the source is summable, hence \(|X|\le W\). If \(\eta_S\) is the truncated source tail, then \(|X-X_S|\le\eta_S\), \(C_S\to C>0\), and \(H_S\to H\) uniformly. Conditional expectation is an \(L^2\) contraction, so the original posterior energies converge for every observer.

For each FK partition, nonnegativity of the source gives

\[
0\le\sum_K a_K^2-\sum_K a_{K,S}^2\le2W\eta_S.
\]

The two-layer numerator changes by at most \(4W^3\eta_S\), using \(\sum_Ka_K^2\le W^2\). The connection indicators depend on the partitions and pins, not on the source truncation. This is a uniform bound, so it passes both the exact enhanced identity and the squared-mass marking to the full source. Restoring the denominator to the limiting **original \(C^2\)** is justified. There is no requirement that a tail error be uniform in \(R\); the source is restored separately for each real \(R\) before the scale limit.

### Countable records and metadata

At fixed source, the target \(H\) is bounded. Along increasing finite copy sets its conditional expectations form an \(L^2\) martingale, and the squared norms increase to the complete observer energy. On the erasure side, a connection is witnessed by a finite path and finitely many pins, so the connection events also increase. Grouped same-site reliabilities increase by the same bounded martingale argument; decreasing products define the countable union probabilities. The occupation estimates pass by monotone sums, with the cap at one handling an infinite budget.

These steps justify the stated countable extension without a reference-density uniform-integrability assumption. Independent random metadata can be conditioned on first and then averaged; a vanishing conclusion then requires the corresponding averaged bound to vanish. Adaptive spin-dependent schedules are expressly outside the claimed result, because their conditional kernel and flag independence would need another argument. The manuscript's scope is accurate.

## 11. FI30: the partition-enhancement gap is real

For one observed site, the balanced bit and \(E(Hq_x)=s_x\) give \(E(H\mid Y_x)=s_xT_x\) and energy \(\varepsilon_xs_x^2\). Given both FK partitions, only their incident color product can correlate with that record, so the enlarged posterior equals \(a_{K(x)}b_{L(x)}T_x/C\). Its squared energy is \(\varepsilon_x\zeta_x^2\). The conditional output reference remains balanced, and the two FK layers are independent. Pythagoras then gives FI30 exactly.

As an independent analytic check that the gap need not vanish, take two vertices, equal source weights one, and one finite ferromagnetic edge with \(t=\tanh J\in(0,1)\). The original FK edge is open with probability \(t\), so \(W_x\) equals one or two. Consequently

\[
C=2(1+t),\qquad F_x=1+t,\qquad
s_x=\frac{1+t}{2},\qquad
\zeta_x=\frac{1+3t}{2(1+t)}.
\]

Thus \(\zeta_x-s_x=t(1-t)/(2(1+t))>0\), and any positive reliability gives a strictly positive FI30 gap. This argument uses no numerical checker. It confirms that replacing the squared-mass occupation by \(s_x\), or reversing FI16 to obtain reconstruction, would discard actual information supplied by the hidden partitions.

For one bit the noise-to-erasure comparison is exact because its original prior is balanced. Therefore this example isolates partition revelation as the loss. For several sites the full Hilbert-space difference in Section 8 remains the exact gap between the original erasure posterior and FI12. An upper bound such as FI16 needs no gap control; a useful lower reconstruction conclusion would need additional input. The manuscript does not claim a general quantitative bound on this gap at critical scale.

## 12. FI31, prior work, and the scope correction

I read the complete SOA proof and its complete independent review, including the actual denominator treatment, source allocation, strong/weak comparison, operator condition, trace cost, and countable passage. The polynomial displayed in **SOA6** and theorem **SOA7** give the imported FI31 comparison in exactly that domain. SOA15 concerns intermediate derivative bounds. The v2 citation correction is therefore required and now correct.

The deduction of a uniform \(O(R^{-1})\) bound from bounded \(J\) retains a common \(\kappa\le\bar\kappa<1\). Merely requiring \(\kappa_R<1\) separately at each scale would not control the rational and exponential factors as \(\kappa_R\uparrow1\). The amended paragraph now states the needed margin. Its growing-logarithmic regimes remain those stated in SOA, under SOA's hypotheses. They are not established anew by FI or claimed as B15 novelty.

FI's total-reliability regime and SOA's operator/trace regime are different sufficient criteria. A distributed observer can have large total reliability while its SOA budget remains useful, and hard records may lie outside SOA's domain while falling inside FI's inexpensive occupation regime. Neither method is proved to dominate the other. LR supplies the exact additive subtraction, and the separate critical Curie–Weiss calibration is not imported as a cubic-lattice mixture identity. This comparison has the correct direction and model scope.

The author's primary-source credit to Abbe–Boix is appropriate. The classical synchronization mechanism is not presented as a new historical discovery. The part developed in this research unit is the original-Ising source contraction, its squared FK marking and occupation consequence, and its relation to the complete multisite posterior and enhancement gap. The development note's statement about the author's order of discovery is its own formation record; this reviewer does not claim independent timestamp evidence beyond the preserved files and review exchange.

## 13. Computation, mathematical verification, and remaining work

I read the entire exact-rational checker, 9021 bytes, SHA256 `258651caf86794f6a14b8ba3dfcf62e9fc27754eacaeeeb58ba68bb2b0467b62`, and its full 3509-byte output, SHA256 `8fd4b77954520fa8744d16bfa5aae1e0ce16f4822fb6903bc624886b431fe663`. The author's development note is 14374 bytes, SHA256 `23dad0bf6398d145e572743290acb9dfac0cd4482918b5a545fd0d9b08ce1b4a`. These are unchanged from the original freeze.

The code separately enumerates original spin/overlap posterior atoms and FK cluster-color posterior atoms on the stated plaquette. It includes a repeated physical site, a hard copy, incidence cycles, nonuniform couplings and source, and the actual \(N^2/D\). Its output records 4096 cluster-color posterior instances and the stated increasing sequence of noisy, erasure, enhanced, and both-root-hit energies. I did not rerun it, since its default execution would overwrite an author-owned output and no computational question remained after the analytic review. The listed author PASS is accepted as a record of that finite check, not as a proof of arbitrary-prior comparison, infinite-volume passage, or critical scaling. This review's verdict rests on the mathematical reconstruction in Sections 4–12.

The complete v2 manuscript therefore passes with its declared boundaries. The outstanding tasks are substantive:

- Estimate the squared-source-biased two-layer connection for a macroscopic critical observation scheme, beyond the total-reliability occupation bound, or prove the source-weighted matrix criterion in such a regime.
- Control the added information from FK partition revelation if a lower reconstruction statement is desired.
- Supply any additional even-posterior payment required by a chosen deficit certificate; FI16 is an odd-posterior upper bound.
- Establish a positive original Binder floor or the conformal-limit conclusions by further arguments. FI24's vanishing observer information does not establish a vanishing original deficit.

No automatic connection to the spatial MR magnetic-response reduction, no random-domain boundary-flux payment, and no solution of the original critical three-dimensional Ising conformal-limit problem is certified here. The accepted result is the exact original-posterior upper-bound framework and its fully justified sufficient regimes at the stated source, law, and scale scope.
