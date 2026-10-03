# Exact terminal compression before noise interpolation

Written 2026-10-03. Baseline: `1f3623bf2f4f1a35261f6f425238d31994354384`. This note advances the arbitrary-source comparison route without assuming a general weighted information inequality. It removes all loop-conditioning costs for blocks with at most three active noise terminals. It does not construct the critical cubic-lattice limit.

## 1. A three-terminal marginal is exactly a latent star

Let `mu` be a finite, zero-field, free-boundary ferromagnetic Ising law. Choose three distinct vertices and write

\[
a=\mathbb E_\mu[\tau_1\tau_2],\qquad b=\mathbb E_\mu[\tau_1\tau_3],\qquad c=\mathbb E_\mu[\tau_2\tau_3].
\tag{1}
\]

Global sign symmetry and Fourier inversion on three binary variables give the *complete* marginal law

\[
\mu_T(y)=\frac18(1+a y_1y_2+b y_1y_3+c y_2y_3).
\tag{2}
\]

The correlation inequalities needed below are

\[
a,b,c\ge0,\qquad ab\le c,\quad ac\le b,\quad bc\le a.
\tag{3}
\]

For completeness, these inequalities have a direct two-replica proof. The positive high-temperature expansion gives nonnegative two-spin correlations on every induced ferromagnetic graph. For independent replicas `tau, tau'`, put `x_i=(tau_i+tau'_i)/2`, `y_i=(tau_i-tau'_i)/2`. At each site exactly one of `x_i,y_i` is a sign and the other is zero. Conditional on their two supports, the nonzero signs are independent zero-field ferromagnets with couplings `2K` within their respective supports. The identity

\[
\operatorname{Cov}(\tau_1\tau_2,\tau_1\tau_3)
=2\mathbb E[x_1^2 y_2y_3+y_1^2 x_2x_3]\ge0
\]

therefore proves `c-ab>=0`; relabeling proves the other two inequalities. This argument uses finite spin sums, not any continuum claim.

Suppose first that `abc>0`. Define

\[
r_1=\sqrt{ab/c},\qquad r_2=\sqrt{ac/b},\qquad r_3=\sqrt{bc/a}.
\tag{4}
\]

All three numbers belong to `(0,1]` by (3). Let `R` be a fair sign and let independent signs `eta_i`, also independent of `R`, have means `r_i`. Set `tilde tau_i=R eta_i`. This is a latent ferromagnetic star, and

\[
\mathbb E[\widetilde\tau_1\widetilde\tau_2]=a,
\quad \mathbb E[\widetilde\tau_1\widetilde\tau_3]=b,
\quad \mathbb E[\widetilde\tau_2\widetilde\tau_3]=c.
\]

Its odd moments vanish. Equation (2) proves equality of the full marginal laws. A reliability equal to one is a deterministic auxiliary edge and may be contracted; it is not an infinite physical coupling inserted into the original graph.

If one of `a,b,c` vanishes, (3) implies that at most one is positive. The marginal is then either three independent signs, or one correlated pair and an independent sign. It is represented by a forest. Two terminals are represented by one edge of reliability `G(1,2)`; one terminal is a fair sign.

**Terminal lemma.** Every marginal on at most three vertices of a finite zero-field ferromagnetic Ising model is exactly the observed marginal of a ferromagnetic latent tree or forest. The construction requires no planarity, no restriction on internal cycles, and no small-coupling hypothesis.

## 2. The coefficient-one comparison on three terminals

Let `(X,H)` have an arbitrary joint law, with `H` square-integrable, independently of the Ising noise `tau`. Only the products `X_i tau_i` on a selected set `S` are observed. The first-spin law and target need not match the noise model.

For `S={1,2,3}`, form an independent bond configuration on the latent star by opening edge `i` with probability

\[
p_1=ab/c,\qquad p_2=ac/b,\qquad p_3=bc/a.
\tag{5}
\]

The degenerate cases use the forest above. For each bond configuration, let `P` consist of all relative products `X_i X_j` between observed vertices in the same bond component. Then

\[
\boxed{\operatorname{Var}(\mathbb E[H\mid(X_i\tau_i)_{i\in S}])
\le\mathbb E_{B}\operatorname{Var}(\mathbb E[H\mid P_{B,S}]).}
\tag{6}
\]

The bond pattern is an independent observed flag. The target's conditional mean given the flag alone is its original mean.

Here is the precise ingredient from [the noise-interpolation proof](cycle-syndrome-information-comparison.md). If an independent sign of mean `theta` acts on an observation alphabet by an involution, pairing opposite outcomes expresses the explained variance as

\[
F(\theta)=F(0)+\sum_y
\frac{\theta^2[p_0n_1-p_1n_0]^2}{p_0[p_0^2-\theta^2p_1^2]}.
\]

Each summand is increasing and convex in `theta^2`. Thus `F(theta)<=(1-theta^2)F(0)+theta^2F(1)`. Apply this successively to the independent latent-star signs. In the endpoint experiment, each open component has only an independent fair reference sign left unknown, so its observations contain exactly the relative first-spin products. This proves (6) for arbitrary input priors and signed targets.

The replacement has the original squared two-point connectivity:

\[
\boxed{\mathbb P_B(i\leftrightarrow j)=G(i,j)^2.}
\tag{7}
\]

Indeed, `p_1p_2=a^2`, and similarly for the other pairs. For three selected terminals the probability of connecting all three is `abc`. This higher connectivity matters; (7) alone does not characterize a valid information comparison.

The latent edges are *effective* edges. They are not independent bonds of probability `t_e^2` on the original cyclic graph. Consequently this result does not contradict the earlier square counterexample to that physical-edge replacement.

## 3. Exact gluing through a block tree

Consider connected finite blocks with disjoint edge sets. Distinct blocks meet, if at all, at single articulation vertices, and the block-articulation incidence graph is a tree. Fix the observation set `S`.

A block meeting the rest of the active graph at one articulation and containing no observation can be removed from the noise model: its partition function with that articulation spin fixed is independent of the fixed sign. Repeat this pruning. In each remaining block, call a vertex an active terminal if it is observed or if it is an articulation connecting that block to the remaining active graph. Count a vertex satisfying both conditions only once.

Assume each retained block has at most three active terminals. Integrate its other vertices and replace its active-terminal marginal by the tree from Section 1. The resulting graph is a tree or forest `T_eff`. To see that the *joint* noise law is preserved, an isolated block factor on its terminals is a constant multiple of its normalized free marginal. Gluing two such marginals at a fair articulation sign multiplies their product by two. This normalization is independent of that sign. Applying the exact equality of each block's terminal marginal therefore preserves the whole observed marginal after all articulations are summed. The incidence-tree hypothesis ensures that replacement cannot introduce a new cycle.

**Block theorem.** For every such graph, arbitrary first-spin prior, and arbitrary square-integrable target,

\[
\boxed{J_G(H;S)\le
\mathbb E_{B\text{ on }T_{\rm eff}}\operatorname{Var}(\mathbb E[H\mid P_{B,S}]),}
\tag{8}
\]

where each effective edge is opened with the square of its reliability. The coefficient is one, independent of the number and sizes of blocks, internal cycles, or source positions. The first-spin law is *not* replaced by a tree law; only the independent noise is compressed. Sources may lie at vertices that disappear from the noise graph.

Exact marginal equality also proves, for every selected pair,

\[
\mathbb P_B(u\leftrightarrow v)=G_G(u,v)^2.
\tag{9}
\]

Thus this comparison retains the original observed overlap covariance, unlike a bound that pays each block's worst-sector probability. It can be applied separately to every realization of an independent site mask for which the terminal-count hypothesis holds. An unqualified random-mask statement is not asserted if some realizations violate that hypothesis.

Two square blocks sharing one articulation, with two observations in each outer block, are a bipartite nearest-neighbor example with four observations and no cycle penalty. Arbitrarily long chains of cyclic blocks with at most three active ports are included. A fully observed two-dimensional or three-dimensional lattice box does not satisfy the block hypothesis.

## 4. Four active terminals already obstruct exact tree compression

On a homogeneous four-cycle with `0<t=tanh K<1`, the adjacent and opposite correlations are

\[
a=\frac{t+t^3}{1+t^4},\qquad b=\frac{2t^2}{1+t^4},\qquad a>b>0.
\tag{10}
\]

For any zero-field tree Ising law with nonnegative edge reliabilities, correlations between observed vertices are products of the reliabilities along the connecting path. Whenever all six observed correlations are positive, `d(i,j)=-log G(i,j)` is a tree pseudometric. For four vertices, the largest two of

\[
d_{12}+d_{34},\qquad d_{13}+d_{24},\qquad d_{14}+d_{23}
\]

must agree. An elementary proof removes degree-two vertices in the minimal connecting subtree: each pendant edge contributes equally to the three sums, and the possible central edge contributes to two of them. A zero central length is allowed. Therefore the *smallest two* of the corresponding correlation products must agree.

For the square these products are `{a^2,b^2,a^2}`, with a unique smallest value. This violates the tree condition. It rules out every exact ferromagnetic latent-tree representation of the four-terminal marginal, regardless of the number of hidden vertices. This is an obstruction to exact compression, not to a mixture representation or a different information comparison.

## 5. A double-current replacement needs more than matched replicas

A plausible alternative to cycle conditioning is to use the support of two independent sourceless currents. Its pair connectivity is exactly `G(u,v)^2`. Nevertheless it does not give (6) for all targets, even with matched Ising input and noise.

The exact certificate in [the checker](../checks/check_terminal_compression.py) uses vertices `0,1,2,3`, edges and tanh couplings

\[
(10,20,32,12,13):\quad (1/10,4/5,3/100,3/100,1/5),
\]

observes `S={0,2,3}`, and sets

\[
H=(X_0+X_2-20X_3)^2.
\]

Both spin systems have the same zero-field ferromagnetic law. Direct rational enumeration gives

\[
J-K_{\rm double\ current}
=\frac{494745613700967322185485304838612874465549387603744315926633527357666}{21283609775889639360283498783706302265198384123913352804678848791640625}
>\frac1{50}.
\tag{11}
\]

This target is a square with **signed** source weights. It disproves the arbitrary-target candidate, not its restriction to the original nonnegative sources. The three-terminal replacement (5) satisfies the required comparison on the same example.

The current calculation involves no cutoff in current multiplicity. For `A subset E`, the exact support CDF is

\[
\mathbb P(\operatorname{supp}(n_1+n_2)\subset A)
=\prod_{e\notin A}(1-t_e^2)
\left(\frac{Z_{\rm HT}(A)}{Z_{\rm HT}(E)}\right)^2.
\tag{12}
\]

This follows by setting currents outside `A` to zero in the two current partition functions and using `Z_0=prod cosh K_e times Z_HT`. Subset Moebius inversion gives an exact rational support law. The checker verifies every support CDF after inversion and all six squared-connectivity identities in the certificate graph. The exact Ising probabilities used independently are proportional to `prod_e(1+t_e x_u x_v)`. These formulas and the explicit data make (11) a reproducible finite certificate.

## 6. Evidence and what remains

The local verifier passed 846 arbitrary-prior/target comparisons on 141 terminal sets in seven graphs, including a cubic cell; six two-square-block comparisons and a full observed-law identity; and six four-terminal tree-metric guards. It also checks the signed-target current counterexample exactly. No rounded square roots, eigenvalues, or Monte Carlo acceptance are used: squared effective reliabilities are rational, and the star marginal is checked via its complete Fourier table.

The three-terminal lemma and block theorem have explicit proofs and a labeled self-review. The finite checks do not establish the missing `K <= C Lambda R` estimate, the nonnegative-source double-current candidate, or any critical continuum-limit clause. No independent-agent review, proof-assistant certification, or literature-wide novelty is claimed. The predecessor remains read-only.
