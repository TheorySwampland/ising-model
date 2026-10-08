# Complete independent review of the actual cubic allocation obstruction

Reviewer: transport_review. Ising 3.3.3, 2026-10-08 UTC. This is a complete nonauthor mathematical review of the frozen AC v1 manuscript. I did not contribute to its derivation before the freeze. new_unit_intake is the manuscript author, and root supplied the adopted AC19–AC20 partition and rarity argument on the author side; neither is counted as this manuscript's independent reviewer. Earlier authorship or reviews of other manuscripts do not change those roles.

**Verdict: PASS, with no mandatory correction.** AC1–AC22, the complete feasible-source contraction, the actual-covariance capacity bounds, and the fixed-source critical passage are correct at the stated scope. The result rules out a uniform recordwise capacity comparison in the actual model, including after all feasible original marks on each constructed record are summed. The obstructing records are exponentially rare. The result neither disproves the annealed capacity comparison nor proves a positive critical amplitude, non-Gaussian scaling limit or conformal scaling limit.

## 1. Exact objects, source scope and execution

The review binds these raw frozen author objects. The directory is original-allocation-capacity under the shared workspace.

| Object | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| actual-cubic-allocation-capacity-obstruction.md | 19580 / 276 / 0 | 4e12f23a0010e3ffe6c3327056ef3cd6077a69692e34fa822266e10116ee6565 | d676c94bd05af5374445d387c68aef7bf2837b46 |
| check_cubic_allocation_capacity.py | 7470 / 148 / 0 | ea14889e0a28b05d11e623fa6d9957622d32e5b8a862f0ec6d2268c58ea67e26 | 3fc9e6b549f050c9d1f32de89bf7035f458c2e24 |
| cubic-allocation-capacity-report.json | 6614 / 114 / 0 | c5c35a32fd6c51c57b714f1f27080491d0aef6cbb223fd0e4e7893801b9f1a5e | 1e67c206ab8cf5224df43d47f2bcb6e08f797067 |
| source-manifest.json | 15823 / 368 / 0 | 148d9ef2e1d28c9284c4d26b595087c2641fffd110c605b08fa148a6e83c719e | d3c448646e65701462b96d17a051bbdf896b891c |
| freeze.json | 8787 / 269 / 0 | 0661b5ebbb281e7a82553503f3ae6386a3b333e45e67b9213ca2065529feab09 | f258b0f0f339740668edd4d7b92817ae29831678 |

I read the complete proof, all AC1–AC22 displays and surrounding text, the complete checker and report, and the entire source manifest and freeze. All 25 objects bound by the author freeze and all 18 manifest source identities were independently recomputed and matched. Exact copies of those 25 objects and the freeze itself are preserved in author-packet. Identity-verified preservation of a source does not mean I newly read its full mathematical contents.

After static inspection I executed one independent replay of the frozen checker, copied unchanged into this review's replay directory. The replay exited successfully with PASS. Its entire 6614-byte JSON report is byte-for-byte equal to the frozen author report. No frozen author object was overwritten. This is one independent execution of existing exact finite fixtures, not a newly written mathematical checker, an extra author run, or proof of the infinite-volume or all-real-scale assertions.

The analytic review below is the basis for the general result. I did not conduct an additional scan, simulate critical currents, numerically estimate beta_c, or execute ancestor checkers. The author's reported two previous executions are recorded as author history; this review directly observed only its own one replay.

The actual source-reading scope is recorded in cubic-allocation-capacity-review-evidence.json. In particular:

| Source | Reviewer reading and use |
|---|---|
| FE, blob ad7106aa37f4f4c93936551281544bfd02c55d45 | Full 215-LF main text freshly read; fixed-source local integer-count and complete-record passage |
| CI, blob 9221cece5018a28e9baff77197da7824d6d7b967 | Lines 245–374 freshly read, including all CI18–CI20, the trial and allocation boundaries, and fixed-scale scope |
| RC, blob f69e616b5f9132d285a33df8bd3cc67958c647dd | Lines 1–115 freshly read; RC5 explicitly separates all-real Gaussian comparisons from later SQ assertions |
| IB, blob fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b | Lines 1–72 freshly read; entire 239-LF source was also read in the immediately preceding FA review |
| PT, blob 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | Full 241-LF read retained from the immediately preceding FA review; only its existing upper budget is used here |
| NB, blob f0797b11651fb04ea370486565a62f087bd3ea19 | Lines 75–150 freshly read; original law and mass/energy Cauchy argument |
| PC v2, blob 9a643e31e96cb9f5e1ea64836bf22223a6c0f35b | Earlier full reading during PF review retained; tree-specific positive-capacity/nonlinear-prediction equality is a boundary, not an AC input |
| Unit 2 four-current-switch main and review | Both read in full, 124 and 55 LF; blobs 2481c267ac3820755968a3e304c482826babfa70 and 330e780eae420155b1e47b54c87c0200f1c81495 |
| P25 ns-terminal-information-obstruction | Exactly raw LF 265–342, including all BI27–BI30 and explicit limits; blob de338be1aa1d19192a825378e0b218f2b631e655 |
| SMC main and review | Main LF 1–119 and 296–315, plus explicitly partial search snippets; review LF 1–45; blobs a2945c8e5a903866bf181d972cb46f701180bded and f4ec2913711c6f8daeaad5f2257a95533a3a9140 |

The other six Unit 2 source bodies listed by the author were preserved and identity-checked but not newly read in this AC review. Their full-read claims remain the author's claims. The generic author assembly and metadata-helper scripts were identity-checked; only the mathematical checker is represented as a full static code read and execution. No new whole-primary-paper audit, remote source fetch, broad priority search, or independent review of all these ancestors is claimed.

## 2. Actual model and deterministic capacities, AC1–AC7

The source law is unchanged: at each real R, w is the full summable Gaussian on the actual infinite critical cubic state. The ordered physical marks have mass w_a w_b G_ab/V. The first current has source parity a triangle b and the second is an independent vacuum current. Cancellation of the parity source when a=b does not remove the marked root. T is the positive-support component in the first integer current, while C is its positive-support component after augmentation.

The capacity is the positive Rayleigh capacity for the actual full G and F. It is evaluated using the original spin covariance after the current set is fixed. No conditioning of the spin model on the rare current support occurs. In particular, the Hamiltonian support introduced later does not replace the cubic covariance by the covariance of a path.

For every nonzero nonnegative charge b, its denominator is positive because G_ii=1 and G_ij>=0. Covariance Cauchy–Schwarz gives Cap<=1 using the full original X_w. For a finite A,
\[
 (b\cdot F)^2\le\left(\sum_{i\in A}b_i^2\right)
                    \left(\sum_{i\in A}F_i^2\right),
 \qquad b^{\mathsf T}Gb\ge\sum_i b_i^2.
\]
This proves AC6. Nonnegativity of b is essential to this particular denominator comparison and is included in AC3. No equality with the generally larger full conditional-spin prediction is asserted.

The adopted all-real Gaussian bounds in RC5 are precisely lambda w<=F<=lambda and V comparable to lambda R^3. The infrared bound gives
\[
 \lambda\le C\sum_{z\in\mathbb Z^3}
       \frac{\exp(-|z|_2^2/(2R^2))}{1+|z|_\infty}
 \le C'R^2
\]
by cubic shell counting. Consequently lambda^2/V<=C/R for all R>=1. No SQ lower bound for lambda is used in AC5, and no choice of a subsequence or hypothetical critical exponent enters.

For K_R with r=floor R, only the trial charge b=w 1_{K_R} is restricted. Its variance V_b is at most V by nonnegative correlations, and
\[
 H_b=b\cdot F\ge\lambda\sum_{K_R}w_i^2,
 \qquad V\le\lambda\sum_iw_i.
\]
Thus its Rayleigh quotient is at least H_b^2/V^2 and then at least the square of the Gaussian mass ratio displayed in AC7. Since r>=R/2 for R>=1, the cube has a constant times R^3 vertices, each w_i^2>=e^{-3}; the full Gaussian sum is at most C R^3. This gives a strictly positive scale-independent c_0. It is not a claim that the source itself was localized, or that a free cube covariance equals the full covariance.

## 3. What the records condition on

The alternating two-dimensional snake, reversed as a whole on successive z layers, is a nearest-neighbor Hamiltonian path through the cube. The two layer endpoints that must be joined have identical xy coordinates, so the joining edge is a physical cubic edge. Extra cubic bonds remain part of the model. Their specified total counts are zero, so both nonnegative color counts on them must vanish.

Both records specify all interior total counts and every crossing total count. The prescribed path has positive total support visiting each vertex of K_R; crossing totals are zero. Therefore the marked union component is exactly K_R. Identifying this component requires no condition at infinity and no unstated nonlocal escape event.

For the all-two record, the total parity boundary is empty. Because the second current is vacuum, the first current's boundary is empty too. Every feasible physical pair is consequently a=b with a in K_R. A repeated mark outside K_R cannot have K_R as its marked component.

For the record with first count one, the total boundary is exactly {v_0,v_1}. The only feasible ordered source pairs are the two orientations of those vertices. There are no omitted repeated roots or outside pairs on that same fiber. Both endpoint orientations give the same T because the forced positive first edge connects them.

These are genuine positive-mass atoms of the countable complete-component total record, with physical marks subsequently summed as specified. They do not identify different source multisets or suppress their contribution to the original unconditioned law.

## 4. Conditional allocations and complete source contraction, AC8–AC11

In a finite free outer graph, multiplying the original mark probability by the two normalized current probabilities gives the raw weight
\[
 \frac{w_aw_bG_H(a,b)}{V_H}
 \frac{\mathsf w_H(n_1)}{Z_{ab,H}}
 \frac{\mathsf w_H(n_2)}{Z_H}
 =\frac{w_aw_b}{V_HZ_H^2}
       \mathsf w_H(n_1)\mathsf w_H(n_2).
\]
This includes repeated marks, where G_H(a,a)=1 and Z_{aa,H}=Z_H. The cancellation removes G_ab completely; retaining another factor G_ab after this step would be erroneous, but AC does not do so.

Given total N, the internal factorial weights factor as
\[
 \prod_e\frac{J^{N_e}}{N_e!}
 \prod_e {N_e\choose k_e}.
\]
Zero crossing counts exhaust both source marks inside the component, so both exterior restrictions are vacua on H minus K. Their summed partition factor is independent of the allocation and root choice allowed on this fiber. This proves the CI18 law used in AC8; it does not assert independent colors for a general cyclic total support.

On the special path support, every cut determines its edge parity. In the repeated-source case it is even on each edge, so k_e is 0 or 2. Both binomial weights equal one. Independence here follows from the Cartesian set of these parity-feasible choices and their factorized weights, not from a false general allocation-independence assertion.

For a root at v_j, T consists of that vertex and consecutive retained edges to its left and right. Each edge is retained with probability one half. Summing the two finite geometric series gives
\[
 E(|T|\mid\mathcal E_R^0,a=v_j)
 =3-2^{-j}-2^{-(m-1-j)}<3.
\]
All repeated-root interior and exterior factors are the same. Their only remaining original source factor is w_{v_j}^2, which proves AC10 after summing all m feasible roots. The uniform bound survives this mixture. The separately mentioned endpoint value 2(1-2^{-m}) agrees with the j=0 expression.

In the adjacent record, parity forces first-color count one on the first edge. Every later count is again 0 or 2 with equal independent weights. The component has its two initial vertices and a single truncated geometric continuation, giving 3-2^{-(m-2)}. The two orientations have the same product w_{v_0}w_{v_1}; no orientation factor remains in the conditional mean, but a factor two correctly appears in the unconditional record probability.

Every statement through AC11 therefore uses the full feasible original-source contraction on the displayed fiber. It is stronger in source-contraction scope than fixing a convenient repeated root, while it remains a conditional record theorem.

## 5. Conditional capacity and tail consequences, AC12–AC15

AC6 and the mean-size bounds give E(Cap(T) given either record)<=3 tau_R<=C/R. At the same record, C is deterministically K_R and has capacity at least c_0 by AC7. Once positive record probabilities are established, this defeats any proposed fixed positive recordwise comparison constant at all sufficiently large scales: for large enough R, the upper bound C/R is less than c c_0 on an event of positive original probability.

The same conclusion holds when the marks are also revealed, because the repeated-root bound is uniform in j and both adjacent orientations give the same set law. This does not assert that a prescribed positive fraction of all records is bad.

For the repeated record, independent untruncated geometric extensions L,U with P(L>=d)=2^{-d} dominate the two actual extensions. Their convolution gives, for every integer k>=1,
\[
 P(1+L+U\ge k)=\sum_{n\ge k-1}(n+1)2^{-n-2}
              =\frac{k+1}{2^k}.
\]
Mixing the repeated root does not change this uniform upper bound. For the adjacent record, a single extension after the initial pair gives probability one for k<=2 and 2^{-(k-2)} for k>=2. Truncation can only reduce either tail.

Since capacity is at most tau_R times size, Cap(T)>=eta implies |T|>=ceil(eta/tau_R). Absorbing the linear prefactor in the geometric tail and using tau_R<=C_0/R yields AC15 with constants independent of R and eta. Bounds exceeding one and thresholds beyond m are harmless as stated. The repeated marks coincide and the adjacent marks are one bond apart; no macroscopic source separation is implied.

## 6. Exact atom probabilities, AC16–AC20

The partition Z_H is the integer-current vacuum partition, equivalently the normalized spin partition with isolated spins contributing one. Its ratio
\[
 p_H(K)=Z_{H\setminus K}/Z_H
\]
is exactly the probability that one vacuum current has zero counts on all edges touching K. All internal and crossing hyperbolic factors are included; it is not a parity-only ratio.

On a doubled path edge, the two admissible allocations each have raw product weight J^2/2, and sum to J^2. In the adjacent record the forced first edge contributes J; the other m-2 edges each contribute J^2. Summing exterior vacua gives Z_{H\setminus K}^2. With the normalization cancellation from section 4, this yields precisely
\[
 P_H(\mathcal E_R^0)
  =\frac{\sum_{i\in K}w_i^2}{V_H}
       J^{2(m-1)}p_H(K)^2,
 \qquad
 P_H(\mathcal E_R^1)
  =\frac{2w_{v_0}w_{v_1}}{V_H}
       J^{2m-3}p_H(K)^2.
\]
There is no missing factorial, surviving G_ab, or extra source normalizer.

For a side-s cube, the internal edge count is 3(s-1)s^2 and the crossing count is 6s^2. Thus the number of full-lattice touching edges is D_R=3s^3+3s^2<=6m. If the outer graph does not yet contain all neighboring vertices, its touching count can only be smaller. Integrating spins in K in the normalized spin representation gives
\[
 Z_H/Z_{H\setminus K}\le e^{JD_R}.
\]
The normalization removes a potential spurious factor 2^{|K|}. Hence p_H>=e^{-JD_R}>0 uniformly over outer boxes at fixed R.

Conversely, allowing no crossing counts and summing separate interior/exterior vacua gives Z_H>=Z_{H\setminus K}Z_K. Keeping even counts only on the Hamiltonian path inside K gives Z_K>=cosh(J)^{m-1}. Both are lower bounds on Z_H and therefore upper bounds on p_H, exactly as required for AC19.

The inequality cosh J-J>=1+J^2/2-J>0 proves q_J=J/cosh J<1 for every fixed J>0. No numerical beta_c input is needed. Substitution into the two atom formulas gives AC20. For the repeated case, sum_K w_i^2<=V_H. For the adjacent case, 2w_{v_0}w_{v_1}<=w_{v_0}^2+w_{v_1}^2<=V_H, so its remaining prefactor is at most 1/J. Since m is comparable to R^3, both atoms have an upper bound C_J exp(-c_J R^3).

The lower bound from AC18 establishes strict positivity at each fixed R; it is not a scale-independent lower probability. The constants and directions in the positivity and rarity arguments are compatible.

## 7. Passage to the original critical law

At fixed R, K and each allowed physical marked pair are finite. Specifying their internal and touching current counts is a finite cylinder. FE15–FE16 supply local full-count convergence for fixed finite sources; the case of a vacuum source is included. In particular the zero-count probability p_H(K) converges to a positive limit p(K), retaining the finite-set lower bound e^{-JD_R}. No infinite partition function is introduced.

The cylinder itself forces the complete union component to be K, so no probability of an unexamined escape event must be controlled to pass these atoms. For the original source mixture, finite endpoint cutoffs are passed first under those fixed-source laws; then the full summable Gaussian mixture is restored. Correlations are between zero and one, and V_H tends to the strictly positive V. The omitted ordered pair mass is bounded by a constant times the deterministic Gaussian tail at this fixed R. This also justifies the diagonal notation using w restricted to H in the finite formulas.

The proof does not exchange R tending to infinity with outer exhaustion or claim a useful uniform-in-R exhaustion threshold. The internal allocation and feasible-source sums are finite for each R, so their conditional laws pass after division by the strictly positive limiting atom probability. The capacity can then be evaluated directly with the fixed infinite-state G,F using AC6–AC7; no path covariance or unproved continuity of an infinite-dimensional optimizer is required.

Only the original pair of currents is involved. The cited fixed-source theorem's limitations for three or four independent currents are not bypassed. The proof of positive probability would already follow from its local-cylinder part; the stronger complete-record theorem is compatible with, but not a substitute for, the explicit cylinder identification.

P25's BI29–BI30 is correctly credited for the finite touching-edge integer-partition/free-hole method. P25 uses a changed four-source experiment and a six-query containment question. Its positive critical cylinder does not itself prove the present original two-current capacity assertion; AC supplies the needed original mixture, full capacity and source contraction.

## 8. Annealed boundary, inverse-visit trial and prior allocation credit

Capacity lies in [0,1]. Therefore the contribution of either special atom to an unconditional expected capacity is at most its exponentially small original probability. The conditional failure in AC12 cannot be promoted to a counterexample to AC21. The manuscript correctly leaves both a proof and a disproof of the annealed comparison open.

For the AC22 trial, after fixing a complete record, pi_i>0 on K. In the marks-revealed allocation law, k=N is feasible and has positive weight, providing a direct reason for this positivity. A deterministic probability charge nu on K yields the random nonnegative charge mu_i=nu_i 1_{i in T}/pi_i. Its conditional mean mass is one, and expansion gives exactly
\[
 E\,\mathcal E(\mu)=
 \sum_{i,j\in K}\nu_i\nu_j K_R^F(i,j)
             \frac{\pi_{ij}}{\pi_i\pi_j}.
\]
The actual kernel is K_R^F(i,j)=VG_ij/(F_iF_j), with F_i>0 for the Gaussian source. The change of variables b_i=mu_i/F_i identifies mass squared over this energy with the positive Rayleigh trial quotient. Conditional Cauchy–Schwarz, treating the zero-mass/zero-energy case as zero, gives the reciprocal mean-energy lower bound on mean capacity when that energy is finite. This is the inherited NB/CI principle, not a new estimated budget.

On the old doubled path with a fixed endpoint root, pi_i=2^{-i} and pi_ij=2^{-max(i,j)}, so the ratio in AC22 is 2^{min(i,j)}. Thus a uniform allocation-only comparison of the two energies does not follow. This observation retains its fixed-root/fixed-record scope; it is not substituted for the complete source mixture proved separately in AC9–AC12.

Unit 2's fully read four-current paper and its review already prove fixed-total failure after complete feasible source contraction for their augmented-versus-native meeting mass, with ratio (L+3)/3. Their boundary-sector refinement also requires compensation between source multisets for that distinct observable. The source note explicitly discloses the earlier reviewer's participation in the obstruction search. This review does not recast that historical audit as a new independent review, and AC does not claim its fixed-fiber philosophy is new.

The actual increment is the original two-current, full-cubic-G/F capacity construction, its complete repeated/distinct source contraction, and the explicit conditional capacity loss paired with its original probability. It remains a bounded repository attribution claim. The other listed Unit 2 sources were not newly reaudited here and supply no hidden theorem to the analytic proof above.

The SMC statement read for the scope check gives a positive-probability native mass/capacity event on the unchanged SQ list, but its capacity threshold can vanish. Its observation region is a fixed enlarged B_{LR}, with source w_R retained. It neither pays AC21 nor permits replacing CI's B_R statistic or the source by w_{LR}. Likewise, PT's mean positive-component capacity upper budget and inherited two-visit upper bounds do not provide the missing lower comparison.

## 9. Static checker review and independent replay

The checker computes exact spin correlations on the complete 2 by 2 by 2 cube with all 12 positive interactions present. It sums all 256 spin configurations for each rational value of exp J. The two source profiles are restrictions of Gaussians with w_i=z^{|i|^2}. The fixture is finite and has its own restricted source; it is not misrepresented as the infinite critical Gaussian experiment.

Its positive-capacity routine enumerates all nonempty faces of each tested vertex set. A strictly positive solution of G_face x=F_face gives a feasible positive stationary direction. The maximum over these candidates is correct: a global constrained optimum has some positive support face, where this stationarity equation applies up to scale; candidates on nonoptimal faces cannot overestimate the supremum because each is itself a feasible charge. Boundary optima with zero coordinates are covered on their smaller support. Strict positive definiteness follows from full finite spin support, so the exact linear solves are legitimate.

The total-count allocations are exhaustively enumerated and filtered by parity. They are not a current-series truncation. The raw factorial product and binomial product are both computed. On these records the legal binomial weights are one and each raw allocation sum is one after factoring the appropriate power of J. The code includes every repeated root, weights its mean by w_root^2, and includes both adjacent orientations. Its atom coefficient is the original finite-graph coefficient with the powers of J left symbolic; rational exp J does not falsely make J rational.

The code uses max_i F_i in its finite-fixture tau, which is the valid deterministic upper bound on that non-translation-invariant finite graph. It does not assume the infinite Gaussian center comparison for the fixture. The union capacity equals one because the fixture's union is the entire finite graph carrying its source; this checks the finite variational routine, not the infinite critical lower constant c_0.

The report and execution counts match the actual loops:

| Check | Count and interpretation |
|---|---|
| Source/graph fixtures | 6: three couplings times two source restrictions on one cube graph |
| Primary spin configurations | 768: 3 times 256 |
| Deleted-graph spin configurations | 627 across 12 partition comparisons |
| Candidate allocations | 2187 for the repeated total and 1458 for the adjacent total |
| Legal allocations | 128 and 64 respectively |
| Capacity calculations | 216: 36 distinct path intervals in each of 6 fixtures |
| Marked-component calculations | 6912: 6 times (8 times 128 plus 2 times 64) |
| Deterministic capacity checks | 216 |
| Vacuum partition comparisons | 12 |
| Tail comparisons | 486: 6 fixtures times 9 thresholds times 9 root/type checks |

The checker does not calculate actual infinite-state capacity, beta_c, source-uniform critical convergence, or an annealed inequality. Those omissions are appropriate: the manuscript proves or explicitly leaves open each corresponding analytic statement. My single exact replay reproduced the frozen report byte for byte and adds no claim outside this finite scope.

## 10. Disposition

There are no outstanding required corrections. The proof's distinctions among positive support, odd support, complete total records, physical roots, full covariance and path support are maintained throughout. Original normalization, orientation counts, touching-edge partitions, and the order of critical limits are correct.

This review supplies one complete nonauthor judgment on AC v1. It does not supply additional review votes for its ancestors or reinterpret their author-side contributions as independent validation. The accepted result is a conditional obstruction with quantified rarity; the averaged critical capacity payment and the original non-Gaussian conformal-limit problem remain unresolved.
