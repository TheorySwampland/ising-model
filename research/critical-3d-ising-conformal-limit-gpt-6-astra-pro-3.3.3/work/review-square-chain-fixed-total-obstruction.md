# Independent review: the fixed-total three-color square chain

> 第82批采用记录（2026-10-08 UTC）：本份 SC 完整独立非作者审稿新增一票；同一审者此前对 SPC、SC、MC 的阅读／审查不重复计票，后继结果不回填旧范围。下面冻结审稿逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. The checkpoint's authors are **root and retained_profile_continuation**. I had not read or contributed to this construction before its author freeze. My immediately preceding SPC independent review and earlier PC71 authorship are separate historical roles; neither supplies a new author contribution to SC or an additional ancestral review vote.

**Decision: PASS SC1–SC5 and the stated finite obstruction. No mandatory proof correction was found; one harmless degree wording precision is recorded in §2.** The example disproves a uniform constant-factor comparison conditional on fixed physical marks and the complete total current. It does not disprove an original unconditioned averaged bound or a vanishing nonlinear modulus.

## Exact objects and source scope

I fetched and read all **103 LF** of the frozen square-chain-fixed-total-obstruction.md and all **85 LF** of its source-and-freeze metadata. The main is **7,942 B**, SHA-256 **4b0c942f3e16992714aba4c8d97dd22bf76a68bba085fc4234798e8b7d09f368**, Git blob **a0661c78963ba3c1d356083fde22dcbf2847a8f1**. The metadata is **4,325 B**, SHA-256 **2eb003c95bbf2374745a4558fa4fe8cc2cf72d234bb4a844f84e8627755d7006**, Git blob **bd0c5c13c99e3bfaed384f1dc2d5c39edc1856dd**. Both match all supplied fields.

Their author freeze is **16:17:06 UTC**, with author-reported full readback at **16:17:17 UTC**. The statement in the raw checkpoint that no independent review had yet occurred remains its true historical freeze status; it is not rewritten.

The only mathematical source is the exact frozen SPC manuscript **f757b0a7949629ea822967898bc2ccc7554be812**, particularly SPC9–SPC12. I had already read that full 242-LF manuscript and completed its full independent review before taking up SC. The latter is blob **4a642c6d982a94c5cf30faa54833abf392e3f85e**, 28,465 B / 270 LF, SHA-256 **2a13b54778f285b99d77e78f2fb0aaf9ab0bee9d22b29bce379c8c3eecde238f**, frozen at 16:22:28 UTC. This is explicit reuse of an already completed source review, not a new full reading of its ancestry.

No new external primary, numerical program, graph search or filesystem operation was used. Identities were computed with the reviewer's own previously frozen helper; no author code was executed. Both SC author objects, every SPC object and all peer/repository refs remain unchanged.

## 1. SC1–SC3: original law, conditioning and positive mass

The three-current source sums are \(VZ_G,Z_G,VZ_G\). Thus SC1 has total mass one with denominator \(V^2Z_G^3\). Its fixed-mark marginal is \(w_aw_bw_cw_d\,g_G(a,b)g_G(c,d)/V^2\). The full law retains physical repeated labels through parity symmetric differences. The counterexample deliberately chooses four distinct marks, which is a lawful positive-probability branch; it does not impose that restriction on the full law.

For the fixed marked graph, conditioning on \(N_e=1\) means exactly that each edge has one color. A compatible allocation has unconditioned SC1 mass
\[
 \frac{w_aw_bw_cw_d}{V^2Z_G^3}\prod_{e\in E}J_e.
\]
Every factorial is one. This is a positive number independent of the allocation, also for unequal positive \(J_e\). Once the feasible allocations are counted, conditional uniformity follows from the actual current weights. It is not an independently postulated coloring model.

The total parity is compatible as well: the graph has odd degree precisely at \(a,b,c,d\), matching \(\partial N=(a\triangle b)\triangle(c\triangle d)\). The explicit feasible colorings below prove that the conditioning event has positive mass.

## 2. The graph is exactly an induced cubic square chain

The vertices are \(v_j=(j,j,0)\) for \(0\le j\le m\), \(x_j=(j,j-1,0)\) and \(y_j=(j-1,j,0)\) for \(1\le j\le m\), with tips \(b=(-1,0,0)\), \(d=(m+1,m,0)\), and marks \(a=v_0,c=v_m\).

All coordinates lie in the plane \(z=0\). The complete neighbor list is: each \(x_j,y_j\) meets exactly \(v_{j-1},v_j\); each interior \(v_j\) meets \(x_j,y_j,x_{j+1},y_{j+1}\); \(v_0\) has the additional tail neighbor \(b\), and \(v_m\) has the additional tail neighbor \(d\). The two tips have degree one. Endpoint incidences are interpreted only for indices in range.

Here is a direct check that no edge was omitted. Distances between two \(v\)'s, two \(x\)'s or two \(y\)'s are even. For \(k=i-j\), the \(x_i,y_j\) distance is \(|k+1|+|k-1|\ge2\). The \(v_i,x_j\) and \(v_i,y_j\) distances are \(|k|+|k+1|\), which equals one only for \(i=j\) or \(i=j-1\). Each tail tip is at distance at least two from every vertex other than its stated neighbor. This verifies the entire induced nearest-neighbor graph for every integer \(m\ge1\).

There are \(3m+3\) vertices and \(4m+2\) edges, with maximum degree at most four. More precisely it is three for \(m=1\) and four for \(m\ge2\). Author LF40's degree sentence should be understood as this uniform bound; its literal equality has this harmless \(m=1\) exception. Consecutive squares meet only at their articulation; nonconsecutive ones have no extra connecting edge. All couplings may equal any one finite \(J>0\), including \(J=\beta_c\). This is a finite free graph calculation, without an asserted infinite-lattice event or scale probability.

## 3. Exactly \(3^m\) boundary-compatible allocations

At the degree-one vertex \(b\), the only incident edge must have color 1 to meet the required \(\partial n_1=\{a,b\}\). At \(d\), the tail must have color 3. At every \(x_j,y_j\), all three source parities are even, so the two incident edges have the same color. Each two-edge arc of a square is therefore monochromatic.

At \(a\), the color 1 tail already supplies its required source parity. The two remaining square edges must have even incidence in every color, so they have the same color. The two arcs of square 1 therefore match. At an articulation, a monochromatic preceding square contributes an even number of edges in each color; the two edges entering the next square must again have the same color. Induction makes every square monochromatic. The color 3 tail at \(c\) already supplies its required source parity, so the final square introduces no further restriction.

Conversely, choosing any one color for each square adds only cycles of that color. The two forced tails then provide precisely the two sourced boundaries, with an empty boundary for color 2. Every one of the \(3^m\) choices is feasible, and there are no others. The common positive weight in §1 implies that the square colors are independent uniform letters under the declared conditioning.

## 4. SC4: component endpoints and the articulation equality case

Under \(N_e=1\), odd-edge support equals color support. Thus \(T_{12}\) traverses colors 1 or 2 from the left and cannot cross the first color 3 square. If \(j_3=m+1\) when no such square exists, its articulation interval is exactly \(v_0,\ldots,v_{j_3-1}\).

The positive graph of \(n_1+n_3\) contains colors 1 or 3. Starting from \(c,d\), its component cannot cross the last color 2 square; with \(j_2=0\) when there is none, its articulation interval is \(v_{j_2},\ldots,v_m\). It reaches \(a\) exactly when \(j_2=0\), and then also contains the left color 1 tail.

The two components intersect exactly when \(j_2\le j_3-1\), equivalently \(j_2<j_3\). In particular an adjacent color 2/color 3 pair has \(j_3=j_2+1\): the components share \(v_{j_2}\), even though neither traverses both adjacent squares. Omitting this articulation would give an incorrect count. The right tail, always in \(K_{13}\), creates no additional intersection criterion. Hence
\[
 D=\{j_2=0\},\qquad E=\{1\le j_2<j_3\}.
\]
These are the actual shared-current events SC2, not intersections of independently resampled components.

## 5. SC5: exact counts

There are \(2^m\) words with no color 2, hence that many in \(D\). The condition \(j_2<j_3\) means every non-1 letter 2 precedes every non-1 letter 3. For \(\ell\) non-1 positions, choose those positions and the split \(k=0,\ldots,\ell\) between the 2's and 3's. Therefore
\[
 \#\{j_2<j_3\}
 =\sum_{\ell=0}^m\binom m\ell(\ell+1)
 =2^m+m2^{m-1}.
\]
The \(\ell\)-weighted sum is \(m2^{m-1}\) by differentiating \((1+x)^m\) at \(x=1\). The \(2^m\) words with no 2 are precisely the part to subtract. Thus
\[
 P(D\mid a,b,c,d,N)=(2/3)^m,\qquad
 P(E\mid a,b,c,d,N)=\frac m2(2/3)^m.
\]
The ratio is \(m/2\). The boundary cases with no 3, no 2, all 1, or last 2 in the final square are included. For \(m=1\), the two \(D\)-words and one \(E\)-word match the manuscript. For \(m=2\), the displayed four \(D\)-words, four \(E\)-words and remaining word 32 exhaust the possibilities. These small cases are analytic checks, not a program enumeration.

## 6. What the obstruction does and does not establish

For any fixed finite \(C\), choosing \(m>2C\) violates the proposed conditional linear comparison. Because all compatible allocations on this marked total-current branch have the same weight, a map from the \(E\)-allocations into the \(D\)-allocations with at most \(C\) preimages would force \(|E|\le C|D|\). The count rules out a bound uniform in the graph and \(m\), while preserving every source boundary and the total current. It does not rule out a transformation that changes the total or has nonuniform weights.

Both probabilities tend to zero. Moreover \(P(E\mid\cdot)^2/P(D\mid\cdot)=m^2(2/3)^m/4\) is bounded, since an exponential decay dominates this polynomial. Thus this family is compatible with a square-root modulus. It does not prove such a modulus for general graphs.

The identities \(P(D)=\delta\) and \(P(E)=\varepsilon_T\) apply only after averaging the full original SC1 law. Conditional fixed-mark/total probabilities are not those unconditional quantities. The present calculation does not pay the probability of the selected total-current branch, sum over other totals, or sum over all endpoint marks. It cannot alone refute or prove the desired averaged SPC bound.

All five displayed formulas, the boundary constraints, the induced graph, the component endpoints, the exact counts and the narrow obstruction are verified. I support adopting the unchanged checkpoint with this independent review. The actual unconditioned excess budget and the original non-Gaussian conformal-limit problem remain open.
