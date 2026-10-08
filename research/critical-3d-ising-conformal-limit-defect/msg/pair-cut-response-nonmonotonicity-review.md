# Review of the separating-cut pair response

Research date: 2026-10-08. **PASS.** This is a complete nonauthor review of the saved manuscript [A separating cut can increase the pair response under cooling](pair-cut-response-nonmonotonicity.md), including equations (1)--(13), the three-leg extension, and all scope and provenance paragraphs.

The reviewed source has SHA-256 `b4a51e3a4da3283c39e6d1f29f9bd005d9bb2548eed90f8bdb6cfb5ad6e59ffd`. The reviewer did not propose this graph, derive its star formula, extend it to three legs, or inspect a developing version before the source was frozen and assigned for this review. The reviewer works on the distinct current support-bridge identity; that separate authorship is not a development contribution to this counterexample. No source edit or mathematical correction is required.

## Graph and fixed source check

The induced graph in (1)--(3) has exactly the claimed edges. Among the eight cube vertices, the added site \((-1,0,0)\) is adjacent only to \(o\); \((2,1,1)\) only to \(z\); \((0,2,0)\) only to \(v_2\); and \((0,0,2)\) only to \(v_3\). There are no edges between these four added sites. All four marked sites are therefore leaves. The graph is a finite simple induced subgraph of the cubic lattice, with degree at most four in this example.

The three cooled edges are exactly the edge boundary of \(\{x_1,o\}\). Their endpoints are cube vertices and touch none of the four source leaves. Deleting the cut separates source 1 from all three other marks. This checks source exclusion and complete separation on the stated graph, without identifying it with the original macroscopic collar.

A smooth nonnegative profile supported in a ball of radius less than \(1/4\) about one of the four integer source sites has only that site in its lattice support at scale one. Taking its value there to be one realizes the claimed four independent single-spin observables. The same profiles and all four source-leaf couplings stay fixed along the displayed cooling path.

## Exterior normalization and star calculation

Deleting \(o\) from the cube removes precisely three cube edges, leaving seven vertices and nine edges. Each zero-field pendant leaf sums to a factor independent of its parent spin. Consequently the exterior cube measure used in (4) is unchanged by integrating the source leaves, even though their attachments do not have the full coordinate-permutation symmetry. The remaining punctured cube does have that symmetry. It permutes the three \(v_i\) and fixes \(z\), giving the two common correlations \(\rho\) and \(g\).

The four vertices \(v_1,v_2,v_3,z\) are distinct. GKS gives \(H\ge\rho g\); the zero-field four-spin pairing bound gives \(H\le3\rho g\), because each pairing is \(\rho g\). Positive connectivity gives \(g,\rho>0\). Thus every division in (4)--(5) is justified, and \(0<\rho/3\le\kappa\le\rho\).

For (6)--(7), averaging the independent uniform spin at \(o\) in the star factor retains the constant and quadratic terms, giving denominator \(1+3\rho t^2\). In the numerator with \(\sigma_o\sigma_z\), only the linear and cubic terms remain: their expectations are \(3gt\) and \(Ht^3\). The same \(\cosh^3J\) partition factor appears in numerator and denominator and cancels. Each of the two marked source leaves contributes one fixed factor \(t_c\). This independently reconstructs the entire normalized formula (7), including the denominator and the factor \(t_c^2\). None of \(\rho,g,H,\kappa\) is recomputed as \(J\) varies.

## Tangent derivative and strict sign

Equation (8) changes all three selected couplings together, leaving every other coupling fixed. Since \(t'=-t\), the logarithmic derivative of
\(t(1+\kappa t^2)/(1+3\rho t^2)\) is exactly (9). The coefficient \(t/(1-t^2)\) converting the sum of physical edge derivatives to the tangent derivative is correct. The fixed source-leaf factors have zero derivative.

With \(x=\kappa t^2\), \(y=3\rho t^2\), one has \(x'=-2x\), \(y'=-2y\). Differentiating (9) therefore gives precisely

\[
\delta_{12}'=4\left[\frac{y}{(1+y)^2}-\frac{x}{(1+x)^2}\right].
\]

The retained bounds give \(0<x<y<1\): \(\kappa\le\rho\) gives the strict separation by the factor three, while \(t\le t_c\le\sqrt2-1<1/2\) gives \(y\le3t_c^2<3/4\). The derivative of \(r/(1+r)^2\) is \((1-r)/(1+r)^3>0\) on this interval. Thus (10) is strictly positive throughout the complete stated cooling interval, including at its initial endpoint.

The additional bounds \(0<\delta_{12}<1\) are also valid. The lower bound follows from \(\delta_{12}\ge1-2y/(1+y)=(1-y)/(1+y)>0\); the upper bound follows from \(x/(1+x)<y/(1+y)\). Integration of the strict derivative inequality gives both claims in (11), with the displayed orientation of the logarithmic loss. Equivalently, \((\log G_{12})''=-\delta_{12}'<0\), so the stated failure of the proposed convexity has the correct sign.

This review uses the manuscript's retained critical-coupling comparison and four-spin pairing input. It does not claim a fresh primary-source audit of those established dependencies, and no numerical value of an exterior correlation or of \(\beta_c\) was used.

## Three-leg extension

For (12), multiplication of the star factor by \(\sigma_o\sigma_{v_2}\) gives linear coefficient \(1+2\rho\). Its cubic coefficient is
\(\langle\sigma_{v_1}\sigma_{v_2}\sigma_{v_3}\sigma_{v_2}\rangle_\circ=\rho\). The denominator is unchanged, and the two marked leaf edges again supply \(t_c^2\). Coordinate symmetry gives the same expression for \(v_3\).

Hence \(\kappa_{\rm leaf}=\rho/(1+2\rho)\) lies strictly between zero and \(\rho\). Substitution in the already checked derivative formula proves strict increase for both \(\delta_{13}\) and \(\delta_{14}\) on the same path. The logarithmic derivative of their product with \(G_{12}\) is the sum of the three derivatives. This verifies every assertion in (13), including strict increase of the three-leg response and the strict integrated inequality. The same graph, source marks, couplings outside the cut, and cut are retained throughout.

## Scope and result

The manuscript disproves the coefficient-one shortcut that the tangent response of a source pair, or of these three ordinary legs, must decrease under cooling merely because the graph is cubic, its initial physical couplings equal \(\beta_c(\mathbb Z^3)\), and the cooled set is a complete source-excluding cut. All of those structural properties are present in the displayed finite example.

It does not disprove an estimate using the actual infinite critical state, the original thick collar, or a quantitatively controlled increase. It supplies no polynomial lower or upper bound for the original critical-endpoint leg sum. The scale-one profile realization illustrates the four-source finite test; it does not substitute new profiles into the original exploration. These limitations are stated clearly in the source and are preserved by this review.

The review was an analytic reconstruction of the complete saved proof. No finite-graph catalog, numerical scan, old verifier, canonical edit, navigation edit, or commit was used. Only this new review file was written.

## Canonical transfer metadata

The complete original review above is unchanged. Its source hash identifies the proof-review freeze; the source subsequently changed only its review-status footer and canonical backlink. The final source SHA-256 is `603382d02f452e3287393b4d6dafb92521e840a10e32acb3ac4c3a9f5ac3c754`.

The complete cube proof is retained in [Ordinary-leg current bridge count and cooling transport](../work/pair-current-bridge-response.md), with equation namespace CU, destination-relative links, and updated review provenance. The canonical SHA-256 is `410e3aad2d0c13bf56f33a86a0dfb67cf8c56dfe7a436b802c8bcafbc82ecd8d`. The [separate transfer audit](pair-current-bridge-integration-review.md) checks full source correspondence and the exact single endpoint pointer. Its reviewer authored the current component and independently reviewed the cube component; this transfer audit is not a new nonparticipating proof review.
