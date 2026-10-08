# Independent review of the one-spin current normalizer audit

Adopted in Ising 3.3.3, batch 63. Root read the complete author157/review119, both full ledgers/freezes and the exact checker/output; independent review is by current_six_degree_continuation. Historical no-publication statements retain their frozen-stage meaning. [Exact frozen objects](../input/normalizer-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit **Ising 3.3.3**. Independent non-author reviewer: **/root/current_six_degree_continuation**. Author of the reviewed note: **/root/retained_profile_continuation**.

**Verdict: PASS, with no required mathematical revision.** I read the complete frozen note and independently reconstructed N1–N12 from the original current conventions, the official v3 source, and the exact one-spin sums. The identified failures of the minus-field analogue of (C.11), of (C.12), and of the final equality in (C.13) are correct under the graph and standard current weights stated by the source. The original Ding–Song–Sun theorem is unaffected.

The reviewed main file is one-spin-current-normalizer-audit/one-spin-current-normalizer-audit.md, **11,922 bytes / 157 LF**, SHA256 **4a4c527337109e34983fa357ec4408a02f5ba267b86df0c0efe8f064c8a87456**, Git blob **fc29c297f9d7f2e3df559ecaa32c7d6a354fc470**. Its author freeze is dated 08:58:55 UTC. I had no contribution to its derivation before that freeze. The author note, its checker and output, all source files, and previous research files remain unchanged.

## 1. Primary convention and typography

I independently reopened the official [arXiv v3 HTML][A] and [v3 PDF][P]. The relevant HTML reading includes the normalized spin partition function, the current expansion and switching proof, all of §7.3, and all of Appendix C. The bound local PDF was additionally read as extracted text at the relevant sections; its printed pages **18, 39, and 40 were actually viewed as images**. The [metadata][M] identifies v3 as submitted **18 September 2025**; a later rendering date is not a new version.

The enhanced graph in (C.7)–(C.10) has two distinct parallel ghost edges at each physical site: one with coupling \(h_x\), the other with \(g_x\). The absolute reference retains both with couplings \(h_x,|g_x|\). The three partition functions immediately preceding (C.11) are therefore different functions in general. On PDF page 40, (C.11) visibly has two denominators \(\widetilde Z\); its minus-field analogue is stated immediately below. The observable is read as the intended \(\sigma_x\sigma_{\mathfrak g}\), consistently with the source set and (C.9). The audit does not depend on the printed stray \(y\).

There is one additional **source typography clarification**. Both the HTML and PDF page 18 display a duplicated exponent in (7.11). The standard weight used in N2 is fixed unambiguously by the Taylor expansion (4.3)–(4.5) and the immediately following signed identity (7.12):
\[
w_{|J|}(n)=\prod_e |J_e|^{n_e}/n_e!,
\qquad w_J(n)=s_J(n)w_{|J|}(n).
\]
Here inverse temperature is absorbed into \(J\). I use these mutually consistent definitions, rather than interpreting the isolated duplicated exponent as a different current model. This clarification does not alter N2 and is not one of the three auxiliary-equality discrepancies being certified.

Definition 7.3 makes frustration freedom a condition on the **support**: every supported cycle must have an even number of negative couplings. It is not a condition merely on the parity of the occupation of each edge. Consequently a two-edge cycle using the positive \(h\)-edge and the negative \(g\)-edge is frustrated whenever both are present.

## 2. Exact mixed-current normalization: N1–N4

On a finite graph, define the unnormalized signed source partition function by
\[
Z_J(A)=2^{-|V|}\sum_\sigma \sigma_A
\exp\!\left(\sum_e J_e\sigma_{e^-}\sigma_{e^+}\right)
=\sum_{\partial n=A}w_{|J|}(n)s_J(n).
\]
Write \(Z_J=Z_J(\varnothing)>0\). The two-current sums converge absolutely: omitting all source constraints bounds their absolute sum by \(\exp(2\sum_e|J_e|)\). Rearrangements by total current are therefore justified.

Without a frustration-free indicator,
\[
\sum_{\partial n_1=A,\ \partial n_2=\varnothing}
w_{|J|}(n_1)w_{|J|}(n_2)s_J(n_1)
=Z_J(A)Z_{|J|}.
\]
To impose the indicator without changing the sum, fix a total current \(m\). Replace each of its edge occupations by labelled copies. The product weight equals \(w_{|J|}(m)\) times the number of compatible assignments of these copies to the two colors. If the support of \(m\) contains a frustrated cycle, choose the cycle and one copy of each of its edges as a deterministic function of \(m\), independent of the coloring. Toggle the colors of those copies. Each cycle vertex has even toggled degree, so the two source sets remain \(A\) and \(\varnothing\). The total current and each labelled contribution's absolute weight remain fixed, while \(s_J(n_1)\) changes sign. This is an involution. It also applies to a two-edge cycle of distinct parallel edges. Edges of zero coupling contribute no positive-weight occupied terms.

Thus all frustrated totals cancel, giving exactly N3:
\[
N_J(A):=\sum_{\partial n_1=A,\ \partial n_2=\varnothing}
w_{|J|}(n_1)w_{|J|}(n_2)s_J(n_1)
\mathbf1_{\mathrm{FF}_J}(n_1+n_2)
=Z_J(A)Z_{|J|}.
\]
In particular,
\[
\frac{N_J(A)}{Z_{|J|}^{\,2}}
=\frac{Z_J}{Z_{|J|}}\langle\sigma_A\rangle_J,
\qquad
\frac{N_J(A)}{Z_JZ_{|J|}}=\langle\sigma_A\rangle_J.
\]
These are identities for the **signed first current and absolute-reference second current**. No positivity of a signed law or unproved current comparison is used. For the two field choices on the enhanced graph, \(Z_{|J|}=\widetilde Z\), proving N4 with its stated factor \(Z_\pm/\widetilde Z\). This agrees with the mixed \(Z_JZ_{|J|}\) normalizer actually retained in §7.3, (7.19).

Restoring this missing factor repairs that individual correlation representation. It does not make the two signs share one frustration-free event or justify the subsequent cancellation.

## 3. Independent exact one-spin calculation: N5–N9

Set \(h=\log(3)/2\) and \(g=\log(2)/2\). Then \(h>g>0\), \(a=\tanh h=1/2\), and \(b=\tanh g=1/3\). There are no physical edges. The normalized two-spin ghost partition function reduces to the normalized one-spin partition function: the two possible values of \(\sigma_x\sigma_{\mathfrak g}\) each occur twice. There is no missing ghost factor of two.

Scaling both pairs of one-spin Boltzmann weights by the same \(\sqrt6\) gives \((6,1)\) at \(h+g\) and \((3,2)\) at \(h-g\). Therefore
\[
m_+=5/7,\quad m_-=1/5,\quad m_++m_-=32/35,
\qquad \widetilde Z=Z_+=\frac7{2\sqrt6},\quad Z_-=\frac5{2\sqrt6}.
\]
This independently verifies N5–N7 and \(Z_-/\widetilde Z=5/7\).

In the first current the sum of the two edge occupations must be odd; in the second it must be even. For the all-positive model, their complete generating functions are \(\sinh(h+g)\) and \(\cosh(h+g)\). There is no frustration, and \(R_+=5/7\).

For the minus model, frustration freedom allows only the \(h\)-edge or only the \(g\)-edge. The source constraint excludes the empty support, so these classes are disjoint and exhaustive. Their contributions are respectively \(\sinh h\cosh h\) and \(-\sinh g\cosh g\), including every nonnegative occupation allowed by the parities. In the second class the first current's occupation of the negative edge is odd. Hence
\[
N_-=\sinh h\cosh h-\sinh g\cosh g
=\frac23-\frac38=\frac7{24},
\qquad \widetilde Z^{\,2}=\frac{49}{24}.
\]
Equivalently \(N_-=\sinh(h-g)\cosh(h+g)\). Thus the printed normalization gives \(R_-=1/7\), whereas division by \(Z_-\widetilde Z=35/24\) gives the actual \(m_-=1/5\). This proves N8–N9 without a current cutoff.

## 4. The two subsequent displays: N10–N12

For this original choice \(g>0\), \(\mathcal E_-=\varnothing\) and \(\mathcal E_+=\{e_g\}\). The second indicator in (C.12) is automatic. The first is equivalent to zero total occupation of \(e_g\): any occupied \(e_g\) itself supplies a path ending through that edge. Thus the displayed right side is \(2\sinh h\cosh h/\widetilde Z^2=32/49\).

The three calibrated comparisons are:

| Display being checked | Value of its displayed current expression | Value of its asserted spin expression |
| --- | ---: | ---: |
| Minus-field analogue of (C.11) | \(1/7\) | \(1/5\) |
| (C.12) | \(32/49\) | \(32/35\) |
| Final equality of (C.13) | \(10/7\) | \(2\tanh h=1\) |

The source's cancellation step has a distinct event problem. N11 uses \(n_1=(1,0)\), \(n_2=(1,1)\) on \((e_h,e_g)\). The source parities are odd and even, its absolute weight is \(h^2g>0\), and the total support is frustration free for the plus couplings but frustrated for the minus couplings. It contributes to only one of the two restricted sums. More globally, even the sum of the two incorrectly normalized FF expressions is \(R_++R_-=6/7\), not the proposed \(32/49\); their difference is \(10/49\). This confirms that the failure of (C.12) is not explained away by pretending the two FF events coincide.

After both indicators are dropped in (C.13), the graph and its two parallel absolute-coupling edges have not been changed. The unrestricted source/vacuum product sum is therefore
\[
2\,\frac{\sinh(h+g)\cosh(h+g)}{\cosh^2(h+g)}
=2\tanh(h+g)=10/7.
\]
It cannot equal the value \(1\) in the graph with only field \(h\). A proposed replacement graph, edge weight, or normalizer would be a separate argument; none was used in the review.

## 5. Exact checker and limits of the verdict

I read all **80 LF** of check-one-spin-exact.py and all **100 LF** of the author's exact-output.json. After the analytic reconstruction, I copied the checker unchanged into a new calibration directory and executed that copy **once**, using uv run --no-project python -B. Every assertion passed. Its generated output is byte-for-byte identical to the frozen author output: **2,138 bytes**, SHA256 **2793f2b1ba3fe6ca4cb8eb80dfddc1a22fb6b6dee66ead4cb9910b6c2bb8b817**. There was no parameter search, current truncation, floating-point calculation, or execution in the frozen author directory.

The original [DSS paper][D] was freshly reopened for its finite-graph setup, Theorem 1.1, and Corollary 1.3. Its theorem yields the form \(m(h+g)+m(h-g)\le2m(h)\) by spin flip; on this example the direct calculation gives \(32/35\le1\). The alternative proof's invalid auxiliary equalities do not refute this theorem. No whole-paper review of either source is asserted here.

The verdict also does not invalidate the correctly normalized cancellation N3, the previously reviewed HP/CL component identities, or the PD use of the original DSS theorem. It provides no hit comparison, conditional one-pin payment, positive-dose screen, or solution of the critical three-dimensional scaling-limit problem.

## 6. Reading and preservation record

The source ledger records the full author-note, author-ledger, author-freeze, and checker/output readings; the exact frozen identities; and the actual primary reading ranges. All **nine** objects listed by the author's freeze were rehashed. The author metadata builder was identity-checked but neither read as mathematical evidence nor executed. The author's broader retrieval capture was identity-checked and inventoried; it is not represented as a new complete reading by me. In particular, I did not independently read v1 or assume byte identity between v1 and v3.

My own capture preserves text returned by fresh official-source calls. It is not a hash of the original whole HTML or PDF. The existing whole v3 PDF was rehashed, locally extracted, and used for the page images just described; it was not represented as a newly downloaded or wholly read PDF. The earlier PD and CL review identities are bound only to document the previously audited dependency separation, not to imply that those full proofs were repeated in this review.

[A]: https://arxiv.org/html/2509.02850v3
[P]: https://arxiv.org/pdf/2509.02850v3
[M]: https://arxiv.org/abs/2509.02850
[D]: https://arxiv.org/html/2107.09243v3
