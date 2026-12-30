# Boundary prediction and Gaussian realization rank

Ising 3.3.7, batch 001. Research date: 2026-10-08 UTC / 2026-10-09 Asia/Shanghai.

**Status.** The explicit projection constant and rank bounds below are proved analytic statements. Their application to the original critical Ising field retains a boundary-information limit condition which has not been proved. This note neither constructs the requested scaling limit nor excludes its Gaussian branch. The qualitative Gaussian boundary-Markov obstruction and microscopic plane factorization are inherited results, independently checked only at the interfaces cited below.

## 1. Mathematical connection and provenance

The connection is to linear prediction and finite-dimensional realization theory. A reflected covariance kernel is a Gram kernel of decaying modes. A finite-dimensional Gaussian state at a separating surface can transmit only a finite-rank cross covariance. For a Riesz covariance with an anomalous dimension, the relaxation-rate measure has continuous support, giving a strict rank hierarchy.

The exact Ising object is the conditional magnetization given every spin on a coordinate plane. The field-theoretic question is whether this complete microscopic boundary state is represented by the declared continuum spin trace and any proposed auxiliary field. The required representation does not follow from convergence of bulk Schwinger functions.

The following prior texts were consulted at repository snapshot
\(\mathtt{c9944366f9ac6b5638989af62821d8ec0cfbe0e9}\).

- [Ising -2, boundary information, equations (23)–(28)](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-2/msg/boundary-information.md) already proves the positive trace residual by a continuous mixture of exponential covariances and separates it from the missing microscopic saturation estimate.
- [Ising -2, Gaussian locality transfer](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-2/msg/gaussian-locality-transfer.md) proves a stronger qualitative statement involving the completed Gaussian boundary germ and fractional precision. This note does not reprove or extend that germ theorem.
- [Ising 3.3.3, full-plane Hilbert reconstruction, IHR22–23a](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md) supplies the actual critical whole-plane conditional product. The finite comparison and infinite-volume passage in that section were read, rather than inferring the result from a status label.
- [Ising 3.3.2, conditional boundary projection, CP1–CP17](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md) gives the missing projection-continuity criterion and a finite noisy-observation implementation.

No repository-wide or historical priority is asserted. The additional calculation here is the closed projection constant, its conditional nonlinear-response interpretation, and an explicit quantitative hierarchy for finite Gaussian boundary states.

## 2. Covariance and the plane Hilbert space

Write \(x=(t,z)\in\mathbb R\times\mathbb R^2\), let \(P=\{t=0\}\), and use
\[
 C(x,y)=|x-y|^{-2\Delta},\qquad \tfrac12<\Delta<1.
 \tag{P1}
\]
The Fourier convention on the plane is
\(\widehat h(k)=\int e^{-ik\cdot z}h(z)\,dz\), with inverse factor \((2\pi)^{-2}\).

The plane covariance \(c(z)=|z|^{-2\Delta}\) is locally integrable. Its positive Fourier density is
\[
 \widehat c(k)=A_\Delta |k|^{2\Delta-2},
 \qquad
 A_\Delta=2^{2-2\Delta}\pi
       \frac{\Gamma(1-\Delta)}{\Gamma(\Delta)}.
 \tag{P2}
\]
Thus the trace first-chaos space has coefficient norm
\[
 \|h\|_P^2=(2\pi)^{-2}\int
        |\widehat h(k)|^2\widehat c(k)\,dk.
 \tag{P3}
\]
This Hilbert space can be defined from the covariance without Gaussianity. For the centered Gaussian field with covariance (P1), its elements index the closed linear span of the plane trace.

A continuum point value is not an \(L^2\) random variable. Accordingly, the calculations below define the limiting *regression representer* of a point through bulk mollification; they never assign a finite variance to \(\Phi(R,0)\).

For \(R>0\), the covariance profile against the plane is
\[
 b_R(z)=(R^2+|z|^2)^{-\Delta}.
\]
The Laplace representation of the power, followed by the two-dimensional Gaussian Fourier integral, gives
\[
 \widehat b_R(k)
 =\frac{\pi}{\Gamma(\Delta)}
   \int_0^\infty u^{\Delta-2}
        e^{-R^2u-|k|^2/(4u)}\,du
 =\frac{2\pi}{\Gamma(\Delta)}
   \left(\frac{|k|}{2R}\right)^{\Delta-1}
        K_{1-\Delta}(R|k|).
 \tag{P4}
\]
The functional \(h\mapsto\int b_Rh\) is continuous in (P3), as is also proved by the finite norm calculation below. Its representing coefficient has Fourier transform
\(\widehat\ell_R=\widehat b_R/\widehat c\).

## 3. Exact projection constant

The regression coefficient is explicitly the positive fractional Poisson kernel
\[
 p_R(z)=\frac{1-\Delta}{\pi}
       \frac{R^{2-2\Delta}}{(R^2+|z|^2)^{2-\Delta}},
 \qquad \int_{\mathbb R^2}p_R(z)\,dz=1.
 \tag{P4a}
\]
Its Fourier transform equals \(\widehat b_R/\widehat c\): apply the same Gaussian integral as in (P4), now to exponent \(2-\Delta\), and use \(\Gamma(2-\Delta)=(1-\Delta)\Gamma(1-\Delta)\). This also proves \(c*p_R=b_R\) as a tempered-distribution identity. The squared norm has the direct real-space evaluation
\[
 L_\Delta(R)=\int_{\mathbb R^2}p_R(z)b_R(z)\,dz
 =\frac{1-\Delta}{\pi}R^{2-2\Delta}
      \int_{\mathbb R^2}(R^2+|z|^2)^{-2}\,dz
 =(1-\Delta)R^{-2\Delta}.
 \tag{P4b}
\]
The corresponding Fourier calculation, useful for the rank comparison, is
\[
\begin{aligned}
 L_\Delta(R)
 &= (2\pi)^{-2}\int_{\mathbb R^2}
          \frac{|\widehat b_R(k)|^2}{\widehat c(k)}\,dk\\
 &=\frac{2R^{-2\Delta}}{\Gamma(\Delta)\Gamma(1-\Delta)}
       \int_0^\infty uK_{1-\Delta}(u)^2\,du\\
 &=\boxed{(1-\Delta)R^{-2\Delta}}.
 \tag{P5}
\end{aligned}
\]
For completeness, the integral identity used here has a direct proof. For \(|\nu|<1\),
\[
 K_\nu(u)=\frac12\left(\frac u2\right)^\nu
       \int_0^\infty s^{-\nu-1}e^{-s-u^2/(4s)}\,ds .
\]
Squaring, integrating \(u^{2\nu+1}\), and using \(v=s+t,\ w=s/(s+t)\), with Tonelli for the positive integrand, gives
\[
 \int_0^\infty uK_\nu(u)^2\,du
 =\frac12\Gamma(1+\nu)\Gamma(1-\nu).
 \tag{P6}
\]
Taking \(\nu=1-\Delta\) proves (P5).

Let \(f_\epsilon\) be a nonnegative smooth unit-mass mollifier around \((R,0)\), supported a positive distance from \(P\), and let \(U_\epsilon=\Phi(f_\epsilon)\). Its linear projection onto the complete plane trace converges in \(L^2\) to the random variable indexed by \(\ell_R\). One can verify this directly in (P3): the representing profiles average translates of \(b_t\) with \(t\) in a fixed compact subinterval of \((0,\infty)\). The multiplier in (P4) is continuous in \(t\) and the tangential translation. Uniform exponential decay at large \(|k|\), together with the integrable small-\(|k|\) bound \(|k|^{2\Delta-2}\), gives dominated convergence.

The reflected covariance has a different finite limit:
\[
 \lim_{\epsilon\downarrow0}
 E[U_\epsilon\,\theta U_\epsilon]=(2R)^{-2\Delta}.
 \tag{P7}
\]
Hence the Gaussian conditional reflected residual tends to
\[
 \boxed{
 d_\Delta(R)
  =\big[2^{-2\Delta}-(1-\Delta)\big]R^{-2\Delta}>0.
 }
 \tag{P8}
\]
The fractional residual relative to the reflected covariance is
\[
 \boxed{\eta_\Delta=1-2^{2\Delta}(1-\Delta)>0.}
 \tag{P9}
\]
Indeed \(2^{2\Delta}(1-\Delta)=1\) at \(\Delta=1/2\), and its logarithmic derivative is
\(2\log2-(1-\Delta)^{-1}<0\) on the specified interval. The endpoint \(\Delta=1/2\) recovers the ordinary free-field equality. The endpoint \(\Delta=1\), where the trace is no longer covered by (P2)–(P3), is not included.

## 4. Conditional nonlinear boundary response

Suppose a real field with covariance (P1) has an \(L^2\) plane trace \(T\), reflection invariance, and the following *additional* Markov property: its two open half-fields are conditionally independent given the completed sigma-field generated by \(T\). These assumptions are not proved for the scaling limit in the problem.

Put \(m_\epsilon=E[U_\epsilon\mid T]\), and let \(l_\epsilon\) be the linear projection of \(U_\epsilon\) onto the plane trace. Reflection fixes every plane coordinate. Therefore
\[
 \|m_\epsilon\|_2^2=E[U_\epsilon\theta U_\epsilon],
 \qquad
 \|m_\epsilon-l_\epsilon\|_2^2
 =E[U_\epsilon\theta U_\epsilon]-\|l_\epsilon\|_2^2.
 \tag{P10}
\]
The first equality is the conditional product; the second is nested orthogonal projection. Consequently
\[
 \lim_{\epsilon\downarrow0}
     \|m_\epsilon-l_\epsilon\|_2^2=d_\Delta(R).
 \tag{P11}
\]
There is even an \(L^2\) limiting conditional magnetization \(m_R\): for two mollifier scales, the same conditional product gives
\(E[m_\epsilon m_{\epsilon'}]=E[U_\epsilon\theta U_{\epsilon'}]\to(2R)^{-2\Delta}\).
Thus \(m_\epsilon\) is Cauchy although \(U_\epsilon\) itself has diverging variance.

In a jointly Gaussian field every conditional mean on the Gaussian trace is linear, contradicting (P11). In a non-Gaussian field satisfying these extra boundary assumptions, (P11) instead specifies exactly the nonlinearity that must be retained. This is a quantitative conditional diagnostic, not a proof that the Ising limit has this boundary property.

## 5. The relaxation-rate measure

Set \(\rho=3/2-\Delta\in(1/2,1)\). Up to an irrelevant positive normalization, the full Fourier covariance is
\((\omega^2+|k|^2)^{-\rho}\). For fixed tangential frequency magnitude \(q>0\), the inverse normal Fourier transform is
\[
 Q_q(t)=\frac1{2\pi}\int_{\mathbb R}
        e^{i\omega t}(\omega^2+q^2)^{-\rho}\,d\omega
 =\frac{\sin(\pi\rho)}{\pi}
       \int_q^\infty e^{-r|t|}(r^2-q^2)^{-\rho}\,dr .
 \tag{P12}
\]
A self-contained derivation is the resolvent identity
\[
 z^{-\rho}=\frac{\sin(\pi\rho)}{\pi}
          \int_0^\infty \frac{s^{-\rho}}{z+s}\,ds,
 \quad z>0,
\]
followed by the normal Fourier transform of
\((\omega^2+r^2)^{-1}\), which is \(e^{-r|t|}/(2r)\), and \(s=r^2-q^2\).

The integral is finite at \(t=0\) precisely within the indicated range of \(\rho\). Define the probability measure
\[
 \nu_q(dr)=Z_q^{-1}(r^2-q^2)^{-\rho}\mathbf1_{\{r>q\}}\,dr,
 \qquad
 Z_q=\frac12q^{1-2\rho}B(\rho-\tfrac12,1-\rho).
 \tag{P13}
\]
Then \(Q_q(t)/Q_q(0)=\int e^{-r|t|}\nu_q(dr)\). Its continuous positive density, rather than a formal analogy to a Markov process, is the structural input for the next theorem.

## 6. Strict rank hierarchy and quantitative certificate

For distinct \(t_1,\ldots,t_N>0\), define
\[
 H_{ij}=\frac{Q_q(t_i+t_j)}{Q_q(0)}
       =\int e^{-rt_i}e^{-rt_j}\nu_q(dr).
 \tag{P14}
\]
This matrix is positive definite. If a real vector \(a\) had \(a^\mathsf THa=0\), the exponential polynomial
\(\sum_i a_i e^{-t_ir}\) would vanish almost everywhere on \((q,\infty)\), hence everywhere there by analyticity. Ordering the \(t_i\) and successively multiplying by the slowest exponential and sending \(r\to\infty\) forces every coefficient to vanish.

The scalar trace predicts a rank-one part \(v_iv_j\), where
\(v_i=Q_q(t_i)/Q_q(0)\). Its residual
\[
 H-vv^\mathsf T
   =\operatorname{Cov}_{\nu_q}
          (e^{-rt_i},e^{-rt_j})_{i,j=1}^N
 \tag{P15}
\]
is also positive definite. The same argument applies to
\(\{1,e^{-t_1r},\ldots,e^{-t_Nr}\}\). Thus no finite list of distinct positive heights exhausts the hidden normal-rate directions.

Here is an explicit lower bound, without a numerical positivity assumption. Let \(t_i=t_0+(i-1)h\), \(t_0,h>0\), and choose ordered disjoint intervals
\(I_j=[\ell_j,u_j]\subset(q,\infty)\), \(u_i<\ell_j\) for \(i<j\). Put \(p_j=\nu_q(I_j)>0\). Expansion of both determinants and integration gives the Gram determinant identity
\[
 \det H=\frac1{N!}\int
 e^{-2t_0\sum_jr_j}
 \prod_{i<j}(e^{-hr_i}-e^{-hr_j})^2
       \prod_j\nu_q(dr_j).
 \tag{P16}
\]
Keeping all \(N!\) permutations of \(I_1\times\cdots\times I_N\) proves
\[
 \det H\ge
 e^{-2t_0\sum_j u_j}
 \left(\prod_jp_j\right)
 \prod_{i<j}(e^{-hu_i}-e^{-h\ell_j})^2
 =:\mathcal D_{N,\rho,q}>0.
 \tag{P17}
\]
Since \(\operatorname{tr}H\le N\),
\[
 \lambda_{\min}(H)\ge
       \mathcal D_{N,\rho,q}/N^{N-1}>0 .
 \tag{P18}
\]
For any matrix \(A\) of rank at most \(N-1\),
\[
 \|H-A\|_{\rm op}\ge\lambda_{\min}(H).
 \tag{P19}
\]
Indeed a unit vector in the null space of \(A\) gives this inequality immediately. Taking \(t_i=i/q\) and \(I_j=q[1+j,\,1+j+1/2]\) makes (P17)–(P18) scale independent: after \(r=qs\) their constants depend only on \(N,\rho\).

For (P15) with \(t_i=ih\), the determinant equals the Gram determinant of \(\{1,e^{-hr},\ldots,e^{-Nhr}\}\) by the Schur complement. The same proof uses \(N+1\) intervals and no \(t_0\) exponential factor. This gives a strictly positive quantitative residual at every finite stage.

## 7. Meaning of a finite Gaussian boundary state

A Gaussian conditional-independence statement has a precise rank consequence. Let \((U,V,B)\) be jointly centered Gaussian, with \(U,V\in\mathbb R^N\) and \(B\in\mathbb R^m\). If \(U\) and \(V\) are conditionally independent given \(B\), then
\[
 \operatorname{Cov}(U,V)
 =\operatorname{Cov}(U,B)\,
       \operatorname{Cov}(B)^\dagger\,
       \operatorname{Cov}(B,V),
 \tag{P20}
\]
where the Moore–Penrose inverse includes singular \(B\). The cross matrix has rank at most \(m\). Consequently a covariance (P14) at \(N=m+1\) cannot be transmitted by such a state, and (P19) bounds the error of any proposed exact Gaussian factorization.

An individual continuous Fourier mode is a spectral fiber, not a random variable in the physical field probability space. Two valid applications must be distinguished.

**Spectral application.** If a proposed collection of \(m\) Gaussian plane fields is jointly stationary in the tangential direction and Gaussian conditioning is represented by its decomposable spectral projection, its boundary state at almost every momentum has multiplicity at most \(m\). Equation (P20) then applies fiberwise. The strict rank of (P14) rules out conditional separation at almost every \(q>0\). This statement requires the translation-covariant Gaussian representation; it does not cover arbitrary non-Gaussian encodings of an entire plane.

**Finite observable application.** Choose a common real Schwartz tangential test \(h\) whose Fourier transform is nonzero and supported in an annulus, and a common nonnegative smooth normal mollifier \(\eta\) supported in \((-\epsilon,\epsilon)\). Place its \(N\) translates at distinct heights \(t_i>\epsilon\), and define \(U_i\) and their reflected counterparts \(V_i\). Formula (P12) and tangential Fourier integration express their cross covariance as the strict Gram matrix of \(e^{-t_ir}\) under the positive measure
\[
 \left[\int_{|k|<r}|\widehat h(k)|^2
          (r^2-|k|^2)^{-\rho}\,dk\right]
 \left[\int\eta(s)e^{-rs}\,ds\right]^2dr
 \tag{P21}
\]
times one fixed positive constant. The necessary exponential factors in (P14) make each entry finite. The measure has continuous positive support on an interval, so the proof of strict rank still applies. No \(m\)-dimensional jointly Gaussian *random vector* can separate these two \(N=m+1\) vectors. This finite statement does not rule out a whole plane field, which has infinitely many tangential degrees of freedom.

The obstruction is sharp in state dimension. Here is a precise infinite-dimensional Gaussian realization, without a pointwise independent variable at each continuous rate. Let \(W\) be real Gaussian white noise on \((q,\infty)\times\mathbb R\) with control measure \(\nu_q(dr)\,ds\), and set
\[
 X(t)=\int\sqrt{2r}\,e^{-r(t-s)}\mathbf1_{\{s\le t\}}\,W(dr,ds).
 \tag{P21a}
\]
Its covariance is \(\int e^{-r|t-u|}\nu_q(dr)\). The boundary state is the isonormal Gaussian family
\[
 B(h)=\int h(r)\sqrt{2r}\,e^{rs}\mathbf1_{\{s\le0\}}\,W(dr,ds),
 \qquad h\in L^2(\nu_q).
 \tag{P21b}
\]
For \(t\ge0\), \(X(t)=B(e^{-rt})\) plus the integral over \(0<s\le t\), which is independent of all past noise. Thus the complete \(B\) separates past and future; the state has infinitely many rate directions. Finite mixtures give finite-rank approximations. This is a Gaussian reference mechanism, not a representation theorem for the specified Ising model.

## 8. Actual Ising interface and remaining estimate

Let \(P_{\mathbb Z}=\{x_1=0\}\) and let \(\theta\) reflect \(x_1\). In the specified critical free state, the inherited half-space result gives, for every real square-integrable upper-half target \(F\),
\[
 E[F\,\theta F]
     =\|E[F\mid\sigma_{P_{\mathbb Z}}]\|_2^2.
 \tag{P22}
\]
For a finite linear collection of plane spins, or its closed linear span, define \(L(F)\) as the linear-projection energy. Then
\[
 E[F\,\theta F]-L(F)
  =\|E[F\mid\sigma_{P_{\mathbb Z}}]-P_{\rm linear}F\|_2^2
  \ge0.
 \tag{P23}
\]
This identity is exact in the original model. It does not identify its scaling limit with (P5): optimizing over all microscopic linear coefficients before passing to the limit needs an upper bound, not only convergence for each fixed smooth coefficient.

There is a precise, weaker lattice consequence for the explicit positive decoder (P4a). Suppose the required plane, mixed, and reflected covariance limits hold, including the tail control needed for \(p_R\); alternatively take fixed compact truncations before removing that cutoff. Choose integers \(n_a\) with \(an_a\to R\), put \(U_a=c\,a^{-\Delta}\sigma_{(n_a,0,0)}\), \(M_a=E[U_a\mid\sigma_{P_{\mathbb Z}}]\), and
\[
 Z_a=c\,a^{2-\Delta}\sum_{z\in\mathbb Z^2}p_R(az)\sigma_{(0,z)}.
\]
The assumptions here are covariance assumptions, not an assertion that an unsmeared continuum point field exists. Exact conditional projection gives
\[
 E|M_a-Z_a|^2
 =E[U_a\theta U_a]-2E[U_aZ_a]+E[Z_a^2]
 \longrightarrow d_\Delta(R).
 \tag{P24}
\]
For a fixed smooth bulk source, the same assertion uses the positive kernel obtained by averaging translates of \(p_R\) over that source. Thus the closed constant quantifies the risk of an explicit macroscopic decoder. If \(L_a\) is the *optimal microscopic* linear-prediction energy, this trial only proves \(\liminf L_a\ge L_\Delta(R)\), hence
\[
 \limsup\big(E[U_a\theta U_a]-L_a\big)\le d_\Delta(R).
 \tag{P25}
\]
The direction is an upper bound on the nonlinear residual. It cannot be reversed into a positive non-Gaussianity witness without an additional upper bound on \(L_a\).

For the continuum-trace version (P11), an even stronger issue remains. A sufficient condition is uniform approximation of the microscopic conditional mean by fixed finite continuous functions of the declared continuum boundary observations, with the lattice limit taken first. The exact variational criterion is CP6/CP14 in the cited peer source. Gaussian convergence of fixed bulk moments, positivity of two-point functions, and fixed-lattice recovery of every boundary spin do not prove it.

The hierarchy (P14)–(P21) gives a test for proposed boundary closures. A finite Gaussian auxiliary state cannot supply the missing information at all normal scales. A successful route must prove the relevant scalar boundary sufficiency, retain an adequate infinite boundary state with an additional mechanism excluding the Gaussian model, or find another original-model estimate. The rank calculation by itself supplies none of those alternatives.

## 9. Check and continuation

The point-regression constant, exponent sign, strict rank argument, determinant lower bound, and Gaussian factorization were independently checked in [the review](../msg/plane-projection-review.md). The accompanying [calculation](../check/plane_rank.py) evaluates the Bessel integral and finite Gram examples; its output is a numerical cross-check, not the proof of positivity or of an infinite-volume assertion.

The next useful lattice question is whether the nonlinear residual in (P23), for a fixed bulk source, admits approximation by a controlled class of macroscopic boundary observables uniformly in lattice spacing. Revisiting the already-proved qualitative Markov obstruction without such an estimate would not advance this route.

