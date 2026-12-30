# Even local moment and fourth contact response

Research batch 11, 2026-10-07 UTC / 2026-10-08 Asia/Shanghai. Author: delegated even-moment branch. Status: complete candidate proof, awaiting independent review. The state is always the prescribed nearest-neighbor, zero-field, critical infinite free Ising state on \(\mathbb Z^3\).

The original raw anisotropic field's square uniform integrability remains unproved here. A different estimate does close the previously conditional fourth-response comparison in [nonlinear-contact-response.md](nonlinear-contact-response.md): all moments of its **fixed local conditional contact coefficient average** have a quantitative bound. This controls the dangerous product with the residual by interpolation between the residual's established ordinary second moment and its deterministic finite-scale bound. No residual fourth-moment premise is introduced.

The duplicated-spin allocation argument is classical Percus–Lebowitz. The same allocation FKG and all-order color comparison have recently been used in the defect unit's actual one-component line moment theorem. Those ingredients retain their attribution. The additional result proved below is a bulk weighted-average estimate for an arbitrary fixed even local function. The root's independent reconstruction supplied the sharper separation of its quadratic and higher Gaussian chaos contributions; that refinement is independently checked below. The original two-color pairing graph proof is also retained as a separate coarse argument.

## 1. Fixed source and scope

The following sources were read at the fixed repository ref

`41f8ddf40f30c53f0d0038459e74b143c112a009`:

- Defect [line-moment-bound.md](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-defect/work/line-moment-bound.md), blob `19c18fb0d69e2135d7e29d1b9690fcf26fe77fbc`: complete proof, including repeated labels, the opposite allocation monotonicities, marginal Wick comparison, and finite Gaussian moment calculation. Its signed geometric fold, line CLT, and claims about a defect scaling limit are not inputs to the present bulk theorem.
- Defect [replica-localization.md](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-defect/work/replica-localization.md), blob `617875d7af62c2547d47078407154839f23bb933`: the complete finite two-layer theorem and allocation proof, through its equation (9). The spatial fold after that theorem is outside the adopted scope.
- Defect [line-moment-bound.md message](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-defect/msg/line-moment-bound.md), blob `3ac5f2fd4a6b6d9c4193c5e7b83b776c5159a31a`: complete source report. This is not relabelled as a new independent audit of that unit's whole chain.

The primary source [Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), 87–92](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf), §2, proves the duplication, allocation lattice inequality, and opposite-color moment inequality used below. Its theorem (2.5a), finite partition lemma (2.15), and their proofs were read directly. The ordinary [FKG theorem, Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf) and finite GKS inequalities supply the underlying monotonicities. The older non-archived Rutgers URL returned 404 during this read; the archived author copy above was available.

The ferromagnetic Wick upper bound is the classical finite-graph Gaussian correlation inequality. A directly read primary statement is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §6.3, (6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3). Only its nonnegative left inequality is used, and a finite switching proof with repeated labels is included below. No four-dimensional theorem is applied in dimension three. The infrared input

\[
0\le G(x,y)=\langle\sigma_x\sigma_y\rangle_c
\le C(1+|x-y|_\infty)^{-1}
\tag{EM1}
\]

is the actual three-dimensional bound already independently checked in [fusion-response.md](fusion-response.md), §1.3. The current definitions, switching and GKS monotonicity were also checked in [Duminil-Copin's random-current proceedings](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf), §2 and §3. The result below uses no IIC, scaling exponent, continuum law, or tilted-state infrared estimate.

For the Gaussian comparison alone, Nelson hypercontractivity is used in its homogeneous-chaos form. A primary proof source read for its precise statement is [Da Pelo–Lanconelli–Stan, *A Hölder–Young–Lieb inequality for norms of Gaussian Wick products*, arXiv:1101.2947v1](https://arxiv.org/pdf/1101.2947), equation (1.8), with the definition of the chaos action in (2.4). Specializing its input exponent to two and applying its second quantization to a degree-k chaos gives EM37 below. This theorem is not applied to the Ising measure.

## 2. A finite two-color inequality

Work first on any finite graph with nonnegative finite edge couplings \(J_e\), free boundary, and zero field. Take two independent copies \(\sigma,\tau\), and set

\[
s_x=\frac{\sigma_x+\tau_x}{2},\qquad
t_x=\frac{\sigma_x-\tau_x}{2},\qquad
S=\{x:s_x\ne0\}.
\tag{EM2}
\]

Each site belongs to exactly one color; its nonzero color takes values \(\pm1\). Conditional on \(S\), the two colors are independent zero-field ferromagnets on the induced graphs \(S,S^c\), with couplings \(2J\). In particular, no unconditional critical estimate at \(2\beta_c\) is being used. If \(Z(A)\) is the unnormalized free spin partition function on the induced vertex set \(A\), the allocation weight is

\[
w(S)=Z(S;2J)Z(S^c;2J).
\tag{EM3}
\]

### 2.1 Why the allocation has FKG

For an edge-coupling vector \(u\ge0\) on the fixed full vertex set, write \(\mathcal Z(u)\) for its partition function, with isolated spins retained. Finite GKS gives

\[
\partial_e\log\mathcal Z(u)=\langle\sigma_{e^-}\sigma_{e^+}\rangle_u\ge0,
\qquad
\partial_e\partial_f\log\mathcal Z(u)
=\operatorname{Cov}_u(\sigma_e,\sigma_f)\ge0.
\tag{EM4}
\]

Integrating mixed derivatives in the disjoint coordinates of \(u\vee v-u\) and \(u\vee v-v\) proves
\(\mathcal Z(u)\mathcal Z(v)\le\mathcal Z(u\vee v)\mathcal Z(u\wedge v)\).
For \(u_e(A)=2J_e\mathbf1_{e\subset A}\),

\[
u(A)\wedge u(B)=u(A\cap B),\qquad
u(A)\vee u(B)\le u(A\cup B).
\]

Monotonicity in EM4 and cancellation of the isolated-spin powers of two therefore give

\[
Z(A)Z(B)\le Z(A\cup B)Z(A\cap B).
\tag{EM5}
\]

Applying this also to complements proves the lattice condition for EM3. The finite FKG theorem applies to the allocation variable ordered by inclusion. This is precisely the classical Lebowitz partition argument, restated to expose the temperature and normalization.

### 2.2 Repeated labels and opposite colors

For any list \(a_1,\ldots,a_u\), let \(A_{\rm all}\) be its set of touched sites and \(A_{\rm odd}\) those touched an odd number of times. The conditional color moment is

\[
f(S)=\mathbb E[\prod_{r=1}^u s_{a_r}\mid S]
=\mathbf1_{A_{\rm all}\subset S}
  \langle\sigma_{A_{\rm odd}}\rangle_{S,2J}.
\tag{EM6}
\]

This is nonnegative and increasing in \(S\). For an odd number of labels it is identically zero. For an even number, GKS domain monotonicity proves the asserted increase, including the case \(A_{\rm odd}=\varnothing\). Crucially, the occupancy indicator keeps **all** touched sites: \(s_x^2=\mathbf1_{x\in S}\), not one. The corresponding \(t\)-moment \(g(S)\) is nonnegative and decreasing. Conditional independence and FKG give

\[
\boxed{
0\le\mathbb E[\prod_r s_{a_r}\prod_\ell t_{b_\ell}]
\le\mathbb E\prod_r s_{a_r}\;\mathbb E\prod_\ell t_{b_\ell}.
}
\tag{EM7}
\]

If a site occurs in both colors the left side is zero; this presents no exception to the upper bound. Equation EM7 is the already classical mixed-color inequality, not a new association claim for the original bond variables.

### 2.3 Marginal Wick upper bound

For distinct even Ising source set \(A\), choose \(x\in A\). In the union of a current with sources \(A\) and a sourceless current, the component of \(x\) contains another source. Therefore, by a union bound and switching,

\[
Z(A)Z(\varnothing)
\le\sum_{y\in A\setminus\{x\}}
Z(\{x,y\})Z(A\setminus\{x,y\}).
\]

Induction gives the ordinary finite Wick upper bound. With repeated insertion labels, cancel any repeated pair on the left and retain on the right the pairings that pair these two occurrences; their two-point factor is one. Thus for every list of length \(2k\),

\[
\mathbb E\prod_{r=1}^{2k}\sigma_{x_r}
\le\sum_{\pi\in\mathcal P_2(2k)}
\prod_{\{r,\ell\}\in\pi}G(x_r,x_\ell).
\tag{EM8}
\]

The joint law of the two independent replicas is itself a ferromagnetic Ising law on a disjoint union graph. Since \(s_x\) is a positive linear combination of its two spins, expanding and applying EM8 gives a Wick upper bound for the entire \(s\) field, with its exact covariance \(G/2\). The entire \(t\) field has the same law as \(s\), by the global transformation \(\tau\mapsto-\tau\). Hence

\[
\mathbb E\prod_{r=1}^{2k}s_{x_r},\quad
\mathbb E\prod_{r=1}^{2k}t_{x_r}
\le\sum_{\pi\in\mathcal P_2(2k)}
\prod_{\{r,\ell\}\in\pi}\frac{G(x_r,x_\ell)}2.
\tag{EM9}
\]

These are coefficientwise moment inequalities. They do not assert a Gaussian joint law or permit signed quadratic cancellations inside the comparison.

## 3. The bulk weighted-average theorem

Let \(T_1,\ldots,T_q\) be a fixed finite family of bounded real cylinder functions, each invariant under global spin flip. Their supports are contained in a fixed ball after a fixed translation. Let \(d\ge2\) be an even upper bound on their nonconstant Walsh degrees. Constant observables can be omitted. For arbitrary finite index sets and deterministic real coefficients satisfying

\[
|a_{N,z,\alpha}|\le L N^{-3}(1+|z|_\infty/N)^{-8},\qquad N\ge1,
\]

define

\[
Y_N=\sum_{z,\alpha}a_{N,z,\alpha}T_\alpha\circ\tau_z.
\tag{EM10}
\]

The translates may be restricted to any fixed-period sublattice or finite subset. Every scale \(N\) may be real. There is a constant depending only on the fixed cylinders, their support offsets, the coefficient envelope and EM1, such that

\[
\boxed{
\|Y_N-\mathbb EY_N\|_p
\le C_TL\left[\frac pN+\frac{p^{d/2}}{N^{3/2}}\right]
\le\frac{C'_T L\,p^{d/2}}N,
\qquad 2\le p<\infty.
}
\tag{EM11}
\]

The constant is independent of \(p,N\) and of the finite set of indices. The same result holds for the absolutely convergent infinite weighted sum. In particular,

\[
\mathbb E|Y_N-\mathbb EY_N|^4\le C_T L^4N^{-4}.
\tag{EM12}
\]

### 3.1 What centering enforces in the pairing graph

Use an independent replica \(Y_N'\). Conditional Jensen gives

\[
\mathbb E|Y_N-\mathbb EY_N|^{2m}
\le\mathbb E|Y_N-Y_N'|^{2m}.
\tag{EM13}
\]

Expand each fixed cylinder in its finite Walsh basis. Its nonconstant sets \(A\) have even size at most \(d\). The corresponding replica difference is exactly

\[
\sigma_A-\tau_A
=2\sum_{\substack{B\subset A\\ |B|\ {\rm odd}}}
 t_Bs_{A\setminus B}.
\tag{EM14}
\]

Every term contains an odd number of \(t\) labels and an odd number of \(s\) labels **at this insertion block**. This remains true before any repeated-label reductions. Expand the \(2m\)-th power in EM13, replace deterministic coefficient products by absolute values, use EM7, and then apply EM9 separately to the two color lists.

For each resulting pair of color pairings, retain the insertion labels \(1,\ldots,2m\) as separate vertices even when their spatial anchors coincide. Discard pair factors whose two labels lie in the same insertion block; each such factor is at most one. In each color, the number of cross-block pairing ends at a vertex is odd: its original number of that color was odd and each discarded internal pair removes two ends. Consequently, after the two colors are combined, the cross-block graph \(\Gamma\) has

\[
\deg_\Gamma(i)\text{ even and at least two for every }i.
\tag{EM15}
\]

It is a multigraph with no loops and no isolated vertices. Parallel edges are retained. It need not be connected, and no unjustified connected-current representation is claimed. In particular, with four insertion blocks, two doubled pairs and a four-cycle both survive and both have four cross factors. A single three-edge tree cannot be the entire surviving graph.

For local endpoint offsets in the fixed support ball, EM1 bounds every cross factor by

\[
G(z_i+u,z_j+v)/2\le C_T k(z_i-z_j),
\qquad k(x)=(1+|x|_\infty)^{-1}\le1.
\tag{EM16}
\]

There are at most \(md\) pairing edges before internal factors are discarded. Their fixed constants cost at most \(C_T^{md}\).

### 3.2 A sum for every Eulerian graph

Put \(b_N(z)=N^{-3}(1+|z|_\infty/N)^{-8}\). Uniformly in the lattice point \(x\), elementary ball and tail splitting gives

\[
\sum_z b_N(z)\le C,
\qquad
\sum_z b_N(z)k(x-z)\le C N^{-1},
\qquad
\sum_z b_N(z)k(x-z)^2\le C N^{-2}.
\tag{EM17}
\]

For the last two bounds, inside \(|x-z|\le N\) use \(b_N\le N^{-3}\) and sum the kernel; outside use \(k^j\le C N^{-j}\) and the bounded total mass. The bounds therefore hold for all \(x\), including far outside the main source region.

For a cycle with \(\ell\ge2\) distinct graph vertices (a double edge is the \(\ell=2\) case), its weighted sum is

\[
\sum_{z_1,\ldots,z_\ell}\prod_i b_N(z_i)
 \prod_i k(z_i-z_{i+1})
=\operatorname{Tr}K_N^\ell,
\quad K_N(x,y)=\sqrt{b_N(x)}k(x-y)\sqrt{b_N(y)}.
\]

Here \(z_{\ell+1}=z_1\). The operator is real self-adjoint and Hilbert–Schmidt; positivity as an operator is unnecessary. EM17 gives

\[
\|K_N\|_{\mathsf S_2}^2\le CN^{-2},
\qquad
|\operatorname{Tr}K_N^\ell|
\le\|K_N\|_{\mathsf S_2}^{\ell}
\le C^{\ell/2}N^{-\ell}.
\tag{EM18}
\]

All kernel summands are nonnegative, so finite truncation and monotone convergence justify the displayed trace formula. The Schatten inequality can equivalently be applied on finite supports first.

Now let \(\Gamma\) be any finite multigraph satisfying EM15, with \(v\) labelled vertices. Each connected component decomposes into simple cycles of length at least two. The intersection graph of these cycles is connected within that component. Choose one cycle as a base and order further cycles so that each meets the previously covered vertices, omitting cycles that add no vertex.

In a new cycle, its new vertices form disjoint paths between old vertices. For each such path, discard its last edge; the remaining chain can be summed from its free end with the second bound of EM17, gaining \(C/N\) for each new vertex. To justify this sequentially, perform these sums in reverse order of adding cycles: at that stage later-cycle factors have already been bounded and removed. Edges not used in the chosen cycles can be discarded because \(k\le1\). The base cycle is finally summed by EM18. Repeating component by component proves

\[
\boxed{
\sum_{z_1,\ldots,z_v}\prod_{i=1}^v b_N(z_i)
       \prod_{ij\in E(\Gamma)}k(z_i-z_j)
\le C^v N^{-v}.
}
\tag{EM19}
\]

This argument is valid with repeated spatial positions and arbitrary parallel edges; the graph labels, not distinctness of their locations, determine the cycles. The constant can be chosen exponential in \(v\), rather than depending factorially on a graph, because there are exactly \(v\) vertex summations and no sum over cycle decompositions.

### 3.3 Moment counting, finite volume and tails

Each local Walsh expansion has a fixed coefficient \(\ell^1\) bound. EM14 increases that bound by at most \(2^d\). If the two color lists contain \(n_s,n_t\) labels, then

\[
n_s+n_t\le2md,
\qquad
|\mathcal P_2(n_s)|\,|\mathcal P_2(n_t)|
\le(2md)^{(n_s+n_t)/2}\le(2md)^{md}.
\tag{EM20}
\]

The finitely many cylinder types, coefficient envelopes, and local offset constants have a cost bounded by \(C_T^{2m}\). Apply EM19 to the \(2m\) insertion vertices, and sum all the finite choices. This gives

\[
\mathbb E|Y_N-\mathbb EY_N|^{2m}
\le (C_TL)^{2m}(2md)^{md}N^{-2m}.
\tag{EM21}
\]

Taking roots proves the coarser final bound in EM11 at even integers, with the fixed \(d^{d/2}\) absorbed in \(C_T\). Monotonicity of \(L^p\) norms and the next larger even integer extend that coarse bound to every real \(p\ge2\). The sharper first bound in EM11 is proved separately below.

All arguments through EM9 are finite zero-field algebra. On a finite free subgraph of \(\mathbb Z^3\) at \(\beta_c\), its two-point factors are bounded above by the infinite free \(G\) by GKS domain monotonicity. Thus the bounds are uniform in that outer graph. For each finite coefficient list, pass by finite-observable convergence to the prescribed infinite free state. Finally, absolutely summable deterministic coefficients and bounded cylinders permit removal of the source cutoff in every fixed \(L^p\). This is the required order of limits; no infinite-allocation FKG theorem is assumed.

A quantitative tail version is also available. Optimizing Markov's inequality in EM11 gives constants \(c,C>0\) such that

\[
\Pr\{|Y_N-\mathbb EY_N|>u\}
\le C\exp[-c(Nu/(L C_T))^{2/d}],\qquad u\ge0,
\tag{EM22}
\]

after increasing \(C\) to cover small \(Nu\). This is a stretched exponential **for this average**, under the original reference state. It is not a statement about arbitrary exponential tilts of the residual field.

### 3.4 A Gaussian polynomial comparison and the sharper bound

The following proof of EM11 is independent of the cycle-integration argument EM17–EM21. Its comparison mechanism is the same finite two-color inequality already proved in §2. The root proposed separating the quadratic Gaussian chaos from the higher chaos terms to improve the dependence on the moment order.

Let \(\Phi,\Psi\) be independent centered Gaussian fields with covariance \(G/2\), where \(G\) is the actual infinite free Ising two-point function. The covariance is positive semidefinite because it is an actual spin covariance; only finite-dimensional Gaussian vectors are needed for finite coefficient lists. For the Walsh expansion of each fixed cylinder define the polynomial

\[
\mathscr P_\alpha(\Phi,\Psi)
=2\sum_{\substack{A\ne\varnothing\\|A|\ {\rm even}}}
 |\widehat T_{\alpha,A}|
 \sum_{\substack{B\subset A\\|B|\ {\rm odd}}}
 \Psi_B\Phi_{A\setminus B},
\qquad
\mathscr Y_N=\sum_{z,\alpha}|a_{N,z,\alpha}|
 \mathscr P_\alpha(\tau_z\Phi,\tau_z\Psi).
\tag{EM32}
\]

Every monomial has a positive coefficient and is odd separately in each Gaussian field. For every integer \(m\ge1\), EM13, the exact difference EM14, EM7 and EM9 imply the **same** positive-polynomial comparison

\[
\boxed{
\mathbb E_\mu|Y_N-\mathbb EY_N|^{2m}
\le\mathbb E_{\Phi,\Psi}\mathscr Y_N^{2m}.
}
\tag{EM33}
\]

Indeed all deterministic signs were replaced by absolute values before comparing, and Wick's formula for the independent Gaussian colors exactly sums the two marginal pairing bounds. No absolute value of a Gaussian monomial is inserted. Its expectation is nonnegative when its two color degrees are even; all terms here have that property after the even-power expansion. On a finite free Ising graph, its pair factors are at most those in the infinite free \(G\), so the same Gaussian polynomial dominates uniformly in the graph. This explains why the covariance used in EM32 does not change with the exhaustion.

The Gaussian polynomial \(\mathscr P_\alpha\) has degree at most \(d\), mean zero, and the finite Wiener-chaos decomposition

\[
\mathscr P_\alpha
=\sum_{\substack{2\le k\le d\\k\ {\rm even}}}
 \mathscr P_\alpha^{[k]}.
\tag{EM34}
\]

To check both the absence of a constant term and its spatial locality, use the finite Wick expansion of each monomial. Contract any number of pairs within each color. Each original color degree is odd, and contractions remove two factors, so every term left uncontracted still has an odd positive number of \(\Phi\) labels and an odd positive number of \(\Psi\) labels. It is a local Wick monomial of even total degree \(k\ge2\). Local contraction factors are entries of \(G/2\) on the fixed support and hence bounded constants. This also verifies that the degree-k component is still a finite fixed local polynomial in the two Gaussian fields.

For two translated degree-k Wick polynomials, the covariance consists entirely of k cross contractions: internal contractions have already been removed. Each is between sites in fixed support offsets. Consequently, for every fixed cylinder pair,

\[
\left|\mathbb E_{\Phi,\Psi}
\mathscr P_\alpha^{[k]}(\tau_z\Phi,\tau_z\Psi)
\mathscr P_\gamma^{[k]}(\tau_w\Phi,\tau_w\Psi)\right|
\le C_T(1+|z-w|_\infty)^{-k}.
\tag{EM35}
\]

The constant is uniform in \(z,w\), and there are only finitely many \(k\le d\). For overlapping or nearby supports use the finite Gaussian moments and enlarge the constant. Different chaos degrees are orthogonal, but no sign claim about their pair covariance is needed.

Write \(\mathscr Y_N^{[k]}=\sum|a|\mathscr P_\alpha^{[k]}\). The coefficient envelope and EM35 imply

\[
\boxed{
\|\mathscr Y_N^{[2]}\|_2\le C_TL N^{-1},
\qquad
\|\mathscr Y_N^{[k]}\|_2\le C_TL N^{-3/2}
\quad(4\le k\le d).
}
\tag{EM36}
\]

The first estimate is the weighted \(r^{-2}\) sum in EM17. For \(k\ge4\), the kernel is summable in dimension three. Its weighted double sum is bounded by its \(\ell^1\) norm times the coefficient \(\ell^2\) norm squared, which is \(O(L^2N^{-3})\). This proves the second estimate, including all source coincidences. An empty higher-chaos sum when \(d=2\) contributes nothing.

Nelson's dimension-independent Gaussian hypercontractivity, applied separately to each homogeneous chaos, is

\[
\|\mathscr Y_N^{[k]}\|_p
\le(p-1)^{k/2}\|\mathscr Y_N^{[k]}\|_2,
\qquad p\ge2.
\tag{EM37}
\]

For clarity, the primary second-quantization inequality quoted in §1 reads
\(\|\Gamma((p-1)^{-1/2})F\|_p\le\|F\|_2\).
On degree k, \(\Gamma(r)F=r^kF\), proving precisely EM37. Degenerate finite Gaussian covariance matrices are handled by representing the finite field as a linear image of a standard Gaussian vector; the degree-k Wick component is its k-th chaos.

Combining EM36, EM37, the finite number of even chaos degrees, and EM33 gives

\[
\|Y_N-\mathbb EY_N\|_{2m}
\le\|\mathscr Y_N\|_{2m}
\le C_TL\left[\frac{2m}{N}
                    +\frac{(2m)^{d/2}}{N^{3/2}}\right].
\tag{EM38}
\]

For general \(p\ge2\), choose the next larger even integer \(p'\le p+2\le2p\), use monotonicity of the original \(L^p\) norm, and absorb the fixed factor \(2^{d/2}\). This proves the sharper bound in EM11 with a constant independent of p. The finite-graph and infinite-source passage is as in §3.3; alternatively, degree at most d and EM37 make the Gaussian polynomial cutoffs Cauchy in every fixed \(L^p\) once they are Cauchy in \(L^2\).

Markov optimization now sharpens EM22 to

\[
\Pr\{|Y_N-\mathbb EY_N|>u\}
\le C\exp\left[-c\min\left(
 \frac{Nu}{L C_T},\left(\frac{N^{3/2}u}{L C_T}\right)^{2/d}
\right)\right].
\tag{EM39}
\]

Choose an even moment order bounded by a sufficiently small constant times the minimum in the exponent; each term in EM11 then lies below \(u/e\). Increase the prefactor to cover minimum smaller than four. This proves the all-u bound. Its two scales record the quadratic chaos and the summable higher chaos separately. This is a comparison theorem at the original measure, with no proposed Gaussian microscopic identification.

## 4. The actual conditional contact

Retain exactly the finite periodic two-site projection of NC3–NC5. Write \(X_N(h)\) for its raw centered anisotropic field, \(M_N(h)=\mathbb E[X_N(h)\mid\mathcal F_N]\), and

\[
V_N(h,g)=\sum_e\operatorname{Cov}(P_{N,e}(h),P_{N,e}(g)\mid\mathcal F_N),
\qquad A_N(h,g)=V_N(h,g)-\mathbb EV_N(h,g).
\tag{EM23}
\]

Each two-site block touches eleven physical edges and has ten exterior neighbor spins. Expand the two touching-edge sums before taking their conditional covariance. This writes \(V_N(h,g)\) **exactly** as a finite sum of deterministic products of two physical edge coefficients, multiplying members of a fixed finite family of conditional covariance functions on those ten exterior spins. The coefficients are bounded by

\[
C_{h,g}N^{-3}(1+|b_e|/N)^{-8}.
\]

Each conditional covariance function is invariant under global reversal of its ten exterior spins: reverse both integrated interior spins at the same time. Its finite Walsh degree is therefore even and at most ten. No Taylor or Riemann approximation is needed for this centered representation. EM11 with \(d=10\) gives

\[
\boxed{
\|A_N(h,g)\|_p
\le C_{h,g}\left[\frac pN+\frac{p^5}{N^{3/2}}\right],
\qquad p\ge2.
}
\tag{EM24}
\]

The existing mean estimate from EL9 can be retained separately:
\(\mathbb EV_N(h,g)=\tau\langle Ph,Pg\rangle+O_{h,g}(N^{-1})\).
Thus this same bound, with an enlarged constant, also controls the deviation from the deterministic contact for fixed \(p\). The value and attribution of \(\tau\) are unchanged.

## 5. Closing NC fourth response without residual UI

For every fixed Schwartz test, the already proved ordinary covariance bound and elementary absolute source sum give

\[
\|M_N(h)\|_2\le C_h,
\qquad
\|M_N(h)\|_\infty\le\|X_N(h)\|_\infty\le C_hN^{3/2}.
\tag{EM25}
\]

The last inequality is only a finite-scale deterministic bound; it is not a uniform moment claim. For \(p\ge2\), put \(q=p/(p-1)\). Interpolation between these two norms and Hölder give

\[
\|M_N(h)M_N(g)\|_q
\le\|M_N(h)\|_{2q}\|M_N(g)\|_{2q}
\le C_{h,g}N^{3/p}.
\tag{EM26}
\]

Combine this with EM24:

\[
\boxed{
\mathbb E|A_N(h_1,h_2)M_N(h_3)M_N(h_4)|
\le C_h N^{3/p}\left[\frac pN+\frac{p^5}{N^{3/2}}\right],
\qquad p\ge2.
}
\tag{EM27}
\]

Already \(p=4\) proves \(O(N^{-1/4})\), using only the fourth moment of the **contact average**. For the sharper explicit form, choose \(p=\max(4,\log(2+N))\); then \(N^{3/p}\le e^3\). Write \(\ell_N=1+\log(2+N)\). The result is

\[
\mathbb E|A_N(h_1,h_2)M_N(h_3)M_N(h_4)|
\le C_h\left[\frac{\ell_N}{N}
                   +\frac{\ell_N^5}{N^{3/2}}\right]
=O_h(\ell_N/N).
\tag{EM28}
\]

In the exact fourth response decomposition NC25–NC26, EM28 controls the only term that previously required a residual-tail premise. All the remaining terms already use the contact's \(L^2\) bound, residual \(L^2\), and deterministic higher conditional-cumulant bounds. The separate root application will expand those finite cumulant terms and their constants; no higher conditional-cumulant theorem is needed for EM24 itself.

Consequently the former sufficient-premise conclusion NC27 has the following unconditional actual replacement:

\[
\boxed{
\sup_{\substack{F_N\ \mathcal F_N\text{-measurable}\\\|F_N\|_\infty\le1}}
|R_{X,N}^{(4)}(F_N;h_1,h_2,h_3,h_4)
 -R_{M,N}^{(4)}(F_N;h_1,h_2,h_3,h_4)|
\le C_h\left[\frac{\ell_N}{N}
                   +\frac{\ell_N^5}{N^{3/2}}\right]
=O_h(\ell_N/N)\longrightarrow0.
}
\tag{EM29}
\]

This compares two finite-scale derivatives at zero real tilt. It does not claim existence of either fourth-response limit individually. The tests are fixed, the supremum can depend on \(N\), and no support restriction on the exterior observable beyond the original conditional construction is added. For compact sources one may use NC's active-block conditioning to include every separated external observable.

## 6. What survives, and what fails, for the raw field

The estimate is strong enough for EM29 precisely because the random contact is a coefficient average of order \(N^{-3}\). Applying EM11 directly to a raw quadratic anisotropic source of coefficients \(N^{-3/2}\) gives only

\[
\|X_N(h)\|_p\le C_h p\,N^{1/2}.
\tag{EM30}
\]

Here \(d=2\); the source is centered by isotropy. This loses the directional cancellation already responsible for its much better ordinary bound \(\|X_N(h)\|_2=O(1)\). The proof uses absolute source coefficients before Wick comparison, so it cannot combine those two bounds to infer uniform \(p>2\) moments, square UI, or an exact law-limit covariance for the raw field or either of its residuals. The same limitation holds if one restates the comparison in terms of an auxiliary Gaussian quadratic form.

For completeness, an attempted ordinary three-edge cluster tree would give only \(\mathbb E A_N^4=O(N^{-3})\). Its fourth root, multiplied by the established \(N^{3/4}\) bound for \(\|M_NM_N\|_{4/3}\), yields \(O(1)\). The even-degree graph proof above is what crosses this threshold. The key step is EM14–EM15, rather than a dimensional guess for a connected current event.

At response order five, the same interpolation against three residual insertions would give

\[
\|A_N\|_p\,\|M_N(h_1)M_N(h_2)M_N(h_3)\|_q
\le C p^5N^{1/2+3/p},
\tag{EM31}
\]

which does not vanish. Thus EM29 is not an all-order response theorem. Additional residual tail control, or a cancellation specific to the fifth-response contact polynomial, is needed beyond it. Likewise, EM22 at the reference law does not justify deleting the random quadratic term in NC16 under a finite real tilt: the rare-tilt calibration in NC28 already shows why fixed polynomial controls alone do not do that.

The stronger all-p bound does not repair that inference: replacing NC28's rare probability by \(e^{-N}\) and its residual jump by \(N\) produces \(\|V_N-EV_N\|_p\le Cp/N\) for all \(p\ge2\), while the same fixed-tilt contact effect remains. This is an abstract non-Ising calibration; the root's separate fourth-contact application records its full derivation and a calibration of the logarithmic interpolation loss.

The diagonal reflection argument that gives SC7 was also examined as a possible route to raw higher moments. Its covariance sign is bilinear; insertion of a global source or a spectator square does not preserve the same reflection-positive form. No nonlinear slice inequality or uniform tilted-state SC7 has been proved, and neither is used here. The slow spectral atom in DR5 and the raw/residual square-UI equivalence in DR44 remain exactly as before.

## 7. Review boundary and original target

The principal chain to audit is finite allocation FKG, EM7 with repeated labels, the two marginal Wick bounds, the **same** positive Gaussian polynomial comparison EM33 at every even order, its separately odd chaos decomposition EM34, the two spatial scales EM36, and EM24. The exact NC fourth-response use is separately expanded by the root. The independent coarse graph proof EM15–EM21 should also be checked at its reverse cycle integration order, but the refined Gaussian-polynomial proof does not depend on it. Both proofs explicitly avoid an infinite-allocation or \(2\beta_c\) infrared estimate. All local functions are fixed and even; no extension to growing supports with uncontrolled Walsh degree is claimed.

This is a new unconditional fourth **contact comparison** at the contact normalization, contingent only on review of the displayed proof. It neither supplies the missing fixed-source stress norm nor a nonzero stress response. The original nonzero fixed-power full spin-field law, strict non-Gaussian amplitude, and higher Möbius covariance on every finite-admissible tuple remain unresolved. No original condition in [the full problem](../input/problem.md) has been weakened.
