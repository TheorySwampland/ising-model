# Pairing symmetry retains direct intersection of the marked odd components

Date: 2026-10-06. This note resolves the finite comparison left open in [native-geometry.md](native-geometry.md). It proves a stronger assertion than the inherited odd-union comparison: after the three source pairings are weighted by their original current partition functions, intersection of the two **individual marked odd components** retains at least two thirds of physical union meeting. The constant is sharp on a fixed total-current fiber. No positive critical meeting estimate is claimed.

The key is a reversible path switch outside the entire marked odd component of one color. Preserving that component makes the inverse recoverable; simply transferring the other marked component between colors would not do so.

## Finite fiber theorem

Let `M` be a finite undirected multigraph of distinguishable links. Let `a,b,c,d` be four distinct marked vertices. Assume that

\[
\partial M=\{a,b,c,d\}
\]

and that all four marks lie in one component of M. Components containing no marks are allowed. For each `i in {b,c,d}`, color every link red or blue, subject to red boundary `{a,i}` and blue boundary the complementary pair. Write `F_i` for that coloring fiber.

Fix a grouping of parallel links into original edges, as when M is formed by distinguishing the copies of each edge in a total current. For a coloring, collapse copies belonging to the same original edge to their red and blue multiplicities. Write `eta_R` and `eta_B` for the original edges with odd red and odd blue multiplicity. The marked components are

\[
R_i=C_{\eta_R}(a),\qquad
B_i=C_{\eta_B}(j),
\]

where `{j,k}={b,c,d}\setminus\{i\}`. Each contains both marks of its own color by the even-number-of-odd-vertices property of a connected component. The definition of `B_i` is independent of the choice between j and k. All components include their marked vertex even when no edge is incident.

Every fiber has the same cardinality

\[
N=2^{|E(M)|-|V(M)|+k(M)},
\tag{1}
\]

where isolated vertices are included in `k(M)`. The empty-red-boundary fiber `F_empty` has the same cardinality. The incidence map over `F_2` has image equal to the vertex subsets of even cardinality in every M-component and rank `|V(M)|-k(M)`; this proves (1). Equivalently, freely choose the nontree link colors in a spanning forest and solve the tree colors from the leaves.

**Theorem 1.** Under these assumptions,

\[
\boxed{
\sum_{i\in\{b,c,d\}}
 \#\{\omega\in F_i:R_i\cap B_i\ne\varnothing\}
 \ge 2N.
}
\tag{2}
\]

Consequently the same lower bound holds when odd components are replaced by components of the full red and blue supports. Both sums are at most `3N`.

### Proof by a common-target injection

Call a coloring in `F_i` bad if `R_i` and `B_i` are disjoint. For a bad coloring set `B=B_i`. Because `R_i` contains an a-to-i path in its odd graph and avoids B, the fixed total multigraph `M\V(B)` contains an a-to-i path.

Before considering any coloring, order all simple paths of distinguishable links in M, with a deterministic tie rule. Let

\[
P=P(M,B,a,i)
\]

be the first a-to-i path that avoids every vertex of B. This path depends only on the fixed multigraph, the preserved vertex set B, and the two indicated endpoints. In particular, it is not defined by the changing red support. A simple path uses at most one link from any original edge.

Switch the color of every link in P. Call the resulting coloring `T(omega)`. Its red boundary is empty and its blue boundary is `{a,b,c,d}`, so it lies in the common target `F_empty`.

The blue odd component B remains **exactly unchanged**. The path avoids all vertices of B, so no original edge incident to B has its blue parity changed. Internal blue-odd connections in B remain present, and every original edge crossing from B to its complement remains blue-even. Thus B is still a complete blue-odd component after switching, containing j and k and containing neither a nor i.

Every component of the new blue odd graph contains an even number of its four odd-degree vertices. Since j and k are already together in B and a lies outside B, the blue odd component containing a must also contain i. It contains neither j nor k. Therefore the target coloring itself determines:

* i, as the unique other marked vertex in the blue odd component of a;
* B, as the blue odd component containing either of the remaining two marks;
* P, by the fixed rule `P(M,B,a,i)`.

Switching P again recovers the original coloring. Thus T is injective on the **disjoint union** of the three bad fibers, including between different pairing labels. Their total cardinality is at most `|F_empty|=N`. Since the original three fibers have `3N` elements, at least `2N` are good, proving (2). Full support components contain their corresponding odd components, giving the support assertion. ∎

The proof only uses vertex sets of components; parallel-link labels enter the deterministic path rule and make the color switch an exact bijection onto its image. It never assumes that the total-odd graph is connected, that a union connection is a direct intersection, or that a blue component is recoverable after arbitrary component recoloring.

### A retained remainder

For distinct marks, the image of T consists only of target colorings in which the four blue odd sources occupy two different components, two in each. If `H_4` is the number of colorings in `F_empty` whose blue odd graph connects all four marks, the proof actually gives

\[
\sum_i\#\{R_i\cap B_i\ne\varnothing\}\ge2N+H_4.
\tag{3}
\]

No surjectivity onto the remaining target colorings is asserted. The uniform constant in (2) requires no estimate of `H_4`.

### Repeated marks

The three pairing labels must remain formal when some marked vertices coincide. Suppose two marked occurrences occupy the same vertex. Exactly two of the three formal pairings place those two occurrences in different colors. In each such channel the marked red and blue components contain that common vertex, hence intersect for every coloring. The two endpoints of either color belong to its marked odd component whenever distinct, and a repeated source is retained as a marked vertex even though it cancels from the parity boundary.

When all marks lie in one M-component, the three feasible incidence fibers still all have cardinality N. Thus (2) holds for repeated labels as well. If multiple repetitions make all three channels successful, the bound only improves. The stronger remainder (3) is not needed for these cases.

## Sharpness and the fixed-channel distinction

Take four distinct marks b,a,c,d in that order along a path. Use a single total link on the tail `ba`, a single total link on the tail `cd`, and replace every edge of the L-edge corridor `ac` by two distinguishable parallel links. This can be realized by a nearest-neighbor path in the cubic lattice with multiplicity two on the middle corridor. The total boundary is `{a,b,c,d}` and

\[
N=2^L.
\]

In the aligned channel `ab|cd`, both colors have even parity on every corridor edge, so neither odd marked component enters the corridor. The two odd marked components are disjoint in all N allocations. In each crossing channel, every corridor edge has one red and one blue link; the two marked odd components overlap along the corridor in all N allocations. Thus the sum in (2) is exactly `2N` for every `L>=1`.

For full support components, the aligned channel has independent corridor choices “both red” or “both blue.” Its marked red prefix and blue suffix meet exactly for the `L+1` strings

\[
R^r B^{L-r},\qquad 0\le r\le L.
\]

The full-support three-fiber intersection fraction is therefore

\[
\frac{2N+(L+1)}{3N}
 =\frac23+\frac{L+1}{3\,2^L}\longrightarrow\frac23.
\tag{4}
\]

Hence no larger graph-uniform constant can replace `2/3` in either the odd or support theorem. This is fixed-fiber sharpness, not a claim of sharpness after summing every total current at one finite coupling and every diffuse source tuple.

The later [fully averaged path construction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-saturation-heterogeneity.md#3-a-native-path-computation-and-fully-source-averaged-sharpness), inspected at commit `52f0157c128abeb6454e63df2eb7f0e2f3dd578a`, strengthens the sharpness statement for the **odd-component** theorem. On an \(m\)-vertex path with unit source at every vertex and \(\tanh K_m=1-m^{-3}\), the complete original source law approaches uniform independent endpoints, the physical defect tends to one, and the interval-intersection probability tends to \(2/3\). The research lead and native-geometry reviewer checked this finite-model argument analytically without rerunning its checks. The coupling varies with \(m\); this is neither a fixed-temperature cubic sharpness result nor a full-support-component sharpness result. The precise provenance and the companion seed-amplification obstruction are recorded in [the eighth-batch comparison](research-direction.md#eighth-research-batch).

The fixed-channel exponential loss in [native-intersection-review.md](native-intersection-review.md) remains valid. The new theorem shows exactly why that loss cannot be carried through the complete three-pairing average.

## Original current weights

Let H be a finite free zero-field ferromagnetic Ising graph with finite nonnegative couplings `K_e`, and let

\[
W(n)=\prod_e\frac{K_e^{n_e}}{n_e!},\qquad
Z=\sum_{\partial n=\varnothing}W(n).
\]

For four formal source labels define the raw odd-intersection contribution

\[
J_{ab\mid cd}
 =Z^{-2}\sum_{\substack{\partial n_1=a\triangle b\\
                         \partial n_2=c\triangle d}}
 W(n_1)W(n_2)
 \mathbf1\{C_{\eta(n_1)}(a)\cap C_{\eta(n_2)}(c)\ne\varnothing\},
\tag{5}
\]

where `eta(n)={e:n_e odd}`. Source labels are kept as marks when repetitions cancel. If the two pair partition functions are positive, (5) equals `G(a,b)G(c,d)` times the conditional odd-component intersection probability. The raw sum is also well-defined when a pair partition function vanishes.

Let

\[
D(a,b,c,d)=-u_4(a,b,c,d)\ge0.
\]

The standard physical four-Ursell identity is

\[
Z^{-2}\sum_{\partial n_1=a\triangle b,\,
             \partial n_2=c\triangle d}
 W(n_1)W(n_2)
 \mathbf1\{a\leftrightarrow c\text{ in }\operatorname{supp}(n_1+n_2)\}
 =\frac12D(a,b,c,d).
\tag{6}
\]

**Corollary 2.** Including repeated marks,

\[
\boxed{
D(a,b,c,d)\le
 J_{ab\mid cd}+J_{ac\mid bd}+J_{ad\mid bc}
 \le\frac32D(a,b,c,d).
}
\tag{7}
\]

**Proof.** Fix a total current `n=n_1+n_2` and distinguish its edge copies. Every link coloring has common factor W(n). A color count split contributes exactly `W(n_1)W(n_2)`, because its number of distinguishable colorings is `prod_e binom(n_e,n_1(e))`.

If the four marks are not all in one total-support component, all three intersection contributions vanish: each individual marked component contains both marks of its own color, so an intersection would connect all four in the total support. On a connected marked total, every physical source-pair fiber has N(n) elements and Theorem 1 gives between `2N(n)` and `3N(n)` odd-intersection colorings in the three channels. Summing the common nonnegative factor W(n) over total currents gives between twice and three times the raw physical contribution in any one channel. Equation (6) identifies this contribution as D/2 and proves (7). Absolute convergence of the finite current partition sums justifies grouping. Zero couplings can be deleted, or handled by finite-volume continuity. ∎

No assertion that the three separately normalized source experiments have equal probability is used. The comparison is made in equal **raw** allocation fibers before multiplication by the original pair partition functions.

## One physical source

For `w_x>=0`, not identically zero, put

\[
M_w=\sum_xw_x\sigma_x,\quad
V=\mathbb E M_w^2,\quad
\delta_w=\frac{3V^2-\mathbb E M_w^4}{2V^2}.
\]

Draw two ordered endpoint pairs independently with probabilities

\[
P(a,b)=\frac{w_aw_bG(a,b)}V,
\]

and then draw independent currents with the corresponding source sets. Define

\[
\theta_{\mathrm{odd,int}}
 =P\bigl(C_{\eta(n_1)}(a)\cap C_{\eta(n_2)}(c)\ne\varnothing\bigr),
\]

and define `theta_support,int` using individual full-current components. Let `theta_odd,union` be the inherited event that a and c connect in `eta(n_1) union eta(n_2)`.

Contract (7) with `w_aw_bw_cw_d`. Relabeling formal marks makes its three left contractions equal to `V^2 theta_odd,int`. The D contraction is `3V^2-E M_w^4=2V^2 delta_w`. Therefore

\[
\boxed{
\frac23\delta_w\le\theta_{\mathrm{odd,int}}
 \le\min\{\theta_{\mathrm{support,int}},\theta_{\mathrm{odd,union}}\}
 \le\delta_w.
}
\tag{8}
\]

The last upper bound holds separately for each intermediate observable; no ordering between support intersection and odd-union meeting is required. Every actual odd intersection supplies a support intersection and an odd-union connection, and either intermediate event supplies physical union meeting.

Equivalently, the unnormalized direct odd-intersection mass `M_odd=V^2 theta_odd,int` satisfies

\[
\boxed{2M_{\mathrm{odd}}\le-\kappa_4(M_w)\le3M_{\mathrm{odd}}.}
\tag{8a}
\]

The odd marginals in this experiment have the standard finite high-temperature weights `prod_e (tanh K_e)^{eta_e}` at their prescribed source sets. Thus the equivalent witness in (8) uses two independent sourced parity graphs with their original endpoint distribution. Even-current decorations and alternating chains of unmarked components are unnecessary for retaining a fixed fraction of the physical fourth defect after the full source average.

This is a reduction of the non-Gaussianity witness, not a positive estimate for it. In particular, the abstract rare-overlap example in the companion note still warns that one-point occupations and a divergent mean overlap do not by themselves give the required intersection lower bound.

## Exact critical state

Use the specified critical infinite-volume free Ising state on `Z^3`. Let `w_{N,x}=f(x/N)` with one nonzero nonnegative compactly supported smooth f, and fix a sufficiently large N that this lattice source is nonzero. Approximate the state by free outer boxes `Lambda_R` containing the source. Let `delta_{N,R}` and `theta_{N,R}` denote the finite physical defect and the direct odd-component intersection witness in (8).

At fixed N, the required finite spin moments converge through the defining free exhaustion and the source variance stays positive. Thus `delta_{N,R}->delta_N`, and (8) gives

\[
\boxed{
\frac23\delta_N\le
 \liminf_{R\to\infty}\theta_{N,R}
 \le\limsup_{R\to\infty}\theta_{N,R}
 \le\delta_N.
}
\tag{9}
\]

No infinite-volume current-connectivity limit or interchange of N and R is needed for (9). This remains a finite-exhaustion fallback using only the moment limit.

### Passage to actual infinite currents

Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.2, footnote 3 and the paragraph containing equations (3.10)–(3.11), give finite-source free-current weak limits on `Z^d` and absence of infinite positive-current paths in the union of two such currents for `beta<=beta_c`. The critical assertion uses the cited continuity theorem; it is an auxiliary current fact valid for the present nearest-neighbor model, not an import of the paper's four-dimensional Gaussian limit. On the locally finite cubic lattice this absence implies that every full union component is finite almost surely, by the infinite-path criterion for an infinite locally finite connected graph.

Here is the additional no-escape argument needed to use that input. Fix one endpoint tuple `(a,b,c,d)` and let `P_R` be the two-current free-box law and P its infinite-volume weak limit. Let A be direct intersection of the two marked odd components. For a centered cube `B_r` whose interior contains the four marks, let `A_r` be the event that the two marked odd components restricted to edges inside `B_r` intersect. Let `E_r` be the event that a or c connects to `partial B_r` in the full support of `n_1+n_2`, using only edges in `B_r`. These are cylinder events for fixed r.

For either the finite-box law with a sufficiently large box or the infinite law,

\[
0\le P(A)-P(A_r)\le P(E_r),
\qquad
0\le P_R(A)-P_R(A_r)\le P_R(E_r).
\tag{10}
\]

Indeed, if neither marked union component reaches the boundary, both individual odd marked components are wholly contained in `B_r`, so their intersection is already detected by `A_r`. Local weak convergence gives `P_R(A_r)->P(A_r)` and `P_R(E_r)->P(E_r)`. Finiteness of the marked union components gives `P(E_r)->0` as `r->infinity`. Hence

\[
\limsup_{R\to\infty}|P_R(A)-P(A)|
 \le2P(E_r)\longrightarrow0.
\tag{11}
\]

This proves convergence of the nonlocal event rather than inferring it from weak convergence alone. The same argument covers marked support intersection, odd-union meeting and physical union meeting. Repeated marks cause no difficulty because marked singleton components are retained.

At fixed N, the endpoint mixture has finitely many tuples, its weights converge by spin-correlation convergence, and `V_{N,R}->V_N>0`. Summing the just-proved convergence over those tuples yields a well-defined actual infinite-state witness `theta_N` and

\[
\boxed{
\theta_{N,R}\longrightarrow\theta_N,
\qquad
\frac23\delta_N\le\theta_N\le\delta_N.
}
\tag{12}
\]

All limits here keep N and its finite source fixed while sending the outer volume to infinity; r then tends to infinity in the comparison estimate. No uniform escape radius in N and no exchange of these limits is claimed. A scale-uniform positive lower bound for the actual direct odd intersection is therefore equivalent, up to universal constants, to a scale-uniform positive physical fourth defect in the specified critical free state. That lower bound is not supplied here. Pure-power normalization, full field convergence and conformal covariance remain separate missing requirements.

## Proof review and provenance

The common-target injection was found independently by the parent native-geometry calculation and by a delegated counterexample branch. The [proof-branch review](native-pairing-proof-review.md) and [counterexample-branch review](native-pairing-counterexample.md) checked the inversion, parallel links, repeated marks, odd-component strengthening and doubled-corridor sharpness. A [further independent review](native-pairing-review.md) reconstructed the injection before reading this draft and verified the complete note, including the actual infinite-current passage (10)–(12) and its primary input. No mathematical gap was found in these reviews. No finite enumeration, Monte Carlo calculation or critical fit is used as proof.

The external inputs are the standard finite current representation and four-Ursell switching identity, and, for (10)–(12), the finite-source weak-limit and no-infinite-positive-path facts specified above, all with locators in M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4). The fiber theorem itself is the explicit incidence count and injection above. The prior [odd-union note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/parity-core-source-comparison.md) supplies the inherited notation and source convention, not the new individual-component assertion. No literature-priority claim, formal certification or raw-cumulant coupling monotonicity is invoked.
