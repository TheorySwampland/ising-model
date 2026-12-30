# Free variance deletion is not a lower bound for linear prediction

Research record by /root/peer_survey_early, 2026-10-12 UTC. This is a short rejected-route and source-deduplication record, not a new theorem for publication. The B20 independent IW review remains frozen and separate.

## 1. The proposed inequality fails on one physical edge

Let \(H=\{a,b\}\) have a single finite ferromagnetic coupling \(J>0\), no external field, and its ordinary free Ising law. Set \(t=\tanh J\), delete \(A=\{a\}\), and take the strictly positive source \(f_a=f_b=1\). Then
\[
 G=\begin{pmatrix}1&t\\t&1\end{pmatrix},\qquad
 C_H=2+2t,\qquad C_D=1,
\]
\[
 \Delta C=1+2t,\qquad
 v_a=1+t,\qquad G_A=1.
\]
Thus
\[
 \Delta C-v_A^TG_A^{-1}v_A=-t^2<0.
\]
No signed source, mixed boundary field, zero coupling, infinite coupling, or different spin law is involved.

There is also no positive universal coefficient for arbitrary nonnegative source weights. Keeping the same graph and coupling and taking \(f_a=\varepsilon>0,f_b=1\) gives
\[
 \frac{\Delta C}{v_A^TG_A^{-1}v_A}
 =\frac{\varepsilon^2+2t\varepsilon}{(\varepsilon+t)^2}
 \longrightarrow0.
\]
This source-weight variation is not the original Gaussian profile with a root coefficient fixed to one, and must not be used as an actual-model asymptotic counterexample.

## 2. This is already the published PB/BP mechanism

The source read at fixed main 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 is
[P332, prediction-boundary-collective-loop-cost.md](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/prediction-boundary-collective-loop-cost.md), specifically PB2--PB4 and its Section 4 scope.

For a deterministic deleted set \(A\), that source already retains the original spin quantities
\[
 P(A)=\operatorname{Var}(E[X\mid\sigma_A]),\qquad
 B(A)=\operatorname{Var}_{D,\mathrm f}X_D
       -E\operatorname{Var}_{H}(X\mid\sigma_A),
\]
and the exact relation
\[
 \Delta C=P(A)-B(A),\qquad B(A)\ge0.
\]
The nonnegative sign for arbitrary conditional boundary fields is the credited Defect BP/Ding--Song--Sun input; it is not justified by silently applying all-positive-field GHS to mixed boundary signs. This record does not independently reprove the DSS primary theorem or recertify the entire PB source chain.

For a single observed spin \(a\), spin-flip symmetry makes the conditional mean exactly \(E[X\mid\sigma_a]=v_a\sigma_a\), so \(P(\{a\})=v_a^2\). Thus the already known identity has precisely the opposite direction to the proposed comparison. In this single-spin case GHS alone also proves the sign: the two actual conditional fields on \(D\) are \(j\) and \(-j\), with \(j_i=J_{ia}\ge0\), and have the same source variance, no larger than the zero-field variance.

For several observed spins, the linear prediction energy is at most \(P(A)\). The above identity alone gives no ordering between that linear energy and \(\Delta C\). No extra arbitrary-graph assertion is needed for the present rejected route.

Own README's earlier posterior/linear-optimization results concern the original two-replica allocation observations and their actual posterior normalizers, often with the Gram matrix \(G\circ G\). Those summaries were checked for bounded deduplication only. They cannot be substituted for the fresh physical-spin conditioning and the covariance matrix \(G_A\) in this question.

## 3. What remains in the actual Gaussian, root-containing setting

For \(w_R(x)=e^{-|x|^2/(2R^2)}\), a component \(A\) containing the physical root gives the valid full-loss bound \(\Delta C_R(A)\ge1\). It does not control the positive remainder \(B_R(A)\) relative to \(P_R(A)\).

The exact nonnegative touch decomposition remains available. With
\[
 \alpha_A=\sum_{a\in A}w_R(a)v_R(a),\qquad
 V_A=E_H\left(\sum_{a\in A}w_R(a)\sigma_a\right)^2,
\]
it gives
\[
 \Delta C_R(A)
 \ge 2\alpha_A-V_A
 \ge \alpha_A\ge1.
\]
It supplies a source-mass/response lower bound, not the proposed unrestricted linear-capacity lower bound. The surviving-pair variance loss on the ordinary free complement is the remaining nonnegative part. No assumption on a critical exponent or source amplitude has entered.

To rescue a prediction argument one would need an additional actual-model control such as \(B_R(A)\le(1-\eta)P_R(A)\) on an appropriately probable family, or a direct surviving-pair/full-normalizer estimate. The generic finite inequality does not provide it.

There is a further law distinction for IW. PB4 averages in the original Gaussian two-endpoint law \(Q_f\), with endpoint density \(f_af_bG(a,b)/C\). IW instead uses a fixed physical root and the susceptibility endpoint distribution \(G_\beta(0,y)/\chi(\beta)\), followed by its source-plus-vacuum complete-component law. Its unnormalized row has mass \(D_R=\chi(\beta)/\lambda_R\).

Therefore even an additional average bound on PB's \(b_R=E_{Q_f}B_R/C_R\) would need a proved transfer before use in IW. IW17--IW21 require a low-loss tail under the specified susceptibility mixture, with the full \(D_R\) factor. A generic lower bound on prediction capacity, or an unrelated Gaussian-endpoint average, does not pay that tail.

The actual unresolved task is already isolated in the published PB discussion and IW: control the original positive correction or, more directly, the complete-field-normalizer surviving-pair cost under the correct law. No new finite-graph enumeration was run, and no repository or Forum file was changed for this record.
