# Review of rational-line pressure and word response

Research date: 2026-10-08. Independent reviewer: `graphical_estimate/ginibre_product`. The reviewer read the complete written [mixed ribbon response note](ribbon-mixed-response.md), including equations (1)–(23), and independently checked its pressure and word interface through equation (20). The adjacent-response and Hessian statements in its equations (21)–(23) are assigned separate reviews and are not certified here. This review uses the already established signed energy product theorem, canonical uniqueness and local stability, the even boundary modulus, and the periodic packet estimate; those underlying theorems were not re-proved here. No commits were made by this reviewer.

## Verdict

Both proposed conclusions pass the audit.

* A finite translation of a segment of an arbitrary rational periodic twist line has zero extensive pressure and logarithmic endpoint cost. The safe conclusion is an absolute bound on its logarithm; a generic-direction inequality saying that the ratio is at most one is not supplied by this proof.
* Replacing the microscopic longitudinal word \(P\) by \(P'\) with the same displacement changes a wide ribbon tension by twice an isolated-line pressure, up to a vanishing boundary-modulus error and an inverse-width interaction error.

All interpolation paths remain in \(|\kappa_e|\le\beta_c\). No tilted reflection, infinite partition-function quotient, or differentiation of an infinite product is required.

## Geometry and local finiteness

Fix nearest-neighbor words \(P,Q\) with linearly independent displacements \(v,w\). Let \(B\) be a finite dual two-chain satisfying

\[
\partial B=P\oplus(Q+v)\oplus(P+w)\oplus Q.
\tag{1}
\]

Write \(T_v,T_w\) for translations and work throughout with chains over \(\mathbb F_2\). The bilateral band and the two half-sheets are

\[
\Sigma_M=\bigoplus_{i\in\mathbb Z}\bigoplus_{j=0}^{M-1}(B+iv+jw),
\]

\[
\Sigma_+=\bigoplus_{i\in\mathbb Z}\bigoplus_{j\ge0}(B+iv+jw),
\qquad
\Sigma_-=\bigoplus_{i\in\mathbb Z}\bigoplus_{j\le-1}(B+iv+jw).
\tag{2}
\]

These sums are locally finite. Indeed, linear independence gives a constant \(c>0\) such that

\[
\|sv+tw\|_\infty\ge c(|s|+|t|)
\quad(s,t\in\mathbb R),
\tag{3}
\]

and \(B\) is finite. Every local coupling and every local chain boundary is therefore a finite calculation. Let \(\kappa_M,\kappa_+,\kappa_-\) denote the corresponding signed coupling fields, all with magnitude \(\beta=\beta_c\).

The two half-sheets have the same flux:

\[
\partial\Sigma_+=\partial\Sigma_-
=\bigoplus_{i\in\mathbb Z}(P+iv).
\tag{4}
\]

This is a literal embedded periodic line when \(P\) has that geometry; arbitrary words may also retain microscopic cycles or crossings. The chain identities and pressure conclusions do not require embeddedness.

## General source-pressure integral

Let \(\kappa\) be a \(v\)-periodic critically dominated coupling field. Let \(D\) contain at most one dual plaquette from each \(v\)-translation orbit, and identify it with the crossed primal-bond packet. Put

\[
\delta_e=-2\kappa_e,\qquad
H_0=\sum_{e\in D}\delta_e\sigma_e,
\qquad H_i=H_0\circ T_{iv}.
\]

Because the packets have disjoint edge sets, both the finite source and its full periodic softening are admissible:

\[
\kappa_{N,t}=\kappa+t\sum_{i=0}^{N-1}\delta_{D+iv},
\qquad
\kappa_{\infty,t}=\kappa+t\sum_{i\in\mathbb Z}\delta_{D+iv},
\qquad 0\le t\le1.
\tag{5}
\]

For the bounded finite insertion, ordinary differentiation gives

\[
\frac1N\log\mu_\kappa e^{\sum_{i=0}^{N-1}H_i}
=\int_0^1\frac1N\sum_{i=0}^{N-1}
\mu_{\kappa_{N,t}}(H_i)\,dt.
\tag{6}
\]

For fixed \(t\), translate an observation period \(i\) to the origin. If its distances from both segment ends tend to infinity, the translated coupling fields converge locally to \(\kappa_{\infty,t}\). Canonical local stability implies convergence of the translated local expectation to \(\mu_{\kappa_{\infty,t}}(H_0)\). This convergence is uniform over sufficiently deep interior periods: otherwise a violating sequence of centers, both end distances tending to infinity, would contradict that same local-stability statement.

The fraction of periods within a fixed distance of an endpoint tends to zero. Their expectations are bounded by \(2\beta|D|\). A Cesàro argument, followed by bounded convergence in \(t\), therefore proves

\[
\boxed{\quad
p_D(\kappa)=\int_0^1
\mu_{\kappa_{\infty,t}}(H_0)\,dt.
\quad}
\tag{7}
\]

Only an integral identity is needed below. The same proof with upper integration endpoint \(s\) gives the corresponding partial-source identity. Local-state continuity in \(s\) also yields its first derivative, but no higher derivative or transfer representation is used here.

The argument remains valid when the unperturbed background itself is a finite ribbon of longitudinal length \(N\), provided every observation center whose two end distances diverge has the stated periodic local limit. This is exactly the situation for \(\Sigma_{N,M}\) at each fixed \(M\). Any finite translation-orbit endpoint correction has bounded logarithmic cost and disappears after division by \(N\).

## Identification of the width force

Normalize one bottom ribbon row by

\[
B=D\oplus C\oplus(C+v).
\tag{8}
\]

Then

\[
\bigoplus_{i=0}^{N-1}(B+iv)
=D_N\oplus C\oplus(C+Nv),
\qquad
D_N=\bigoplus_{i=0}^{N-1}(D+iv).
\tag{9}
\]

The endpoint correction has at most \(2|C|\) plaquettes. In any signed background, changing these additional bonds alters a logarithmic partition ratio by at most \(4\beta|C|\), by pointwise finite-energy comparison. This assertion does not require a positive disorder ratio or disorder subadditivity in that background.

Let \(p_M\) be the pressure for adding the bottom row, at transverse index \(-1\), to \(\kappa_M\), computed through its normalized packet \(D-w\). In the finite \(N\)-by-\(M\) ribbon, the same row addition produces the \(N\)-by-\((M+1)\) ribbon, up to translation by \(-w\). Its logarithmic ratio is exactly

\[
F_{N,M}-F_{N,M+1}.
\tag{10}
\]

Apply (6) to these finite changes. At fixed \(M,t\), their translated interior limits are the same fully softened bilateral-band states that occur in (7). The finite normalization correction in (9) vanishes per period. Consequently

\[
\boxed{p_M=\tau_M-\tau_{M+1}.}
\tag{11}
\]

If the actual packet signs near a finite ribbon endpoint differ from their periodic limits, use their actual full-flip increments there. These remain admissible, involve only an end region of bounded length at fixed \(M\), and make no contribution to the limiting average. One must not force the limiting increment onto an endpoint bond of the opposite sign.

## Zero pressure for a generic isolated-line translation

The local fields \(\kappa_M\) converge to \(\kappa_+\) as \(M\to\infty\). The row packet is fixed. Its absolute increments all have magnitude \(2\beta\), so the periodic packet bound supplies the same kernel \(Q_N\) for every \(M\):

\[
\left|p_M-\frac{\Phi_{M,N}}N\right|\le\frac{Q_N}N,
\qquad Q_N=O(\log(N+1)).
\tag{12}
\]

For fixed \(N\), canonical local stability gives \(\Phi_{M,N}\to\Phi_{+,N}\); the coupling signs on the finite packet stabilize. Sending \(M\to\infty\), then \(N\to\infty\), proves \(p_M\to p_+\). The established \(\tau_M/M\to0\), together with (11) and \(\tau_0=0\), gives

\[
0=\lim_{M\to\infty}\frac{\tau_M}{M}
=-\lim_{M\to\infty}\frac1M\sum_{m=0}^{M-1}p_m
=-p_+.
\tag{13}
\]

Adding the entire bottom row changes \(\Sigma_+\) into \(\Sigma_+-w\). Thus \(p_+=0\) is the actual pressure of translating the periodic line by \(-w\). The finite row has the exact endpoint connectors obtained by taking its chain boundary. Its ratio \(H_N\) satisfies

\[
\boxed{|\log H_N|\le Q_N+4\beta|C|=O(\log(N+1)).}
\tag{14}
\]

This gives polynomial upper and lower bounds. It does not establish \(H_N\le1\), convergence of \(H_N\), a spectral representation in the generic direction, or a continuum displacement normalization.

## Word change and the two isolated contributions

Let \(P'\) have the same displacement \(v\) as \(P\). Choose a finite two-chain \(C\) with

\[
\partial C=P\oplus P',
\qquad C=D\oplus E\oplus(E+v),
\tag{15}
\]

where \(D\) has disjoint translates. Use

\[
B'=B\oplus C\oplus(C+w).
\]

Its boundary is the cell commutator for \(P',Q\). Telescoping gives the exact finite-sheet relation

\[
\Sigma'_{N,M}
=\Sigma_{N,M}\oplus C_N\oplus(C_N+Mw).
\tag{16}
\]

Replacing both \(C_N\) rows by their \(D_N\) normal forms introduces a logarithmic error bounded by \(8\beta|E|\), independently of \(N,M\). For sufficiently large \(M\), the two translated \(D\)-rows are disjoint as edge sets.

Let \(a_M,b_M\) be their separate insertion pressures in the bilateral-band background, with actual full-flip signs. The two-source signed energy comparison bounds the interaction per longitudinal period by

\[
|\varepsilon_M|\le\frac{K_0}{M},
\tag{17}
\]

for a fixed constant \(K_0\). Indeed, (3) bounds every propagator in the crossed product by a constant times \((M+|i-j|)^{-1}\), once the fixed packet diameters are absorbed. Hence the two-row kernel is at most \(K_1(M+|i-j|)^{-2}\), and

\[
\frac1N\sum_{i,j=0}^{N-1}\frac{K_1}{(M+|i-j|)^2}
\le K_1\sum_{r\in\mathbb Z}\frac1{(M+|r|)^2}
\le\frac{K_0}{M}.
\]

Use the source-pressure integral and the translated interior limit as in (10)–(11). Equation (16) then yields

\[
\boxed{\tau'_M-\tau_M=-(a_M+b_M+\varepsilon_M).}
\tag{18}
\]

No concavity or sign for any term in this identity is assumed.

## Gauge identity between the two half-sheet limits

The bottom local limit is \(\kappa_+\). After translating the top row by \(-Mw\), its local limit is \(\kappa_-\). Their sign ratio is the full locally finite sheet

\[
\Sigma_+\oplus\Sigma_-
=\bigoplus_{i,j\in\mathbb Z}(B+iv+jw),
\]

whose boundary vanishes. The resulting primal sign field has trivial plaquette holonomy. Since the full cubic complex is simply connected, there is a global vertex gauge \(g\) with

\[
\kappa_{-,xy}=g_xg_y\kappa_{+,xy}.
\tag{19}
\]

One can construct \(g\) by multiplying this flat sign field along a finite path from a chosen root to each vertex; trivial plaquette holonomy makes the result path-independent.

The same \(g\) works for every softening parameter: multiplying both fields by \(1-2t\) on the same full \(D\)-row preserves (19). Under the corresponding spin change, the source coefficient transforms together with the spin product:

\[
(-2\kappa_{-,xy})\sigma_x\sigma_y
\longmapsto(-2\kappa_{+,xy})\sigma_x\sigma_y.
\tag{20}
\]

Canonical gauge covariance therefore identifies every finite insertion ratio, and hence both isolated pressures. Write their common value as \(a=a(P\to P')\). This equality is a gauge statement, not a reflection of the rational line.

## Quantitative convergence and final bound

There are fixed \(c>0,C_0<\infty\) and radii \(r_M\ge cM-C_0\), for sufficiently large \(M\), such that the finite-band and bottom half-sheet fields agree on all bonds incident to the radius-\(r_M\) neighborhood of the source packet. The same holds for the top translated fields and \(\kappa_-\). This follows from (3) and the finite cell and packet supports.

The full softened source rows agree there too: their packet signs stabilize, and periodicity propagates this stabilization to every translated packet. For each bond in \(D\), the even boundary lemma bounds the expectation difference by \(2m_c(r_M)\), uniformly in \(t\in[0,1]\). Multiplication by its coefficient magnitude \(2\beta\), summation over the packet, and integration in (7) give

\[
|a_M-a|\le4\beta|D|m_c(r_M),
\qquad
|b_M-a|\le4\beta|D|m_c(r_M).
\tag{21}
\]

Combining (17), (18), and (21) proves the proposed statement:

\[
\boxed{\quad
|\tau'_M-\tau_M+2a(P\to P')|
\le8\beta_c|D|m_c(r_M)+\frac{K_0}{M}
\longrightarrow0.
\quad}
\tag{22}
\]

Choose the radius so that the common region includes its nearest-neighbor collar, and absorb this fixed loss in \(C_0\).

The conclusion identifies the large-width change caused by a microscopic word replacement. It does not prove equality of the two tensions, rotational isotropy, boundedness of either tension as \(M\to\infty\), or an absolute one-logarithm upper bound for unrestricted generic loops. No power upper rate for \(m_c\) has been assumed.

## Check of the written constants and intrinsic counterterm

The written main note denotes the word-change filling by \(A\), its orbit-normalized packet by \(D_A\), and its size by \(d\). Its explicit constants pass the check. If

\[
cM\ge2(D_A^{\rm diam}+1),
\]

every cross-packet endpoint distance is at least \(c(M+|r|)/2\). Each propagator is therefore at most \(2K_{\rm IR}/[c(M+|r|)]\). Two crossed products, coefficient magnitude \((2\beta_c)^2\), and \(d^2\) bond pairs give exactly

\[
K_A=\frac{32\beta_c^2K_{\rm IR}^2d^2}{c^2}.
\]

Moreover

\[
\sum_{r\in\mathbb Z}(M+|r|)^{-2}
\le M^{-2}+2/M\le3/M.
\]

Thus the interaction term in its equation (19) is \(3K_A/M\), and the two local comparisons contribute exactly \(8\beta_c d\,m_c(r_M)\).

Its radius

\[
r_M=\left\lfloor\frac{cM-D_*-3}{2}\right\rfloor
\]

is safe for all sufficiently large \(M\). Every omitted-cell endpoint is at least \(cM-D_*\) from every source-packet endpoint. The displayed radius leaves ample room for the one-edge collar needed by the common-interior comparison. Agreement persists during the full periodic source interpolation because the flip signs on one packet, and hence on all its translates, stabilize.

The gauge argument also proves the stated independence from \(w\) and \(Q\): any two locally finite half-sheet representatives with flux \(\mathcal L_P\) differ by a flat primal sign field, and the same finite word replacement transforms covariantly. Different finite fillings of \(P\oplus P'\) differ by a finite closed sheet; their finite deformation ratios are gauge-equivalent before taking a pressure. The orbit normal form affects only bounded endpoint factors.

Consequently the written definition \(s(P,P')=-2a(P,P')\) is intrinsic to the microscopic word change at fixed displacement. The cocycle identity follows by telescoping three finite-width tension differences at the same \(w\), then taking their already established limits. When \(d=0\), the entire repeated source is an endpoint correction, so all these pressures vanish and no separation or radius argument is needed. The single-line finite word-replacement estimate in equation (20) follows directly from its fixed packet error and the \(4\beta_c|E|\) endpoint cost.

The review found no mathematical correction to the written pressure or word theorem. In any detailed expansion of the finite-band proof, source increments at the finitely many affected endpoint packets should be taken from the actual finite-band couplings, as explained after (11) above; their contribution vanishes in the pressure.

Final written-version confirmation: the main note now explicitly includes this actual-endpoint-sign convention in its finite-baseline proof. Equations (1)–(20), including all constants and the safe radius checked above, pass the completed review. No further addition is required for that interface. The separate review allocation for equations (21)–(23) is unchanged.
