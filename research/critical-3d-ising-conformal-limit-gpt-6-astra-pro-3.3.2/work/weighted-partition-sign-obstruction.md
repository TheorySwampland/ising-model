# A negative fully weighted double-vacuum partition integrand

Research batch 33, **Ising 3.3.2**, 2026-10-08. This new contribution is by frontier_intake, with a [complete non-author review](review-weighted-partition-sign-obstruction.md) by occupied_proof_review. Root requested the sign test and preservation of the result; the derivation is the author's. The [source index](../input/batch33-source-index.json) preserves the complete raw text, reversible canonical edits, exact source identities and actual review scope. The frozen batch32 manuscripts remain unchanged.

The result is a finite-graph obstruction to a particular proof shortcut. The *entire source-weighted integrand* in the common-partition formula for the quadratic clearing remainder can be negative on a positive-probability double-vacuum record. This is stronger than negativity of one ordered pair of components. It does **not** assert negativity of the expectation of that integrand.

## 1. Quantity being tested

Let \(H\) be a finite graph with free zero-field ferromagnetic Ising law and finite nonnegative couplings. Fix \(f\ge0\), and retain these coefficients on every induced remainder. For \(A\subseteq H\), write
\[
 V_A=\left\langle\left(\sum_{a\in A}f_a\sigma_a\right)^2\right\rangle_A,
 \qquad V=V_H,\qquad L_S=V-V_{H\setminus S}.
 \tag{PO1}
\]
For disjoint nonempty sets \(S,T\), define
\[
 J_{ST}=V-V_{H\setminus S}-V_{H\setminus T}+V_{H\setminus(S\cup T)}
       =L_S+L_T-L_{S\cup T}.
 \tag{PO2}
\]
Draw two independent sourceless currents in the original graph, and let \(\Pi\) be the full vertex partition into components of their occupied union; isolated vertices are components. Put \(m_S=\sum_{a\in S}f_a\). The random quantity of interest is
\[
 I_f(\Pi)=\sum_{S\in\Pi}m_S^2L_S^2+
 \sum_{\substack{S,T\in\Pi\\S\ne T}}^{\rm ordered}
 m_Sm_TJ_{ST}L_{S\cup T}.
 \tag{PO3}
\]

For context, this is the integrand in SM15. With \(C_z\) the double-vacuum component of \(z\), set
\[
 \Gamma_z(H)=\mathbb E_H^{00}(V-V_{H\setminus C_z})^2,\quad
 \Gamma_f(H)=\sum_zf_z\Gamma_z(H),\quad
 \mathfrak B_f=\sum_wf_w\{\Gamma_f(H)-\mathbb E_w^{00}\Gamma_f(H\setminus C_w)\}.
 \tag{PO4}
\]
Then \(\mathfrak B_f=\mathbb E_H^{00}I_f(\Pi)\). Here is the complete algebra behind this use of the common partition. The first term in \(\mathfrak B_f\) is the expectation of
\(\sum_{S,T}m_Sm_TL_S^2\). After the full record of \(T=C_w\) is exposed, the currents in \(H\setminus T\) are fresh double-vacuum currents on that actual remainder. The second term is therefore the expectation of
\(\sum_{S\ne T}m_Sm_T(L_S-J_{ST})^2\).
Their difference has diagonal \(m_S^2L_S^2\) and ordered off-diagonal
\(m_Sm_T(2L_SJ_{ST}-J_{ST}^2)\). Averaging the two orders \(S,T\) changes the latter to
\(m_Sm_TJ_{ST}(L_S+L_T-J_{ST})=m_Sm_TJ_{ST}L_{S\cup T}\).
This proves (PO3)--(PO4), with no FKG or current-event monotonicity premise.

## 2. A ten-vertex graph and a possible record

The vertices are \(a,b,z,w,z_1,z_2,z_3,w_1,w_2,w_3\). There are eleven edges: \(ab,az,zb,aw,wb\), the three \(zz_i\), and the three \(ww_i\). No other edges are present. Their hyperbolic-tangent couplings are
\[
 \tanh J_{ab}=d=\frac1{10},\qquad
 \tanh J_{az}=\tanh J_{zb}=\tanh J_{aw}=\tanh J_{wb}=t=\frac{99}{100},
 \qquad
 \tanh J_{zz_i}=\tanh J_{ww_i}=\epsilon=\frac1{10000}.
 \tag{PO5}
\]
Every displayed coupling is strictly positive and finite. The source weights and proposed partition are
\[
 f_a=f_b=f_{z_i}=f_{w_i}=1,\quad f_z=f_w=0;\qquad
 U=\{a,b\},\quad S=\{z,z_1,z_2,z_3\},\quad T=\{w,w_1,w_2,w_3\}.
 \tag{PO6}
\]
Thus \((m_U,m_S,m_T)=(2,3,3)\). This is an original double-vacuum partition, not a partition conditioned under a modified spin law.

For a concrete positive-probability record, put current one equal to 2 on \(ab\) and on all six leaf edges, and equal to 0 on the other edges; put current two identically 0. Both source sets are empty: every incident sum is even. Its occupied partition is exactly \(\{U,S,T\}\). If
\(\mathcal Z_0=\sum_{\partial n=\varnothing}\prod_eJ_e^{n_e}/n_e!\), the probability of this particular ordered current pair is
\[
 \frac{J_{ab}^{\,2}\prod_{i=1}^3J_{zz_i}^{\,2}J_{ww_i}^{\,2}}
      {2^7\mathcal Z_0^2}>0.
 \tag{PO7}
\]
Thus a negative value calculated for this partition occurs on a non-null event.

## 3. Exact analytic calculation

Integrating a leaf does not change the zero-field core law: the sum over its spin is the same \(2\cosh J_\epsilon\) for either value of its parent. Given a gate spin, its three leaves are independent. Their spin sum has conditional mean \(3\epsilon\) times the gate spin and conditional variance \(3(1-\epsilon^2)\). Consequently all required variances reduce to at most four core spins, while keeping the original source coefficients.

For an arbitrary \(0<d,t,\epsilon<1\), put
\[
 g_2=\frac{d+2t^2+dt^4}{1+2dt^2+t^4},\qquad
 g_1=\frac{d+t^2}{1+dt^2},\qquad
 c=\frac{t}{1+t^2},\qquad
 p_2=c(1+g_2),\quad p_1=c(1+g_1),\quad k_2=2c^2(1+g_2).
 \tag{PO8}
\]
Here \(g_2\) is the \(a,b\) correlation when both two-edge paths remain, and \(g_1\) is that correlation with one path. The formulas follow either by replacing a length-two path by its effective tangent \(t^2\), or by summing its middle spin. The conditional mean of either gate is \(c(\sigma_a+\sigma_b)\); hence its correlation with \(a\) or \(b\) is \(p_2\), and the correlation between the two gates is \(k_2\).

The full list of distinct remainder variances is
\[
 \begin{aligned}
 V&=8+2g_2+24\epsilon p_2+12\epsilon^2+18\epsilon^2k_2,\\
 V_{-S}=V_{-T}&=5+2g_1+12\epsilon p_1+6\epsilon^2,\\
 V_{-U}&=6+12\epsilon^2,\\
 V_{-U-S}=V_{-U-T}&=3+6\epsilon^2,\\
 V_{-S-T}&=2+2d,\qquad V_{-U-S-T}=0.
 \end{aligned}
 \tag{PO9}
\]
For example, the first line is the variance of
\(\sigma_a+\sigma_b+3\epsilon\sigma_z+3\epsilon\sigma_w\)
in the four-spin core, plus \(6(1-\epsilon^2)\). Thus (PO9) is an exact finite-spin calculation, with no current approximation or asymptotic substitution.

At (PO5), these quantities are respectively
\[
 \begin{aligned}
 V&=\frac{53926557795683803}{5391540025000000},&
 V_{-S}=V_{-T}&=\frac{38257784329403}{5490050000000},\\
 V_{-U}&=\frac{150000003}{25000000},&
 V_{-U-S}=V_{-U-T}&=\frac{150000003}{50000000},&
 V_{-S-T}&=\frac{11}{5}.
 \end{aligned}
 \tag{PO10}
\]
Define \(L_U=V-V_{-U}\), \(L_S=L_T=V-V_{-S}\),
\(L_{US}=L_{UT}=V-V_{-U-S}\), and \(L_{ST}=V-V_{-S-T}\).
Also put \(J_{US}=J_{UT}=L_U+L_S-L_{US}\) and \(J_{ST}=2L_S-L_{ST}\).
Inserting \(m=(2,3,3)\) in the full ordered sum (PO3) gives
\[
 I_f(\{U,S,T\})
 =4L_U^2+18L_S^2+24J_{US}L_{US}+18J_{ST}L_{ST}
 =-\frac{5840928674728018100839214577637723254401119}
         {700919679547631585851078501250000000000000}<0.
 \tag{PO11}
\]
The coefficient 24 accounts for both orders of each of \(U,S\) and \(U,T\); 18 accounts for both orders of \(S,T\). The negative fraction includes every diagonal and off-diagonal term, not a selected pair.

For insight into the choice of parameters, keep \(d=1/10\), send the leaf tangent to zero and the four core tangents to one. The limiting losses are
\[
 L_U\longrightarrow4,\quad L_S\longrightarrow3,\quad
 L_{US}\longrightarrow7,\quad L_{ST}\longrightarrow\frac{39}{5},\quad
 J_{US}\longrightarrow0,\quad J_{ST}\longrightarrow-\frac95.
 \tag{PO12}
\]
The integrand then tends to \(64+162-6318/25=-668/25\). This limit is only an explanation of the construction. The proof of the theorem uses the strictly finite positive parameters in (PO5) and the exact fraction in (PO11).

## 4. Consequences and limits

Equations (PO7) and (PO11) disprove the proposed pointwise shortcut
\(I_f(\Pi)\ge0\) on every original double-vacuum record, even after all source weights and all component pairs are included. They do not disprove the weaker averaged inequality \(\mathfrak B_f\ge0\). Other records have their original positive probabilities, and their contributions cannot be discarded. The tiny leaf tangent makes it especially inappropriate to infer an averaged sign from this particular record.

The example uses nonnegative source weights. If strict positivity at every vertex is desired, give \(z,w\) equal sufficiently small positive weights. Each finite-volume variance is a quadratic polynomial in the source weights, and the integrand is a polynomial of degree six; its strictly negative value persists by continuity. The graph and the positive-probability current record remain the same.

This graph is not the homogeneous critical cubic model. The conclusion only rules out a universal finite-graph pointwise argument for its remainder estimate. It does not provide a negative averaged remainder, violate the conditional second-moment target, settle a lower-tail bound, or establish anything about a Binder limit or native odd-current geometry.

## 5. Verification, source identity, and reading scope

The [companion driver](../checks/partition-sign-exact-check.js) uses exact BigInt rational arithmetic; its [complete output](../checks/partition-sign-exact-output.json) is preserved. Route A evaluates (PO8)--(PO11) by analytic leaf integration. Route B independently sums the Ising spins on the full ten-vertex graph and each of the seven other induced remainders associated with \(U,S,T\). The two lists of eight variances and the final fraction agree exactly. Route B does not use (PO8) or the leaf conditional-variance formula. Neither route enumerates or approximates the averaged double-vacuum remainder; the positive-probability current record is established analytically in (PO7).

The original definition and common-partition input were SM14--15 of the author's frozen SM manuscript: 21,921 bytes / 349 LF, SHA-256 68b0abd5171b2b93cff1716ab5fb86073945fb28fed49c66e36ec7ff822890dc, blob c0d74f151747b5511f256964ec95583c36146643. The author wrote and fully reconstructed that input; its complete text remains bound in the batch32 source index. The same mathematical interface is now in the [published SM proof](https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-signed-remainder.md) at commit 511bb633b9fea4a6377ec56cbca23174b99c7188: 22,621 bytes / 349 LF, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07, blob c979d46cbec1fa60fd524d72a55d55d31984e2a8. Its raw-to-canonical changes preserve every displayed mathematical block. The present note independently supplies the complete common-partition algebra in Section 1; publication metadata does not replace that proof.

The rational arithmetic class is reused from the [published SM driver](https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/checks/collision-remainder-exact.js): 6,209 bytes, SHA-256 2212dbc7d4457275379903e52a60d8607aed517d365ff1919615ffa70be89fbb, Git blob 14c4eb489c99f4f248e95da52340fb412cf55507. The author fetched and fully read those unchanged bytes again for this contribution. The graph, analytic formulas, induced-domain loop, and sign test in the new driver are new code. The frozen SM driver and manuscript are unchanged.

This is a bounded mathematical contribution, not a claim of historical novelty after an exhaustive literature search. The complete non-author review separately records the reviewer's reconstruction of PO1--PO12, all induced-domain spin calculations and the unsymmetrized clearing difference. Root fully read and reconstructed the complete note and replayed the same frozen driver. After draft freeze, the author received a limited assignment to store exactly three immutable blobs: this raw note, driver and output. That storage assignment authorized no tree, commit, ref, Forum or other-unit changes. Root assembles the canonical files and publication; actual publication is recorded only after successful readback.
