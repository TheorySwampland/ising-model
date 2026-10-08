# One-spin calibration of a signed-current cancellation

第63批经[完整非作者审稿](review-one-spin-current-normalizer-audit.md)采用。下文未审状态保留原冻结历史；数学正文不改，仅校准原 v3 的三个辅助等式，原 DSS 定理不受否定。[来源与实际阅读](../input/normalizer-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Author and reader: retained_profile_continuation. This is a narrow check of the displayed Appendix C formulas in Michael Aizenman, *Geometric analysis of Ising models, Part III*, **arXiv:2509.02850v3** (18 September 2025). It is not a review of the entire paper.

**Finding.** With the enhanced graph, current weights, and normalizer stated immediately before (C.11), the minus-field version of (C.11) is missing a partition ratio. On the same one-spin model, the displayed equality (C.12) and the final equality in (C.13) also fail. The calculation below sums the allowed currents exactly through their even/odd generating functions. There is no current-count cutoff or floating-point approximation.

The original Ding–Song–Sun inequality remains the established input from its own paper. The discrepancy here concerns a later proposed random-current proof. Neither the frozen 3.3.3 PD argument nor the CL signed-field component identity uses these Appendix C formulas. No general current-hit comparison or boundary-recovery claim is deduced from this audit.

## 1. Source convention being checked

Appendix C starts from fields \(h\ge0\) and arbitrary \(g\), adds one ghost \(\mathfrak g\), and puts parallel ghost edges of couplings \(h_x\) and \(g_x\) at each physical site \(x\). Its reference partition function \(\widetilde Z\) uses \(h+|g|\), while \(Z_+\) and \(Z_-\) use \(h+g\) and \(h-g\). The displayed (C.11), followed by its stated minus-field analogue, uses **two factors \(\widetilde Z\)** in the denominator:

\[
R_\pm=
\frac1{\widetilde Z^2}
\sum_{\substack{\partial n_1=\{x,\mathfrak g\}\\
\partial n_2=\varnothing}}
w_{|J|}(n_1)w_{|J|}(n_2)\,
s_\pm(n_1)\,\mathbf1_{\mathrm{FF}_\pm}(n_1+n_2).
\tag{N1}
\]

Here \(s_\pm\) is the sign of the first current from the signed edges, and \(\mathrm{FF}_\pm\) is the frustration-free condition for the corresponding signed graph. We use the intended observable \(\sigma_x\sigma_{\mathfrak g}\), as indicated by the source set and surrounding construction, so the calculation does not rely on the stray \(y\) in the printed left side.

The positive weights throughout are
\[
w_{|J|}(n)=\prod_e\frac{|J_e|^{n_e}}{n_e!}.
\tag{N2}
\]

These are precisely the source's current weights, with inverse temperature absorbed into the couplings. The partition functions use the normalized spin sum \(2^{-|V|}\sum_\sigma\); this choice cancels consistently in all the following ratios. [A, Appendix C, (C.7)–(C.11); §7.3, (7.11)–(7.19)]

For comparison, direct signed expansion and cancellation on a frustrated cycle give, for an even source set \(A\),
\[
\sum_{\substack{\partial n_1=A\\\partial n_2=\varnothing}}
w_{|J|}(n_1)w_{|J|}(n_2)
s_J(n_1)\mathbf1_{\mathrm{FF}_J}(n_1+n_2)
=Z_J(A)\,Z_{|J|}.
\tag{N3}
\]

To verify (N3), first omit the indicator: the two absolutely convergent sums multiply to the right side. At each fixed total current whose support has a frustrated cycle, choose such a cycle from the total support and exchange one labelled edge copy along it between the two currents. This preserves both source sets and the total current, and reverses the first current's sign. In the labelled multigraph counting form of the switching identity it is a weight-preserving involution. These terms cancel. This is the same type of cancellation used in the source's §7.3; it is a signed first current paired with an absolute-coupling reference current.

Consequently the normalization \(\widetilde Z^2\) in (N1) gives
\[
R_\pm=\frac{Z_\pm}{\widetilde Z}
\left\langle\sigma_x\sigma_{\mathfrak g}\right\rangle_{h\pm g},
\tag{N4}
\]

rather than the bare correlation in general. Equivalently, normalizing that mixed-current numerator by \(Z_\pm\widetilde Z\) produces the desired correlation. This observation by itself does not repair the subsequent comparison: its two signed partition functions and its two frustration-free events differ.

## 2. A single physical spin and the complete current sum

Take one physical spin \(\sigma\), no physical edges, and
\[
h=\tfrac12\log3,\qquad g=\tfrac12\log2,\qquad
a=\tanh h=\tfrac12,\quad b=\tanh g=\tfrac13.
\tag{N5}
\]

These fields satisfy the stated hypotheses \(h>g>0\). The ghost graph has exactly two parallel edges between \(x\) and \(\mathfrak g\). In the plus model their couplings are \(h,g\); in the minus model they are \(h,-g\). Write \(s_h=\sinh h\), \(c_h=\cosh h\), and likewise for \(g\). Then
\[
\widetilde Z=Z_+=\cosh(h+g),\qquad Z_-=\cosh(h-g),
\quad
\frac{Z_-}{\widetilde Z}=\frac{1-ab}{1+ab}=\frac57.
\tag{N6}
\]

The actual two-state spin calculation is particularly simple. Multiplying all plus and minus Boltzmann weights by the same number \(\sqrt6\) gives
\[
\begin{array}{c|cc}
&\sigma=+1&\sigma=-1\\ \hline
h+g&6&1\\
h-g&3&2
\end{array}
\quad\Longrightarrow\quad
m_+=\frac57,\quad m_-=\frac15,\quad m_++m_-=\frac{32}{35}.
\tag{N7}
\]

Now sum the currents under the exact constraints in (N1). On two parallel edges, \(\partial n_1=\{x,\mathfrak g\}\) means the sum of its two occupations is odd; \(\partial n_2=\varnothing\) means that sum is even.

For the plus model there is no frustration. The full first-current sum is \(s_hc_g+c_hs_g=\sinh(h+g)\), and the second-current sum is \(c_hc_g+s_hs_g=\cosh(h+g)\). Thus \(R_+=\tanh(h+g)=5/7\), as expected because \(Z_+=\widetilde Z\).

For the minus model, a total support containing both parallel edges has a frustrated two-edge cycle. Its frustration-free support therefore uses at most one of the two edges. The source constraint excludes the empty total support. All allowed terms fall into exactly two disjoint classes:

| Total support | First-current sum | Second-current sum | First-current sign | Contribution |
| --- | --- | --- | --- | --- |
| Only the \(h\)-edge | \(s_h\) | \(c_h\) | \(+1\) | \(s_hc_h\) |
| Only the \(g\)-edge | \(s_g\) | \(c_g\) | \(-1\) | \(-s_gc_g\) |

The sums include every allowed occupation number, including the zero second current. Hence
\[
R_-=\frac{s_hc_h-s_gc_g}{\widetilde Z^2}
=\frac{\sinh(h-g)}{\cosh(h+g)}
=\frac17\ne\frac15=m_-.
\tag{N8}
\]

Every entry is exact:
\[
s_hc_h=\frac{a}{1-a^2}=\frac23,\quad
s_gc_g=\frac{b}{1-b^2}=\frac38,\quad
\widetilde Z^2=\frac{(1+ab)^2}{(1-a^2)(1-b^2)}=\frac{49}{24}.
\tag{N9}
\]

The numerator is \(7/24\). Its correct denominator for the minus magnetization is \(Z_-\widetilde Z=35/24\), giving \(1/5\), exactly the independent two-state spin result.

## 3. The subsequent event and final sum

For this same choice \(g>0\), the source's original sets satisfy \(\mathcal E_-=\varnothing\) and \(\mathcal E_+=\{e_g\}\). The second indicator displayed in (C.12), excluding a path starting by \(\mathcal E_-\) and ending by \(\mathcal E_+\), is therefore automatic. Its first indicator says that **all** paths from \(x\) to the ghost end through \(\mathcal E_h\). In this two-vertex multigraph that means the total occupation of the \(g\)-edge is zero. The displayed right side of (C.12) is accordingly
\[
2\,\frac{s_hc_h}{\widetilde Z^2}=\frac{32}{49},
\tag{N10}
\]

whereas the displayed left side is \(32/35\) by (N7). Thus the printed (C.12) cannot be used as an equality on the stated model.

The frustration-free events also differ before any normalization. For example, take occupations
\[
(n_1(e_h),n_1(e_g))=(1,0),\qquad
(n_2(e_h),n_2(e_g))=(1,1).
\tag{N11}
\]

These obey the two source constraints. They have positive weight \(h^2g\) in the absolute reference. Their total support is frustration free in the plus model and frustrated in the minus model. The same total-current term therefore does not have two opposite contributions under the two indicated frustration-free restrictions. This shows why restoring only a common-looking denominator is insufficient justification for the stated cancellation step.

Finally, after dropping both indicators, the unrestricted sum displayed in (C.13), on the same stated graph and with the same \(\widetilde Z\), is
\[
2\,
\frac{\sinh(h+g)\cosh(h+g)}{\widetilde Z^2}
=2\tanh(h+g)=\frac{10}{7}.
\tag{N12}
\]

It is not \(2\langle\sigma\rangle_h=2\tanh h=1\), as asserted by the last equality there. A changed graph, weight, event, or normalizer would require an explicit new argument; none is substituted in this check.

The actual DSS conclusion holds on the example: \(32/35\le1\). The exact calculation only rejects the indicated auxiliary equalities **as printed under their stated conventions**. It does not refute DSS, the valid signed-expansion cancellation (N3), the original HP component identity, or any statement not using those equalities.

## 4. Verification and source scope

The accompanying check-one-spin-exact.py performs one exact rational calibration. It computes the actual magnetizations directly from the two-state weights in (N7), and separately computes the closed current sums (N8)–(N12) from their even/odd formulas. Its output records the disagreements and the correctly normalized identity. It performs no parameter search and no current truncation. This finite check supports the explicit analytic derivation above; it is not a numerical proof of a general inequality.

The primary file read was the official [v3 HTML][A], with §7.3 (complete lines 457–525 of the retrieved rendering) and Appendix C (complete lines 926–1006) actually read, including the definitions, normalizers, events, and proof text. The official [v3 PDF][A-pdf] was independently opened, and its parsed Appendix C lines 2384–2510 were read. A complete copy of that official PDF was subsequently downloaded, its printed pages 39–40 were rendered locally, and both page images were actually viewed and read. Those two pages display the enhanced-graph construction, the definitions of the three partition functions, (C.11)–(C.13), and the intervening proof text. The current [arXiv metadata][A-versions] states v3 was submitted 18 September 2025. The rendering's later generated “Date” is not taken as a new version date.

The initial search had led to v1. Its §7.3 and Appendix C HTML and the corresponding PDF parsed text were read before v3 was retrieved. The earlier web screenshot requests for both versions returned only textual image markers, with no image blocks or visible pixels; those responses did not establish visual reading. The later local v3 rendering is the actual visual check just described. No v1 image-reading claim is made. The v3 sections were retrieved and read separately. This record does not infer a v3 full reading from the v1 reading, and does not assert byte identity between versions or claim that the rest of either 53-page PDF was reviewed.

For the unaffected original result, [DSS] Theorem 1.1 and Corollary 1.3, with setup and scope, were freshly read at rendered lines 45–88. The full DSS proof is not newly audited in this note. Parent /root was informed of the suspected source discrepancy, requested the smallest explicit current calculation, and will separately reopen the official v3 source; that coordination is not an independent mathematical review of this note. No outside message, peer edit, repository mutation, or revision to any previously frozen file was made.

[A]: https://arxiv.org/html/2509.02850v3
[A-pdf]: https://arxiv.org/pdf/2509.02850v3
[A-versions]: https://arxiv.org/abs/2509.02850
[DSS]: https://arxiv.org/html/2107.09243v3

retrieval-text-blocks.json preserves the exact text blocks returned by the actual web calls, with v1 and v3 captures distinguished. Its screenshot-response records preserve textual image markers only; their image-block counts are zero. These captured-excerpt identities are not hashes of the original whole HTML or PDF files. The separately downloaded v3 PDF and the two actually viewed local page images have their own identities. Precise source scope and the freeze are recorded separately.
