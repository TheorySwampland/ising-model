# A partition-dilation criterion and a coefficient-one comparison on balanced squares

Written 2026-10-03, continuing the remote baseline `1f3623bf2f4f1a35261f6f425238d31994354384`. This note proves an arbitrary-prior information comparison without a cycle-conditioning penalty for a specified cyclic family. It does not prove the remaining weighted information estimate or any of the critical three-dimensional continuum-limit clauses.

## 1. Experiments and the distinction between two and three moments

Let `mu` be a globally sign-symmetric probability law on `{-1,1}^V`, used as an independent multiplicative noise. The first-spin system `X` has an arbitrary law, and the square-integrable target `H` may be any random variable jointly distributed with `X`. Noise and random flags are independent of `(X,H)`.

For a selected set `S`, write

\[
J_\mu(H;S)=\operatorname{Var}\!\left(\mathbb E[H\mid(X_v\tau_v)_{v\in S}]\right),
\qquad \tau\sim\mu.
\tag{1}
\]

A random partition `Pi` of `V`, independent of `(X,H)`, defines a second experiment. Its flag is revealed, together with all relative products `X_u X_v` for selected vertices in the same partition block. For a fixed partition, this information is denoted `P_{Pi,S}`; no absolute reference spin of a block is given away. Put

\[
K_Q(H;S)=\mathbb E_{\Pi\sim Q}\operatorname{Var}\!\left(\mathbb E[H\mid P_{\Pi,S}]\right).
\tag{2}
\]

The first-spin law is the original law throughout, including when only the noise is replaced by an effective graph. In particular a source at an unobserved or integrated noise vertex is not projected away.

For a subset `A` of vertices, let `chi_A(x)=prod_{v in A}x_v` and `tau_A=E_mu chi_A`. For a partition define

\[
k_A(\Pi)=\mathbf1\{\text{every block of }\Pi\text{ meets }A\text{ in an even number of vertices}\}.
\tag{3}
\]

Only even `A` are relevant after quotienting by the common spin sign. Squared-moment calibration is the collection of identities `E_Q k_A=tau_A^2`. It is stronger than calibration only of pair connectivity. The new condition is

\[
\boxed{\mathbb E_Q[k_Ak_B]=\tau_A\tau_B\tau_{A\triangle B}
\quad\text{for all even }A,B.}
\tag{4}
\]

Taking `B=emptyset` recovers the squared-moment calibration. Pair calibration alone is not used as a substitute for (4).

## 2. Exact criterion by isometric dilation

**Theorem.** Suppose every even Fourier coefficient `tau_A` is strictly positive. For a probability law `Q` on vertex partitions, condition (4) implies

\[
\boxed{J_\mu(H;S)\le K_Q(H;S)}
\tag{5}
\]

for every first-spin prior, every square-integrable target, and every selected set. Conversely, within the class satisfying *all* squared-moment calibrations, an all-prior/all-target comparison for the full selected set implies (4).

The strict positivity assumption holds for a finite connected ferromagnetic Ising model whose positive-coupling edges connect all the vertices: the high-temperature source expansion is strictly positive for every even source set. The applications with zero couplings below follow separately by continuity. No invertibility claim is made for arbitrary noise laws with unrelated zero Fourier coefficients.

### 2.1 Hilbert-space representation

Initially select all vertices. Work on the finite group `G={-1,1}^V/{common sign}` with normalized counting measure and its real `L2` inner product. Symmetrizing an arbitrary input density and target mass under common sign does not change either experiment: the noise's common output sign is uniform independently of the input and target, and every relative-spin observation is invariant under common sign.

Let `T` be convolution by the quotient noise probability. Its eigenvalue on `chi_A` is `tau_A`, so it is self-adjoint, positive, and invertible on this quotient. Let `P_Pi` be uniform conditional expectation onto the relative-spin observations of the partition. Equivalently it averages independent spin reversals of its blocks. It is an orthogonal projection, and

\[
P_\Pi\chi_A=k_A(\Pi)\chi_A,
\qquad \mathbb E_Q P_\Pi=T^2.
\tag{6}
\]

Use a strictly positive input density `p` relative to normalized counting measure and the target mass `f=p E[H|X]`. The raw posterior second moments are

\[
I_T(p,f)=\langle Tf,M_{Tp}^{-1}Tf\rangle,
\qquad
I_Q(p,f)=\mathbb E_Q\langle P_\Pi f,M_{P_\Pi p}^{-1}P_\Pi f\rangle.
\tag{7}
\]

Here `M_h` denotes multiplication by `h`. Subtracting the same squared mean `(E H)^2` gives (1)-(2).

Define `A f=(P_Pi f)_Pi` into the direct sum of the projection ranges, with the `Q`-weighted inner product. Then `A* A=T^2`; consequently

\[
V=AT^{-1},\qquad V^*V=1
\tag{8}
\]

is an isometry. On the direct sum let `W` multiply its `Pi` component by `P_Pi p`. These multipliers preserve their respective projection ranges and are strictly positive. Condition (4) is precisely the operator identity

\[
\mathbb E_Q[P_\Pi M_{P_\Pi p}P_\Pi]=T M_{Tp}T.
\tag{9}
\]

Indeed the matrix entry between characters `chi_A,chi_B` on the left is `E[k_Ak_B] p_hat(A triangle B)`: if both characters survive `P_Pi`, their product does also. The right entry is `tau_A tau_B tau_{A triangle B} p_hat(A triangle B)`. Hence

\[
V^*WV=M_{Tp}.
\tag{10}
\]

For completeness the inverse-compression inequality needed here has an elementary proof. For any isometry `V`, positive definite `W`, and vector `u`, put `z=(V*WV)^{-1}u`. Weighted Cauchy-Schwarz gives

\[
\langle u,z\rangle^2
=\langle Vu,Vz\rangle^2
\le\langle Vu,W^{-1}Vu\rangle\langle Vz,WVz\rangle
=\langle Vu,W^{-1}Vu\rangle\langle u,z\rangle.
\]

Thus

\[
V^*W^{-1}V\succeq(V^*WV)^{-1}.
\tag{11}
\]

Apply this to `u=Tf`. Since `VTf=Af`, equations (7)-(11) prove `I_Q>=I_T`, and therefore (5). This is a quadratic-information comparison; a Blackwell degradation is not asserted.

For priors with zero atoms, approximate by positive priors while keeping the finite conditional target function fixed. Terms of zero probability are omitted and the posterior second moments are continuous along this approximation. An arbitrary target may be replaced, for these observations, by `E[H|X]`; the alphabet is finite, so this conditional mean is a finite function on the support. This handles the stated square-integrable targets.

For partial selection, restrict the noise law and the random partition to `S`. Their characters are just the subsets of `S`, and (4) is inherited. Replace the target for this step by `E[H|X_S]`. This leaves both observed conditional means unchanged. It is a conditional-expectation identity for evaluating the experiment, not a change of the underlying source model. Finally average over any independently chosen, observed mask. Independent site BMS channels may also be converted to site erasures using the arbitrary-prior comparison already proved in the unit.

### 2.2 Necessity under full squared-moment calibration

Assume (6) and that (5) holds for every prior and target on the full quotient. At `p=1`, both expressions in (7) equal `||Tf||^2`. Perturb the prior to `p=1+epsilon h` for arbitrary mean-zero `h` and both signs of sufficiently small `epsilon`. Keep `f` fixed by using target `f/p`. Since the difference of the two sides is nonnegative and vanishes at zero, its derivative vanishes:

\[
\mathbb E_Q\langle P_\Pi f,M_{P_\Pi h}P_\Pi f\rangle
=\langle Tf,M_{Th}Tf\rangle.
\tag{12}
\]

Polarizing in `f` gives (9) for mean-zero `h`; the constant part follows from (6). Taking Fourier matrix entries yields (4). Thus (4) is necessary as well as sufficient in the stated fully calibrated class. The conclusion does not exclude comparators that preserve only pair correlations, allow a loss factor, or restrict the target/prior class.

## 3. A probabilistic interpretation using three replicas

Take three independent noise configurations `sigma^(1),sigma^(2),sigma^(3)` with law `mu`, and form

\[
U_v=\sigma_v^{(1)}\sigma_v^{(2)},\qquad
W_v=\sigma_v^{(1)}\sigma_v^{(3)}.
\tag{13}
\]

(The symbol `W_v` in this section is a sign, not the multiplication operator above.) Independence gives

\[
\mathbb E[U_A W_B]=\tau_A\tau_B\tau_{A\triangle B}.
\tag{14}
\]

Assign each block of a random partition an independent uniform color in `{-1,1}^2`; equivalently use two independent fair sign colorings on the *same* partition. The corresponding moment is `E_Q k_Ak_B`. Fourier inversion therefore makes (4) equivalent to a positive four-color partition representation of the joint field `(U,W)`.

A single coloring of this partition has exactly the ordinary two-replica overlap law. In particular

\[
\boxed{\mathbb P_Q(u\leftrightarrow v)=G_\mu(u,v)^2.}
\tag{15}
\]

Matching that single coloring is insufficient: the independent second coloring on the same partition imposes the third-moment compatibility. This explains why the double-current candidate in [the terminal note](terminal-compression-comparison.md) can have correct squared connectivity and yet fail an arbitrary-target comparison.

On an Ising tree, independent bonds of opening `t_e^2` satisfy (4). For any source set, a tree edge belongs to its unique parity subgraph exactly when one side contains an odd number of sources. The product `tau_A tau_B tau_{A triangle B}` has exponent two on the union of the parity subgraphs for `A,B`, and exponent zero elsewhere. This is precisely the probability that both source sets are even in every open component. Thus the criterion recovers the earlier tree theorem by a different proof.

## 4. An explicit positive representation for a balanced square

Let the noise graph be a four-cycle, with edge reliabilities `0<=t_e<1`, and set

\[
z=\prod_{e\in E}t_e,\qquad Z_{\rm HT}=1+z.
\]

Call the square **balanced** when

\[
\boxed{t_e^2\ge z\quad\text{for every edge }e.}
\tag{16}
\]

Every homogeneous square satisfies this condition. It allows nonhomogeneous squares and equality cases. When all reliabilities are positive, it says each edge reliability is at least the product of the other three.

For an edge subset `A`, denote by `pi(A)` its vertex-component partition. The following twelve partitions have weights; the three remaining partitions have zero weight:

\[
q_{\pi(\varnothing)}=\frac{\prod_e(1-t_e^2)}{(1+z)^2},
\tag{17}
\]

\[
q_{\pi(\{e\})}=\frac{(t_e^2-z)\prod_{f\ne e}(1-t_f^2)}{(1+z)^3}
\quad\text{for the four single-edge subsets},
\tag{18}
\]

\[
q_{\pi(A)}=\frac{(t_A^2+z)\prod_{e\notin A}(1-t_e^2)}{(1+z)^3},
\qquad t_A=\prod_{e\in A}t_e,
\quad |A|=2,
\tag{19}
\]

\[
q_{\{V\}}=\frac{z\sum_e t_e^2+\sum_e\left(\prod_{f\ne e}t_f\right)^2}{(1+z)^3}.
\tag{20}
\]

The two-edge subsets give four triple-plus-singleton partitions and two adjacent-pair matchings. The missing partitions are a lone diagonal pair (two possibilities) and the diagonal-pair matching. Equations (17)-(20) have no division by any individual `t_e`, so zero couplings cause no singularity.

**Square theorem.** The displayed weights sum to one. Under (16) they are nonnegative and satisfy (4) for the original square noise law. Thus they give the coefficient-one comparison (5) for arbitrary priors, targets, and selected sets, preserving the original squared moment hierarchy and pair connectivity. This is not independent percolation with probabilities `t_e^2` on the original edges.

### 4.1 Derivation from the three-replica edge expansion

At a vertex, define the orientation `R=sigma^(1)sigma^(2)sigma^(3)` and color `c=(U,W)` from (13). The inverse map is

\[
(\sigma^{(1)},\sigma^{(2)},\sigma^{(3)})=(RUW,RW,RU).
\]

Under the uniform measure, orientations and colors are independent and uniform. For an edge put `r=R_u R_v`. The product of its three high-temperature factors is exactly

\[
\boxed{(1-t^2)(1-tr)+4t(t+r)\mathbf1_{\{c_u=c_v\}}.}
\tag{21}
\]

Indeed, the three color representatives have all relative signs positive when the colors agree, and two negative relative signs otherwise. The two cases are `(1+tr)^3` and `(1+tr)(1-tr)^2`, respectively.

Expand the second term of (21) on an edge subset `A`. Summing the orientations retains precisely even edge subsets `L`. Relative to the independent uniform color measure, the coefficient is converted to a partition probability by dividing by `4^{|V|-k(A)}`. The resulting signed weight for the subset is

\[
\frac{4^{|A|+k(A)-|V|}\,t_A\prod_{e\notin A}(1-t_e^2)}{Z_{\rm HT}^3}
\sum_{\substack{L\subset E\\\partial L=\varnothing}}
(-1)^{|L\setminus A|}\,t_{A\triangle L}.
\tag{22}
\]

No assertion of positivity is made for (22) on general graphs. On a square the even subsets are just `emptyset,E`. For `|A|<=2`, substituting them gives (17)-(19). All four spanning paths and the full cycle induce the same all-connected partition. Summing their weights gives (20): the potentially negative spanning-path terms cancel against part of the full-cycle term.

Equation (22) is an exact expansion of the complete joint color law, not merely of its pair moments. Hence the square weights have total mass one and satisfy (14), proving (4). Condition (16) is exactly what makes the four weights (18) nonnegative; all other weights are automatically nonnegative. For positive couplings the abstract theorem applies directly. The zero-coupling cases follow either from the remaining forest or by a limit through balanced positive squares. Finite spin probabilities and the finitely many partition probabilities are continuous in this limit.

### 4.2 Homogeneous form

For a homogeneous square with reliability `t`, write its opposite correlation as

\[
b=\frac{2t^2}{1+t^4}\in[0,1),
\qquad a=\frac{t+t^3}{1+t^4},
\qquad a^2=\frac{b(1+b)}2.
\]

The weights reduce to

\[
q_{\rm empty}=(1-b)^2,\qquad
q_{\rm each\ single\ edge}=\frac{b(1-b)^2}{2},
\]

\[
q_{\rm each\ two\ edges}=\frac{b^2(1-b)}2,\qquad
q_{\rm all}=b^3.
\tag{23}
\]

Their multiplicities are `1,4,6,1`, respectively. In particular the construction remains well behaved both at weak coupling and in the limit `t` tending to one. The physical theorem assumes finite couplings; endpoint limits are auxiliary consistency checks.

## 5. Gluing an unbounded number of cyclic blocks without loss

Suppose finite zero-field noise blocks meet only at single articulation vertices and their block-articulation incidence graph is a tree. Assume each block has a positive four-color partition representation of its three-replica field. Sample these block partitions independently, identify common vertices, and merge the incident partition components. This defines a global partition law.

The three-replica color at an articulation is uniform on four colors, independently of each block's partition. Conditional on that color, the color fields in the adjacent blocks are independent. This follows from conditional independence of the three Ising replicas at their articulation spins and from common-sign symmetry: the conditional color law of a block depends on its three root spins only through their color. Thus the gluing of the original color laws agrees exactly with the gluing of the partition colorings. The global partition satisfies (4).

**Block closure.** Equation (5), with coefficient one and the original squared connectivity (15), holds for any tree of balanced-square and ordinary-edge blocks, with arbitrary first-spin prior, target, and observations. The number and depth of the square blocks incur no prefactor. Exact at-most-three-terminal replacements from [the compression theorem](terminal-compression-comparison.md) may also be used where their active-terminal hypothesis applies.

In particular every homogeneous square-cactus graph is covered, including sources and observations on every vertex. This extends beyond tree noise and beyond a single cyclic block. It does not cover cubic boxes with overlapping plaquettes: those plaquettes share edges or belong to larger biconnected blocks, rather than being attached only at single articulations. The theorem is a comparison with `K_Q`, not a bound on `K_Q` in terms of `Lambda_D(q) R_D(q)`.

## 6. The balance obstruction and its exact scope

Four colors can realize every equality partition of four vertices. Evaluating a partition-color mixture on a color assignment whose equality partition is `rho` gives

\[
\mathbb P(c)=\sum_{\pi\preceq\rho}q_\pi\,4^{-k(\pi)}.
\tag{24}
\]

Ordered by refinement, these fifteen equations are triangular with nonzero diagonal. Therefore a four-color partition representation on four vertices has *unique* weights, even if signed weights are allowed. The exact expansion (17)-(20) consequently lists the only possible weights for the square three-replica law.

For example, with reliabilities `(1/16,1/2,1/2,1/2)` in cyclic order, the weight of the partition joining just the first edge is

\[
\boxed{q_{01\mid2\mid3}=-\frac{128}{79507}<0.}
\tag{25}
\]

Thus no positive four-color partition representation exists for that square. By the necessity theorem, no partition comparator simultaneously matching the *whole* squared moment hierarchy can dominate this noise for every prior and target. This does not exclude a comparator calibrated only on two-point functions, an estimate with a prefactor, or a comparison restricted to nonnegative Ising-square targets. It is not a counterexample to the critical-lattice target.

## 7. Checks, provenance, and the unsolved estimate

The [exact checker](../checks/check_partition_dilation.py) compares (17)-(20) against original three-replica color probabilities, their complete even-character third-moment tables, and arbitrary-prior information kernels. Seven balanced parameter sets give 448 third-moment identities; the seven sets plus the unbalanced certificate give 2,048 full color-atom identities. There are 21 exact positive-semidefinite certificates covering *all target functions* for the tested positive priors, using rational Schur complements with exact zero-pivot checks, and 112 partial-mask comparisons. A fully observed two-square graph has 144 combined partitions and passes 256 moment identities, 32 direct three-replica atom identities, and two information comparisons. See [the report](../output/partition-dilation-checks.json), which hashes the checker and its separately enumerating helper.

The proof uses finite Fourier analysis, conditional expectation, and the explicitly proved inverse-compression inequality. Information-percolation methods have prior literature, including Abbe and Boix-Adsera, *Subadditivity Beyond Trees and the Chi-Squared Mutual Information*, arXiv:1902.02431v1. That source supplies context, not a claim that it states the present criterion or square formula. Literature-wide novelty has not been established. The derivation and checker have a labeled self-review, not independent-agent or proof-assistant certification.

This batch removes the exponential cycle-sector cost on an unbounded family of cyclic graphs while retaining the original squared correlations. Two essential steps remain separate: a uniform source-weighted bound on `K_Q`, and a construction/comparison for the overlapping-cycle geometry of actual cubic boxes. The pure-power normalization, full field-limit uniqueness, non-Gaussianity, and special conformal covariance of the fixed critical Ising model remain unproved in this unit.
