# Review of critical overlap-domain uniqueness

Date: 2026-10-07. Independent reviewer: root, not the author of [critical-deficit.md](critical-deficit.md). The complete main proof was read and its finite comparison and extremal passage were reconstructed. The additional theorem passes at its precise almost-sure, actual-overlap scope. No finite enumeration was needed for the mathematical claims.

The primary ADS statement was read directly at [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3). The peer's [boundary-normalized-variance-capture.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/boundary-normalized-variance-capture.md), pinned to 3697dfc93bba9aa679522cf7c0ab0f71cb6f657c, was read completely. Its §2 contains the finite actual-overlap comparison used here. The review does not certify the unavailable historical capsule mentioned in the peer status, or modify another unit's classification of it.

## 1. Which law is being integrated

This distinction is essential. The random graph in the theorem comes from two independent samples of the original infinite critical free state, not two plus-boundary samples. The finite argument first compares that actual marginal with a new reference overlap marginal, then evaluates the reference mean exactly.

For a finite original graph with coupling \(K\), the bijection
\[
 (\sigma,\tau)\longleftrightarrow(\sigma,\eta),\qquad
 \eta_x=\sigma_x\tau_x
\]
gives weight
\[
 \exp\!\left[\sum_{xy}K_{xy}\sigma_x\sigma_y(1+\eta_x\eta_y)\right].
\]
Summing over \(\sigma\) at fixed agreement set \(S\) therefore gives exactly
\[
 \nu_H(S)=Z_{2K}(S)Z_{2K}(V\setminus S)/Z_K(V)^2.
\]
There is no factor involving a conditional partition function missing from this marginal.

The finite auxiliary comparison is legal on a general two-color weight
\[
 e^{\sum a_i\eta_i}Z_{L^+}(S)Z_{L^-}(V\setminus S).
\]
The insertion formula (2.4) proves log-supermodularity of each partition function. Existing even correlations increase under addition of ferromagnetic vertices and edges; all new expansion terms and all hyperbolic-cosine factors are nonnegative. Complementing a subset exchanges intersections and unions and preserves log-supermodularity. Thus the product satisfies the FKG lattice condition, also after fixing coordinates.

Increasing only a plus-color coupling has likelihood ratio
\[
 1_{\{u,v\not\subset S\}}+
 1_{\{u,v\subset S\}}\cosh t
       [1+\tanh t\,\langle\sigma_u\sigma_v\rangle_{S,L^+}].
\]
It is increasing in \(S\). The value upon first including both endpoints is at least one, and further additions increase its two-point factor. FKG then proves stochastic increase. No analogous claim for simultaneous strengthening of both colors is used.

## 2. Checking the exterior alignment and its normalization

Fix the exterior overlaps to \(+1\) by increasing overlap fields. Add only plus-color couplings on a tree that connects the exterior vertices, and let those couplings tend to infinity. Each step is a finite monotone comparison. The tree may use auxiliary edges because it is a comparison graph; the original model being bounded remains unchanged.

After these limits, every exterior spin in both replicas equals one common sign \(\varepsilon\). Conditional on that sign, all extra-tree factors and all original exterior-edge factors are constants independent of interior spins. The interior exponent is
\[
 \sum_{\{i,j\}\subset B}K_{ij}(\sigma_i\sigma_j+\tau_i\tau_j)
 +\varepsilon\sum_{i\in B}h_B(i)(\sigma_i+\tau_i).
\]
It is the sum of two independent original-temperature Ising Hamiltonians with boundary sign \(\varepsilon\). Both signs induce the same overlap distribution. This explicitly checks the reference law and rules out an unnoticed \(Z_D\) tilt of the sort that invalidates naive shared-boundary replicas in other settings.

For that reference pair,
\[
 \mathbb E_{++}\left[(\sigma_x+\tau_x)/2\mid\eta_B\right]
 =R_B(S_+\cap B;x).
\]
On the plus color the field doubles; on the minus color the two original boundary fields cancel. Hence
\[
 \mathbb E_{\nu_H}R_B(S_+\cap B;x)
 \le\mathbb E_{\nu_B^{++}}R_B(A;x)=m_{B,H}^+(x).
\]
This is a single-site specialization of the peer's proved finite comparison. It is not an assertion that the actual conditional mean itself equals the plus-reference mean.

For a fixed finite \(B\), larger original free boxes eventually give exactly the same \(h_B\). The observable \(R_B\) depends only on finitely many overlap coordinates and is bounded. Ordinary local convergence of the two free states therefore passes the inequality to the actual infinite pair, without requiring a theorem about infinite random-domain conditional laws.

## 3. The genuine random-domain plus response is bounded above

For a deterministic active set \(S\), the finite plus state on \(S\cap B\), as a volume of the graph \(S\), has field
\[
 2\beta_c\,\#\{v\in S\setminus B:v\sim u\}.
\]
The reference \(R_B\) has field
\[
 2\beta_c\,\#\{v\notin B:v\sim u\}.
\]
Its internal graph is the same \(S\cap B\). The first field is pointwise no larger than the second, both are nonnegative, and ferromagnetic field monotonicity gives \(p_{S,B}(x)\le R_B(S\cap B;x)\). In particular, neighbors in \(B\setminus S\) create no field in either model. This is the comparison that makes the stronger extremal conclusion possible.

For the actual two colors it follows that
\[
 0\le\mathbb E p_{S_\pm,B}(x)\le m_B^+(x).
\]
At the original critical point the right side tends to zero for every fixed site along a box exhaustion, by ADS critical continuity and finite-volume plus convergence. This use is at \(\beta_c\) on the full original cubic graph, not a claim that \(2\beta_c\) is critical on the random domain.

For each fixed \(S\), its domain-plus magnetization decreases along the same exhaustion to \(p_S^+(x)\), once the site has entered the box. Fatou or bounded convergence gives zero expectation of this nonnegative limit. A countable intersection over all original sites and both colors gives one probability-one set on which every occupied site's plus magnetization vanishes.

On any graph in that set, the extremal plus/minus states have a monotone coupling, and spin flip gives
\[
 \mathbb P(\sigma_x^+\ne\sigma_x^-)
       =(\mathbb E\sigma_x^+-\mathbb E\sigma_x^-)/2=p_S^+(x)=0.
\]
The graph is countable and locally finite, with bounded incident coupling sum. The two extremal configurations agree almost surely at every vertex, and all DLR states lie stochastically between them. This proves uniqueness without an assumption of translation invariance, connectedness, or finite active components.

The all-plus overlap, which would give the ordered full lattice at \(2\beta_c\), is not covered: the theorem concerns an event of probability one under the actual critical pair. The argument gives no statement for arbitrary deterministic \(S\).

## 4. Total variation and full conditioning

At fixed \(S,B\), couple all finite-volume boundary conditions between the same extremal plus and minus systems. The probability that the extremal configurations disagree anywhere in \(W\cap S\) is at most
\[
 \sum_{x\in W\cap S}p_{S,B}(x).
\]
This bounds the total variation distance between any two boundary laws on that finite set, with total variation defined as half the \(l^1\) distance. Taking a supremum over boundary conditions is legitimate: only finitely many boundary sites affect \(S\cap B\), and the right side is independent of the choices. The resulting supremum is measurable as a function of the overlap.

The average under the actual overlap thus satisfies
\[
 \mathbb E\sup_{\xi,\zeta}
 \|\mu_{S_\pm\cap B}^{\xi}|_{W\cap S_\pm}
       -\mu_{S_\pm\cap B}^{\zeta}|_{W\cap S_\pm}\|_{\rm TV}
 \le\sum_{x\in W}m_B^+(x).
\]
There is no extra factor two for one color. Two product color laws have the sum of the two bounds. Boundary choices may depend on the complete overlap because the inequality was pointwise uniform before averaging. Conditioning the overlap distribution on an additional rare event, however, is a different measure and need not preserve the bound.

The local conditional Gibbs kernel of \(\sigma\), given \(\eta\), has exactly the doubled within-color interactions. The new uniqueness theorem consequently identifies its full conditional law as the product of the unique two color states. The peer already had a selected-free product disintegration by a separate proof; the present result strengthens phase uniqueness without claiming that earlier result as new.

## 5. Scope of the result and the direct fourth-defect exploration

The proof closes a phase-choice issue for almost every actual overlap graph. It does not give a uniform rate in \(S\), a uniform correlation length at \(2\beta_c\), or a fixed-ratio macroscopic capture estimate. The total variation estimate tends to zero for fixed finite \(W\); a growing set introduces its full site sum, which cannot be ignored.

The native source-average discussion in main §5 correctly retains the direction
\[
 \delta\le A_w.
\]
A lower bound on the augmented-cluster intersection \(A_w\) does not lower-bound \(\delta\). The peer's loop-sensitive correction and forest-only comparator remain separate inputs. This review's new mathematical certification is the reconstructed finite comparison, the random-domain extremal passage, and the stated boundary variation estimate; it does not certify a new three-dimensional collision lower bound.

No update is required to this unit's warning that the actual plane posterior and an overlap posterior are different observables. The new theorem does not substitute one for the other in the fixed \(h_*\) fourth-defect identity.

## Verdict

The main theorem and its actual-law averaged boundary variation estimate pass independent review. They may be used with the stated almost-sure and fixed-source quantifiers. The complete non-Gaussian conformal limit, a strict scale-independent fourth-defect margin, and the pure-power normalization remain unproved.
