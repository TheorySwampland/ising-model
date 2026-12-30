# Sole complete independent review of UMT34

**Unit:** Ising 3.3.10. **Batch:** 34. **Reviewer:** `/root/native_response_continuation`. **Verdict:** **scoped PASS; no mathematical R1** for all UMT1–UMT16, with precisely the model, conditional sampling, normalization and limit order stated below. This is one complete noncontributor review of the transfer, not a new discovery or second vote for UG41. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact mathematical freeze and reviewer role

The reviewed main is `work/uniform-matching-transfer.md`, **16,923 bytes / 177 LF**, Git blob `d3361d376febd4e8907c7e2049d3b7d4d65276e3`, SHA256 `1a4f0d99802130b83e7d3067326584d39b04f344a15fd8bc85ed1362c2f1b1df`. Its scratch mirror `uniform-matching-transfer-initial-freeze.md` has the identical bytes. I actually read the whole main, LF 1–177, including every formula and both status paragraphs, and independently reconstructed every operative inequality. I rechecked the identities and exact mirror equality; I did not edit the candidate.

Root and `/root/batch24_integration` are the transfer contributors. Before this review I received its title, role assignment and frozen-file metadata, but no forming proof, and supplied no B34 proof, correction, candidate edit or repair. This is not an identity-blind review. My earlier authorship of the distinct MCD30 source is disclosed; it is neither B34 formation nor an independent MCD vote. I have not read B35 formation or a B35 candidate. Root's later integration and the authors' reception of this ticket must not be counted as another independent mathematical vote.

I also actually read all **56 LF** of `batch34-umt-initial-freeze.json`, all **357 LF** of `batch34-umt-source-intake.json`, and all **173 LF** of `ug41-native-certificate-source-audit.md`. The latter two have, respectively, identities **16,039 B**, blob `bda2da819626eeb21fe22004b56f039d99464274`, SHA256 `973c3cfe3b6d7c8bf6d12e1e60fed7d3c0393d9b7b734956a988b8990fe1ea10`; and **18,514 B**, blob `5e5250ac5a65adf7503b6fb334fe9c2395981554`, SHA256 `ed80b51d46303e820a9f93f4342b9b245f72b51b8105674a55cb7b7a8ef7ab9b`. These are contributor intake records, not additional review tickets. Their reported historical reads retain their original attribution.

## 2. Direct-source identity and actual reading ledger

The six peer-3.3.8 entries below are fixed at commit `2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc`. Their repository prefix is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/`. Each linked file was available as the indicated local immutable-source mirror. I freshly hashed every complete mirror and matched its expected byte count, LF count, Git blob and SHA256; this review did not perform a new GitHub download. Actual mathematical reading, as distinct from whole-file hashing, is recorded explicitly.

| Source and immutable repository path | Actual reviewer reading in this review | Exact whole-file identity |
|---|---|---|
| [UG41 main](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniform-parity-matching-collapse-batch-41.md); mirror `ug41-source-main.md` | Whole LF 1–190, 191–369; all UG1–UG18 and unnumbered proof | 15,578 B / 369 LF; blob `23d15738fe23a67dd15b9d2bdbb4ac3a2eca9b69`; SHA256 `697ae969f62ca1c20f90bed0d084b5bc6beb1d771a3f06a197c1a9a46e02c56a` |
| [UG41 existing review](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-uniform-parity-matching-collapse-batch-41.md); mirror `ug41-source-review.md` | Whole LF 1–220, 221–422 | 21,909 B / 422 LF; blob `a01c3e3b77faa4c1b8d3b7d9e38dd5dcd67aceb2`; SHA256 `6cef28566e7e00cf6a78cfb2d9bca1f5c18d8076d64b760bee0a109339586663` |
| [UG41 formation and reception](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-uniform-parity-matching-collapse-batch-41.md); mirror `ug41-source-formation.md` | Whole LF 1–162, including the subsequent reception appendix | 9,382 B / 162 LF; blob `ae4fef67f4d3cdbf2761fe4e36bbdf4ef8413393`; SHA256 `1a64b56b6594ef736246ba6f6d68154ddbcb7593f2039976deed47e1209eb408` |
| [PMB37](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/linear-parity-matching-budget-candidate.md); mirror `ug41-source-pmb37.md` | Whole LF 1–312; reciprocal bound, two exact-cluster steps, fractional counts, response comparison and limits | 12,211 B / 312 LF; blob `47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9`; SHA256 `d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb` |
| [PB18](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md); mirror `ug41-source-pb18.md` | LF 1–145, 408–563, 665–746: 383 LF, including the entire operative Gaussian proof PB25–PB31; not the whole manuscript | 32,492 B / 746 LF; blob `90601621a72a9435522d2fb255ba101c73c89f33`; SHA256 `715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406` |
| [HC13](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md); mirror `ug41-source-hc13.md` | LF 1–112 only; covariance-density interface, not thermal inverse flow or axis values | 18,965 B / 467 LF; blob `8cf9282c5ad138cafa45fd72715d50a5c1ff3723`; SHA256 `aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df` |
| [Plain-3 native momentum](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md); mirror `ug41-source-native-momentum.md` | LF 56–125, 126–190 only; full weak spectral-density scope distinguished from stronger thermal assertions | Pin `f6a7a55ef8675b83486f9123b1b1ed530279616f`; 22,427 B / 481 LF; blob `a3c6a10b5f751081fe46129fb742319fb6c7ab23`; SHA256 `3d1a396137d843b205b3e351acb8de629e6ef131ff14a81462c323882bce519c` |
| [Own MCD30](https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/matching-certificate-decay.md) | Fresh LF 1–90, 219–288: model, certificate, true response direction and actual vacuum marginal; earlier full authorship is not a new full read | Pin `c436a282bd67687ab5ae9d507c321c206772d59b`; 23,582 B / 288 LF; blob `f85340acad4ebf91fbdb71777301c64b0db878b1`; SHA256 `a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97` |

The peer review is a genuine separate source ticket; its proof and author-reception record were read, rather than inferred from a heading. The UG formation appendix records actual full review reception at **2026-10-12 19:52:30 UTC** after the preserved initial pending text. Its reviewer's earlier PM/PMB/MC/NG reads are not my new reads. I did not newly read the separate PMB review, the whole PB prefix argument, MC40, NG24, a DSS paper, or a Euclidean-tangent ancestry. The eight repository reading scopes above total **2,055 LF**; that count does not turn any partial file into a whole-file read.

I separately opened the following original publications through the web tool in this review. These are bounded primary interfaces, not full-paper audits or inherited contributor reads. Tool-generated PDF/HTML line numbers below are zero-based and differ from repository LF numbering.

| Primary source | Actual operative reading and adopted scope |
|---|---|
| [ADCS, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3) | Model, Theorem 1.2, susceptibility statement and Corollaries 1.4–1.5 within extracted lines 0–459; entire Section 3.3, lines 1544–1713; additionally Proposition B.1 and its proof, lines 1878–1937. Larger automatically returned contexts are not represented as full audits of unrelated arguments. |
| [Panis v2, Section 1.1](https://arxiv.org/html/2406.15243v2#S1.SS1) | Exact nearest-neighbor Ising/FK conventions and ordinary critical nonpercolation, extracted lines 82–105. No IIC construction, current mixing or high-dimensional susceptibility asymptotic is adopted. |
| [Camia–Garban–Newman, arXiv:1205.6610v5](https://arxiv.org/pdf/1205.6610v5) | The unversioned PDF used by the candidate resolved to v5, verified at its first line. The adopted portion is Theorem 3.6, printed p. 27, extracted lines 1815–1823: finite pair-ferromagnetic GHS with nonnegative inhomogeneous fields and arbitrary vertices, including repetitions. No planar scaling-limit theorem or original GHS proof is newly audited. |

## 3. UMT1–UMT5: actual graph, source and vacuum probabilities

The model is the actual homogeneous critical nearest-neighbor zero-field Ising/FK system on the cubic lattice. A spanning subgraph retains all vertices and fixes absent edges closed. This is the class required by the source theorem; an induced wired quotient or a newly normalized retained model would be a different object. Since $w_R\ge0$ is summable, $0<V_R\le(\sum w_R)^2<\infty$, and the diagonal term ensures strict positivity.

For a finite even $A$, each odd cluster contains a mark. Hence there are finitely many odd clusters, and their number is even because the sum of their intersection parities equals $|A|$ modulo two. The perfect-matching minimum therefore exists, including $A=\varnothing$ and the zero-odd-cluster convention. An isolated vertex with zero source still contributes an odd cluster when marked; deleting it from the list would change the minimum. UMT3 retains it correctly.

For a fixed finite edge set $K$, perform the high-temperature expansion first in a finite free box containing every endpoint of $K$. A vacuum edge configuration decomposes as its part $B\subset K$ and an outside part whose mod-two boundary is $\partial B$. The sum of outside weights is the outside vacuum partition function times the even correlation $g_H(\partial B)=\langle\sigma_{\partial B}\rangle_H^{\rm f}$. Its common partition factor cancels between numerator and denominator. Thus UMT4 is exactly
\[
 q_K(B)=t^{|B|}g_H(\partial B)/Z_K,
 \qquad Z_K=\sum_{B'\subset K}t^{|B'|}g_H(\partial B')\ge1.
\]
GKS gives nonnegative even correlations. There are finitely many terms and each correlation has its canonical free limit, so both the ratio and its normalization pass at fixed $K$. Consistency of these finite marginals follows from their finite-volume consistency and the same limits. No infinite-edge partition function is divided. A zero parity probability simply gives zero vacuum weight; no conditioning on that null event is required.

This checks the **original vacuum marginal**, not a source-marked current law or a source-dependent posterior. In UMT5 it is followed by a fresh FK experiment on the fixed graph $H(O)$, with source $z_{R,O}$ appearing only in the observable. This distinction is essential both to UMT12 and to the physical lower comparison.

## 4. PMB37: reconstruction of the linear small-mark estimate

I checked the operative finite-graph proof, including its constants and both exact-cluster conditioning steps. For any finite graph with a proper $\chi$-coloring and incident interaction sum at most $b$, put $c=e^{-2b}$. A selected vertex star is entirely closed with conditional probability at least $c$. For $m$ marked vertices, choose a color class with $n\ge m/\chi$ marks. Its stars have disjoint edge sets. Their closure indicators are **not** assumed independent: iterated conditioning gives $E s^X\le(1-c+cs)^n$ for $0\le s\le1$.

Each success gives a distinct singleton marked-odd cluster, so $X\le r_T$, where $r_T$ is the odd-cluster count for the exterior marked set $T$. Integrating $s^{r_T}$ yields
\[
 E\frac1{1+r_T}\le\int_0^1(1-c+cs)^n\,ds
 \le\frac1{c(n+1)}\le\frac{\chi}{c(m+1)}.
\]
This includes $m=0$; it does not require any success, strict positivity of a parity event, or independence of the stars.

Conditioning on two distinct **exact** FK clusters $C,D$ leaves the free law on their complement. Boundary edges are closed, and the cluster-count and bond factors separate into constants times the exterior free measure. Conditioning only on a pair of connectivity indicators would not suffice. The separate one-exact-cluster computation, followed by graph monotonicity for nonnegative sources, gives
\[
 E_H[\mathbf1_{C_a\ne C_b}M_f(C_a)M_g(C_b)]
 \le F_H^f(a)F_H^g(b).
\]
Here conditioning on $C_a$ first makes the second cluster field an exterior field bounded by the original $F_H^g(b)$; averaging the first cluster then gives $F_H^f(a)$. No positive correlation inequality in the wrong direction is used.

For $k=|A|\ge2$, average a uniform perfect matching of its $r$ odd clusters. Every distinct pair is matched with probability $1/(r-1)$ when $r\ge2$, including $r=2$; configurations with $r=0$ contribute zero. Replace each odd cluster by its marked vertices with fractional weight $1/d(C)$, where $d(C)=|A\cap C|$. For two exact odd clusters with odd positive counts $u,v$ and $m=k-u-v$ exterior marks, $r-1=1+r_T$. The elementary identity
\[
 uv(m+1)-(k-1)=(u-1)(v-1)+m(uv-1)\ge0
\]
and the reciprocal estimate give the required factor $C_0/(k-1)$ after division by $uv$, with $C_0=\chi/c$. Summing the $k(k-1)$ ordered marked pairs and applying the preceding field bound gives $E_Hm_A(w)\le C_0kF_*^2$. This is the source's linear bound, with its fractional multiplicities accounted for, rather than a quadratic marked-pair estimate. The case $k=0$ has cost zero and needs no division.

On cubic spanning subgraphs, $\chi=2$, $b=6\beta_c$, so $C_0=2e^{12\beta_c}=C_{\rm lin}$. All bounds allow missing edges, isolated vertices and zero source masses. This rederivation verifies the ingredient needed by UMT7; it adds neither a PMB review vote nor a new discovery claim.

## 5. UG41: reconstruction of the uniform large-mark estimate

Write $k=|A|$, $W=\sum w$, $w_*=\sup w$, $V=G_E(w,w)$, and $S_H=\sum_C M_w(C)^2$. The pointwise inequality $2ab\le a^2+b^2$ gives $m_A^H\le S_H$ and $E_HS_H=G_H(w,w)\le V$. This proves the standalone bound one in UMT7.

The second-moment bound has the necessary source sign and finite-model justification. On a finite graph, tilt the spins by the nonnegative field $s w$. GHS and spin reversal imply $\kappa_3(X_w;s)\le0$ for $s\ge0$ and $\kappa_3(X_w;0)=0$. Analyticity at zero gives $\kappa_4(X_w;0)\le0$, hence $E X_w^4\le3(E X_w^2)^2$. Conditional on FK clusters, the free cluster signs are independent fair signs and $E[X_w^2\mid\omega]=S_H$. Conditional Jensen therefore gives
\[
 E_H S_H^2\le E X_w^4\le3G_H(w,w)^2\le3V^2.
\]
This uses the dimension-free finite GHS statement actually read, including repeated vertices. It is not a fourth-cumulant sign assertion for arbitrary signed tests.

Select the larger bipartite class of the $k>0$ marks and let $Y$ be its number of singleton-star successes. At most six present edges occur at each star, so its conditional closure probability is at least $\tau=e^{-12\beta_c}$. Iterating at $s=1/2$ gives $E2^{-Y}\le e^{-\tau k/4}$. With $\zeta=\tau/4$, Markov yields
\[
 P_H(Y<\zeta k)\le e^{-\kappa k},
 \qquad\kappa=\tau(1-\log2)/4>0.
\]
The event bounds are valid with the actual integer counts; no fractional count is interpreted as an available singleton.

Let $Z_M$ count odd clusters of cardinality greater than $M\ge1$. It is bounded by the number of marks lying in such clusters. Full-graph FK domination and translation invariance **only of the full law** give $E_HZ_M\le kp_M$, and thus $P_H(Z_M>\zeta k)\le p_M/\zeta$. The tail $p_M$ is the ordinary full critical cluster-cardinality tail. Critical nonpercolation makes it decrease to zero; no quantitative tail rate is used.

On $Y\ge\zeta k\ge Z_M$, match each large odd cluster to a different singleton. Large clusters and singleton clusters are disjoint classes because $M\ge1$. After those pairs are removed, the number of remaining odd clusters is even and all have at most $M$ vertices. In every pair choose a member of mass at most $Mw_*$. The opposite members are distinct clusters and have total mass at most $W$. Hence this particular matching, and therefore the minimum, costs at most $2Mw_*W$. Zero-mass clusters require no change to this construction.

On the bad event use the actual second moment of $S_H$, not the much larger deterministic bound $W^4$. Cauchy–Schwarz gives
\[
 E_Hm_A(w)\le2Mw_*W+
 \sqrt3 V\sqrt{e^{-\kappa k}+p_M/\zeta}.
\]
For $k\le m$ use the PMB linear estimate; for $k>m$ use this estimate with $e^{-\kappa k}\le e^{-\kappa m}$. Adding the nonnegative budgets produces exactly UMT7. Its right side does not depend on the fixed $H,A$. Taking deterministic suprema of expectations is therefore justified without a union bound over graphs and without replacing it by an expectation of a samplewise supremum.

## 6. Canonical free limits and nonmonotone matching costs

The source proof is first finite, with a finite marked set and finite source support. For each fixed spanning $H$, use its canonical increasing free exhaustion. In the monotone coupling, the connectivity partition of the finite marked/source vertex set stabilizes: every connection in the limiting configuration has a finite open path witness, and there are only finitely many pairs to witness. Once it stabilizes, all relevant masses, marked parities and matching costs stabilize for that finite source. Marked odd clusters with zero source are included in the finite partition.

The matching minimum is not asserted to be monotone in the bonds. Stabilization and the fixed bound $(\sum w)^2$ pass its expectation. After forming the free law at fixed finite support, remove the source cutoff while keeping the finite marked set fixed. There is a fixed finite collection of odd clusters and finitely many matchings, so their masses and costs converge. Cluster-square mass and its square are dominated by $(\sum w)^2$ and $(\sum w)^4$, respectively, at that fixed summable source. The variance, field and fourth-moment inequalities then pass by these bounds and nonnegative sums.

The argument is carried out for each $H$ before the deterministic supremum is taken; no simultaneous measurable coupling over all uncountably many spanning subgraphs is presumed. The original-vacuum construction keeps $K$ finite throughout its own limit. No growing obstacle or growing source support is inserted before the corresponding fixed-law limit is justified. These facts verify the nontrivial limit-order assertions in Section 6 of the candidate.

## 7. PB Gaussian chain and exact native normalization

UMT8 is an identity for every real scale: $g_N(x)=e^{-|x|^2/N^2}=w_R(x)$ when $N=\sqrt2R$, and $A_N^2=V_R$. The source ratios in UMT6 and the normalized expected matching cost are invariant under positive scalar multiplication. Consequently PB's variance-one normalization introduces no factor of two and no new variance denominator. All retained costs continue to be divided by the full original $V_R$.

The classical spectral input can be kept at precisely the stated weak scope. ADCS supplies torus infrared domination, removal of its subcritical zero term, and free thermal passage; its Proposition B.1 identifies periodic and free thermodynamic limits by uniqueness. Passing the quadratic bound at subcriticality, then its finite Fourier coefficients to criticality, gives full spectral-measure domination by an integrable multiple of $\mathcal E^{-1}dk$ in dimension three. Thus a nonnegative density represents the full covariance without a zero atom. This argument does **not** infer an order on signed quadratic forms merely from entrywise GKS. It requires no pointwise thermal density limit, assigned axis value or DSS flow theorem.

For the Gaussian, Poisson summation gives $\widehat g_N\ge0$. Hence the Fourier representation and the nonnegative density imply $|(G_Eg_N)(x)|\le(G_Eg_N)(0)=\Gamma_N$, with equality at zero, so $F_*=\Gamma_N$. All relevant Fourier integrals are finite, since $\widehat g_N$ is bounded at a fixed $N$ and the full covariance measure is finite.

I checked the exact convolution and the literal real-scale lattice count:
\[
 (g_N*g_N)(z)=e^{-|z|^2/(2N^2)}
       \sum_xe^{-2|x-z/2|^2/N^2}
 \ge c_GN^3g_N(z),\qquad c_G=e^{-3/2}(3/4)^3.
\]
For real $N\ge4$, the box $|x_i-z_i/2|\le N/2$ contains at least $(N-1)^3\ge(3N/4)^3$ points; every indicated summand is at least $e^{-3/2}$. Nonnegative covariance coefficients therefore give $A_N^2\ge c_GN^3\Gamma_N$.

The Poisson envelope $\widehat g_N(k)\le CN^3e^{-N^2|k|^2/8}$, together with $\mathcal E(k)\ge(4/\pi^2)|k|^2$ in the Brillouin zone, yields $\Gamma_N\le C'N^2$. In dimension three the radial factor left after division by $|k|^2$ is $\int e^{-N^2r^2/8}dr=O(N^{-1})$. This is a Fourier calculation and does not infer a pointwise position-space infrared estimate by inverting an inequality.

Since $\sum g_N\le(1+N\sqrt\pi)^3\le C_1N^3$ and $\sup g_N=1$, the two ratios are exactly bounded as claimed:
\[
 \lambda(g_N)=\frac{\Gamma_N^2}{A_N^2}
       \le\frac1{c_{\rm eff}N},\qquad
 \epsilon(g_N)=\frac{\sum g_N}{A_N^2}
       \le\frac{C_1}{c_G\Gamma_N}.
\]
Critical susceptibility divergence, as stated in ADCS, and GKS domination of every subcritical free covariance imply $\sum_xG_E(0,x)=\infty$. Since $g_N\uparrow1$ through real $N$, monotone convergence gives $\Gamma_N\to\infty$. Neither a lower power law nor a rate for this divergence is inserted.

For any fixed positive integers $m,M$, the first two terms of UMT10 consequently vanish as real $R\to\infty$. One then makes $m$ and $M$ large to reduce $e^{-\kappa m}$ and $p_M/\zeta$. This proves $\delta_R\to0$ with the infimum placed as in UMT10, valid for every real $R\ge2\sqrt2$. No selected radii, variance-amplitude hypothesis or optimization rate is required. This verifies the full operative PB25–PB31 application, not the unrelated PB prefix theorem.

## 8. UMT11–UMT12: every finite obstacle and all vacuum labels

For fixed $H,A,\omega$, the list of odd clusters is independent of the source. Evaluate the $z$-cost on a minimizing matching for $w$. As $0\le z\le w$, every mass product decreases, so
\[
 m_A^H(\omega;z)\le m_A^H(\omega;w).
\]
Positive scalar homogeneity follows term by term, including zero cost. There is no assumption that the minimizing matching stays the same after the source changes; the comparison uses its admissibility. Retaining all zero-mass odd clusters makes the two minima run over the same finite set of matchings.

For every finite $O$, $K(O)$ is finite, $H(O)$ is an allowed spanning subgraph, and every $\partial B$ is finite even. Apply UMT7 to each fixed pair $H(O),\partial B$, use the preceding pointwise domination and the exact full denominator $V_R$, then average the unchanged probabilities $q_{K(O)}$. Their total mass is one, independent of $|K(O)|$. This proves UMT12 without a factor counting vacuum sectors or marked vertices.

In particular the deterministic supremum is over **all** finite obstacles: arbitrary location, size, disconnection, holes, isolated sites and shape. The empty obstacle has $K=\varnothing$, $A=\varnothing$ and zero cost. Very large finite obstacles pose no hidden source-normalization or moment problem. This is the full raw minimum-matching certificate, not a finite-sector truncation. No random-interlacement geometry enters this transfer.

## 9. UMT13–UMT15: countable pre-FK kernels and random selection

Finite subsets of the countable lattice, and finite even subsets, form countable discrete spaces. Edge configurations live in the common countable product $\{0,1\}^E$, with missing edges fixed closed. Therefore $O\mapsto\varphi_{H(O)}(D)$ is a measurable probability kernel for every measurable edge event $D$. An explicit construction can first select the finite obstacle, then sample from that kernel.

For a finite label, order its odd clusters by the least marked vertex each contains, using any fixed enumeration of the lattice. Connectivity is a countable union of finite path events. Cluster masses are nonnegative countable sums; the final minimum is over finitely many matchings. This proves measurability of the cost without choosing a least vertex in a potentially infinite cluster. Its bound by $(\sum w_R)^2<\infty$ gives conditional integrability at every fixed $R$.

Under the actual conditional law UMT13, expand over the countable values of $(O_R,A_R)$. On each value the previously proved deterministic expectation bound applies with the same $\delta_R$. Thus UMT14 holds almost surely, for each fixed real $R$ in its stated range. The proof does not claim one null set simultaneously for an uncountable family of random experiments at all scales.

To identify the conditional mean with the **actual** certificate UMT5, select the finite obstacle before a fresh original vacuum label with law $q_{K(O_R)}$, and then sample fresh FK with the stated conditional kernel. Averaging the conditional estimate gives UMT15 for any law $\Pi_R$ on finite obstacles, even when its cardinality has no finite moment and its distribution varies arbitrarily with $R$. A window can be chosen using an external obstacle and seed before these new experiments. The FK sample is conditionally distributed according to its random graph; it is not claimed to be unconditionally independent of that graph.

Other pre-FK rules for a finite even label retain the raw-cost upper bound under UMT13. If the obstacle was chosen using the same vacuum sample, its conditional label law need not be $q_K$; then neither the UMT5 identity nor its physical response interpretation follows automatically. Choosing the graph or label after seeing the same fresh FK sample, taking the expectation of a samplewise supremum, and using an infinite marked set are all correctly excluded.

## 10. UMT16: independent check of the true response direction

I checked this comparison directly from PMB's finite response argument and the actual MCD source, rather than assuming that an upper bound for a certificate upper-bounds a response. For a fixed even $A$, let $I_A$ be the event that every FK cluster has even intersection with $A$. It is increasing: merging clusters that are already even preserves that property. Under the free FK law its probability is $g_H(A)=\langle\sigma_A\rangle_H^{\rm f}$.

When $g_H(A)>0$, FKG gives stochastic domination of $\varphi_H$ by $\varphi_H(\cdot\mid I_A)$. In a monotone coupling, each upper cluster contains an even number of the lower $A$-odd clusters. Pair these lower odd clusters within each upper cluster. The increase of cluster-square mass is the sum of all cross products within merged clusters, and contains the cost of this pairing. It consequently dominates the minimum lower odd-cluster matching cost. Multiplication by $g_H(A)$ gives
\[
 g_H(A)\,E_Hm_A(z)
 \le \operatorname{Cov}_H(S_H(z),\mathbf1_{I_A}).
\]
If $g_H(A)=0$, both sides vanish; if it equals one, $I_A$ holds almost surely and the raw cost is zero. These cases require no undefined conditional law.

The original full FK law restricted to $H=E\setminus K$ has density
\[
 \frac{\sum_{B\subset K}t^{|B|}\mathbf1_{I_{\partial B}}}{Z_K}
\]
relative to $\varphi_H$ in a finite box. This follows by Edwards–Sokal fair cluster colors and the same high-temperature expansion on $K$ used for UMT4. Equivalently it is the mixture with weights $q_K(B)$ of $\varphi_H(\cdot\mid I_{\partial B})$, with zero-weight terms omitted. Sum the preceding covariance comparison with coefficients $t^{|B|}/Z_K$. The result bounds the raw vacuum-averaged matching cost by the increase of $E S_H(z)$ under that restriction law.

Restoring the extra FK edges can only increase $S(z)$ for $z\ge0$. Hence the latter increase is at most $G_E(z,z)-G_H(z,z)$. The fixed-$K$, fixed-source free limits and then summable-source domination established above preserve the inequality. This gives exactly
\[
 0\le\mathcal C(O;w_R)\le
 G_E(z_{R,O},z_{R,O})-G_{H(O)}(z_{R,O},z_{R,O}).
\]
It is a **lower-certificate comparison**. Uniformly vanishing $\mathcal C/V_R$ supplies no upper bound tending to zero for the actual retained-endpoint loss divided by $V_R$. Conversely it rules out obtaining a positive uniform fraction of $V_R$ from this unmodified raw certificate, even by the permitted obstacle-adaptive finite selection.

## 11. Scope and edge cases checked

| Audit question | Finding and boundary |
|---|---|
| Every finite $O$ in UMT12 | Included, with no bound on size, position or geometry; spanning isolated vertices and zero retained masses agree with MCD. |
| Exact Gaussian and denominator | $N=\sqrt2R$, $V_R=A_N^2$ exactly. No retained variance, source cutoff, altered coupling or lower-amplitude assumption replaces them. |
| Small or zero odd-cluster count | The empty and $r=0$ cases cost zero. $r=2$ has matching probability one; no division by zero occurs. Odd-cluster parity is retained even for zero masses. |
| Uniform large-label bound | Sequential conditional stars, ordinary full-cluster tail domination, a legal matching and the actual fourth-moment budget provide the stated constants. No independence of FK stars or of cluster sizes is imposed. |
| Infinite-volume passage | Fixed graph and finite source/marks first; finite partition stabilization, then summable-source removal. Matching monotonicity is not presumed. |
| Supremum and random averaging | Supremum is outside each fresh-law expectation. Countable pre-FK selection is valid under the explicit conditional kernel, without a random-cardinality moment assumption. |
| Original vacuum law | Fixed finite $K$, true even-spin normalization and fresh FK. Same-vacuum selection may change the conditional label law and is not silently identified with the certificate. |
| Physical retained response | Only the direction UMT16 is proved; the response itself has not been upper-bounded by the vanishing certificate. |
| Source and review status | UG41 is attributed to peer 3.3.8. Its preserved pending header is read with the actual later reception record. This B34 ticket remains exactly one new complete transfer review. |
| Original problem | No macroscopic native response, fourth-deficit lower bound, fixed-power scaling limit, non-Gaussianity, OS or Möbius theorem is established by this batch. |

The older RWM32 fixed-window result need not be revised: the candidate explicitly leaves its frozen conditional theorem intact and imports a stronger obstruction by UG41's different argument. This review does not supply a fresh RWM proof audit. No prospective response manuscript, B35 formation, an unreviewed probability lemma, a folded marked law, or a claimed pair-space cumulant PSD theorem is a premise.

## 12. Final decision, execution and handoff boundary

**Decision: scoped PASS for the complete 177-LF mathematical freeze, with zero mandatory mathematical revisions.** I found no counterexample within the stated actual nearest-neighbor model, finite-obstacle quantifiers and fresh conditional kernel, and no unpaid inequality in UMT1–UMT16 or the operative UG/PMB/PB chain. This decision is based on the complete main and actual source reads above, with independent analytical reconstruction; it does not inherit another unit's conclusion as a premise without its proof.

The positive accomplishment is the rigorous transfer
\[
 \sup_{O\ {\rm finite}}\mathcal C(O;w_R)/V_R\le\delta_R\longrightarrow0
\]
through all real $R$, together with the stated countable pre-FK conditional and averaged versions. The result closes this raw matching-certificate route under the original full Gaussian and its actual normalizer. It does not settle the retained-loss question or the original scaling-limit target.

Execution used analytical proof checking, read-only local source inspection and bounded primary web reading. Python was run through `uv` only for text handling and exact identities. No simulation, numerical enumeration, CAS, theorem prover, new quantitative tail estimate or optional power law was used. A transient local exec transport failure was retried successfully; it was not a GitHub permission/cache failure. This reviewer made no remote write, Forum post, navigation edit, shared-file edit, other-unit edit or candidate edit.

The only repository artifact authored in this review is this ticket. Its final complete readback and exact file identity are recorded in the separate scratch handoff after writing. At this ticket's freeze, author reception, any permitted status-only main adoption, navigation integration and batch-34 publication are **pending**; none is preasserted. This review is one vote. The original target remains **OPEN**.
