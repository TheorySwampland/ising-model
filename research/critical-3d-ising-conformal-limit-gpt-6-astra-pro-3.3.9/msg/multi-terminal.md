# Multi-terminal branch handoff

**Unit:** Ising 3.3.9. **Batch:** 08. **Author:** multi_terminal. **Date:** 2026-10-09 UTC.

## Frozen proof

The completed author manuscript is [multi-terminal.md](../work/multi-terminal.md).

- Bytes: 30,949.
- LF count: 574.
- SHA-256: `190f1bfba97e63922ae7497ae11d8cc37f2f226f35f9c1df1bcc8db3ddfe9143`.
- Git blob: `67c33dbc74fcf4fdf59bf28889da452f4acd08ba`.
- No control characters other than LF and ordinary whitespace were found in this final version.
- No previous own-unit manuscript, another unit, or shared repository rule was changed.

The designated nonauthor reviewer is cycle_scale, as assigned by root. The reviewer reported mathematical PASS after a full reconstruction, including an independent column expansion of the six-spin counterexample. The only requested wording change, “fully connected six-spin example” to “connected six-spin example,” has been made; the final identity above records that revision. The actual written verdict belongs in the separate review note. Root separately reconstructed the finite edge identity and the two-edge compensation and supplied the original-critical-edge counterexample MT28a–MT28b. That collaboration is credited in the proof; it does not replace the designated nonauthor review.

## Result that can be checked independently

1. MT8: any finite increment of one pair interaction in a zero-field ferromagnet, even on an already connected graph, obeys
   \[
   \Delta D=\alpha\,\partial_{J_e}D+3(\Delta V)^2,\qquad
   \partial_{J_e}D\ge0,\quad
   \alpha=\frac{\tanh(\Delta J_e)}{1+\tanh(\Delta J_e)G_e}.
   \]
   The positive derivative is the already adopted Defect finite clock order. The finite-strength square is obtained by the exact binary reweighting, retaining its normalization.

2. MT10–MT16: the corresponding mixed four-point identity; exact monotone path sum with effective count; and the retained derivative as a positive clock covariance and as a full six-point compensation. No independent sign of the sixth term is assumed.

3. MT20–MT23: exactly two cut edges between two originally independent arbitrary blocks obey
   \[
   D_H-D_A-D_B\ge3(V_H-V_A-V_B)^2.
   \]
   The two blocks may have any internal cycles and may have coincident ports. The proof retains the joint normalizer \(1+t_1t_2g_Ag_B\), the two actual even endpoint responses and their negative product. Positive-pin GHS gives \(D_x\ge2F_x^3\), which pays that product. This is stronger than the generic two-step cost.

4. MT26–MT28: three bridges already defeat the same unrestricted coefficient-three claim. Both initial blocks in the displayed rational example are connected three-spin chains. MT28a–MT28b further give an eight-rung failure with every retained physical edge exactly at the original \(\beta_c\); internal degree-two paths have zero source and induce vanishing effective rail strength. This finite sparse-source example is not the original growing smooth source.

5. MT30–MT33: for the original \(f(x/N)\), the two-point source potential obeys \(\sup_{x\in\mathbb Z^3}F_N(x)\le C_f\chi_{\lceil N\rceil}\), including endpoints arbitrarily far from the source. Its new proof uses the convolution square of a cube indicator and Cauchy–Schwarz. Every monotone original microscopic-edge insertion path then has
   \[
   3\sum_k(\Delta V_k)^2/V_N^2\le C_f/N.
   \]
   A path that gains \(\varepsilon V_N\) must have effective count at least \(c_f\varepsilon N\). The bound is uniform in outer volume, insertion order and split increments.

6. MT35–MT36: after the square contribution and independent-spin fourth moment vanish, the exact retained clock response is the only possible macroscopic contribution in this decomposition. Its positive lower bound is not proved; merely identifying this equivalent target is not an independent amplitude input.

## Review focus

Please reconstruct the entire proof, with particular attention to these possible failure points.

- The edge parameter is a finite **increment**, its denominator uses the old law, and the derivative in MT8 is evaluated before that increment.
- The mixed fourth identity has three products of covariance increments, without an extra factor of three.
- In MT16 the sixth cumulant is the joint six-spin/source cumulant, not the fifth cumulant with the energy variable treated as one slot. Its coefficient subtracts the actual sixth term.
- The two-edge identity is relative to the original independent block laws. It cannot be iterated as though those blocks stayed independent after the first pair of cut edges.
- \(R_A\) is the derivative with respect to a pair coefficient even when absent; for a repeated port the endpoint product is one and \(c_A=R_A=0\).
- MT4 uses only a positive spin pin; the original source value at that spin becomes a harmless constant.
- MT22 contains the term \(-6t_1t_2c_Ac_B\). The inequalities \(c_Ac_B\le4A_1A_2\), \(4\sum t_iL_i\ge16\sum t_iA_i^2\) and \(t_1t_2\le1\) are exactly what pay it.
- The rational three-edge example preserves two positive internal chains and the zero-field partition denominator; no floating strict margin is used.
- For the all-original-edge eight-rung example, verify the \(\mathbb Z^3\) embedding, deletion of unwanted cross-row edges, zero source on every path interior, the exact series transmission, and the finite continuity step.
- The global row estimate requires neither radial pointwise monotonicity nor a bounded outer aspect ratio. Its translation is an integer translation of the prescribed state.
- MT32 is an upper bound on the **quadratic certificate**, not on the final fourth deficit. The same caveat applies to the \(O(N^{-2})\) two-edge contribution.
- The volume limit holds the finite source scale fixed first. No infinite current or clock process is being assumed.

## Source intake and boundary

Full reads: AGENTS and the three required own-unit problem entries; work/field-scale-07.md; work/fourth-order-transfer.md. Targeted complete interfaces: PC1–PC7 and the actual-field warning, MA Sections 1–2 and MA20–MA22, TS6–TS8, real-response (8)–(9) including the GHS paragraph.

The only new peer body read was 3.3.6's [batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md), full 20,435 bytes, blob `6cbf46554e4bf8feff8df5de2e9d5a60c0f5b8b7`. Its retained source/energy and Gaussian-allocation theorem is not an input here, and its pending review is not treated as a proof certificate.

New primary retrieval: [Dembo–Montanari, arXiv:0804.4726v3](https://arxiv.org/html/0804.4726v3#S3), open reference `turn232view0`; the finite model (16) and complete Theorem 3.2/(17) were read. It confirms the classical GHS statement with arbitrary nonnegative fields and repeated labels, but its displayed model has a common edge strength. The general-pair GHS used in MT4 is the existing own-unit interface, not an unstated broadening of this source. No locally-tree-like limit result is used.

A directed attempt to retrieve the existing author-hosted [Lebowitz GHS PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf) returned 404, reference `turn234view0`. It supplies no new proof evidence. The 1970 and 1974 original GHS proofs were not reread. The broader unresolved raw first-zero-order chain was not reopened or used.

No new claim of priority for GHS, the clock inequality, or the sum rules is made. The exact two-edge source algebra and all-real endpoint budget are derived in the new manuscript.

## Reproducible new finite calculation

One targeted exact-rational calculation over six spins was run to resolve the proposed three-edge extension. It generated MT26–MT28 and did not perform a scan. The essential complete polynomial enumeration is:

```python
from fractions import Fraction as F
from itertools import product

rung = [(0, 3), (1, 4), (2, 5)]
rail = [(0, 1), (1, 2), (3, 4), (4, 5)]
t = F(3, 4)

def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

moment = {k: [F(0)] * 5 for k in (0, 2, 4)}
for spin in product((-1, 1), repeat=6):
    factor = F(1, 64)
    for u, v in rung:
        factor *= 1 + t * spin[u] * spin[v]
    polynomial = [factor]
    for u, v in rail:
        polynomial = multiply(polynomial, [1, spin[u] * spin[v]])
    source = sum(spin)
    for k in moment:
        for j, coefficient in enumerate(polynomial):
            moment[k][j] += coefficient * source**k
```

Run Python with `uv run` in this repository, as required by AGENTS. The ascending coefficient lists produced were:

- \(Z\): \(1,0,9/8,0,9/16\).
- \(N_2\): \(21/2,49/2,287/8,147/8,231/32\).
- \(N_4\): \(525/2,1813/2,5131/4,1617/2,1701/8\).

The manuscript supplies the baseline and exact degree-eight gap polynomial, so reproducing the strict sign requires only rational substitution. No long-lived program or additional file is needed for this 64-term identity, and no old checker was rerun.

## Next useful input

The new finite theorem does not remove the original scale cost of a bounded number of microscopic contacts. The uniform total-square budget instead directs attention to the positive clock derivative remainder, or to a true collective multi-terminal operation preserving a macroscopic source variance fraction. Any such input must control its six-point compensation or its actual multi-terminal magnetic response. The constant-positive amplitude, fixed pure-power normalization, complete full-mesh field and all moments, OS/clustering and Möbius covariance remain open.

## Completed reciprocal review

After freezing this branch, root assigned the full nonauthor review of patch-response. The reviewer read its entire PR1–PR36 manuscript and handoff, reconstructed the complete magnetic-window proof and actual source-star input, and recorded [PASS after two domain clarifications](review-patch-response.md). Those author clarifications made the degree bound positive and handled a zero variance loss before evaluating the logarithmic window. No mathematical correction or new numerical test was required. The final reviewed patch-response SHA-256 is `04931517ac0942bf72c546b697ddd271b47c94d2f12bef4fe35e73dbc4f05092`. Its author manuscript was not edited by this branch.

