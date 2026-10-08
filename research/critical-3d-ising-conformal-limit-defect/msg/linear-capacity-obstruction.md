# Linear capacity obstruction for vertex deletion

Research date: 2026-10-08. The coefficient-one vertex-deletion estimate cannot universally be sharpened by replacing the unweighted vertex sum with the natural equilibrium weights of the Ising covariance matrix. An exact \(K_{2,3}\) example has strictly positive equilibrium weights and a strictly positive error for every positive finite coupling. Subdivision realizes the same obstruction on an induced eleven-vertex subgraph of the cubic lattice with all present bonds at the infinite-lattice critical coupling. The failure can also be seen directly in the normalized one-pair-current occupation identity.

## Candidate bound

For a finite zero-field ferromagnetic Ising graph \(G\), a deletion set \(B\subseteq V(G)\), and endpoints \(x,y\in V(G)\setminus B\), write
\[
G_G(u,v)=\langle\sigma_u\sigma_v\rangle_G,
\qquad
\Delta_BG_G(x,y)=G_G(x,y)-G_{G\setminus B}(x,y).
\]
The accepted [coefficient-one deletion screen](stopping-core-separator-cost.md#a-vertex-deletion-screen-with-coefficient-one) gives
\[
\Delta_BG_G(x,y)
\le\sum_{b\in B}G_G(x,b)G_G(y,b).
\tag{LC1}
\]
The proposed refinements considered here use the covariance matrix
\[
C_B=(G_G(b,b'))_{b,b'\in B},
\qquad
e_B=C_B^{-1}\mathbf1,
\qquad
\operatorname{cap}^{\rm lin}_G(B)=\mathbf1^{\mathsf T}C_B^{-1}\mathbf1.
\tag{LC2}
\]
This defines a candidate linear-covariance capacity, not an already established capacity for current hitting. Three possible coefficient-one replacements are
\[
\begin{aligned}
\Delta_BG_G(x,y)&\le G_G(x,B)C_B^{-1}G_G(B,y),\\
\Delta_BG_G(x,y)&\le\sum_{b\in B}e_B(b)G_G(x,b)G_G(y,b),\\
\Delta_BG_G(x,y)&\le\operatorname{cap}^{\rm lin}_G(B)
\sup_{b\in B}G_G(x,b)G_G(y,b).
\end{aligned}
\tag{LC3}
\]
They are distinct expressions on a general graph. In the example below, all three right sides agree and all three inequalities fail. Every entry of \(e_B\) is strictly positive, so negative equilibrium weights are not responsible.

## Exact five-vertex example

Take \(G=K_{2,3}\), with bipartition \(\{x,y\}\) and \(B=\{b_1,b_2,b_3\}\). Give all six edges coupling \(J>0\), and put
\[
t=\tanh J\in(0,1),\qquad q=t^2.
\]
Deleting \(B\) disconnects \(x\) and \(y\), so \(G_{G\setminus B}(x,y)=0\).

Summing the three intermediate spins first gives a weight proportional to \(\cosh(2J)^3\) when \(\sigma_x=\sigma_y\), and proportional to one when \(\sigma_x=-\sigma_y\). Consequently
\[
\boxed{
\Delta_BG_G(x,y)=G_G(x,y)
=a:=\frac{q(3+q^2)}{1+3q^2}.
}
\tag{LC4}
\]
Conditional on \(\sigma_x,\sigma_y\), the three intermediate spins are independent, with conditional mean \(\tanh[J(\sigma_x+\sigma_y)]\). Therefore, for distinct \(i,j\),
\[
\boxed{
g:=G_G(x,b_i)=G_G(y,b_i)
=\frac{t(1+q)^2}{1+3q^2},
\qquad
h:=G_G(b_i,b_j)
=\frac{2q(1+q)}{1+3q^2}.
}
\tag{LC5}
\]
For example, these formulas follow from
\[
g=\tanh(2J)\frac{1+a}{2},
\qquad
h=\tanh^2(2J)\frac{1+a}{2},
\qquad
1+a=\frac{(1+q)^3}{1+3q^2}.
\]

The covariance matrix on \(B\) is
\[
C_B=(1-h)I+h\mathbf1\mathbf1^{\mathsf T}.
\]
Its transverse eigenvalue and constant eigenvalue are positive:
\[
1-h=\frac{(1-q)^2}{1+3q^2}>0,
\qquad
1+2h=\frac{1+4q+7q^2}{1+3q^2}>0.
\]
In particular,
\[
\boxed{
e_B(b_i)=\frac1{1+2h}>0,
\qquad
\operatorname{cap}^{\rm lin}_G(B)=\frac3{1+2h}.
}
\tag{LC6}
\]

Since both endpoint covariance vectors equal \(g\mathbf1\), the three proposed expressions in (LC3) all equal
\[
R_{\mathrm{lin}}
=\frac{3g^2}{1+2h}
=\frac{3q(1+q)^4}{(1+3q^2)(1+4q+7q^2)}.
\tag{LC7}
\]
Subtracting from the actual deletion loss gives the exact positive gap
\[
\boxed{
\Delta_BG_G(x,y)-R_{\mathrm{lin}}
=\frac{4t^6(1-t^2)^2}
{(1+3t^4)(1+4t^2+7t^4)}
>0,
\qquad 0<t<1.
}
\tag{LC8}
\]
No approximation or numerical critical-temperature input enters this computation.

An exact rational calibration is obtained at \(t=1/2\):
\[
a=\frac{49}{76}=\frac{637}{988},\quad
g=\frac{25}{38},\quad h=\frac{10}{19},\quad
e_B(b_i)=\frac{19}{39},\quad
\operatorname{cap}^{\rm lin}_G(B)=\frac{19}{13},
\]
\[
\boxed{
R_{\mathrm{lin}}=\frac{625}{988},\qquad
\Delta_BG_G(x,y)-R_{\mathrm{lin}}=\frac3{247}.
}
\tag{LC9}
\]

## Normalized current diagnostic

Let \(\mathbf P_G^{xy,\varnothing}\) denote two independent currents with source sets \(\{x,y\}\) and \(\varnothing\), normalized by \(Z_G^{xy}Z_G^\varnothing\). Let \(C\) be the component of \(x\) in their union support. The exact one-visit switching identity is
\[
G_G(x,y)\,
\mathbf P_G^{xy,\varnothing}(b\in C)
=G_G(x,b)G_G(y,b).
\tag{LC10}
\]
The first current already connects \(x\) to \(y\). Since \(B\) separates these two vertices, \(C\) hits \(B\) in every sample:
\[
\mathbf P_G^{xy,\varnothing}(C\cap B\ne\varnothing)=1.
\]
However, (LC10) gives
\[
\boxed{
\mathbb E_G^{xy,\varnothing}
\sum_{b\in B}e_B(b)\mathbf1_{\{b\in C\}}
=\frac{R_{\mathrm{lin}}}{G_G(x,y)}<1.
}
\tag{LC11}
\]
At \(t=1/2\), the expectation is exactly \(625/637\).

Thus the equilibrium-weighted occupation does not majorize the hitting indicator even in expectation under the correctly normalized source-current law. Complete-component clearing and the exact one-point occupation identity cannot by themselves justify this proposed charging step. This diagnostic keeps the factor \(G_G(x,y)\) in (LC10); dropping it would change the source law's normalization.

## Induced cubic realization

Take
\[
x=(0,0,0),\qquad y=(2,0,0),
\]
and the nine vertices
\[
v_{j,1}=(j,1,0),\quad
v_{j,2}=(j,-1,0),\quad
v_{j,3}=(j,0,1),
\qquad j=0,1,2.
\]
Let \(\widetilde G\) be the subgraph induced by these eleven vertices in the cubic lattice. Its edges are precisely the three length-four paths
\[
x-v_{0,i}-v_{1,i}-v_{2,i}-y,
\qquad i=1,2,3.
\tag{LC12}
\]
There are twelve edges. Vertices on different branches have \(\ell^1\) distance at least two. The endpoints \(x,y\) have distance two; \(x\) is adjacent exactly to the three \(v_{0,i}\), and \(y\) exactly to the three \(v_{2,i}\). Thus the induced graph has no additional nearest-neighbor edge.

Give every edge of \(\widetilde G\) the same coupling \(J_0>0\), and set
\[
B=\{v_{1,1},v_{1,2},v_{1,3}\}.
\]
Summing a degree-two spin on a two-edge chain produces a constant independent of the retained spins times an effective Ising edge with
\[
J_{\rm eff}=\tfrac12\log\cosh(2J_0),
\qquad
\tanh J_{\rm eff}=\tanh^2J_0.
\tag{LC13}
\]
Integrating out the six vertices \(v_{0,i},v_{2,i}\) therefore gives exactly the \(K_{2,3}\) marginal on \(\{x,y\}\cup B\), with
\[
t=\tanh^2J_0.
\]
Deleting \(B\) in the original eleven-vertex graph still disconnects \(x\) and \(y\). Hence every covariance and deletion loss appearing in (LC3) is the corresponding quantity already computed above.

In particular, take \(J_0=\beta_c\), the critical coupling of the infinite nearest-neighbor cubic model, and write \(t_0=\tanh\beta_c\). The counterexample gap on this finite induced subgraph is
\[
\boxed{
\frac{4t_0^{12}(1-t_0^4)^2}
{(1+3t_0^8)(1+4t_0^4+7t_0^8)}>0.
}
\tag{LC14}
\]
Only \(0<t_0<1\) is used. This is a finite cubic graph with uniform critical bond strength, not the full infinite critical lattice state.

## Conditional-spin mechanism

On \(K_{2,3}\), the endpoint spins are conditionally independent given \(\sigma_B\), and have the same conditional mean
\[
m(\sigma_B)=\tanh\bigl[J(\sigma_{b_1}+\sigma_{b_2}+\sigma_{b_3})\bigr].
\]
Its exact odd expansion is
\[
\boxed{
m(\sigma_B)
=\frac{t(1+t^2)}{1+3t^2}
(\sigma_{b_1}+\sigma_{b_2}+\sigma_{b_3})
-\frac{2t^3}{1+3t^2}
\sigma_{b_1}\sigma_{b_2}\sigma_{b_3}.
}
\tag{LC15}
\]
The cubic coefficient is nonzero for every \(t>0\). Every boundary spin configuration has positive probability, so this conditional mean is not in the linear span of the three individual boundary spins.

Let \(P_{\rm lin}\) be orthogonal projection in the finite Ising \(L^2\) space onto that linear span. Conditional independence and the covariance formula for linear projection give
\[
G_G(x,y)=\mathbb E m^2,
\qquad
R_{\mathrm{lin}}=\mathbb E(P_{\rm lin}m)^2,
\]
and consequently
\[
\Delta_BG_G(x,y)-R_{\mathrm{lin}}
=\mathbb E(m-P_{\rm lin}m)^2>0.
\tag{LC16}
\]
The cubic monomial is not asserted to be orthogonal to the individual spins under the interacting boundary law; the projection in (LC16) accounts for their actual Gram matrix. Adding this missing odd observable would capture the conditional mean in this example. No general nonlinear deletion theorem is asserted here.

## Scope and verification

The obstruction rules out the coefficient-one inequalities (LC3) as universal finite-ferromagnetic-graph principles, including the subclass of finite induced cubic subgraphs with every present bond at \(\beta_c\). It does not disprove the accepted unweighted deletion estimate (LC1), a replacement with a larger unspecified universal constant, a different nonlinear or squared-kernel capacity, or a theorem requiring additional full-lattice hypotheses. It makes no assertion that the same strict comparison fails for the prescribed full infinite critical state.

The exact algebra and cubic realization were independently reconstructed during development. The [independent actual-file review](linear-capacity-obstruction-review.md) passed the complete manuscript, equations (LC1)–(LC16), including the normalized current diagnostic, cubic embedding, and conditional projection mechanism. It also checked exact rational spin enumerations as supplementary verification. The endpoint convention and notation repairs were saved and reread. No numerical critical-temperature input, source retuning, navigation edit, or commit was used.
