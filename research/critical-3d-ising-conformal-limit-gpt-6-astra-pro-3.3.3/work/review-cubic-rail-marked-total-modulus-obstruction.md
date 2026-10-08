# Independent review: failure of a marked-total continuity modulus

> 第82批采用记录（2026-10-08 UTC）：本份 MC 完整独立非作者审稿新增一票；同一审者此前对 SPC、SC、MC 的阅读／审查不重复计票，后继结果不回填旧范围。下面冻结审稿逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. The MC authors are **root and retained_profile_continuation**. I did not see or contribute to MC's proof before its 16:25:54 UTC author freeze. My completed SPC and SC reviews are earlier independent reviews of its frozen sources, not author contributions to this new construction or additional ancestral review votes.

**Decision: PASS MC1–MC7 and the stated finite conditional obstruction, with no mandatory correction.** All legal parity sectors, the original conditional normalizer, the induced cubic geometry, the global component events and the asymptotic choice have been reconstructed. The example rules out a graph-independent vanishing modulus conditional on each fixed marked total-current branch. It leaves the original unconditioned excess budget open.

## 1. Exactly read objects and sources

I fetched and read the complete two-object MC package. The author main cubic-rail-marked-total-modulus-obstruction.md is **11,095 B / 150 LF**, SHA-256 **bfae8a55e6c3e4c97ff1a4cb63308de36f01a89f15975358e8a4afd93f69af35**, blob **75cfba0ecb2c26ff401a65a0776059bd0fbbf9ec**. Its source-and-freeze metadata is **5,424 B / 99 LF**, SHA-256 **fc3e0fea0f60b011c204c5bfbd05b3cb7be393bdb012b7ba7bccf0849faba5a2**, blob **3dbe1a88f60dff582099bb158faf70a918ab6907**. Both returned texts match all four identity fields. Their original author-status paragraphs remain historical and unchanged.

The exact mathematical inputs are frozen SPC242, blob **f757b0a7949629ea822967898bc2ccc7554be812**, and frozen SC103, blob **a0661c78963ba3c1d356083fde22dcbf2847a8f1**. I had already fully read both bodies and completed their independent reviews before opening MC. SPC's review is **4a642c6d982a94c5cf30faa54833abf392e3f85e**; SC's is **97502f9b25d4cb3d49cc7058d973d81f856a299a**. This is precise reuse of the earlier scope, not a fresh claim to read all source ancestors. The single-rung count is independently reconstructed again below because it is an essential MC step.

No external primary was newly retrieved. No numerical enumeration, graph search, failed filesystem call or author-code execution was used. The proposed later appendix was neither obtained nor read and is not part of this review. Only the two frozen MC objects are reviewed; all author, source, peer and prior review objects remain unchanged.

## 2. MC1–MC3: actual original law and the fixed-total branch

Summing the three current/source factors gives \(VZ_G,Z_G,VZ_G\), so MC1's denominator \(V^2Z_G^3\) is correct. The fixed-mark marginal is \(w_aw_bw_cw_dg_G(a,b)g_G(c,d)/V^2\). The original physical labels and parity symmetric differences are retained. MC uses four distinct positive-weight marks in its counterexample, without restricting other branches of the original law.

On the declared event \(N_e=1\) at every graph edge, exactly one current occupies each edge and every occupied count is one. The full original probability of any compatible allocation is
\[
 \frac{w_aw_bw_cw_d}{V^2Z_G^3}\,J^{|E(G)|}.
\]
It is independent of the allocation. For unequal positive couplings the last factor becomes \(\prod_eJ_e\), still constant. Feasibility is established by the explicit assignments in §4; positivity follows at each finite graph. No lower bound uniform in the growing graph is asserted.

The parity of \(N\) is consistent: its odd-degree vertices are precisely the four degree-one marks \(a,b,c,d\), agreeing with the symmetric difference of the two sourced boundaries. All other graph degrees are even. Original current weights therefore induce a uniform law on the complete set of feasible allocations after this conditioning; arbitrary independent colors cannot be substituted before the parity sectors are classified.

## 3. Exact induced cubic geometry

The rails consist of \((0,y,0)\) and \((m,y,m)\) for every integer \(2\le y\le3L+1\). Their endpoints are the four marks. Rung \(j\) lies in the plane \(y=3j\), with
\[
 v_{j,k}=(k,3j,k),\quad 0\le k\le m,\qquad
 x_{j,k}=(k,3j,k-1),\quad y_{j,k}=(k-1,3j,k),\quad1\le k\le m .
\]
Its consecutive squares share only \(v_{j,k}\). The two endpoint vertices are existing rail ports.

Within one rung, the two-coordinate distance computation from SC applies verbatim: each \(x_{j,k}\) or \(y_{j,k}\) meets exactly \(v_{j,k-1}\) and \(v_{j,k}\); no two arc-interior vertices form an additional edge. Different rung planes differ in the rail coordinate by at least three, so they cannot have nearest-neighbor edges.

For a left-rail vertex \((0,y,0)\) and a non-port rung vertex \((x,3j,z)\), the distance is \(x+z+|y-3j|\). It equals one only at the port level and for the two first-square neighbors. The right-rail analogue is \((m-x)+(m-z)+|y-3j|\), giving only the two last-square neighbors at that port. The two rails themselves have separation \(2m\ge2\); their own consecutive vertices supply exactly the intended path edges. This verifies that the graph is induced, without silently removing unwanted lattice edges.

There are \(L(3m+5)\) vertices and \(L(4m+6)-2\) edges. Each rail port has two rail and two rung edges, hence degree four for every \(m,L\ge1\); internal rung articulations also have degree four when present. Other internal vertices have degree two, and the marks have degree one. Thus MC's stated maximum degree is exactly four, including \(m=1\). All couplings can be the same finite \(J>0\), including \(J=\beta_c\), on this finite free induced graph.

## 4. MC4: complete parity-sector classification

A non-articulation vertex on a square arc has degree two and no source. The two incident edges must have the same color, so both two-edge arcs are monochromatic. If their colors are \(r_k,s_k\), their contribution to either square endpoint is \(e_{r_k}+e_{s_k}\) in \(\mathbb F_2^3\). The source-free articulation condition says that this vector is the same for every square in a rung.

There are exactly four possible vectors. The zero vector means equal arc colors in every square, with \(A=3^m\) independent choices across its \(m\) squares. Each of the three nonzero vectors specifies one fixed unordered color pair; each square then has two arc orientations, giving \(B=2^m\) possibilities for that pair. This is exhaustive. It does not yet discard the potential \(\{1,2\}\) or \(\{2,3\}\) types; their impossibility follows from the rail conditions.

Between ports a rail is a degree-two source-free path, hence has one constant color. The lower degree-one marks force initial rail colors \((1,3)\). At a port, if a rung has zero parity type then incoming and outgoing rail colors agree. For nonzero type \(\{r,s\}\), they must be exactly \(r,s\) in opposite order. Both rails must satisfy this condition at the two ports of the same rung.

Starting with the distinct pair \((1,3)\), a nonzero rung must therefore have type \(\{1,3\}\) and switch the two rails to \((3,1)\). A zero rung changes neither. Induction leaves the state always in \(\{(1,3),(3,1)\}\), excluding the other nonzero types throughout. The upper source marks \(b,d\) demand the final state \((1,3)\), so the number of nonzero rungs is even.

Conversely, for every even chosen set of nonzero rungs, every permitted orientation in them and every zero-type square word on the others gives precisely one rail coloring and all three required source boundaries. There are no additional choices on the rail stretches. Consequently the complete allocation count is
\[
 \mathcal N_{m,L}
 =\sum_{k\ {\rm even}}\binom Lk A^{L-k}B^k
 =\frac{(A+B)^L+(A-B)^L}{2}.
\]
Equivalently it is the \((1,1)\) entry of the \(L\)-th power of the two-state matrix with diagonal \(A\) and off-diagonal \(B\). Omitting nonzero sectors or allowing an odd number would give a different, incorrect normalizer.

## 5. MC5: the all-zero sector and its exact weight

The all-zero sector \(\mathcal Z\) contains \(A^L\) allocations. With \(p=B/A=(2/3)^m\), division by the complete count gives
\[
 q_{m,L}=P(\mathcal Z\mid a,b,c,d,N)
 =\frac{2}{(1+p)^L+(1-p)^L}.
\]
Here \(0<p<1\) and \(0<q\le1\), including \(q_{m,1}=1\). Every zero-sector word of the \(mL\) square colors has the same weight, while all rail colors are then fixed. Thus these square colors really are independent uniform letters after conditioning on \(\mathcal Z\). That product law is derived at the correct conditional stage.

## 6. MC6: complete component events across the rails

In every legal sector the rail colors are 1 or 3, so the entire two rails survive in the positive graph of \(n_1+n_3\). A single nonzero rung has a 1-or-3 path across every square, hence joins the rails. Therefore any sector with a nonzero rung belongs to \(D\), and \(E\) can occur only on \(\mathcal Z\). The endpoint parity condition makes the nonzero count even, but the connectivity statement needs only one present rung.

On \(\mathcal Z\), the left rail is color 1 and the right rail is color 3. A rung crosses in the positive 13 graph precisely when it contains no color 2 square. Its probability is \(p\). Any path from one rail to the other must cross at least one complete rung, since different rung interiors are disjoint. Consequently \(D\) is exactly the union of the \(L\) independent no-2 events.

For a zero rung, the left 12 component reaches articulation \(v_{j,j_3-1}\), where \(j_3\) is its first color 3 index, and the right 13 component starts at \(v_{j,j_2}\), where \(j_2\) is its last color 2 index. The two components meet exactly when \(j_2<j_3\), with the usual missing-color indices 0 and \(m+1\). Adjacent colors 2 and 3 share the intervening articulation; the strict inequality includes that case.

A rung-hit word has its non-1 subsequence of the form \(2^k3^{\ell-k}\). Choosing its positions and its split gives \(2^m+m2^{m-1}\) words, so the single-rung hit probability is
\[
 h_m=(1+m/2)p.
\]
This includes the no-2 event. In particular \(p\le h_m\le1\), with \(h_1=1\), so every power in MC6 has a valid probability interpretation.

The global hit criterion needs attention to possible multi-rung paths. The 12 component contains the whole left rail and its initial 12 segments in each rung. It cannot move along the right rail, whose color is 3. If no rung has a hit, no rung has a no-2 crossing either; the marked 13 component then contains only the right rail and its terminal 13 segments. These segments and the left component are disjoint. Conversely, a hit in any rung belongs to both full marked components. If \(D\) holds, a hit holds automatically at \(a\). These facts prove that global intersection is exactly the union of the rung hits, including paths involving either rail.

It follows that on \(\mathcal Z\), \(D\) has probability \(1-(1-p)^L\), while total intersection has probability \(1-(1-h_m)^L\), with \(D\) contained in the latter event. Restoring every nonzero sector gives exactly
\[
 \begin{aligned}
 d_{m,L}&=1-q_{m,L}(1-p)^L
 =\frac{(1+p)^L-(1-p)^L}{(1+p)^L+(1-p)^L},\\
 e_{m,L}&=q_{m,L}\bigl[(1-p)^L-(1-h_m)^L\bigr].
 \end{aligned}
\]
The factor \(q\) is not replaced by one before taking a limit. For \(L=1\), only the zero sector is legal and the SC probabilities return. For \(L=2\), the extra sector has exactly two nonzero rungs with count \(B^2\); \(\mathcal N=A^2+B^2\), and that full additional sector lies in \(D\). These checks are analytic, not enumeration.

## 7. MC7: the exact asymptotic regime

Set \(p_m=(2/3)^m\), \(L_m=\lfloor(mp_m)^{-1}\rfloor\). Since \(mp_m\to0\), \(L_m\ge1\) for all sufficiently large \(m\), and the floor error gives
\[
 L_mmp_m\to1,\qquad L_mp_m\sim1/m\to0.
\]
Also \(h_m=(1+m/2)p_m\to0\), and hence
\[
 L_mh_m\to\tfrac12,\qquad
 L_mh_m^2=(L_mh_m)h_m\to0,\qquad L_mp_m^2\to0.
\]
Therefore \(L_m\log(1\pm p_m)\to0\) and \(q_{m,L_m}\to1\). Separately,
\[
 (1-p_m)^{L_m}\to1,\qquad
 (1-h_m)^{L_m}\to e^{-1/2}.
\]
Inserting these limits in the exact MC6 formulas proves \(d_{m,L_m}\to0\) and \(e_{m,L_m}\to1-e^{-1/2}>0\).

For the sharper meeting asymptotic,
\[
 d_{m,L}=\tanh\!\bigl(L\operatorname{arctanh}p_m\bigr).
\]
Since \(\operatorname{arctanh}p_m/p_m\to1\) and \(\tanh x/x\to1\) at zero, \(d_{m,L_m}\sim1/m\), and \(e_{m,L_m}^2/d_{m,L_m}\to\infty\). The conclusion does not use an assumed rate for the Ising fourth defect.

## 8. Obstruction scope and adoption boundary

For any function \(f\) with right limit zero at zero, the positive sequence \(d_{m,L_m}\to0\) has \(f(d_{m,L_m})\to0\), contradicting the positive limit of \(e_{m,L_m}\) if the proposed conditional inequality held on every feasible branch. No monotonicity or continuity away from zero is needed. This excludes a uniform conditional square-root estimate as well as every other uniform vanishing modulus on all such finite induced cubic graphs at a common finite coupling.

It excludes a fixed-total conditional argument only when that argument would imply the refuted uniform statement. It does not exclude a conditional calculation retaining additional record-dependent costs and then paying them under the actual distribution.

Before conditioning, the identities \(P(D)=\delta\), \(P(E)=\varepsilon_T\) still use the unchanged MC1 measure. The example has not estimated the mass of its chosen marks and total current, or summed over all other branches. Thus it neither disproves nor proves an unconditioned inequality such as \(\varepsilon_T^2\le C\delta\), nor a model-specific averaged recovery estimate. Its long finite rail graphs are not asserted to represent an infinite critical scaling event.

All MC1–MC7 formulas, every legal sector, the complete normalizer, the induced lattice graph, the full component events and the stated limits pass this review. I support adoption of the unchanged two-object checkpoint with this independent review. Its unconditioned recovery question and the original non-Gaussian conformal-limit problem remain open. No later appendix has been reviewed or included.
