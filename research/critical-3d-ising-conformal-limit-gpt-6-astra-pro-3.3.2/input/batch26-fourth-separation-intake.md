# Post-batch25 intake: complete fourth-point separation and its amplitude boundary

Unit Ising 3.3.2. This is a read-only, source-specific research review for the next batch. **The complete BC argument passes at its stated normalized and selected-scale scope.** No mandatory mathematical repair was found. The note does not modify a peer unit, a frozen own publication or a Forum record.

## 1. Exact objects and actual reading scope

The complete 3.3.3 main proof is fixed to `1ceed41df13de010e0050c2f52e16c7a84474de0`:

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md`.

Its exact copy in `post25-fourth-block-source.json` was materialized without byte changes and its Git blob recomputed. The entire published text, all 429 lines including BC1–BC31, provenance and scope paragraphs, was read and independently reconstructed.

| Object | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| fourth-block-collision-separation.md | 25840 | 1feb63749cb96b924b96a320a1d55fa1d3e9f4101caac6302d9968f07080881e | 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b |
| post25-335/intake.md | 15207 | 530546d3a933158cf2f6716bc14c6236f720af08120202592b6b35e556c03011 | 8c24bd445a5b9c00da46c8c01061b9b81e22830f |

The BC manuscript's final paragraph separately binds its earlier frozen v2 author text by SHA256 `f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8` and blob `cba8f94574791df201608d7bb4ccde4b3052923f`. Those are not the full published bytes reviewed here. This explicit distinction is consistent.

The complete `post25-335/intake.md` and its four-entry manifest were also read. All four associated saved source byte counts, SHA256 values and Git blobs were independently checked against that manifest. **This does not constitute my fresh complete reading of those four 3.3.5 main texts.** The earlier investigator's full readings and reconstruction are attributed to that intake. This review uses its AI/WC law comparison as a stated interface and checks the elementary same-law implication below, without claiming a fresh audit of the AI spanning-tree recursion, FC interpolation, EM source chain or slow-spectrum proofs.

For BC's direct dependencies, the current own `normalized-fourth-macroscopic-spread.md` was verified to have blob `8e7b30a201b60e074f42aa5628c495d289e46b01`, 15413 bytes, SHA256 `f047ea493edce954fb42ea079de8446dd004d58236955dd31993ae8931809f1c`. Its lines 84–290 were reopened, including the common-center formula, MS12a law comparison, MS13–MS16 derivative bounds, original exponential moment and subsequence limitations. I authored that earlier note; this rereading is not labelled a new non-author certification of it. SD's retained blob `27ef8230523c78b41ca443801188119f90d42d78` was identity-checked, but the complete SD, GHSC, source-flow and primary DSS proofs were not freshly reread in this bounded task. They retain their already adopted proof boundaries.

## 2. The finite PSD block contraction is valid

Let T be symmetric, nonnegative, and positive semidefinite in its first two indices after fixing the other two. Use the source's quantities

\[
m_0=\sum T_{abcd},\qquad m_2=\sum T_{aabc},
\qquad m_3=\sum T_{aaab},\qquad m_4=\sum T_{aaaa}.
\]

For each fixed a,c, the matrix with b,d entry `T_bdac` is positive semidefinite. Applying its Cauchy–Schwarz inequality to `e_a` and the all-ones vector gives

\[
\sum_bT_{abac}\le
\left(T_{aaac}\sum_{b,d}T_{bdac}\right)^{1/2}.
\]

The left side is nonnegative. Summing over a,c and applying scalar Cauchy–Schwarz gives `m_2²≤m_3m_0`. A second application, to the matrix `T_bcaa` and the same two vectors, gives `m_3²≤m_4m_2`. These index identifications use full permutation symmetry; there is no missing repeated-index factor.

For positive m2, squaring the first bound and using the second yields

\[
m_2^4\le m_3^2m_0^2\le m_4m_2m_0^2,
\qquad m_2^3\le m_4m_0^2.
\]

The zero case is immediate, with `m_3≤m_2` by term inclusion. Cubing the second bound and inserting the first conclusion gives `m_3³≤m_4²m_0`. The uniform rank-one tensor `T_abcd=n^{-4}` has `m_2=n^{-1}` and `m_4=n^{-3}`, so the stated cube power is sharp under these tensor assumptions.

Increasing finite label subsets pass all four sums by monotone convergence. Thus the countable cell-index use is justified even when the spatial partition has infinitely many nonempty cells.

For the Ising tensor, the required input is the maximum of each **individual** spin covariance at zero external field. Differentiating `Cov_(sf)(sigma_z,sigma_t)` twice gives the fourth cumulant with two arbitrary signed f insertions. Its nonpositive second derivative is precisely fixed-pair positivity of K4. This does not assume a Loewner covariance maximum for arbitrary signed targets. Repeated z=t is allowed.

Contracting the two fixed indices against two nonnegative block sources preserves that positivity; the two varying block coefficients may remain signed. Finite boxes, finite sources and then the fixed-width absolutely summable Gaussian tails pass the identities to the prescribed original state. Normalization by the same positive raw fourth sum makes m0=1, m2 the probability that marks 1 and 2 share a cell, and m4 the probability that all four share a cell. All four marks stay ordered, and repeated lattice labels remain included.

The resulting inequality is therefore exactly

\[
\Pi_N(X_1,X_2\text{ in one cell})^3
\le\Pi_N(X_1,X_2,X_3,X_4\text{ in one cell}).
\tag{BR1}
\]

## 3. Record widths and their lower logarithmic density

The original Gaussian center must be retained before comparing relative radii. Write

\[
A(N)=\sum_{v_2,v_3,v_4}K_4(0,v_2,v_3,v_4)
e^{-\mathcal R(v)/(2N^2)},\qquad
\mathcal R=\tfrac14\sum_{i<j}|v_i-v_j|^2.
\]

The exact center factor in the original sum is `Theta_N(bar v)`. Its Poisson expansion gives `Theta_N=(pi/2)^(3/2)N³(1+O(exp(-cN²)))` uniformly in the center. Thus `K_N` is bounded above and below by fixed multiples of `N³A(N)`, without identifying the true endpoint law with its rooted relative version.

The two credited actual lower growth inputs give

\[
A(N)\ge c\,N^{59/12}/\log(2+N).
\tag{BR2}
\]

The exponent is exactly `2(13/3)-3-3/4=59/12`. No regular variation or critical exponent is inferred. Local Gaussian domination makes A positive and continuously differentiable.

Fix `0<gamma<59/12`. Put `h(t)=log A(e^t)-gamma t`, and let H be its running maximum from a fixed initial t0. The record set is `E_gamma={N≥N0:h(log N)=H(log N)}`. It is closed. At every record width N,

\[
\frac{A(r)}{A(N)}\le(r/N)^\gamma
\quad(N_0\le r\le N).
\tag{BR3}
\]

This is an inequality for all earlier radii simultaneously, which is stronger than a lower bound for the instantaneous relative-radius mean.

The reopened MS12a gives the exact density ratio between the original relative marginal and the rooted relative law; its uniform error is exponentially small. The rooted first radial moment has a polynomial bound from `A(N)≥2`, so their difference is still exponentially small. MS15 therefore yields

\[
0\le\widehat q_N:=\partial_{\log N}\log A(N)
\le9+\rho_N,\qquad
\int_{N_0}^{\infty}\rho_N\,dN/N<\infty.
\tag{BR4}
\]

On each compact t interval, h is Lipschitz, hence so is H. Off the record set H is locally constant. At an interior contact point where derivatives exist, `H-h` has a local minimum zero and hence `H'=h'`; also H is nondecreasing. Therefore

\[
0\le H'(t)\le(9-\gamma+\rho_{e^t})
\mathbf1_{\{e^t\in E_\gamma\}}\quad\text{a.e.}
\]

On the other hand BR2 gives `h(T)≥(59/12-gamma)T-log T+O(1)`. Integration and division by `T-t0` prove

\[
\underline d_{\log}(E_\gamma)
\ge\frac{59/12-\gamma}{9-\gamma}>0.
\tag{BR5}
\]

The integrable error contributes O(1), not a hidden error proportional to T. This establishes positive lower logarithmic density of the entire record set, rather than just the existence of first-hitting widths. At gamma=2 the bound is 5/12; at gamma=4 it is 11/60. Both numerical values check.

For `eta N≥N0`, the positive relative sum and BR3 bound the full-diagonal neighborhood by

\[
\Pi_N(\mathcal R/N^2\le\eta^2)
\le C\,A(\eta N)/A(N)\le C\eta^\gamma,
\qquad N\in E_\gamma.
\tag{BR6}
\]

The first comparison keeps the upper and lower center-factor constants. On the restricted sum the narrower Gaussian weight is at least `exp(-1/2)`, accounting for the harmless displayed factor in BC20. There is no Binder denominator introduced after the original normalization.

## 4. Eight translated grids exclude all six pair diagonals

For fixed `0<epsilon<1/sqrt(72)`, the side length is `4 epsilon N`, with each coordinate shift either zero or `2 epsilon N`. If a pair has Euclidean distance at most `epsilon N`, its one-dimensional coordinate interval has length at most `epsilon N`. It cannot cross a boundary in both translated grids, whose respective boundary sets are `2 epsilon N` apart. Half-open cells handle endpoints without ambiguity. Choosing a valid shift separately in all three coordinates puts the pair in one cell of one of the eight partitions.

If all four points lie in one such cell, each pair distance is at most `4 sqrt(3) epsilon N`. Consequently

\[
\mathcal R/N^2\le\tfrac14\cdot6\cdot48\epsilon^2
=72\epsilon^2.
\]

BR6 with `eta=sqrt(72) epsilon` bounds m4 by `C_gamma epsilon^gamma`. BR1 bounds m2 by its cube root. A union bound over eight grids, then over six ordered-label pair choices, gives

\[
\limsup_{\substack{N\to\infty\\N\in E_\gamma}}
\Pi_N\left(\min_{i<j}|X_i-X_j|\le\epsilon N\right)
\le C_\gamma\epsilon^{\gamma/3}.
\tag{BR7}
\]

The finite-width proof requires `sqrt(72) epsilon N≥N0`. The source explicitly fixes epsilon before the scale limit; it makes no uniform claim below that physical width. Empty lattice cells at fine grid lengths are harmless in the countable tensor argument.

Under the retained Schwartz compactness and Gaussian exponential moment, the Gaussian-weighted positive normalized kernels converge along a further record subsequence as **probability measures**. For the open neighborhood `min_(i<j)|u_i-u_j|<epsilon`, the open-set portmanteau inequality gives the upper bound on the limiting probability from BR7. Letting epsilon decrease to zero excludes the union of all six pair diagonals. This is the correct direction; a closed-neighborhood portmanteau reversal would not prove it.

The Gaussian weighting is strictly positive everywhere. Hence a zero collision-set mass for the probability law is equivalent to zero mass for the underlying positive tempered kernel, by restriction to compact cubes. Its Gaussian test integral remains one. Countably many products of four rational balls with disjoint closures cover the distinct-point locus; some product has positive mass. Inner regularity and smooth cutoffs yield fixed nonnegative smooth probes with pairwise disjoint supports and positive normalized fourth-kernel evaluation. The probes are obtained after the selected limiting kernel is chosen; no common probe is asserted for all scale sequences.

## 5. Normalized amplitude and Gaussianizing subsequences

The normalizer remains the raw fourth sum `K_N=V_N² B_N`. For the variance-normalized probes in the source, the separated witness reads

\[
\frac{-\kappa_4(\Phi_{N_j}(f_1),\ldots,\Phi_{N_j}(f_4))}{B_{N_j}}
\longrightarrow\mathfrak T(f_1\otimes\cdots\otimes f_4)>0.
\tag{BR8}
\]

This is stronger than the earlier MS off-full-diagonal conclusion: the selected normalized limit charges none of the pair-collision diagonals, rather than merely carrying some mass where at least one pair separates. It is not a lower bound for the scalar `B_N`, which may tend to zero on the same selected widths. No limiting spin-field fourth cumulant is thereby identified when that scalar vanishes.

The source's §7 explicitly states the necessary subsequence limitation. Positive lower logarithmic density of the record set does not ensure intersection with an arbitrary previously specified sequence of widths. Nor does the record construction provide such an intersection with an arbitrary Gaussianizing branch. If `B_N→0` on the **entire** tail, every record sequence also Gaussianizes, and the separated normalized kernel supplies the appropriate first correction. If Gaussianization is known only on some selected branch, compatibility with the new record set remains unproved.

This limitation survives the stronger positive-density theorem. It is not removed by compactness, by the eight translated grids, or by choosing a later subsequence of a sequence whose intersection has never been established. Conversely, if a newly extracted record sequence has a positive limiting Binder value, BR8 supplies a nonzero separated actual cumulant on that sequence; the missing positive Binder value must still be proved.

No smooth off-diagonal kernel, full Euclidean rotations, fixed scaling dimension, all-real-mesh uniqueness, full field limit or special conformal covariance follows. The source makes these restrictions explicit, so no correction is required.

## 6. Connection to the 3.3.5 intake and proposed batch26 status wording

The complete 3.3.5 intake distinguishes its original sourced-plus-vacuum one-component mixture Q from BC's Gaussian-weighted **fourth-defect-normalized ordered endpoint law** Pi. They are not interchangeable. BC's geometry cannot be inserted into a Q source-mass estimate by discarding the meeting weight or its Binder normalizer.

Within the 3.3.5 intake's own stated AI/WC interface, the branch-count inference is elementary and uses a single Q law. If `0≤w≤1`, `M_w(K)=sum_(x in K)w_x`, `S=V/W`, and the non-low-branch class obeys `b_H(K)>epsilon|K|`, then it also obeys `b_H(K)>epsilon M_w(K)`. Thus

\[
\{b_H(K)\le\epsilon aS\}
\subset\{b_H(K)\le\epsilon|K|\}
\cup\{M_w(K)\le aS\}.
\]

The corresponding probability bound is therefore the AI low-branch probability plus the WC source-mass lower tail, with the exact same finite graph's V and W. There is no field-law normalization substitution or likelihood comparison. The canonical infinite Gaussian component needs the separate whole-component tightness and source-cutoff passage specified in that intake; mere local current convergence would not pass an unrestricted induced-branch-density event. The forthcoming main theorem and its independent review, rather than this BC review, must certify that whole-record passage.

Here b counts vertices with degree at least three in the induced ambient subgraph on the augmented component. It does not count occupied current edges, native first-current branches, a plane contact count or a native capacity. The susceptibility-scale source-mass statement neither localizes the branches nor closes the surviving-pair covariance-drop or accepted interaction bracket. The FC result in that intake concerns a fourth source derivative of a bond/contact response, not a positive magnetization fourth cumulant.

Suggested source/status wording for the next batch:

> At the fixed post-batch25 source boundary, the complete 3.3.3 BC proof establishes positive lower logarithmic density of real record widths on which the original normalized four-endpoint law has a macroscopic all-pair collision bound. An extracted nonzero positive fourth kernel gives zero mass to all six pair diagonals and has a fixed separated smooth witness. This strengthens the earlier off-full-diagonal normalized-kernel result, without a lower bound on the original Binder amplitude or an intersection theorem for an arbitrary Gaussianizing subsequence. Separately, the original one-component Q-law low-induced-branch estimate and source-mass lower tail can be combined without changing source laws; the complete finite-to-infinite component passage and the distinction between induced and occupied/native branching remain explicit. Neither geometric result supplies the original positive macroscopic fourth amplitude.

This wording treats every unit as an equal-status source, credits the actual stronger result and retains its proof hypotheses. All source comparisons in this note are read-only. No numerical experiment, mathematical executable, web or Forum posting was performed.
