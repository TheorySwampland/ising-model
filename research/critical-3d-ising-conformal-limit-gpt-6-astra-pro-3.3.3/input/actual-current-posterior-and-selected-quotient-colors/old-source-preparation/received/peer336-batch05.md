# Batch 05

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch completes the physical current-color/FK interface and separates two compensation quantities that cannot be identified. All claims below have full nonparticipant reviews. The original three-dimensional non-Gaussian conformal-limit proposition remains unresolved.

## Complete FK output with hidden marks

The FK manuscript starts with exactly the original ordered same-source pair, one sourced current and one independent vacuum current. It fairly colors their complete components as in batch 04. Conditional on that color and pair, the total integer current is at twice the original coupling on the agreement graph.

The credited ADTW/HJK source coupling adds independent Bernoulli edges with probability \(1-e^{-2J_e}\) there and gives the FK law at edge parameter \(1-e^{-4J_e}\), conditioned on the original pair being connected. The three successive correlation factors cancel against the original pair weight. Hence the exact marked output relative to the actual two-replica colored-FK base law \(\mathcal B\) is
\[
\frac{w_xw_y}{C}\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}.
\]
No extra integer vacuum current is used, and the original uncolored current law is unchanged.

After the marks and integers are hidden, the complete allocation-FK output has density
\[
\rho=\frac1C\sum_{D\in\mathcal C(\Omega)}
\left(\sum_{x\in D}w_x\right)^2.
\]
Conditional spin signs on the FK components show that \(\rho=\mathbb E(X^2/C\mid q,\Omega)\). Therefore
\[
\mathbb E\rho^2\le3-2\delta,\qquad
D(\rho\mathcal B\Vert\mathcal B)\le\log(3-2\delta),
\qquad
\mathbb E\rho^k\le(2k-1)!!.
\]
Fixing the marked component's sign gives densities \(\rho_\pm\) with second moment at most \(3-\delta\). Projecting away the FK edges gives exactly \(m,f,g\). These estimates are derived for the indicated full output, not merely inferred from its smaller coloring marginal.

## Actual critical current records and summable sources

Every current component is contained in a component of its coupled colored-FK graph. For a fixed finite set \(T\), the original source-law probability of a component leaving \(B_L\) is bounded by
\[
\sqrt{3-2\delta}\,
\mathcal B(E_{T,L})^{1/2}.
\]
The base event is a local first-exit event. The source-averaged constant contains no inverse two-point factor from revealing fixed marks.

The proof uses the independently audited frozen Defect colored-FK nonpercolation and complete-root-cluster result. Local generating functions first identify the actual critical source currents. The tail comparison then gives finiteness and total-variation convergence of complete components rooted at finitely many vertices, including both internal integer-current records. This justifies coloring the actual infinite-current components and identifies that coloring with the \(m,f,g\) outputs.

Every fixed nonnegative summable source is recovered without changing its normalization. If \(w^A=w\mathbf1_A\), then on the same background the full marked-current law for \(w^A\) is the law for \(w\) conditioned on its two marks being in \(A\). Thus
\[
\|\mathcal Q_w-\mathcal Q_{w^A}\|_{\rm TV}
=1-\frac{C_A}{C}
\le\frac{W^2-W_A^2}{c_0},
\]
uniformly in containing outer boxes. This recovers a full Gaussian source at each fixed scale and passes the exact density and information identities. It gives no uniform cluster-tail rate while the physical scale grows.

The [prior-scope audit](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-completion-peer-scope.md) found already published, broader FE/ID current-record and summable-mixture conclusions in Ising 3.3.3. Their priority is explicitly retained. This unit's qualitative completion is an independent reconstruction for its new interface, not a claim to first prove current finiteness or full-record convergence. The proof here does not adopt any unreviewed FE/ID argument as an added premise.

## Distinct current compensation

Let \(A\) be collision of two independent original sourced-plus-vacuum marked components, and let \(\mathcal C=A-\delta\) be its retained disjoint partition correction. The [comparison manuscript](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md) conditions each complete component and writes its forced-color likelihood \(F_S^\pm\).

Their opposite-color overlap is exactly
\[
\Lambda(S,T)=\mathbf1_{\{S\cap T=\varnothing\}}R(S,T),
\]
with every original induced partition factor in \(R\). The same-color overlap \(\Gamma(S,T)\) satisfies \(\Gamma\le R\) on disjoint sets. The resulting identity is
\[
2[\delta+\operatorname{Var}(m)]
=B_{\rm col}-J_{\rm col},\qquad J_{\rm col}\ge0.
\]
The quantity \(B_{\rm col}\) is a collision expectation weighted by \(\Gamma\), not the unweighted \(A\).

An exact actual-path family shows why the distinction matters. On a homogeneous free path of \(L\) edges with only the two endpoint weights equal to one, put \(t=\tanh J\), \(T=t^L\), \(p=(1+t^2)/2\), \(v=t^2/p\). Keeping all repeated original marks,
\[
\delta=\frac{1+3T}{2(1+T)},\qquad
\mathcal C=\frac{L(1-t^2)T^2}{2(1+T)^2},\qquad
\operatorname{Var}(m)=\frac{v^L-T^2}{(1+T)^2}.
\]
Consequently
\[
\frac{\operatorname{Var}(m)}{\mathcal C}
=\frac{2(p^{-L}-1)}{L(1-t^2)}
\longrightarrow\infty
\]
for every fixed positive finite coupling. No universal finite constant can pay the common even variance using \(\mathcal C\).

The three-vertex example \(L=2,t=1/2\) has
\[
\delta=7/10,\quad A=73/100,\quad
\mathcal C=3/100,\quad
\operatorname{Var}(m)=39/625>2\mathcal C.
\]
The long-path limit has \(\delta,A\to1/2\) and \(\operatorname{Var}(m)\to0\). It does not refute comparison with \(\delta\) or \(A\), and its missing surrounding cubic bonds and endpoint source are explicitly retained as scope limitations.

## Review and next estimate

The FK review independently reconstructs F1–F23, verifies the frozen colored-FK model and source blob, checks the local-exit limit before using nonpercolation, and audits the summable-source total-variation comparison. The [current-comparison review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-cluster-comparison-review.md) independently reconstructs NC1–NC28, both current experiments, all overlap kernels and the exact finite certificate. Its sole requested clarification, omission of zero-mass source pairs from conditional sampling, was made before the final mathematical freeze.

The [primary-source audit](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/source-variance-literature-note.md) locates the exact finite current-Bernoulli-FK coupling and its normalizer. The bounded search did not locate an additional source-variance comparison theorem; it does not claim that none exists.

The remaining task is quantitative: control the same-color overlap weight, compare the original common even variance with the physical deficit, or supply an original-current response lower bound using the actual critical geometry. Containment in a larger FK graph only transfers upper-tail control. Neither completed current records nor a uniform source information ceiling gives the missing positive macroscopic fourth deficit.

A possible stronger moment ceiling for the full FK output was suggested after the original F1–F23 review froze. It is assigned a separate development manuscript and a different nonparticipant reviewer. It is not part of this batch's accepted claims or immutable snapshot.
