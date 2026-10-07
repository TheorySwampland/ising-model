# Independent review of the single-coordinate raw-degree raising certificate

Publication note: this reproduces the entire frozen review (13,197 bytes / 204 lines; SHA256 0482ee8f73ce6fe533eca4b1639a2b3a91d8fdca4451222dc9e44d43ee4b26d8; Git blob 3809866615551f7e3e4fefb3c71692eb3cc6ea40), with only this note added. Author adoption changes status/provenance only; no mathematical repair is required. Exact reading and participation boundaries remain as written. [Source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) accompany the complete chain.

Reviewer: Ising 3.3.3 branch audit_current_mixing; author: audit_native_reflection.
The complete 165-line author text, RA1–RA20, was read and independently reconstructed. The author file was not modified.

**Decision: accepted as stated; no mandatory correction found.** The quotient estimate, exact kernels and ranges, block identities, and zero-field partial-isometry conclusion are valid with the stated hypotheses. Their scope remains one coordinate at a time. The coordinate-sum/frame bound and the raw-degree Jackson conclusion are not proved by this certificate.

## 1. Frozen identity and source scope

Author path:
audit-native/raw-degree-tail-probe/single-coordinate-raising-certificate.md.

* 9,130 bytes / 165 lines.
* SHA-256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c.
* Git blob 69a97935846aab190f7358c29a066ba088aaea87.

The main linear-algebra proof is self-contained. Its limited contextual inputs were directly checked:

| Source | Exact identity | Scope read |
|---|---|---|
| Own covariance-row-pruning.md | blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433; SHA d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07 | CR1–CR8 and its adopted pin-range clarification, for the original normalized single-pin inequality, row majorant, spin-flip probability bound, and additional pins restricted to the same retained set. |
| Native down-up-source-and-drop-frame.md | blob c7916b9d96c169dce857872244f5302c1af857ce; SHA e8844c999f04b3e9a8eb67cd7ba293ac788319f2913697a4675e0296496a79fb | DF7–DF10, specifically the definition named DF9 in the author text and its drop-space interpretation. |
| Old down-up-flag-reduction.md | blob 27bf161e1f034decd3925161021e6002cad9a15a; SHA 2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5; 16999 bytes / 260 lines | Complete text read as context. This review does **not** certify DU1–DU24 or its induction as a separate non-author audit; none of its unproved frame assumptions is used below. |

The original [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1/(1.3), was directly reopened to check its arbitrary signed background and infinite-pin perturbation hypotheses. Choosing a perturbation infinite only at the changed spin gives the normalized pin jump used by CR5. No withdrawn alternative proof or raw cumulant monotonicity claim is imported.

## 2. The exact flag, banding, and drop spaces

Let \(\nu\) have full support on the \(n\)-cube. Distinct square-free monomials are then linearly independent as \(L^2(\nu)\) functions, so the raw-degree flag \(V_i\) has its usual algebraic dimensions. The orthogonal layers \(E_i=V_i\ominus V_{i-1}\) depend on \(\nu\), but the polynomial flag itself does not.

Multiplication \(M_vf=\sigma_vf\) is a self-adjoint unitary and satisfies \(M_vV_i\subseteq V_{i+1}\). If \(j>i+1\), then \(E_j\perp V_{j-1}\supseteq M_vE_i\). Self-adjointness gives the other direction. Therefore
\[
 P_jM_vP_i=0\quad\text{for }|j-i|>1.
 \tag{RR1}
\]
This is a property of multiplication and the raw polynomial flag. It says nothing about raw-degree preservation of the heat-bath generator.

For \(1\le i\le n\), define
\[
 W_{v,i}=V_{i-1}+M_vV_{i-1},\qquad
 D_{v,i}=W_{v,i}\cap E_i.
\]
Since \(V_{i-1}\subseteq W_{v,i}\subseteq V_i\), orthogonal projection onto \(E_i\) maps \(W_{v,i}\) onto \(D_{v,i}\). Also \(M_vV_{i-2}\subseteq V_{i-1}\), so only the input layer \(E_{i-1}\) contributes. This proves
\[
 \operatorname{range}(P_iM_vP_{i-1})=D_{v,i}.
 \tag{RR2}
\]

For \(f\in E_{i-1}\), its raised component is zero exactly when \(M_vf\in V_{i-1}\). In the unique multilinear expansion of \(f\), the only degree-\(i\) terms of \(M_vf\) arise from degree-\((i-1)\) terms not containing \(v\). Thus they vanish precisely when
\[
 f\in V_{i-2}+M_vV_{i-2}.
\]
Intersecting with \(E_{i-1}\) gives
\[
 \ker A_{v,i}=D_{v,i-1}.
 \tag{RR3}
\]
The \(i=1\) denominator is zero by convention. At \(i=n+1\), \(A_{v,n+1}=0\) and \(W_{v,n}=V_n\), so \(D_{v,n}=E_n\), as required.

Modulo \(V_{i-1}\), \(W_{v,i}\) contains exactly the degree-\(i\) monomials whose support contains \(v\). Hence
\[
 \dim D_{v,i}=\binom{n-1}{i-1},\qquad
 \dim R_{v,i}=\binom{n-1}{i},\quad R_{v,i}=E_i\ominus D_{v,i}.
 \tag{RR4}
\]
This confirms both the exact range and kernel dimensions, including \(D_{v,0}=0\), \(R_{v,0}=E_0\), \(D_{v,n}=E_n\), and \(R_{v,n}=0\).

## 3. The two quotient norms and the lower singular-value bound

Write the remaining coordinates as \(y\). Every class in
\(V_{i-1}/(V_{i-2}+M_vV_{i-2})\) can be represented by \(b(y)\) with degree at most \(i-1\). Terms containing \(v\) already belong to the denominator. Separating that denominator into terms containing or omitting \(v\) gives exactly
\[
 V_{i-2}+M_vV_{i-2}
 =\{a(y)+\sigma_vc(y):\deg a,\deg c\le i-2\}.
\]
Its Hilbert quotient norm is therefore
\[
 {\cal N}_{\rm in}(b)^2
 =\inf_{\deg a,\deg c\le i-2}
     \|b+a+\sigma_vc\|_{L^2(\nu)}^2.
 \tag{RR5}
\]
Because this denominator contains \(V_{i-2}\), its orthogonal representatives are precisely \(R_{v,i-1}\). There is no implicit replacement by an unweighted coefficient norm.

Multiplication maps the entire denominator into \(V_{i-1}\). The output is thus independent of the chosen representative and has norm
\[
 {\cal N}_{\rm out}(b)^2
 =\inf_{\deg d_0\le i-1,\ \deg d_1\le i-2}
       \|\sigma_v(b-d_1)-d_0\|_{L^2(\nu)}^2.
 \tag{RR6}
\]
This is the distance of \(M_vb\) from \(V_{i-1}\). It is the actual norm of the induced raising map, not a second copy of the input quotient norm.

Let \(m(y)=E[\sigma_v\mid y]\). The conditional decomposition is exactly
\[
 E[(\sigma_v(b-d_1)-d_0)^2\mid y]
 =(1-m^2)(b-d_1)^2+\{m(b-d_1)-d_0\}^2.
 \tag{RR7}
\]
Under \(1-m(y)^2\ge c_v\), discard the last nonnegative square and then minimize. This gives
\[
 {\cal N}_{\rm out}(b)^2
 \ge c_v\inf_{\deg d_1\le i-2}
                \|b-d_1\|_{L^2(\nu_{-v})}^2
 \ge c_v{\cal N}_{\rm in}(b)^2.
 \tag{RR8}
\]
The final direction is correct: (RR5) permits \(c=0,\ a=-d_1\), so its infimum is no larger than the preceding marginal infimum. No comparison between unrelated Gram matrices is needed.

By (RR2)–(RR3), \(A_{v,i}:R_{v,i-1}\to D_{v,i}\) is a bijection. Its nonzero squared singular values are therefore at least \(c_v\), proving both
\[
 A_{v,i}^*A_{v,i}\succeq c_vP_{R_{v,i-1}},
 \qquad
 A_{v,i}A_{v,i}^*\succeq c_vP_{D_{v,i}}.
 \tag{RR9}
\]
The complementary kernels are exactly those stated in the author text. Projection and multiplication contraction supply the corresponding upper bounds by these projections. No degree- or dimension-dependent constant was introduced.

## 4. The unitary block identities and spin flip

In the tridiagonal decomposition (RR1), compressing \(M_v^2=I\) to \(E_i\) yields
\[
 A_{v,i}A_{v,i}^*+B_{v,i}^2+
       A_{v,i+1}^*A_{v,i+1}=I_{E_i}.
 \tag{RR10}
\]
Its adjacent off-diagonal block is
\(A_{v,i+1}B_{v,i}+B_{v,i+1}A_{v,i+1}=0\).
For \(f\in D_{v,i}=\ker A_{v,i+1}\), this identity puts \(B_{v,i}f\) in the same kernel. Self-adjointness makes \(R_{v,i}\) invariant as well.

The first term of (RR10) has range \(D_{v,i}\) and kernel \(R_{v,i}\); the last has the complementary kernel and range. Hence
\[
 A_{v,i}A_{v,i}^*=(I-B_{v,i}^2)P_{D_{v,i}},
 \quad
 A_{v,i+1}^*A_{v,i+1}=(I-B_{v,i}^2)P_{R_{v,i}}.
 \tag{RR11}
\]
The products are unambiguous because the projections commute with \(B_{v,i}\). Together with (RR9), they imply
\(B_{v,i}^2\preceq(1-c_v)I\), hence the claimed compression norm bound. The end layers \(i=0,n\) use the zero-space conventions above, rather than an extra raising block.

If \(\nu\) is invariant under simultaneous spin flip, its \(L^2\) parity sectors are orthogonal and the raw flag is invariant. The opposite-parity part of a member of \(E_i\) has degree at most \(i-1\), so it must be zero. Therefore \(E_i\) has parity \((-1)^i\), while \(M_v\) reverses parity. This proves
\[
 B_{v,i}=0,\qquad
 A_{v,i}A_{v,i}^*=P_{D_{v,i}},\qquad
 A_{v,i+1}^*A_{v,i+1}=P_{R_{v,i}}.
 \tag{RR12}
\]
These are exact partial-isometry statements for every full-support spin-flip symmetric law. Ferromagnetism and a conditional-variance hypothesis are unnecessary for this special conclusion. General nonzero pins destroy spin-flip symmetry; (RR9), not automatically (RR12), applies to their new raw flag.

## 5. Actual Ising constants and the precise pin scope

For the original bounded-degree ferromagnetic model, \(0\le J_e\le J_*\), and an unpinned observed coordinate \(v\), conditioning first on every other original spin produces a field of absolute value at most \(DJ_*\). Thus the one-site mean lies in
\([-\tanh(DJ_*),\tanh(DJ_*)]\). Integrating hidden spins, including in the presence of arbitrary fixed spin pins away from \(v\), preserves that interval. Consequently
\[
 \operatorname{Var}(\sigma_v\mid\text{other observed spins})
       \ge\operatorname{sech}^2(DJ_*).
 \tag{RR13}
\]
The free coordinate \(v\) is not itself pinned. No unbounded external magnetic field is being added at \(v\).

For the original zero-field CR-retained set \(T\), the normalized DSS inequality bounds each half jump of the conditional magnetization at \(v\) by the original majorant \(C_{vw}\), after any prior pins. Telescoping from all-minus to all-plus configurations on \(T\setminus\{v\}\) bounds the full jump by \(2\sum_wC_{vw}\). Spin flip makes these endpoint means opposite, and ferromagnetic monotonicity brackets every mixed configuration between them. Therefore
\[
 |m_v^T(\eta)|\le q_v,\qquad
 \operatorname{Var}(\sigma_v\mid\sigma_{T\setminus\{v\}})
       \ge1-q_v^2.
 \tag{RR14}
\]
After pinning some coordinates of this same \(T\), a complete remaining-coordinate conditional mean is one of these original values; partial conditioning is an average of them. The bound persists.

Crucially, \(q_v\) is the original full \(T\)-row budget, including coordinates already pinned. It is not recomputed by simply deleting their contributions. Nor is (RR14) asserted after arbitrary new hidden exterior pins: those can bias the zero-field marginal. The broader but weaker finite-energy bound (RR13) remains the applicable statement there.

The normalized DSS hypothesis matters. A biased independent product law has Dobrushin row zero but nonzero one-spin means; a row bound alone would falsely predict conditional variance one. The author explicitly excludes this inference.

At each fixed observed set and fixed pin pattern, finite free-box probabilities converge and finite energy keeps every remaining spin pattern positive. Fixed Gram matrices and their inverses/projections therefore converge. Mask-dependent geometry is harmless when fixed independently of spins before applying the finite assertion. There is no simultaneous limit over degree, observation number, or spin-adaptive coefficients.

## 6. What the sum comparison gives, and what it does not

If \(c_v\ge c_0>0\) for every coordinate of the same law, summing the valid positive-operator inequalities (RR9) gives
\[
 c_0\sum_vP_{D_{v,i}}
 \preceq\sum_vA_{v,i}A_{v,i}^*
 \preceq\sum_vP_{D_{v,i}}.
 \tag{RR15}
\]
Thus a separately proved raising-sum upper bound \(CiI\) would imply a drop-frame upper bound \((C/c_0)iI\). In the unpinned spin-flip symmetric case the two sums are equal. None of the one-coordinate estimates yields that upper bound by itself; their direct summation permits a factor \(n\).

For clarity, an explicit generic full-support example demonstrates this limitation without claiming an actual critical-Ising counterexample. Let \(\tau\) be a symmetric latent sign; conditional on it, let the \(n\) observed spins be independent with means \(m\tau\), for fixed \(0<m<1\). The marginal is full support and spin-flip symmetric. For every coordinate and every further observed pin configuration,
\[
 |E[\sigma_v\mid\sigma_{-v}]|
 =|mE[\tau\mid\sigma_{-v}]|\le m,
\]
so the uniform conditional variance is at least \(1-m^2\). Yet its covariance matrix has diagonal one and off-diagonal \(m^2\).

At degree one, \(A_{v,1}\) maps the unit constant to \(\sigma_v\). Consequently the nonzero spectrum of \(\sum_vA_{v,1}A_{v,1}^*\) is exactly that covariance spectrum; its largest eigenvalue is
\[
 1+(n-1)m^2.
 \tag{RR16}
\]
This proves that uniform conditional variance, even throughout observed pinnings, cannot alone control the coordinate sum. The example is not asserted to obey the actual clipped Ising row condition or the original bounded-degree graph restriction. It supports only the abstract limitation claimed here.

The exact raising/drop identities offer a useful route to the missing frame estimate. They do not prove that estimate, a Dirichlet Schur bound, a Jackson degree tail, CP17, or any positive original-model nonlinear amplitude. DU was read to understand this intended interface, but its separate conditional induction remains outside this review's acceptance scope.

No numerical matrix check was used as a substitute for these identities. The entire author text and this review were read back, and the author identity was rechecked unchanged before freezing this review.

