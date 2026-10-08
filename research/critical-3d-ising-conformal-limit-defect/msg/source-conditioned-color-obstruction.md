# Source-conditioned allocation obstruction

Research date: 2026-10-08. Conditioning the original joint color model on a plus source connection need not preserve allocation FKG. On a homogeneous four-cycle, the two alternative interior routes become strictly negatively correlated. The calculation keeps the exact colored-source normalizer and extends to four independent nonnegative source weights on pendant branches, with a nonzero joint opposite-color expectation.

This rules out applying the allocation FKG or connected-block theorem after an arbitrary source-connection tilt. It does not contradict the original joint-color inequality or the more restricted admissible exploration theorem.

## Actual source law

In a finite free zero-field Ising ferromagnet, take two independent replicas and write \(\eta_v=1\) when their spins agree. Conditional on \(\eta\), the plus and minus colors are independent Ising models at doubled coupling on their induced graphs. Let \(A_{xy}^+\) be the event that \(x,y\) lie in the plus color and are connected in its FK configuration. Its mean is \(G(x,y)/2\).

Write \(\mu\) for the allocation marginal and

\[
f_{xy}(\eta)=\mathbb P(A_{xy}^+\mid\eta),\qquad
\mu_{xy}^+(d\eta)
=\frac{f_{xy}(\eta)\,\mu(d\eta)}{\mathbb E_\mu f_{xy}}.
\tag{1}
\]

Thus \(\mu_{xy}^+\) is exactly the allocation marginal of the original joint model conditioned on \(A_{xy}^+\), not an independently sampled color. Although \(f_{xy}\) is increasing, this tilt does not generally preserve FKG.

## Four-cycle calculation

Let the physical graph have edges

\[
au,\ ub,\ bv,\ va,
\]

all at coupling \(\beta>0\), and set

\[
t=\tanh\beta,\qquad C=\cosh(2\beta),\qquad
S=\sinh(2\beta).
\tag{2}
\]

The two source vertices \(a,b\) are opposite corners. Their exact correlation and plus-source probability are

\[
G(a,b)=\frac{2t^2}{1+t^4},\qquad
q:=\mathbb P(A_{ab}^+)=\frac{t^2}{1+t^4}>0.
\tag{3}
\]

The allocation weight before normalization is
\(Z_{G[A],2\beta}Z_{G[A^c],2\beta}\). Under the tilt (1), \(\eta_a=\eta_b=1\). The remaining unnormalized weights are

| \((\eta_u,\eta_v)\) | Allocation weight times \(f_{ab}\) |
| --- | --- |
| \((0,0)\) | \(0\) |
| \((1,0)\) | \(16S^2\) |
| \((0,1)\) | \(16S^2\) |
| \((1,1)\) | \(32S^2C^2\) |

For one occupied interior vertex, the plus graph is a two-edge path. Its partition function times the isolated minus-spin factor is \(16C^2\), and its endpoint correlation is \(\tanh^2(2\beta)\), giving \(16S^2\). When both interior vertices are occupied, the doubled-coupling four-cycle has partition function \(16C^4[1+\tanh^4(2\beta)]\) and opposite-corner correlation \(2\tanh^2(2\beta)/[1+\tanh^4(2\beta)]\), giving the last entry.

The physical single-replica partition function is
\(Z_\beta=16\cosh^4\beta(1+t^4)\). The sum of the table entries satisfies

\[
\frac{32S^2(1+C^2)}{Z_\beta^2}
=q,
\tag{4}
\]

in agreement with (3). Thus the normalized source-conditioned probabilities are exactly

\[
p_{00}=0,\qquad
p_{10}=p_{01}=\frac1{2(1+C^2)},\qquad
p_{11}=\frac{C^2}{1+C^2}.
\tag{5}
\]

In particular,

\[
\boxed{
\operatorname{Cov}_{\mu_{ab}^+}(\eta_u,\eta_v)
=p_{00}p_{11}-p_{10}p_{01}
=-\frac1{4(1+C^2)^2}<0.
}
\tag{6}
\]

The coordinate functions are increasing, so even positive association fails; the lattice condition fails by the same determinant. The failure remains after discarding the forced source coordinates \(a,b\). Nor does the original positive finite-energy interval survive: conditioned additionally on \(\eta_v=0\), the remaining bit \(\eta_u\) equals one with probability one.

The graph is an induced cubic-lattice square, for example

\[
a=(0,0,0),\quad u=(1,0,0),\quad
b=(1,1,0),\quad v=(0,1,0).
\tag{7}
\]

Every displayed inequality holds at \(\beta=\beta_c\), using only \(0<\beta_c<\infty\). This is a finite induced subgraph with critical bond strength, not the full infinite critical state.

## Conditional opposite-color failure

The failure also concerns actual colored two-point connection events, rather than only allocation coordinates. Attach one pendant edge \(uu'\) and one pendant edge \(vv'\), both with coupling \(\beta\), and set

\[
B_+=A_{u,u'}^+,\qquad B_-=A_{v,v'}^-.
\tag{7a}
\]

Integrating the two free leaves leaves the core law and the source normalizer \(q\) unchanged. Given the core, the two branch randomizations are independent, and their event probabilities are \(t\eta_u\) and \(t(1-\eta_v)\), respectively. This follows from the same one-edge color-and-FK calculation used below. Therefore

\[
\boxed{
\operatorname{Cov}(B_+,B_-\mid A_{ab}^+)
=-t^2\operatorname{Cov}_{\mu_{ab}^+}(\eta_u,\eta_v)
=\frac{t^2}{4(1+C^2)^2}>0.
}
\tag{7b}
\]

Thus opposite-color negative association itself fails after conditioning on a plus source connection. The source pair and the two tested pairs have six distinct endpoints. Taking \(u'=(2,0,0)\), \(v'=(0,2,0)\) in (7) gives an induced six-vertex cubic realization, again with every edge at \(\beta_c\) if desired.

## Four independently weighted branches

Attach disjoint finite pendant trees \(T_1,T_2,T_3,T_4\) to the core, with respective roots \(a,b,u,u\). The trees meet the core only at their roots and have no other mutual edge. The two trees rooted at \(u\) share only that root. Give their edges arbitrary positive finite couplings. Choose nonzero nonnegative weights \(w_i\) supported in \(T_i\) away from its root, and define

\[
\alpha_i
=\sum_{x\in T_i}w_i(x)
\prod_{e\in\operatorname{path}(x,\operatorname{root}(T_i))}
\tanh J_e>0.
\tag{8}
\]

All four source supports are disjoint. Integrating a free pendant tree multiplies the original Ising partition function by a factor independent of its root spin, so the core's original two-replica law is unchanged.

Given the complete core color configuration, a specified branch source connects to its root in the root's color with probability equal to the path product in (8). On a tree this follows edge by edge: conditional on the parent being in a specified color, the child has that color with probability \([1+\tanh^2J_e]/2\), and its FK edge opens with probability \(\tanh(2J_e)\). Their product is \(\tanh J_e\). Off-path branches integrate out. Different attached trees are conditionally independent.

Let \(Q_{12}^+\) and \(Q_{34}^-\) be the original weighted colored connection sums. Conditional expectation over the branches gives

\[
\begin{aligned}
\mathbb E(Q_{12}^+\mid\text{core})
&=\alpha_1\alpha_2 A_{ab}^+,\\
\mathbb E(Q_{34}^-\mid\text{core})
&=\alpha_3\alpha_4(1-\eta_u),\\
\mathbb E(Q_{12}^+Q_{34}^-\mid\text{core})
&=\left(\prod_{i=1}^4\alpha_i\right)
A_{ab}^+(1-\eta_u).
\end{aligned}
\tag{9}
\]

The core here includes its allocation and FK configurations. Each of the four branch source coordinates is summed independently. Therefore the core allocation marginal under the actual tilt by \(Q_{12}^+\) is exactly \(\mu_{ab}^+\), and the negative covariance (6) survives arbitrary choices of the first two nonnegative profiles.

The four-source interface is nondegenerate. Equations (3), (5), and (9) give

\[
\begin{aligned}
\mathbb E Q_{12}^+&=\alpha_1\alpha_2 q,\\
\mathbb E Q_{34}^-&=\tfrac12\alpha_3\alpha_4,\\
\mathbb E(Q_{12}^+Q_{34}^-)
&=\left(\prod_{i=1}^4\alpha_i\right)
\frac{q}{2(1+C^2)}>0.
\end{aligned}
\tag{10}
\]

Writing \(M_i=\sum_xw_i(x)\sigma_x\) and \(C_{ij}=\mathbb E(M_iM_j)\), the original exact normalization consequently gives

\[
\boxed{
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=1-\frac{\mathbb E(Q_{12}^+Q_{34}^-)}
{\mathbb E Q_{12}^+\,\mathbb E Q_{34}^-}
=\frac{C^2}{1+C^2}.
}
\tag{11}
\]

Thus the counterexample to source-conditioned FKG persists with four distinct source groups and genuine opposite-color coexistence. It does not rely on repeated microscopic source labels or a zero joint event.

There is an explicit induced cubic realization with four single-leaf source supports. Add to (7)

\[
x_1=(-1,0,0),\quad x_2=(1,2,0),\quad
x_3=(1,0,1),\quad x_4=(1,0,-1).
\tag{12}
\]

Their only incident edges in this eight-vertex induced graph are \(x_1a,x_2b,x_3u,x_4u\). Setting every edge coupling to \(\beta_c\) realizes (6) and (11) without coupling retuning. The general tree decoration proves algebraic preservation under independent source sums; it is not asserted to model fixed macroscopic three-dimensional smooth supports.

## Admissible history distinction

The primary exploration statement is [Alcalde López–Heeney–Lis, Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1): the permitted conditioning reveals allocation variables on \(S\) and plus-FK edges in \(H\subset E(S)\). In particular, an edge's endpoint allocation variables must already have been revealed. The source explicitly does not assert arbitrary monotonicity of the plus-FK marginal.

Conditioning only on a source connection forgets which alternative path realized it. The square calculation shows that this coarser event does not retain allocation FKG. An admissible exploration transcript, or a stopping transcript whose event is exactly a cylinder of such revealed data, is a different conditional law. Mixtures obtained by forgetting its route need not preserve association.

Any argument after the source tilt (1) must therefore justify its actual conditional inequalities separately. The original joint-color FKG, the valid conditional reveal formula, the [connected-cutset theorem](../work/opposite-color-cutset-control.md), and the primary admissible-history theorem remain unaffected. No lower estimate for the prescribed full-lattice critical scaling limit is obtained from this obstruction.

## Contribution

The coordinating contributor identified source conditioning as the conditional-law issue to test and suggested the pendant-edge opposite-color strengthening (7a)–(7b). Those contributions are distinct from an independent nonauthor review of the completed note.

The completed [nonauthor actual-file review](source-conditioned-color-obstruction-review.md) independently checked all twelve equations and (7a)–(7b), the original source normalizer, the four independently weighted branches, the induced cubic realizations, and the primary admissible-history distinction. The complete result passed without a mathematical correction.
