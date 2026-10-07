# Independent review of the paired direct-insertion obstruction

Ising 3.3.1, 2026-10-07 UTC. This non-author review covers the complete frozen [ordinary-fold-direct-insertion-obstruction.md](ordinary-fold-direct-insertion-obstruction.md), DI1–DI12 and its stated limitations. Only this new scratch file was written; no existing proof, review or repository file was changed.

The bound author has 8,822 bytes, SHA256 `9768b9bdad3249b5efbf9005003ccead66284682a705e62a1686595fe7d95533`, and Git blob `41f14ee0e004aabf02eb64871652433b1ee16f66`. These identities were recomputed from the materialized bytes.

**Verdict: the exact finite example and its scope pass. No mathematical correction is requested.** It disproves a graph-uniform paired reverse comparison from full allocation covariance to simultaneous direct insertion, even after optimizing every deterministic order. It does not disprove a same-profile four-source sum, a sum over pairings, or a theorem restricted to the actual full three-dimensional critical state.

## 1. The stated allocation is an actual ordinary spatial fold

The physical graph is the finite induced nearest-neighbor line from `-L` to `L+1`, with uniform positive coupling and free boundary. Reflection about `1/2` gives two identical path layers, side couplings beta, and just the central rung at beta. Thus DI1 is exactly one folded ordinary Ising ferromagnet.

On a free zero-field tree, changing variables from spins to one uniform reference spin and the edge products makes those edge products independent, each with mean `t=tanh beta`. The variable `alpha_j=sigma_j tau_j` is the product of the `2j+1` physical bonds between the two reflected sites. Its initial value is the central bond, while each ratio `alpha_j/alpha_(j-1)` uses two previously unused side bonds. Those ratios are mutually independent and have mean `rho=t^2`. Hence the initial bias, transition matrix and means in DI2 follow, with `m_j=t rho^j`.

The equivalent attractive allocation-chain coupling is also correct:

`K=(1/2)log cosh(2 beta)`, `tanh K=t^2`.

The boundary factor is `exp(beta alpha_0)` after removing a constant. Conditional on the allocation, an induced color path has coupling `2 beta`, so a correlation across a same-colored interval of length ell is `tanh(2 beta)^ell`. Deleting that interval at any point disconnects its two endpoints. Color tails outside the interval cannot change this tree correlation. Finally, with `p=(1+t^2)/2`, `tanh(2 beta)=t/p`, exactly as in DI3.

## 2. Exact covariance and its strict positivity

For `a<b<c<d`, write `ell_1=b-a`, `ell_2=d-c`, `g=c-b`. A plus run from a to b has probability `(1+m_a)p^ell_1/2`; a minus run from c to d has probability `(1-m_c)p^ell_2/2`. Given the first run ends at `alpha_b=+1`, the g-step transition to `alpha_c=-1` has probability `(1-rho^g)/2`. Multiplying the run probabilities by the conditional color factors replaces each `p^ell` by `t^ell`. This independently reproduces all three expectations in DI5.

Subtracting the joint expectation from the product of marginal expectations gives

\[
-\operatorname{Cov}(F_{ab},G_{cd})
=\frac{t^{\ell_1+\ell_2}}4(1+m_a)(\rho^g-m_c)
=\frac14 t^{\ell_1+\ell_2+2g}(1+m_a)(1-m_b).
\]

The second equality uses `m_c=m_b rho^g`. At every finite beta>0, `0<t<1` and `m_b<1`, so the quantity is strictly positive. There is no missing run factor, normalization or factor two. Taking `a=r,b=2r,c=3r,d=4r` gives exactly DI7: exponent `4r`, and endpoint factors `1+t^(2r+1)` and `1-t^(4r+1)`.

The connected interpretation also holds. Conditional means of each color spin vanish; the two colors are conditionally independent. Thus the crossed two-point contractions vanish, and `-kappa(s_a,s_b,d_c,d_d)=-Cov(F_ab,G_cd)`. The computed quantity is a normalized connected covariance in the actual finite law, rather than an unnormalized allocation weight.

## 3. Zero direct insertion for every reveal order

The exact function `F_ab` depends only on allocation bits in `[a,b]`, and `-G_cd` only on those in `[c,d]`. Therefore its full pointwise single-bit addition derivative is identically zero outside the respective interval. The intervals are disjoint, so at every pivot at least one of the two derivatives is the zero function.

This fact is deterministic in the pivot index and does not depend on which allocation bits have been revealed. Its conditional expectation remains zero for every reveal past. Both the unweighted `J_eta` and the Doob-weighted version therefore vanish for every deterministic permutation eta. This proves DI9–DI10 without replacing either conditional mean by an unconditional one.

The same conclusion holds for the smaller retained connector energy. On the half-path with pivot i removed, its two neighbors lie in separate components. A two-neighbor separated connector for sources a,b can be nonzero only when i lies strictly between a and b. The source/neighbor distinctness restriction can shrink this allowable interval, and cannot enlarge it. For c,d the allowable interval is disjoint. At every pivot one connector is therefore structurally zero for every induced color domain. Both the complete sum and its maximum over orders are zero, proving DI11.

These arguments use the complete derivatives before discarding contact, higher-star or FK covariance terms. Thus restoring such omitted local terms cannot repair this particular paired comparison.

## 4. The exact reveal decomposition

Fix a reveal past and let `p` be the conditional probability of the current bit being one. Let `E_1,E_0` denote the conditional laws of the other bits, and `H_1,H_0` the functions with that bit fixed. Then

`delta_i H=E_1 H_1-E_0 H_0`,

whereas

`E(partial_i H | past)=p(E_1 H_1-E_1 H_0)+(1-p)(E_0 H_1-E_0 H_0)`.

Their difference is exactly

`p(E_1 H_0-E_0 H_0)+(1-p)(E_1 H_1-E_0 H_1)`,

as in DI12. Both restricted functions are increasing when H is increasing. Conditional FKG orders `E_1` above `E_0`, including after a fixed past has been revealed, so both displayed transport terms are nonnegative. No monotonicity of the direct derivative itself is required.

Doob covariance uses `p(1-p) delta_i F delta_i(-G)`. Expanding these full increments produces direct-direct, direct-transport and transport-transport contributions. The first is identically zero here, while their total is the strictly positive covariance already computed. Thus at least one contribution involving the conditional distribution change is essential, for every deterministic reveal order. The note correctly does not claim that the covariance consists solely of the transport-transport term.

## 5. Scope and evidence boundary

The example works at any fixed beta>0, including the numerical value beta_c of the full cubic model. Its graph remains a finite induced line. It is not the full-lattice critical Gibbs law, does not retain the three-dimensional smooth-source normalizer, and does not establish a positive limiting amplitude: DI7 decays as r grows.

It follows that no graph-uniform paired inequality `full covariance <= C max_eta J_eta` or `<= C max_eta I_ab|cd,eta` can hold with finite C. However, the same-profile source sum contains many other ordered quadruples and pairings. In particular crossed pairs such as `ac|bd` have overlapping pivot intervals. The calculation has not ruled out compensation from those terms. The manuscript explicitly preserves this distinction and does not assert a counterexample to the active Gamma amplitude problem.

The comment about an independent-copy block theorem identifies a different full conditional-covariance certificate. Its external theorem is not an input to DI1–DI12 and was not freshly audited here. This review is based on the complete finite author argument, independent tree-variable and covariance calculations, and the retained connector/reveal definitions from the ordinary-fold interface. No numerical enumeration or new external primary theorem is needed for the finite counterexample.
