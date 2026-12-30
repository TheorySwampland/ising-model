# A boundary-law obstruction for averaged current variance loss

Research batch 34, **Ising 3.3.2**, 2026-10-08. This contribution is by frontier_intake, with a [complete non-author review](review-boundary-law-gamma-obstruction.md) by branch_energy_audit. Root checked the initial star/triangle calculation, requested the complete note, then read and reconstructed the full derivation. Root requested the expectation-bracket clarification in BL2 before the final raw freeze. The [source index](../input/batch34-source-index.json) preserves that sole earlier notation revision, exact author text and canonical binding. Previously frozen PO, PA and BG texts are unchanged.

## 1. Finite laws and the exact scope of the obstruction

For a finite free zero-field ferromagnetic Ising graph K with finite pair couplings J_e >= 0, let G_K(x,y) = <sigma_x sigma_y>_K. For a deterministic nonnegative source f, restricted to every retained induced graph, set
\[
 X_f=\sum_x f_x\sigma_x,\qquad V_K(f)=\langle X_f^2\rangle_K.
 \tag{BL1}
\]
Sample two independent original sourceless integer currents on K, each with probability proportional to product_e J_e^{n_e}/n_e!, subject to empty boundary. Let C_z^K be the complete positive-union component of root z. Define
\[
 \Gamma_z^K(f)=
 E_K^{00}\left[\bigl(V_K(f)-V_{K\setminus C_z^K}(f)\bigr)^2\right],
 \qquad
 \Gamma_f(K)=\sum_z f_z\Gamma_z^K(f).
 \tag{BL2}
\]
The empty-graph variance is zero. No source change, conditioning, current truncation or replacement by a spin cluster law occurs.

We construct two finite graphs with exactly the same joint spin law on a common marked boundary B={a,b,z}, but different Gamma_z for the same boundary-supported source. Even the fully weighted Gamma_f differs when all three boundary source coefficients are positive.

Consequently there is no universal representation of these quantities by a fixed observable of any finite number of independent spin replicas restricted to B, with the same source coefficients and root labels and no additional graph-dependent parameters. More generally these quantities are not functions of that complete boundary spin law alone. This does not rule out full-graph clock observables, nonlocal representations, additional graph/coupling data, or useful inequalities rather than identities. The two graphs are not related by an induced-domain inclusion or an ordered coupling change, so this is not a monotonicity counterexample.

## 2. Two graphs with the identical marked spin law

The star S has vertices {a,b,z,c}, edges ac,bc,zc, and
\[
 \tanh J_{ac}=\tanh J_{bc}=\tanh J_{zc}
 =s=\sqrt{2/3}.
 \tag{BL3}
\]
The triangle T has vertices B and its three edges ab,az,bz all satisfy
\[
 \tanh J_e=r=1/2.
 \tag{BL4}
\]
Both graphs have finite strictly positive couplings. Their differing topology and inhomogeneous comparison are finite auxiliary constructions, not a homogeneous critical cubic model.

For the star, conditioning on sigma_c gives independent leaves with conditional mean s sigma_c. Every distinct boundary pair therefore has correlation s^2=2/3. For the triangle, the high-temperature partition polynomial is 1+r^3. The pair numerator is r+r^2, obtained from the direct edge and the complementary two-edge path. Thus every distinct boundary pair also has correlation
\[
 g=\frac{r+r^2}{1+r^3}=\frac23.
 \tag{BL5}
\]
Global spin-flip symmetry makes every odd boundary moment zero in both graphs. Fourier inversion on the three binary spins now gives the entire common boundary probability mass function:
\[
 \mu_B(\sigma_a,\sigma_b,\sigma_z)
 =\frac18\left[
 1+\frac23(\sigma_a\sigma_b+\sigma_a\sigma_z+\sigma_b\sigma_z)
 \right].
 \tag{BL6}
\]
It assigns probability 3/8 to each all-aligned assignment and 1/24 to each of the other six assignments. This proves equality of the complete joint law, not merely a subset of its moments.

## 3. Exact original double-vacuum root components

On a bridge, every sourceless current count is even. Its even partition sum is cosh J; the probability of a zero count is 1/cosh J. For two independent currents the union edge is therefore occupied with probability 1-sech^2 J=(tanh J)^2. In the star all parity constraints force each edge to be even independently, so its three union occupations are independent Bernoulli(g), with g=2/3.

For the triangle, the parity subgraph of one sourceless current is either empty or the complete three-edge cycle. The respective weights after factoring out product_e cosh J_e are 1 and r^3. Conditional on the empty parity, the even counts on different edges are independent. If either current has cycle parity, all three union edges are occupied. If both have empty parity, which has probability (1+r^3)^{-2}=64/81, the three union occupations are independent Bernoulli(r^2)=Bernoulli(1/4).

These statements sum the entire unbounded current-count law. They are exact parity/support factorizations, not count cutoffs. They yield the following exhaustive root-component tables:
\[
\begin{array}{c|ccccc}
 K=S,\ C_z & \{z\}&\{z,c\}&\{z,c,a\}&\{z,c,b\}&S\\ \hline
 P_S^{00}(C_z)&1/3&2/27&4/27&4/27&8/27
\end{array}
 \tag{BL7}
\]
and
\[
\begin{array}{c|cccc}
 K=T,\ C_z&\{z\}&\{z,a\}&\{z,b\}&T\\ \hline
 P_T^{00}(C_z)&4/9&1/9&1/9&1/3 .
\end{array}
 \tag{BL8}
\]
For example, the triangle singleton probability is (64/81)(3/4)^2=4/9: only the two incident edges must be absent. A specified two-vertex component has probability (64/81)(1/4)(3/4)^2=1/9. The remaining probability is the all-connected event. The star rows follow directly by exposing edge zc first and then ac,bc. Each row of probabilities sums to one.

## 4. Two-source root comparison

First take f=delta_a+delta_b in both graphs. The common boundary law gives V=2+2g=10/3. Deletion keeps precisely the original induced interactions on remaining vertices; it does not replace the graph by a boundary-equivalent effective model.

For the star components in the order of BL7, the remaining variances are 10/3, 2, 1, 1, 0. In the first case deleting the source-free leaf z leaves the a-c-b correlation g unchanged. In the second case deleting c disconnects a and b. The corresponding losses and squared averages are
\[
\begin{split}
 (L_C)_S&=(0,4/3,7/3,7/3,10/3),\\
 \Gamma_z^S(f)
 &=\frac{2}{27}\frac{16}{9}
   +\frac{8}{27}\frac{49}{9}
   +\frac{8}{27}\frac{100}{9}
 =\frac{136}{27}.
\end{split}
 \tag{BL9}
\]
For the triangle components in BL8, the remaining variances are 3,1,1,0. In particular deleting z leaves the original single edge ab with tanh J=1/2, so its two-source variance is 2+2r=3. Thus
\[
\begin{split}
 (L_C)_T&=(1/3,7/3,7/3,10/3),\\
 \Gamma_z^T(f)
 &=\frac49\frac19+\frac29\frac{49}{9}
   +\frac13\frac{100}{9}
 =\frac{134}{27}.
\end{split}
 \tag{BL10}
\]
The difference is 2/27, despite identical marked spin laws, identical source coefficients, and identical V. This first example has f_z=0, which is permitted in the nonnegative source class.

## 5. Positive boundary source and the fully weighted loss

The obstruction is not confined to a zero source coefficient at the root. Set f'=delta_a+delta_b+delta_z in both graphs. By BL6, V(f')=3+6g=7. Every root component contains z, so the remaining source is the same retained a,b source as in Section 4. Therefore the star losses in BL7 become 11/3,5,6,6,7, and the triangle losses in BL8 become 4,6,6,7. Direct substitution gives
\[
\begin{split}
 \Gamma_z^S(f')
 &=\frac13\frac{121}{9}+\frac{2}{27}25
   +\frac{8}{27}36+\frac{8}{27}49
 =\frac{851}{27},\\
 \Gamma_z^T(f')
 &=\frac49\,16+\frac29\,36+\frac13\,49
 =\frac{283}{9}=\frac{849}{27}.
\end{split}
 \tag{BL11}
\]
Each graph and f' are symmetric in the three boundary labels. The hidden center has source coefficient zero. Hence the original source-weighted quantities also differ:
\[
 \Gamma_{f'}(S)=\frac{851}{9},\qquad
 \Gamma_{f'}(T)=\frac{283}{3},\qquad
 \Gamma_{f'}(S)-\Gamma_{f'}(T)=\frac29>0.
 \tag{BL12}
\]
All three marked source coefficients are now strictly positive. The source is still supported on the common boundary; no hidden-center spin is included in the prescribed observation.

## 6. The precise representation obstruction and its limits

Let m be any positive finite integer. Under m independent spin replicas, the joint law of all observed boundary spins is mu_B tensor-power m in each graph. Therefore every single fixed real-valued observable of those boundary spins has the same expectation in the two models. Allowing that observable to depend on the common f or f' and root labels does not change this conclusion. BL9--BL12 contradict any proposed universal equality of such an expectation with Gamma_z or Gamma_f. The same argument excludes any deterministic functional of the complete marked boundary spin probability mass function alone.

A graph-dependent observable, coefficients supplemented by the internal couplings, observations of the hidden center, a full-graph replica/clock model, or nonlocal current information falls outside this obstruction. Neither graph is an induced subgraph of the other with retained ordered interactions. No sign of Gamma(H)-Gamma(A) for nested domains, coupling derivative, averaged B, or its negative part is established or refuted here.

In particular, the critical averaged-B budget remains open. The example explains why a proposed direct reduction of Gamma to a fixed marked-spin correlator needs additional information. It does not provide a critical scaling estimate, a Binder lower bound, or a counterexample to the original non-Gaussian conformal-limit goal.

## 7. Source and verification scope

This note uses the finite Ising and original double-vacuum definitions in BL1--BL2. It is self-contained: the spin marginals follow from conditioning and the three-edge high-temperature expansion; the current component probabilities follow by even/odd count summation; all induced-domain variances and squared averages are displayed exactly. No switching identity, SC response formula, stochastic-domination claim, numerical screening, external asymptotic theorem, or unproved Gamma monotonicity is a premise.

The notation aligns with the [published SM definition](https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-signed-remainder.md) and the [PO](https://github.com/TheorySwampland/ising-model/blob/6c70bd98794c053a8a1132d00dd7f54c6d565b94/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-partition-sign-obstruction.md) and [PA](https://github.com/TheorySwampland/ising-model/blob/6c70bd98794c053a8a1132d00dd7f54c6d565b94/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-partition-average-calibration.md) work on original averaged variance losses. These are context links; the finite proof above is self-contained. No claim of exhaustive historical novelty is made. This derivation does not adopt the BG theorem or the fresh even-current component result as an input. The separate non-author review records its complete mathematical reconstruction and final canonical reread.

The final raw contribution is frozen as one LF-terminated ASCII text. After freeze, the author received and completed a one-object assignment to store exactly that raw manuscript blob; the earlier notation draft was not separately stored by that assignment. It authorized no tree, commit, ref, Forum or other-unit changes. Historical no-write wording and the precise earlier notation map remain in the source index. Root assembles the canonical files and records publication only after successful complete readback.
