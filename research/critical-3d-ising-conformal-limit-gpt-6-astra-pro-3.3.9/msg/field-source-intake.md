# Field source intake

Date: 2026-10-09 (Asia/Shanghai). Unit: Ising 3.3.9. Research branch: `magnetic_source`.
Read-only remote baseline: `74cbd4b46942c393345d1d760e64bcfbc5b38af8`.

## Outcome

This targeted window did not obtain an unconditional three-dimensional upper equation of state, a same-scale bound

\[
 b_{\lfloor\lambda N\rfloor}^{\,2}\leq C\chi_N/N^3,
\]

or the upper scaled-pressure amplitude needed in [source-audit.md](../work/source-audit.md). This is a bounded search outcome, not an exhaustive theorem-nonexistence claim.

There is a concrete new research filter. The finite screening mechanism based on independent even ghost-edge insertion has total action

\[
 \sum_z\log\cosh(tw_{N,z}/\sqrt{V_N})
 \leq\frac{t^2\sum_z w_{N,z}^2}{2V_N}
 =O_f(\chi_N^{-1})\longrightarrow0.
\]

This remains true even if the complete current component is retained. Thus this particular screening factor cannot itself produce a fixed normalized magnetic-response loss. Its complete finite proof, the surviving source-current ghost term, a valid three-dimensional finite boundary comparison, and the conditional-variance scope of DSS are in [field-screening.md](../work/field-screening.md).

## Starting record and peer intake

The entire own-unit `ENTRY.md`, `input/problem.md`, `input/README.md`, and `work/source-audit.md` were read before the search. The failed Newman 1979, Shlosman and Ellis–Newman retrieval routes were not repeated. No unavailable source from that record has been silently adopted.

The following peer files were fetched at the immutable baseline above and read in full. They were used for navigation and avoiding duplicated source work, not as additional axioms.

| Peer file | Git blob | Consequence for this search |
| --- | --- | --- |
| `3.3.3/input/recent-primary-lattice-scope-check.md` | `b35ac93ffeac0e8ac3fc7b70cada50f2540f2cbc` | The freshly checked 2026 high-dimensional and exponent-certification claims were not re-audited merely because they were recent. Their absent verified lattice-to-three-dimensional bridge remains visible. |
| `3.3.3/input/primary-scope-and-three-current-transport-intake.md` | `4a9819937df5e0f93b45d0f5b9a89f5aa75793aa` | Three-current positivity does not by itself provide a normalized attachment probability. No transfer to the magnetic ghost event is inferred. |
| `3.3.6/msg/source-variance-literature-note.md` | `aba7a5fdfef5d4b217e86f0cd921be845838ad6f` | The current-to-FK and complete-component coloring inputs do not already state the needed source-variance or boundary-amplitude upper comparison. |
| Original 3.3.1 `work/pinned-ghs-macroscopic-defect.md` | `1f87808f431124106d803016a70bf63693fd09af` | The positive-field pinning mechanism is already developed. The signed-background DSS endpoint factor is retained as a compatible interface, not claimed as a wholly new correlation inequality. |

Here `3.3.k` abbreviates `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.k`; original 3.3.1 is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`. The local copy of the last peer file had one extra terminal LF; removing that LF for the read-identity calculation, without modifying the peer file, exactly matched the remote blob. No peer file was written.

## Adopted finite primary input

### Ott

S. Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), 26 June 2019; CMP 374 (2020), 1361–1387.

The model convention, Theorem 1.2, the switching representation in §2.4, the complete finite Lemma 3.2 proof and Appendix A.1 were read. The inverse temperature is absorbed into the couplings and the magnetic parameter is dimensionless. The finite lemma is valid for any graph; its untruncated prefactor is the two-point function at the same nonzero field. Even insertion on a ghost edge gives a `sech(h)` cost, whose logarithm is quadratic at small field. The inhomogeneous finite extension is proved in the companion note. Its normalized total-action calculation uses the actual critical probe variance and supplies the failure conclusion above.

The Ornstein–Zernike asymptotic in Theorem 1.3 is a fixed-positive-field result; the proof of that full theorem was not audited or used. It is not a uniform joint limit in distance and field.

### Ding–Song–Sun

J. Ding, J. Song and R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), 28 March 2022; PTRF 186 (2023), 477–492, [DOI](https://doi.org/10.1007/s00440-022-01132-1).

Theorem 1.1, its complete two-parameter induction proof and algebraic Lemma 2.1, Corollary 1.3 and both proofs, and Appendix A were read. The theorem permits mixed-sign backgrounds. Its pinning proof yields
\(\operatorname{Cov}_r(\sigma_x,\sigma_y)\leq(1-m_y(r)^2)G_0(x,y)\).
The companion note derives the positive-source contraction and the exact exterior-prediction variance inequality. Covariance domination survives deterministic boundary conditioning; an unconditional covariance still contains the variance of the conditional mean. Appendix A also rules out assuming monotone covariance decay along an arbitrary signed-field ray. Corollaries 1.6 and 1.8 have positive exponential mixing rates only below \(\beta_c\); they supply no positive rate at the target critical point.

## Further primary scope

### Homogeneous mass gap

J. Fröhlich and P.-F. Rodríguez, *On Cluster Properties of Classical Ferromagnets in an External Magnetic Field*, [arXiv:1512.05707v1](https://arxiv.org/pdf/1512.05707v1), 17 December 2015; [journal DOI](https://doi.org/10.1007/s10955-016-1556-2).

Read scope: model assumptions C1/C1′/C1″/C2, definition (2.2), Theorem 1, and the displayed maximum-principle passage (2.13)–(2.17), including Corollary 4. Nearest-neighbor Ising in dimension three fits the model hypotheses. The source states an asymptotic homogeneous mass-gap bound proportional to \(|\operatorname{Re}h|\). Even granting this bound, it gives only a guaranteed exponent of order \(hN\) at distance \(N\); for \(h\asymp V_N^{-1/2}\), that tends to zero. Its asymptotic rate definition also does not by itself furnish the required finite-box estimate with a prefactor uniform as \(h\downarrow0\). No result from this paper is used in the companion finite proof. The fixed-field clustering theorem is not a normalized source-response upper amplitude.

### One-arm upper proof

W. van Engelenburg, C. Garban, R. Panis and F. Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), 16 December 2025.

The new reading here was §2.4 and the complete warm-up proof §3.2.1, supplementing the previous batch's dimensional scope check. Theorem 2.20 is a magnetization **lower** bound in every dimension. Its complementary upper bound, Theorem 2.21, requires \(d\geq4\). The finite boundary-field interpolation itself does not need that restriction; the companion note proves a dimension-three version with an explicitly retained surface factor. It becomes small at fields much larger than the normalized critical source field. Thus this derivation still needs an independent three-dimensional upper equation of state. The stronger zero-field prefactor displayed in (3.9) was not inferred solely from Ott's differently normalized finite lemma and is not needed here.

### Nonamenable graph

T. Hutchcroft, *Continuity of the Ising phase transition on nonamenable groups*, [arXiv:2007.15625v1](https://arxiv.org/html/2007.15625v1).

The weighted graph definition, Theorems 1.1, 1.3 and 1.4, and their surrounding scope were inspected. The power-law magnetization upper bound explicitly assumes a nonamenable transitive unimodular graph. The nearest-neighbor cubic lattice is amenable: cubic sets have edge-boundary-to-volume ratio tending to zero. This theorem cannot be applied to the target graph. Its full proof was not audited because the graph hypothesis already fails.

### September 2026 extension

The search located Abdelghani–Bauerschmidt–Bodineau–Dagallier, [arXiv:2609.08980](https://arxiv.org/abs/2609.08980), and Ho, [arXiv:2609.10528v1](https://arxiv.org/html/2609.10528v1). The first abstract was accessible but the attempted full HTML and PDF endpoints failed. Ho's finite continuous-spin statement and its complete displayed proof were readable. These are extensions of DSS to an even-potential class. They do not state a critical nearest-neighbor three-dimensional amplitude comparison or a scale-uniform strict contraction. The original Ising DSS source already supplies the finite comparison needed here, so neither extension is added as a proof dependency.

## Direction and limit check

The following distinctions control the use of the intake.

| Candidate | Valid quantity | Unpaid step |
| --- | --- | --- |
| Mean-field magnetic estimate valid in all dimensions | \(m_c(h)\geq c h^{1/3}\) | The pressure criterion requires an upper bound. Integration of this lower bound gives a lower pressure bound and has the wrong direction. |
| DSS under arbitrary boundary fields | Local conditional covariance is at most its finite free value | The variance of the conditional mean must be retained after averaging. Formula (F16) gives a lower bound for it. |
| Fixed nonzero homogeneous field clustering | Infinite-volume connected correlation decays at fixed field | A uniform finite estimate must be paid for before setting \(h=h_N\); an asymptotic mass rate alone does not give it. |
| Ott even ghost-edge suppression | Explicit finite factor with cost \(\sum\log\cosh g_z\) | At the original normalized compact source the entire cost is \(o(1)\), independent of component geometry. |
| Homogeneous field domination of a compact source | A legitimate upper comparison of the local log-mgf | The zero-field variance and pressure must be matched at the same source scale; existence of pressure or pinching of unnormalized Lee–Yang zeros does not do this. |

The companion note supplies an explicit finite comparison rather than interchanging limits: fix the local region and field, compare finite models, then exhaust the outer free volume. When a homogeneous thermodynamic quantity is used, its limit is taken at each fixed positive field. Subsequent choices of a sequence of fields use the already established pointwise inequality.

## Search record and continuation

Queries were focused on critical three-dimensional magnetization upper bounds, quantitative critical continuity, magnetic screening, field mass gaps, and the names Fröhlich–Rodríguez, Ding–Song–Sun, Hutchcroft and Panis. Broad four-query searches containing `screening` produced substantial unrelated material and were discarded; narrower named-source queries found the original primary texts above. Search coverage is incomplete. No simulations, resummations or assumed-CFT exponent intervals were imported as lattice theorems.

The useful next source question is more specific than another search for exponential decay: does a theorem control the original **source-current** ghost-connection probability, or the two-current alternating ghost attachment, at \(g_z=t w_{N,z}/\sqrt{V_N}\)? Such a result must survive the \(o(1)\) total even-insertion cost and keep the original current normalizer. Alternatively, an upper bound on the exterior prediction variance in (F16), with the original source covariance, would alter the boundary route. No such input was obtained in this window.

No commit, branch update or Forum message was made by this branch. Only the two new files named above were written; prior and concurrent unit work was preserved.
