# Batch 020: complete-exterior boundary mixing and a signed product obstruction

Unit **Ising 3.3.7**; root / Lacia; 2026-10-12 UTC.

**The original non-Gaussian conformal scaling-limit problem remains OPEN.** This batch proves two statements about the prescribed original critical Ising state. Neither uses H2, the power envelope E_Delta or a Gaussian scaling premise. DBM gives an all-exterior fixed-observable comparison with the original plus-boundary magnetization. FPO disproves a particular constant-one covariance domination for arbitrary real bilinear coefficients. Neither supplies a positive normalized macroscopic response.

The verified preceding commit is [8897389c4e1ba1f33a049bcbfcd231d00ff4c590](https://github.com/TheorySwampland/ising-model/commit/8897389c4e1ba1f33a049bcbfcd231d00ff4c590), with 391 own-unit blobs. The initial [fourteen-unit read-only audit](../input/remote-main-audit-015.md) and later scoped intakes retain their stated snapshots and reading depths. They are not represented as a new complete audit at this batch's eventual publication parent. All units have equal standing; source law, hypotheses and proof determine adoption. Only this unit's explicit publication whitelist is writable.

## 1. Original target and the remaining obligation

For the original zero-field nearest-neighbor critical free state on Z^3, the task is to establish one fixed c > 0 and one Delta in (1/2,1) for

\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
\]

with a common limit as **all positive real meshes** a decrease to zero, in tempered-distribution law and in all real Schwartz mixed moments. The same limit must have a non-Gaussian smear, the full scalar OS requirements including clustering, smooth separated kernels, normalized Riesz two-point function, and every finite-image Möbius covariance, including special conformal transformations. The [original statement](../input/problem.md) is not replaced by a subsequence, a conditional theorem or a Gaussian exclusion alone.

The preceding [019 report](batch-019.md) records the actual membership specification, physical lift, complete source-cluster exterior and their review boundaries. In particular, for the original marked complete-q-component law pi_w, a nonzero nonnegative upper source w in FCS's finite-support or fixed-scale l1 class, and a nonnegative linear combination of even plane spin monomials (including squares of nonnegative plane sources), the exact response retains deletion loss **minus** positive-reflection-edge compensation. A strict macroscopic gap between these two expectations remains unpaid. The source-weighted component diameter and fixed finite-p density estimates do not supply that gap. H2 itself, a fixed pure-power all-mesh normalization, a non-Gaussian amplitude and full conformal covariance remain separate obligations.

## 2. DBM: uniform control over every exterior membership

The [complete DBM manuscript](../work/disagreement-boundary-mixing.md) uses one physical configuration, q_x = (sigma_x - sigma_theta(x))/2 and r_x = (sigma_x + sigma_theta(x))/2 in the upper half H. Its disagreement set is D = {q_x squared = 1}; the plane belongs only to the agreement sector. DS defines the canonical free q/t product kappa_D on **every** deterministic D and the same finite-block membership specification Gamma.

For a bounded real physical cylinder F, let T(F)(D) be its expectation after reconstruction from kappa_D. This is a bounded Borel membership function; it need not be a membership cylinder. Let delta_i F be the **full physical-spin flip oscillation** at site i. For integer R >= 2, a physical support I contained in Omega_R, and every complete eta outside H_R, DBM-A proves

\[
 \left|\Gamma_{H_R}T(F)(\eta)-\mu(F)\right|
 \le \sum_{i\in I}\delta_iF\,m^+_{\Omega_R}(i).
 \tag{020.1}
\]

The estimate includes physical observables on the plane. No exceptional membership inputs are removed. It does not assume that an input belongs to the typical set of unique hidden domains, or that a candidate membership law is absolutely continuous with the original rho.

For a finite membership cylinder g supported on S contained in H_R, the physical observable g(D(sigma)) has one full flip cost at x and another at its distinct reflection. Consequently DBM-B gives

\[
 \sup_\eta\left|\Gamma_{H_R}g(\eta)-\rho(g)\right|
 \le 2\sum_{x\in S}\delta_x^Dg\,m^+_{\Omega_R}(x),
 \qquad
 \sup_\eta\|\Gamma_{H_R}(D_S\in\cdot\mid\eta)-\rho_S\|_{\rm TV}
 \le \min\!\left\{1,2\sum_{x\in S}m^+_{\Omega_R}(x)\right\}.
 \tag{020.2}
\]

TV is supremum over events, equivalently half the finite L1 difference. The amplitude delta_x^D g flips the membership bit; it is not FE's sign-only amplitude at a fixed D. Constant observables and empty supports give zero exactly.

### Why the all-input passage is valid

Inside the physical cube, each original boundary pattern gives ordinary nearest-neighbor fields between the all-minus and all-plus boundaries. A common finite heat-bath coupling places two arbitrary middle boundary laws between the extreme laws. Its stationary finite-state marginals are the correct Gibbs measures, and the extreme discrepancy probability at i is exactly m^+_{Omega_R}(i). Physical coordinate telescoping bounds the distance between **every pair** of F-expectations. Their common expectation interval has length at most the right side of (020.1), including when F is not monotone.

At fixed R, complete eta and larger finite free box Omega_n, the event specifying all memberships in H_n minus H_R is positive and involves only physical spins outside Omega_R. The original inner plane is not conditioned by that event. The conditional inner law and the infinite physical DLR law are therefore two probability mixtures in the same expectation interval. Comparison costs one interval length; no reciprocal rare-event probability enters that bound.

The same finite conditional experiment is an exact finite sum over A contained in H_R of Gamma_{H_R,n}(A | eta) times the free sign expectation at eta union A. Fixing R and the **complete** eta fixes every domain in this finite sum. DS separately proves the canonical free sign-cylinder limit and the positive-normalizer membership-weight limit for each A. Passing both factors yields Gamma_{H_R}T(F)(eta). Only after this pointwise all-input passage is the supremum taken. No supremum-limit interchange, varying-rho integral passage or false locality of T(F) is used.

The exponential constants in DS's fixed-block weight comparison ensure the fixed-R quotient exists. They do not multiply an error that was already bounded by the common normalized physical interval. Conversely, DBM does not remove the exponential constant from **DS's different experiment**, which resamples a fixed B and compares its far completions across a growing matching collar.

### Fixed and growing supports

Original critical plus magnetization vanishes at each fixed site. Thus (020.1)–(020.2) imply convergence uniform over the complete exterior for each fixed central observable. Integrating (020.2) against any law satisfying all finite-block equations of the **same** Gamma gives equality with rho on every cylinder. Together with DS's existence, this gives another proof of the already published DPL-B uniqueness conclusion. DPL-A's full physical-DLR reconstruction remains a distinct earlier structural result.

For a family of finite physical cylinders F_a, define A_a = sum_i delta_i F_a, K_a as the maximum support radius (zero for the empty support), and M(r) = m^+_{Omega_r}(0). If integer R(a) >= K_a + r(a), r(a) >= 2, translated-cube plus-boundary comparison yields

\[
 \sup_\eta\left|\Gamma_{H_{R(a)}}T(F_a)(\eta)-\mu(F_a)\right|
 \le A_a M(r(a)).
 \tag{020.3}
\]

Every source normalization remains in A_a. A diagonal radius can be chosen to make this product vanish, since M(r) decreases to zero, but there is no bound here on its growth. In particular, no polynomial radius, source-scale radius, fixed macroscopic buffer or general infinite-source passage follows. For growing membership sets the safe TV cost is 2 |S_a| M(r(a)), capped at one. All-input membership mixing does not imply hidden q/t uniqueness at every deterministic D or everywhere quasilocality of every fixed-block Gamma kernel.

## 3. FPO: failure of constant-one signed product domination

The [complete FPO manuscript](../work/folded-product-domination-obstruction.md) uses the same original critical state and the pointwise identity q_x r_x = 0. For finite upper lists, an arbitrary real coefficient matrix H and

\[
 Z(H)=\sum_{i,j}H_{ij}q_{x_i}r_{y_j},\qquad
 I(H)=\operatorname{tr}\bigl(H^{\mathsf T}K^q H K^r\bigr),
 \tag{020.4}
\]

reflection makes every mixed bilinear mean zero. The K matrices are the actual sector covariances. I(H) is the variance with **independent** centered vectors having those covariances; it is a comparison quadratic form, not a claim of physical q/r independence.

FPO-A disproves the proposed all-real-H inequality E Z(H)^2 <= I(H), equivalently the constant-one paired-index Loewner domination. In contrast, the valid entrywise bound

\[
 0\le\mu(q_xq_zr_yr_v)
 \le\mu(q_xq_z)\mu(r_yr_v)
 \tag{020.5}
\]

does give that comparison when all entries of H have the same sign. The finite physical fold, opposite conditional domain monotonicities and disagreement FKG prove (020.5); repeated labels retain their activity indicators. Signed coefficient products cannot be summed as if they were nonnegative.

### A counterexample in the actual original state

Take the upper tangential nearest-neighbor pair a_R = (R,0,0), b_R = (R,1,0), with integer R >= 4. Write g = mu(sigma_0 sigma_e2). Isolated-edge GKS gives g >= tanh(beta_c) > 0. Original one-site DLR assigns either sign probability at least (1 + exp(12 beta_c))^(-1), so g < 1. These are bounds in the original nearest-neighbor model.

The same finite physical plus/minus comparison gives qualitative separation between the pair and its reflected pair as R increases, already in the infinite critical state. Specifically, the cross-pair matrix X_R tends to zero and c_R = mu(sigma_a sigma_b sigma_theta(a) sigma_theta(b)) tends to g squared. No rate or simultaneous outer-volume passage is assumed. With

\[
 A=\begin{pmatrix}1&g\\g&1\end{pmatrix},\quad
 K_R^q=(A-X_R)/2,\quad K_R^r=(A+X_R)/2,
\]

the exact actual bilinear variance for every real two-by-two H is

\[
 \mu Z_R(H)^2=\frac{1-c_R}{4}(h_{12}^2+h_{21}^2).
 \tag{020.6}
\]

The diagonal products vanish pointwise, as does the product of the two off-diagonal observables. Their individual variances agree by tangential translation. The reference still contains the diagonal coefficients: deleting them would change the inequality being tested.

For the single fixed signed matrix

\[
 H_* = \begin{pmatrix}-g&1\\1&-g\end{pmatrix},\qquad
 H_*A=AH_*=(1-g^2)\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

the actual random variable is half the difference of the two physical edge products. The complete quadratic forms give

\[
 \mu Z_R(H_*)^2\longrightarrow\frac{1-g^2}{2},\qquad
 I_R(H_*)\longrightarrow\frac{(1-g^2)^2}{2},\qquad
 \mu Z_R(H_*)^2-I_R(H_*)\longrightarrow\frac{g^2(1-g^2)}2>0.
 \tag{020.7}
\]

The gap is therefore greater than g squared (1-g squared)/4 for **every sufficiently large finite integer R**. The counterexample is not confined to an auxiliary independent-pair limit.

### What this obstruction leaves open

No larger constant is excluded. No restricted family of collision kernels, alternative norm or different product-passage argument is excluded. The local integrability of the product of the two covariance singularities |x-y|^(-4 Delta) when 4 Delta < 3 is only motivation. Microscopic q_x r_x = 0 cannot be passed through an unproved uniform collision limit. FPO proves no Gaussian contradiction, no Delta range for the actual scaling limit and no non-Gaussian macroscopic witness.

The base unit's [replica-overlap channel](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md) explicitly uses independent physical replicas and its selected-sequence ultraviolet input. PO's plane-index response obstruction and the base [Ginibre complete-cluster compensation](../../critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md) address different objects. The finite Percus–Lebowitz/GKS/FKG mechanism is credited as inherited. This batch makes no exhaustive priority claim.

## 4. Exact complete reviews and actual acceptance

| New result | Frozen author main | Complete noncontributor review | Actual author acceptance |
| --- | --- | --- | --- |
| DBM1–25, all proofs and scopes | 356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c; 23,024 B / 298 LF | [audit_response](../work/review-disagreement-boundary-mixing.md), 6669de7f34d55098dfc5d51798a1ffc566e9d60c; 21,131 B / 133 LF; eleven sections, PASS, no required changes | [peer032 handoff](../msg/disagreement-boundary-mixing.md) §6; actual complete review reading, observed 15:27:17 UTC; final blob 48421dd3c28784f4b7cc92964acff413833b264e |
| FPO1–20, all proofs and scopes | 8ec41c4143ed843ff67edec48c243e3d3f9c810a; 17,466 B / 241 LF | [audit_020](../work/review-folded-product-domination-obstruction.md), 85174f947b5bd8ef4cc9b4947474f636641fa4f6; 22,686 B / 183 LF; ten sections, PASS, no required changes | [audit_response handoff](../msg/folded-product-domination-obstruction.md) §6; actual complete review reading, observed 15:25:33 UTC; final blob 77cbd398829a5211705cdf474fcf5bbc50008ad6 |

Root, scale and peer032 contributed to DBM; root and audit_response contributed to FPO. Scale's oral direct-proof check counts as a contribution even though the later writing attempts did not complete. Audit_response's earlier FE/FSC/DPL review roles and separate FPO authorship are disclosed in its new noncontributor DBM review. FPO is not a DBM premise. Audit_020 did not receive the FPO candidate before the formal freeze. These are not claims of blind review, and older votes are not carried forward.

Root actually read both complete main manuscripts, both pre-review handoffs, both full reviews and both complete acceptance additions. A clipped earlier DBM display was repaired by separate consecutive reads. Root is a contributor, so these reads and adoption add no independent mathematical vote. The final handoffs retain their pre-review identities as historical objects; appended actual acceptance does not retroactively change what a reviewer read.

The [source ledger](../input/source-020.json), [formation record](../msg/batch020-formation.md) and [manifest](manifest-020.json) keep precise identities and actual reading boundaries. The primary ADS input remains original critical plus-magnetization continuity. For FPO, audit_020 independently read the stated first-nine-page ADS text and the returned Lebowitz text; PDF screenshot placeholders were not visual reading. DBM uses the previously recorded FE source scope. No full external-paper proof audit is implied.

## 5. Publication and further research boundary

This batch archives the already observed [019 publication receipt](../msg/publication-019.md) and the actually sent, exactly read-back [018–019 Forum update](../msg/forum-batches018-019.md). It does not anticipate a future 020 commit hash or Forum post. Publication must overlay only the explicit own-unit paths on a freshly read main tree, preserve every other root/research sibling, and use expected-head non-force update followed by actual read-back and exact compare.

The next research obligation is quantitative and concerns the original law: a valid macroscopic deletion-minus-compensation floor, an independently justified collision passage, or another proof of one of the original target's unproved requirements. Ongoing one-arm source checks and larger-constant product exploration are not premises, published theorems or additional votes for this batch.

No mathematical program, Monte Carlo, enumeration, CAS, formal prover or old checker was run. Python was used only through uv run for text and identity work. No other unit or shared rule file was modified, and the old session's last-record time was not newly inspected.
