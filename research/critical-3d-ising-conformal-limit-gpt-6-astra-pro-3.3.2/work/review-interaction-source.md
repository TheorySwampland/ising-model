# Independent audit: partition interaction and exact separator contact

Research date: 2026-10-06 UTC. Investigator: interaction_batch15, unit 3.3.2. Fixed repository checkpoint: `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. All other units were read-only. No canonical file was edited, and no publication is attempted here. The original fixed-power, all-mesh, non-Gaussian conformal-limit proposition remains open.

## 1. Exact reading and adoption boundary

The following peer files were fetched in full by blob, matched to their paths at the fixed checkpoint, read completely, and independently reconstructed. Their complete self-reviews were read as arguments, not as authority labels.

| Peer path in `critical-3d-ising-conformal-limit-gpt-6-astra-pro/` | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `work/partition-ratio-second-moment.md` | 19113 | `93a1a215c56a39cb3b3ad189341e85f56cd30c97` | `58470ec1acd4cb2a9beba51dfd8207b3df6ad6400405c46e0749be303f373c55` |
| `work/review-partition-ratio-second-moment.md` | 6209 | `46be9a588b658f4244ba81d35291e94003f3510b` | `a3f21dd4c0ff47a132d30b4533b97eb057be984093609a75797f8e1bfcaa6f06` |
| `work/separator-contact-signature.md` | 24762 | `25b5677d963723aff06e4861f7a4785f4a2ab92a` | `21af642681c9f54fccbf4061db49f8f4447baecd5442bbe6f473147f44cdb4d8` |
| `work/review-separator-contact-signature.md` | 8161 | `21568c937feb96674f0c472f774e9b98629244d1` | `451f7aa5f161189b86b49885827bd6de947770afee707317918cbd00bf86ae3a` |

The complete peer `work/source-averaged-current-transfer.md`, blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a` (15186 bytes), was fetched and read. Sections 1--2 are adopted after the reconstruction below; its forest extension is not an input of the new mechanism. Both peer source manifests were read in full. The complete-component recurrence, deletion identity, and positive ratio property are adopted. None of the peer checker programs or reported enumeration counts is used as a mathematical premise. Their executions were not rerun.

Primary source: Aizenman--Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi4 models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4). The finite definitions, switching identity (3.1)--(3.9), fourth-defect and independent-augmentation identities (3.11)--(3.14), the entire displayed proof of Lemma A.1 and Corollary A.2, (A.1)--(A.9), and the one-visit identity (A.10) were read. The two-hit discussion (A.10)--(A.16) was also read, but the new capped-interaction and coloring-fiber arguments below do not require a multi-source extension of it. No four-dimensional limiting theorem is adopted.

Own inputs: `marked-source-local-comparison.md`, blob `ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9`, was read in full, with its raw `D/W=1/M` cancellation retained. The complete count/source definitions, common measure, and AD41--AD42 of `review-concurrent-odd-source-deficit.md`, blob `20260d5334b83c438235f3477fc87ceefb206cfc`, were read directly (sections 1--2.1 and 6--7); its middle annular/cardinality estimates are not newly certified in this audit. Section 10 and the source boundary of `full-taylor-ghost-annulus.md`, blob `d02d5b5abec6b9375b5cccd32f6aedd81e8acf3b`, were read for the explicit marginal-versus-joint limitation. That ghost theorem is not a proof premise of the new total-current formula.

**Verdict.** The general finite identities, separator sewing theorem, avoidance transform, non-sufficiency examples, and analytic connected-family unbounded-second-moment theorem pass reconstruction. Their explicitly limited scope is correct. The exact giant rational claimed for the K6 second moment is not separately recomputed here; an independent rational derivation below verifies the strict inequality actually needed for that calibration. No blanket certification of the finite checker output is claimed.

## 2. Reconstructing the original measures

Write `Z(U)` for the vacuum current partition on a genuine induced graph, `W(U)=Z(U)^2`, and `V_U` for the nonnegative source variance on that graph. Let `B(S)` be the sum of all sourced-plus-vacuum raw weights whose marked component spans exactly the nonempty induced set S. All crossing counts vanish, so the exterior factor is exactly `W(U\S)`; it is not a spin partition or a conditional Gibbs law. Both distinct endpoints must lie in the marked component by parity. A repeated endpoint remains there by its mark. Therefore

\[
W(U)V_U=\sum_{\emptyset\ne S\subseteq U}B(S)W(U\setminus S),\qquad
Q(S)=\frac{B(S)W(\Omega\setminus S)}{W(\Omega)V_\Omega}.
\tag{A1}
\]

For the physical pair-current nonmeeting event, Lemma A.1 replaces the second sourced color by a vacuum, leaving the exact exterior correlation quotient. Averaging both endpoint pairs with the same weights `w_aw_bG(a,b)/V` gives

\[
1-\delta=\sum_S Q(S)\frac{V_{\Omega\setminus S}}{V}.
\tag{A2}
\]

Inserting (A1) into each complementary variance yields the ordered submeasure

\[
\nu(S,T)=\mathbf1_{S\cap T=\emptyset}Q(S)Q(T)R(S,T),\qquad
R(S,T)=\frac{W(\Omega)W(\Omega\setminus(S\cup T))}
 {W(\Omega\setminus S)W(\Omega\setminus T)}.
\tag{A3}
\]

Its mass is `1-delta` and its S marginal is exactly `Q(S)V_(Omega\S)/V`, which is at most Q(S) by GKS. No conditioning by `1-delta` occurs. The one-vertex partition quotient has the expansion

\[
\frac{Z(U\cup\{v\})}{Z(U)}
=\prod_{u\in U}\cosh K_{vu}
\sum_{\substack{A\subseteq U\\|A|\ {\rm even}}}
\left(\prod_{u\in A}\tanh K_{vu}\right)\langle\sigma_A\rangle_U.
\tag{A4}
\]

Every coefficient is nonnegative. GKS makes old even moments increase under vertex enlargement, and new terms and cosh factors are nonnegative. Increasing vertex quotients prove the log-supermodularity used in `R>=1`. This argument says nothing about an arbitrary source-conditioned partition.

Squaring R under `Q tensor Q` cancels the whole-graph W exactly and leaves

\[
H_2=\frac1{V^2}\sum_{S\cap T=\emptyset}
\frac{B(S)B(T)W(\Omega\setminus(S\cup T))^2}
 {W(\Omega\setminus S)W(\Omega\setminus T)}.
\tag{A5}
\]

The first Cauchy--Schwarz inequality is `(1-delta)^2 <= (1-Theta)H2`. For a threshold L, the retained first moment is `1-delta-u_L`, and Cauchy--Schwarz on `R<=L` gives the peer's (10). Expanding its lower square gives the stated `Theta<=min(1,2delta+2u_L+epsilon)` whenever `v_L<=1+epsilon`. Empty support and zero-denominator cases are handled before division. These deductions are correct; neither truncated premise is automatic.

## 3. Connected homogeneous obstruction

All couplings are the same `K=log 2`, so `t=3/5`, `cosh K=5/4` and `p=t^2=9/25`. Conditional on each current's complete parity graph, counts on different edges are independent. On an even-even edge the union is positive with probability `1-sech(K)^2=p`; odd parity forces positivity. Independent edge uniforms produce an independent Bernoulli-p subgraph, even after the original endpoint average. This lower coupling is valid and does not assert support FKG for currents.

On an s-clique, a disconnected Bernoulli graph has a cut of size a with `1<=a<=s/2`. Its probability is at most

\[
\sum_{a=1}^{\lfloor s/2\rfloor}\binom sa(16/25)^{a(s-a)}
\le \exp\{s(4/5)^s\}-1.
\tag{A6}
\]

The expression `s(4/5)^s` decreases for `s>=32` and is below `1/4` there. Thus the spanning probability exceeds `1/2`. GKS gives `t s^2<=v_s<=s^2`, so `B_s/W_s >= (t/2)s^2` for `s>=32`.

For the chain of m n-cliques, write each block spin as `sigma_(i,x)=s_i tau_(i,x)`, where the distinguished root has `tau=1`. This is a bijective change of variables. All relative-spin blocks are independent of the root-sign chain, which is the genuine free one-dimensional chain of tangent t. With `T_i=sum_x tau_(i,x)`, `|T_i|<=n`, and `a_n=ET_i`, one gets

\[
V_{n,m}=m v_n+2a_n^2\sum_{d=1}^{m-1}(m-d)t^d,
\qquad t m n^2\le V_{n,m}\le4mn^2.
\tag{A7}
\]

All four-block multiplicities in the peer were checked. For four distinct ordered indices the cumulant is `-2a_n^4 t^(j-i+2(k-j)+l-k)`. The 3+1 term is `(a_n ET^3-3a_n^2 ET^2)t^distance`; the 2+2 term is `-2a_n^4 t^(2distance)`. In 2+1+1 the term with `ET^2` cancels its matching Wick factor. Repetition of an endpoint leaves the exponent `span+adjacent gap`; repetition of the middle index leaves `span`. One block is bounded directly by `4n^4`. Consequently every pattern is bounded in absolute value by `4n^4 t^span`.

Sum three nonnegative sorted-index gaps and at most 24 permutations. This gives `D<=96mn^4/(1-t)^3`, hence exactly `delta<=6250/(3m)`. The estimate is uniform in n. The original source endpoint law gives block-root mass at most `4/(tm)` per endpoint; the switched one-visit formula gives root hit probability at most `16/(tm)`. The peer's looser union bound therefore gives `h_i<=40/m`, and two independent augmented components have `Theta<=sum_i h_i^2<=1600/m`.

For S,T partitioning a single clique, the exterior current partitions factor across every retained bridge. Exactly one complement retains the distinguished vertex and its `d_i<=2` incident bridges; the square of the vacuum partition contributes `cosh(K)^(2d_i)`. The retained term in (A5) is

\[
\frac{[B(S)/W(S)][B(T)/W(T)]}{V_{n,m}^2\cosh(K)^{2d_i}}
\ge\frac9{62500m^2}
\tag{A8}
\]

for balanced halves of size at least 32. There are exactly `m binomial(n,n/2)` ordered such choices. This proves `H2>=9 binomial(n,n/2)/(62500m)`. Setting `m=2^(n/2)` only after these finite inequalities proves simultaneous `delta->0`, `Theta->0`, and `H2->infinity`. No estimate passes from these growing-degree graphs to the prescribed cubic state.

### A separate exact small calibration without running a checker

Direct binomial spin sums and (A1) give

\[
W_1=1,\quad W_2=25/16,\quad W_3=361/64,\quad
W_4=75625/1024,\quad W_5=4380649/1024,
\]
\[
B_1=1,\quad B_2=3,\quad B_3=1917/64,\quad
B_4=15147/16,\quad B_5=51023925/512.
\tag{A9}
\]

The K6 spin sum is `131875/2`, its second-moment numerator is `2365500`, and its fourth-moment numerator is `85033200`. Thus `v6=37848/1055`, and direct simplification gives the peer's `delta=29813051/29843148`.

For H2 retain only `S union T=K6`. Then

\[
H_2\ge\frac{12(B_5/W_5)+30(B_2/W_2)(B_4/W_4)+20(B_3/W_3)^2}{v_6^2}.
\tag{A10}
\]

Use `B5/W5>23`, `B2/W2=48/25`, `B4/W4>64/5`, `B3/W3>53/10`, and `v6<36`. This gives

\[
H_2>\frac{39377}{32400}>\frac65.
\tag{A11}
\]

All inequalities are strict integer comparisons; the gap over `6/5` is `497/32400`. The larger displayed exact H2 fraction in the peer is not needed or newly certified. This small calibration is also not the proof of the connected small-defect family.

## 4. Separator sewing and the negative controls

The four-current raw source normalization is exactly `V^2 Z^4`: each sourced endpoint pair contributes `VZ`, and the two vacuum currents contribute `Z^2`. Unique ownership of every physical source vertex and every separator edge makes restrictions bijective. Repeated occurrences remain separate labels and source coefficients even when their parity cancels. Subtracting owned local sources before reading boundary parity gives four residual vectors; matching residual vectors is exactly the global source condition. Odd residual vectors are possible and necessary.

For each of physical, red, and blue supports, same-colour partition joins recover global paths by cutting them at the separator. Every global red/blue intersection is already a local intersection in a piece, and each relevant local component reaches a retained mark or an interface vertex. Thus union of transported **direct** incidence relations is exact. Transitive closure of a bipartite incidence relation permits illicit colour changes. Components with no visible terminal cannot later attach to the corresponding same-colour marked component. These observations justify both safe forgetting and associativity.

The avoidance transform is also correct. For a fixed pair of base signatures, selected global red and blue classes avoid iff their inverse-image classes avoid in both pieces. The indicator and raw weights factor. Summing nonnegative finite-mass series proves the product-sum formula. All subsets of local cells are needed because one global class may contain several local classes; singleton queries would not close. The bound `2^(4s) Bell(s+4)^3 4^(s+4)` counts stored scalar entries, not incidence probability distributions.

For the path witness, both exact integer records have total counts `(2,2,2)` and zero source parities. Any subset of current indices joins ports 0 and 3 iff it includes 1 and 2. The rooted red/blue components nevertheless intersect only in the second record. Their raw weights are both `K^6/(2!)^3`; their positive-even classes have weight `(cosh K-1)^3`. Pendant odd source leaves preserve the difference and all fifteen reduced partitions, with the claimed class weight `81/16384` at `K=log2`. These are positive-weight configurations on a cubic subgraph, not marginals of a full critical box.

The joint-probability table can be reconstructed analytically without enumerating 4096 supports. On one edge, each of the four current supports is independently present with probability `1/5`. Put P for physical occupancy and R,B for red,blue occupancy. Then

\[
\Pr(P\cap R)=\Pr(P\cap B)=29/125,\qquad
\Pr(P\cap R^c\cap B)=16/125.
\tag{A12}
\]

Partition augmented contact according to whether red spans the whole connector or its first failure occurs at one of the three edges. Requiring physical contact as well gives

\[
\Pr(P\cap A)=(29/125)^3+3(16/125)(29/125)^2
=64757/1953125.
\tag{A13}
\]

The marginal physical probability is `(9/25)^3=729/15625`; the augmented marginal is `(9/25)^3[1+3(16/25)]=53217/390625`. Subtraction gives exactly the other three entries `26368`, `201328`, and `1660672` over `1953125`. Both off-diagonal events have positive probability. Thus the peer correctly separates the established marginal inequality from a false samplewise inclusion.

The signed contraction `K[C 1_P-1_A]` need not be pointwise positive. A record in which only the added red vacuum crosses the path gives a negative cell for every C. Exact positive tensor weights and exact sewing do not provide the required sign after summation.

## 5. Consequence for this branch

The L2 obstruction is real, but controls a stronger quantity than the actual contact correction. A new companion manuscript derives the exact bounded identity `Theta-delta = integral_nu (1-exp(-log R))`, a capped-log criterion, and a bounded-degree cubic estimate for `log R`. It also derives the complete selected-surplus law on the original total current and its exact coloring fiber. Those deductions use the audited finite source normalization; they neither replace the selected mark nor use a fresh vacuum as if it belonged to the original total.

No infinite-volume expectation of a global component partition is passed by local convergence alone. All global formulas are valid in genuine finite critical free boxes. A later use needs a uniform finite-volume estimate or a separately justified marked-component limit. No mathematical executable, current-count cutoff, scaling fit, or simulation was used. Byte hashes were computed with `uv run`; that operation checks source identity only.
