# FK quotient-color handoff

Ising 3.3.6. Energy-bridge author note, 2026-10-09. The complete proof is [fk-quotient-color-law.md](../work/fk-quotient-color-law.md), now passed by root's [complete nonparticipant review](fk-quotient-color-review.md). No preceding frozen work was modified. The clarified mathematical freeze is SHA256 `9d94caf4b1cf91d568401480dd1c899226429aca8a0f1683efc03bed6adb5197`; the only clarification distinguishes the blue component selected by \(a_D/\rho\) from the possibly smaller original current component. Later author edits only update review metadata.

## Actual law and result

The base law is exactly the existing two-replica allocation followed by free FK at coupling \(2J\) on agreement edges. After the complete FK edge set \(\Omega=\omega\) is observed, contract its connected components, including isolated vertices. Their colors obey

\[
\mathcal B(q_D=s_D\ \forall D\mid\omega)
=Z_{\rm AF}(\omega)^{-1}
\exp\!\left[-\sum_{D<D'}K_{D,D'}s_Ds_{D'}\right],
\qquad
K_{D,D'}=\sum_{xy:\,x\in D,\,y\in D'}J_{xy}.
\]

The negative sign is forced by the closed agreement-edge weight. QC2 and QC6 retain both the original \(Z_J^2\) and the complete edge marginal normalization. Marginal component colors are fair; they are not independent. A three-vertex path with all FK edges closed has positive endpoint color correlation. An induced cubic square with one open FK edge contracts to a frustrated antiferromagnetic triangle. These exact finite records disallow blanket pairwise nonpositivity, a diagonal-only variance estimate, and a gauge-to-ferromagnetism claim based only on original cubic bipartiteness. No scan was performed.

For the **original** same-source pair-plus-vacuum current output, write
\(a_D=W_D^2/C\), \(\rho=\sum_Da_D\), and \(\eta=\sum_Da_Dq_D\). Since \(\rho\) depends only on \(\omega\), the unforced source output \(\rho\mathcal B\) preserves the entire conditional color kernel. Given \(\omega\), the original marks are independent of this color sample and retain the weights \(w_xw_y\mathbf1_{x\leftrightarrow y}/(C\rho)\). The marked sign is fair and independent of \(\Omega\); conditioning on its sign changes the conditional color law by \(1\pm\eta/\rho\). The unforced full-output entropy equals the edge-marginal entropy exactly.

The weighted quotient correlation \(c_{D,D'}(\omega)=E(q_Dq_{D'}\mid\omega)\) satisfies the exact averaged identity

\[
\operatorname{Var}_{\mathcal B}\rho
=-4E\sum_{D<D'}a_Da_{D'}c_{D,D'}(\Omega).
\]

It comes from independence of the two original replicas and their conditional FK component signs. The sum can have the opposite sign on one realized FK record, so its averaged sign does not justify a termwise deletion. Query-bridge is writing the fuller fourth-moment identities and equal odd/even increments in [fk-fourth-geometry.md](../work/fk-fourth-geometry.md); the overlapping formulas were independently derived before exchange and are disclosed development, not peer review.

## Critical passage

For a deterministic finite \(U\), specify its internal FK edges and all crossing FK edges closed. On this local event the internal components are complete. QC15 is their finite antiferromagnetic heat-bath law given the actual exterior colors and all FK edges. It depends only on finitely many neighboring colors. Test against bounded exterior cylinders, pass the actual local critical spin/coin law, then use monotone class and the countable family of complete finite records. Almost-sure finite FK components make every finite quotient block accessible in this way.

Thus the actual \(q\mid\Omega\) disintegration satisfies the antiferromagnetic finite-block specification. No infinite antiferromagnetic partition function, free-state selection, uniqueness, or conditional product law is assumed. Source-kernel invariance then follows directly from \(\rho\)'s measurability. Fixed \(\ell^1\) source recovery uses the uniform numerator bound \(W^2-W_A^2\); the outer/source/scale limit order is unchanged.

## Sources and boundary

The inherited input hashes are:

* `current-fk-completion.md`: `7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5`.
* `fk-source-information-sharpening.md`: `1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f`.

CMR's [arXiv:cond-mat/9806312v1](https://arxiv.org/html/cond-mat/9806312v1), zero-field section, equations (5)–(11) and the following blue/red bond rule, was directly read. The present \(\Omega\) is its classical blue marginal. The quotient law is an exact marginal rewriting, not a new coupling invention; root is separately developing the red-edge source interface. Only the specified zero-field material was used, with no imported external-field or percolation theorem.

The actual residual geometry is now explicit, but not estimated: contracted degrees and multiple-contact couplings have no deterministic uniform smallness, and odd cycles can be frustrated. A useful next result must bound the source-weighted **averaged signed** quotient correlations using actual spatial geometry. The information ceiling alone gives no such estimate, and these identities do not pay the extra-vacuum \(C_{12}\setminus T_1\) contribution or prove a positive critical fourth deficit.

No numerical computation was needed. The analytic one-edge, path, and square calculations address specific sign/normalizer risks; they are not a new generic \(K\)-counterexample search.
