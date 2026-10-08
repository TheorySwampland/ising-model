# Critical component tightness: input audit and attempted improvement

Research date: 2026-10-08. The authoritative starting point is [collision-component-escape.md](../work/collision-component-escape.md): the four unchanged smooth separated profiles define an actual critical law \(\nu_{R,\mathrm{crit}}\) on finite connected component sets, and its escape probability is at most \(24K_{\rm IR}/(Lm_R^2)\). The new adopted input improves its explicit radius cutoff by a strict squared logarithmic factor. The canonical result is [critical-component-tightness.md](../work/critical-component-tightness.md). No improved fixed power of \(R\) or source-scale tightness has been obtained.

## Dependency audit

The complete peer [axial logarithmic proof](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) and [its written review](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-review.md) were read. The inspected working-tree files agree with these Git blobs:

| Dependency | Blob |
| --- | --- |
| Axial logarithmic proof | `0a0d1e4c64b273769ea159a0fe6bb0673b133044` |
| Original written review | `6d2b4afb961fede3e4ab1ffa19ce7fec8f324690` |

The transferred theorem is precisely
\[
\frac{n^2G(ne_1)}{\log n}\longrightarrow\infty
\quad(n\to\infty\text{ through all integers})
\tag{1}
\]
in the prescribed three-dimensional nearest-neighbor critical free state. Its proof and primary inputs were independently reconstructed for adoption here; no novelty claim is made for (1).

Write \(q(n)=G(ne_1)\), \(H_N=\sum_{k=0}^N(k+2)q(k)\), and \(a_N=\chi_N/N^2\). The [archived Duminil-Copin–Panis theorem](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex) gives \(q(N)[\chi_{4N}+NH_{4N}]\ge c\) for every sufficiently large critical \(N\). Its stated restriction \(N\le L(\beta)\) imposes no critical upper cutoff, because the sharp-length definition explicitly gives \(L(\beta_c)=\infty\). MMS shell counting gives \(\chi_{4N}\le CNH_{4N}\), hence
\[
q(N)NH_{4N}\ge c'>0.
\tag{2}
\]

The [archived Aizenman–Duminil-Copin theorem](../../critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex), Theorem 5.6, explicitly applies to \(d>2\), \(\beta\le\beta_c\), and all pairs of radii. It gives \(a_L\le C a_K\) for \(L\ge K\). Thus either \(a_N\to0\), or \(\liminf a_N>0\). In the latter case a fixed sufficiently wide annulus has susceptibility mass of order \(N^2\), and MMS gives \(q(N)\ge c/N\), proving (1).

The axial positive spectrum deserves a scope clarification. The printed Proposition 5.3 is stated below criticality. For the axial test its measure, transported to \([0,1]\), has total mass \(q(0)=1\). The critical free correlations are the limits as \(\beta\uparrow\beta_c\): GKS lets the two increasing suprema over \(\beta<\beta_c\) and finite free boxes commute, and finite-box correlations are continuous in \(\beta\). Compactness of probability measures on \([0,1]\) therefore passes their moments to the critical state. Equivalently, the finite-free-transverse positive transfer construction gives the same representation. Neither route assumes critical off-axis scalar spectral positivity or identifies matrix-entry positivity with positive spectrum.

After separating a possible atom at transfer eigenvalue zero, write \(q(n)=\int e^{-ns}\,d\mu(s)\) for \(n\ge1\), with \(\mu\) of mass at most one, and \(M(s)=\mu([0,s])\). The zero-separation term of \(H_{4N}\) remains exactly two. If \(a_N\to0\), MMS gives \(Nq(N)\to0\), hence \(M(s)=o(s)\) from \(M(s)\le eQ(1/s)\), where \(Q\) is the positive-separation Laplace transform. The peer's spectral cutoff is
\[
H_{4N}\le2+CN^2e^Lq(N)
+C\int_{[L/N,\infty)}s^{-2}\,d\mu(s).
\tag{3}
\]
The last integral is \(o(N/L)\) whenever \(L/N\to0\): positive layer cake bounds it by \(2\int_{L/N}^\infty M(s)s^{-3}\,ds\). This formulation includes endpoint atoms without a spectral-density assumption.

Failure of (1) would supply a sequence with \(N^2q(N)\le K\log N\). Taking \(L=\tfrac12\log N\) in (3) gives \(H_{4N}=o(N/\log N)\): its low-frequency term is only \(O(\sqrt N\log N)\), and its high-frequency term has the stated little-o bound. Then \(q(N)NH_{4N}=o(1)\), contradicting (2). This confirms the strict all-scale conclusion and the input's exact state. The research lead independently read the full peer proof and reopened both primary theorem statements, reaching the same pass verdict.

## Consequence for the actual component law

For the same \(C_0,m_R\) used in the authoritative escape note, MMS gives
\[
m_R\ge q(\lceil6C_0R\rceil),\qquad
\lambda_R:=\frac{R^2m_R}{\log R}\longrightarrow\infty.
\tag{4}
\]
There is no issue from taking the minimum over a ball rather than an annulus: every point in that ball has \(\ell^1\)-distance at most \(\lceil6C_0R\rceil\), and \(q\) is decreasing.

Put \(A_R=R^4/(\log R)^2\). Direct substitution into the already proved, normalized critical estimate gives
\[
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\{1,24K_{\rm IR}\lambda_R^{-2}A_R/L\}
\quad(L\ge2C_0R+1).
\tag{5}
\]
The vanishing factor depends only on \(R\), so the assertion is uniform in the displayed range of \(L\). The previously proved fractional-radius bound gives
\[
\mathbb E_{\nu_{R,\mathrm{crit}}}(\mathcal R/A_R)^p
\le C_p\bigl(C_0(\log R)^2/R^3+\lambda_R^{-2}\bigr)^p
\longrightarrow0
\quad(0<p<1).
\tag{6}
\]
All outer free-box limits are still taken at fixed \(R\). The explicit cutoff \(A_R\) also replaces the old polynomial cutoff in the compact slab experiment, with error \(24K_{\rm IR}/\lambda_R^2\to0\). It remains much larger than a fixed macroscopic source window.

## Why the direct clearing improvement stops

An attempted improvement retained the negative term in the exact source-component union formula. Set
\[
U=C_{12}H_{34}+C_{34}H_{12},\qquad
J=\mathbb E^{00}[\Delta C_{12}\Delta C_{34}].
\]
GKS gives \(0\le\Delta C_{ij}\le C_{ij}\), so
\[
0\le J\le\min\{C_{12}H_{34},C_{34}H_{12}\}\le U/2.
\tag{7}
\]
Consequently the exact union-hitting numerator \(U-J\) lies between \(U/2\) and \(U\). Keeping this subtraction alone can improve the existing union certificate by at most a factor two. A new power or source-scale estimate must use information beyond this scalar subtraction.

The other concrete attempted shortcut was a square-root reflection inequality
\[
H_4(B)^2\le C\,Q_{\rm left}\,Q_{\rm split},
\tag{8}
\]
where \(H_4(B)=Q_{\rm left}\nu(K\cap B\ne\varnothing)\), \(Q_{\rm left}=Q(a,b,c,d)\), and \(Q_{\rm split}=Q(a,b,\theta c,\theta d)\). If valid on general reflected graphs, it would have improved the screen before dividing by the original deficit. It is false in that generality.

For an exact calibration, take a four-arm tree with hub \(h\), arms of length \(r\), and marked endpoints \(a,b,c,d\). Attach a length-\(L\) stem at \(a\) to a reflection-fixed vertex \(v\), then add the reflected copy of the entire left tree. Every edge has the same fixed coupling \(K>0\). Put \(s=\tanh K\), \(t=s^r\), and \(k=s^{2L}\). On a tree, current parities are fixed by their sources, and distinct edge counts are independent subject to these fixed parities. For sources \(ab\) and \(cd\), all four arms belong to the union automatically, whereas every stem edge has even parity in both currents. Such an edge is occupied in their union with probability
\[
1-\cosh(K)^{-2}=s^2.
\]
Hence the exact values are
\[
Q_{\rm left}=2t^4,\qquad
\nu(K\cap\{v\}\ne\varnothing)=k,\qquad
H_4(\{v\})=2t^4k.
\tag{9}
\]
For the split marks, the two local source paths have correlation \(t^2\) each. Their path clusters join across a bridge of length \(r+2L\), consisting of the full stem from \(a\) to \(\theta a\) and the right \(\theta a\)-to-\(\theta h\) arm. Its two-current even occupation probability is \(t^2k^2\). Therefore
\[
Q_{\rm split}=2t^6k^2,\qquad
\frac{H_4(\{v\})^2}{Q_{\rm left}Q_{\rm split}}
=t^{-2}\longrightarrow\infty
\quad(r\to\infty).
\tag{10}
\]
Thus no fixed constant in (8) follows merely from the finite-current and reflection hypotheses. Escape through a vacuum stem attached at a marked source remains after conditioning on all four sources joining. This example addresses the attempted route; it is not a counterexample in the full critical cubic lattice.

## Remaining occupation interface

For \(q_i(z)=-\kappa(\sigma_z,(M_j)_{j\ne i})\), exact source transport still gives
\[
\frac{D_R}{\sum_xw_{i,R}(x)/G(x,z)}
\le q_i(z)\le\frac{D_R}{F_{i,R}(z)}.
\tag{11}
\]
The first inequality follows by summing \(q_i(x)\le q_i(z)/G(x,z)\); the second follows by summing the reverse transport bound. The new nonradial convolution comparison has zero right side when \(w_{i,R}(z)=0\). It therefore supplies no additional direct comparison at a source-excluding hub. The factor-four occupation characterization remains exact, but these scalar substitutions do not control the shifted-source profile relative to the original deficit at the desired scale.

The separate [exterior-envelope audit](exterior-occupation-envelope-review.md) makes this scalar limitation concrete: one scale-independent positive covariance kernel and two scale-independent four-source envelopes satisfy the stated transport, repeated-label, switching, diffusion, and scalar occupation bounds, yet give collar occupation of orders \(R\) and \(R^3\). They are not jointly realized Ising moments or current laws. A different mechanism, the [thermal-shell contact theorem](fourth-monotone-contact.md), now gives an actual critical compact occupation lower tail through subcritical comparison and exact component reweighting. Its mass-dependent scale has not been shown to improve the deterministic linear bound.

## Verification

The logarithmic input received the complete peer review linked above, independent reconstruction here, and a separate research-lead check. The [fresh written audit](critical-component-tightness-review.md) passed (1)–(6) and the complete canonical escape consequences. The clearing subtraction and mirrored-tree calculation were independently reconstructed here from their stated finite identities; the fresh auditor originated those attempted-route calculations and explicitly excludes them from its independent verdict. No numerical experiment, source retuning, navigation edit, or commit was used.
