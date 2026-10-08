# Free cylinder spin bound

Research date: 2026-10-08.

For a free nearest-neighbor cylinder with a finite transverse section of cardinality \(m\), the three-dimensional homogeneous critical spin bound and the vertex form of Simon's inequality give a longitudinal decay scale at most \(O(m)\). Keeping the inverse-distance prefactor before the exponential tail yields a weighted square sum of order \(\log(m+1)\), uniformly in the transverse endpoints. The temperature throughout is the bulk critical inverse temperature \(\beta_c\).

## Statement

Let \(W\subset\mathbb Z^2\) be finite and nonempty, set \(m=|W|\), and let \(H_W=W\times\mathbb Z\) carry the induced nearest-neighbor Ising interactions \(\beta_c\), zero external field, and free lateral boundary. Write \(G_W(x,y)\) for the two-point function obtained by exhausting \(H_W\) with finite free cylinders, and put

\[
g_W(n)=\max_{a,b\in W}
G_W\bigl((a,0),(b,n)\bigr),
\qquad n\ge0.
\tag{1}
\]

Let \(K=K_{\rm IR}\ge1\) be the fixed bulk constant from [critical-modulus.md, equation (2)](../work/critical-modulus.md), so that

\[
G_c(x-y)\le\frac{K}{1\vee\|x-y\|_\infty}.
\tag{2}
\]

Define

\[
L=\lceil2Km\rceil\ge2,
\qquad \theta=\frac{Km}{L}\le\frac12.
\tag{3}
\]

Then

\[
g_W(0)=1,
\qquad
g_W(n)\le\min\!\left\{1,\frac Kn\right\}
\quad(n\ge1),
\tag{4}
\]

and

\[
\boxed{\quad
g_W(n)\le\frac KL\,
\theta^{\lfloor n/L\rfloor-1}
\le\frac KL\,2^{1-\lfloor n/L\rfloor},
\qquad n\ge L.
\quad}
\tag{5}
\]

Writing \(H_j=\sum_{k=1}^j k^{-1}\), the resulting moment estimates are

\[
\boxed{\quad
\sum_{n\ge1}n\,g_W(n)^2
\le K^2\left(H_{L-1}+\frac{28}{9}\right)
=O_K\!\bigl(\log(m+1)\bigr),
\quad}
\tag{6}
\]

and

\[
\boxed{\quad
\sum_{n\ge0}(n+1)g_W(n)^2
\le1+K^2\left(H_{L-1}+\frac{\pi^2}{6}+\frac{28}{9}\right)
\le1+K^2(\log L+6)
=O_K\!\bigl(\log(m+1)\bigr).
\quad}
\tag{7}
\]

All constants are independent of the shape, diameter, and connectedness of \(W\). In particular, if \(|W|\le C_0(R+1)^p\) with fixed \(C_0,p\), the right sides of (6)–(7) are \(O(\log(R+2))\).

## Separator inequality

On a finite zero-field ferromagnetic graph, let \(x,y\) be distinct vertices and let \(S\) be a vertex set meeting every path from \(x\) to \(y\). The vertex Simon inequality is

\[
G(x,y)\le\sum_{z\in S}G(x,z)G(z,y).
\tag{8}
\]

A directly applicable primary statement is Marcin Lis, [On boundary correlations in planar Ashkin–Teller models, arXiv:2009.12131v2](https://arxiv.org/pdf/2009.12131v2), Proposition 18, pp. 23–24, specialized to \(U_e=0\), \(J_e\ge0\). The proposition explicitly concerns arbitrary finite graphs; planarity is not required. The normalization in that paper's equation (1) becomes two independent Ising copies with exponent \(\sum_eJ_e\sigma_i\sigma_j\). The same vertex inequality appears in the abstract of Elliott H. Lieb, [A refinement of Simon's correlation inequality](https://doi.org/10.1007/BF01982712), *Communications in Mathematical Physics* **77** (1980), 127–135. Only (8), with both correlations on the full finite graph, is used here.

For completeness, the Ising proof is short. For nonnegative couplings \(J\), set

\[
w(\mathbf n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A^{\rm cur}=\sum_{\partial\mathbf n=A}w(\mathbf n),
\qquad
G(x,y)=\frac{Z_{\{x,y\}}^{\rm cur}}{Z_\varnothing^{\rm cur}}.
\]

If \(G(x,y)=0\), (8) is immediate. Otherwise take independent currents with source sets \(\{x,y\}\) and \(\varnothing\), normalized by \(Z_{\{x,y\}}^{\rm cur}Z_\varnothing^{\rm cur}\). The switching lemma gives

\[
G(x,z)G(z,y)
=G(x,y)\,
\mathbb P^{\{x,y\},\varnothing}
\!\left(x\longleftrightarrow z
\text{ in }\mathbf n_1+\mathbf n_2\right).
\tag{9}
\]

The component of \(x\) in \(\mathbf n_1\) contains \(y\), since these are its only possible odd-degree vertices. Its path from \(x\) to \(y\) meets \(S\). Therefore at least one indicator in the sum of the events in (9) equals one for every current pair. Summing (9) proves (8). The case \(z=x\) or \(z=y\) uses \(\sigma_z^2=1\) and gives the same identity.

## Cylinder iteration

The finite free-cylinder two-point functions are nondecreasing under enlarging the cylinder, by ferromagnetic monotonicity. Their limits exist, are independent of the exhaustion, and are invariant under longitudinal translations. Completing a finite free cylinder to the homogeneous critical lattice only increases its two-point functions. Taking limits gives

\[
0\le G_W(x,y)\le G_c(x-y),
\tag{10}
\]

and hence (4).

Fix \(n\ge L\), \(a,b\in W\), and finite free cylinders containing the levels \(0,L,n\). The vertex set \(W\times\{L\}\) meets every path from \((a,0)\) to \((b,n)\), including the case \(n=L\). Apply (8) and then take the free-volume limit:

\[
\begin{aligned}
G_W\bigl((a,0),(b,n)\bigr)
&\le\sum_{c\in W}
G_W\bigl((a,0),(c,L)\bigr)
G_W\bigl((c,L),(b,n)\bigr)\\
&\le\frac{Km}{L}\,g_W(n-L).
\end{aligned}
\tag{11}
\]

There are exactly \(m\) possible separator vertices. The first factor in each summand is at most \(K/L\) by (10), and the second is at most \(g_W(n-L)\) by longitudinal translation invariance. Thus

\[
g_W(n)\le\theta g_W(n-L),\qquad n\ge L.
\tag{12}
\]

For \(q=\lfloor n/L\rfloor\ge1\), iterate (12) only \(q-1\) times, leaving

\[
r=n-(q-1)L\in[L,2L).
\]

The remaining factor satisfies \(g_W(r)\le K/r\le K/L\). This proves (5). Keeping this final inverse-distance estimate is what makes the weighted square sum logarithmic.

## Moment calculation

For \(1\le n<L\), (4) gives

\[
\sum_{n=1}^{L-1}n\,g_W(n)^2\le K^2H_{L-1},
\qquad
\sum_{n=1}^{L-1}(n+1)g_W(n)^2
\le K^2\left(H_{L-1}+\frac{\pi^2}{6}\right).
\tag{13}
\]

For each \(q\ge1\), the block \(qL\le n<(q+1)L\) has \(L\) terms, and

\[
\sum_{n=qL}^{(q+1)L-1}(n+1)\le(q+1)L^2.
\]

Using (5), both weighted tails are consequently bounded by

\[
\begin{aligned}
\sum_{n\ge L}(n+1)g_W(n)^2
&\le K^2\sum_{q\ge1}(q+1)4^{-(q-1)}\\
&=\frac{28}{9}K^2.
\end{aligned}
\tag{14}
\]

Equations (13)–(14), together with \(g_W(0)=1\), prove (6)–(7). Here \(H_{L-1}\le1+\log L\), \(1+\pi^2/6+28/9<6\), and \(L\le2Km+1\le(2K+1)(m+1)\), so the final logarithmic bounds are uniform.

## Free finite-volume interface

For every finite free subgraph \(\Lambda\subset H_W\), every longitudinal origin \(s\), and all retained endpoints,

\[
0\le G_{\Lambda,\beta_c}\bigl((a,s),(b,s+n)\bigr)
\le G_W\bigl((a,0),(b,n)\bigr)
\le g_W(n).
\tag{15}
\]

This is again ferromagnetic domain monotonicity. It permits (6)–(7) to be used uniformly before the longitudinal thermodynamic limit. The [signed energy product theorem](../work/signed-energy-product.md) can use this finite positive cylinder as its comparison graph for any zero-field couplings \(|\kappa_e|\le\beta_c\) supported there. Its two crossing products then inherit the cylinder bound. The proof of (8) itself uses positive currents only in that ferromagnetic comparison model.

The conclusion concerns free transverse boundary. It does not provide the same estimate for transverse periodic identification or wired boundary, whose comparison with the homogeneous critical lattice has not been used here. The argument establishes a sufficient scale \(O(m)\); no optimal cylinder correlation-length exponent is claimed.

## Review

The complete proof and its finite-strip Perron application passed the [independent actual-file review](cylinder-perron-affinity-review.md). A separate geometry reviewer also reconstructed the separator identity, residual prefactor, weighted sums, and finite-free-subgraph interface without correction.
