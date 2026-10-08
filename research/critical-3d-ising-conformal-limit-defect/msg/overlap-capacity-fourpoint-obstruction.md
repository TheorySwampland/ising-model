# Squared-overlap capacity obstruction for four sources

Research date: 2026-10-08. A two-pivot inverse-covariance replacement for the single-pivot four-point lower bound fails on an induced fourteen-vertex cubic graph, at every positive finite uniform coupling, including \(\beta_c\). Four separate pendant source groups preserve the failure with independently summed nonnegative weights and the original source normalization.

This concerns the squared spin kernel arising from the actual replica allocation covariance. It is distinct from the ordinary-spin vertex-deletion projection obstruction. It excludes the coefficient-one replacement stated below, without excluding every smaller universal coefficient, a nonlinear block formula, or an estimate using additional full-lattice critical geometry.

## Candidate and physical normalization

In a finite free zero-field ferromagnet, let \(M_i=\sum_xw_i(x)\sigma_x\), \(w_i\ge0\), and take a pivot set \(B\) disjoint from the source supports. Write

\[
K_B(u,v)=G(u,v)^2,\qquad
v_u=\mathbb E(M_1\sigma_u)\mathbb E(M_2\sigma_u),\qquad
w_u=\mathbb E(M_3\sigma_u)\mathbb E(M_4\sigma_u).
\tag{1}
\]

When \(K_B\) is invertible, the tempting extension is

\[
\boxed{\ -\kappa(M_1,M_2,M_3,M_4)
\ \stackrel{?}{\ge}\ 2v^{\mathsf T}K_B^{-1}w.\ }
\tag{2}
\]

For a singleton \(B\), this is exactly the accepted single-pivot lower bound. Inverting the full matrix would remove the most immediate duplication in an unconditional sum of pivots, but that alone does not make (2) valid.

The normalization in (2) is forced by the original joint-color interface. Let \(\eta_u=\mathbf1_{\{\sigma_u=\widetilde\sigma_u\}}\) for two independent replicas, and let

\[
F=\mathbb E(Q_{12}^+\mid\eta),\qquad
H=-\mathbb E(Q_{34}^-\mid\eta).
\]

Direct replica expansion gives

\[
\operatorname{Cov}(F,H)=-\kappa(M_1,M_2,M_3,M_4)/8,\qquad
\operatorname{Cov}(\eta_u,\eta_v)=K_B(u,v)/4,
\]
\[
\operatorname{Cov}(F,\eta_u)=v_u/4,\qquad
\operatorname{Cov}(H,\eta_u)=w_u/4.
\tag{3}
\]

Thus the right side of (2), divided by eight, is the covariance of the two orthogonal projections onto the centered linear span of \((\eta_u)_{u\in B}\). Conditional FKG controls the complete conditional expectations given \(\eta_B\); it does not assert that the covariance left after this linear projection is nonnegative. The accepted [block allocation formula](../work/allocation-collective-lower.md) retains the even conditional correction.

## Induced cubic graph

Let

\[
a=(0,0,0),\quad b=(0,0,2),\qquad
u_1=(1,0,0),\ u_2=(-1,0,0),\
u_3=(0,1,0),\ u_4=(0,-1,0).
\]

Take the induced nearest-neighbor graph on

\[
V_0=\{a,b\}\cup
\{u_i+(0,0,z):1\le i\le4,\ z=0,1,2\},
\qquad x_i=u_i+(0,0,1).
\tag{4}
\]

There are fourteen vertices. Its four branches are

\[
a,\ u_i,\ x_i,\ u_i+(0,0,2),\ b.
\]

Different columns have horizontal Manhattan distance two, so there are no edges between them. The two center vertices are not adjacent. These four length-four branches are therefore the complete induced graph. Assign coupling \(\beta\in(0,\infty)\) to every edge and use free boundary.

Integrate the eight degree-two vertices other than \(a,b,x_1,\ldots,x_4\). For one such vertex,

\[
\sum_{\tau=\pm1}e^{\beta(\sigma\tau+\tau\sigma')}
=C_\beta e^{\lambda\sigma\sigma'},\qquad
C_\beta=2\sqrt{\cosh(2\beta)},\qquad
\tanh\lambda=\tanh^2\beta.
\tag{5}
\]

The retained six-spin law is exactly the ferromagnetic \(K_{2,4}\) model with each coupling equal to \(\lambda\), and \(B=\{a,b\}\). All eliminated factors are constant in the retained spins. In particular the original partition function is

\[
Z_0=C_\beta^8\,32\,[1+\cosh^4(2\lambda)].
\tag{6}
\]

No change to a coupling of the original cubic graph is made; \(\lambda\) is only the exact result of summing its internal spins.

## Exact four-point comparison

Set

\[
s=\tanh(2\lambda),\qquad
q=\frac{\cosh^4(2\lambda)}{1+\cosh^4(2\lambda)},\qquad
h=2q-1,\qquad
D=2q^2-2q+1=\frac{1+h^2}{2}.
\tag{7}
\]

Here \(q=\mathbb P(\sigma_a=\sigma_b)\), \(1/2<q<1\), and \(0<h,s<1\). Given \(\sigma_a,\sigma_b\), the four \(\sigma_{x_i}\) are independent. Their common conditional mean is \(s\sigma_a\) when the pivots agree, and zero when they disagree. Consequently, for distinct \(i,j\),

\[
G(x_i,x_j)=qs^2,\qquad
G(x_i,a)=G(x_i,b)=qs,\qquad G(a,b)=h,
\]
\[
\mathbb E(\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4})
=qs^4,\qquad
-U_4(x_1,x_2,x_3,x_4)=q(3q-1)s^4.
\tag{8}
\]

For these four distinct source sites, the matrix and vectors in (1) are

\[
K_B=\begin{pmatrix}1&h^2\\h^2&1\end{pmatrix},\qquad
v=w=q^2s^2\binom11.
\]

Its determinant \(1-h^4\) is strictly positive, and

\[
2v^{\mathsf T}K_B^{-1}w=\frac{2q^4s^4}{D}.
\tag{9}
\]

Subtracting the actual negative cumulant gives the strict positive excess

\[
\boxed{
2v^{\mathsf T}K_B^{-1}w-[-U_4(x_1,x_2,x_3,x_4)]
=\frac{q(1-q)(2q-1)^2s^4}{D}>0.
}
\tag{10}
\]

Indeed
\((3q-1)D-2q^3=(q-1)(2q-1)^2\).
This disproves (2) on the stated induced cubic graph. It applies in particular at its unchanged uniform coupling \(\beta=\beta_c\).

The original normalized deficit and the proposed normalized lower expression are respectively

\[
\frac{-U_4}{2G(x_1,x_2)G(x_3,x_4)}
=\frac{3q-1}{2q},\qquad
\frac{v^{\mathsf T}K_B^{-1}w}
{G(x_1,x_2)G(x_3,x_4)}
=\frac{q^2}{D}.
\tag{11}
\]

Their difference is
\((1-q)(2q-1)^2/(2qD)>0\).
Thus the discrepancy is not caused by replacing the physical pair normalizers or by dropping a source weight.

## Missing nonlinear information

The two-pivot even correction is already recorded in [the dense allocation note, equation (7)](../work/allocation-dense-model.md), and its mixed four-profile conditional formula appears there in equation (14). That note also gives an earlier repeated-profile obstruction to discarding the correction. The present contribution is the counterexample with four distinct source groups on an induced cubic graph at unchanged uniform coupling, including \(\beta_c\); the conditional decomposition itself is not a new general formula.

The excess in (10) is the explicit even-overlap correction. This can be seen inside the same two-replica model, without conditioning on a source connection. Put

\[
\xi_a=2\eta_a-1,\quad \xi_b=2\eta_b-1,\qquad
g=qs^2,\quad r=qs,\quad
T=\operatorname{Cov}(\sigma_{x_1}\sigma_{x_2},\sigma_a\sigma_b)
=2q(1-q)s^2.
\]

Relative to the uniform law \(\nu\) on \(\{\pm1\}^2\), the overlap density is \(P=1+h^2\xi_a\xi_b\). For the point-source functions \(F,H\) in (3), direct two-replica expansion gives

\[
\begin{aligned}
\mathbb E(F\mid\xi_a,\xi_b)-g/2&=L+E,\\
\mathbb E(H\mid\xi_a,\xi_b)+g/2&=L-E,
\end{aligned}
\]
\[
L=\frac{r^2(\xi_a+\xi_b)}{2(1+h^2)},\qquad
E=\frac{hT}{2(1-h^4)}(\xi_a\xi_b-h^2).
\tag{12}
\]

For example, before simplifying, the odd and even numerators are
\(r^2(\xi_a+\xi_b)\) and \(hT\xi_a\xi_b\), each divided by \(2P\). The first is supported on \(\xi_a\xi_b=1\); the second simplifies by
\(\xi_a\xi_b/P=(\xi_a\xi_b-h^2)/(1-h^4)\).

Global interchange of the two allocation colors sends \((\xi_a,\xi_b)\) to \((-\xi_a,-\xi_b)\). Thus \(L\) and \(E\) are orthogonal, with both centered. The first is the full linear projection in (3). Computing both variances from (12), and substituting (8), gives

\[
-U_4=8[\operatorname{Var}(L)-\operatorname{Var}(E)],
\qquad
8\operatorname{Var}(L)=2v^{\mathsf T}K_B^{-1}w,
\]
\[
8\operatorname{Var}(E)
=\frac{2h^2T^2}{1-h^4}
=\frac{q(1-q)(2q-1)^2s^4}{D}>0.
\tag{13}
\]

The full conditional-block certificate is exact here. The failure is precisely the loss of its nonlinear even term when only the inverse covariance of the individual allocation bits is kept.

## Four independently weighted source groups

Attach to each \(x_i\) a separate pendant tree meeting the core only at \(x_i\). Put nonnegative weights \(w_i\), not identically zero, on that tree, allowing weight at its attachment vertex, and set \(M_i=\sum_z w_i(z)\sigma_z\). The four source supports are disjoint and avoid \(B\).

Summing each tree at fixed attachment spin contributes a constant independent of that spin. Thus it leaves the retained core law unchanged. Conditional on the core, the four trees are independent, and

\[
\mathbb E(M_i\mid\text{core})=\alpha_i\sigma_{x_i},\qquad
\alpha_i=\sum_z w_i(z)
\prod_{e\in[x_i,z]}\tanh J_e>0.
\tag{14}
\]

The path is the unique tree path; its empty product at \(x_i\) is one. It follows that

\[
\begin{aligned}
\mathbb E(M_iM_j)&=\alpha_i\alpha_j\,qs^2\quad(i\ne j),\\
\mathbb E(M_i\sigma_a)&=\mathbb E(M_i\sigma_b)=\alpha_i qs,\\
-\kappa(M_1,M_2,M_3,M_4)
&=\left(\prod_{i=1}^4\alpha_i\right)q(3q-1)s^4.
\end{aligned}
\tag{15}
\]

The capacity expression in (9) and its positive excess (10) are multiplied by exactly the same product \(\prod_i\alpha_i\). Both normalized expressions in (11) are unchanged. Every weight in every source group is summed independently, and arbitrary field-normalization multipliers cancel.

There is an explicit induced cubic realization with unchanged uniform coupling \(\beta\): attach finite outward rays \(x_i+n u_i\), \(n=1,\ldots,\ell_i\). Different rays have no edges between them and meet the core only at their own attachment vertex. Along such a ray, (14) reads
\(\alpha_i=\sum_{n=0}^{\ell_i}w_i(x_i+n u_i)(\tanh\beta)^n\).
This gives independently weighted source groups of arbitrary finite sizes at the original critical coupling.

## Scope and review

The example rules out the natural coefficient-one lower bound (2), including its normalized version and its independent positive four-source extension. It does not rule out a smaller universal coefficient multiplying the same quadratic expression, prove a capacity scaling exponent, or invalidate the full nonlinear conditional-block bound. The finite cubic graph and its pendant extensions are not the full homogeneous critical lattice; no counterexample to a statement restricted to that lattice or its prescribed smooth continuum limit is asserted.

The coordinating contributor checked the six-spin calculation, induced cubic embedding, strict excess, and source-group extension before this note was written. That is a contributor check. The completed [nonauthor actual-file review](overlap-capacity-fourpoint-obstruction-review.md) passed all fifteen equations, including the physical partition normalizer, nonlinear correction, and weighted cubic realization, without a mathematical correction.
