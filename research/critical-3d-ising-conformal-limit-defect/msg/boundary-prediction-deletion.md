# Boundary prediction and the deletion cost

Research date: 2026-10-08. A conditional-spin projection bounds the covariance lost when a finite vertex set is deleted. It improves the previous sum of separate one-vertex contributions, retains an exact finite-moment formula, and gives a smaller pathwise upper bound on the vacuum deletion cost of an actual critical charge-stopping record. The argument keeps the original four source profiles and their normalization unchanged. It proves no new asymptotic capacity power or nonzero continuum fourth amplitude.

## Finite projection and primary input

Let \(G=(V,E)\) carry a finite zero-field ferromagnetic Ising law with finite nonnegative couplings. Write \(G_G(x,y)=\langle\sigma_x\sigma_y\rangle_G\). For a finite \(B\subseteq V\) and \(x,y\notin B\), define
\[
m_x^B=\mathbb E_G[\sigma_x\mid\sigma_B],\qquad
P_B^G(x,y)=\operatorname{Cov}_G(m_x^B,m_y^B),
\]
\[
\Delta_B^G(x,y)=G_G(x,y)-G_{G\setminus B}(x,y).
\tag{BP1}
\]
Vertex deletion uses the induced remaining graph with free boundary. All covariances in this note are truncated covariances when the means need not vanish. The original zero-field law is spin-flip symmetric, so \(\mathbb E m_x^B=0\). For \(B=\varnothing\), put \(P_B^G=0\).

The primary input is [Ding–Song–Sun, *A New Correlation Inequality for Ising models with external fields*, arXiv:2107.09243v3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2). For arbitrary-sign external fields on a finite ferromagnetic graph, Corollary 1.3 bounds the truncated spin covariance by its zero-field two-point function. Theorem 1.1 bounds the difference between plus and minus boundary magnetizations by the corresponding zero-field difference; a singleton pinned boundary is allowed. These statements apply to the mixed fields induced by conditioning any finite collection of spins. No monotonicity in the magnitude of a mixed-sign field is asserted or used.

## Covariance lost under deletion

Conditioning \(\sigma_B=s\) gives the Ising model on \(G\setminus B\) with fields
\[
g_v(s)=\sum_{b\in B}J_{vb}s_b.
\]
They may have either sign. The cited covariance inequality and FKG give
\[
0\le\operatorname{Cov}_G(\sigma_x,\sigma_y\mid\sigma_B=s)
\le G_{G\setminus B}(x,y).
\tag{BP2}
\]
The law of total covariance is exactly
\[
G_G(x,y)
=\mathbb E_G\operatorname{Cov}_G(\sigma_x,\sigma_y\mid\sigma_B)
+P_B^G(x,y).
\]
Together with GKS monotonicity under vertex deletion, this proves
\[
\boxed{
0\le\Delta_B^G(x,y)\le P_B^G(x,y)\le G_G(x,y).
}
\tag{BP3}
\]
Every comparison in (BP3) is entrywise. In particular, the deletion comparison is not a claim that the matrix \(G_G-G_{G\setminus B}\) is positive semidefinite. Separately, ordinary conditional-expectation projection gives \(0\preceq P_B^G\preceq G_G\) on any finite collection of exterior coordinates, because the residual conditional covariance matrix is positive semidefinite.

## Sequential revelation

Choose any order \(B=\{b_1,\ldots,b_n\}\), and put
\[
B_{<j}=\{b_1,\ldots,b_{j-1}\},\qquad
\mathcal F_j=\sigma(\sigma_{b_1},\ldots,\sigma_{b_j}),\qquad
M_{x,j}=\mathbb E_G[\sigma_x\mid\mathcal F_j].
\]
For a fixed past, define
\[
a_{x,j}
=\tfrac12\left[
\mathbb E_G(\sigma_x\mid\mathcal F_{j-1},\sigma_{b_j}=1)
-\mathbb E_G(\sigma_x\mid\mathcal F_{j-1},\sigma_{b_j}=-1)
\right],
\qquad
\mu_j=\mathbb E_G[\sigma_{b_j}\mid\mathcal F_{j-1}].
\tag{BP4}
\]
These are functions of the revealed past only. Since the newly revealed spin is binary,
\[
M_{x,j}-M_{x,j-1}=a_{x,j}(\sigma_{b_j}-\mu_j).
\tag{BP5}
\]
Finite-energy positivity ensures that both conditional signs used in (BP4) have positive probability.

After the past is fixed, the remaining graph is \(G\setminus B_{<j}\), with finite mixed-sign fields from that past. Ferromagnetic boundary monotonicity gives \(a_{x,j}\ge0\). Apply Ding–Song–Sun Theorem 1.1 on this graph, taking the positive boundary field to be infinite at \(b_j\) and zero elsewhere. The background field at \(b_j\) is finite, so the theorem's stated admissibility condition holds. In the zero-field comparison model,
\[
\mathbb E(\sigma_x\mid\sigma_{b_j}=1)
-\mathbb E(\sigma_x\mid\sigma_{b_j}=-1)
=2G_{G\setminus B_{<j}}(x,b_j).
\]
Consequently,
\[
\boxed{0\le a_{x,j}\le G_{G\setminus B_{<j}}(x,b_j).}
\tag{BP6}
\]

The increments of the two martingales are orthogonal across different times. Since \(M_{x,0}=0\) and \(M_{x,n}=m_x^B\), equations (BP4)–(BP5) give the exact nonnegative decomposition
\[
\boxed{
P_B^G(x,y)
=\sum_{j=1}^n
\mathbb E_G\left[
a_{x,j}a_{y,j}\operatorname{Var}_G(\sigma_{b_j}\mid\mathcal F_{j-1})
\right].
}
\tag{BP7}
\]
Using (BP6), the bound on the conditional variance by one, and GKS yields, for every ordering,
\[
\boxed{
P_B^G(x,y)
\le\sum_{j=1}^n
G_{G\setminus B_{<j}}(x,b_j)
G_{G\setminus B_{<j}}(y,b_j)
\le\sum_{b\in B}G_G(x,b)G_G(y,b).
}
\tag{BP8}
\]
Thus either the exact projection or any sequential deleted-domain sum improves the old one-vertex sum. The reveal order in (BP8) concerns an auxiliary spin-conditioning proof, not a change to the charge-stopping query rule or to its source law.

## Exact odd-monomial formula

Let \(\mathcal O(B)\) be the collection of all odd-cardinality subsets of \(B\). For \(I\subseteq B\), write \(\sigma_I=\prod_{b\in I}\sigma_b\), with \(\sigma_\varnothing=1\). Define
\[
K_{I,J}=\langle\sigma_{I\triangle J}\rangle_G,
\qquad
v_x(I)=\langle\sigma_x\sigma_I\rangle_G,
\qquad I,J\in\mathcal O(B).
\tag{BP9}
\]
The marginal distribution on \(\{\pm1\}^B\) has full support. The odd monomials are linearly independent functions on that cube, so their Gram matrix \(K\) is positive definite.

Spin-flip symmetry makes \(m_x^B(s)\) odd under \(s\mapsto-s\). Every odd function on the cube is a linear combination of exactly these monomials. Conditional expectation is orthogonal projection in \(L^2\), so if \(m_x^B=\sum_Ic_x(I)\sigma_I\), its coefficients solve \(Kc_x=v_x\). Therefore
\[
\boxed{P_B^G(x,y)=v_x^{\mathsf T}K^{-1}v_y.}
\tag{BP10}
\]
This is an exact formula using finite spin moments, not a Gaussian approximation.

For \(|B|=1\), it gives \(P_{\{b\}}^G(x,y)=G_G(x,b)G_G(y,b)\). For \(B=\{b_1,b_2\}\), put \(g=G_G(b_1,b_2)\), \(g_{xi}=G_G(x,b_i)\), and similarly for \(y\). Then
\[
P_B^G(x,y)
=\frac{g_{x1}g_{y1}+g_{x2}g_{y2}
-g(g_{x1}g_{y2}+g_{x2}g_{y1})}{1-g^2}.
\tag{BP11}
\]
Thus the linear spin basis is complete when \(|B|\le2\). Once \(|B|\ge3\), odd monomials of degree three and possibly higher are required. Keeping only the singleton covariance matrix gives a smaller linear projection, not the exact conditional expectation. It does not preserve the cross-entry upper bound on deletion loss. The separate [linear-capacity obstruction](linear-capacity-obstruction.md) gives a three-boundary-spin example where such replacements fail; its detailed calculation is not repeated here. No singleton-only substitute for (BP10) is asserted.

That same example also gives a strict improvement over the accepted unweighted bound. For its \(K_{2,3}\) graph, put \(t=\tanh J\), \(q=t^2\), and \(g=G_G(x,b_i)=G_G(y,b_i)\). Conditional independence of the two endpoint spins given \(B\) gives \(P_B^G(x,y)=G_G(x,y)=\Delta_B^G(x,y)\). The exact formulas in the companion yield
\[
\boxed{
\sum_{b\in B}G_G(x,b)G_G(y,b)-P_B^G(x,y)
=\frac{4q^2(3+2q+3q^2)}{(1+3q^2)^2}>0.
}
\tag{BP11a}
\]
Thus the nonlinear bound is exact in this example and strictly sharper than the unweighted sum, whereas the singleton projection is strictly too small. The companion's subdivision realizes the same comparison on an induced cubic graph with uniform bond strength \(\beta_c\). This is a finite-graph calibration, not an assertion about a full-lattice asymptotic improvement.

## Fixed-set critical passage

Now use the prescribed homogeneous critical free state on \(\mathbb Z^3\). Fix \(B,x,y\) before exhausting free boxes. Every entry of \(K\) and \(v_x,v_y\) is a local spin moment and therefore converges. The limiting marginal on \(\sigma_B\) still has full support: with
\[
J_B=\sum_{e:e\cap B\ne\varnothing}J_e<\infty,
\]
finite energy gives the uniform lower bound
\[
\mathbb P(\sigma_B=s)\ge2^{-|B|}e^{-2J_B}
\quad(s\in\{\pm1\}^B).
\]
Because the monomials are orthonormal for uniform measure on the cube, this also bounds the least eigenvalue of their Gram matrix below by \(e^{-2J_B}\). The limiting matrix is consequently invertible, and (BP10) passes to the limit.

Deleting the fixed vertex set \(B\), or any fixed initial segment \(B_{<j}\), can be implemented by deleting finitely many incident couplings and leaving isolated spins. The resulting covariances converge by a bounded positive local spin tilt. Thus all formulas and inequalities (BP1)–(BP11) pass to the critical free state at fixed \(B\). Write the limiting projection as \(P_B^c(x,y)\).

No uniform inverse-Gram estimate is required when a sequence of sets grows. Each finite set is treated first; any large-scale use still requires its own quantitative estimate. The argument also does not assume that \(P_B^G\) is monotone when couplings or domains vary.

## The stopping-record separator cost

Use the established notation of [stopping-core-separator-cost.md](stopping-core-separator-cost.md):
\[
t_c=\tanh\beta_c,\qquad
a_c=\frac{t_c}{1-t_c^2},\qquad
m_*=\frac{2t_c}{1+t_c}<1.
\tag{BP12}
\]
For a fixed charge-stopping record, \(F\) is its finite queried edge set, \(U=V(F)\), and \(H=G\setminus F\). For a finite response window \(W\), its vacuum deletion cost is
\[
\mathcal M_W(F)
=\sum_{e\in W}
\left[\mathbb E_{\nu_G^0}h(r_e)
-\mathbb E_{\nu_{G\setminus F}^0}h(r_e)\right],
\]
where a deleted edge has zero degree in the second mean. At criticality, a present edge \(e=xy\) has vacuum mean \(2a_c[G_c(x,y)-t_c]\), bounded by \(m_*\).

Let \(D\subset\mathbb Z^3\) be finite, contain \(U\), and have ambient inner boundary \(\Sigma_D\). For exterior vertices \(x,y\notin D\), the accepted separator comparison gives, in every sufficiently large free box,
\[
G_{G\setminus F}(x,y)\ge G_{G\setminus\Sigma_D}(x,y).
\]
The new deletion inequality (BP3) therefore yields
\[
G_G(x,y)-G_{G\setminus F}(x,y)
\le P_{\Sigma_D}^{G}(x,y).
\tag{BP13}
\]
Fix the record and \(D\), and then pass to the critical state. This gives \(P_{\Sigma_D}^c\) on the right, by the fixed-set argument above. No monotonicity of finite-volume projections toward their critical limit is presumed.

Define the prediction-based separator cost
\[
\begin{aligned}
\mathfrak B_W^{\rm pred}(D)
={}&m_*\,\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
P_{\Sigma_D}^c(x,y),
\end{aligned}
\]
\[
\mathfrak C_W^{\rm pred}(U)
=\inf_{\substack{D\subset\mathbb Z^3\ {\rm finite}\\U\subseteq D}}
\mathfrak B_W^{\rm pred}(D).
\tag{BP14}
\]
For response edges meeting \(D\), use their local upper degree \(m_*\). For exterior response edges, their coupling is unchanged by deleting \(F\), so the degree loss is exactly \(2a_c\) times the two-point loss bounded in (BP13). This proves the pathwise critical inequality
\[
\boxed{
0\le\mathcal M_W(0,F)
\le\mathfrak C_W^{\rm pred}(U)
\le\mathfrak C_W(U)
\le m_*|W|.
}
\tag{BP15}
\]
Here \(\mathfrak C_W\) is the previously proved separator cost. Its comparison follows for each \(D\) from
\[
P_{\Sigma_D}^c(x,y)
\le\sum_{z\in\Sigma_D}G_c(x,z)G_c(y,z),
\]
and hence after taking infima. Taking \(D\) to contain \(U\cup V(W)\) also directly bounds the new cost by \(m_*|W|\).

The infimum in (BP14) is over a countable family of finite sets. The critical inequality is proved for each fixed \(D\) first, and the infimum is taken afterward; no exchange of a thermodynamic limit with an optimizing domain is needed. Each projection in the cost has the exact Gram formula (BP10), and each is bounded by every sequential critical deleted-domain sum in (BP8).

The new bound in (BP15) is for the baseline critical deletion cost. The projection is not asserted monotone under arbitrary tangent cooling. The entropy application below needs only this baseline bound; costs at other temperatures are not replaced by an unproved full-critical projection comparison.

## Actual critical entropy certificate

Fix the source scale \(R\), the original four profiles and normalization, a finite cooling window \(W\), and \(\tau>0\). Let \(\zeta_0\) be the actual critical charge-stopping record law. The accepted fixed-window entropy passage in [stopping-core-separator-cost.md](stopping-core-separator-cost.md#actual-critical-stopping-entropy) defines
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\delta_0=-\partial_u\log D_u\big|_{u=0}\ge0,
\qquad
\mathcal K(\tau)=D_{\rm KL}(\zeta_0\Vert\zeta_\tau).
\]
Its exact identity and nonnegative deletion cost give
\[
L(\tau)+\mathcal K(\tau)
\le\tau\delta_0
+\tau\mathbb E_{\zeta_0}\mathcal M_W(0,F).
\]
The bounded pathwise estimate (BP15) may be averaged under this original critical law, without a core-size moment assumption. Therefore
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W^{\rm pred}(V(F))
\right]_+.
}
\tag{BP16}
\]
The expectation remains under \(\zeta_0\), not under a cooled or retuned source law. The same original four source profiles occur in \(D_0,D_\tau\), the record entropy, and the optimized cost.

## Scope and verification

The new result is a proved pathwise improvement of the separator cost: the exact nonlinear prediction covariance replaces a sum of separate boundary-spin contributions. It can be bounded further through any reveal order or evaluated from the complete odd-monomial Gram matrix. This is distinct from the stepwise charge-query entropy calculation; the spin revelation used in (BP7) is only an auxiliary representation of the projection.

Neither (BP10) nor (BP16) proves an asymptotic capacity exponent, smallness of the actual averaged cost at the required critical scale, or a positive continuum fourth deficit. The missing cubic and higher odd terms cannot be dropped merely because all bulk pair correlations are known.

The primary Ding–Song–Sun statements, conditional-field application, martingale coefficients, complete odd-monomial formula, and fixed-set critical passage were independently checked before this manuscript was written. The research lead separately reopened the primary paper's definitions and statements on pages 1–2, including infinite singleton pinning and the warning against field-scaling monotonicity, and confirmed this interface. That check does not purport to re-audit the published theorem's full proof.

The [independent actual-file review](boundary-prediction-deletion-review.md) passed all (BP1)–(BP16) and the added calibration (BP11a), with no correction required. The research lead also read and independently reconstructed the complete saved prediction proof and the linear-capacity obstruction, including their exact polynomials, current normalization, and cubic realization, and passed them without correction. The existing stopping-core and critical entropy results are used with their exact normalizations. No numerical scan, changed source profile, navigation edit, or commit is used.
