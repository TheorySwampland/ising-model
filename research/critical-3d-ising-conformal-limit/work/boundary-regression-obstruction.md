# Boundary regression obstruction

Vanishing fourth cumulants of macroscopic linear spin observables do not, by themselves, make an Ising conditional mean asymptotically linear in microscopic boundary spins. This note gives an exact finite-cell example in which a nonlinear boundary observable survives a joint Gaussian limit. Every boundary species is observed at the same spatial scale as the two sides; the obstruction therefore differs from the concentration of coefficients in the [earlier column example](markov-non-gaussian-route.md#positive-finite-spin-counterexample). The example is not the homogeneous critical three-dimensional model and does not negate the target. Derivation date: 2026-09-29.

## Exact cell

Take three boundary spins \(b_1,b_2,b_3\) and two side spins \(s^+,s^-\), with zero-field ferromagnetic law
\[
\mu(b,s^+,s^-)=Z^{-1}\exp\bigl[J(s^++s^-)(b_1+b_2+b_3)\bigr],
\qquad J>0.
\tag{1}
\]
Conditional on \(B=(b_1,b_2,b_3)\), the two sides are independent and have the same conditional mean
\[
m(B)=\tanh(JL),\qquad L=b_1+b_2+b_3.
\]
The boundary marginal is proportional to \(\cosh^2(JL)\). Spin-flip symmetry makes every variable in the following calculation centered. Put \(P=b_1b_2b_3\) and \(t=\tanh J\). The exact odd Fourier expansion on the three-spin cube is
\[
m(B)=aL+cP,
\qquad
a=\frac{\tanh(3J)+\tanh J}{4},
\qquad
c=\frac{\tanh(3J)-3\tanh J}{4}
=-\frac{2t^3}{1+3t^2}<0.
\tag{2}
\]
The boundary marginal has full support. Consequently \(P\) is not a linear combination of \(b_1,b_2,b_3\) in its \(L^2\) space. Thus \(m\) has a strictly positive residual after projection onto all microscopic boundary linear observables, for every \(J>0\).

For explicit constants choose \(t=1/2\), equivalently \(J=(\log3)/2\). Directly grouping the two configurations with \(|L|=3\) and the six with \(|L|=1\) gives
\[
q:=\mathbb E[b_1b_2]=\frac{10}{19},\qquad
r:=\mathbb E[s^+b_1]=\frac{25}{38},\qquad
v:=\mathbb E[s^+s^-]=\mathbb E[m^2]=\frac{49}{76},
\tag{3}
\]
and \(a=5/14\), \(c=-1/7\). The covariance matrix of \(B\) has diagonal one and off-diagonal \(q\); its eigenvalues \(1-q\) and \(1+2q\) are positive. The linear projection of \(m\), or of either side spin, is
\[
\ell(B)=\lambda L,\qquad
\lambda=\frac{r}{1+2q}=\frac{25}{78}.
\]
Its orthogonal residual is
\[
z(B)=m(B)-\ell(B)
=-\frac17\left(P-\frac{10}{39}L\right),
\qquad
\mathbb E[z b_j]=0,
\]
with strictly positive variance
\[
\delta:=\mathbb E[z^2]
=v-\frac{3r^2}{1+2q}
=\frac{49}{76}-\frac{625}{988}
=\frac{3}{247}.
\tag{4}
\]

## Gaussian limit with a missing boundary observable

Take \(N\) independent identical copies of (1), and define
\[
X_N^\pm=N^{-1/2}\sum_{i=1}^N s_i^\pm,
\quad
Y_{N,j}=N^{-1/2}\sum_{i=1}^N b_{i,j},
\quad
Z_N=N^{-1/2}\sum_{i=1}^N z(B_i).
\tag{5}
\]
The complete microscopic boundary is \(\mathcal B_N=\sigma(B_1,\ldots,B_N)\). Exact conditional independence gives
\[
M_N:=\mathbb E[X_N^+\mid\mathcal B_N]
=\mathbb E[X_N^-\mid\mathcal B_N]
=\lambda\sum_{j=1}^3Y_{N,j}+Z_N,
\qquad
\mathbb E[M_N^2]=v.
\tag{6}
\]
The projection of \(M_N\) onto the span of **all** individual boundary spins \(b_{i,j}\) is \(\lambda\sum_jY_{N,j}\), and the squared projection error is exactly \(\delta\), for every \(N\). This follows cell by cell from independence and (4). In particular, this error is not caused by a failure to resolve the spatial coefficients of a microscopic linear conditional mean.

The multivariate central limit theorem gives a joint Gaussian limit of the entire finite vector in (5). Bounded independent summands give uniform exponential bounds on every fixed linear combination, so all mixed moments converge as well. More explicitly, for any fixed linear cell observables \(A_1,\ldots,A_k\), their normalized sums satisfy
\[
\kappa_k\left(N^{-1/2}\sum_i A_{1,i},\ldots,N^{-1/2}\sum_i A_{k,i}\right)
=N^{1-k/2}\kappa_k(A_1,\ldots,A_k).
\tag{7}
\]
Every macroscopic fourth cumulant therefore vanishes at rate \(N^{-1}\). In particular \(\kappa_4(X_N^\pm)=-2/N\), although the nonlinear regression error in (6) stays equal to \(3/247\).

In the limiting Gaussian vector, \(Z\) has variance \(\delta\) and is independent of \(Y=(Y_1,Y_2,Y_3)\), because its covariances with those coordinates vanish. Nevertheless
\[
\operatorname{Cov}(X^+,X^-\mid Y)
=v-\frac{3r^2}{1+2q}
=\delta>0.
\tag{8}
\]
Thus the two sides are conditionally independent given the complete finite-spin boundary before the limit, but fail that property after conditioning on the Gaussian limit of its linear averages.

There is an explicit description of the information lost. Write \(\epsilon_i^\pm=s_i^\pm-m(B_i)\). Conditional centering and independence imply
\[
\mathbb E[\epsilon_i^\pm z(B_i)]=\mathbb E[\epsilon_i^\pm b_{i,j}]=0,
\qquad
\mathbb E[\epsilon_i^+\epsilon_i^-]=0,
\qquad
\mathbb E[(\epsilon_i^\pm)^2]=1-v.
\]
Their joint central limit therefore gives independent Gaussian variables \(\epsilon^+,\epsilon^-\), independent also of \((Y,Z)\), and
\[
X^\pm=\lambda\sum_jY_j+Z+\epsilon^\pm.
\tag{9}
\]
Conditioning on \((Y,Z)\) restores the independence. The additional variable \(Z\) is the scaling limit of a local cubic boundary observable. It is not a polynomial of the limiting linear boundary coordinates: it is independent of them and has positive variance.

## All smooth linear boundary tests

The preceding phenomenon persists when the boundary is sampled by every fixed smooth spatial test, with no distinguished small region. Index cells by a square array of \(n^2=N\) sites \(u_i\) in \([0,1]^2\), with uniform mesh, and use
\[
Y_{N,j}(h)=N^{-1/2}\sum_i h(u_i)b_{i,j},
\qquad
X_N^\pm(f)=N^{-1/2}\sum_i f(u_i)s_i^\pm,
\qquad
Z_N(f)=N^{-1/2}\sum_i f(u_i)z(B_i).
\tag{10}
\]
For every fixed finite collection of smooth tests, the bounded triangular-array central limit theorem and the same exponential bounds give joint Gaussian convergence with all moments. The three boundary species converge to vector white noise with covariance
\[
\mathbb E[Y_j(h)Y_k(g)]
=K_{jk}\int_{[0,1]^2}hg,
\qquad K_{jj}=1,\quad K_{jk}=q\ (j\ne k).
\]
The field \(Z\) is independent of the entire limiting linear boundary field, with covariance \(\delta\int fg\). If \(\mathcal Y\) is generated by all its linear species and tests, the Gaussian regression is
\[
\mathbb E[X^\pm(f)\mid\mathcal Y]
=\lambda\sum_jY_j(f),
\qquad
\operatorname{Cov}(X^+(f),X^-(f)\mid\mathcal Y)
=\delta\int f^2>0
\tag{11}
\]
for nonzero \(f\). The independent hidden field is spatially spread over the same cells as all other observables.

Choose the boundary test family to enumerate all bivariate monomials on \([0,1]^2\), multiplied by one compactly supported smooth cutoff equal to one on that square. Their restrictions are linearly independent and dense in \(L^2([0,1]^2)\). Use distinct monomials in the resulting random coordinates as the basis of each finite-degree regression space. Its limiting Gram matrix is nonsingular: the Gaussian coordinate covariance is positive definite, and a nonzero polynomial cannot vanish almost everywhere under a positive Gaussian density. Its inverse and regression coefficients therefore converge from all-moment convergence. Increasing the fixed polynomial cutoff after taking the Gaussian limit yields the residual (11), because Gaussian regression onto all those polynomials is already linear. In contrast, at each fixed finite square array, finitely many of these tests recover every boundary spin by tensor-product Vandermonde inversion, and degree-three polynomials in those coordinates then recover the conditional mean exactly. Thus the noncommutation of approximation limits in [the Markov criterion](markov-non-gaussian-route.md#quantitative-boundary-approximation) occurs even when every species is included with homogeneous spatial sampling.

## Finite cubic regression

A finite-dimensional calculation identifies the missing uniformity in a fourth-cumulant argument. Let \((X,Y_1,\ldots,Y_m)\) be centered and jointly spin-flip symmetric, with nonsingular covariance \(C\) of \(Y\). Set \(\gamma=C^{-1}\operatorname{Cov}(Y,X)\), and let \(V_{ijk}\) be \(Y_iY_jY_k\) minus its orthogonal projection onto the linear span of \(Y\). Then
\[
q_{ijk}:=\mathbb E[(X-\gamma^{\mathsf T}Y)V_{ijk}]
=\kappa_4(X,Y_i,Y_j,Y_k)
-\sum_l\gamma_l\kappa_4(Y_l,Y_i,Y_j,Y_k).
\tag{12}
\]
Indeed, \(X-\gamma^{\mathsf T}Y\) is orthogonal to every \(Y_l\), so all pair products in its fourth-moment expansion vanish. With \(H=\mathbb E[VV^{\mathsf T}]\), the additional squared norm explained by these cubic variables is exactly \(q^{\mathsf T}H^+q\), where the pseudoinverse handles redundant cubics. For fixed dimension and a controlled inverse Gram matrix, vanishing fourth cumulants therefore control this regression gain.

The dimension cannot be suppressed. In the independent-cell example, use the \(N\) orthogonal boundary variables \(z(B_i)\), each of which is a cubic minus a linear projection. Their Gram matrix is \(\delta I_N\), while their covariance vector with \(X_N^+\) has every entry \(\delta/\sqrt N\). The explained squared norm is \(\delta\) for every \(N\), even though each individual entry tends to zero. Thus an increasing boundary family requires a summable bound over its modes, not only convergence of each fixed cumulant or a uniform spectral bound on its Gram matrix.

Ordinary cross-covariance tails do not see this nonlinear error either. Put the independent cells on a finite periodic array, keep \(X_N^+=N^{-1/2}\sum_i s_i^+\), and form each boundary species' discrete Fourier modes. Its covariance with \(X_N^+\) vanishes exactly at every nonzero frequency, since the cellwise cross-covariance is the same constant \(r\). The complete linear predictor uses only the zero-frequency boundary variables, but its squared residual is still \(\delta\). Frequency-tail control can approximate an already linear predictor; it cannot establish that the full conditional mean is linear.

## Nearest-neighbor cell

The same obstruction occurs in a finite induced nearest-neighbor subgraph of \(\mathbb Z^3\), with the same coupling on every edge. Take the nine sites
\[
\{(x,y,0):x,y\in\{-1,0,1\}\}
\]
and all twelve nearest-neighbor edges between them. Reflect in \(x=0\). The central side spins are \(s^\pm=\sigma_{(\pm1,0,0)}\); the three boundary spins are \(b_j=\sigma_{(0,j,0)}\), \(j=-1,0,1\). Given these boundary spins, the two sides are independent. Integrating the two outer spins on each side turns a two-edge path into an effective bond with \(\tanh K=\tanh^2J\), while the central bond retains coupling \(J\). Hence
\[
m(B)=\tanh\bigl[Jb_0+K(b_{-1}+b_1)\bigr].
\tag{13}
\]
The two bonds internal to the boundary change its marginal but not this conditional mean.

Let \(t=\tanh J\) and \(w=\tanh(2K)=2t^2/(1+t^4)\). The coefficient of \(b_{-1}b_0b_1\) in the odd Fourier expansion of (13) is
\[
d=\frac14\left[\frac{t+w}{1+tw}+\frac{t-w}{1-tw}-2t\right]
=-\frac{tw^2(1-t^2)}{2(1-t^2w^2)}<0
\tag{14}
\]
for every finite \(J>0\). Full boundary support then gives a strictly positive nonlinear regression error, including when the edge coupling is chosen equal to the three-dimensional critical coupling. Repeating this cell independently gives the same central-limit mechanism (5)-(11), with the cell's own positive covariance matrix and regression vector.

At \(\tanh J=1/2\), exact enumeration of the \(2^9\) spin configurations gives
\[
m(B)=\frac{83}{182}b_0+\frac{17}{91}(b_{-1}+b_1)
-\frac4{91}b_{-1}b_0b_1,
\]
\[
\mathbb E[s^+s^-]=\frac{697}{1372},\qquad
\ell(B)=\frac{9025}{19142}b_0+\frac{1527}{9571}(b_{-1}+b_1),\qquad
\|m-\ell\|_2^2=\frac{2025}{3282853}>0.
\tag{15}
\]
These equalities, along with (2)-(4), can be checked using only rational arithmetic: at this coupling each edge has relative weight \(2+\sigma_x\sigma_y\). The accompanying [finite-cell check](boundary-cell-check.py) enumerates the measures and verifies both the conditional-mean and Schur-complement expressions for each residual.

## Scope of the obstruction

Each finite system is a genuine zero-field ferromagnetic Ising model on a finite graph. It has bounded spins, association, Ising moment pairing inequalities, and exact conditional independence across the specified boundary. It is reflection positive under side exchange, since conditional factorization gives \(\mathbb E[\overline{\theta F}F]=\mathbb E|\mathbb E[F\mid\mathcal B_N]|^2\ge0\). Its infinite cell array is invariant under translations of the cell index.

Neither cell construction is the full nearest-neighbor critical model on \(\mathbb Z^3\). The nearest-neighbor variant has disconnected finite cells rather than the complete translation-invariant lattice. Their continuum covariances are white-noise covariances on the cell array, not the target Riesz covariance, and their sides do not occupy macroscopic three-dimensional half-spaces. Thus these constructions do not rule out using the exact Riesz asymptotic together with the full lattice geometry to control the boundary error.

What it does rule out is a general implication from vanishing macroscopic fourth cumulants, joint Gaussian moment convergence of linear bulk and boundary observables, positivity, and microscopic Gibbs locality to asymptotically linear conditional regression. A proof for the target still needs an estimate controlling local composite boundary observables or a separate uniform approximation theorem. Fixed-degree cumulant calculations cannot supply that uniformity merely by taking their individual limits.

## Review

Two independent agents checked the cell construction, the central-limit argument, the regression limit, and the nearest-neighbor variant. Exact rational enumeration independently confirmed the displayed constants and all eight conditional means in each cell. The test family was made explicit to justify finite-grid Vandermonde recovery; mere density in \(L^2\) would not suffice for that claim. The coordinating agent read and reran the durable finite-cell check with `uv run --no-project python work/boundary-cell-check.py`; all three graph checks passed. The finite cubic projection identity was derived independently and checked by direct cumulant expansion.
