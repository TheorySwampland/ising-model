# Dense allocation on a star

Research date: 2026-10-08. This exact finite-graph calculation tests the full allocation block certificate from [the collective lower bound](../work/allocation-collective-lower.md). It shows both useful amplification beyond the sparse correlation budget and a strict obstruction to an unpenalized sum over dense pivots. The obstruction persists when the even conditional term is identically zero.

## Model

Take a finite zero-field ferromagnetic star with hub \(0\), source leaves \(X\), and pivot leaves \(B=\{1,\ldots,n\}\), where \(X\cap B=\varnothing\). Write

\[
u_x=\tanh J_{0x},\qquad t_i=\tanh J_{0i},\qquad r_i=t_i^2,
\qquad M=\sum_{x\in X}w_x\sigma_x,\qquad
a=\sum_{x\in X}w_xu_x,
\]

with nonnegative source weights and finite nonnegative couplings. In the edge-spin representation, \(\sigma_0\) is uniform and independent of all edge variables \(\epsilon_v=\sigma_0\sigma_v\); those edge variables are independent and have means \(\tanh J_{0v}\).

Consequently, for an even pivot set \(S\),

\[
q_S=\prod_{i\in S}t_i,\qquad
T_S=\operatorname{Cov}(M^2,\sigma_S)=0.
\]

For an odd pivot set \(S\),

\[
h_S=\mu(M\sigma_S)=a\prod_{i\in S}t_i.
\]

The vanishing covariance follows because \(M^2=(\sum_xw_x\epsilon_x)^2\) depends only on source edges, whereas an even \(\sigma_S\) depends only on pivot edges.

## Exact certificate

For two independent replicas let \(\xi_i=\sigma_i\tau_i\), and let \(\nu\) be uniform on \(\{\pm1\}^B\). Define

\[
U(\xi)=\prod_i(1+r_i\xi_i),\qquad
V(\xi)=\prod_i(1-r_i\xi_i).
\]

The Walsh quantities in the collective note are exactly

\[
P=\frac{U+V}{2},\qquad
A=a^2\frac{U-V}{2},\qquad E=0.
\]

Introduce the hub overlap \(R=\sigma_0\tau_0\). It is uniform, and conditionally on \(R\), the pivot overlaps are independent with

\[
\Pr(\xi_i=y\mid R)=\frac{1+Rr_i y}{2}.
\]

Thus

\[
m(\xi):=\mathbb E[R\mid\xi]
=\frac{U-V}{U+V}
=\tanh\!\left(\sum_i\operatorname{atanh}(r_i)\xi_i\right),
\]

and the full block certificate is

\[
\boxed{C_B=2\mathbb E_\nu\frac{A^2-E^2}{P}
=2a^4I_B,\qquad I_B=\mathbb E[m(\xi)^2].}
\]

Every source leg remains independently summed in \(a^4\). No source site is a pivot.

## Uniform bound

Set

\[
L_B=\sum_i\frac{r_i^2}{1-r_i^2},\qquad
\Lambda_B=\sum_i r_i^2.
\]

Then

\[
\boxed{\frac{L_B}{1+L_B}\le I_B
\le1-\prod_i(1-r_i^2)
\le\min\{1,\Lambda_B\}.}
\]

For the lower bound, the covariance matrix of \(\xi\) is \(D+rr^{\mathsf T}\), where \(D=\operatorname{diag}(1-r_i^2)\), and \(\mathbb E[R\xi_i]=r_i\). The conditional expectation \(m\) has at least the squared norm of the best linear prediction of \(R\) from \(\xi\). The Sherman–Morrison formula evaluates that squared norm as \(L_B/(1+L_B)\).

For the upper bound, reveal one channel at a time. If the current posterior mean is \(m\) and the next channel has correlation \(r\), then its next observation \(Y\) has probability \((1+mrY)/2\), and the new posterior mean is \(m'=(m+rY)/(1+mrY)\). Direct calculation gives

\[
\mathbb E[(m')^2\mid m]-m^2
=\frac{r^2(1-m^2)^2}{1-r^2m^2}
\le r^2(1-m^2).
\]

Iteration from \(m=0\) gives the claimed product bound. In particular,

\[
\frac{\Lambda_B}{1+\Lambda_B}\le I_B\le\min\{1,\Lambda_B\},
\]

so the sharp order is \(\min\{1,\sum_i t_i^4\}\), with absolute constants, throughout this class of graphs.

## Equal channel limit

If every \(r_i=r\), then

\[
I_n=\sum_{k=0}^n\binom nk
\left(\frac{1+r}{2}\right)^k
\left(\frac{1-r}{2}\right)^{n-k}
\tanh^2\!\bigl((2k-n)\operatorname{atanh}r\bigr).
\]

For fixed \(r>0\), \(I_n\to1\), so \(C_B\to2a^4\). If \(r=r_n\to0\) and \(nr_n^2\to\lambda\in(0,\infty)\), the triangular-array central limit theorem gives

\[
I_n\longrightarrow I(\lambda)
=\mathbb E\bigl[\tanh^2(\lambda+\sqrt\lambda Z)\bigr],
\qquad Z\sim N(0,1).
\]

The finite bounds imply

\[
\frac{\lambda}{1+\lambda}\le I(\lambda)\le1-e^{-\lambda},
\]

and consequently \(I(\lambda)\sim\lambda\) as \(\lambda\downarrow0\), while \(I(\lambda)\to1\) as \(\lambda\to\infty\).

## Consequence

The quantities used in the collective note are

\[
g_i=at_i,\qquad G(i,j)=t_it_j,\qquad
\sum_i g_i^4=a^4\Lambda_B.
\]

For equal channels,

\[
s_B=(n-1)r,\qquad
\eta_B=\frac{n(n-1)}2r^2.
\]

Hence fixed \(r>0\) and growing \(n\) rule out any universal estimate \(C_B\ge c\sum_i g_i^4\) with \(c>0\). The same family rules out an unrestricted lower bound \(-\kappa_4(M)\ge c\sum_i g_i^4\): adding pendant pivot leaves does not change the marginal law of the fixed source leaves, whereas the proposed right side grows linearly in \(n\).

Conversely, when \(nr_n^2\to\lambda>0\), one has \(\eta_B\sim n\lambda/2\to\infty\), but \(C_B\) remains comparable to \(\sum_i g_i^4\) with a constant depending only on \(\lambda\). Thus the small-\(\eta_B\) hypothesis is sufficient rather than intrinsically necessary. The general dense-block problem must account for repeated information about a common latent spin. In this example that issue is carried by the denominator \(P\), with no contribution at all from the subtracted even term.
