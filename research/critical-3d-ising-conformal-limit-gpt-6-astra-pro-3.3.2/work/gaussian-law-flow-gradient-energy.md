# The Gaussian-source law flow and its conditional gradient energy

Date: 2026-10-06. The state is the prescribed critical, zero-field, infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\). All scales \(N>0\) below are real. This note proves an exponentially accurate law-flow identity for the actual centered Gaussian source, an exact nonnegative correction in its mean gradient energy, and a necessary negative cumulative kinetic four-point response. No spin scaling limit or power law is assumed.

## 1. Actual source, moving center, and heat identity

Let

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\qquad b_N=V_N^{-1/2}.
\]

For a continuous center \(a\in\mathbb R^3\), define

\[
X_N(a)=b_N\sum_{x\in\mathbb Z^3}e^{-|x-a|^2/(2N^2)}\sigma_x,\qquad Y_N=X_N(0),\qquad M_N(z,a)=\mathbb Ee^{zX_N(a)}.
\tag{1.1}
\]

The normalization \(b_N\) is always the variance normalization at center zero; it is not changed when \(a\) varies. Thus \(\mathbb EY_N^2=1\), whereas the off-center variance can differ from one. Write \(M_N(z)=M_N(z,0)\), \(t=\log N\), and

\[
k_N=\tfrac12\partial_t\log V_N,\qquad c_N=3-k_N,
\qquad K_N=N^2\sum_{i=1}^3(\partial_{a_i}X_N(0))^2\ge0.
\tag{1.2}
\]

At each fixed scale all source sums and their center and scale derivatives converge absolutely. Direct differentiation of the Gaussian weight proves the exact identity

\[
\boxed{\partial_tX_N(a)=N^2\Delta_aX_N(a)+c_NX_N(a).}
\tag{1.3}
\]

The lattice does not make the law of \(X_N(a)\) invariant under every real translation of \(a\). It does make \(a\mapsto M_N(z,a)\) one-periodic in each coordinate, by integer stationarity. The next section controls the error in treating this particular smoothed marginal as constant in its center.

## 2. A width-\(N\) complex-center strip suppresses every nonzero center mode

The Gaussian variance comparison already proved in `gaussian-variance-spectral-coercivity.md` gives, uniformly at large real scales,

\[
V_N\asymp N^3\chi_{\lfloor N\rfloor},\qquad V_{\lambda N}/V_N\le C_\lambda
\quad\text{for every fixed }\lambda\ge1.
\tag{2.1}
\]

The second statement follows from the single-constant all-ratio sliding infrared bound. For real \(u\in[0,1]^3\), the elementary estimate \(|x-u|^2\ge\tfrac12|x|^2-|u|^2\) implies

\[
e^{-|x-u|^2/(2N^2)}\le e^{3/(2N^2)}e^{-|x|^2/(4N^2)}.
\]

Positivity of \(G\) and (2.1) consequently give

\[
\sup_{u\in\mathbb R^3}\mathbb EX_N(u)^2\le C
\tag{2.2}
\]

at large scales, where integer stationarity reduces the supremum to the unit cube. No limiting translation symmetry is invoked.

Complexify the center bilinearly: for \(a=u+iv\in\mathbb C^3\), the exponent uses \(\sum_i(x_i-a_i)^2\), without complex conjugation. Then

\[
\left|e^{-\sum_i(x_i-a_i)^2/(2N^2)}\right|=e^{|v|^2/(2N^2)}e^{-|x-u|^2/(2N^2)}.
\tag{2.3}
\]

For every fixed \(R<\infty\), there is a constant \(C_R\) such that

\[
\boxed{
|M_N(z,u+iv)|\le C_R\qquad (|z|\le R,\ |v_i|\le N, u\in\mathbb R^3).
}
\tag{2.4}
\]

To justify (2.4), write \(\operatorname{Re}(zX_N(a))\) as a real signed spin source. Its coefficient at \(x\) has absolute value at most \(|z|b_Ne^{|v|^2/(2N^2)}e^{-|x-u|^2/(2N^2)}\). The usual Ising pairing bound, applied termwise to the even exponential series and the absolute coefficients, bounds its moment generating function by the exponential of one-half of the corresponding positive covariance quadratic form. By (2.2)--(2.3), that form is at most \(CR^2e^3\). Hence

\[
|\mathbb Ee^{zX_N(a)}|\le\mathbb Ee^{\operatorname{Re}(zX_N(a))}\le e^{C'R^2}.
\]

At fixed \(N\), source summability on compact complex-center sets gives analyticity of \(M_N\) in all center coordinates. The above uniform estimate supplies the bounds needed for the following contour shifts.

Let \(\widehat M_N(z,m)\) be the \(m\)-th Fourier coefficient in the real center, for \(m\in\mathbb Z^3\). Shift the contour in coordinate \(i\) to imaginary part \(-N\operatorname{sgn}(m_i)\). Periodicity cancels the vertical sides and (2.4) yields

\[
\boxed{|\widehat M_N(z,m)|\le C_R e^{-2\pi N|m|_1}.}
\tag{2.5}
\]

The Fourier series and every fixed-order real center derivative therefore converge absolutely. If

\[
M_N^{\mathrm{av},0}(z)=\int_{[0,1]^3}M_N(z,a)\,da,
\]

then

\[
\sup_{a\in\mathbb R^3}|M_N(z,a)-M_N^{\mathrm{av},0}(z)|+\sup_{a\in\mathbb R^3}|\Delta_aM_N(z,a)|\le C_Re^{-2\pi N}.
\tag{2.6}
\]

For the derivative term, sum \(4\pi^2|m|^2e^{-2\pi N|m|_1}\) over nonzero modes. The corresponding estimates for any fixed number of \(z\)-derivatives follow by Cauchy's formula on a slightly larger fixed \(z\)-disk.

This result controls the entire scalar moment generating function on every compact complex disk. It does not identify a limiting field or assert exact continuous translation invariance at finite lattice spacing. The comparison is exponentially small because this source is Gaussian and analytic in its center; a general smooth compact source is outside this argument.

## 3. The exact mean-energy correction is nonnegative

The Gaussian variance proof uses a positive lattice spectral probability measure \(\rho\) on \([ -\pi,\pi)^3\), so that \(G(x)=\int e^{ip\cdot x}\rho(dp)\). Put \(s=N^2\) and

\[
q_m(p)=p+2\pi m,\qquad A_m(p)=|q_m(p)|^2,\qquad r_s(p)=\sum_{m\in\mathbb Z^3}e^{-sA_m(p)/2},
\]

\[
F(s)=\frac{V_{\sqrt s}}{(2\pi)^3s^3}=\int r_s(p)^2\rho(dp),\qquad \pi_{s,p}(m)=\frac{e^{-sA_m(p)/2}}{r_s(p)}.
\tag{3.1}
\]

The exact differentiated Laplace identity from that proof is

\[
c_N=s\int\sum_m\pi_{s,p}(m)|q_m(p)|^2\,\frac{r_s(p)^2\rho(dp)}{F(s)}.
\tag{3.2}
\]

Poisson summation for the source with continuous center gives

\[
\sum_xe^{-|x-a|^2/(2s)}e^{ip\cdot x}=(2\pi)^{3/2}s^{3/2}\sum_me^{-sA_m(p)/2}e^{iq_m(p)\cdot a}.
\tag{3.3}
\]

Differentiating in \(a\) at zero and using the covariance spectral representation yields

\[
\mathbb EK_N=s\int\left|\sum_m\pi_{s,p}(m)q_m(p)\right|^2\frac{r_s(p)^2\rho(dp)}{F(s)}.
\tag{3.4}
\]

Hence

\[
\boxed{
a_N:=c_N-\mathbb EK_N=s\int\operatorname{Var}_{\pi_{s,p}}(q_m(p))\frac{r_s(p)^2\rho(dp)}{F(s)}\ge0.
}
\tag{3.5}
\]

Variance here is the sum of the coordinate variances of the vector \(q_m\). This is an exact identity, rather than a convention-dependent comparison of auxiliary energies.

For every nonzero \(m\) and \(p\in[-\pi,\pi)^3\), \(A_m(p)\ge\pi^2\). The Gaussian-sum estimates in the variance proof give \(\sup_pr_s(p)\le C\), and the nonzero-index sum, with any fixed polynomial factor in \(A_m\), is at most \(Ce^{-cs}\). Since \(F(s)\ge cs^{-3/2}\), as seen by retaining the on-site contribution in \(V_{\sqrt s}\), (3.5) implies

\[
\boxed{0\le a_N\le Ce^{-cN^2}.}
\tag{3.6}
\]

For example, bound the conditional vector variance by \(\sum_m\pi_{s,p}(m)|q_m-q_0|^2\); only nonzero indices remain, and the preceding Gaussian estimate applies. The powers of \(s\) are absorbed by reducing the positive exponential constant.

The previous strict variance-curvature theorem also gives \(d_0\le c_N\le3\) at large scales. Thus

\[
0<c\le\mathbb EK_N\le C<\infty.
\tag{3.7}
\]

Every fixed moment of \(K_N\) is uniformly bounded. Indeed

\[
N\partial_{a_i}X_N(0)=b_N\sum_x(x_i/N)e^{-|x|^2/(2N^2)}\sigma_x.
\]

The absolute weight is bounded by \(Ce^{-|x|^2/(4N^2)}\). Positive covariance comparison (2.1) and the pairing moment bound give uniform moments of this signed linear source, and hence of its square and the sum of the three squares. The same argument and Cauchy--Schwarz show \(\sup_{|z|\le R}\mathbb E[K_Ne^{\operatorname{Re}(zY_N)}]\le C_R\).

## 4. An exponentially accurate actual law-flow equation

From (1.3), differentiation of the moment generating function gives

\[
\partial_tM_N(z)=c_Nz\partial_zM_N(z)+N^2z\mathbb E[\Delta_aX_N(0)e^{zY_N}].
\]

On the other hand, differentiating twice in its continuous center gives

\[
\Delta_aM_N(z,0)=z\mathbb E[\Delta_aX_N(0)e^{zY_N}]+z^2\mathbb E\left[\sum_i(\partial_{a_i}X_N(0))^2e^{zY_N}\right].
\]

Combining the two exact identities proves

\[
\boxed{
\partial_tM_N(z)=c_Nz\partial_zM_N(z)-z^2\mathbb E[K_Ne^{zY_N}]+R_N(z),\qquad R_N(z)=N^2\Delta_aM_N(z,0).
}
\tag{4.1}
\]

Equation (2.6) yields

\[
\sup_{|z|\le R}|R_N(z)|\le C_R e^{-cN}.
\tag{4.2}
\]

The factors \(N^2\) have been absorbed in the exponential. The error and all its fixed-order \(z\)-derivatives satisfy such a bound. This is an exact identity with an explicitly quantified remainder; the mixed energy transform \(\mathbb E[K_Ne^{zY_N}]\) is the additional actual-model quantity whose law still needs control, so the marginal equation remains unclosed.

The variance cancellation can be made explicit. Set

\[
\widetilde R_N(z)=R_N(z)+a_Nz^2M_N(z).
\tag{4.3}
\]

Using \(\mathbb EK_N=c_N-a_N\), (4.1) becomes

\[
\boxed{
\partial_tM_N(z)=c_N\bigl(zM'_N(z)-z^2M_N(z)\bigr)-z^2\operatorname{Cov}(K_N,e^{zY_N})+\widetilde R_N(z).
}
\tag{4.4}
\]

The error is even in \(z\), has vanishing constant coefficient, and has vanishing quadratic coefficient. To check the latter, compare the coefficient of \(z^2\) in (4.1); \(\partial_t\mathbb EY_N^2=0\) gives \([z^2]R_N=\mathbb EK_N-c_N=-a_N\). By (3.6), (4.2), and Cauchy's estimates on a larger disk,

\[
\boxed{|\widetilde R_N(z)|\le C_R|z|^4e^{-cN}\qquad(|z|\le R).}
\tag{4.5}
\]

In particular no order-\(z^2\) lattice correction is hidden in the non-Gaussian part of the flow.

## 5. The fourth-defect equation is a kinetic connected four-point response

Let \(B_N=3-\mathbb EY_N^4\). Extracting the fourth coefficient in (4.4) gives

\[
\boxed{\partial_tB_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+e_N,\qquad |e_N|\le Ce^{-cN}.}
\tag{5.1}
\]

The coefficient can be checked directly: \([z^4](zM'-z^2M)=(\mathbb EY^4-3)/6=-B/6\), and \([z^2]\operatorname{Cov}(K,e^{zY})=\operatorname{Cov}(K,Y^2)/2\). Multiplying by \(-24\) produces (5.1), including the sign.

Reflection of coordinate \(i\) changes \(\partial_{a_i}X_N(0)\) to its negative and fixes \(Y_N\). Thus \(\mathbb E[Y_N\partial_{a_i}X_N(0)]=0\). Both linear variables are centered, so their fourth cumulant satisfies

\[
\boxed{
\operatorname{Cov}(K_N,Y_N^2)=\sum_{i=1}^3\operatorname{cum}\left(N\partial_{a_i}X_N(0),N\partial_{a_i}X_N(0),Y_N,Y_N\right).
}
\tag{5.2}
\]

The Wick cross terms vanish exactly by reflection. The remaining quantity is an actual connected four-point response with two signed gradient weights and two positive Gaussian weights. Entrywise negativity of the ordinary four-point cumulant does not by itself determine this sum's sign, because the two gradient weights change sign. No matrix or signed-weight strengthening of GHS is assumed.

The identity can also be written in terms of the scalar conditional energy

\[
q_N(y)=\mathbb E[K_N\mid Y_N=y]:\qquad \operatorname{Cov}(K_N,Y_N^2)=\operatorname{Cov}(q_N(Y_N),Y_N^2).
\tag{5.3}
\]

Thus the unresolved law-flow object is a conditional spatial-gradient energy of the actual coarse field, rather than a microscopic score whose full variance diverges.

## 6. The native law forces a negative cumulative energy correlation

The native capacity theorem and weighted radial-growth theorem give

\[
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{6.1}
\]

In particular \(B_N>0\) on the entire sufficiently large real tail. Dividing (5.1) by \(B_N\), the exponentially small error is absolutely integrable in \(t=\log N\): (6.1) eventually bounds \(B_N^{-1}\) by \(N^{3/4}\log(2+N)\), up to a fixed constant. Therefore

\[
\boxed{
\int_{t_0}^{T}\frac{-\operatorname{Cov}(K_{e^t},Y_{e^t}^2)}{B_{e^t}}\,dt
=\frac13\int_{t_0}^{T}c_{e^t}\,dt-\frac1{12}\log\frac{B_{e^T}}{B_{e^{t_0}}}+O_{t_0}(1),
}
\tag{6.2}
\]

where the error is bounded independently of the upper endpoint. In fact the native variance bounds give stronger universal numerical bounds on this time average than the small constant \(d_0\). Let the left side of (6.2) be \(\mathscr J(T)\). Since \(\int_{t_0}^T c_{e^t}\,dt=3(T-t_0)-\tfrac12\log(V_{e^T}/V_{e^{t_0}})\), the same identity is

\[
\mathscr J(T)=(T-t_0)-\frac16\log\frac{V_{e^T}}{V_{e^{t_0}}}-\frac1{12}\log\frac{B_{e^T}}{B_{e^{t_0}}}+O_{t_0}(1).
\tag{6.2a}
\]

The standard infrared upper bound and (2.1) give \(V_N\le CN^5\). The independently adopted first unit's strict susceptibility theorem gives \(\chi_N/N^{4/3}\to\infty\), hence \(V_N/N^{13/3}\to\infty\) by (2.1). Together with \(B_N\le2\) and (6.1), these bounds imply

\[
\boxed{
\frac16\le\liminf_{T\to\infty}\frac{\mathscr J(T)}{T-t_0}\le\limsup_{T\to\infty}\frac{\mathscr J(T)}{T-t_0}\le\frac{49}{144}.
}
\tag{6.3}
\]

For the lower endpoint, insert \(\log V_{e^T}\le5T+O(1)\) and \(\log B_{e^T}\le\log2\) into (6.2a). For the upper endpoint, use \(\log V_{e^T}\ge\tfrac{13}{3}T+o(T)\) and \(\log B_{e^T}\ge-\tfrac34T+o(T)\). The coefficient is \(1-13/18+1/16=49/144\). The actual strict bounds give stronger sublinear remainders, but do not improve these limiting numerical endpoints. The susceptibility theorem is credited below; it is not a new assertion of this note.

Consequently, for every \(0<\eta<1/6\), there are arbitrarily large real scales satisfying

\[
\operatorname{Cov}(K_N,Y_N^2)\le-\eta B_N.
\tag{6.4}
\]

Indeed, if the normalized negative covariance were eventually strictly below \(\eta\), its long-time average could not satisfy (6.3). On every scale in (6.4), Cauchy--Schwarz and \(\operatorname{Var}(Y_N^2)=2-B_N\le2\) give

\[
\boxed{\left\|\mathbb E[K_N\mid Y_N]-\mathbb EK_N\right\|_2\ge\frac{\eta}{\sqrt2}B_N.}
\tag{6.5}
\]

Equations (6.3)--(6.5) are unconditional restrictions on the actual critical law. They show that replacing the conditional gradient energy by its mean with an error \(o(B_N)\) on every large scale is incompatible with the proved source flow and variance curvature. They do not assert a pointwise sign at every scale, a positive limiting \(B_N\), or convergence of the conditional energy.

## 7. Center averaging gives an exactly stationary scalar family

There is an equivalent scalar family for which the spatial integration by parts is exact. Let \(A\) be independent and uniform on \([0,1]^3\), and define the raw averaged variance and its own normalization by

\[
\overline V_N=\int_{[0,1]^3}\mathbb E\left(\sum_xw_N(x-a)\sigma_x\right)^2da,\qquad \overline b_N=\overline V_N^{-1/2},\qquad \overline c_N=3-\tfrac12\partial_t\log\overline V_N.
\tag{7.1}
\]

Put

\[
\overline X_N(a)=\overline b_N\sum_xw_N(x-a-A)\sigma_x,\quad \overline Y_N=\overline X_N(0),\quad \overline K_N=N^2|\nabla_a\overline X_N(0)|^2.
\tag{7.2}
\]

This random field is exactly stationary under all continuous translations of \(a\). Translating \(A\) and reducing it modulo \(\mathbb Z^3\) preserves uniform measure; the accompanying integer spin translation preserves the critical state, even though that integer translation depends on \(A\). Conditional on each value of the phase the translated spin state has the same law, which proves the joint stationarity assertion. Also \(\mathbb E\overline Y_N^2=1\) by the normalization in (7.1).

Integration over \(a\) in (3.3) removes all unequal Poisson-index cross terms. Therefore

\[
\frac{\overline V_N}{(2\pi)^3s^3}=\overline F(s):=\int\sum_me^{-sA_m(p)}\rho(dp),\qquad F(s)-\overline F(s)=\int\sum_{m\ne n}e^{-s(A_m+A_n)/2}\rho(dp)\ge0.
\tag{7.3}
\]

Every unequal pair contains a nonzero index, and its energy is at least \(\pi^2/2\). The same Gaussian bounds and denominator lower bound used in Section 3 prove

\[
\frac{\overline V_N}{V_N}=1+O(e^{-cN^2}),\qquad \frac{\overline b_N}{b_N}=1+O(e^{-cN^2}),\qquad \overline c_N-c_N=O(e^{-cN^2}).
\tag{7.4}
\]

For the logarithmic derivative in the last estimate, differentiation of the unequal-index sum introduces only \(s(A_m+A_n)\), absorbed by a smaller exponential constant. The derivative of the relative error is bounded similarly, using \(|sF'(s)/F(s)|=c_N\le3\). Consequently \(\overline c_N\ge d_0/2\) on the large-scale tail.

The phase-averaged MGF satisfies

\[
\overline M_N(z)=\mathbb Ee^{z\overline Y_N}=\int_{[0,1]^3}M_N\!\left(z\frac{\overline b_N}{b_N},a\right)da.
\]

Equations (2.6) and (7.4), together with a Cauchy bound on the derivative in \(z\), imply

\[
\boxed{\sup_{|z|\le R}|\overline M_N(z)-M_N(z)|\le C_Re^{-cN}.}
\tag{7.5}
\]

Hence these two scalar families have exactly the same subsequential limiting laws, and convergence of one along all real scales is equivalent to convergence of the other. One direct proof is to apply (7.5) on the imaginary axis for characteristic functions, together with tightness from their unit variances. Uniform exponential moment bounds also pass every fixed scalar moment between the families with an exponentially small difference. A mixture of Lee--Yang laws need not be Lee--Yang; no canonical Lee--Yang representation is asserted for \(\overline M_N\).

For every \(C^2\) test with bounded first two derivatives, continuous stationarity and ordinary differentiation give

\[
\mathbb E[\Delta_a\overline X_N(0)\,\varphi'(\overline Y_N)]=-\mathbb E[|\nabla_a\overline X_N(0)|^2\varphi''(\overline Y_N)].
\]

This follows by differentiating \(\mathbb E\varphi(\overline X_N(a))\), which is constant in \(a\). All derivatives are dominated at each fixed scale by the absolutely summable Gaussian source derivatives. Combining this with the heat identity yields the exact scalar equation

\[
\boxed{\partial_t\mathbb E\varphi(\overline Y_N)=\overline c_N\mathbb E[\overline Y_N\varphi'(\overline Y_N)]-\mathbb E[\overline K_N\varphi''(\overline Y_N)].}
\tag{7.6}
\]

The same equality holds for polynomials and exponentials by the finite-scale boundedness of the sources. In particular \(\mathbb E\overline K_N=\overline c_N\), and

\[
\boxed{\partial_t\overline M_N(z)=\overline c_Nz\overline M_N'(z)-z^2\mathbb E[\overline K_Ne^{z\overline Y_N}].}
\tag{7.7}
\]

This exact scalar family is useful for further law-flow analysis. Equation (7.5) supplies its rigorously quantified relation to the source and normalization in the actual unit target.

## 8. Exact entropy flow of the averaged family retains another conditional covariance

Fix \(\varepsilon>0\), take an independent standard Gaussian \(G_0\), and define \(\overline U_N=\overline Y_N+\varepsilon G_0\), with density \(p_N\), negative score \(\mathsf S_N=-\partial_u\log p_N\), and Fisher information \(I_N=\mathbb E\mathsf S_N(\overline U_N)^2\). Let

\[
Q_N(u)=\mathbb E[\overline K_N\mid\overline U_N=u]\ge0.
\tag{8.1}
\]

This conditioning is on the scalar with observation noise. In particular \(Q_N\) need not agree with the energy conditioned on \(\overline Y_N\) alone. Applying (7.6) conditionally on the independent noise and then using Gaussian integration by parts gives

\[
\partial_t\mathbb E\varphi(\overline U_N)=\overline c_N\mathbb E[\overline U_N\varphi'(\overline U_N)]-\mathbb E[(\overline K_N+\overline c_N\varepsilon^2)\varphi''(\overline U_N)].
\tag{8.2}
\]

Thus the actual averaged density satisfies the exact equation

\[
\boxed{\partial_tp_N=-\overline c_N\partial_u(up_N)-\partial_u^2\bigl((Q_N+\overline c_N\varepsilon^2)p_N\bigr).}
\tag{8.3}
\]

The source and \(\overline K_N\) are bounded at every fixed scale, uniformly on compact scale intervals. The density and the product \(Q_Np_N=\mathbb E[\overline K_N\gamma_\varepsilon(u-\overline Y_N)]\) therefore have the Gaussian tail and derivative bounds needed for differentiating entropy and integrating twice by parts. Since \(\mathbb E Q_N(\overline U_N)=\overline c_N\) and \(\mathbb E\mathsf S_N'(\overline U_N)=I_N\), the entropy deficit relative to the Gaussian with variance \(1+\varepsilon^2\) obeys

\[
\boxed{
\partial_tD\!\left(\mathcal L(\overline U_N)\,\middle\|\,\mathcal N(0,1+\varepsilon^2)\right)
=\overline c_N\bigl[(1+\varepsilon^2)I_N-1\bigr]+\operatorname{Cov}\!\left(Q_N(\overline U_N),\mathsf S_N'(\overline U_N)\right).
}
\tag{8.4}
\]

For a sign check, (8.3) gives \(\partial_th=\overline c_N-\mathbb E[(Q_N+\overline c_N\varepsilon^2)\mathsf S_N']\). The Gaussian reference entropy has constant variance and therefore zero scale derivative. Negating this expression and separating the mean of \(Q_N\) proves (8.4).

The first term in (8.4) is nonnegative by the score Cauchy--Schwarz inequality. The second term has no proved sign. Thus neither positivity of the spatial energy nor bounded entropy establishes dissipative law flow. The unclosed object is now a precise conditional-energy/score-curvature covariance, with no microscopic-score substitution or missing conditional covariance. Equation (8.4) concerns the exactly stationary averaged scalar family; the equivalence of its limiting scalar laws with those of the original source is (7.5). No finite-scale equality of the two entropies is presumed.

## 9. Why the positive energy does not give a contraction

At an exactly stationary marginal under normalized Gaussian coarse graining, the leading terms of (4.1) would satisfy

\[
\mathbb E[K e^{zY}]=c\,\frac{\mathbb E[Ye^{zY}]}z,
\tag{9.1}
\]

with the value at zero defined continuously. This can hold with a nonconstant positive conditional energy, so positivity of \(K\) does not select the Gaussian law. In the exact averaged equation (7.6), the second-derivative term has a negative sign because spatial heat averaging reduces unnormalized fluctuations. It therefore cannot be treated as the forward diffusion term of an Ornstein--Uhlenbeck contraction.

For the actual Gaussian source, (4.4) gives the unknown transform as a definite covariance with a positive local-in-the-coarse-field quadratic observable. The native information in (6.3) forces a negative cumulative four-point component. Higher transformed components and their centered scale response remain uncontrolled. In particular, a proof of full scalar law convergence would still need a convergence or summability estimate for these mixed energy transforms on a determining family of sources. No such estimate is asserted here.

## 10. Source and derivation record

* `work/gaussian-variance-spectral-coercivity.md` was read completely. It supplies the all-real-scale Gaussian variance comparison, the exact positive lattice spectral representation with all Poisson indices, the identities for \(c_N=3-k_N\), and the strict lower bound \(c_N\ge d_0\). The extra vector conditional-variance identity (3.5) is derived here explicitly.
* The Ising pairing bound is the same finite-source moment inequality used in `work/lee-yang-coordinates.md` and `work/even-and-all-local-projection.md`. Every use with a signed or complex source above first takes absolute coefficients, retaining the resulting positive covariance form. No stronger signed Gaussian comparison is inferred.
* `work/native-path-capacity-anchor.md` and `work/weighted-radial-moment-growth.md` were read completely. Only their established fourth-defect lower bound (6.1) is used, to make the division error in (6.2) integrable. The native and augmented component laws are not used or changed in this note.
* The first unit's `work/susceptibility-bound.md` and `work/susceptibility-growth-refinement.md` were read completely at the pinned commit `21bffd256553e5c1d07b0ba5a71c80418b238a84`, using the retained exact-source copies in `source-audit-batch9-input/`. Their critical all-scale theorem \(\chi_N/N^{4/3}\to\infty\), including the fixed-earlier-scale order of limits, supplies only the upper numerical endpoint of (6.3). Their near-critical extension and comparison examples are not used. The primary inputs remain Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3, and Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6; the source record and adopted full-proof review are `work/review-susceptibility-growth-adoption.md` in this unit.
* Integer translation invariance, coordinate reflection invariance, and spin-flip symmetry belong to the fixed critical free state. Continuous center analyticity follows from the Gaussian source, and its exponentially small nonzero Fourier modes are proved in Section 2. No external quantitative spatial-mixing theorem enters that step.

The complex-strip estimate, mean-energy correction, MGF flow, connected-four-point identity, and cumulative negative energy response are fully derived above. Other units remain read-only. Fixed pure-power normalization, a non-Gaussian full-sequence field limit, and conformal covariance remain open.
