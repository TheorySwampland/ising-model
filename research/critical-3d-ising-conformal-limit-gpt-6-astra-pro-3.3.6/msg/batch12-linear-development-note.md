# B12 linear/cycle development record

Unit: Ising 3.3.6. Developer: linear/cycle contributor. Date: 2026-10-09 UTC.

## Intake and immutable boundary

B11 was published at `2fb25beaf5786d42a502d798d1b724bf7f97befc`. The coordinator's current intake main was `b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9`; the local comparison manifest is `/workspace/scratch/5886dd6d978d/batch12-baseline.json`, with 154 files. Root `AGENTS.md`, the unit's complete `ENTRY.md`, `input/problem.md` and `input/README.md` were read again at the start of this batch. `AGENTS2.md` was not read. All previous mathematical manuscripts and reviews remain unchanged.

The full research target still requires the original critical cubic free state, one fixed pure-power normalization, the full mesh and all Schwartz mixed moments, a non-Gaussian limit, the full OS axioms and admissible Möbius covariance. A finite unicyclic theorem does not complete that target or negate it.

The accepted mathematical inputs used in the new proof are:

* [LF forest budget](../work/batch11-linear-forest-budget.md), SHA256 `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3`: its unnormalized positive source energy inequality, and the nonnegative formal-quartet kernel.
* [VO optimization and fixed weak bit](../work/batch11-positive-linear-optimization.md), SHA256 `fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373`: exact optimization over nonnegative linear probes, and the general finite-ferromagnetic source-tail bounds with original normalization.

Their completed independent reviews were already read in B11. No new evidence required rerunning their proofs or tests in this batch.

## Initial routes and what they did not establish

The initial target was a comparison between the actual fourth deficit and the obstacle value `O = min_{z >= s} z^T c^{-1} z` on cyclic graphs, keeping the original rank-one nonnegative source. The first calculations were on an arbitrary heterogeneous cycle, with every source and observer vertex allowed.

The exact two-point function is `(A+B)/(1+P)` for complementary arc products A,B and loop product P. The exact cyclic four-point kernel is

\[
-U_4/2=
\frac{AC(B^2+D^2)+BD(A^2+C^2)}{(1+ABCD)^2}.
\]

Formal repeated labels are retained as empty arcs. Differentiating this last rational expression in the cut arc proves its comparison with the edge-deleted tree. This is a structural calculation, not a finite-graph scan.

One preliminary route attempted to mimic the sparse forest precision/source-charge proof. Let Q_r be the periodic precision matrix with diagonal `1 + sum_{incident e} r_e^2/(1-r_e^2)` and neighboring off-diagonal `-r_e/(1-r_e^2)`. For a pure cycle, direct substitution of the two-arc correlation into this tridiagonal operator gives

\[
G=\kappa Q_t^{-1},\qquad
c=\kappa Q_{t^2}^{-1}+\beta\mathbf1\mathbf1^T,
\qquad
\kappa=\frac{1-P}{1+P},\quad
\beta=\frac{2P}{(1+P)^2}.
\]

The second formula follows by squaring the first two-arc correlation: `A^2+B^2+2P`, and applying the same cyclic kernel formula with edge parameters `t_e^2`. Thus with `Q=Q_{t^2}`, `h=Q 1`, and `D=1^T Q 1`, Sherman–Morrison gives the development identity

\[
c^{-1}=\kappa^{-1}
\left[Q-\frac{\beta}{\kappa+\beta D}hh^T\right].
\]

Here `h_i = (d_{i-1}+d_i)/2 > 0` and `D = sum_e d_e`, where `d_e=(1-t_e^2)/(1+t_e^2)`. Although the first periodic term has a positive source-charge decomposition analogous to LF, the displayed rank-one subtraction obstructs simply transplanting the forest charge proof. This development did not prove that the actual `c^{-1}s` is nonnegative, did not disprove that sign, and did not establish a sharp raw precision-energy comparison. These formulas are retained as a possible next calculation, not used as premises of the reviewed theorem requested below.

A fixed arbitrary cycle edge also fails as a straightforward pointwise response comparison: for two vertices across that edge, the remaining tree path can have arbitrarily small correlation while the original edge response stays positive. Consequently replacing the full cycle by one prescribed tree does not give a cycle-length-uniform source comparison. No claim that all inverse covariance matrices are ordered was made.

## Successful two-cut mechanism

Manuscript: [batch12-linear-unicyclic-budget.md](../work/batch12-linear-unicyclic-budget.md), UC1–UC23.

Give a cycle edge intrinsic length `-log(t_e)`. Choose two edges containing antipodal interior points, or choose a single edge twice if it already occupies at least half the circumference. Any arc containing both selected edges has at least half the total length. This elementary metric fact yields

\[
G_H\le\frac{G_{T1}+G_{T2}}{1+P}
\]

entrywise. The exact cyclic quartet formula separately proves `K_H >= K_Tj` before any source normalization. Bridge factorization extends this comparison to source positions anywhere in arbitrary attached trees, including repeated positions and multiple branches. The proof uses the exact 4+0, 3+1 and 2+2 bridge formulas, rather than a theorem about scalar observation posteriors.

The forest energy then gives, for any nonnegative a,

\[
\left(\sum_i a_iF_i^2\right)^2
\le\frac{32}{(1+P)^4}K_H
\sum_{ij}a_i a_jG_{ij}^2.
\]

The universal constant 32 survives a disconnected union of tree and unicyclic components by Cauchy–Schwarz, with no component-count loss. Source-free components contribute zero and are never normalized separately. Division by the actual original `C_H^2` only at the end gives `O <= 32 delta` for every observer subset.

The coordinator then pointed out that any finite uniform constant can pay a sufficiently weak fixed logistic strength; maintaining the earlier arbitrary choice one third is not essential for this structural test class. At the new fixed strength one sixth, VO gives

\[
\operatorname{Cov}(f,g\mid Y=y)\le-\delta/9,
\qquad
\frac{121}{5184}\,O\le b_{1/6}^2\le O/36
\]

for the optimizing aligned direction when `O > 0`, with the zero case stated separately. This retains a fixed fraction of the optimal linear signal. A reverse comparison `O >= c delta` on the full unicyclic class was not proved, and no claim at strength one third throughout that class was made.

## External routing and review boundary

After the initial independent cycle formulas were reported, the coordinator supplied summary-only routing to peer 3.3.4 batch25: triangle cactus replacement, uniform square response budget, and a subdivision of a Curie–Weiss core with zero internal sources. Those peer proofs were not adopted in the new argument. Their summary scopes were used only to avoid spending on already claimed special classes. The present result allows arbitrary heterogeneous cycle length and arbitrary active source and observer positions, as well as arbitrary attached trees.

The coordinator subsequently reported a newly inspected general M4 proof from the preceding Defect unit. That proof has not been used here. The cycle comparison in UC9–UC14 is fully derived in the new manuscript. The original positive-source, parity and first-root facts inside the accepted VO input retain their prior provenance; this batch does not introduce an additional literature theorem.

The developer supplied the new cycle, bridge-reduction, cover and budget calculations. The coordinator's later suggestion of a smaller fixed channel strength is a disclosed development contribution, not an independent review. No model sweep, repeated posterior-FKG face test, old path calibration or numerical experiment was performed. All significant new claims are to receive a full nonparticipant review before adoption; this note does not preempt its result.

The unresolved main-model gap is a comparison uniform over many interacting cycles in a connected component, or another mechanism controlling the same obstacle energy in the full critical cubic state. Applying the two-cut argument repeatedly without tracking its accumulating constants would not solve that problem.

## UC freeze and independent-review handoff

The complete mathematical freeze sent to the coordinator is `39c6a7c5241220fefe7a78fd5077d1fd41f9b95214368ea569cae6dc8b7d34d5`, covering UC1–UC23 and Sections 1–8. The developer read the full completed manuscript before circulation. This caught and repaired a displayed missing addition sign between the two numerator terms of UC10; the cut-selection paragraph was also clarified by explicitly locating the complementary arc inside one gap. Both were pre-circulation edits. No mathematical bytes have changed after this freeze.

The coordinator assigned the thermal contributor a full nonparticipant review after that contributor freezes its separately developed articulation theorem. The latter theorem is not an input to UC. The coordinator also reported an independently developed response-cover transfer and an obstruction to uniformly bounded physical forest covers of the full critical lattice. Those reports are not premises of the frozen UC proof. The linear contributor remains available for an independent review of the spatial branch's next frozen result.

## A new obstruction to an anchored block-gluing shortcut

The following development calculation was made after UC froze. It is not an input to UC and has not yet received its own full nonparticipant review. Its purpose is to record precisely why one natural attempt to extend the budget through many articulation points does not work as stated.

Let two free zero-field graphs L and R share only a vertex v. Split any original source weight at v nonnegatively between their source fields `X_L` and `X_R`, so `X=X_L+X_R`. Write `eta=sigma_v`. Given eta, the two sides are independent. Spin-flip symmetry gives the representation

\[
X_L=\eta Y_L,\qquad X_R=\eta Y_R,
\]

where eta is fair and independent of the independent random variables Y_L,Y_R. Define `mu_b=E Y_b=E(X_b sigma_v) >= 0`, `mu=mu_L+mu_R=F_v`, and `Z_b=Y_b-mu_b`. The effective source on L is `X_L + mu_R sigma_v`, and symmetrically on R. Its response at every vertex of that block is exactly the response of the full original source X in the glued graph.

For a centered Z with variance v, third moment gamma and fourth cumulant kappa_4(Z), direct expansion of the symmetric field `eta(mu+Z)` gives

\[
K(\eta(\mu+Z))
=\mu^4-2\mu\,E Z^3-\tfrac12\kappa_4(Z).
\]

Independence of Z_L,Z_R therefore proves the exact identity

\[
K_H=K_{L,\mathrm{eff}}+K_{R,\mathrm{eff}}-F_v^4.
\]

The overlap covariance has cross block entries `c_ij=c_iv c_vj`. Writing its quadratic form by the two Schur complements at v gives, for every vector p,

\[
p^Tc_H^{-1}p
=p_L^Tc_L^{-1}p_L+p_R^Tc_R^{-1}p_R-p_v^2.
\]

In particular p=F^2 has `p_v^2=F_v^4`, the same subtraction as the exact fourth-deficit identity. A tempting induction would ask for a uniform anchored block inequality

\[
\mathcal E-F_v^4\le M(K-F_v^4),\qquad
\mathcal E=p^Tc^{-1}p,
\]

so the counterterm could be removed before adding blocks. This inequality is false for every fixed finite M, already on a single edge with a physical nonnegative source.

Indeed, take edge parameter `0<t<1`, source weights `w_v=1` and `w_u=epsilon>0`, and retain the full two-vertex observer set. Then `F_v=1+t epsilon`. The exact two-vertex source polynomial and the accepted LF edge correction give

\[
K-F_v^4
=4t(1-t^2)\varepsilon^3+(1-t^4)\varepsilon^4,
\]

\[
\mathcal E-K
=\frac{4t^2(1-t^2)}{1+t^2}\varepsilon^2.
\]

Both differences are nonnegative, but

\[
\frac{\mathcal E-F_v^4}{K-F_v^4}
\sim \frac{t}{1+t^2}\,\varepsilon^{-1}
\longrightarrow\infty
\qquad(\varepsilon\downarrow0).
\]

This is also an obstruction to replacing E by the optimized obstacle energy: LF's positive charge gives `O_p=min_{z>=p} z^T c^{-1}z=E` on this physical two-vertex tree. Dividing all terms by the original `C^2` leaves the ratio unchanged, so the same failure holds for the proposed normalized inequality `O-s_v^2 <= M(delta-s_v^2)`.

The calculation does not contradict the unanchored forest budget, the dominant-source weak-channel sign, the new unicyclic budget, or any positive-time thermal articulation result. It rules out this particular constant-coefficient anchored induction. An obstacle gluing argument that allows its articulation value to move above the physical p_v, or another mechanism retaining cross-block compensation, remains possible. No claim of impossibility for a uniform cactus or general-graph budget follows from this example.

## AO self-contained manuscript and freeze

After receiving the completed formula announcement, the coordinator requested a separate proof so that this failed induction would be reusable after independent review. The result is [batch12-linear-articulation-obstruction.md](../work/batch12-linear-articulation-obstruction.md), AO1–AO16 and Sections 1–5, mathematical freeze `7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0`.

The manuscript proves the source splitting and conditional factorization, both raw gluing identities, the exact two-spin source and obstacle polynomial, and the original normalized divergence. It explicitly observes that the effective sources are independent of the arbitrary allocation of the original weight at v between the two sides. It treats observer subsets containing v, including a side with no other observed vertex, and never divides by an effective block variance. The raw precision identity is not silently minimized separately over incompatible articulation values.

The coordinator received only the earlier result announcement, supplied no proof steps, and will perform the full nonparticipant review. The manuscript was read in full before freezing. No numerical experiment or extra graph family was introduced. The UC mathematical freeze remains unchanged.

## Completed independent reviews and final author binding

The pending-review descriptions above are chronological records. Both new linear manuscripts have now received complete nonparticipant reviews, and the full review texts were read by the developer:

| Mathematical manuscript | Unchanged mathematical SHA256 | Complete review | Review SHA256 and verdict |
| --- | --- | --- | --- |
| UC1–UC23, Sections 1–8 | `39c6a7c5241220fefe7a78fd5077d1fd41f9b95214368ea569cae6dc8b7d34d5` | [Thermal contributor's unicyclic review](batch12-linear-unicyclic-review.md) | `a118b2d94a2586a4a41dba0093e102ebb95d8e53a0181527ac2204f5e88c7d01`; PASS, no changes requested |
| AO1–AO16, Sections 1–5 | `7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0` | [Root's articulation review](batch12-linear-articulation-review.md) | `055653f7c92cdc94967c988862d13dc3c96e440b9e37b8c9dbf3d10ac58c0baa`; PASS, no changes requested |

The UC review independently reconstructs the heterogeneous cycle quartet and derivative, the exhaustive attached-tree reduction, one simultaneous pair of cuts including the repeated-cut case, the original source normalization, disconnected assembly and fixed one-sixth channel constants. The thermal reviewer discloses having developed the older B11 bridge identity; its reuse is checked, without counting that background as a newly independent proof. The reviewer did not participate in the new cycle, cut or budget argument. Root's AO review independently reconstructs the split-independent effective sources, both exact identities, the two-spin inactive obstacle and the normalized divergent ratio.

No mathematical bytes changed in response to these reviews. The retained statements remain finite-model results and a specific anchored-induction obstruction, respectively. Neither review adds a many-cycle, infinite-critical or conformal-limit assertion.

## Complete nonparticipant reviews supplied to the spatial branch

After freezing both linear manuscripts, the developer was assigned the two independently developed spatial manuscripts. No formation steps for either proof were supplied. Both were read in full after their respective freezes; the new arguments and boundary cases were independently reconstructed. The completed reviews are:

| Reviewed manuscript | Frozen mathematical SHA256 | Scope and review |
| --- | --- | --- |
| [Actual reflected flux](../work/batch12-spatial-reflected-flux.md) | `f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08` | RF1–RF21, Sections 1–7; [complete review](batch12-spatial-reflected-flux-review.md), SHA256 `885d4ccc0cda34e47e73dfb6bdbb5f226acf798d835706b715d33471a201a4db`; PASS |
| [Spectral endpoint calibration](../work/batch12-spatial-spectral-endpoint.md) | `c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21` | SC1–SC25, Sections 1–9; [complete review](batch12-spatial-spectral-endpoint-review.md), SHA256 `9ec23b336d2222d0d353d146329417af116a64b57c24cb0321422589c7b9e374`; PASS |

The RF review checks the original ordered internal-edge sum, the reflection-plane \(q(0)=1\) terms, the positive quadratic spectral repair for off-axis differences, both implications and every scale quantifier. The peer logarithmic bubble theorem is checked only in its used scope and keeps its original attribution. The SC review checks both covariance reflection forms, the exact asymptotic coefficient, the native reflected functional, and the Gaussian sign extension at the law level, including site-plane overlap, association, full finite-pattern support and the limited Fourier conclusion. Its auxiliary laws are not identified with the original nearest-neighbor Ising Gibbs law.

Primary versions and exact archived peer identifiers are recorded in those reviews. Accepted B11 results were inspected for their current uses, without rerunning old checkers or manufacturing new review votes. The spatial mathematical manuscripts were not edited. The final self-read of the new review files repaired only Markdown/LaTeX escape formatting before their hashes above were announced; this did not alter either mathematical verdict or reviewed object.
