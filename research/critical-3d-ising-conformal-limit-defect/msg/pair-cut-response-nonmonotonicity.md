# A separating cut can increase the pair response under cooling

Research date: 2026-10-08. A single induced cubic graph with all initial couplings equal to \(\beta_c(\mathbb Z^3)\) disproves the proposed tangent-cooling monotonicity \(\delta(u)\le\delta(0)\). The cooled edges form a complete source-separating cut and touch none of the four fixed source marks. Exact star summation shows \(\delta'(u)>0\) throughout the interval in which those couplings decrease from \(\beta_c\) to \(\beta_c/2\).

This is a finite-graph test of a structure-only transport shortcut. It is not a counterexample for the particular infinite-volume critical state and its prescribed macroscopic collar, and it supplies no new lower bound for that original endpoint problem.

## Cubic graph and fixed source

Let \(C=\{0,1\}^3\), with its twelve nearest-neighbor cube edges, and write

\[
o=(0,0,0),\qquad z=(1,1,1),\qquad
v_1=(1,0,0),\quad v_2=(0,1,0),\quad v_3=(0,0,1).
\tag{1}
\]

Add four source leaves

\[
x_1=(-1,0,0),\qquad x_2=(2,1,1),\qquad
x_3=(0,2,0),\qquad x_4=(0,0,2).
\tag{2}
\]

Take the induced nearest-neighbor graph on \(C\cup\{x_1,x_2,x_3,x_4\}\), with free boundary and zero field. The added edges are exactly \(x_1o\), \(x_2z\), \(x_3v_2\), and \(x_4v_3\). All four source sites are leaves, and every present edge initially has coupling \(\beta_c\). This is a finite positive subgraph of the cubic lattice, not a fully coupled infinite critical background.

The four marks can be realized by four fixed nonnegative smooth profiles supported in disjoint balls of radius less than \(1/4\) about the points (2), each taking value one at its center. At lattice scale one and common normalization one, the four independently smeared observables are exactly \(\sigma_{x_i}\). The profiles and their weights remain fixed during cooling. The two additional leaves \(x_3,x_4\) retain the four-source setting but do not affect \(G_{12}=\langle\sigma_{x_1}\sigma_{x_2}\rangle\): summing a zero-field leaf contributes a spin-independent factor.

Cool only

\[
W=\{ov_1,ov_2,ov_3\}.
\tag{3}
\]

This set touches none of the four source marks. It is the complete edge boundary of \(\{x_1,o\}\) in the graph, so deleting it separates \(x_1\) from each other source. In particular, source exclusion and complete separation are both satisfied. No claim identifies this three-edge cut with the original growing collar \(W_R\).

## Exterior constant

Remove \(o\) from the cube and let \(\langle\cdot\rangle_\circ\) denote the zero-field free Ising law on the resulting seven-vertex graph, with all nine remaining cube couplings fixed at \(\beta_c\). The source leaves have already been summed out. Coordinate permutations preserve this punctured cube, permute \(v_1,v_2,v_3\), and fix \(z\). Define

\[
\rho=\langle\sigma_{v_1}\sigma_{v_2}\rangle_\circ,
\qquad
g=\langle\sigma_{v_1}\sigma_z\rangle_\circ,
\qquad
H=\langle\sigma_{v_1}\sigma_{v_2}\sigma_{v_3}\sigma_z\rangle_\circ,
\qquad
\kappa=\frac{H}{3g}.
\tag{4}
\]

Every correlation between two distinct \(v_i\) is \(\rho\), and every correlation between \(v_i\) and \(z\) is \(g\). Connectivity and positive couplings give \(\rho,g>0\). GKS and the accepted zero-field four-spin pairing inequality give

\[
\rho g\le H\le3\rho g,
\qquad
0<\rho/3\le\kappa\le\rho\le1.
\tag{5}
\]

For the upper inequality, the three pairings each contribute \(\rho g\). The pairing inequality and its repeated-label convention are retained in [the Gaussian spin-moment input](../work/line-moment-bound.md#gaussian-bound-for-each-color); only the four distinct vertices in (4) are used here. No explicit numerical evaluation of the exterior correlations is needed.

## Exact star summation

Put \(t_c=\tanh\beta_c\). Let all three edges in \(W\) have coupling \(J>0\), with \(t=\tanh J\), and leave every other graph edge at \(\beta_c\). Relative to the punctured-cube law and an independent uniform spin at \(o\), the nonconstant star factor is

\[
\prod_{i=1}^3(1+t\sigma_o\sigma_{v_i}).
\tag{6}
\]

Its mean is \(1+3\rho t^2\). Multiplying by \(\sigma_o\sigma_z\) before averaging leaves the odd powers of \(t\), with numerator \(3gt+Ht^3\). The common \(\cosh^3J\) factor cancels in the normalized correlation. The two fixed source-leaf edges each contribute one factor \(t_c\). Therefore the full finite-graph two-point function is exactly

\[
\boxed{
G_{12}(J):=\langle\sigma_{x_1}\sigma_{x_2}\rangle_J
=t_c^2\frac{3gt+Ht^3}{1+3\rho t^2}
=3g t_c^2\,t\frac{1+\kappa t^2}{1+3\rho t^2}.}
\tag{7}
\]

All dependence on the cooled couplings is displayed in (7). The exterior constants \(\rho,g,H,\kappa\) are fixed throughout the change. In particular the denominator is retained exactly.

## Tangent response

Use the same tangent-cooling coordinate as in the original problem:

\[
t(u)=t_c e^{-u},\qquad
J(u)=\operatorname{arctanh}(t_c e^{-u}),\qquad
0\le u\le u_*:=\log\frac{\tanh\beta_c}{\tanh(\beta_c/2)}.
\tag{8}
\]

Thus the graph is uniformly critical at \(u=0\), the three selected couplings lie in \([\beta_c/2,\beta_c]\), and all other couplings remain fixed. The complete logarithmic pair response for this cut is

\[
\begin{aligned}
\delta_{12}(u;W)
&=-\frac{d}{du}\log G_{12}(J(u))
=\frac{t(u)}{1-t(u)^2}
\sum_{e\in W}\partial_{J_e}\log G_{12}(J(u))\\
&=1+\frac{2\kappa t(u)^2}{1+\kappa t(u)^2}
-\frac{6\rho t(u)^2}{1+3\rho t(u)^2}.
\end{aligned}
\tag{9}
\]

This derivative changes all three selected couplings together; the fixed source-leaf factors in (7) contribute no derivative.

Set \(x=\kappa t(u)^2\) and \(y=3\rho t(u)^2\). Since \(x'=-2x\) and \(y'=-2y\), differentiation gives

\[
\boxed{
\delta_{12}'(u;W)
=4\left[\frac{y}{(1+y)^2}-\frac{x}{(1+x)^2}\right]>0,
\qquad 0\le u\le u_*.}
\tag{10}
\]

For the strict sign, (5) gives \(0<x\le\rho t^2<y\). The already used cubic-to-square-lattice critical comparison gives \(t_c\le\sqrt2-1<1/2\); its accepted use is recorded in [the earlier critical coupling calibration](critical-shell-response.md#curvature-calibration). Hence \(y\le3t_c^2<3/4<1\). The function \(r\mapsto r/(1+r)^2\) has derivative \((1-r)/(1+r)^3>0\) on \((0,1)\), proving (10) without a numerical scan. The same formula also gives \(0<\delta_{12}(u;W)<1\): its lower bound is at least \((1-y)/(1+y)>0\), and \(y>x\) gives the upper bound.

Consequently, for every \(u\in(0,u_*]\),

\[
\boxed{
\delta_{12}(u;W)>\delta_{12}(0;W),\qquad
\log\frac{G_{12}(J(0))}{G_{12}(J(u))}
>u\,\delta_{12}(0;W).}
\tag{11}
\]

Equivalently, \(u\mapsto\log G_{12}(J(u))\) is strictly concave on this interval, rather than satisfying the convexity that would force the tangent response to decrease. The naive transport of a mean logarithmic loss to the initial derivative with coefficient one fails on this graph.

## Three-leg response

The same graph gives the corresponding failure for the three ordinary legs from \(x_1\). Multiplying the star factor (6) by \(\sigma_o\sigma_{v_2}\) gives the linear coefficient \(1+2\rho\) and cubic coefficient \(\rho\); coordinate symmetry gives the same expression with \(v_3\). Including the two fixed source-leaf factors yields

\[
\begin{aligned}
G_{13}(J)=G_{14}(J)
&=t_c^2\,t\frac{1+2\rho+\rho t^2}{1+3\rho t^2}\\
&=t_c^2(1+2\rho)\,t
\frac{1+\kappa_{\mathrm{leaf}}t^2}{1+3\rho t^2},
\qquad
\kappa_{\mathrm{leaf}}=\frac{\rho}{1+2\rho}\in(0,\rho).
\end{aligned}
\tag{12}
\]

For each of these two legs, the response formulas (9)--(10) hold with \(\kappa\) replaced by \(\kappa_{\mathrm{leaf}}\). Their derivatives are therefore strictly positive on the same entire interval, since again \(0<x<y<1\). Consequently, setting \(P(u)=\prod_{j=2}^4G_{1j}(J(u))\),

\[
\boxed{
\delta_{\mathrm{star}}(u;W):=-\frac{d}{du}\log P(u)
=\sum_{j=2}^4\delta_{1j}(u;W),
\qquad
\delta_{\mathrm{star}}'(u;W)>0,
\qquad
\log\frac{P(0)}{P(u)}>u\,\delta_{\mathrm{star}}(0;W)
\quad(0<u\le u_*).}
\tag{13}
\]

Thus the coefficient-one endpoint transport fails for the three-leg sum itself on this single graph. This remains a finite calibration of that structural shortcut, with the same scope restriction as the pair example.

## Scope and review

The failure is present with uniform critical initial couplings, cubic embedding, fixed physical source leaves, and a complete source-excluding cooled cut. Those structural conditions alone therefore do not imply \(\delta'(u)\le0\) or \(\delta(u)\le\delta(0)\). The statement does not exclude a quantitatively controlled increase, nor a theorem using additional structure of the actual infinite critical state and its fixed thick collar.

No cooling path or source profile in the original research problem is replaced by this calibration. No conclusion is drawn about the size of its critical ordinary-leg response. This note treats one graph by exact symbolic summation and inequalities, without a finite catalog, numerical scan, isolated Gram sector, or new endpoint criterion.

The compact-contact lane derived the graph and normalized star formula. The bulk-bridge lead requested the completed single-example proof and its source-exclusion and scope qualifications, and derived the extension to the three-leg sum in (12)--(13); the compact-contact lane checked and incorporated that extension. The complete saved manuscript, including all 13 tagged equations and the three-leg extension, passed the [fresh nonparticipating review](pair-cut-response-nonmonotonicity-review.md). The research lead and the bulk-bridge lead also read the complete source and written review. The complete proof is retained in the [canonical finite-cube component](../work/pair-current-bridge-response.md#finite-cubic-transport-counterexample), with equation namespace CU. The [transfer audit](pair-current-bridge-integration-review.md) records full correspondence and the single endpoint pointer; its reviewer authored the other, current component, and had independently reviewed this cube proof. Only this review-status footer changed after the proof-review freeze. No shared navigation or commit is changed.
