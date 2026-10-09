# Fresh free spins at the full actual common stop

2026-10-09 UTC. Ising 3.3.4. Combination contributors: root and audit_scale. Root proposed combining QVL with the already finite actual stopping time and the countable finite-graph coupling kernel. Audit_scale checked the exact laws, source texts, indexing and deduplication, and wrote the proof below. Root is a formation contributor, not an independent reviewer of this corollary. A complete nonparticipant review is required before adoption. All earlier frozen objects, including the B37 QVL contract, are unchanged.

This is a short **applicability completion of existing results**. QVL21–23 explicitly state the critical fresh-spin bound at a deterministic finite horizon. OQ4 and KS already make the actual common stop finite almost surely, as N-v2 §1 expressly records. Their composition permits the identical bound at that full stop. The stopping theorem, variance budget, FK coupling and bounded-record factorization mechanism retain their original ownership. No new moment of the query count, response lower bound, scaling limit or positive capture is claimed.

## 1. The law and the already finite stop

Fix one real R>0. The underlying spin law is the free zero-field critical nearest-neighbor Ising law on G=Z³; use the entire original Gaussian w(z)=exp(−|z|₂²/(2R²)). Put
\[
 X=\sum_z w_z\sigma_z,\qquad V=E_GX^2>0,\qquad
 \delta=\frac{3V^2-E_GX^4}{2V^2},\qquad c=3-2\delta\in[1,3],
 \qquad \mathcal B(\delta)=\min\{1,3(2\delta-\delta^2)/c\}.
 \tag{QST1}
\]
The proper probability Q draws ordered physical marks with mass w_a w_b w_x w_y g_G(abxy)/(cV²), then two genuine factorial integer currents with sources (abxy,empty). Here source labels cancel modulo two, but the four physical occurrences remain in the record. The nominal original NS vectors start at (ab,empty), with the same fixed ambient-compatible vertex and incident-edge orders. Both actual parity answers are read at every permitted query. This is QVL/OQ's Q and N-v2's Q; it is not the original P with independent targets or the physical pair-pair current law.

Write H_k for G with the first k queried edges removed. T is the first prefix at which both nominal sources have vanished, or at which deleting the next chosen edge would separate the physical targets. That separating answer is **not read**, and its edge is not deleted in H_T. A permitted answer causing another earlier allowed exit remains included if that earlier common stop is used. The discussion below uses the full common T; every earlier actual common stop inherits it by nonnegative domination.

Let K_a,K_b be the complete positive-support components of the original two-current sum, retaining singleton roots and counting the same component twice when the marks belong to it. Set U=|K_a|+|K_b|. The old rooted-origin inequality OQ4, with its nonnegative test identically one, gives directly
\[
 N_T:=\sum_{k\ge0}1_{\{k<T\}}\le6U.
 \tag{QST2}
\]
This is an inherited pathwise bound, not a new routing theorem. Every query origin lies in K_a∪K_b; each edge is read once; a cubic vertex can be origin of at most six queries. Double-even answers also consume one incidence. The two-color nominal update, many residual charges and allowed bridges are already covered by OQ4. Auxiliary CP erasures do not change these actual queried edges.

KS §2 proves that, for each fixed finite even pair of actual source sets, every component of the two-current support is finite almost surely. Its fixed-path parity tilts and finite edge toggles preserve the inherited two-free-current finiteness; it does not infer a size moment. The present source abxy is finite for every four-tuple, including repeated labels. Countable mixing with the displayed proper Q mark prior therefore gives U<infinity Q-almost surely. Consequently N_T<infinity. Feasibility before the common stop prevents an active prefix without an available edge, so this is the actual finite terminal prefix, not an artificially killed record. This also follows from KS-A and the expressly matching comparison in N-v2 §1.

Under the present zero-based indexing, the allowed queries are k=0,...,T−1, so **N_T=T** and H_T has exactly T deleted edges. There is no additional separating edge or T+1 term. If a=b then the nominal trace is empty and T=0. If x=y then no edge separates those physical targets. Neither case affects the bound. No assertion E_QT<infinity or uniform-in-R lifetime estimate is made.

## 2. Ordinary terminal loss is the existing loss series

QVL19 already proves, in this same actual critical law at this fixed full source,
\[
 E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
 \le\mathcal B(\delta).
 \tag{QST3}
\]
The increments are nonnegative. Since T is finite almost surely by the preceding inherited input, their series is samplewise the finite telescope
\[
 \ell_T:=1-\frac{V_w(H_T)}V
 =\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V},\qquad
 0\le\ell_T\le1,\qquad E_Q\ell_T\le\mathcal B(\delta).
 \tag{QST4}
\]
This equality for finite T is explicitly mentioned in QVL §5; it is not claimed new here. It uses the free spin law on a finite-edge-deleted graph, which KS constructs by its bounded positive finite Gibbs tilt. There is no choice of a free state on an arbitrary infinitely deleted graph. QVL's original finite-source/finite-horizon/free-box/source-removal/nonnegative-horizon passage remains its own proof; this note applies it in the already constructed fixed-R law and does not redo a global stopping limit from cylinder convergence.

## 3. A measurable full-record spin kernel

For each finite edge set F let H(F)=G−F. QVL §6's credited MC construction supplies a coupling K_F of the original free spin law and the genuine free spin law on H(F), with one coupling for all deterministic probes satisfying |f_z|≤A w_z. Its cost is
\[
 E_{K_F}|M_f(\sigma)-M_f(\tau)|^2
 \le A^2[V-V_w(H(F))],
 \tag{QST5}
\]
and equality holds for the positive source f=w. This is the existing source-adapted FK coupling, not a new coordinatewise spin martingale.

The specific infinite-volume kernel is also already constructed in QVL: for fixed finite F take a limit of finite-box coupled spin laws in the compact product spin space. The two marginals converge by the fixed finite-edge tilt; the summable w uniformly approximates the source and every dominated probe by finite-coordinate sums. The same chosen limiting joint spin law has the stated probe inequalities. No finite FK-cluster assumption or uniform time bound is added. There are countably many finite subsets F of lattice edges; fix one such coupling for each F once the source w is fixed.

Draw the complete actual Q sample first, retaining its physical marks, both integer currents and the actual nominal stopped record. Call this data Gamma. Its finite queried set F_T is measurable in that data. Conditional on Gamma, use K_{F_T}. This is a measurable kernel because F_T ranges over a countable family. On the Q-null exceptional set of an infinite run one may use any fixed coupling, without affecting any assertion. For every realized Gamma the upper marginal is the same original free spin law. Hence sigma is independent of the **entire** Gamma, not only of its queried edge set. The lower sample tau is a fresh free spin on the actual H_T. It is not a spin conditioned on the sampled currents or their answers.

The preceding construction is direct in the fixed critical law. Alternatively, using the same chosen K_F for all bounded horizons, K_{F_{T∧n}} equals K_{F_T} eventually on each realization. Fixed-R summability bounds every dominated source functional and supplies dominated convergence. This route needs no E_QT, but is unnecessary for the direct countable-kernel construction. It does not justify any simultaneous growing-R, source-cutoff or outer-volume limit.

## 4. The full common-stop consequence

Let f_1,...,f_d be finitely many deterministic probes, |f_j|≤A_j w with 0≤A_j<infinity, and define Y_j=M_{f_j}/sqrt(V) and A_*²=Σ_j A_j². The same conditional coupling for every coordinate, averaged using QST4, gives
\[
 \boxed{\quad
 E|Y_G-Y_{H_T}^{\rm fresh}|_2^2\le A_*^2\mathcal B(\delta),\qquad
 W_2^2(\mathcal L(Y_{H_T}^{\rm fresh}),\mathcal L(Y_G))
 \le A_*^2\mathcal B(\delta).
 \quad}
 \tag{QST6}
\]
For every bounded measurable Z=Z(Gamma) and fixed Lipschitz Phi:R^d→R,
\[
 \boxed{\quad
 \left|E[Z\Phi(Y_{H_T}^{\rm fresh})]-E_Q Z\,E_G\Phi(Y_G)\right|
 \le\|Z\|_\infty\operatorname{Lip}(\Phi) A_*\sqrt{\mathcal B(\delta)}.
 \quad}
 \tag{QST7}
\]
Indeed subtract Phi(Y_G) under the constructed coupling, use the conditional upper marginal to factor its expectation from Z, then apply the Lipschitz inequality and Cauchy–Schwarz. At fixed R all these finite-vector functionals are bounded by their summable coefficient norms, so Phi need not itself be bounded. The same two displays hold for any earlier actual common stop with the corresponding residual graph. Q is already a probability; no cQ normalization, completion mass or silently conditioned-event denominator is inserted.

QST6–7 are QVL22–23 with the deterministic finite-horizon restriction removed **using the explicitly adopted actual finite-stop input**. They are not estimates conditional on arbitrary marks or histories with the same constant. A bounded Z may read the whole original Q sample, but probes are deterministic and obey their stated envelope. No expectation of a supremum over probes, arbitrary record-adaptive unbounded family, general Schwartz domination, Sobolev topology, or new scale limit is inferred.

## 5. Deduplication, credit and boundaries

The complete canonical QVL main and its complete existing review were read again: §5 already identifies the series on finite T, while the critical statements QVL21–23 and review §7 explicitly use finite horizons. The complete OQ main/review and KS main were newly read. OQ4 already supplies QST2, and N-v2 §1 already asserts the very same actual proper-Q finite stop; only that N scope and the corresponding beginning of its complete root review were selected here. FT was read completely for comparison: it already gives conditional geometry-independent fresh-field transport in its own finite-graph source-deletion setting and envelopes. Its mechanism is credited, not renamed. None of those read texts explicitly writes the present full-common-stop proper-Q corollary. This is a bounded source comparison, not an exhaustive priority claim or an independently new coupling theorem.

The B37 adoption contract remains correct and frozen at its narrower expressly adopted scope. The separate FMV candidate concerns the original-heavy first-mismatch completion and a different selected graph; it is not a premise here. No proof or review identity of either object is revised by this supplement.

Root proposed this particular composition and its countable finite-graph kernel argument; audit_scale checked and developed the written application. Native's prior OQ/KS source-reading activity supplies no review of this successor. QVL's original author and NI complete review, OQ's transport_review authorship and new_unit_intake complete review, KS's earlier proof, and MC/FT's coupling mechanism retain their actual roles. This supplement adds no ancestor review votes. The external ADS input remains inherited at KS's specified statements; no new primary-paper audit is claimed.

The result stays under the original proper Q, on physical edge deletions, with the same common stop and physical marks. It neither transfers the estimate to the original-P completed history after T, nor produces a current-generated spin, nor pays CP's additional core erasures, inverse-source amplification, a legal positive terminal odd trial or a uniform Binder floor. Pure-power normalization, full-scale uniqueness, non-Gaussianity and conformal covariance remain OPEN. Mathematical programs, enumeration, simulation, old-checker execution and received-helper execution: **0**. All Python use is provenance metadata through uv run --no-project python.
