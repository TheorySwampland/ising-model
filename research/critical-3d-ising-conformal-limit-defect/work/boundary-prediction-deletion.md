# Boundary prediction bounds the deletion cost

Research date: 2026-10-08. Prediction from all boundary spins gives an upper bound on the covariance lost by deleting that boundary. The bound is no larger than the previous sum of separate boundary contributions and improves the actual critical stopping-record entropy certificate. A finite induced cubic example shows why a formula using only the linear covariance matrix can be too small. No asymptotic capacity exponent or positive continuum fourth deficit is proved.

## Nonlinear deletion bound

In a finite zero-field Ising graph \(G\) with finite nonnegative couplings, fix \(B\subset V(G)\) and \(x,y\notin B\). Define
\[
m_x^B=\mathbb E_G[\sigma_x\mid\sigma_B],
\qquad
P_B^G(x,y)=\operatorname{Cov}_G(m_x^B,m_y^B).
\]
Then
\[
\boxed{
0\le G_G(x,y)-G_{G\setminus B}(x,y)
\le P_B^G(x,y)\le G_G(x,y).
}
\tag{1}
\]

The primary input is [Ding–Song–Sun, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2). Conditioning \(\sigma_B\) leaves the induced graph \(G\setminus B\) with possibly mixed-sign fields. Their covariance inequality bounds its truncated covariance by the zero-field covariance on that induced graph. The law of total covariance gives (1); FKG supplies nonnegative conditional covariance. No monotonicity under scaling a mixed-sign field is used.

Equation (1) is entrywise. It does not assert that the deletion-difference matrix is positive semidefinite. Separately, conditional expectation is an orthogonal projection, so its covariance kernel satisfies \(0\preceq P_B^G\preceq G_G\).

## Sequential boundary revelation

Order \(B=\{b_1,\ldots,b_n\}\), and write \(\mathcal F_j=\sigma(\sigma_{b_1},\ldots,\sigma_{b_j})\) and \(B_{<j}=\{b_1,\ldots,b_{j-1}\}\). Define the predictable half-difference
\[
a_{x,j}=\frac12\left[
\mathbb E(\sigma_x\mid\mathcal F_{j-1},\sigma_{b_j}=1)
-\mathbb E(\sigma_x\mid\mathcal F_{j-1},\sigma_{b_j}=-1)
\right].
\]
The singleton-pin version of the same primary theorem gives
\[
0\le a_{x,j}\le G_{G\setminus B_{<j}}(x,b_j).
\]
The reference graph deletes the previously conditioned vertices; it does not retain their mixed fields.

Orthogonality of the martingale increments gives the exact formula
\[
\boxed{
P_B^G(x,y)
=\sum_j\mathbb E_G\!\left[
a_{x,j}a_{y,j}
\operatorname{Var}(\sigma_{b_j}\mid\mathcal F_{j-1})
\right].
}
\tag{2}
\]
Each summand is nonnegative. Bounding the conditional variance by one proves, for every ordering,
\[
\boxed{
P_B^G(x,y)
\le\sum_jG_{G\setminus B_{<j}}(x,b_j)
G_{G\setminus B_{<j}}(y,b_j)
\le\sum_{b\in B}G_G(x,b)G_G(y,b).
}
\tag{3}
\]
The order may be optimized in this upper bound. It is an auxiliary spin-revelation order and does not alter the charged exploration, its record, or its source weights.

## Exact finite-moment formula

Let \(\mathcal O(B)\) contain all odd-cardinality subsets of \(B\). Set
\[
K_{I,J}=\langle\sigma_{I\triangle J}\rangle_G,\qquad
v_x(I)=\langle\sigma_x\sigma_I\rangle_G,
\qquad I,J\in\mathcal O(B).
\]
The boundary marginal has full support, making \(K\) positive definite. The conditional mean \(m_x^B\) is odd under simultaneous spin flip, so these monomials span it exactly. Consequently
\[
\boxed{P_B^G(x,y)=v_x^{\mathsf T}K^{-1}v_y.}
\tag{4}
\]
This is a finite Ising-moment formula, without a Gaussian approximation.

For one or two boundary spins, the odd basis consists only of the individual spins. For three or more, cubic and possibly higher odd monomials are required. A singleton-only projection need not upper-bound deletion loss.

At fixed finite \(B\), finite energy gives every boundary pattern probability at least \(2^{-|B|}e^{-2J_B}\), where \(J_B\) is the sum of couplings incident to \(B\). The Gram eigenvalues are therefore bounded below by \(e^{-2J_B}\). Local spin-moment convergence and the fixed-edge-deletion tilt pass (1)–(4) to the prescribed critical free state. Write the resulting kernel as \(P_B^c\). No uniform inverse bound for growing \(B\), or domain monotonicity of \(P_B\), is assumed.

## Linear-capacity obstruction

The [exact companion example](../msg/linear-capacity-obstruction.md) uses \(K_{2,3}\), with endpoints \(x,y\), three intermediate vertices \(B\), and common edge tangent \(t\in(0,1)\). Put \(C_B=(G_G(b,b'))_{b,b'\in B}\). Then
\[
\boxed{
G_G(x,y)-G_{G\setminus B}(x,y)
-G_G(x,B)C_B^{-1}G_G(B,y)
=\frac{4t^6(1-t^2)^2}
{(1+3t^4)(1+4t^2+7t^4)}>0.
}
\tag{5}
\]
All equilibrium weights \(C_B^{-1}\mathbf1\) are positive. Their expected weighted one-pair-current occupation is nevertheless less than one, although the separating set is hit surely.

The two endpoint spins are conditionally independent given \(B\). Their common conditional mean contains a nonzero cubic monomial, so \(P_B^G(x,y)\) equals the true deletion loss while the linear projection misses a positive residual. It also strictly improves the unweighted sum: with \(q=t^2\),
\[
\sum_{b\in B}G_G(x,b)G_G(y,b)-P_B^G(x,y)
=\frac{4q^2(3+2q+3q^2)}{(1+3q^2)^2}>0.
\tag{6}
\]

Three induced cubic paths of length four realize the example after degree-two decimation. Every original bond can be set to \(\beta_c\), giving \(t=\tanh^2\beta_c\). This refutes the coefficient-one linear replacement on finite induced cubic subgraphs. It does not assert failure of a larger prefactor or a separate full-lattice-only theorem.

## Improved critical stopping cost

Retain the original four nonnegative smooth separated profiles and the [actual charge-stopping record](charge-stopping-core.md). Its queried edge set is \(F\), and \(U=V(F)\). Let \(W\) be a finite response window and set
\[
t_c=\tanh\beta_c,\qquad
a_c=\frac{t_c}{1-t_c^2},\qquad
m_*=\frac{2t_c}{1+t_c}.
\]
For a finite \(D\supseteq U\), let \(\Sigma_D=\partial_{\rm in}D\), and define
\[
\begin{aligned}
\mathfrak B_W^{\rm pred}(D)
={}&m_*\,\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
P_{\Sigma_D}^c(x,y),\\
\mathfrak C_W^{\rm pred}(U)
={}&\inf_{D\supseteq U,\ D\ {\rm finite}}
\mathfrak B_W^{\rm pred}(D).
\end{aligned}
\]
The baseline vacuum deletion mean satisfies
\[
\boxed{
0\le\mathcal M_W(0,F)
\le\mathfrak C_W^{\rm pred}(U)
\le\mathfrak C_W(U)
\le m_*|W|.
}
\tag{7}
\]
Here \(\mathfrak C_W\) is the [previous separator cost](../msg/stopping-core-separator-cost.md#an-enclosing-separator).

Indeed, deleting \(\Sigma_D\) separates the restored edges of \(F\) from exterior response endpoints. Their two-point loss is bounded by (1), and their vacuum degree loss is \(2a_c\) times that loss. Edges meeting \(D\) pay at most \(m_*\). Equation (3) compares the new cost to the old one for each \(D\). Taking \(D\) to contain \(U\cup V(W)\) supplies the uniform bound. Each fixed record and separator are passed to the critical state before taking the countable infimum.

For the actual original critical record law \(\zeta_0\), write
\[
L(\tau)=\log(D_0/D_\tau),\qquad
\mathcal K(\tau)=D_{\rm KL}(\zeta_0\Vert\zeta_\tau),\qquad
\delta_0=-\partial_u\log D_u|_{u=0}.
\]
The accepted [critical entropy passage](../msg/stopping-core-separator-cost.md#actual-critical-stopping-entropy) and (7) give
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W^{\rm pred}(V(F))
\right]_+.
}
\tag{8}
\]
This estimate is at fixed \(R,W,\tau>0\). The cost is integrable without a core-size moment assumption. Only the baseline critical cost is replaced; no projection comparison across cooled backgrounds is used.

## Verification and scope

The [complete positive proof](../msg/boundary-prediction-deletion.md) and [independent actual-file review](../msg/boundary-prediction-deletion-review.md) passed the projection, martingale, Gram formula, critical passage, and entropy certificate. The [linear-obstruction review](../msg/linear-capacity-obstruction-review.md) separately passed the exact graph formulas, current normalization, and cubic realization. The research lead independently checked the primary theorem interface and reconstructed both source proofs. The independent reviewer and research lead also read this complete canonical consolidation and passed its consistency and scope; the review addendum records the clarified expectation wording.

The new cost is proved no larger than the previous separator cost, with strict finite calibrations. Its averaged critical-scale size remains uncontrolled. The result supplies neither an electrical-capacity identification nor a nonzero continuum fourth deficit. No source profile was changed, and no navigation edit or commit was made.

The subsequent [spatial prediction screen](boundary-prediction-screen.md) bounds the original-law average of this optimized cost by \(C\sum_{e\in W}\min\{1,[m_R(1+d_R(e))]^{-1}\}\). It gives vanishing mean cost per edge for response windows at source distance at least \(R^2/\log R\); source-scale control and positivity of the entropy certificate remain open.

The later [queried-edge refund](queried-edge-cost-refund.md) identifies a mandatory full-cost floor relative to \(S=(L+\mathcal K)/\tau\) and strict excess from the old cap \(m_*\). Replacing that cap by the exact critical vacuum mean and retaining the cooled integral leaves a queried-edge coefficient \(C\sqrt\tau\); the remaining retained-edge cost and source-scale positivity are still unresolved.
