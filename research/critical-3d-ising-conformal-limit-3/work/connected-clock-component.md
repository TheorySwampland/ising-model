# Connected clock response through the four-source component

Written 2026-10-12 from batch baseline `5bde89b9`, after rereading the complete [entry](../ENTRY.md). This is an author derivation, without a separate independent review. It retains the original source coefficients, the actual cooling law, all native boundary edges, and the product of means in every covariance.

The new estimate refines the previously paid local bound by an actual connection event. A quartet clock covariance can receive a positive contribution only when a fixed local star meets the component carrying its four source charges. Summing local insertions therefore costs the expected occupation of that component, rather than the cardinality of the entire observer region. No susceptibility bound for that occupation is asserted.

## Finite normalized current

Work first in a connected finite free graph with native couplings

\[
0<j_-\le J_e\le j_+<\infty,
\qquad \tau=\tanh j_-.
\tag{1}
\]

For two independent Ising replicas set

\[
w_x=e^{-i\pi/4}\frac{\sigma_x+i\tau_x}{\sqrt2}
\in\{1,i,-1,-i\},
\qquad w_x=e^{i\phi_x}.
\]

Here the replica spin \(\tau_x\) is distinct from the constant \(\tau\) in (1). The joint spin exponent is \(2\sum_eJ_e\cos(\phi_u-\phi_v)\). Its exact edge Fourier expansion has weights

\[
a_e(0)=\cosh^2J_e,\qquad
a_e(1)=a_e(3)=\sinh J_e\cosh J_e,\qquad
a_e(2)=\sinh^2J_e.
\tag{2}
\]

Orient the edges once. For \(k\in(\mathbb Z/4\mathbb Z)^E\), write \(\partial k\) for its divergence and put

\[
\mathsf Z(m)=\sum_{\partial k=m}\prod_ea_e(k_e),
\qquad
\mathbb P_m(k)=\frac{\mathbf1\{\partial k=m\}}{\mathsf Z(m)}
\prod_ea_e(k_e).
\tag{3}
\]

The change \(k\mapsto-k\) gives \(\mathsf Z(m)=\mathsf Z(-m)\). Fourier orthogonality, including the same factor \(4^{|V|}\) in numerator and denominator, gives

\[
g_m:=E^{\rm clk}\cos(m\cdot\phi)
=\frac{\mathsf Z(m)}{\mathsf Z(0)}\ge0.
\tag{4}
\]

Let \(q\) be realized by a flow \(h\) with \(\partial h=q\), supported on a fixed edge set \(D\), with \(h_e\in\{-1,1\}\) on its \(\ell\) edges. Denote the endpoint set by \(V(D)\). Equations (2) imply

\[
\tau\le\frac{a_e(k_e\pm1)}{a_e(k_e)}\le\tau^{-1}.
\]

Consequently

\[
R_\pm(k)=\prod_{e\in D}
\frac{a_e(k_e\pm h_e)}{a_e(k_e)}
\in[\tau^\ell,\tau^{-\ell}],
\qquad
E_mR_\pm=\frac{\mathsf Z(m\pm q)}{\mathsf Z(m)}.
\tag{5}
\]

The latter equality is the bijection \(k\mapsto k\pm h\), with its full current weight retained.

## The unique source component

Consider a charge \(m\) obtained from four positive unit marks, allowing repeated marked vertices. If \(m\ne0\), every marked vertex has multiplicity at most three and the total multiplicity is four. In a current with divergence \(m\), form the graph of edges for which \(k_e\ne0\). Each of its components has total charge zero modulo four, since every boundary edge has zero current. Any component containing a marked vertex therefore contains all four marks. Write \(S=S(k,m)\) for this unique component.

The nonconstant coincidence patterns are \(1+1+1+1\), \(2+1+1\), \(2+2\), and \(3+1\). Each proper nonempty subset of the marked vertices has total multiplicity between one and three, so the same component argument applies to every pattern. The case \(m=0\) occurs precisely when all four marks coincide. The corresponding clock character is the constant one. For this case define \(S=\varnothing\); its connected covariance is zero.

For \(m\ne0\), condition under \(\mathbb P_m\) on the vertex set \(S\) and its internal current. All edges between \(S\) and its complement have current zero. Their weights are fixed factors \(a_e(0)\). Since all source charges belong to \(S\), the remaining current is exactly the normalized sourceless current on the induced graph \(G\setminus S\). No independence from the component event has been assumed: it follows from the factorization after that event and the internal current are specified.

On the event \(S\cap V(D)=\varnothing\), the entire flow \(h\) lies in this exterior graph. Thus (5), now within the conditional exterior partition function, gives

\[
E_m\left[\frac{R_++R_-}{2}\,\middle|\,S,k|_{E(S)}\right]
=g_q^{G\setminus S}.
\tag{6}
\]

The inherited real-clock-character covariance inequality makes \(g_q\) nondecreasing in each nonnegative native coupling. Add the deleted vertices as isolated vertices and then restore all deleted couplings. Because \(q\) is supported outside \(S\), this proves

\[
g_q^{G\setminus S}\le g_q^G.
\tag{7}
\]

Equations (6)–(7) are the connected step. The comparison is between normalized expectations, so it pays precisely the product of means in the covariance.

## Local connected comparison

The cosine product identity and (4)–(5) give exactly

\[
\begin{aligned}
\operatorname{Cov}^{\rm clk}(2\cos(q\cdot\phi),\cos(m\cdot\phi))
&=g_{m+q}+g_{m-q}-2g_qg_m\\
&=2g_mE_m\left[\frac{R_++R_-}{2}-g_q\right].
\end{aligned}
\tag{8}
\]

The contribution to the last expectation from \(S\cap V(D)=\varnothing\) is nonpositive by (6)–(7). On the complementary event, (5) bounds the integrand by \(\tau^{-\ell}-g_q\). Hence

\[
\boxed{
0\le
\operatorname{Cov}^{\rm clk}(2\cos(q\cdot\phi),\cos(m\cdot\phi))
\le
2(\tau^{-\ell}-g_q)g_m\,
\mathbb P_m(S\cap V(D)\ne\varnothing).
}
\tag{9}
\]

Its lower sign is the inherited clock covariance positivity. For \(m=0\), both sides of (9) are zero with the specified empty component.

Now retain the original nonnegative coefficients \(a_x\) of \(X=\sum_xa_x\sigma_x\), without a new variance normalization. The replica observable

\[
F_X=-\frac12\operatorname{Re}(X_\sigma+iX_\tau)^4
=2\sum_{x_1,\ldots,x_4}\prod_{r=1}^4a_{x_r}
\cos(\phi_{x_1}+\cdots+\phi_{x_4})
\tag{10}
\]

has nonnegative Fourier coefficients. Grouping equal charges writes it as \(F_X=\sum_md_m\cos(m\cdot\phi)\), \(d_m\ge0\), with constant coefficient \(d_0=2\sum_xa_x^4\) and

\[
\Delta=EF_X=-\kappa_4(X)=\sum_md_mg_m.
\tag{11}
\]

Define a probability mixture by choosing \(m\) with probability \(d_mg_m/\Delta\), then drawing its current from \(\mathbb P_m\). Use \(S=\varnothing\) for its constant-character term. Denote its expectation and probability by \(\mathbb E_4\) and \(\mathbb P_4\). At any fixed nonzero finite source, \(\Delta\ge2\sum_xa_x^4>0\), since this is the constant contribution in (10) and every other contribution in (11) is nonnegative. Thus the mixture is well defined, including every repeated source label.

Contracting (9) proves

\[
\boxed{
0\le\operatorname{Cov}^{\rm clk}(2\cos(q\cdot\phi),F_X)
\le2(\tau^{-\ell}-g_q)\Delta\,
\mathbb P_4(S\cap V(D)\ne\varnothing).
}
\tag{12}
\]

For a quartet \(C\subset\mathcal N(y)\), its charge has one positive unit at each of its four vertices. The four star edges realize that charge, since the resulting charge at the center is minus four, hence zero modulo four. Also \(f_C=2\cos(\sum_{i\in C}\phi_i)\). Thus

\[
\Lambda_C\le2\tau^{-4}\Delta\,
\mathbb P_4(S\cap(\{y\}\cup C)\ne\varnothing).
\tag{13}
\]

For a local pair \(P=\{i,j\}\), the heating derivative is

\[
C_P=\partial_{J_{ij}}\Delta
=\operatorname{Cov}^{\rm clk}(2\cos(\phi_i-\phi_j),F_X).
\tag{14}
\]

If \(i,j\in\mathcal N(y)\), the two-edge path through \(y\) gives

\[
C_P\le2\tau^{-2}\Delta\,
\mathbb P_4(S\cap\{i,y,j\}\ne\varnothing).
\tag{15}
\]

For a native edge \(e=uv\), the same statement uses its one-edge path and coefficient \(2\tau^{-1}\).

## Summation on the actual cooling path

Retain exactly

\[
\frac{dQ_\theta}{d\mu}
=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}},
\qquad E_B=\beta_c\sum_{e\in F_B}\sigma_e,
\qquad Y_B=V(F_B),
\]

and let \(0\le\theta\le\theta_0<1\). In finite free boxes the couplings satisfy (1) with \(j_-=(1-\theta_0)\beta_c\). Write

\[
W_B=Y_B\cup\bigcup_{y\in Y_B}\mathcal N(y)=V(F_B^+).
\]

All local pair paths and quartet stars in the all-boundary insertion lie in \(W_B\). Their multiplicities are bounded by absolute constants. Indeed a vertex belongs only to stars whose centers are itself or one of its six neighbors, and each center has a fixed finite number of pair and quartet terms. Applying the union bound within each local set and then summing (13)–(15) gives

\[
\boxed{
\mathcal N_T:=
\sum_{\alpha,P}r_{\alpha,P}C_P
+2\sum_{\alpha,C}c_{\alpha,C}\Lambda_C
\le C_{\theta_0}\Delta\,
\mathbb E_4|S\cap W_B|.
}
\tag{16}
\]

Here the nonnegative insertion coefficients have their inherited uniform upper bounds. They can be held fixed at their actual values during the finite-volume comparison. No boundary star has been removed.

Similarly, each vertex is incident to at most six native edges. The exact thermal derivative and the one-edge case of (12) yield

\[
\boxed{
0\le-\Delta'(\theta)
=\beta_c\sum_{e\in F_B}C_e
\le12\beta_c\tau^{-1}\Delta(\theta)\,
\mathbb E_4|S\cap Y_B|.
}
\tag{17}
\]

These are connected occupation bounds. Replacing the expected occupation by the cardinality of its observer set recovers the previous \(CN^3\Delta\) estimate, but (16)–(17) retain the actual component event before that loss.

## Actual infinite-state passage

No localization or tightness theorem for the marked current component is needed for the following precise infinite-state form. At fixed \(N,\theta\), exhaust finite free boxes \(H\) containing the original source and all displayed local sets. Use the original, fixed critical source coefficients in each box. Denote the normalized mixture in (10)–(11) by \(\mathbb P_{4,H,\theta}\), and define

\[
\mathfrak M_{N,\theta}(W)
=\liminf_{H\uparrow\mathbb Z^3}
\mathbb E_{4,H,\theta}|S_H\cap W|,
\qquad
\mathfrak H_{N,\theta}(D)
=\liminf_{H\uparrow\mathbb Z^3}
\mathbb P_{4,H,\theta}(S_H\cap V(D)\ne\varnothing).
\tag{18}
\]

The finite free Ising laws converge to the prescribed critical free state. Their bounded local cooling likelihood and its normalizer converge as well, so their cooled laws converge to the actual \(Q_\theta\). All spin covariances in (12), (16), and (17), including the thermal derivative, concern finitely many sites at this fixed \(N\); they therefore converge. The deficits converge to the actual positive \(\Delta_\theta\). Taking the lower limit of the corresponding right sides proves

\[
\operatorname{Cov}^{\rm clk}_{Q_\theta}(2\cos(q\cdot\phi),F_X)
\le2(\tau^{-\ell}-g_{q,\theta})\Delta_\theta\,
\mathfrak H_{N,\theta}(D),
\tag{19}
\]

\[
\boxed{
\mathcal N_T(\theta)
\le C_{\theta_0}\Delta_\theta\mathfrak M_{N,\theta}(W_B),
\qquad
0\le-\frac{d}{d\theta}\log\Delta_\theta
\le12\beta_c\tau^{-1}\mathfrak M_{N,\theta}(Y_B).
}
\tag{20}
\]

The summed bound is passed to the limit as a single finite-volume inequality; it is not obtained by interchanging a sum with different lower limits in (19). Formula (18) also avoids silently identifying a limit of marked finite-box components with ordinary connectivity in an infinite current configuration.

Each finite-box occupation is continuous in \(\theta\), and it is bounded by \(|W|\). Thus the lower limit in (18) is measurable and integrable. In particular (20) implies the actual multiplicative estimate

\[
\boxed{
\Delta_\theta\ge\Delta_0
\exp\!\left[-12\beta_c\tau^{-1}
\int_0^\theta\mathfrak M_{N,s}(Y_B)\,ds\right],
\qquad 0\le\theta\le\theta_0.
}
\tag{21}
\]

## Scope

The new result is the connected representation bound (12), its all-boundary sum (20), and the occupation clock (21). The exterior contribution is nonpositive because it is exactly a comparison of the normalized character expectation on the deleted-component graph with the full-graph expectation. That is the mechanism preserving the product of means.

Neither \(\mathfrak M_{N,\theta}(W_B)\le C\chi_N\) nor a comparison of \(\Lambda_C\) with the native thermal deficit derivative has been proved here. The source-sensitive thermal upper bound and (20) are two upper bounds for the same derivative; they do not compare their right sides. A useful occupation estimate, a lower comparison with \(C_T\), and a nonzero negative-response floor at the true crossover remain open.
