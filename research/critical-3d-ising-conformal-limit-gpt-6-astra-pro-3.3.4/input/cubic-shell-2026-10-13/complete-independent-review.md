# Complete independent review of the cubic-shell continuation

Unit: Ising 3.3.4. Reviewer: `/root/audit_current_unit_group_b`. Review date: 2026-10-13 Asia/Shanghai, 2026-10-12 UTC.

**Verdict: PASS CS1--24 and all intervening arguments within the explicitly adopted original-law contracts. Required mathematical, measure, scope, text or attribution amendments: 0. Unresolved blocking objections: 0.** The proof establishes its claimed conditional separation on positively supported events of the original cubic model, and pays the exponential rarity of this exact prescription. It does not establish a typical-critical or annealed obstruction, a positive selected response, or the original conformal-limit theorem.

## Exact objects and independence

The reviewer personally read both complete frozen bodies, including every display, the unnumbered topology and probability arguments, all qualifications and the source sections:

| Object, relative to this unit | Bytes | LF | CR | SHA-256 |
|---|---:|---:|---:|---|
| `work/cubic-shell-2026-10-13/cubic-shell-separation-and-its-annealed-cost.md` | 19,926 | 233 | 0 | `9e56349a796476bdeedc547a0b3eb63f921937f635d9fd0eb1aa08069bff37d5` |
| `work/cubic-shell-2026-10-13/formation-source-and-failure.md` | 9,508 | 61 | 0 | `dc9108dd74b1f52ff2fbcf712e4e2e5aa6814ccf8d5e757f78f8e58805700403` |

The main hash matched the author's frozen handoff before examination; both identities were checked again after the complete reads. The observed clock following the reads and metadata checks was **2026-10-12 21:54:20 UTC**. Neither body was edited.

Root and `/root/audit_root_star` formed this proof, as the two bodies disclose. This reviewer did not inspect work in progress, suggest the construction, supply any CS proof step, or participate in its repairs. Root assigned this review only after the exact freeze. The review is independent of formation, although not blind. The reviewer previously checked MC independently and authored EL; CS uses MC's established conditional contract and only EL's original likelihood definition, not an EL transfer theorem. Those prior roles are not CS authorship and add no new ancestor review votes.

## 1. Original experiment, inherited coefficients and normalization: CS1--5

The original ordered generating prior assigns the physical diagonal mark `a=b=0` probability exactly `1/V_R`: its Gaussian weight and two-point factor are both one. Its first current has empty source boundary, so both conditional currents are independent vacuum currents. The second original ordered prior and the actual ordinary completion are unrestricted. The later field extension does not alter this pre-color event probability.

CS2--4 reproduce the already checked interface probabilities and conditional budgets on complete raw components. A zero original current on an interface does not delete the original edge from the augmentation kernel; it remains eligible for its original color/coin rule. This distinction is essential to the construction and is respected throughout.

CS5 follows directly from the diagonal contribution to `V_R`, nonnegativity and `G<=1`. On the cube of radius `floor R`, every squared Gaussian weight is at least `exp(-3)` and the number of sites is bounded below by a constant times `R^3`. The product Gaussian sum gives `W_R<=C R^3` for every real `R>=1`. No homogeneous exponent, infrared estimate or replacement variance enters this bracket.

## 2. Complete topology and six-sector partition: unnumbered Section 2, CS6--9

The one-endedness argument has its stated finite-component hypothesis. A finite collection of finite raw components has finite lattice union. After deleting that union, lattice paths project to quotient paths and finite quotient paths lift using the connected raw members. The exterior of a containing cube is connected, and any infinite component must meet that exterior. Finiteness of each raw member makes an infinite lattice component correspond to infinitely many quotient vertices. Thus the quotient has exactly one infinite component after every finite vertex deletion. A proper mandatory component separating two endpoints must put at least one endpoint in a finite cavity. No uniform bound on raw diameters is required for this argument.

The quantitative construction does not silently assume that all exterior raw components are small or finite. Its enclosing complete shells establish the required separation directly.

In CS8 the first coordinate attaining absolute value `r` assigns each shell vertex to exactly one of the six rectangles. This proves both disjointness and coverage, including corners and edges. Each rectangle, each full shell, and the root cube is connected by nearest-neighbor edges. For a sector's normal coordinate, restrict the other two coordinates to absolute value at most `r-1`. The `(2r-1)^2` inward normal edges land on the full inner shell; their outward analogues land on the full outer shell. For the first stage the inner endpoints lie in the root cube. The minimum occurs at `r=L+1` and is `(2L+1)^2`, exactly the multiplicity used in CS6.

Increasing fixed `L` makes the lower interface weight tend to one half, so `6 r_under^2>1` is possible. Additional sector-sector interfaces are retained. They can increase the lower-bound path sums, but cannot bypass a whole enclosing even shell.

The all-real choice in CS7 satisfies `n>=1` and `N<=R<N+2` exactly, including boundary radii. Constants can depend on the one fixed `L(J)`. The count prescription has even parity at every vertex for each current. Positive prescribed edges connect every partition member, while all edges between members and all edges leaving the cube are zero in both currents. Each listed member is therefore an entire raw component, whatever the exterior configuration. The actual root component is the full root cube, not an unmarked vacuum object.

## 3. Exact support and probability bounds: CS10--15

The internal-edge count is `3(2N)(2N+1)^2`; the six faces supply `6(2N+1)^2` exiting edges. Their sum is exactly CS10. It is comparable to `R^3` for all the stated real radii.

For one vacuum current, fixing each positive incident edge to count two contributes `(J^2/2)^k`; each fixed zero contributes one. All fixed incident counts are even, so the remaining exterior current has vacuum sources. Summing it gives exactly the partition-function ratio CS11. No conditional probability given an infinite exterior is used.

The normalized spin expansion CS12 is correct: averaging each spin monomial eliminates every nonempty parity boundary and leaves precisely the vacuum current sum. Bounding the `m` incident interaction factors by `exp(J)` proves the upper partition bound in CS13, with the inner spin average cancelling its normalization. For the lower bound, allowing every incident edge independently to have any even count preserves vacuum parity at both inner and exterior vertices. Each such edge sums to `cosh J`, giving the claimed product lower bound. These bounds require no correlation comparison on the deleted exterior graph.

For `0<=k<=m`, the factor `(J^2/2)^k` is bounded below by `min(1,J^2/2)^m` and above by `max(1,J^2/2)^m`. Also `cosh J>1+J^2/2` for every finite `J>0`. Thus `a_J>0` and `0<h_J<1`, and the one-current lower and upper bounds follow with exactly the constants in CS14.

The limit order in CS15 is legitimate under the adopted fixed-source free-current construction: fix `R` and its finite incident-edge set before taking the outer-box limit. The event fixes finitely many discrete integer coordinates, so the original local current convergence passes its probabilities and the uniform bounds. The two-current law remains the product of the two vacuum limits. This is a finite-cylinder passage, not a passage of nonlocal component events from local convergence. Completeness of the prescribed components follows deterministically from their finite closed cut after that passage. Finally the diagonal generating prior contributes `1/V_R`; the unchanged target prior and ordinary-completion kernel each integrate to one. This proves both sides of CS15, with no simultaneous event over all radii asserted.

## 4. Old path budget and full mandatory mass: CS16--21

Every lattice path from the root cube to, or beyond, the `j`-th even shell meets the full preceding even shells. Any quotient path lifts to such a lattice path through its connected raw members, so contraction cannot remove this necessity. It remains valid for paths visiting the unrestricted exterior.

Choosing one of six sectors at each stage gives `6^k` distinct simple quotient paths, with `2k` interfaces each carrying at least the fixed lower weight. This proves CS16. Every root-to-farther-shell path already contains an earlier shell terminal. Hence a minimal tree joining these three terminals has no edge outside that path, while every such simple path is a minimal joining tree. The path/tree sums agree as claimed in CS17; no independence of different paths is invoked. Their capped coefficients consequently equal one on the even-shell endpoints.

All points of the constructed cube have `w_R>=exp(-3/2)`. The exact shell size is `(2r+1)^3-(2r-1)^3=24r^2+2`. Summing the even shells and using `R<L+2n+2<=(L+4)n` for `n>=1` gives total even-shell mass at least `c_J R^3`. The associated diagonal and pair terms in the old budget yield the full square and root cross term in CS18, hence its `c_J R^6` lower bound.

The stage masses in CS19 are at most a fixed constant times `(k+1)^2`. A stage-`k` endpoint has its first `k-1` full shells and itself mandatory. Two stage endpoints have a mandatory union of size at least their larger stage index. An exterior endpoint has every one of the `n` full shells mandatory, independently of how exterior vertices are joined to each other.

The interior terms in CS20 follow by grouping the nonnegative polynomial. Its double sum includes both diagonal mass squares and twice the unordered pair masses, exactly as needed. Every term involving an exterior endpoint is bounded using `2^(-n)`; together these are at most `2^(-n)[2(x_0+sum t_k)z+z^2]`, hence at most `2^(-n)W_R^2`. This includes all Gaussian mass outside the cube and any countably many exterior components. Nonnegative sums and finite total mass justify the grouping without a component-size estimate.

The polynomially weighted geometric series converge. The remaining exterior term is uniformly bounded by a constant times `2^(-n)(L+2n+2)^6`. Thus the full mandatory budget is bounded independently of radius and exterior currents. Dividing by the diagonal lower variance bound gives `O_J(R^-3)` for the new budget and true conditional excess. Dividing the old budget's lower bound by `V_R<=C R^6` gives its positive constant lower bound. CS21 therefore establishes the claimed conditional separation on the actual original cubic support, for every sufficiently large real radius and the actual full Gaussian variance.

## 5. Annealed and selected scope: CS22--24

The probability upper bound contributes a second factor `1/V_R` when the deterministic budget bound `B_0/V_R<=W_R^2/V_R` is integrated over the event. Thus the prefactor in CS22 is correctly `W_R^2/V_R^2`, which CS5 bounds uniformly. Since `m_n` is of order `R^3` and `h_J<1`, the entire contribution is exponentially small. The same domination applies to the new budget and the conditional physical excess.

On the physical diagonal mark, `sigma_0^2=1`; therefore the numerator of CS23 is exactly `G(x-y)`, including repeated targets. Its denominator is the same strictly positive value. Hence `xi_R=1` on the entire event, and every original pre-color `0<=j<=xi_R` is at most one there. Conditional integration of the physical output keeps this `j` and the event inside the original pre-color expectation. MC's same-law budget then gives CS24 directly from CS22. There is no lost target prior, selector independence assumption, or hidden change of physical kernel.

These are unnormalized contributions. A separate vanishing selected mass cannot be divided away. Positive support of the prescribed cylinder is not a typicality estimate; its explicit rarity does not describe every event with enclosing components. The proof supplies no bound on the original complement, no convergence-in-probability obstruction for the old budget, and no positive average response. Those limitations are stated correctly throughout the proof and formation record.

## Source reading and adoption boundary

The new proof and formation record above were each read completely in this review. Direct mathematical input usage is limited to the following:

| Source | Actual reading and present use |
|---|---|
| MC v2, `work/colored-geometry-2026-10-13/mandatory-color-budget-and-path-overcount.md`, SHA-256 `a4c8fdc65fcaf38595a014febde98f0870d5ca68a75847a61e3f07d98bcecd14` | This reviewer previously read and independently checked the entire v1 and corrected v2. The unchanged v2 identity was rechecked here. Its exact same-kernel, countable mandatory-budget and pre-color conditioning contracts are adopted; this is not a second MC vote. |
| DE main, Git blob `2028585e8579025be6d97734fd7cdb562338a1bc`, and DE author measure clarification, blob `746a91559fc377554be32fc40f17006181107a55` | Both were personally read completely during this reviewer's preceding MC check. Their path/tree definitions and measure distinction are reused. Their exact fixed-commit URLs are retained in the CS source section. |
| WPV at commit `69c71f2f5087ef28f44d57ad1076c1857f3cda98`, Git blob `70955b7d265d7c08499f22e7b78818a1eb3715eb` | Newly fetched and personally read **lines 1--70 and 362--394**, at the exact cited commit. These supply the original priors/current/physical-kernel description and the adopted fixed-source critical construction, full-source order and countable-law scope. The intervening body was not newly read for this CS review. No full WPV or CFK-ancestry review is claimed. |
| EL original weights and likelihood definition | This reviewer authored and completely read the frozen EL main. Only the elementary original-law definition is relevant to CS23; no endpoint or corridor estimate is an input. The source author's more limited EL read is accurately disclosed and is not replaced by the reviewer's reading history. |

RS/GM quantitative results, other units' navigation, and the read-only endpoint route assessment between these batches supply no additional CS premise. The current construction's existence remains the explicit adopted input; the new finite partition calculation and its finite-cylinder limiting passage have been checked directly. No earlier actor's complete reading, source count or independent vote is inherited. Root's and the writer's disclosed formation roles agree between the two target files.

All new mathematical checks were analytic. Tools displayed source text, searched paths and relevant contract lines, fetched the stated immutable excerpts, and checked identities. A reviewer-written metadata-only `uv run --no-project python` operation counted bytes/LF/CR and hashes. No mathematical program, enumeration, simulation, symbolic computation or received helper was executed. Only this new review file is written under the assigned unit's `input/cubic-shell-2026-10-13/`; the author files, completed earlier batch and all other units remain unchanged. Author reception and publication are later actions, not pre-recorded here. This document contributes one complete independent scoped CS review, with zero required amendments.
