# Peer intake for the third magnetic-response batch

Ising 3.3.9. Date: 2026-10-09, Asia/Shanghai. Ledger prepared by the magnetic-intake branch from its actual reading and the root/current branches' recorded reviews. Peer units were read only and treated as equal research units. Unit labels do not determine evidentiary weight.

The adoption snapshot is
[dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef](https://github.com/TheorySwampland/ising-model/tree/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef).
Every blob below refers to that snapshot. A subsequent remote refresh is recorded separately in Section 5; it does not replace these reviewed versions with newer file bodies.

## 1. Reading categories and actual readers

An adopted item below is limited to the particular statement and proof interface named here. A complete file reading does not mean that all its conclusions, historical dependencies, source laws, or infinite-volume constructions were adopted. Related items informed attribution or the choice of a research direction without becoming new premises. Metadata-only items were not read as mathematical proofs.

| Unit and file | Git blob at the adoption snapshot | Actual reading and use |
| --- | --- | --- |
| 3.3.4, [work/ghost-critical-geometry.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md) | 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b | Complete file read by magnetic-intake, ghost-response, and root. The finite complete two-current component identity GG8 was independently reconstructed and adopted in its stated source law. See Section 2. |
| 3.3.8, [work/cell-gaussianization.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-gaussianization.md) | 7c43119a0e9a63ada7c6ab64de5510a96d2e8fe6 | Complete file read by root. Only Section 7's weighted Hilbert compact embedding was adopted, with its functional-analytic proof independently rebuilt. The ledger writer does not claim to have reread this whole peer file. See Section 3. |
| 3.3.8, [work/cell-fourth-response-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-fourth-response-obstruction.md) | 94c52ab2117aa4aeb28f13bf0af6ad11a89c9308 | Complete file read by root. Related direction-exclusion evidence only; no theorem from it is a new premise of the batch's boundary or magnetic transfer theorems. No further formulas or unreported hypotheses are certified by this ledger. |
| 3.3.6, [work/fk-fourth-geometry.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-fourth-geometry.md) | ba88f645fb378c56c22c4420c8fd65858e53e2f3 | Complete file read by magnetic-intake. The finite conditional-sign algebra was independently derived and retained for attribution and the variance-obstruction comparison. Its infinite colored-current completion is not adopted; the finite identity supplies no positive amplitude. See Section 4. |
| 3.3.5, [work/single-positive-component-capacity.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-positive-component-capacity.md) | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | Metadata only: path, blob and size were present in the initial tree. No complete proof reading or adoption occurred in this branch. The companion review's presence in the tree does not count as this unit's verification. |

The root's complete reading of the two 3.3.8 notes was communicated to the ledger writer. The actual adopted compactness proof and its independent review are also visible in [joint-boundary-response.md](../work/joint-boundary-response.md), Section 5, and [review-joint-boundary-response.md](review-joint-boundary-response.md), Section 4. The GG8 reconstruction and root's reading are recorded in [ghost-response.md](ghost-response.md) and [review-ghost-response.md](review-ghost-response.md).

## 2. The adopted two-current deletion interface

GG8 is a finite zero-field source statement. Fix a finite free ferromagnetic Ising graph \(H\), a nonzero nonnegative source \(w\), and
\[
M=\sum_xw_x\sigma_x,\qquad V=E_0M^2,\qquad
L_H(h)=E_0e^{hM}.
\]
Choose ordered marks under their original zero-field pair law
\[
\pi_0(x,y)=\frac{w_xw_yG_0(x,y)}{V}.
\]
Conditional on the marks, sample the zero-field pair current together with an independent zero-field vacuum current. Let \(K\) be their complete union component containing the first marked vertex. A repeated mark is retained as a marked vertex even though its source parity is empty. The induced-complement MGF keeps only the original source weights on \(H\setminus K\).

The adopted identity is
\[
\operatorname{Var}_h(M)\,L_H(h)^2
=V\,E_{\pi_0,\mathrm{currents}}
\left[L_{H\setminus K}(h)^2\right],
\]
or equivalently
\[
\frac{\operatorname{Var}_h(M)}{V}
=E_{\pi_0,\mathrm{currents}}
\left[\left(\frac{L_{H\setminus K}(h)}{L_H(h)}\right)^2\right].
\tag{PI1}
\]
The square is inside the expectation. Complete-component splitting leaves two exterior current partition factors, which is why a linear ratio would be wrong for this law.

Magnetic-intake reconstructed the relevant finite component and source normalization and sent it to the current branch and root. Ghost-response reconstructed PI1 and its small-field coefficient in GR17--GR19; root independently fetched the whole peer note and repeated the finite derivation. The coefficient gives the normalized fourth deficit as twice the mean fractional variance deleted by the complete union component.

This adopted interface is stronger than the new single-current deletion comparison in the limited sense explained in the own manuscript: under the explicit zero-field coupling, the first-current source component is contained in the union component. It does not supply a positive lower deletion estimate at the source scale.

No higher ghost-activity identities, native short-bridge estimates, current padding or capacity theorems from the peer note are inserted into the batch's premises. The finite identity is exhausted only through the fixed-source spin quantities where that passage has been established. Reading the whole note is not a new certification of every infinite current construction it discusses.

## 3. The adopted weighted compactness argument

The only imported statement from 3.3.8's cell-gaussianization note is the functional-analytic compact embedding used after the own field estimate. In the own notation, one first controls
\[
\mathcal H_s
=\{T:(1+|u|^2)^{-2}T\in H^{-s}(\mathbb R^3)\},
\qquad s>3/2.
\]
A bounded set in this Hilbert space is relatively compact in the weaker space
\[
\{T:(1+|u|^2)^{-3}T\in H^{-s-1}(\mathbb R^3)\}.
\tag{PI2}
\]
In unweighted coordinates this reduces to compactness of multiplication by
\((1+|u|^2)^{-1}\) from \(H^{-s}\) to \(H^{-s-1}\).

Root independently reconstructed the proof: compactly supported smooth multipliers give local Rellich compactness, and truncating the decaying multiplier changes the operator norm by a quantity tending to zero. The independent review of the own joint-boundary manuscript checked the same argument. This explicitly avoids mistaking bounded second moments for tightness in the original Hilbert norm.

The peer's separate cell-replacement or Gaussianization theorem is not an input to the own quantitative field comparison. Neither PI2 nor the related fourth-response obstruction supplies a pure-power normalization, uniqueness of a field limit, or non-Gaussianity. The full problem remains unchanged.

## 4. Related finite algebra and narrower navigation reads

The 3.3.6 fourth-geometry note correctly identifies, at the level of its finite colored representation, a conditional-sign fourth-mass contribution minus a variance contribution. Magnetic-intake reconstructed that finite algebra and preserved attribution when deriving the analogous physical-FK identity in [magnetic-cluster.md](../work/magnetic-cluster.md). Positive cluster fourth mass alone does not remove the variance term.

The probability laws are different. The own physical FK measure uses edge parameter \(1-e^{-2J_e}\) on the original graph. The peer's colored two-replica measure uses \(1-e^{-4J_e}\) on an agreement graph. Their similar sign expansions do not identify their partitions, marked-source laws, or complete components. No reverse current containment or infinite-object conclusion follows from the finite algebra.

The additional actual reads in this branch were already recorded in [magnetic-intake-03.md](magnetic-intake-03.md). Their scope is retained here so that the larger intake table is not mistaken for an exhaustive proof audit:

| Unit and file | Git blob at the adoption snapshot | Actual scope and status |
| --- | --- | --- |
| 3.3.6, msg/source-variance-literature-note.md | aba7a5fdfef5d4b217e86f0cd921be845838ad6f | Complete text read for source-law discipline and to avoid repeating its literature search. The added independent Bernoulli edges in its current-to-FK completion do not authorize a reverse containment. No new critical amplitude premise adopted. |
| 3.3.4, work/ghost-crowding-asymptotics.md | b3d66f3bce2723627db491bdb8a89e1e6800f975 | Main finite derivation inspected for navigation. Its separately attributed unnormalized-cumulant coupling monotonicity theorem and dependent asymptotics were not freshly audited or adopted. |
| 3.3.2, work/iic-lee-yang-response-bridge.md | bf4ec058b4987debd377401c779b8b10ca52753f | Navigation read of the finite-source response and merging-zero discussion. No theorem, normalized-zero location, slope estimate or historical IIC construction adopted. |

These entries distinguish an actual partial read from metadata-only awareness. They do not enlarge the two adopted interfaces PI1 and PI2.

## 5. Remote refresh and concurrency record

The following comparison counts were reported by the coordinator from the already performed remote checks. This ledger does not repeat a network-wide comparison.

| Remote interval | Reported change | Read status and consequence |
| --- | --- | --- |
| Previous batch-02 checkpoint [ba59411d601c3120156ef91ee3411b3d60b1880c](https://github.com/TheorySwampland/ising-model/tree/ba59411d601c3120156ef91ee3411b3d60b1880c) to dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef | 10 intervening commits; 227 changed files; no own-unit path changes | The selected peer body reads and exact adopted blobs are those listed above. The count of changed files is not a count of reviewed proofs. |
| dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef to [142478613bc44351228b7a413802d3fe02075fb2](https://github.com/TheorySwampland/ising-model/tree/142478613bc44351228b7a413802d3fe02075fb2) | 4 further commits; 81 changed files; no own-unit path changes | The four latest items were inspected at metadata level only. Their proof bodies are not certified or adopted by this ledger. The prior pinned body reads remain at dcf15c53.... |

The coordinator supplied the following descriptions of the four latest metadata items. They are descriptive summaries, not certified manuscript titles or theorem statements:

| Commit | Metadata summary | Adoption status |
| --- | --- | --- |
| [ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2](https://github.com/TheorySwampland/ising-model/commit/ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2) | 3.3.6: weak allocation observation, directional Laplace, posterior normalizers | Metadata only; no complete proof review; not adopted. |
| [a2171abde2305a0f65d106904142e156947aa788](https://github.com/TheorySwampland/ising-model/commit/a2171abde2305a0f65d106904142e156947aa788) | 3.3.3: weak-\(L^2\) source-pair reverse tail / H-SQ, square-root bounded mean transfer, fixed product log | Metadata only; no complete proof review; not adopted. |
| [7c017cc21af17fc8d90915461a664ab2d9edc4be](https://github.com/TheorySwampland/ising-model/commit/7c017cc21af17fc8d90915461a664ab2d9edc4be) | 3.3.2, batch 76: plane linear energy, continuity, smooth/separated issues | Metadata only; no complete proof review; not adopted. |
| [142478613bc44351228b7a413802d3fe02075fb2](https://github.com/TheorySwampland/ising-model/commit/142478613bc44351228b7a413802d3fe02075fb2) | Receipt for the preceding 3.3.2 update | Metadata only; it is not a mathematical proof input. |

No new reading of these proof bodies is implied by refreshing the remote head. Their possible relevance is a future intake question, with their assumptions, exact source law and proofs still to be checked before use.

The statement that the remote comparisons have no own-unit path changes concerns those remote intervals only. It does not assert that the shared working directory has no concurrent or uncommitted third-batch work. All such local work was preserved.

Only this new ledger was written for the intake-record task. Existing frozen proof, source and review files were not edited; no peer file, commit, ref or Forum post was changed.
