# Independent review of the squared-overlap obstruction

Research date: 2026-10-08. This nonauthor review read the complete actual [source note](overlap-capacity-fourpoint-obstruction.md), equations (1)–(15). The reviewer did not contribute its example, inverse-kernel calculation, or nonlinear correction. The result passes without a mathematical correction.

## Original normalization

The replica expansion in (3) has the stated factors. The allocation-bit covariance matrix is \(K_B/4\), while the two vectors of covariances with the increasing observables \(F,H\) are \(v/4,w/4\). Their linear-projection covariance is therefore \(v^{\mathsf T}K_B^{-1}w/4\). Multiplication by eight gives exactly the candidate \(2v^{\mathsf T}K_B^{-1}w\) in (2). The singleton case reduces to the accepted four-leg star lower bound.

This is a mixed covariance of two linear projections, not a consequence of variance positivity. Conditional FKG controls the covariance of the complete conditional expectations and leaves no license to discard their nonlinear even contribution. The distinction made in the source is correct.

## Cubic graph and retained law

The four columns in (4) have mutual horizontal Manhattan distance two, so no edges run between them. The center vertices \(a,b\) have vertical distance two and are not adjacent. Their only neighbors in the displayed vertex set are the four column endpoints in their respective planes. Thus the graph is precisely the four length-four branches, with fourteen vertices and sixteen edges.

There are eight eliminated degree-two vertices. The identity (5) gives \(C_\beta e^\lambda=2\cosh(2\beta)\) and \(C_\beta e^{-\lambda}=2\), so \(C_\beta=2\sqrt{\cosh(2\beta)}\) and \(\tanh\lambda=\tanh^2\beta\). Every eliminated factor is independent of the retained spins.

In the resulting \(K_{2,4}\) graph, each of the two equal-pivot configurations contributes \(16\cosh^4(2\lambda)\), while each unequal configuration contributes \(16\). Hence its partition function is \(32[1+\cosh^4(2\lambda)]\); including the eight factors gives exactly (6). This verifies the physical partition normalization as well as the marginal law.

## Strict excess

Given the two pivots, the four retained source spins are independent, with conditional means as stated in the source. This yields all correlations and the four-spin moment in (8). In particular, the four distinct source labels give
\(-U_4=q(3q-1)s^4\), without a diagonal source term.

For \(K_B\), the constant vector has eigenvalue \(1+h^2=2D\), and the other eigenvalue is \(1-h^2>0\). Therefore
\(2v^{\mathsf T}K_B^{-1}w=2q^4s^4/D\). The polynomial identity
\((3q-1)D-2q^3=(q-1)(2q-1)^2\) gives the excess in (10), strictly positive for every positive finite coupling.

Dividing by the original pair product gives the two expressions in (11). Their positive difference is exactly \((1-q)(2q-1)^2/(2qD)\). No changed source law, missing field multiplier, or replacement of the physical pair normalizers contributes to the failure.

## Even conditional correction

The overlap-sign law on the two pivots has density \(P=1+h^2\xi_a\xi_b\) relative to uniform measure. In the two-replica expansion, the odd coefficients of the centered plus-pair conditional mean are \(r^2(\xi_a+\xi_b)/(2P)\). Its even coefficient is \(hT\xi_a\xi_b/(2P)\), because centering subtracts the term \(gh^2\xi_a\xi_b/(2P)\). The minus-pair expression has the same odd part and the opposite even part.

Since \(\xi_a+\xi_b\) vanishes when \(\xi_a\xi_b=-1\), its denominator reduces to \(1+h^2\). The identity
\(\xi_a\xi_b/P=(\xi_a\xi_b-h^2)/(1-h^4)\) gives precisely \(L,E\) in (12). Both are centered. Global color interchange makes \(L\) odd and \(E\) even, so they are orthogonal under the actual overlap law.

Directly,
\[
\operatorname{Var}(L)=\frac{r^4}{2(1+h^2)},\qquad
\operatorname{Var}(E)=\frac{h^2T^2}{4(1-h^4)}.
\]
Using \(T=2q(1-q)s^2\), \(1-h^2=4q(1-q)\), and \(1+h^2=2D\) proves all equalities in (13). In particular, eight times the even variance is exactly the positive excess already calculated in (10).

The complete conditional-block certificate is consequently exact in this example, as the source states. This is a special feature of the example, not a generic equality substituted for the usual conditional-FKG lower bound. The computation uses original retained spin moments and makes no claim that decimation preserves the full auxiliary FK configuration.

## Independent source weight and scope

Each pendant tree contributes a partition factor independent of its attachment spin. Given the retained core, the four trees are independent and their source means are exactly \(\alpha_i\sigma_{x_i}\). Pair moments between different groups, their correlations with either pivot, and the four-linear cumulant therefore acquire precisely the factors in (15). The inverse-kernel expression and its excess acquire the same product \(\prod_i\alpha_i\); the normalized expressions remain unchanged.

The four source supports are disjoint and avoid the pivots, even when weight is allowed at an attachment vertex. The stated outward rays have no edges to another ray or to a different core vertex: their first new vertices are already at Manhattan distance at least two from every such vertex. Thus arbitrary finite weighted source groups can be realized on induced cubic graphs with every original bond still at the same \(\beta\), including \(\beta_c\).

The result refutes the displayed coefficient-one replacement and its correctly normalized four-source extension. The note explicitly leaves smaller universal coefficients, nonlinear corrections, and additional full-lattice critical hypotheses open. Its finite graphs and rays are not identified with the prescribed infinite critical state or macroscopic smooth-test geometry.

All equations, constants, embeddings, and stated limitations pass. No numerical experiment or additional external result was needed for this review.

The final source was subsequently reread after its prior-work qualification was added. It now explicitly credits the existing two-pivot even correction and mixed four-profile formula in the dense allocation note, and limits its stated contribution to the four-distinct-source counterexample on an induced cubic graph at unchanged uniform coupling. This qualification changes no equation or conclusion audited above.

## Scope pointer transfer

The exact saved diff in [allocation-dense-model.md](../work/allocation-dense-model.md) was inspected against this completed review. It adds one pointer paragraph in the scope-and-review section and no proof change. The paragraph correctly specifies the coefficient-one inverse-\(K_B\) claim with \(K_B(u,v)=G(u,v)^2\), four distinct positive source groups, an induced finite cubic graph at unchanged uniform coupling including \(\beta_c\), and the retained independent source sums and original pair normalizers. It credits the already recorded even correction in (7) and (14), limits the added scope to the distinct-group cubic realization, and leaves smaller coefficients and full-critical-lattice bounds unresolved. The transfer passes without correction.
