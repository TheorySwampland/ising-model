# Exact Gaussian variance curvature and a signed DLR contact response

Date: 2026-10-06. Model: the infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). All scales in this note are real. The covariance is \(G(x)=\mathbb E\sigma_0\sigma_x\), and \(\chi_R=\sum_{|x|_\infty\le R}G(x)\).

The main result is a strict, uniform curvature bound for an **exact** Laplace representation of the Gaussian-source variance. It gives a three-scale variance inequality with no multiplicative loss. Its auxiliary overlap differs from the covariance of two actual normalized Gaussian sources by an exponentially small lattice error. A separate theta-product calculation gives the exact negative sign of a DLR contact response. Neither conclusion identifies the unknown scaling exponent, fixes a pure-power amplitude, or proves uniqueness of a scaling limit.

## 1. Statement

Put

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
S_N=\sum_xw_N(x)\sigma_x,\qquad
V_N=\mathbb ES_N^2,\qquad
b_G(N)=V_N^{-1/2},\qquad Y_N=b_G(N)S_N.
\tag{1.1}
\]

All these sums, and each fixed number of their scale derivatives, converge absolutely in every \(L^p\) at each \(N>0\). Write \(t=\log N\), use a dot for \(\partial_t\), and set

\[
k_N=\tfrac12\partial_t\log V_N,
\qquad
F(s)=\frac{V_{\sqrt s}}{(2\pi)^3s^3},\quad s>0.
\tag{1.2}
\]

There exist \(d_0>0\), \(N_0<\infty\), and \(c,C>0\), depending only on the fixed model, such that

\[
\boxed{(\log F)''(s)\ge\frac{d_0}{s^2}}
\qquad(s\ge N_0^2).
\tag{1.3}
\]

In particular, for \(M\ge N\ge N_0\), and \(L^2=(N^2+M^2)/2\),

\[
\boxed{
V_L\le\sqrt{V_NV_M}
       \left(\frac{L^2}{NM}\right)^{3-d_0}.}
\tag{1.4}
\]

Equivalently,

\[
b_G(L)^2\ge b_G(N)b_G(M)
       \left(\frac{NM}{L^2}\right)^{3-d_0}.
\tag{1.5}
\]

For the two actual random variables in (1.1), defined using the same infinite lattice spin configuration,

\[
\boxed{
0\le\mathbb E[Y_NY_M]
\le [\operatorname{sech}(\log(M/N))]^{d_0}
       +Ce^{-cN^2}.}
\tag{1.6}
\]

The exponent process satisfies the exact one-sided restriction

\[
\boxed{\dot k_N\ge2k_N-6+2d_0,\qquad
        0\le k_N\le3-d_0}
\qquad(N\ge N_0).
\tag{1.7}
\]

The comparison concerns the native Gaussian variances; it uses no covariance tangent, assumed power law, rotational invariance, IIC convergence, or Lee--Yang zero convergence.

## 2. The precise native input

Besides positivity and positive definiteness of \(G\), the scale-dependent input is the sliding infrared estimate

\[
\frac{\chi_L}{L^2}\le C\frac{\chi_K}{K^2}
\qquad(L\ge K\ge1\text{ integers}).
\tag{2.1}
\]

This is Aizenman--Duminil-Copin, [arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), for nearest-neighbor ferromagnets in dimension \(d>2\), \(\beta\le\beta_c\), at fixed \(\beta=\beta_c>0\). The proof first works below criticality and passes by continuity. The factor \(C/\beta_c\) is a fixed constant here. The pinned source proof and the Fourier-volume prefactor in its intermediate calculation were checked in `review-fourth-moment-variance.md`; this note uses the stated final comparison (2.1). No four-dimensional Gaussianity theorem is being applied in dimension three.

For \(N\ge2\), define

\[
H_N=\sum_zG(z)e^{-|z|^2/(4N^2)}.
\]

Then

\[
H_N\asymp\chi_{\lfloor N\rfloor},\qquad
V_N\asymp N^3\chi_{\lfloor N\rfloor},\qquad
F(N^2)\asymp N^{-3}\chi_{\lfloor N\rfloor}.
\tag{2.2}
\]

For the first comparison, the cube \(|z|_\infty\le N\) gives the lower bound. Partition its complement into dyadic shells. The \(j\)-th shell has Gaussian weight at most \(Ce^{-c4^j}\), and (2.1) bounds its susceptibility by \(C4^j\chi_{\lfloor N\rfloor}\), with one uniform constant. The sum converges. Rounding real radii changes these constants only.

For the second comparison, completing the square gives the exact identity

\[
V_N=\sum_zG(z)e^{-|z|^2/(4N^2)}
            \sum_xe^{-|x-z/2|^2/N^2}.
\tag{2.3}
\]

The inner lattice Gaussian sum lies between \(cN^3\) and \(CN^3\), uniformly in its center, for \(N\ge2\). This proves (2.2). It is also the elementary comparison behind the more precise center decomposition in `signed-cumulant-current-response.md`, Section 5.

Consequently, for all \(T\ge s\ge s_0\), with one fixed \(s_0\),

\[
\frac{F(T)}{F(s)}\le C(T/s)^{-1/2}.
\tag{2.4}
\]

Also, if \(T/2\le m\le T\) and \(m\ge s_0\),

\[
\frac{F(m)}{F(T)}\le(T/m)^3\le8.
\tag{2.5}
\]

Equation (2.4) follows from (2.1) and (2.2). Equation (2.5) uses only \(V_{\sqrt m}\le V_{\sqrt T}\), which follows from \(G\ge0\) and increasing source weights. It is valid whenever \(0<T/2\le m\le T\), even below \(s_0\). In particular, \(F(s/2)/F(s)\le8\) for every \(s>0\).

## 3. Retaining every Poisson term gives an exact Laplace measure

Since \(G\) is a positive definite covariance with \(G(0)=1\), its lattice spectral representation is a positive probability measure \(\rho\) on \(\mathbb T^3\), represented by \([-\pi,\pi)^3\):

\[
G(x)=\int_{\mathbb T^3}e^{ip\cdot x}\rho(dp).
\tag{3.1}
\]

No density of \(\rho\) is assumed. Poisson summation gives

\[
\widehat w_{\sqrt s}(p)=(2\pi)^{3/2}s^{3/2}r_s(p),
\qquad
r_s(p)=\sum_{a\in\mathbb Z^3}e^{-sA_a(p)/2},
\quad A_a(p)=|p+2\pi a|^2.
\tag{3.2}
\]

Thus

\[
\begin{aligned}
F(s)&=\int r_s(p)^2\rho(dp)\\
&=\int\sum_{a,b\in\mathbb Z^3}e^{-sE_{a,b}(p)}\rho(dp),
\qquad E_{a,b}(p)=\tfrac12[A_a(p)+A_b(p)].
\end{aligned}
\tag{3.3}
\]

The pushforward of \(\rho(dp)\) times counting measure in \((a,b)\) under \(E_{a,b}\) is a positive, locally finite measure on \([0,\infty)\). It has finite Laplace transform at every \(s>0\). All derivatives of (3.3) follow by dominated convergence on compact subintervals of \(s>0\), using a smaller positive exponential parameter to absorb each energy power. This construction is exact; omitting nonzero Poisson indices is unnecessary.

Normalize the integrand in (3.3) to a probability measure \(\nu_s\) on \((p,a,b)\), and write

\[
\lambda=sE_{a,b}(p),\qquad
u_N=\mathbb E_{\nu_s}\lambda,\qquad
v_N=\operatorname{Var}_{\nu_s}\lambda,
\quad s=N^2.
\tag{3.4}
\]

Direct differentiation now gives the exact identities

\[
\boxed{
k_N=3-u_N,\qquad
\dot u_N=2(u_N-v_N),\qquad
\dot k_N=2(v_N-u_N),\qquad
(\log F)''(s)=\frac{v_N}{s^2}.}
\tag{3.5}
\]

Since every coefficient of \(V_N=\sum_{x,y}w_N(x)w_N(y)G(x-y)\) is nonnegative and each \(w_N(x)\) increases with \(N\), \(k_N\ge0\). Equation (3.5) and \(\lambda\ge0\) therefore give

\[
0\le u_N\le3\qquad(N>0).
\tag{3.6}
\]

For later upper bounds, (2.5) implies, for every fixed integer \(r\ge1\),

\[
\mathbb E_{\nu_s}\lambda^r
\le C_r\frac{F(s/2)}{F(s)}\le C'_r
\qquad(s\ge2s_0),
\tag{3.7}
\]

because \(x^re^{-x}\le C_re^{-x/2}\) on \([0,\infty)\).

## 4. Fixed-ratio overlap forces a positive energy variance

Define the auxiliary Laplace overlap

\[
\mathcal C(s,T)=
\frac{F((s+T)/2)}{\sqrt{F(s)F(T)}}.
\tag{4.1}
\]

For now this is an overlap in the positive Laplace measure, not the covariance of the two actual lattice sources. Equations (2.4)--(2.5) give

\[
\mathcal C(s,T)
=\frac{F((s+T)/2)}{F(T)}\sqrt{\frac{F(T)}{F(s)}}
\le C(T/s)^{-1/4}.
\tag{4.2}
\]

Choose one fixed \(R>1\) so large that \(CR^{-1/2}\le1/2\), and put \(T=R^2s\), \(c_R=(R^2-1)/2\). Under \(\nu_s\), set \(W=e^{-c_R\lambda}\). Then

\[
\frac{\mathbb EW}{\sqrt{\mathbb EW^2}}
=\mathcal C(s,R^2s)\le\frac12.
\tag{4.3}
\]

Consequently,

\[
\operatorname{Var}W\ge\tfrac34\mathbb EW^2
=\tfrac34\frac{F(R^2s)}{F(s)}
\ge\tfrac34R^{-6}.
\tag{4.4}
\]

For the last inequality, (1.2) and monotonicity of the actual raw variance give \(F(T)/F(s)\ge(s/T)^3\) for \(T\ge s\). The map \(x\mapsto e^{-c_Rx}\) is \(c_R\)-Lipschitz on \([0,\infty)\). Applying its Lipschitz bound to two independent copies of \(\lambda\) yields \(\operatorname{Var}W\le c_R^2\operatorname{Var}\lambda\). Thus one may take

\[
0<d_0\le\min\left\{\tfrac14,
                     \frac{3R^{-6}}{4c_R^2}\right\}
\quad\text{so that}\quad v_N\ge d_0
\quad(N\ge N_0).
\tag{4.5}
\]

The constants can be extremely small. Only strict positivity and uniformity in the native observation scale are asserted.

By (3.5), \(s\mapsto\log F(s)+d_0\log s\) is convex on \([N_0^2,\infty)\). Its midpoint inequality gives

\[
\boxed{
\mathcal C(s,T)\le
\left(\frac{2\sqrt{sT}}{s+T}\right)^{d_0}.}
\tag{4.6}
\]

Substitution of (1.2) proves (1.4)--(1.5) exactly. The first inequality in (1.7) follows from (3.5). For its upper bound on \(k_N\), suppose that \(u_{N_*}<d_0\) at some \(N_*\ge N_0\). The differential inequality \(\dot u\le2(u-d_0)\) would imply

\[
u_{e^t}\le d_0+
      (u_{N_*}-d_0)e^{2(t-\log N_*)}\quad(t\ge\log N_*),
\]

which becomes negative. This contradicts (3.6). Hence \(u_N\ge d_0\), proving \(k_N\le3-d_0\).

One exact signed consequence is that

\[
N\longmapsto\frac{3-d_0-k_N}{N^2}
\quad\text{is nonnegative and nonincreasing for }N\ge N_0.
\tag{4.7}
\]

Indeed its \(s\)-derivative is \(-(v_N-d_0)/s^2\). This is a weighted drift restriction. It does not give a sign to \(\dot k_N\) or finite unweighted total variation of \(k_N\).

## 5. Comparing the auxiliary overlap with actual Gaussian sources

The distinction following (4.1) matters. In the Hilbert space \(\mathcal H=L^2(\rho(dp)\times\#a\times\#b)\), define unit vectors

\[
\begin{aligned}
\mathsf A_s(p,a,b)
 &=\frac{e^{-s[A_a(p)+A_b(p)]/4}}{\sqrt{F(s)}},\\
\mathsf B_s(p,a,b)
 &=\frac{r_s(p)}{\sqrt{F(s)}}\mathbf1_{\{a=b=0\}}.
\end{aligned}
\tag{5.1}
\]

Their overlaps are

\[
\langle\mathsf A_s,\mathsf A_T\rangle=\mathcal C(s,T),
\qquad
\langle\mathsf B_s,\mathsf B_T\rangle
=\mathbb E[Y_{\sqrt s}Y_{\sqrt T}].
\tag{5.2}
\]

For \(p\in[-\pi,\pi)^3\), every \(a\ne0\) satisfies \(A_a(p)\ge\pi^2\). Uniform Gaussian summation therefore gives

\[
\sup_pr_s(p)\le C,\qquad
\sup_p\sum_{a\ne0}e^{-sA_a(p)/2}\le Ce^{-cs}
\qquad(s\ge1).
\tag{5.3}
\]

Also \(F(s)\ge cs^{-3/2}\) for \(s\ge1\): keep the diagonal \(x=y\) in \(V_{\sqrt s}\), whose contribution is \(\sum_xe^{-|x|^2/s}\ge cs^{3/2}\). Consequently,

\[
\begin{aligned}
\|\mathsf A_s-\mathsf B_s\|_{\mathcal H}^2
 &=\frac{2}{F(s)}\int r_s(p)
              \bigl(r_s(p)-e^{-sA_0(p)/2}\bigr)\rho(dp)\\
 &\le Ce^{-cs},
\end{aligned}
\tag{5.4}
\]

after changing positive constants to absorb powers of \(s\). Pointwise Cauchy--Schwarz in the Poisson index gives \(r_{(s+T)/2}(p)^2\le r_s(p)r_T(p)\), so the actual overlap is at least the auxiliary one. The Hilbert-space comparison above therefore gives the stronger signed error bound
\[
0\le\mathbb E[Y_{\sqrt s}Y_{\sqrt T}]-\mathcal C(s,T)
\le Ce^{-cs}\qquad(T\ge s\ge1).
\tag{5.4a}
\]
Equation (4.6) proves (1.6).

There is a matching infinitesimal interpretation. Under the marginal measure \(r_s(p)^2\rho(dp)/F(s)\), define

\[
\pi_{s,p}(a)=\frac{e^{-sA_a(p)/2}}{r_s(p)},\qquad
m_s(p)=\sum_a\pi_{s,p}(a)A_a(p).
\]

Differentiating \(\mathsf B_s\) in \(t=\tfrac12\log s\) gives the multiplier \(u_N-sm_s(p)\). Given \(p\), the indices \(a,b\) in \(\nu_s\) are independent with law \(\pi_{s,p}\). Conditional variance decomposition therefore gives the exact relation

\[
v_N=\|\dot Y_N\|_2^2+
\frac{s^2}{2}\int\operatorname{Var}_{\pi_{s,p}}(A_a(p))
                          \frac{r_s(p)^2\rho(dp)}{F(s)}.
\tag{5.5}
\]

The final term is nonnegative and \(O(e^{-cs})\). To see the upper bound, use \(\operatorname{Var}_{\pi}A\le\mathbb E_{\pi}(A-A_0)^2\), then apply (5.3) with the extra fixed polynomial in \(A_a\). The denominator lower bound used in (5.4) again absorbs the remaining powers of \(s\). Equations (3.7), (4.5), and (5.5) imply

\[
0<c\le\|\dot Y_N\|_2^2\le C<\infty
\quad\text{for all sufficiently large }N.
\tag{5.6}
\]

This excludes vanishing or summable dilation speed in the particular coupling that uses one lattice configuration at every scale. Such a speed is not necessary for convergence in law. A limiting field with scale covariance can have a nonconstant dilation orbit in this coupling. Accordingly (5.6) is not a failure of full-sequence law convergence.

## 6. An exact sign for the volume-normalized variance and DLR contact

Set \(\mathcal A_N=\sum_xw_N(x)^2\) and \(j_N=\tfrac12\partial_t\log\mathcal A_N\). There is a sign theorem at this specific normalization:

\[
\boxed{\partial_t\log(V_N/\mathcal A_N)>0}
\qquad(N>0).
\tag{6.1}
\]

Here is a direct lattice proof. In one dimension put

\[
\Theta_N(a)=\sum_{n\in\mathbb Z}e^{-(n-a)^2/N^2},\quad
q=e^{-\pi^2N^2}\in(0,1),\quad
r(N)=\frac{\Theta_N(1/2)}{\Theta_N(0)}.
\]

Poisson summation and the Jacobi products give

\[
r(N)=\frac{\theta_4(0,q)}{\theta_3(0,q)}
=\prod_{n=1}^{\infty}
 \left(\frac{1-q^{2n-1}}{1+q^{2n-1}}\right)^2.
\tag{6.2}
\]

The products are the \(z=0\) cases of [NIST DLMF, equations (20.5.3)--(20.5.4)](https://dlmf.nist.gov/20.5). For an explicit differentiation check, put \(m=2n-1\). On each compact scale interval \(N\in[a,b]\subset(0,\infty)\), one has \(q\le q_a<1\). The logarithmic product terms are bounded by \(C_aq_a^m\), and their \(N\)-derivatives by \(C_{a,b}m q_a^m\). Both series converge absolutely and uniformly. Consequently
\[
\frac{d}{dN}\log r(N)
=8\pi^2N\sum_{n=1}^{\infty}
  \frac{(2n-1)q^{2n-1}}{1-q^{2(2n-1)}}>0.
\tag{6.2a}
\]
This establishes strict monotonicity without differentiating a merely pointwise convergent product.

For \(z\in\mathbb Z^3\), let \(o(z)\) be the number of its odd coordinates. Factorization of the inner sum in (2.3) gives

\[
\frac{V_N}{\mathcal A_N}
=\sum_zG(z)e^{-|z|^2/(4N^2)}r(N)^{o(z)}.
\tag{6.3}
\]

Every summand is nondecreasing. For each \(z\ne0\) with \(G(z)>0\), its Gaussian factor has strictly positive derivative. In the prescribed ferromagnet \(G(e_1)>0\), so the derivative of the sum is strictly positive. Termwise differentiation is justified on compact scale intervals by Gaussian summability. This proves (6.1).

Now use the local DLR score from `dlr-score-structure.md`:

\[
D_x=\sigma_x-\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
\quad
\kappa=\mathbb E\operatorname{sech}^2\!\left(
                     \beta_c\sum_{y\sim0}\sigma_y\right)>0,
\quad
T_N=\frac{\sum_xw_N(x)D_x}{\kappa b_G(N)\mathcal A_N}.
\tag{6.4}
\]

The exact contact identity \(\mathbb E[D_x\sigma_y]=\kappa\mathbf1_{\{x=y\}}\) implies \(\mathbb E[T_NY_N]=1\) and

\[
\boxed{
\mathbb E[T_N\dot Y_N]
=j_N-k_N
=-\tfrac12\partial_t\log(V_N/\mathcal A_N)<0.}
\tag{6.5}
\]

Indeed the derivative of the raw source contributes \(\sum_xw_N(x)\dot w_N(x)/\mathcal A_N=j_N\), and the derivative of its variance normalization contributes \(-k_N\). The signed identity is valid at every positive real scale.

Poisson summation also gives \(j_N=3/2+O(e^{-cN^2})\). Hence (6.5) supplies \(k_N\ge3/2-Ce^{-cN^2}\). It does not compare \(k_N\) with the unknown critical value that would be needed for a fixed pure power. In particular, the volume exponent \(3/2\) is not identified with the normalization exponent in the original problem.

## 7. What the new restrictions leave unresolved

Equations (1.3)--(1.7) constrain the actual Gaussian variance at every large scale. Equation (6.5) has a definite sign at every scale. The remaining centered drift in the exact representation is

\[
\dot k_N=2(v_N-u_N).
\tag{7.1}
\]

The proof establishes a positive lower bound on \(v_N\) and bounds both \(v_N\) and \(u_N\). It does not compare their difference with zero or make that difference integrable over \(d\log N\). Similarly, monotonicity of \(V_N/\mathcal A_N\) does not provide monotonicity after division by an unknown anomalous power.

The strict Laplace curvature is compatible with a homogeneous power: for \(F(s)=Cs^{-\alpha}\), one has \(u=v=\alpha\), so \(k=3-\alpha\) is constant while (1.3) can remain strict. Thus a positive variance of the radial spectral energy is not itself an obstruction to scale invariance. No alternative-model construction is needed for this logical distinction.

The estimates supply new native curvature, overlap, and signed-contact information. They do not presently close the fixed-power amplitude or full-sequence limit problem.
