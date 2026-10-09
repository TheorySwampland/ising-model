# B15 MR/LC source-use card and actual-query boundary

Unit Ising 3.3.3; reader /root/review_native_initial_cost (NI). Date 2026-10-09 UTC. This is a bounded, read-only intake of published Ising 3.3.6 proofs, with a small explicitly unreviewed combination note. It is not another independent review of their ancestors or a new claim that the original Ising problem is solved. SEP and its completed independent review remain unchanged.

## 1. Actual read and fixed provenance

All six new repository inputs below were fetched by exact Git blob, independently checked as complete UTF-8 strings, and actually read in full. The research commit is 8779b9718b2354a48e36b3b999dc111178b40fb4, its actual tree is 26343453e3cd2fd7b129c1b8f1b2c7b5993f4d38, with 10,521 entries and truncated=false. The common prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/.

| Key | Relative path | Bytes / LF | Git blob |
|---|---|---:|---|
| MR | work/batch15-spatial-magnetic-response.md | 24531 / 398 | 656b67288e43c8fc86d6941276f735e669c8e25b |
| MRR | msg/batch15-spatial-magnetic-response-review.md | 30409 / 261 | 5cde7cfea6c519605999623dbed33be7e1d0fcf0 |
| LC | work/batch15-relative-deficit-capture.md | 24714 / 398 | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 |
| LCR | msg/batch15-relative-deficit-capture-review.md | 35023 / 362 | 7e994e300933639d36f3e24ab14146bbbbc5c3b8 |
| MR source record | input/batch15-spatial-source-record.json | 7937 / 150 | b8fc6487cde78cc6d5509128c6ca03c20a32bd02 |
| LC source record | input/batch15-relative-deficit-source.json | 11357 / 159 | dbfabfba038134e963c07cd0795edb4e8b538171 |

These are 1,419 mathematical manuscript/review LF plus 309 metadata LF. The MR canonical and preserved-v1 paths have the same blob in this tree. The complete reviews' PASS statements were not substituted for reading the displayed proofs. The source records describe their own authors' and reviewers' readings; those do not enlarge this reader's scope.

The official ADS author PDF, dated 20 February 2014, was reopened at https://www.unige.ch/~duminil/publi/Ising3d.pdf. The actual return displayed lines 0–454 on pages 0–8; these were read for field convention, decreasing-field limit (1.3), Theorem 1.2 and Corollaries 1.4–1.5. This is a fresh statement/hypothesis check of established critical magnetization continuity, not a complete new audit of the 33-page proof. The tool ref is turn860view0. No full PDF hash is claimed and no long primary text is reproduced here. The modern planar Lee–Yang comparison paper was not reopened in this intake; its prior-strategy attribution is recorded by MR/LC, and the finite weighted product actually used is proved in MR itself.

The B15 report, FI main/review, SD/SF ancestors, peer RM, and ancillary development files were not newly fetched or read in this bounded intake. FI-dependent posterior statements below are the precise scope of the fully read LC theorem and review, not a new full audit of FI. The finite product, Jensen bound, field choice and deficit lower scale were directly reconstructed from MR/LC.

## 2. What MR and LC actually pay

For every real R≥1, w_R(x)=exp(−|x|²/(2R²)), W_R=Σw_R, V_R=E X_R², λ_R=(G w_R)(0), and δ_R=(3V_R²−E X_R⁴)/(2V_R²). The physical field convention is the coefficient h in the Gibbs exponent hΣσ; the ADS convention uses h/β_c for this coefficient. Set m_R=m_c(W_R/V_R). Critical susceptibility divergence gives W_R/V_R→0, and established critical magnetic continuity gives m_R→0, through all real scales. No power-law modulus is assumed.

MR Lemma 2.1 proves the finite positive-real-source Lee–Yang product by disk contraction and Hadamard factorization. It includes the exact Gaussian coefficients; no rational/integer replacement is needed. Exponential type at most one excludes a quadratic Gaussian factor only at finite volume. MR9–11 then give an all-amplitude response identity, not a Taylor truncation. MR12 compares the finite free graph with the actual infinite homogeneous plus-field model by GKS and boundary domination.

LC6–7 weight the paired zeros by 2a_j/V and apply Jensen to (1+h²a)^{-1}. The resulting finite inequality is M_X(h)≥Vh/(1+δVh²/3). On a finite free domain S retaining r=V_S/V_R≥η≥2m_R, choosing h_S=2m_R W_R/V_S keeps h_S≤W_R/V_R and yields LC10: δ_S≥3V_S/(4m_R²W_R²). Fixed-R finite-volume exhaustion with the summable source gives LC11: δ_R≥3V_R/(4m_R²W_R²).

The Gaussian envelope λ_R w_R(x)≤F_R(x)≤λ_R gives a_R=V_R/(λ_R W_R) bounded below by a numerical positive constant. Thus LC13 pays δ_R/s*≥3a_R²/(4m_R²)→∞, where s*=λ_R²/V_R. On every retaining finite domain it pays δ_S/s*_S≥3η²a_R²/(4m_R²). This is stronger than a constant multiple of the single-site source scale but still may vanish as an absolute Binder lower bound.

The exact random-domain application uses one vacuum current and its six reflected avoidance regions. It is not the proper four-source Q law. The conditional finite free spin experiment is explicitly a separate experiment, not the original spins conditioned on that current. Only variance-retention failure is paid, so n/R→∞ suffices without an additive error smaller than the vanishing Binder scale.

LC14–17 state, under FI's prescribed independent symmetric local overlap kernels, complete odd energy ≤3s*(B²+B), and fractional capture therefore requires B of order at least 1/m_R. Spin-adaptive schedules are not covered. LC18–22 use the exact SOA strong/weak channel, original spin operator with repeated physical labels, a common strict operator margin, and finite trace; they give a necessary logarithmic trace cost in log(1/m_R). These are upper-budget restrictions and necessary costs, not reconstruction or a nonzero odd certificate. SOA remains credited to its authors; NI's old SOA review and SOC author role do not generate a new ancestral vote.

## 3. Bounded actual-Q combination, not a new reviewed theorem

This paragraph is NI's post-intake analytical check only. It has not received an independent review and is not a proposed separate theorem batch. It identifies a genuine compatible interface rather than changing a source law.

Use exactly QVL's proper four-source probability Q_w, ordered marks weighted by w_a w_b w_x w_y g(abxy)/((3−2δ)V²), actual currents (abxy,∅), original nominal NS rule, and its common stop before the separating query. Let H_k be the graph after k actual queried edge deletions and
L=Σ_{k<T}(V(H_k)−V(H_{k+1}))/V.
QVL19 proves E_Q L≤B(δ), where B(δ)=min{1,3(2δ−δ²)/(3−2δ)}. For any fixed η∈(0,1), the single event L≤1−η ensures V(H_k)/V≥η simultaneously for every finite prefix k≤T. Its Q probability is at least 1−B(δ)/(1−η). No almost-sure finite terminal time or law on an infinitely deleted terminal graph is required.

The finite MR product applies to any finite nonnegative-coupling graph. Its physical domination uses only couplings bounded by the original cubic ones and source weights ≤1; induced-domain geometry is not needed for that deterministic step. For each fixed finite deleted edge set F, QVL's finite-tilt uniqueness gives the genuine free outer-box state on Z³ with the edges F deleted. Passing zero-field second/fourth moments at fixed R with the deterministic ℓ¹ source tail extends the LC field-choice inequality to that graph. This is done separately for the countably many finite F; it never asserts a conditional-spin identification.

Consequently, whenever 2m_R≤η, on the one event above every finite queried H_k satisfies
δ(H_k)≥3V(H_k)/(4m_R²W_R²),
and
δ(H_k)/s*(H_k)≥3η²a_R²/(4m_R²),
with the genuine zero-field free law on H_k and its own source variance in δ and s*. Entrywise GKS gives F_{H_k}(x)≤λ_R, which is the only envelope comparison needed. On a proposed δ_R→0 branch the event probability tends to one. All this is fixed-R first, then finite-prefix exhaustion, and only afterward R→∞.

This does not assert an independent-spin or conditional-spin realization on the original current record. It does not bound the actual odd response, predictability of an odd trial, or the response difference between adjacent remaining graphs.

## 4. SEP certificate diagnosis and the exact obstruction

SEP's existing square-response upper certificate has cost proportional to λ_R B(δ_R). LC11 and V_R≈λ_R W_R imply λ_R δ_R≥c λ_R²/(m_R² W_R). On the original SQ, the already established λ_R≥cR^{3/2} and W_R≈R³ give λ_R B(δ_R)≥λ_Rδ_R≥c/m_R²→∞. This strictly strengthens SEP8's certificate nonvanishing diagnosis. It is still not a lower bound for the actual query cost; the latter remains bounded from above by QVL in its own normalization. No new batch is justified solely by this substitution.

The unresolved step is quantitative and local: MR/LC constrain the absolute magnetic response and fourth deficit of each individual remaining free graph. They do not lower-bound the decrement of the relevant source response upon the next queried edge, nor convert current-parity disagreement into an odd spin response under the original same record. Subtracting two individually valid magnetic upper bounds does not provide a lower bound for their difference. Likewise a fresh free-spin experiment on H_k is not the current's conditional original spin field. The new modulus does not remove SEP's local endpoint source-factor loss.

No previously unpaid positive odd/native/capacity-to-deletion bridge was obtained in this bounded exploration. No new equivalent criterion is offered as payment. Fixed nonzero pure-power normalization, uniqueness of the full all-real-mesh scaling limit, non-Gaussianity and conformal covariance remain open. No numerical or mathematical program was run; only metadata identity calculations were used. No path, tree, ref, Forum or peer file was written.
