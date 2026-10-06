# Obstruction to quartic coercivity from positive slices

Date: 2026-10-06. The main result is an exact finite-dimensional obstruction to an algebraic proof strategy. It is not a counterexample to the desired Ising inverse-bubble inequality. A separate path example below rejects a different auxiliary estimate involving a whitened curvature matrix.

The complete argument is independently checked in [the quartic slice review](quartic-slice-review.md).

## Statement

Let \(G\) be a positive definite correlation matrix, let \(T\) be a fully symmetric tensor of order four, and retain the identities and inequalities

\[
T_{abii}=G_{ai}G_{bi},\qquad
T_{ab,\cdot,\cdot}\succeq0\quad\text{for every }a,b,
\qquad T_{abcd}\ge0.
\tag{1}
\]

For a nonnegative vector \(w\), write

\[
F=Gw,\qquad f_i=F_i^2,\qquad C=G\circ G,
\qquad \kappa=T(w,w,w,w).
\tag{2}
\]

Even if \(G\) is the two-point matrix of an actual finite zero-field ferromagnetic Ising model, conditions (1) imply no bound

\[
\kappa\ge c\,f^{\mathsf T}C^{-1}f
\tag{3}
\]

with a positive constant \(c\) independent of dimension. The counterfamily also satisfies positivity of the formal moment matrix through degree two.

For an actual Ising model, the intended tensor is

\[
T_{abcd}=-\frac12\left[
\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
-G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc}
\right].
\tag{4}
\]

The tensor constructed below is not shown to arise from (4). In particular, this note neither disproves (3) for actual Ising tensors nor proves a lower bound for the physical fourth defect. Its conclusion is that the retained algebraic information cannot supply that bound by itself.

## Construction

Fix an integer \(m\ge2\), put \(n=m^2\), and set

\[
g=\frac1m,\qquad
G_{ii}=1,\qquad G_{ij}=g\quad(i\ne j).
\tag{5}
\]

This matrix is positive definite: its eigenvalues are \(1-g\), with multiplicity \(n-1\), and \(1+(n-1)g\). It can also be realized as an actual Ising two-point matrix. On the complete graph with a common nonnegative coupling, permutation symmetry makes every off-diagonal correlation equal. This common correlation is continuous in the coupling, equals zero at coupling zero, and tends to one as the coupling tends to infinity. The intermediate value theorem therefore supplies a finite positive coupling with common correlation \(g\).

Define a fully symmetric tensor by its index multiplicities:

\[
\begin{aligned}
T_{iiii}&=1,\\
T_{iiij}&=g &&(i\ne j),\\
T_{iijj}&=g^2 &&(i\ne j),\\
T_{iijk}&=g^2 &&(i,j,k\text{ distinct}),\\
T_{ijkl}&=t &&(i,j,k,l\text{ distinct}),
\end{aligned}
\tag{6}
\]

where

\[
\begin{aligned}
t
&=\frac{2(n-2)g^3/(1+g)-g^2}{n-3}\\
&=\frac{2m^2-m-5}{m^2(m+1)(m^2-3)}.
\end{aligned}
\tag{7}
\]

For \(m\ge2\), both \(t>0\) and

\[
g^2-t
=\frac{(m-1)(m^2-2)}{m^2(m+1)(m^2-3)}>0.
\tag{8}
\]

Thus every tensor entry is nonnegative. The first four lines of (6) give \(T_{abii}=G_{ai}G_{bi}\) for every choice of indices, including all coincidences. They also give \(T_{iijj}=C_{ij}\).

## Slice positivity

When \(a=b\), the entire slice is the rank-one matrix

\[
T_{aa,\cdot,\cdot}=G_{\cdot a}G_{\cdot a}^{\mathsf T}.
\tag{9}
\]

Now fix \(a\ne b\), order these two coordinates first, and put \(k=n-2\). With \(\mathbf1_r\) denoting the all-one vector of length \(r\), the slice is

\[
T_{ab,\cdot,\cdot}
=\begin{pmatrix}
B&D\\
D^{\mathsf T}&E
\end{pmatrix},
\quad
B=\begin{pmatrix}g&g^2\\g^2&g\end{pmatrix},
\quad D=g^2\mathbf1_2\mathbf1_k^{\mathsf T},
\quad E=(g^2-t)I_k+t\mathbf1_k\mathbf1_k^{\mathsf T}.
\tag{10}
\]

The eigenvalues \(g-g^2\) and \(g+g^2\) of \(B\) are positive. Its Schur complement is

\[
E-D^{\mathsf T}B^{-1}D
=(g^2-t)I_k+
\left(t-\frac{2g^3}{1+g}\right)
\mathbf1_k\mathbf1_k^{\mathsf T}.
\tag{11}
\]

On the subspace perpendicular to \(\mathbf1_k\), the eigenvalue is \(g^2-t>0\). On \(\mathbf1_k\), it is

\[
g^2+(n-3)t-\frac{2(n-2)g^3}{1+g}=0
\tag{12}
\]

by (7). Hence every fixed-pair slice is positive semidefinite. Every contraction \(\sum_{a,b}u_av_bT_{ab,\cdot,\cdot}\) with \(u,v\ge0\) is consequently positive semidefinite as well.

## Vanishing coercivity ratio

Take \(w=\mathbf1_n\). The constant value of \(F_i\) is

\[
r=1+(n-1)g=\frac{m^2+m-1}{m}.
\tag{13}
\]

The matrix \(C\) has diagonal one and off-diagonal entries \(g^2\), so its constant-vector eigenvalue is

\[
1+(n-1)g^2=\frac{2m^2-1}{m^2}.
\]

It follows exactly that

\[
f^{\mathsf T}C^{-1}f
=\frac{nr^4}{1+(n-1)g^2}
=\frac{(m^2+m-1)^4}{2m^2-1}.
\tag{14}
\]

Counting ordered quadruples by their index multiplicities in (6) gives

\[
\begin{aligned}
\kappa
={}&n+4n(n-1)g+3n(n-1)g^2\\
&+6n(n-1)(n-2)g^2
+n(n-1)(n-2)(n-3)t\\
={}&(2m-1)(m^2+m-1)^2.
\end{aligned}
\tag{15}
\]

Therefore

\[
\frac{\kappa}{f^{\mathsf T}C^{-1}f}
=\frac{(2m^2-1)(2m-1)}{(m^2+m-1)^2}
\sim\frac4m\longrightarrow0.
\tag{16}
\]

For example, the entirely rational choice

\[
n=36,\quad g=\frac16,\quad t=\frac{61}{8316}
\]

gives

\[
\kappa=18491,\qquad
f^{\mathsf T}C^{-1}f=\frac{2825761}{71},\qquad
\frac{\kappa}{f^{\mathsf T}C^{-1}f}=\frac{781}{1681}<\frac12.
\tag{17}
\]

## Formal moment positivity

The obstruction persists after adding the usual positivity requirement for moments of polynomials of degree at most two. Define formal moments by spin-flip symmetry, \(L(1)=1\), \(L(\sigma_i\sigma_j)=G_{ij}\), and

\[
L(\sigma_a\sigma_b\sigma_c\sigma_d)
=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}-2T_{abcd}.
\tag{18}
\]

The repeated-index identities ensure compatibility with \(\sigma_i^2=1\). In particular, the formal fourth moment on four distinct indices is \(3g^2-2t\). No assertion that \(L\) extends to a probability law is needed or made.

Index the nonconstant even quadratic monomials by unordered pairs \(\{i,j\}\), \(i\ne j\). Their formal covariance matrix \(P\) has three types of entries:

\[
a=1-g^2\quad\text{on the diagonal},\qquad
b=g-g^2\quad\text{for one shared index},\qquad
c=2g^2-2t\quad\text{for disjoint pairs}.
\tag{19}
\]

Let \(A\) be the adjacency matrix on unordered pairs that have one shared index, and let \(J\) be the all-one matrix on these pairs. Then

\[
P=(a-c)I+(b-c)A+cJ.
\tag{20}
\]

For completeness, if \(R\) is the vertex-by-pair incidence matrix of the complete graph, then \(R^{\mathsf T}R=2I+A\) and \(RR^{\mathsf T}=(n-2)I+\mathbf1_n\mathbf1_n^{\mathsf T}\). Thus the eigenvalues of \(A\) are \(2(n-2)\) on constants, \(n-4\) on the \((n-1)\)-dimensional remaining incidence space, and \(-2\) on its orthogonal complement of dimension \(n(n-3)/2\).

Consequently the three eigenvalues of \(P\), in reverse order of those subspaces, are

\[
\begin{aligned}
a-2b+c
&=\frac{(m-1)(m^4-2m^2-1)}{m^2(m+1)(m^2-3)},\\
a+(n-4)b-(n-3)c
&=\frac{(m-1)^2(m^2+m-1)}{m^2(m+1)},\\
a+2(n-2)b+\frac{(n-2)(n-3)}2c
&=\frac{(m-1)(m^2+m-1)^2}{m^2(m+1)}.
\end{aligned}
\tag{21}
\]

All are positive for \(m\ge2\). Together with \(G\succ0\), this proves \(L(p^2)\ge0\) for every polynomial \(p\) of degree at most two: spin-flip symmetry separates the odd block \(G\), while centering the even quadratic monomials leaves the block \(P\) and the constant square. Formal degree-two moment positivity therefore does not restore a dimension-independent constant in (3).

## Separate obstruction to a Hilbert–Schmidt estimate

A different attempted route would bound the squared Hilbert–Schmidt norm of the whitened source-curvature matrix by the physical fourth defect. This fails uniformly over finite Ising graphs with arbitrary finite positive couplings, even on paths.

Take a path with vertices \(1,\ldots,n\), \(n\ge2\), and homogeneous coupling \(K_n\) chosen so that

\[
t_n=\tanh K_n=2^{-1/(n-1)},\qquad
G_{ij}=t_n^{|i-j|},\qquad s=G_{1n}=\frac12.
\tag{22}
\]

Use the actual Ising tensor (4), take \(M=\sigma_1+\sigma_n\), and define

\[
U_{ij}=-\frac12\operatorname{cum}(M,M,\sigma_i,\sigma_j),
\qquad H=G^{-1/2}UG^{-1/2},
\qquad \kappa=-\frac12\operatorname{cum}_4(M).
\tag{23}
\]

Write \(g_1=G e_1\) and \(g_n=G e_n\). The repeated-source terms in \(U\) are \(g_1g_1^{\mathsf T}\) and \(g_ng_n^{\mathsf T}\). For \(i\le j\), independence of the edge variables on a zero-field path gives

\[
\langle\sigma_1\sigma_n\sigma_i\sigma_j\rangle
=G_{1i}G_{jn},
\qquad G_{1j}G_{in}=sG_{ij}.
\]

These identities include coinciding indices. Substitution into (4) yields \(T_{1nij}=sG_{ij}\), and hence

\[
U=g_1g_1^{\mathsf T}+g_ng_n^{\mathsf T}+2sG.
\tag{24}
\]

Set \(v=G^{1/2}e_1\) and \(z=G^{1/2}e_n\). Then

\[
H=vv^{\mathsf T}+zz^{\mathsf T}+2sI,
\qquad \|v\|=\|z\|=1,
\qquad v^{\mathsf T}z=s.
\tag{25}
\]

The eigenvalues of \(H\) are \(1+3s\), \(1+s\), and \(2s\) with multiplicity \(n-2\). Meanwhile, \(\langle M^2\rangle=2(1+s)\) and \(\langle M^4\rangle=8(1+s)\), so

\[
\kappa=2+8s+6s^2=\frac{15}{2},
\qquad
\operatorname{Tr}(H^2)=\kappa+4(n-1)s^2=n+\frac{13}{2}.
\tag{26}
\]

Therefore \(\operatorname{Tr}(H^2)/\kappa=(2n+13)/15\to\infty\). In contrast to the abstract family above, this is an actual Ising computation. It refutes only a universal estimate \(\operatorname{Tr}(H^2)\le A\kappa\) over this class. The couplings \(K_n=\operatorname{arctanh}(t_n)\) grow with \(n\); this example does not refute such an estimate restricted to uniformly bounded couplings or to the cubic critical model, and it does not refute (3).

## Scope

The main construction retains full tensor symmetry, entrywise nonnegativity, every repeated-index identity, positivity of every fixed-pair slice and its nonnegative source contractions, an actual-Ising-realizable two-point matrix, and positivity of the formal degree-two moment matrix. It does not identify the tensor with the four-point function of that Ising model. Any proof of the desired actual Ising coercivity must use additional structure beyond the properties retained here. The separate path computation excludes a uniform Hilbert–Schmidt shortcut when couplings can grow. Neither result supplies a cubic-lattice statement, a fixed-coupling counterexample, or a conclusion about the original scaling-limit problem.

The later [cooled block hierarchy](critical-block-hierarchy.md), with [independent review](critical-block-hierarchy-review.md), gives a distinct obstruction using actual finite Ising fourth tensors. Its uniform-source ratios approach \(1/3\), excluding every proposed general-graph coefficient above \(1/3\). It does not make those actual ratios vanish or exclude a smaller positive coefficient. The abstract construction here still rules out obtaining any such coefficient from the retained tensor properties alone.
