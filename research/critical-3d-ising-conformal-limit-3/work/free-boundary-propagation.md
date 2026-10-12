# Free bulk stability under a weak interface

Date: 2026-10-12, from batch baseline `370ae505`. The proved [free surface bound](deletion-weighted-response.md) enlarges the range of physical interface couplings that leave the free bulk magnetic experiment unchanged. For a cube of side \(O(N)\), joining it to its actual free exterior with crossing-edge coupling \(g_N\) has vanishing bulk response whenever

\[
\boxed{g_N\sqrt{N\chi_\partial(CN)}\longrightarrow0.}
\tag{1}
\]

For two reflected free half-spaces joined on a patch of diameter \(O(N)\), the stronger sufficient condition is

\[
\boxed{g_N\chi_\partial(CN)\longrightarrow0.}
\tag{2}
\]

Here \(\chi_\partial(R)=o(R)\) is the actual critical free-half-space surface susceptibility. Both windows permit \(Ng_N\to\infty\). The conclusions include covariance and complex magnetic normalizers, and parameter-independent reconstruction of each endpoint's complete spin magnetic experiment with vanishing total-variation error. No assertion is made that the two unweighted spin laws themselves approach one another in total variation.

The new application is this enlarged free-boundary window. The finite covariance comparison uses the usual four-point inequality; the source-experiment passage uses the inherited ordered FK envelope coupling. The original fixed crossing coupling \(\beta_c\), a Dirichlet bulk covariance upper bound, and a fixed-lift \(o(1)\) boundary potential budget remain outside the result.

## Exact endpoint law

First take two finite disjoint induced domains \(I,E\), with their actual zero-field free Ising laws at \(\beta_c\). Let \(A\subset I\) and \(B\subset E\) contain the endpoints of the crossing edges to be added. The matrix \(W\), indexed by \(A\times B\), has entry one for each such edge and zero otherwise. More generally nonnegative edge weights can be included in \(W\). Write

\[
\mu_0=\mu_I^{\mathrm f}\otimes\mu_E^{\mathrm f},\qquad
\mathcal E=\sum_{a\in A,b\in B}W_{ab}\sigma_a\sigma_b,
\qquad
d\mu_g=\frac{e^{g\mathcal E}}{\mathcal Z(g)}\,d\mu_0,
\qquad
\mathcal Z(g)=E_0e^{g\mathcal E}.
\tag{3}
\]

For the cubic applications \(W_{ab}\in\{0,1\}\) and \(0\le g\le\beta_c\), so every graph along the path is dominated by the original critical graph. No interaction inside either component is altered.

Let

\[
C_I=(G_I^{\mathrm f}(a,a'))_{a,a'\in A},\qquad
C_E=(G_E^{\mathrm f}(b,b'))_{b,b'\in B},\qquad
s_I=\|C_I\|_{\mathrm{op}},\quad s_E=\|C_E\|_{\mathrm{op}}.
\tag{4}
\]

For a nonnegative source \(U=\sum_{x\in I}u_x\sigma_x\), put

\[
v=E_0U^2,\qquad f_a=E_0[U\sigma_a],\qquad
Q=W C_E W^{\mathsf T},\qquad
r^2=g^2\|C_I^{1/2}Q C_I^{1/2}\|_{\mathrm{op}},
\qquad
q=g^2\|W\|_{\mathrm{op}}^2s_Is_E.
\tag{5}
\]

Thus \(r^2\le q\). If \(r<1\), the actual covariance response satisfies

\[
\boxed{
\begin{aligned}
0\le E_gU^2-v
&\le g^2 f^{\mathsf T}Q^{1/2}
(I-g^2Q^{1/2}C_IQ^{1/2})^{-1}Q^{1/2}f\\
&\le\frac{v r^2}{1-r^2}.
\end{aligned}}
\tag{6}
\]

In particular, when \(q<1\),

\[
\boxed{
0\le E_gU^2-v
\le\frac{g^2\|W\|_{\mathrm{op}}^2s_E\|f\|_2^2}{1-q}
\le\frac{vq}{1-q}.
}
\tag{7}
\]

These are bounds for the unchanged source coefficients, without variance renormalization.

## Coefficientwise covariance comparison

On a finite record containing all changed edge endpoints and the source support, let \(G_g\) be its covariance matrix. For the symmetric crossing matrix

\[
\mathsf B=\begin{pmatrix}0&W\\W^{\mathsf T}&0\end{pmatrix}
\tag{8}
\]

extended by zero to the rest of the record, the exact normalized derivative is

\[
\frac{d}{dg}G_g(x,y)
=[G_g\mathsf B G_g]_{xy}
+\sum_{a,b}W_{ab}U_{4,g}(x,y,a,b)
\le[G_g\mathsf B G_g]_{xy}.
\tag{9}
\]

Lebowitz gives the last inequality coefficientwise, including repeated labels. The covariance entries are nonnegative, and \(X\mapsto X\mathsf B X\) is cooperative on matrices with nonnegative entries. Therefore comparison with the positive Riccati solution gives

\[
\boxed{
G_g\le\Gamma_g:=
G_0(I-g\mathsf B G_0)^{-1}
=G_0\sum_{k\ge0}(g\mathsf B G_0)^k
}
\tag{10}
\]

coefficientwise throughout the convergence interval. One can prove the comparison by adding a positive initial perturbation to the Riccati solution, applying the first-contact argument, and then sending the perturbation to zero. The nonzero spectrum governing the series is the finite boundary spectrum in (5); hence \(r<1\) is sufficient.

Equation (10) is not a Loewner comparison between the two actual covariance matrices. The auxiliary matrix \(\Gamma_g\) only solves the comparison equation. It need not be introduced as a physical Gaussian perturbation, and no Gaussian partition function is substituted for \(\mathcal Z(g)\).

Append \(U\) as an observed positive linear combination if desired. The same coefficientwise argument applies to its row and column. Although that enlarged initial covariance may be singular, the Neumann expression in (10) remains valid and no inverse of that enlarged covariance is needed.

Because \(G_0\) is block diagonal between \(I\) and \(E\), summing the even crossing terms in the \(U,U\) entry of (10) gives the first line of (6). The covariance block

\[
\begin{pmatrix}v&f^{\mathsf T}\\ f&C_I\end{pmatrix}\succeq0
\tag{11}
\]

implies \(f=C_I^{1/2}z\) with \(\|z\|_2^2\le v\); this statement also holds with the inverse restricted to the range when needed. The operator in (6), after this substitution, has norm at most \(r^2/(1-r^2)\). This proves the second line of (6), and the elementary operator bounds in (5) prove (7).

## Cube and reflected half-space

For a free cube \(I_N\) of side \(O(N)\), partition its inner boundary into at most six disjoint faces. Each face covariance has operator norm at most \(\chi_\partial(CN)\), by domain domination and the maximum row sum bound. Covariance Cauchy–Schwarz between the face sums then gives

\[
s_I\le6\chi_\partial(CN)=o(N).
\tag{12}
\]

For its free exterior, the outer endpoint layer consists of at most six planar pieces of diameter \(O(N)\). Critical domination and \(G_c(x,y)\le C/(1+|x-y|)\) give

\[
s_E\le CN.
\tag{13}
\]

Each exterior nearest neighbor touches exactly one cube vertex; an interior corner has at most three exterior neighbors. Thus \(WW^{\mathsf T}\) is diagonal with entries at most three, and \(\|W\|_{\mathrm{op}}^2\le3\). Combining (5), (12), and (13) yields

\[
q_N\le Cg_N^2N\chi_\partial(CN).
\tag{14}
\]

A classically normalized compact bulk envelope \(U_N=N^{-5/2}\sum_xu(x/N)\sigma_x\), \(u\ge0\), has \(v_N\le C_u\) by the infrared bound. Equations (7) and (14) prove vanishing bulk covariance response in the window (1).

For reflected half-spaces with the same finite boundary patch, \(C_I=C_E=C\) and \(W=I\). Writing \(s=\|C\|_{\mathrm{op}}\le\chi_\partial(CN)\), the sharper formulas are

\[
\boxed{
\begin{aligned}
0\le E_gU^2-E_0U^2
&\le g^2 f^{\mathsf T}C(I-g^2C^2)^{-1}f
\le v\,\frac{(gs)^2}{1-(gs)^2},\\
0\le E_g[U U^\vartheta]
&\le g f^{\mathsf T}(I-g^2C^2)^{-1}f
\le v\,\frac{gs}{1-(gs)^2}.
\end{aligned}}
\tag{15}
\]

The cross covariance is initially zero. Here the same-side formula sums even crossings and the reflected cross formula sums odd crossings. Covariance Cauchy–Schwarz gives \(\|f\|_2^2\le sv\), which proves the last bounds. Applying the same comparison to a positive source envelope on both halves also controls every joint bulk vector; its variance increment is \(O(gs)\) when \(gs\to0\).

For a concrete scale choice, put \(\rho_N=\chi_\partial(CN)/N\to0\). In the cube case \(g_N=N^{-1}\rho_N^{-1/4}\) gives \(q_N=O(\rho_N^{1/2})\to0\), whereas \(Ng_N\to\infty\). For reflected halves \(g_N=N^{-1}\rho_N^{-1/2}\) gives \(g_Ns_N=O(\rho_N^{1/2})\to0\). Since \(\chi_\partial(CN)\ge1\), these choices tend to zero and eventually lie below \(\beta_c\).

## Magnetic normalizer and its derivative

Let \(U_1,\ldots,U_d\) be any fixed finite vector of signed inside sources, with a nonnegative envelope \(\overline U\) dominating their absolute coefficients. Preserve both exact normalizers:

\[
Z_g(\zeta)
=E_ge^{\zeta\cdot U}
=\frac{E_0e^{g\mathcal E+\zeta\cdot U}}{E_0e^{g\mathcal E}},
\qquad
Z_0(\zeta)=E_0e^{\zeta\cdot U}.
\tag{16}
\]

For compact \(K\subset\mathbb C^d\), assume the envelope variance \(E_0\overline U^2\) is uniformly bounded. The [ordered Wick-increment comparison](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) implies

\[
\boxed{
\sup_{\zeta\in K}|Z_g(\zeta)-Z_0(\zeta)|
\le C_K\,[E_g\overline U^2-E_0\overline U^2]
\le C_K\frac{q}{1-q}
}
\tag{17}
\]

whenever \(q\) is bounded away from one. To see the first step, take the absolute coefficients in the exponential series, use the positive envelope, and apply the coefficient-one comparison of each even spin moment increment with its Gaussian pairing increment. The resulting sum is bounded by

\[
\exp\!\left(\tfrac12b_K^2E_g\overline U^2\right)
-\exp\!\left(\tfrac12b_K^2E_0\overline U^2\right),
\tag{18}
\]

where \(b_K\) bounds the sum of the absolute source parameters. Uniform even-moment bounds justify the entire series. This argument works with complex parameters without ordering their exponential densities.

Cauchy's formula on a slightly larger compact complex set gives the same order of convergence for every fixed source derivative. For real parameters, spin-flip symmetry and Jensen give \(Z_g(t),Z_0(t)\ge1\). Thus real magnetic free energies, their fixed derivatives, and the tilted characteristic functions \(Z_g(t+i\xi)/Z_g(t)\) converge to their free-endpoint counterparts uniformly on compact \(t,\xi\). In (15)'s joint two-half experiment, replace \(q/(1-q)\) in these source bounds by the corresponding \(O(gs)\) envelope variance increment.

## Parameter-independent magnetic reconstruction

There is also a quantitative comparison of the complete spin experiments. Use the [ordered FK envelope coupling](../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit), whose finite coloring construction gives a coupling \(\Pi\) of \(\mu_0,\mu_g\) with

\[
E_\Pi|U_i(\sigma_g)-U_i(\sigma_0)|^2
\le C_i^2\Delta v,\qquad
\Delta v=E_g\overline U^2-E_0\overline U^2.
\tag{19}
\]

The same baseline coupling controls all the signed probes through the common envelope. The coupling is not a stochastic ordering of zero-field spin signs.

Define the actual magnetic likelihoods

\[
L_{j,t}(\sigma_j)
=\frac{e^{t\cdot U(\sigma_j)}}{Z_j(t)},\qquad j\in\{0,g\}.
\tag{20}
\]

For compact real parameter sets \(K\), the Ising exponential moment bounds and
\(|e^a-e^b|\le|a-b|(e^a+e^b)\) imply

\[
\sup_{t\in K}
E_\Pi\left|e^{t\cdot U(\sigma_g)}-e^{t\cdot U(\sigma_0)}\right|
\le C_K\sqrt{\Delta v}.
\tag{21}
\]

Both normalizers are at least one, so the same bound, with a changed constant, holds for \(E_\Pi|L_{g,t}-L_{0,t}|\). Let \(K_{0g}\) and \(K_{g0}\) be the two conditional kernels of the fixed baseline coupling \(\Pi\). They do not depend on the magnetic parameter \(t\). Marginalizing the two joint laws with densities \(L_{0,t}\) and \(L_{g,t}\) relative to \(\Pi\) proves

\[
\boxed{
\begin{aligned}
\sup_{t\in K}
\|\mu_{0,t}K_{0g}-\mu_{g,t}\|_{\mathrm{TV}}
&\le C_K\sqrt{\Delta v},\\
\sup_{t\in K}
\|\mu_{g,t}K_{g0}-\mu_{0,t}\|_{\mathrm{TV}}
&\le C_K\sqrt{\Delta v}.
\end{aligned}}
\tag{22}
\]

For inside sources in (7), this is at most \(C_K\sqrt{q/(1-q)}\). For joint reflected-half sources the preceding \(O(gs)\) envelope bound gives error \(O_K(\sqrt{gs})\); for a source in only one half, (15) gives \(O_K(gs)\). Every endpoint uses its own source normalizer from (16), and every comparison kernel is fixed at zero source.

## Infinite exterior and deletion endpoint

For a cube, first exhaust its exterior by finite free graphs while retaining all crossing endpoints. For half-spaces, exhaust the two halves symmetrically. At each fixed \(N,g\), the added edge set and source support are finite. The exponential weight \(e^{g\mathcal E}\) is bounded above and below by positive constants depending on that fixed edge set. Consequently the normalized expectations in (3) and (16) converge under free exhaustion; the constants in the displayed inequalities do not depend on the outer graph.

The finite baseline couplings in (19) have subsequential limits on the product of the two countable spin configuration spaces. Their marginals are the canonical endpoint laws, and their finite-source squared-error bounds persist. Regular conditional kernels of this limiting coupling supply (22). No assumption about coloring infinite FK clusters or about a likelihood between states with infinitely many changed bonds is needed.

The free interior source normalizer \(Z_0(t)\) is exactly \(z_{I_N}^{\mathrm f}(t)\) in the [auxiliary deletion identity](free-boundary-response.md#magnetic-response-with-the-original-normalizer):

\[
Z_0(t)=z_{I_N}^{\mathrm f}(t)
=Z_{\mathrm{native},N}(t)\,E_{q_N}L_{N,t}.
\tag{23}
\]

The present interpolation adds finite crossing bonds to an independent free interior and exterior. It establishes stability of this actual free endpoint in (1)–(2). It does not replace the deletion measure \(q_N\) by the original auxiliary boundary measure, and does not remove the entropy cost of that replacement.

## Remaining threshold

The resolvent in (6) loses its bound when the boundary susceptibility product reaches its threshold. The new fact \(\chi_\partial(N)=o(N)\) moves that threshold beyond \(N^{-1}\), but it does not control any fixed positive \(g\) if the surface susceptibility diverges. In particular the interpolation cannot currently be continued to the original \(\beta_c\) crossing bonds using these estimates.

The finite covariance comparison, six-face estimate, and source-normalizer calculation were developed with the surface-gluing investigator. The full-spin reconstruction follows the cited existing FK construction. No additional independent review was organized. The conclusions are the enlarged actual free-bulk response window and its normalized magnetic reconstruction, not an identification of the free bulk covariance.
