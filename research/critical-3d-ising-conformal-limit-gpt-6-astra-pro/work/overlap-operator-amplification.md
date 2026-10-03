# An exact operator-norm obstruction, including a cubic-lattice realization

Written 2026-10-03. The earlier criterion needs an operator bound on linearly tilted overlap covariance. An entrywise counterexample does not refute such a bound. This note gives a separate exact counterexample to the sharp assertion `||C_h|| <= ||C_0||`, first on a complete graph and then on an explicit finite induced subgraph of the cubic lattice with nonuniform ferromagnetic couplings. It does not refute a bound with a larger constant, or the hypothesis restricted to the homogeneous critical model and its specified shrinking-field window.

## 1. The sharp assertion and a finite counterexample

For two independent copies of a zero-field ferromagnetic Ising model, let `rho_i=sigma_i sigma'_i` on a selected set `D`. Define `C_0=Cov(rho_D)=G_D circ G_D` and `C_h=Cov_h(rho_D)`, where the tilted law is proportional to `exp(sum_D h_i rho_i)`.

**Proposition.** On the complete graph with 40 vertices, take the same coupling and the same overlap field at every vertex:

\[
 \tanh J=\frac9{400},\qquad \tanh h=\frac4{25}.
\tag{1}
\]

Both parameters are finite and positive. Then

\[
\boxed{\ \|C_h\|_{2\to2}-\|C_0\|_{2\to2}>\frac1{50}.\ }
\tag{2}
\]

The proof below reduces (2) to explicitly given finite integer sums. The checker evaluates those sums exactly, with no sampling, numerical diagonalization, or floating-point threshold.

### Zero-field norm

By exchangeability, `G_ii=1` and `G_ij=g>=0` for distinct vertices. Consequently

\[
 C_0=(1-g^2)I_n+g^2\mathbf1\mathbf1^{\mathsf T},\qquad
 B_0:=\|C_0\|=1+(n-1)g^2.
\tag{3}
\]

Let `n=40`, `b=n^2/4=400`, and define

\[
 w_k=\binom nk409^{\,b-k(n-k)}391^{\,k(n-k)},\quad
 Z=\sum_{k=0}^nw_k,\quad S_2=\sum_{k=0}^n(2k-n)^2w_k.
\tag{4}
\]

All exponents are nonnegative. Since `exp(2J)=409/391`, these are the single-replica magnetization weights multiplied by one common factor. Thus

\[
 g=\frac{S_2-nZ}{n(n-1)Z}.
\tag{5}
\]

This supplies the exact rational norm in (3).

### Tilted Rayleigh quotient

Classify the vertices according to their two spin signs. Let `a,b_1,c,d` be the counts of `(++),(+-),(-+),(--)`, respectively, with sum `n`. In the following formulas the exponent bound remains `b=400`; the second occupancy is denoted `b_1` to avoid a notational collision. Put

\[
 k_1=a+b_1,\quad k_2=a+c,\quad q=a+d,\quad Q=2q-n,\quad
 e=800-k_1(n-k_1)-k_2(n-k_2),
\]

\[
 W_{a,b_1,c,d}
 =\frac{n!}{a!b_1!c!d!}\,
 409^e391^{800-e}29^q21^{n-q}.
\tag{6}
\]

These are the exact two-replica weights after the overlap tilt, again up to a common positive factor: `exp(2h)=29/21`. Define

\[
 Z_j=\sum_{a+b_1+c+d=n}Q^jW_{a,b_1,c,d}\quad(j=0,1,2).
\tag{7}
\]

There are exactly `binom(43,3)=12341` summands. The unit uniform vector gives

\[
 \|C_h\|\ge\lambda_h:={\operatorname{Var}_h(\sum_i\rho_i)\over n}
 ={Z_2Z_0-Z_1^2\over nZ_0^2}.
\tag{8}
\]

No assertion about which eigenvector is maximal at nonzero field is needed. The exact sums satisfy

\[
 \frac{1420}{1000}<B_0<\frac{1422}{1000},\qquad
 \frac{1442}{1000}<\lambda_h<\frac{1444}{1000},\qquad
 \lambda_h-B_0>\frac1{50}.
\tag{9}
\]

The last inequality also follows from the two strict interval bounds. Equations (3)--(9) prove the proposition by finite integer arithmetic.

## 2. An explicit induced cubic graph with the same strict failure

A continuity argument using unspecified strong couplings would suffice for existence, but an explicit construction and a quantitative error are available. The graph below has 129520 vertices, 130260 nearest-neighbor edges, only 40 observed terminals, and two positive coupling values. It is not a homogeneous box.

Enumerate the 780 unordered pairs `{i,j}`, `0<=i<j<40`, lexicographically as `e=1,...,780`. For each vertex label `i`, put a trunk along

\[
 \{(x,3i,0):x=0,1,\ldots,2340\}.
\tag{10}
\]

For pair `e={i,j}`, add the path at fixed `x=3e` that goes up from `(3e,3i,0)` to height 3, runs along height 3 to `(3e,3j,3)`, and then descends to `(3e,3j,0)`. Consecutive points are ordinary cubic nearest neighbors. Let the graph be the induced nearest-neighbor graph on the union of all these vertices.

Wire planes have separation 3, trunks have separation 3, and each horizontal wire is three units above the trunks. It follows by checking neighbors that there are no additional edges beyond the trunks and the specified paths. The checker also verifies this by enumerating every positive-coordinate nearest neighbor, including for the full 129520-vertex construction.

On each pair path, single out the edge

\[
 \{(3e,3i+1,3),(3e,3i+2,3)\}.
\tag{11}
\]

Give it the weak coupling `J` from (1). Give every other edge the strong coupling

\[
 M_*=131140.
\tag{12}
\]

The strong-edge graph is a forest with exactly 40 components, each containing one representative `r_i=(0,3i,0)`. Contracting these components leaves precisely the complete graph on the representatives, with weak coupling `J` on every pair. Observe `D={r_i}` and use field `h` from (1) on those representatives only.

### Counting and error control

The number of vertices is

\[
 N_*=40(3\cdot780+1)+5\cdot780
       +3\sum_{0\le i<j<40}(j-i)=129520.
\tag{13}
\]

There are `E_s=N_*-40=129480` strong edges and `m=780` weak edges. More generally the choice in (12) is `M_*=N_*+2m+n+20` with `n=40`.

In the tilted two-replica model, let `Good` mean that all strong edges are satisfied in both replicas. Conditional on `Good`, the representatives have exactly the complete-graph law from Section 1, including its overlap field. If a pair of configurations is bad, its strong-edge Boltzmann weight loses at least `exp(-2M_*)`. Bounding the other interactions above and the good partition function below gives

\[
 \mathbb P_h(Good^c)
 \le 2^{2(N_*-n)}\exp(-2M_*+4Jm+2nh)
 <\exp(-2n-40)=e^{-120}.
\tag{14}
\]

Here `log 2<1`, `J<1`, and `h<1`; the two latter bounds follow immediately from (1). The analogous un-tilted single-replica bad probability is bounded by `2^{N_*-n}exp(-2M_*+2Jm)`, which is smaller than the final bound in (14). Set `epsilon=e^{-120}`. Elementary integer comparison using `e>2` gives

\[
 \epsilon<\frac1{1000n}.
\tag{15}
\]

For each single-replica terminal correlation, the mixture into good and bad events changes the correlation by at most `2 epsilon`. Squaring changes every entry of the baseline overlap covariance by at most `4 epsilon`, so the baseline norm changes by at most `4n epsilon`.

For the tilted terminal sum `Q=sum_D rho_i`, the range is `[-n,n]` and the range of `Q^2` is `[0,n^2]`. The same mixture changes its variance by at most `5n^2 epsilon`: at most `n^2 epsilon` for the raw second moment, and at most `4n^2 epsilon` for the squared mean. Its normalized Rayleigh quotient therefore changes by at most `5n epsilon`. Combining these two estimates with (2),

\[
\boxed{
 \|C_h^{\rm cubic}\|-\|C_0^{\rm cubic}\|
 >\frac1{50}-9n\epsilon>\frac{11}{1000}>0.
}
\tag{16}
\]

All couplings are finite, the boundary is free, and the field is applied only to the explicitly stated terminal set. There is no infinite-coupling limit left in the final example.

## 3. What this does and does not rule out

The counterexample concerns a matrix norm, rather than only an individual entry. Thus the exact bound `L=B` cannot be imported from the Ising magnetic-field covariance theorem to the overlap law on arbitrary ferromagnetic graphs, even after restricting those graphs to finite cubic subgraphs with nonuniform couplings.

The following remain separate:

* A larger universal comparison `||C_h||<=C_*||C_0||` is not disproved.
* A comparison only in the specified shrinking-field window is not disproved.
* The fixed homogeneous nearest-neighbor model at its three-dimensional critical coupling is not either of these constructed finite models. Its required covariance estimate remains open within this unit.

The positive [small-field determinant theorem](overlap-determinant-stability.md) holds for both examples, on its stated domain `|h|^T C_0 |h|<1`. There is no contradiction: that theorem allows a factor larger than one and asserts a quantitatively delimited field domain.

The complete-graph example was located by exploratory floating-point calculations; all statements in this note were subsequently reduced to and checked with the exact arithmetic above. The floating-point search is not used as a certificate.

## 4. Verification and evidence

The standalone checker `checks/check_overlap_operator_amplification.py` recomputes (4)--(9), checks occupancy aggregation against direct original spin-pair enumeration in 16 small cases, and verifies the induced graph, strong forest, and weak-edge contraction for four sizes, including all 129520 vertices of the final cubic construction. It also checks the integer constants in (14)--(16). The report hashes the exact large aggregate integers without decimal-rounding, and hashes the script.

This is a computer-assisted finite certificate with a written reduction and labeled self-review. The bounded-error transfer in Section 2 is analytic; it does not enumerate spins on the large cubic graph. No independent-agent or proof-assistant certification, smallest-counterexample claim, or literature-wide novelty claim is made. None of these auxiliary counterexamples is a negation of the original non-Gaussian conformal-limit proposition.
