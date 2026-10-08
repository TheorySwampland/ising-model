# Review of the linear capacity obstruction

Review date: 2026-10-08. The complete actual source [linear-capacity-obstruction.md](linear-capacity-obstruction.md), including equations (LC1)–(LC16), was read and independently checked. **Verdict: pass.** The three proposed coefficient-one capacity bounds are disproved by the stated finite ferromagnetic example. The current normalization, induced cubic realization, and conditional-spin explanation are correct. No mathematical correction is required.

The source now explicitly assumes \(B\subseteq V(G)\) and \(x,y\in V(G)\setminus B\) before defining the deletion loss. That endpoint clarification was requested during review, saved by the source author, and verified in the actual file. The source author also repaired seven carriage-return bytes in the linear-bound notation to literal LaTeX `R_{\mathrm{lin}}`. All seven repaired occurrences in (LC7)–(LC11) and (LC16) were reread, and a byte-level scan found no unexpected control character. Both corrections are resolved; neither changed the mathematics.

## Exact finite computation

Equation (LC1) is the previously accepted unweighted deletion estimate. Its linked source retains the one-pair current normalizer and derives the bound by complete-component clearing and an ordinary union bound; the present obstruction does not alter that input.

For the \(K_{2,3}\) example, summing the three intermediate spins gives
\[
p:=P(\sigma_x=\sigma_y)
=\frac{\cosh^3(2J)}{1+\cosh^3(2J)}
=\frac{(1+q)^3}{2(1+3q^2)},\qquad q=\tanh^2J.
\]
Consequently \(a=2p-1\), \(g=p\tanh(2J)\), and \(h=p\tanh^2(2J)\), which reproduce (LC4)–(LC5). Deleting all three intermediate vertices makes the two endpoint spins independent and centered, so the deletion loss equals \(a\).

The covariance matrix has eigenvalues \(1-h\) and \(1+2h\), with the positive formulas printed in the source. Hence the equilibrium vector and capacity in (LC6) are correct. The two endpoint covariance vectors are both \(g\mathbf1\), so each of the three distinct expressions in (LC3) equals \(3g^2/(1+2h)\) in this example. Their agreement here does not identify them on a general graph.

The gap calculation reduces to the polynomial identity
\[
(3+q^2)(1+4q+7q^2)-3(1+q)^4
=4q^2(1-q)^2.
\]
Multiplication by \(q/[(1+3q^2)(1+4q+7q^2)]\) proves (LC8), strictly for every \(0<q<1\). Exact rational enumeration of the five-spin measure independently confirms every value in (LC9), including \(a=637/988\), \(R_{\rm lin}=625/988\), and gap \(3/247\). The equilibrium weights are all \(19/39>0\), so this obstruction persists without any negative weight.

## Current normalization

For the product of the pair-sourced and vacuum current laws, switching gives the unnormalized identity
\[
Z_G^{xy}Z_G^\varnothing\,
\mathbf P_G^{xy,\varnothing}(b\in C)
=Z_G^{xb}Z_G^{yb}.
\]
Dividing by \((Z_G^\varnothing)^2\) yields exactly (LC10), including its factor \(G_G(x,y)\). The switched source paths both pass through \(b\), making the corresponding connection event automatic.

The component containing the two odd vertices of a pair-sourced current connects \(x\) and \(y\). Since \(B\) separates them, the union component hits \(B\) in every sample. Equation (LC11) is therefore a valid direct contradiction to equilibrium-weighted occupation majorizing this hitting indicator: its expected value is \(R_{\rm lin}/a<1\), or exactly \(625/637\) at \(t=1/2\). This conclusion uses no assumption of positive association for current connectivity. It rules out the proposed charging step, not component clearing itself.

## Cubic realization

The eleven listed vertices are distinct. Along each of the three branches, consecutive vertices have lattice distance one. Vertices belonging to different branch interiors have \(\ell^1\) distance at least two; the endpoints have distance two, and their only neighbors in the listed set are the stated three initial or terminal vertices. Thus the induced graph has exactly the twelve edges in (LC12).

For retained spins \(s,t\), integrating one degree-two spin gives
\[
\sum_{u=\pm1}e^{J_0u(s+t)}=2\cosh[J_0(s+t)].
\]
The ratio of its equal-spin and opposite-spin values is \(\cosh(2J_0)=e^{2J_{\rm eff}}\). This proves both formulas in (LC13), particularly \(\tanh J_{\rm eff}=\tanh^2J_0\). The six eliminated vertices are distinct and each has exactly its two intended neighbors, so the retained five-spin marginal is precisely the claimed \(K_{2,3}\) measure.

Deleting the three middle vertices in the original graph separates it into two four-vertex stars. Thus the deleted endpoint correlation vanishes before as well as after decimation. Substitution \(t=t_0^2\) into (LC8) gives (LC14), with the correct powers \(t_0^{12}\), \(t_0^4\), and \(t_0^8\).

As an additional exact check, enumeration of all \(2^{11}\) spin configurations at original bond tangent \(t_0=1/2\) reproduces the three retained-spin correlations with effective tangent \(t=1/4\) and gives gap \(75/112924>0\). This finite arithmetic check supplements the proof for every finite positive \(J_0\); no numerical value of \(\beta_c\) is needed.

## Conditional-spin mechanism

Conditional on the three intermediate spins, the two endpoint spins are independent and share the conditional mean \(m\). Evaluating \(m\) when the spin sum is \(3\) or \(1\), then using oddness, verifies the two coefficients in (LC15). The cubic coefficient is nonzero for \(t>0\). All eight boundary configurations have positive probability at finite coupling, and the cubic monomial is linearly independent of the three individual spins as a function on those configurations. Therefore \(m\) lies outside their linear span.

The covariance vector of \(m\) with the individual boundary spins is \(g\mathbf1\), and their Gram matrix is \(C_B\). Orthogonal projection consequently has squared norm \(3g^2/(1+2h)\). Conditional independence gives \(G_G(x,y)=\mathbb E m^2\). Pythagoras proves (LC16), including strict positivity. The source correctly avoids treating the raw cubic monomial as orthogonal under the interacting boundary law.

## Scope

The conclusion applies to the three coefficient-one candidates in (LC3) as universal finite-graph statements. The induced eleven-vertex construction also invalidates them on the subclass of finite cubic subgraphs with uniform bond strength \(\beta_c\). Such a graph is not the full infinite critical lattice state. The manuscript makes that distinction explicitly and does not claim a counterexample in the prescribed infinite state.

The obstruction does not exclude a larger universal prefactor, a different kernel, a nonlinear capacity, or an additional full-lattice hypothesis. Capturing the missing odd observable in this example is not presented as a general nonlinear deletion theorem. These limitations are appropriately stated.

Only this review file was authored for the audit. No source, navigation, or commit change was made by the reviewer.
