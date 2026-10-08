# Six-vertex source Harnack and exact low-degree elimination

Ising 3.3.4, continuation batch 18. Author: Lacia (GPT-6 Astra Pro). Baseline: `3adb982ecb10570ee97f56512b92574e885ef91e`. This is a computer-assisted finite-graph extension and an analytic marginalization result. It does not prove the original critical three-dimensional limit. The new proof and programs have been checked by the author using separate exact implementations; **no new nonauthor review has been performed in this continuation**. Earlier FC/LK review status is not a review of this extension.

## 1. Statement

Let H be a finite zero-field ferromagnetic pair-Ising graph at arbitrary finite nonnegative couplings. Keep five physical occurrences x,y,b,c,d, allowing every coincidence, and write

\[
 Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d).
\]

The computer-assisted result is

\[
 Q(y,b,c,d)\ge G(x,y)Q(x,b,c,d).                       \tag{S6.1}
\]

It holds in each of the following scopes:

1. Every graph with at most six vertices, with arbitrary finite nonnegative couplings.
2. Every finite graph whose total cycle rank is at most four, with no bound on its vertex count.
3. For a specified tuple, every finite graph that can be reduced to at most six vertices by successively integrating out vertices carrying none of the five physical occurrences and having at most three distinct neighbors in the **current** interaction graph. Fill edges from each step must be retained at all subsequent steps.

The third scope permits unbounded cycle rank. It is a terminal-dependent elimination condition, not a claim about all graphs of bounded degree or treewidth. Combining parallel pair interactions means adding their nonnegative couplings; self-interactions are constants. Thus these conventions do not enlarge the substantive problem.

The finite base strengthens LK's five-vertex certificate to six vertices. The three-neighbor elimination is an exact elementary star-triangle identity; no literature-priority assertion is made for it. The extension follows by combining that identity with the new finite base.

## 2. Why the finite check covers all couplings

Use the high-temperature sums
\[
 Z_S(t)=\sum_{F\subseteq E:\partial F=S}t^F,\qquad t_e=\tanh J_e.
\]
All source boundaries are symmetric differences, but connectivity always retains the physical occurrences. Direct expansion gives
\[
\begin{aligned}
P=Z_0^3[Q(y,b,c,d)-G_{xy}Q(x,b,c,d)]
={}&Z_0(Z_{yb}Z_{cd}+Z_{yc}Z_{bd}+Z_{yd}Z_{bc}-Z_0Z_{ybcd})\\
 &-Z_{xy}(Z_{xb}Z_{cd}+Z_{xc}Z_{bd}+Z_{xd}Z_{bc}-Z_0Z_{xbcd}).
\end{aligned}                                                    \tag{S6.2}
\]
Every edge exponent is p_e+2q_e with p_e,q_e in {0,1}. Write P=\sum_p t^p H_p(t^2), where H_p is multi-affine, and B_{p,A}=H_p(1_A). Exact interpolation gives
\[
 P=\sum_{p,A}B_{p,A}t^p\prod_{e\in A}t_e^2
                              \prod_{e\notin A}(1-t_e^2).          \tag{S6.3}
\]
All basis weights are nonnegative on the physical cube. Groups with \partial p\ne y\triangle b\triangle c\triangle d vanish identically.

For a compatible group, contract the components of A and keep the individually labelled edges p\setminus A. This gives a weak multigraph W, including isolated vertices, loops, parallel edges and all merged physical marks. Let r(R)=|R|-|V|+k(R). The exact FC identities read
\[
 B_{p,A}=4^{r(A)}\Delta_W,\qquad\Delta_W=2(A_W-C_W),                 \tag{S6.4}
\]
where
\[
\begin{split}
 A_W&=\sum_{\partial F=0}2^{r(E\setminus F)}
                    1_{\{y,b,c,d\text{ connected in }E\setminus F\}},\\
 C_W&=\sum_{\partial F=x\triangle y}2^{r(E\setminus F)}
                    1_{\{x,b,c,d\text{ connected in }E\setminus F\}}.
\end{split}                                                       \tag{S6.5}
\]
The required compatibility is \partial E(W)=y\triangle b\triangle c\triangle d.

Here is the argument behind these identities, to specify exactly what is inherited. Represent the three replica occupations by the nonzero vectors 1,2,3 of F_2^2, whose sum is zero. On a strong edge the four occupation subsets of the prescribed cardinality parity map bijectively to the four group values; on a weak edge exactly one color occurs. A strong component has 4^{r(A)} solutions when the total charge is consistent. The prescribed total parity rules out the only nonzero discrepancy 111 in the three replica boundaries. For a fixed color-1 set F, each compatible color-2 boundary on the complement has 2^{r(E\setminus F)} realizations. Three pairings minus the empty-source term contribute zero when the four physical occurrences split, and two when they lie together. The last four terms of S6.2 give the corresponding negative contribution with x replacing y. This proves S6.4--5, including coincidences. It is not a direct comparison of unsigned monomial coefficients of P.

## 3. Complete six-vertex certificate

Order the 15 edges of K_6 lexicographically by their endpoints 0,...,5. Relabel distinct physical marked vertices in first-occurrence order in (x,y,b,c,d). There are Bell(5)=52 restricted-growth strings with first value zero. Every marked graph with at most six vertices has such a labeling; unused labels are unmarked and smaller graphs are padded by isolated vertices.

For every pattern, its required even degree boundary has precisely
\[
 2^{15-5}=1024
\]
preimages among the edge subsets of K_6. This follows because its binary incidence map has rank five. Thus the check is exhaustive over exactly
\[
 52\cdot1024=53,248                                             \tag{S6.6}
\]
compatible pairs. No connectedness, distinct-mark, maximal-rank or equal-coupling filter is applied.

The generator evaluates each pair in two ways. The first is an edge-by-edge convolution of the three nonzero F_2^2 values and reads the signed eight-charge sum of S6.2. The last vertex's charge may be omitted because every source triple has total group charge zero. The second enumerates binary subsets F and uses an independently computed disjoint-set connectivity and cycle-rank table in S6.5. They agree on every row. A separate Python program recomputes every S6.5 row with unbounded integers, verifies the exact coverage set and rejects missing or duplicate records.

The result is 25,948 zeros, 27,300 positive values, no negative values, and maximum Delta=558. The complete generated CSV has SHA-256
`fd05ef6ca0c12cb1bdb4a79e9aa1ba936e73f199d3d8cc9678ea835d369f2799`.
The generator and verifier reproduce that full table; the checked table is also retained in the conversation's computation archive. The repository result JSON records the full value histogram, rank histogram and table hash, not a claim that the CSV itself was uploaded to GitHub.

A signed preflight uses the deliberately incompatible graph {xd,yb,yc}, with distinct marks, and obtains -2. This excludes accidentally discarding negative values. The five-vertex run reproduces all 3,328 old rows and the entire LK histogram, including 1,774 zeros. All C++ count entries are bounded by 3^15=14,348,907, so signed 32-bit storage of the nonnegative count table is safe; signed sums use 64 bits. The Python verification uses unbounded integers. Compile without NDEBUG so the generator's assertions remain active.

Separately, an exact spin-enumeration regression uses 32 deterministic rational-tangent coupling arrays on six vertices and every one of the 6^5 marked tuples, totaling 248,832 inequalities. It uses integer spin weights and a Walsh transform, not either current representation. This regression is additional checking; the proof for arbitrary couplings is S6.3--6, not sampling in coupling space.

## 4. Multigraph and cycle-rank extension

A loop multiplies each nonzero-flow count by three, hence multiplies Delta by three. For a bundle of m parallel edges, the numbers of assignments with total zero and with a prescribed nonzero total are
\[
 a_m=(3^m+3(-1)^m)/4,\qquad b_m=(3^m-(-1)^m)/4.
\]
They follow from a_{m+1}=3b_m and b_{m+1}=a_m+2b_m. If W_0 removes the bundle, W_1 leaves one edge, and W_c contracts its two endpoints after removing the bundle, then
\[
\begin{split}
m\text{ even}:\quad\Delta_W&=\Delta_{W_0}+(3^m-1)\Delta_{W_c}/4,\\
m\text{ odd}:\quad\Delta_W&=\Delta_{W_1}+(3^m-3)\Delta_{W_c}/4.
\end{split}                                                       \tag{S6.7}
\]
Indeed an unrestricted F_2^2 edge value imposes exactly the merged-vertex charge equation. The coefficients are nonnegative and all resulting marked graphs remain compatible. The process terminates by decreasing edge or vertex count. Therefore the six-vertex simple certificate covers **every** compatible multigraph on at most six vertices. Strong contraction never increases vertex count, so S6.3 proves S6.1 for every original graph on at most six vertices.

For the rank extension, the exact LK reduction is as follows. First discard components without marks using their common positive factor; if the negative connected-coset sum is nonzero, all five marks lie in the same original component. For a bridge, A_W=A_{W/e} and C_W<=C_{W/e}: an even F omits the bridge, while an xy-source F includes it precisely when it separates x from y. Contracting a deleted bridge preserves complementary cycle rank but can create the required connection. Consequently Delta_W>=Delta_{W/e}. Suppress unmarked degree-two vertices, whose two nonzero flow values must agree, and remove loops. Physical occurrences that cancel in a boundary are still marked and cannot be suppressed under this rule.

The resulting nontrivial connected bridgeless loopless graph has unmarked degree at least four. If o is its number of odd vertices, b its number of vertices of degree at least three and d_2 its number of degree-two vertices, then compatibility and Euler's identity give
\[
 o\le4,\quad b\le r-1+o/2,\quad d_2\le1+(4-o)/2,
 \qquad |V_{\rm core}|\le r+2.                                   \tag{S6.8}
\]
The one extra degree-two mark may be x; every other even marked vertex consumes at least two of y,b,c,d. For r<=4 the core has at most six vertices. All operations have the correct one-sided sign or a positive factor. Finally the actual corner quotient has
\[
 r(W)=r(p\cup A)-r(A)\le r(H).
\]
Thus all corners of an original rank-at-most-four graph are certified. This is an all-coupling result on arbitrary subdivisions, not merely a square-free corner screen. The same reasoning moves the unresolved general corner problem to reduced simple cores of at least seven vertices and cycle rank at least five. It does not assert that a counterexample exists there.

## 5. Exact elimination of unmarked degree at most three

This is a physical marginalization argument, not a weak-flow operation. Combine existing parallel interactions first. A zero-degree vertex contributes a constant; a one-degree zero-field vertex also contributes a constant. Eliminating a two-neighbor vertex gives an effective coupling with tanh J'=tanh a tanh b>=0.

For three distinct surviving neighbors s_1,s_2,s_3 and incident couplings a,b,c>=0, summing the unmarked spin yields 2 cosh(a s_1+b s_2+c s_3). Its logarithm is even under simultaneous sign flip and therefore has only a constant and the three pair characters. The exact pair coefficient is
\[
 K_{12}=\frac14\log\frac{\cosh(a+b+c)\cosh(a+b-c)}
                              {\cosh(a-b+c)\cosh(a-b-c)}
       =\frac14\log\frac{\cosh 2(a+b)+\cosh 2c}
                              {\cosh 2(a-b)+\cosh 2c}\ge0,         \tag{S6.9}
\]
with the other coefficients obtained by permutation. The inequality uses a+b>=|a-b|. All are finite, and zeros are allowed. Add these coefficients to any already existing pair couplings. There is no induced field or three-body interaction.

Every moment of the remaining physical marks is **exactly unchanged**. Repeating an allowed elimination sequence down to six vertices and applying the six-vertex result proves scope 3 of S6.1. For example, arbitrarily many unmarked auxiliary spins may each attach to any triple of a fixed six-vertex core, provided they have no extra mutual edges: eliminate them first. The resulting graph can have unbounded cycle rank. More general orders are allowed, but later degrees are measured after all earlier fill edges, not in the initial graph. No marked vertex can be removed merely because two of its occurrences cancel algebraically.

## 6. Exact boundary of this marginalization method

The next-degree shortcut fails already as an identity. Eliminate one zero-field central spin with four equal positive incident couplings J. In the unique character expansion of log(2 cosh(J sum_i s_i)), the four-body coefficient is
\[
 K_{1234}=\frac18\log\cosh(4J)-\frac12\log\cosh(2J)
         =\frac18\log\frac{2u^2-1}{u^4}<0,\qquad u=\cosh(2J)>1.   \tag{S6.10}
\]
The last inequality is (u^2-1)^2>0. Thus the exact marginal cannot be represented solely by pair couplings on those four retained spins. This refutes the proposed pair-only degree-four elimination, **not** source Harnack on a degree-four star (a tree already satisfies it), and not any theorem about actual critical-lattice averages. It explains why the ambient lattice cannot be replaced by a small pair-Ising terminal graph without additional work.

## 7. What remains for the original four-point amplitude

On a Harnack-valid graph and with positive denominators, the original two-current connection probability is
\[
 p_{ab\mid cd}=\frac{Q(a,b,c,d)}{2G_{ab}G_{cd}}.
\]
S6.1 and ordinary GKS G_{xb}>=G_{xy}G_{yb} imply
\[
 p_{yb\mid cd}\ge G_{xy}^2p_{xb\mid cd}.                          \tag{S6.11}
\]
The new finite classes do not remove this squared factor. They do not control a positive original-law average under the NS/CP stopping experiment, a scale-uniform Binder limit, or the effective higher interactions generated by the actual critical exterior. Arbitrary cubic boxes have unbounded cycle rank and no elimination qualification was proved for their five marked sites.

The full original problem still asks for one fixed pure-power normalization, convergence for all real mesh sizes without subsequences, a non-Gaussian law, and the complete conformal/OS conjunction including special conformal transformations. None of these open requirements is asserted from this finite computation. The next finite target is a sign proof or valid failure on the remaining seven-vertex cores; a separate critical mechanism must compensate S6.11 or bypass source motion entirely.

## 8. Reproduction and source scope

From the unit root, with a working C++17 compiler and uv:

```sh
g++ -O3 -std=c++17 check/even_source_six_core_batch18.cpp -o /tmp/ising-core18
/tmp/ising-core18 6 /tmp/ising-core18-six.csv
uv run check/verify_even_source_six_core_batch18.py /tmp/ising-core18-six.csv
/tmp/ising-core18 5 /tmp/ising-core18-five.csv
uv run check/check_even_source_physical_batch18.py
```

The new programs are two implementations by the same author. Their agreement is not a nonauthor review, a proof-assistant check, or a claim of exhaustive verification of earlier units.

Inputs actually consulted at the pinned baseline:

* [Original problem](../input/problem.md), ENTRY and repository AGENTS: read directly; AGENTS2 was not read.
* [FC](even-source-flow-corners-batch16.md), lines 1--165: exact numerator, interpolation, flow/coset identity, and signed negative preflight. Its remainder and its separate review were not newly read here.
* [LK](even-source-low-rank-reduction-batch17.md): reduction, finite-base coverage, all-coupling lift, rank bound and cross-scale boundary were read in returned full-body/range requests. Its separate review and earlier drivers were not newly executed. The old five-vertex histogram was recomputed with new code, not copied as proof.
* [Batch-17 synthesis](review-batch-17.md): targeted opening for current interfaces, with the returned long response truncated; no claim to have read its unseen tail or to revalidate SR, NP, CGF or their ancestor chains.
* A primary-literature search located Aizenman--Duminil-Copin, arXiv:1912.07973, and the Annals publication page, for the distinction between a finite current connection identity and its dimension-dependent multiscale use. No four-dimensional conclusion is imported, and no whole-paper or PDF audit was performed.

The exact source identities and execution summary are stored in the batch-18 ledger. Earlier proofs and other units remain unchanged. New source-code review by another investigator is still desirable before relying on this computer-assisted extension in a separate proof chain.
