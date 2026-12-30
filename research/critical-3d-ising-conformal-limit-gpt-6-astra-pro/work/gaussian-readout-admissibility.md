# Gaussian readouts, the fourth defect, and a finite-mode obstruction

Written 2026-10-03, starting from `1f3623bf2f4f1a35261f6f425238d31994354384`. The fixed critical-lattice target is unchanged. This note returns from the auxiliary tree comparison to the actual two-replica fourth-defect mechanism. Its positive theorem holds on every finite ferromagnetic graph, including free cubic boxes; it does not prove an observation-uniform remainder estimate or the continuum limit.

The predecessor's [overlap-current note at the inherited commit](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/overlap-pin-current.md) gives the source-color versus source-geometry information balance. The argument below rederives the finite-spin ingredients without assuming its continuum claims. The new issue is which Gaussian coarsenings actually preserve the bound used by that mechanism.

## 1. Model, targets, and an exact identity

Let `G=(V,E)` be finite, with free boundary, zero field, finite couplings `K_e >= 0`, and two independent identically distributed Ising configurations `sigma,sigma'`. Fix nonnegative weights `w_i`, and write

\[
 M=\sum_iw_i\sigma_i,\qquad M'=\sum_iw_i\sigma'_i,\qquad
 \rho_i=\sigma_i\sigma'_i,
\]

\[
 A=\frac{(M+M')^2}{4},\qquad B=\frac{(M-M')^2}{4},\qquad
 V_M=\mathbb EM^2,\qquad \kappa_4(M)=\mathbb EM^4-3V_M^2.
\tag{1}
\]

For any observation `Y` whose conditional law depends on the spins only through `rho`, put

\[
 e(Y)=\mathbb E[M^2\mid Y],\qquad o(Y)=\mathbb E[MM'\mid Y],\qquad
 I_e(Y)=\operatorname{Var} e(Y),\quad I_o(Y)=\operatorname{Var} o(Y).
\tag{2}
\]

Replica exchange gives `E[M'^2|Y]=e(Y)`, hence `E[A|Y]=(e+o)/2` and `E[B|Y]=(e-o)/2`. Direct expansion of (1) and total covariance yield the exact identity

\[
\boxed{
2\bigl(I_o(Y)-I_e(Y)\bigr)
=-\kappa_4(M)+8\,\mathbb E\operatorname{Cov}(A,B\mid Y).
}
\tag{3}
\]

No sign assumption on the last term is implicit. In particular, data processing of the two information terms separately does not order their difference.

## 2. The overlap law and its positive association

For a color configuration `rho`, let `U={i:rho_i=+1}`. Conditional on `rho`, the unprimed spins have coupling `2K_e` on edges whose endpoints have the same color and zero coupling on all other edges. Therefore the two color classes are independent, and

\[
 a(U):=\mathbb E[A\mid\rho]
 =\left\langle\left(\sum_{i\in U}w_i\sigma_i\right)^2\right\rangle_{U,2K},
\quad
 b(U):=\mathbb E[B\mid\rho]=a_{V\setminus U},
\quad \operatorname{Cov}(A,B\mid\rho)=0.
\tag{4}
\]

Here the notation on the right means the corresponding susceptibility with the restricted weights, not the same numerical value for complementary sets. GKS domain monotonicity and `w_i >= 0` imply that `a(U)` increases with `U`, whereas `b(U)` decreases.

The overlap probability is proportional to

\[
 p(\rho)\propto Z_{2K}(U)Z_{2K}(V\setminus U).
\tag{5}
\]

A direct check of the required lattice condition is useful. For `v` outside `U`, expansion at the added vertex gives

\[
\frac{Z_{2K}(U\cup\{v\})}{Z_{2K}(U)}
=2\prod_{u\in U}\cosh(2K_{uv})
\sum_{\substack{D\subset U\\|D|\ {\rm even}}}
\left(\prod_{u\in D}\tanh(2K_{uv})\right)
\langle\sigma_D\rangle_{U,2K}.
\tag{6}
\]

Absent edges have coupling zero. Every term is nonnegative; adding vertices increases the old correlations by GKS and adds nonnegative terms and hyperbolic-cosine factors. Thus this ratio increases with `U`, proving log-supermodularity of `Z(U)`. Applying the same inequality to complements proves that (5) is log-supermodular. This is stronger than merely checking nonnegative pair correlations.

The only external finite-spin inequalities used here are GKS (nonnegative spin-product correlations and monotonicity when ferromagnetic couplings are added) and the finite FKG theorem (a positive log-supermodular measure associates increasing functions). The latter is the theorem of Fortuin--Kasteleyn--Ginibre, *Correlation inequalities on some partially ordered sets*, Communications in Mathematical Physics 22 (1971), 89--103, [DOI:10.1007/BF01651330](https://link.springer.com/article/10.1007/BF01651330). The application to induced sets and the observation likelihood is given explicitly above and below.

## 3. A volume-independent class of admissible Gaussian readouts

Observe

\[
 Y=L\rho+Z,\qquad Z\sim N(0,\Sigma),\qquad \Sigma>0,
\quad Q=L^{\mathsf T}\Sigma^{-1}L.
\tag{7}
\]

The matrix `L` is rectangular and may include signed, correlated, or redundant readouts. Extend it by zero columns at unobserved vertices. Noise is independent of the two replicas.

For a pair of vertices put `beta_ij=atanh(tanh(K_ij)^2)=(1/2)log cosh(2K_ij)`, with zero coupling at absent edges.

**Theorem 1.** If `Q_ij <= beta_ij` for all distinct sites, then

\[
\boxed{2\bigl(I_o(Y)-I_e(Y)\bigr)\le-\kappa_4(M).}
\tag{8}
\]

There is no graph-size, coupling, or observation-strength factor. No nonnegative lower bound on `I_o-I_e` is claimed for this general correlated-noise class.

**Proof.** For each output the likelihood, after removing a constant, is

\[
 k(y\mid\rho)\propto
 \exp\left((L^{\mathsf T}\Sigma^{-1}y)\cdot\rho
 -\sum_{i<j}Q_{ij}\rho_i\rho_j\right).
\tag{9}
\]

Its diagonal quadratic term is constant because `rho_i^2=1`. The fields may have any signs. First establish the elementary lattice slack of the original overlap law. Remove the edge `ij`, keeping every other coupling and the fixed colors away from these sites. The resulting overlap law is log-supermodular by Section 2. Restoring the edge multiplies each of the two same-color partition weights by

\[
 \cosh(2K_{ij})\bigl(1+\tanh(2K_{ij})\langle\sigma_i\sigma_j\rangle_{\mathrm{same\ color},\,ij\ \mathrm{deleted}}\bigr)
 \ge\cosh(2K_{ij}),
\]

by GKS, and leaves the two opposite-color weights unchanged. Normalizing constants cancel in the cross ratio. Consequently, for every fixed outside-color pattern,

\[
 \frac{p(++)p(--)}{p(+-)p(-+)}\ge\cosh^2(2K_{ij})=e^{4\beta_{ij}}.
\tag{9a}
\]

The Gaussian likelihood multiplies this ratio by `exp(-4Q_ij)`. The asserted matrix condition therefore makes the posterior log-supermodular, even when the likelihood alone is not. By (4) and posterior FKG,

\[
 \operatorname{Cov}(A,B\mid Y=y)
 =\operatorname{Cov}_{p(\rho\mid y)}(a(U),b(U))\le0.
\]

Equation (3) proves (8). The same proof allows independent mask flags and exact coordinate pins, by conditioning on the flags and restricting to the pinned sublattice. A simpler sufficient condition is a log-supermodular likelihood, corresponding to `Q_ij<=0`; (9a) shows how the fixed interaction permits additional Gaussian readouts. Gaussianity is needed only for the matrix criterion. QED.

Diagonal `Q` recovers the sitewise Gaussian observation mechanism. Rows proportional to coordinate differences give graph-Laplacian precision matrices and are also admissible. Some positive precision entries are allowed on interacting edges, up to the exact local budget in (9a). A positive sum over nonadjacent vertices does not satisfy the criterion.

For a fixed finite graph let `Y_s=sqrt(s)L rho+Z`. A finite-mixture Taylor expansion at zero signal gives

\[
 I'_e(0)=0,\qquad I'_o(0)=r^{\mathsf T}Qr,
\qquad r_i=\operatorname{Cov}(MM',\rho_i)=F_i^2,
\quad F_i=\mathbb E[M\sigma_i].
\tag{10}
\]

The even derivative vanishes by reversal of one replica. Formula (10) does not bound the second-order remainder uniformly in graph size. Obtaining such a bound on the inverse-bubble scale is still the substantive missing estimate.

## 4. Rank, information budget, and a diagonal comparison

**Theorem 2.** For any positive-semidefinite `Q` with nonpositive off-diagonal entries, let `N_act` count its strictly positive diagonal entries. Then

\[
\boxed{N_{\rm act}\le2\operatorname{rank}Q\le2\dim Y.}
\tag{11}
\]

Also, with `D=diag(Q_ii)`,

\[
\boxed{Q\preceq2D.}
\tag{12}
\]

For every nonnegative vector `r`,

\[
 r^{\mathsf T}Qr\le\sum_iQ_{ii}r_i^2
 \le\|r\|_\infty^2\operatorname{tr}Q.
\tag{13}
\]

**Proof.** A zero diagonal in a PSD matrix forces its row and column to vanish. On the active coordinates put `D^{-1/2} Q D^{-1/2}=I-C`. The matrix `C` is symmetric, entrywise nonnegative, and has zero diagonal. Positivity gives its largest eigenvalue at most one. For a symmetric nonnegative matrix its spectral radius is that largest eigenvalue, so all its eigenvalues lie in `[-1,1]`. Consequently `I-C` has eigenvalues in `[0,2]` and trace `N_act`. Its rank is at least `N_act/2`, proving (11); its upper bound by `2I` gives (12). The off-diagonal signs directly give (13). QED.

Disjoint coordinate differences attain `N_act=2 rank Q`, so the factor two cannot be lowered. A connected irreducible active precision block has rank at least its size minus one, by simplicity of the Perron eigenvalue.

After whitening the outputs, (12) explicitly makes the readout a randomized degradation of independent site observations with precision `2D`: set `A=L(2D)^{-1/2}` on the active sites and add independent Gaussian noise of covariance `I-AA^T` after applying `A`. This compares each explained variance separately; it does not order their difference in (8).

The sign criterion is exactly the criterion for Gaussian likelihoods to preserve the FKG lattice condition uniformly over all finite ferromagnetic models: necessity follows by taking the model with all couplings zero. For a particular interacting model, a sufficiently small positive `Q_ij` can in principle be absorbed by existing strict lattice inequalities. Thus (11) alone is not a necessity theorem for every possible readout on one fixed model. The next section addresses that qualification for cubic boxes.

## 5. Exact admissibility and a sharp rank obstruction on cubic graphs

**Theorem 3.** Take a finite induced subgraph of `Z^3`, with arbitrary finite nearest-neighbor ferromagnetic couplings and free boundary. The posterior overlap law under (7) satisfies the FKG lattice condition if and only if

\[
\boxed{Q_{uv}\le\beta_{uv}\quad(u\ne v).}
\tag{14}
\]

This is independent of the output value. In particular, `Q_uv<=0` for every nonadjacent pair, even at lattice distance two. Every such Gaussian experiment satisfies the sharp dimensional obstruction

\[
\boxed{N_{\rm act}\le4\operatorname{rank}Q\le4\dim Y.}
\tag{15}
\]

The hypothesis concerns the full posterior lattice condition, not just the covariance of the two particular source observables.

**Proof of necessity.** Sufficiency is Theorem 1. To show necessity, it is enough to find, for each pair `u,v`, an outside-color configuration at which (9a) is an equality. Begin with the bipartite checkerboard colors away from the two varying sites.

For adjacent `u,v`, the agreeing-color graph in each of the four assignments is a forest of stars. The direct edge is present exactly in the two same-color assignments. Every other edge factor depends on only one of the varying colors. Since an Ising forest has partition function `2^{|V|} product_e cosh(2K_e)`, the elementary ratio is exactly `cosh^2(2K_uv)`.

For nonadjacent `u,v` with at most one common neighbor, the agreeing-color graph is again a forest: the two potentially active stars are disjoint or meet at one fixed neighbor. There is no direct edge, so the same product-factorization argument gives ratio one.

The only remaining possibility in the cubic lattice is a same-parity pair with two common neighbors (a face diagonal). Flip the checkerboard color of one of these two common neighbors, and keep all other outside colors unchanged. Take the varying sites' checkerboard color to be plus. The plus-color agreeing graph has a single possible star center, the flipped common neighbor; the minus-color graph has at most the two varying star centers and only the other common neighbor can meet both. Each color graph is a forest for all four assignments. Again all edge factors depend on at most one varying color, and the elementary ratio is one. Boundary deletions and zero couplings do not invalidate the argument. A cubic pair cannot have more than two common neighbors.

All four weights are positive at finite couplings. The likelihood changes the elementary ratio by `exp(-4Q_uv)`; linear fields cancel. The exhibited exact slack therefore requires (14).

**Proof of the rank bound.** In each of the two parity classes of the cubic lattice, sites are nonadjacent. The principal matrix of `Q` on its active sites in that class is PSD with nonpositive off-diagonal entries. By Theorem 2 it has at most `2 rank Q` sites. Summing the two classes proves (15).

**Sharpness.** On a cyclically labeled four-site plaquette with `tanh K=1/3`, take one scalar readout with row `L=(1,1,-1,-1)/4` and noise variance one. Then `Q=L^T L` has rank one and four active sites. Its two positive off-diagonal entries occur on edges, where `1/16<atanh(1/9)=beta`; all nonedge entries are negative. Thus (14) holds and the factor four in (15) is attained.

A fixed number of Gaussian output coordinates therefore cannot sample a growing cubic box through dense linear averages while retaining this posterior-FKG proof, even after using all the original model's available lattice slack. The result does not exclude a weaker conditional-covariance argument, nonlinear observations, or a controlled error in (8).

## 6. A finite square shows that coarsening can actually invalidate (8)

Use the four-cycle, a genuine induced plaquette of `Z^3`, with `t=tanh K=1/3` on every edge and `M=sigma_0+sigma_1+sigma_2+sigma_3`. First observe the noiseless color sum `C=sum_i rho_i`.

Conditional on `C=0`, there are four adjacent two-plus patterns and two alternating patterns. Write `u=tanh(2K)=3/5` and `c=cosh(2K)=5/4`. An adjacent pattern has two independent same-color edges, with `a=b=2+2u=16/5`; an alternating pattern has no agreeing edges, with `a=b=2`. Their conditional adjacent-pattern probability is `2c^2/(2c^2+1)=25/33`. Exact enumeration, or the induced partition functions, gives

\[
 \mathbb P(C=0)=\frac{528}{1681},\qquad
 \operatorname{Cov}(A,B\mid C=0)=\frac{32}{121}.
\tag{17}
\]

For the other possible sums, one of the color susceptibilities is constant, so its conditional covariance with the other is zero. Therefore (3) gives

\[
\boxed{
 2\bigl(I_o(C)-I_e(C)\bigr)-(-\kappa_4(M))
 =\frac{12288}{18491}>0.
}
\tag{18}
\]

This is an actual violation of the fourth-defect upper bound under coarsening, not merely failure of a sufficient matrix condition.

It persists for an explicit finite-noise Gaussian readout,

\[
 Y=5C+Z,\qquad Z\sim N(0,1).
\tag{19}
\]

Decode `C` to the nearest value in `{-4,-2,0,2,4}`. The error probability is at most `2 exp(-25/2)`. Since `E[MM'|C]` lies in `[-16,16]`, the loss of odd explained variance is at most `1024` times that probability. Even information can only decrease. Thus the violation in (19) is at least

\[
 \frac{12288}{18491}-4096e^{-25/2}
 >\frac{12288}{18491}
 -\frac{4096}{\sum_{j=0}^7(25/2)^j/j!}
 =\frac{2214888476672}{4966875109801}>0.
\tag{20}
\]

The Gaussian conclusion uses a rigorous tail bound and a rational exponential lower bound, not numerical quadrature. The coupling is an explicit finite-graph example, not the critical coupling of infinite `Z^3`. The example refutes extending (8) to arbitrary Gaussian coarsenings; it does not refute the critical scaling-limit target.

## 7. What this changes in the research route

Finite-dimensional smoothed observables can often be transferred through joint weak convergence with moment control. The present argument shows why replacing the complete microscopic observation by such observables is not automatically a route to a non-Gaussian contradiction: the fourth-defect inequality can be lost under exactly that coarsening. The new class (7)-(9) enlarges the valid readouts beyond independent site noise, but (15) prevents a fixed-rank dense Gaussian shortcut within the posterior-FKG method.

The remaining possibilities include obtaining uniform information control for a growing-rank admissible observation, proving a suitable quantitative replacement for the posterior covariance sign, or pursuing an independent mechanism for non-Gaussianity. None is supplied by the rank theorem. Pure-power normalization, full-law uniqueness, and special conformal covariance remain separate unproved obligations.

## 8. Verification

[The exact checker](../checks/check_gaussian_readout.py) compares full original two-replica probability/target tables with a separately coded same-color induced-Ising calculation. It checks rational posterior lattice inequalities and the covariance sign, singular PSD precision/rank examples, exact edge and nonedge lattice-slack saturation on a cube, a sharp four-site readout, and both forms of the plaquette counterexample. [The report](../output/gaussian-readout-checks.json) records the executed counts and the script hash.

This is a written proof plus self-review and independent computational implementations. It is not an independent-agent review, proof-assistant certificate, or claim of literature-wide novelty.
