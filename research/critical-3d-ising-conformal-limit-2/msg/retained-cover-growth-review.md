# Review of unbounded retained cover growth

Date: 2026-10-07. **Verdict: PASS.** The complete [author proof](retained-cover-growth.md), equations (1)–(16) and every construction and scope statement, was read and independently reconstructed. It proves that no finite universal coefficient bounds each retained cover term by its intrinsic quartic activity, even with a connected degree-three tree, homogeneous positive coupling, strictly positive source, and arbitrarily small physical fourth defect.

Reviewed author SHA256: `784e1b3322d654e112156e293dce1f0fbd15d0ca877e1c08ab170aaa6f46bce7`.

The reviewer did not derive the binary construction. The review checked its full current sums, recurrence, attachment factor, spin-law limit, and perturbation independently. The author adopted one requested wording clarification for the height-zero case: a copy root has **at most** two child edges. The changed paragraph was reread; no formula changed and no correction remains outstanding. No numerical enumeration, current cutoff, or simulation was used.

## Current normalization

The activities in (4) agree with [annealed defect deletion](annealed-defect-deletion.md), (3)–(6), which were reread. Both activities use two currents; the four formal marks in \(B_4\) are ordered and do not introduce a factorial. Repeated marks cancel only in the parity boundary. In particular, the root-only source puts every mark at the root, so both currents are sourceless while the isolated root remains a valid component.

For a complete marked component \(S\), every crossing current count is zero. The two unrestricted exterior vacua supply \(W(H\setminus S)\), proving (5) with the original endpoint normalization \(VW(H)\). Multiplying two such probabilities and grouping their ordered intersecting components by the union gives exactly (6). No edge hyperbolic factor can be removed from \(W=Z_0^2\).

On a tree, parity across each edge cut forces every sourceless count to be even. Thus

\[
\sum_{\substack{j,k\ge0\text{ even}\\j+k>0}}
\frac{K^{j+k}}{j!k!}
=\cosh^2K-1=\alpha.
\]

This is the complete integer-current sum. For every induced forest \(A\), \(W(A)=c^{|E(A)|}\). With unit root source, the nonzero activities are precisely the connected sets containing that root, and both equal \(\alpha^{|E(S)|}\). Splitting the ambient edge count into internal, exterior, and crossing edges then gives (8), including \((1-q)^{|\partial_E S|}\). The complement need not be edgeless.

## Binary recursion

Because both root clusters contain the root, their full covers always intersect. With \(V=1\), summing their component probabilities proves

\[
B_4(T_h)=W(T_h)b_h,
\qquad \Lambda_{T_h}(T_h)=W(T_h)a_h.
\]

For each child branch, the two initial edges are both open, exactly one is open, or neither is open. The successful cases have probabilities \(q^2a_{h-1}\) and \(2q(1-q)b_{h-1}\). Independence of the two branches gives (10), while one component covers the tree with probability \(b_h=q^{2^{h+1}-2}>0\). Division is therefore legitimate. At \(q=1/4\),

\[
r_h=\left(\frac{r_{h-1}}4+\frac32\right)^2,
\qquad
r_h-r_{h-1}=\frac{(r_{h-1}-2)^2+32}{16}\ge2.
\]

Hence \(r_h\ge1+2h\), proving unboundedness without an asymptotic approximation. The value \(r_1=49/16\) matches the peer example.

## Attachment and small defect

The backbone-and-stem graph is a finite connected tree. Each internal binary vertex has degree three, a copy root has at most two child edges and one stem edge, each internal backbone vertex has two backbone edges and one stem edge, and stem interiors have degree two. The selected whole copy \(U\) is connected and induced, with exactly one boundary edge incident to its root.

Before the positive-source perturbation, every contributing \(S,T\subseteq U\) contains that root. Removing either set therefore removes the unique attachment edge. With \(X=H\setminus U\), the four exact partitions in (12) give

\[
\frac{W(H\setminus S)W(H\setminus T)}
 {W(H)W(H\setminus U)}
=\frac1c\,
\frac{W(U\setminus S)W(U\setminus T)}{W(U)}.
\]

Thus the retained ratio is exactly \(c^{-1}r_h=3r_h/4\), independent of the exterior and stem length. The intrinsic \(B_4(U)\) is unchanged because its source is the restriction of the original source. No global endpoint law has been replaced by a single-copy law.

The tree spin representation has independent bond signs of mean \(t=1/2\) and one independent fair spin. Distinct stem products are independent of one another and of the backbone. Consequently every nonconstant product moment of the \(m\) copy-root spins is multiplied by \(t^{L|I|}\), as in (14). These finitely many moments determine their joint law, so that law converges to independent fair signs at fixed \(m,h\). This proves all four limits in (15), including \(\delta_w\to1/m\). The couplings remain fixed throughout.

Choosing \(h\), then \(m>1/\eta\), then a sufficiently large finite \(L\), produces both strict inequalities before perturbation. On this fixed graph, \(B_2\) is quadratic, \(B_4\) and \(\Lambda\) are quartic in the source weights, and their partition denominators are fixed and positive. The spin moments are polynomial and \(V\ge\sum_xw_x^2>0\). Giving every remaining vertex weight \(\varepsilon>0\) therefore preserves both strict inequalities for all sufficiently small \(\varepsilon\). This changes the observed magnetization, not the zero-field Gibbs law. The exact root-only factor need not persist after perturbation; only the strict inequality is used. Common source rescaling preserves both claimed ratios.

## Global scope and provenance

The positive quartic identity gives \(D=2W(H)^{-1}\sum_U B_4(U)W(H\setminus U)\). Together with the two-component expansion, this reconstructs the factor in (16):

\[
\sum_UW(H\setminus U)[\Lambda_U(H)-2B_4(U)]
=W(H)V^2(A_w-2\delta_w).
\]

The complete pinned [source-transfer proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md) was read, including the cavity derivation of its (16) and the same-source forest bound (18). Its correction formula and \(a^3b+ab^3\ge2a^2b^2\) give \(\delta_w\le A_w\le(1+t)\delta_w=3\delta_w/2\) here, also after source perturbation. Thus these examples respect the global factor-two comparison.

At commit `ba9afde9f5d20f2fc6641e636dccfa7d51f17833`, the following peer files were read in full:

* [Retained cover-fusion obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/retained-cover-fusion-obstruction.md), blob `8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78`.
* [Its independent review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-retained-cover-fusion-obstruction.md), blob `f7d4c485896d07baca0f765ebca48355004e25b8`.
* [Source-averaged current transfer](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a`.

The new theorem strengthens the peer's failure at coefficient two to failure at every finite coefficient, while simultaneously retaining connectedness, maximum degree three, one homogeneous coupling, strictly positive source, and an arbitrarily small defect. It concerns a termwise sufficient mechanism. It neither disproves the compensated global comparison nor supplies a theorem about the complete critical cubic lattice, its prescribed smooth-source scaling sequence, marked-plane clearing, or conformal limits. The parameters and positive-source perturbation may depend on \(C,\eta\). All claims in the author's stated finite-model scope pass.
