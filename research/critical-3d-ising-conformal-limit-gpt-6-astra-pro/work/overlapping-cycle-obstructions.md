# Overlapping cycles and a nonnegative-source current counterexample

Written 2026-10-03. The preceding [partition-dilation theorem](partition-dilation-balanced-squares.md) removes the cycle cost on balanced squares glued at single vertices. This note tests the next geometry: squares sharing an edge. It also tests the narrower nonnegative-source version of the double-current comparison. Both results are scoped obstructions to auxiliary comparisons, not counterexamples to the critical continuum-limit target.

## 1. Two adjacent squares have no fully calibrated all-prior comparator at weak coupling

Use the six-vertex ladder with edges

\[
E=\{01,12,34,45,03,14,25\},
\tag{1}
\]

all with the same finite ferromagnetic reliability `t=tanh K`. It is the induced two-by-three vertex rectangle in the square lattice, hence also an induced nearest-neighbor subgraph of the cubic lattice. Its two squares share the edge `14`; this is not a single-articulation gluing.

**Certified theorem.** For every `0<t<=1/3`, the three-replica color law

\[
(U_v,W_v)=(\sigma_v^{(1)}\sigma_v^{(2)},\sigma_v^{(1)}\sigma_v^{(3)})
\]

has no positive representation by independent uniform four-color assignments on the blocks of any random vertex partition. The claim allows *all* partitions, including those whose blocks are disconnected in the physical graph.

Consequently there is no coefficient-one partition comparator which both preserves every squared Fourier moment and dominates the original multiplicative-noise experiment for every prior and target. This consequence uses the necessity direction of the preceding theorem. Preserving only pair connectivity, restricting the target class, or allowing a larger comparison constant is not ruled out.

### A finite integer separating certificate

The [certificate](../input/certificates/overlapping-square-separator.json) supplies 84 nonzero integer coefficients `a_rho`. Each `rho` is a restricted-growth string of length six with labels in `{0,1,2,3}`, interpreted as one particular canonical assignment of the four colors. Unlisted coefficients are zero. For a color law `p`, define

\[
\mathcal L(p)=4\sum_\rho a_\rho p(c^\rho).
\tag{2}
\]

Here `c^rho` denotes the color configuration specified by the string; in the machine-readable file these are separate fields `coloring` and `coefficient`.

For independent uniform block coloring of a deterministic vertex partition `pi`, its value is explicitly

\[
\ell(\pi)=4^{1-k(\pi)}\sum_{\rho:\,\pi\preceq\rho}a_\rho.
\tag{3}
\]

The exact certificate has the following properties:

\[
\boxed{\ell(\pi)\ge0\quad\text{for all 203 partitions of six vertices},}
\tag{4}
\]

and, among the 74 partitions induced by physical edge subsets of (1),

\[
\boxed{\ell(\pi(A))=\mathbf1_{\{\pi(A)\text{ has one block}\}}.}
\tag{5}
\]

The [verifier](../checks/check_overlapping_cycle_obstructions.py) exhausts these finite sets using exact arithmetic. It computes (3) and, independently, explicitly enumerates every assignment of four colors to every partition's blocks; the two answers agree on all 203 partitions. It also checks (5) on the complete set of 128 edge subsets, which induce the 74 distinct partitions. Thus (4)-(5) are finite certificates, not inferences from a floating-point optimization status. The vector was found by linear programming, but validating it requires no optimization package.

Any positive partition mixture must satisfy `L(p)>=0` by (4). To evaluate the true replica law, use the general signed edge-subset expansion from equation (22) of the dilation note. All its terms are physical connected-block partitions, so (5) selects exactly the total coefficient of the all-connected partition. The high-temperature partition sum of the ladder is

\[
Z_{\rm HT}=1+2t^4+t^6.
\]

Summing the 23 connected edge subsets gives

\[
\boxed{\mathcal L(p_t)
=\frac{t^6(1+3t^2)(3t^6+15t^2-2)}{(1+2t^4+t^6)^3}.}
\tag{6}
\]

The numerator is also checked as the integer polynomial

\[
-2t^6+9t^8+45t^{10}+3t^{12}+9t^{14}.
\]

It is obtained by independently expanding the finite orientation sum and comparing coefficients to the factorization in (6). For `0<t<=1/3`,

\[
3t^6+15t^2-2\le -80/243<0.
\]

Thus (6) is negative on the entire specified interval, contradicting (4). For example,

\[
\mathcal L(p_{1/5})=-\frac{5980625}{60190200559}<0.
\tag{7}
\]

This proves the certified theorem. A negative coefficient in one candidate representation would not suffice on six vertices, because such representations are not generally unique. The separating functional is what rules out *every* positive representation here.

## 2. Double-current partitions can fail even for nonnegative Ising-square targets

The arbitrary-target double-current candidate was already disproved by a signed probe in [the terminal note](terminal-compression-comparison.md). Restricting source weights to be nonnegative does not restore a universal coefficient-one comparison.

Consider the induced cubic-lattice graph on these nine vertices, in the listed order:

\[
\begin{array}{c|c}
0&(0,0,0)\\
1&(1,0,0)\\
2&(1,1,0)\\
3&(0,1,0)\\
4&(0,0,1)\\
5&(0,0,2)\\
6&(1,0,2)\\
7&(1,1,2)\\
8&(1,1,1)
\end{array}
\tag{8}
\]

Every pair at lattice distance one is an edge. There are exactly ten: `01,03,04,12,23,28,45,56,67,78`. Thus there are three internally disjoint paths between vertices 0 and 2, of lengths 2, 2, and 6. All physical edges have the *same* reliability

\[
t=1/5.
\]

Use two matched independent free zero-field Ising replicas, and set

\[
M=\sigma_0+\sigma_1+10\sigma_6,
\qquad H=M^2,
\qquad S=\{0,2,6\}.
\tag{9}
\]

Every source weight is nonnegative. One source vertex is not observed, which is allowed by the proposed research comparison.

Let `Q_DC` be the partition into support components of two independent sourceless currents at the same coupling. Define `K_DC` by revealing its independent partition flag and the relative *first-spin* products within its selected blocks, just as in equation (2) of the dilation note. The partition is not sampled conditionally on the first-spin configuration.

Direct exact finite evaluation yields

\[
J=\frac{6681149411829086012648738799744}{138616609236527464712760976579525},
\]

\[
K_{\rm DC}=\frac{1220033294060929141811139327744}{25341301635788315698692851021875},
\]

\[
\boxed{J-K_{\rm DC}
=\frac{102819657680208470592179047793490466933058688}{1879720154491335998686629092057278877118146471875}
>\frac1{20000}>0.}
\tag{10}
\]

The exact currents are summed without a multiplicity cutoff. For every physical edge subset `A`, their support CDF is

\[
\mathbb P(\operatorname{supp}(n_1+n_2)\subset A)
=\prod_{e\notin A}(1-t_e^2)
\left(\frac{Z_{\rm HT}(A)}{Z_{\rm HT}(E)}\right)^2.
\tag{11}
\]

Subset Moebius inversion recovers the support law on all `2^10` subsets. The verifier then checks the recovered CDF on every subset, all 36 two-point identities `P_DC(u connected v)=G(u,v)^2`, and the complete selected partition law. Independently, it enumerates the original finite Ising spin law and its exact selected probability/target-mass table. No rounded eigenvalue test is used in (10).

A series-reduced four-vertex graph with edge reliabilities `(t^3,t,t^2,t,t^3)` supplies a second implementation check. The physical graph and reduced graph agree exactly as selected probability/target-mass tables and as complete selected double-current partition laws; agreement is stronger than matching the final scalar difference. The exact three-terminal latent-star comparator remains valid on this same example, as the checker also verifies.

This counterexample addresses the comparison with coefficient one and this particular, source-independent double-current partition. It does not disprove a comparison with a larger universal prefactor, a different partition law, an averaged sparse-mask estimate, or an inequality restricted to the actual infinite critical model. In particular it is not a negation of the target conformal limit.

## 3. Consequences for the research route

The balanced-square theorem remains valid. Its single-articulation composition hypothesis is essential to the present argument: two adjacent squares already obstruct the fully calibrated all-prior extension. The independent positive second-color representation cannot simply be assumed for a large cubic block.

Matching the ordinary two-replica overlap law and pair connectivity is also insufficient to justify the double-current information comparison, even with nonnegative source weights and homogeneous physical couplings. An extension must retain additional information, accept a controlled loss, or exploit more specific features of the target and the exact model. Neither obstruction proves that such alternatives fail.

The outstanding analytic estimate is still a volume-uniform control of the relevant even-source information at inverse-bubble observation density. The current comparison work does not yet supply that estimate, a non-Gaussian continuum field, pure-power normalization, uniqueness, or special conformal invariance.

## 4. Verification record

The [stored report](../output/overlapping-cycle-obstruction-checks.json) records 203 exact partition-positivity tests, 203 independently enumerated coloring checks, 74 connected-partition isolation checks, integer-polynomial extraction from 23 connected edge subsets, and eight direct three-replica checks of (6). It also includes the complete data and exact fractions of the nine-vertex nonnegative-source counterexample. The verifier, its helper, and the integer certificate are all hashed.

This is a finite certified computation together with the explicit analytic sign argument, and a labeled self-review. No independent-agent review, proof-assistant verification, or literature-wide novelty claim is made.
