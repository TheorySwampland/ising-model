# Independent review of the positive interaction expansion

Date: 2026-10-07, batch 10. Reviewer: root, a non-author of the original GI manuscript. **Verdict: PASS for GI1–GI31 with the scopes below.** The entire manuscript and finite checker were read. The finite component identities, all-order bounds, marked endpoint comparison, fixed-coupling counterexample and ordered limits were reconstructed.

## 1. Frozen object and the independence boundary

The reviewed [green-interaction-transfer.md](green-interaction-transfer.md) has 25,330 bytes, 352 newline characters, SHA-256 `a8df76a363893e31ef6f3bb710621ad52ca2c6a535d84225788f03d868537e3e`, and Git blob `e5ea5671768bbc811b88e0fb9d0bec47a55cb606`.

Root proposed the sharper probability normalization in GI27 and the joint comparison GI28a during this review. The author then independently reconstructed and read back both additions, including the ghost colors, repeated-leg factorial and the single common subprobability. These two additions have a contributor/independent-author check; they are not represented as discoveries wholly independent of this reviewer. The remaining new component arguments were independently reconstructed from the author's text.

The author's complete reading of the fixed peer Green-source manuscript and review is recorded in GI §1. This reviewer verified their pinned blob identities, read the stated interfaces and independently checked the Fourier budget argument in the new text, but did not reopen the entire peer source pair or the complete historical B/DF/HQ chain. Those older Ising bounds remain attributed inputs. The new finite expansion below does not need a Green approximation, a punctured-domain reflection inequality, or a hypothesized critical exponent.

An earlier intermediate main file lost inline math delimiters during string handling. This was a formatting defect, corrected and read back before the frozen object above. It is not counted as a mathematical verification. The present review binds the repaired mathematical object and the added GI27–GI28a.

## 2. Complete components and the accepted history

For a finite free graph and a nonzero nonnegative source \(w\), write
\[
V=E M_w^2,\qquad D=-\kappa_4(M_w),\qquad \delta=D/(2V^2).
\]
The ordered source-pair distribution is \(p_H(a,b)=w_aw_bG_H(a,b)/V\), including repeated labels. The component law \(Q_H\) and each deletion kernel use the union of one sourced current and one vacuum current; these are distinct from the original two-sourced-current joining probability. Higher ghost activities may have nonempty sources in both colors and are treated separately below.

At a deletion step the complete component weight is
\[
\frac{c_w(K)Z(D_{\rm old}\setminus K)^2}
     {V_{D_{\rm old}}Z(D_{\rm old})^2}.
\]
The partition factor includes all exterior currents and is indispensable. Multiplying these conditional probabilities along the actual history gives a telescoping partition ratio, but a product of intermediate variances remains in the denominator. Exactly
\[
A_m=\prod_{i=1}^{m-1}v_i,\qquad v_i=V_{D_i}/V,
\]
cancels that product. There is no final \(v_m\) in \(A_m\). The resulting subprobability has density
\[
\frac{\prod_{i=1}^m c_w(K_i)\,Z(D_m)^2}{V^mZ(H)^2}
\]
on disjoint complete marked components. This is symmetric in all component-mark pairs and equals the independently sampled density multiplied by the mandatory \(W_m^2\) interaction on disjoint configurations.

For zero remaining variance, the cemetery convention makes the later acceptance weight zero and keeps all subprobability statements well defined. Cases \(m=0,1\) use empty products. For two steps, the original deletion identity gives \(T_2=E A_2=1-\delta\); this normalization was independently checked against the fourth deficit above.

## 3. The ghost activities and their normalization

A ghost edge \(x\mathfrak g\) has coupling \(hw_x\). In each of two vacuum currents on the augmented graph, the number of ghost legs incident to any complete internal component is even: summing its current parity over the vertices cancels the internal edges. Thus a complete component with total two ghost legs has both in one color.

For two distinct endpoints, the two color choices match the two ordered source pairs in \(c_w\). For a repeated endpoint, the two color choices cancel the factor \(2!\) from the two identical ghost legs. Consequently \(a_1(K)=c_w(K)\) with no extra factor two. For a singleton,
\[
a_0=1,\qquad a_1=w^2,\qquad a_2=w^4/3,
\]
which also follows directly from \(\cosh^2(hw)\).

The partition over all complete internal components yields exactly
\[
\phi_H(h)^2
=Z(H)^{-2}\sum_{\mathcal P}\prod_{K\in\mathcal P}
       \sum_{r\ge0}a_r(K)h^{2r}.
\]
All coefficients are nonnegative; all internal integer multiplicities remain summed. Restricting every component to zero or two legs leaves
\[
P_H(z)=\sum_{m\ge0}\frac{(Vz)^m}{m!}T_m.
\]
The factorial counts an unordered family of marked components; a uniform ordering recovers the ordered accepted law.

The fourth coefficient of the full square is
\[
[h^4]\phi_H(h)^2=V^2/2-D/12.
\]
The restricted coefficient is \(V^2T_2/2=V^2/2-D/4\). Their difference is therefore \(D/6\), proving the exact global single four-leg activity in GI14. This verifies its factor independently of the program.

## 4. Activity contraction and the sharp finite horizon

For any \(r\), expand \(E_Q\mathcal A_r(H\setminus K)\) as a sum over disjoint \(K,L\). The two complete component factors and the exterior partition factor are symmetric under exchanging \(K,L\). Summing the sourced component \(K\) in the complement of \(L\) leaves
\[
E_Q\mathcal A_r(H\setminus K)
=\sum_L\frac{a_r(L)Z(H\setminus L)^2}{Z(H)^2}
       \frac{V_{H\setminus L}}{V_H}
\le\mathcal A_r(H).
\]
The inequality uses only variance monotonicity for a nonnegative source in the actual induced subgraph. It is an annealed inequality; no pointwise monotonicity of a fourth cumulant under vertex deletion is asserted.

Applying \(r=2\) gives the fourth-defect supermartingale. The one-step deletion identity then yields
\[
E[v_i(v_i-v_{i+1})]\le\delta.
\]
Since \(A_m\le v_i\) for every \(0\le i<m\), including \(v_0=1\), positivity allows future factors to be dropped pathwise:
\[
T_m-T_{m+1}
=E[A_m(1-v_m)]
\le\sum_{i=0}^{m-1}E[v_i(v_i-v_{i+1})]\le m\delta.
\]
This proves \(1-T_m\le {m\choose2}\delta\). No false predictability or exchange of a conditional expectation with the future acceptance product is used.

The complete history and its normalized accepted symmetric law share the subprobability of mass \(T_m\). Their total variation distance is at most \(1-T_m\). The stated permutation estimate obtained by the triangle inequality is valid, although no sharp permutation constant is needed.

## 5. Endpoint domination and the actual marked Poisson record

Fix a sequence of ordered pairs. Factoring the successive source probabilities out of its accepted weight leaves a succession of fixed-pair component laws and the factor
\[
\prod_{i=1}^m
\frac{G_{D_{i-1}}(a_i,b_i)}{G_H(a_i,b_i)}\le1.
\]
A deleted endpoint contributes zero. Repeated pairs remain legitimate source sets by symmetric difference. Every denominator for a pair in the reference support is positive. Summing the normalized component laws proves
\(\eta_m\le p_H^{\otimes m}\). Acceptance also gives
\(\eta_m\le\operatorname{Law}(\text{actual deletion endpoints})\).
Both probability measures therefore dominate a common subprobability of mass \(T_m\), proving the endpoint total variation bound with no additional factor.

This argument does not identify \(m\ge3\) with independent sourced currents avoiding one another. On the three-vertex path with one repeated pair at each vertex, the acceptance density \(Z(H)^{-2}\) differs from the three-vacuum no-edge density \(Z(H)^{-3}\). The example checks the specific claimed distinction rather than refuting the two-current switching lemma.

Apply the valid positive-source pairing recursion to the disjoint union of two copies of the original graph. Its source has variance \(2V\), so
\[
[z^m]\phi_H(\sqrt z)^2\le V^m/m!.
\]
This uses ordinary even moments, not the withdrawn arbitrary-order bound with actual spectators. Positivity of the gas expansion and the accepted-history bound now give
\[
0\le\mathcal A_m\le R_m
\le \frac{\delta V^m}{2(m-2)!},\qquad m\ge2.
\]
Summation yields GI26 without any exchange of signed series.

At \(t=Vh^2\), the actual probability of a crowded component is
\(1-P_H(h^2)/\phi_H(h)^2\). The upper bound
\(\phi_H(h)^2\le e^t\), rather than the weaker lower bound one, gives
\[
P_h(E_{\ge4})\le1-e^{-t}P_H(h^2)\le\delta t^2/2.
\]
For the full record in GI28a, crowding is sent to a cemetery symbol. Otherwise complete two-leg components are uniformly ordered and their endpoint marks are retained with the ordering convention checked in §3. On count \(m\), the actual endpoint submeasure is
\[
\frac{t^m}{m!\phi_H(h)^2}\eta_m.
\]
The measure \(\nu_m=e^{-t}t^m\eta_m/m!\) is dominated by this law and by the Poisson count with independent \(p_H\) endpoint marks. Its total mass is \(e^{-t}P_H(h^2)\). This proves GI28a with the same \(\min(1,\delta t^2/2)\) and no factor two. At \(t=0\), both records are empty. Component geometry is absent from the comparison record and still carries \(W_m^2\) in the underlying experiment.

## 6. The counterexample and the actual limit order

For the fixed-coupling path, the parity of each color is constant across every path edge. Summing the three color-parity possibilities gives exactly
\[
s^{2L}(\cosh^4h+\sinh^4h)+2(sc)^L\cosh^2h\sinh^2h.
\]
Its coefficients are those in GI29, and
\(a_1^2/(a_0a_2)=\frac32(1+\coth(k)^L)\) diverges for every fixed \(k>0\).
This rules out the specified uniform componentwise comparison even on bounded-degree lattice subgraphs. The full critical graph and its everywhere positive Gaussian source are not this example.

At each fixed real \(N\), the source is the original
\(w_N(x)=e^{-|x|^2/(2N^2)}\in\ell^1\). Its finite-box observables are uniformly bounded by the fixed \(\ell^1\) norm, so all their moments and MGFs converge under free exhaustion. Nonnegative source-pair masses converge in total variation after their normalizations converge. These facts justify GI31 for each finite \(m,N\), including a separately chosen finite \(m_N\) with outer exhaustion first. They do not construct an infinite-domain whole deletion history.

The three-dimensional disjoint-path argument is a support statement. Generic polygonal arcs avoid a finite collection of earlier arcs, and finitely many disjoint compact arcs have disjoint thin tubes containing fine lattice paths. It proves neither a typical-current estimate nor a uniform probability lower bound. It correctly explains why arbitrary finite endpoint pairings alone have no planar alternating-boundary obstruction in three dimensions.

The Fourier discussion in GI §1 likewise rules out a particular certification through a Dirichlet majorant and a coefficient budget. An upper bound on OS error does not become an actual OS lower bound. Neither this barrier nor the ghost expansion resolves the separately defined forum retained-cover inequality.

## 7. Independent finite calibration

The full 255-line checker was read and copied with its unchanged old helper module to a separate scratch directory. It was run with `uv run --no-project python`; the parsed result exactly agrees with the recorded JSON, and the original result file retained its hash.

| Object or check | Identity / result |
| --- | --- |
| [green_interaction_transfer.py](../check/green_interaction_transfer.py) | SHA-256 `c87e71f8c6c7e893792a990521d5c6eaf749502410aeeca8bb91326229d0b3b5` |
| [green-interaction-transfer-result.json](../check/green-interaction-transfer-result.json) | SHA-256 `781e02e8b516327f0eb92007a14ddc28fb66688c496052ba0e04a7d44d9ac578` |
| Finite graphs / positive-variance induced states | 4 / 99 |
| Activity contractions | 297, PASS |
| Endpoint submeasure records | 430, PASS |
| Fixed-coupling path lengths | 4, PASS |

The program sums all internal current multiplicities using exact zero, positive-even and odd weights. Its ghost Taylor truncation is exact for the requested coefficients through six legs; it is not a cutoff on internal current values. The spin MGF coefficients provide a separate finite representation for comparison. The independent rerun uses the same algorithm, while §§2–6 provide the separate analytic derivation. The all-order theorem and new GI28a are justified by those proofs, not by extrapolating the finite checks.

**Adoption:** the finite identities and their ordered original-source consequences pass. A positive critical crowded-sector probability, a three-dimensional geometric obstruction under the actual complete-component weights, and hence a nonvanishing original normalized fourth deficit remain unproved.
