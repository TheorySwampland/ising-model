# Joint physical-scale information with the full covariance drift

Unit **Ising 3.3.8**, batch 12. Author: **audit_scale**.
Date: 2026-10-11 UTC. Status: author manuscript; complete nonauthor review
is required before adoption. Root proposed the joint-information question;
the mathematical proof below was formed by audit_scale.

The new estimate controls the physical-scale Fisher information of a
genuine finite vector of observables of the same original Ising
configuration. It keeps the complete, possibly singular, covariance matrix
and its actual scale derivative. A positive envelope's fourth defect pays
the squared residual from the moving Gaussian score at every fixed
positive noise level. The proof uses a quantitative mixed-cumulant
polarization and a multivariate Fourier argument. Lee--Yang is applied
only to nonnegative sources.

The original critical free, zero-field, unit-coupling nearest-neighbor
state on Z³ is unchanged. Fixed pure-power normalization, the unique
non-Gaussian full field, and the original OS/Möbius conjunction remain
open. Gaussian convolution is an analytic diagnostic. This manuscript
does not identify it with an actual finite spin-query record.

## 1. Model and one positive envelope

Write E for expectation in the prescribed infinite state. Let t be real
and let, for a fixed finite m,
\[
 X_i(t)=\sum_x c_{i,t}(x)\sigma_x,\qquad
 V_i(t)=\partial_tX_i(t)=\sum_x\dot c_{i,t}(x)\sigma_x.
 \tag{JI1}
\]
The real coefficient maps are locally C¹ into ℓ¹. The underlying Ising
measure does not depend on t. Suppose that at every considered t there is
one nonnegative summable coefficient array r_t with
\[
 |c_{i,t}(x)|\le r_t(x),\qquad
 |\dot c_{i,t}(x)|\le r_t(x)\quad(1\le i\le m),
\]
\[
 Y_t=\sum_x r_t(x)\sigma_x,\quad
 H_t=EY_t^2\le H_0,\quad H_0\ge1,\quad
 \Delta_t=3H_t^2-EY_t^4,\qquad d_t=\min(1,\Delta_t).
 \tag{JI2}
\]
No derivative of r_t or of \(\Delta_t\) is required in the estimates.
The envelope is chosen to dominate the velocities as well as the
observables. Its fourth defect is not silently replaced by the defect of
a smaller Gaussian probe.

The standard zero-field four-point inequality gives
\(0\le\Delta_t\le2H_t^2\). At a nonzero bounded positive source at fixed
scale, \(\Delta_t>0\); zero-defect formulas below also have their continuous
interpretation. Put
\[
 C_t=E[X_tX_t^{\mathsf T}],\qquad
 \dot C_t=E[V_tX_t^{\mathsf T}+X_tV_t^{\mathsf T}].
 \tag{JI3}
\]
In particular \(C_t\ge0\), \(\|C_t\|_{\rm op}\le mH_0\), and
\(|\dot C_{ij,t}|\le2H_0\). There is no assumption \(C_t\ge cI\).

All fixed moments of \((X_t,V_t)\) are uniformly bounded in t. More
precisely, positivity of even spin moments and ordinary Wick domination
give, for every real vector \(\theta\),
\[
 E e^{\theta\cdot X_t},\ E e^{\theta\cdot V_t}
 \le \exp\!\left(\frac{H_0}{2}
                    \left(\sum_i|\theta_i|\right)^2\right).
 \tag{JI4}
\]
The same argument applies to the combined 2m-vector. This is a
coefficient-envelope bound; it asserts no covariance Loewner inequality
under a signed tilt.

## 2. The fixed-scale cumulant estimate and its growth constant

This section supplies the constants needed to sum every order. The
signed diagonal interpolation is the existing argument in
[GD04, GD9--GD14](gaussian-defect-transfer-batch-04.md).
The new use is a uniform mixed and complex version, including one actual
physical velocity insertion.

For a nonnegative bounded source Y, weighted Lee--Yang and paired
Hadamard factorization give
\[
 Ee^{zY}=\prod_j(1+\lambda_jz^2),\quad
 \sum_j\lambda_j=\frac{EY^2}{2},\quad
 \sum_j\lambda_j^2=\frac{-\kappa_4(Y)}{12}.
\]
Consequently, for \(n\ge2\),
\[
 |\kappa_{2n}(Y)|
 =\frac{(2n)!}{n}\sum_j\lambda_j^n
 \le\frac{(2n)!}{n}
       \left(\frac{-\kappa_4(Y)}{12}\right)^{n/2}.
 \tag{JI5}
\]
At fixed summable source the variable is bounded. First finite free-box
and finite-source approximations, then their deterministic ℓ¹ tails,
justify this statement in the prescribed infinite state. No limiting
Gaussian factor or signed-source zero statement is used.

For a real source F with coefficient absolute value at most r_t, write
\(F=F_+-F_-\). For \(d=2n\), the polynomial
\(p_d(u)=\kappa_d(F_++uF_-)\) has degree at most d. For \(0\le u\le1\)
the source is nonnegative and dominated by r_t. Entrywise
\(-U_4\ge0\), including repeated labels, makes its fourth defect at most
\(\Delta_t\). Interpolate at \(u_j=j/d\). At \(-1\) the sum of the
absolute Lagrange coefficients is at most
\[
 2^d d^d\sum_{j=0}^d\frac1{j!(d-j)!}
 =\frac{4^d d^d}{d!}\le12^d.
\]
Applying JI5 at the interpolation nodes gives
\[
 |\kappa_{2n}(F)|
 \le12^{2n}\frac{(2n)!}{n}
          \left(\frac{\Delta_t}{12}\right)^{n/2}.
 \tag{JI6}
\]
This recalls the proved signed-source interpolation; Lee--Yang itself
was used only on the nonnegative interval.

Now let \(F_1,\ldots,F_d\) be real sources dominated coefficientwise by
\(a_1r_t,\ldots,a_dr_t\). Zero \(a_i\) is immediate, so scale each source
and first take \(a_i=1\). The symmetric cumulant polarization is
\[
 \operatorname{cum}(F_1,\ldots,F_d)
 =\frac1{2^d d!}
   \sum_{\varepsilon\in\{-1,1\}^d}
       \left(\prod_i\varepsilon_i\right)
       \kappa_d\!\left(\sum_i\varepsilon_iF_i\right).
 \tag{JI7}
\]
The diagonal source on the right is dominated by \(d r_t\); its
positive-envelope defect is \(d^4\Delta_t\). JI6 and
\(d^d/d!\le e^d<3^d\) therefore show, for real arguments,
\[
 |\operatorname{cum}(F_1,\ldots,F_{2n})|
 \le36^{2n}\frac{(2n)!}{n}
       \left(\frac{\Delta_t}{12}\right)^{n/2}\prod_i a_i.
\]
For complex coefficient arrays with absolute values at most \(a_i r_t\),
split each source into its real and imaginary parts. Their expansion has
\(2^{2n}\) terms, each satisfying the real bound. Thus
\[
 \boxed{
 |\operatorname{cum}(F_1,\ldots,F_{2n})|
 \le72^{2n}\frac{(2n)!}{n}
       \left(\frac{\Delta_t}{12}\right)^{n/2}\prod_i a_i,
 \qquad n\ge2.}
 \tag{JI8}
\]
The constant is exponential in the order after division by \((2n)!\).
An unspecified fixed-order constant would not suffice for the next step.
All odd cumulants vanish by spin-flip symmetry. No sign of a general
mixed even cumulant is claimed.

## 3. A joint analytic transform and its physical derivative

For \(z\in\mathbb C^m\), put
\[
 b(z)=\sum_i|z_i|,\quad
 M_t(z)=Ee^{z\cdot X_t},\quad
 q_t(z)=z^{\mathsf T}C_tz,\quad
 {\cal G}_t(z)=e^{q_t(z)/2},\quad
 F_t(z)=M_t(z)-{\cal G}_t(z).
\]
Set
\[
 \xi_t(z)=72^2 b(z)^2\sqrt{\Delta_t/12}.
 \tag{JI9}
\]
When \(\xi_t(z)<1\), the cumulant series defines
\[
 E_t(z)=\sum_{n\ge2}
             \frac{\kappa_{2n}(z\cdot X_t)}{(2n)!}.
\]
JI8 gives
\[
 |E_t(z)|\le\sum_{n\ge2}\frac{\xi_t(z)^n}{n}
          \le\frac{\xi_t(z)^2}{2(1-\xi_t(z))},
 \qquad
 M_t(z)=\exp\{q_t(z)/2+E_t(z)\}.
 \tag{JI10}
\]
The equality holds near zero by the cumulant definition and extends
throughout this connected domain by analytic uniqueness. In particular,
this is an expanding zero-free domain for these signed and complex
linear combinations, deduced from interpolation and a convergent series.
It is not a Lee--Yang assertion for them.

Since the measure is fixed,
\[
 \partial_t\kappa_{2n}(z\cdot X_t)
 =2n\,\operatorname{cum}
        (z\cdot V_t,z\cdot X_t,\ldots,z\cdot X_t).
\]
Applying JI8 with one velocity insertion yields
\[
 \boxed{|\partial_tE_t(z)|
       \le2\sum_{n\ge2}\xi_t(z)^n
       =\frac{2\xi_t(z)^2}{1-\xi_t(z)}.}
 \tag{JI11}
\]
There is no derivative of the bound \(\Delta_t\) in this calculation.
One can justify the formula without a moving zero-free domain: at each
fixed t, the derivative series and
\((\partial_tM_t)/M_t-\partial_tq_t/2\) are analytic on the JI10 domain,
agree near zero, and hence agree on it. The derivative of the entire
transform exists from the locally C¹ ℓ¹ coefficients.

In particular, if \(\xi_t(z)\le1/2\),
\[
 \boxed{
 \begin{aligned}
 |F_t(z)|
 &\le C\Delta_t b(z)^4 e^{\operatorname{Re}q_t(z)/2},\\
 |\partial_tF_t(z)|
 &\le C_{H_0}\Delta_t
             [b(z)^4+b(z)^6]e^{\operatorname{Re}q_t(z)/2}.
 \end{aligned}}
 \tag{JI12}
\]
Indeed \(|E_t|\le1/4\), \(|e^{E_t}-1|\le2|E_t|\), and
\[
 \partial_tF_t
 ={\cal G}_t\left[
       \frac{\partial_tq_t}{2}(e^{E_t}-1)
       +e^{E_t}\partial_tE_t\right],
 \qquad |\partial_tq_t|\le2H_0 b(z)^2.
\]
The term involving \(\partial_tq_t=z^{\mathsf T}\dot C_tz\) is retained.
For \(z=\eta+iu\), its Gaussian modulus is exactly
\[
 e^{\operatorname{Re}q_t(\eta+iu)/2}
 =e^{(\eta^{\mathsf T}C_t\eta-u^{\mathsf T}C_tu)/2}.
 \tag{JI13}
\]
This oscillatory decay is what the fixed-noise information argument needs.

For comparison, an all-z bound follows from ordinary pointwise Wick-gap
domination and the positive-envelope source estimate in the
[3.3.1 fourth-defect repair](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md):
\[
 |F_t(z)|\le\frac{\Delta_t}{24}b(z)^4e^{H_tb(z)^2/2},
\quad
 |\partial_tF_t(z)|
 \le\frac{\Delta_t}{24}
       [4b(z)^4+H_tb(z)^6]e^{H_tb(z)^2/2}.
 \tag{JI14}
\]
To check the derivative constant, differentiate the multilinear
Wick-minus-moment polynomial at order \(2n\); it is a sum of \(2n\)
terms with one velocity slot. Each is bounded by the positive envelope's
same-order gap. Multiplying the coefficient series
\(\Delta b^4e^{Hb^2/2}/24\) by the radial operator \(b\partial_b\)
gives the second bound. This does not differentiate H or \(\Delta\).
The stronger local form JI12, rather than the growing imaginary-direction
bound JI14, is used below.

## 4. The Gaussian diagnostic with a moving covariance

Let D be a fixed real symmetric positive-definite m-by-m matrix. Write
\(v_-=\lambda_{\min}(D)>0\), \(v_+=\lambda_{\max}(D)\), and take an
independent Gaussian \(G_D\) of covariance D. Define
\[
 U_t=X_t+G_D,\quad
 p_t(y)=E\gamma_D(y-X_t),\quad
 \Sigma_t=C_t+D,\quad
 \gamma_t=\gamma_{\Sigma_t}.
 \tag{JI15}
\]
The diagnostic density is strictly positive. Its physical-scale score,
Gaussian covariance score, and the two corresponding energies are
\[
 a_t(y)=\partial_t\log p_t(y)
       =E[V_t^{\mathsf T}D^{-1}G_D\mid U_t=y],
\]
\[
 B_t=\Sigma_t^{-1}\dot C_t\Sigma_t^{-1},\qquad
 g_t(y)=\frac12\{y^{\mathsf T}B_ty-
                     \operatorname{tr}(\Sigma_t^{-1}\dot C_t)\},
\]
\[
 {\cal J}_D(t)=\int p_t a_t^2,\qquad
 {\cal R}_D(t)=\int p_t(a_t-g_t)^2,\qquad
 {\cal G}_D(t)=\frac12
       \operatorname{tr}
       [(\Sigma_t^{-1/2}\dot C_t\Sigma_t^{-1/2})^2].
 \tag{JI16}
\]
Here \({\cal G}_D\) is the physical Fisher energy of the centered
Gaussian law with covariance \(C_t+D\). It is generally nonzero.
Differentiating the original mixture gives the score formula; the fixed
noise D is not differentiated.

### Theorem JI-A

Under JI1--JI2, uniformly in t,
\[
 \boxed{{\cal R}_D(t)\le C_{m,H_0,D}\,d_t^2.}
 \tag{JI17}
\]
The constant is uniform when D ranges over a fixed compact spectral
interval \(0<v_-I\le D\le v_+I\). Neither C nor any submatrix of C needs
to be invertible.

The estimate concerns the residual from the whole covariance score.
It cannot be rewritten as \({\cal J}_D\le C d_t^2\) unless the actual
covariance derivative has separately been removed or paid.

## 5. Proof of the information estimate

The mixture score and JI4 give a uniform bound on \({\cal J}_D\).
Also \(\dot C\) is bounded and \(\Sigma\ge v_-I\), so g is bounded by
a fixed constant times \(1+|y|^2\) and its fourth moment under p is
uniformly bounded. Therefore JI17 is immediate when \(\Delta_t\) is
bounded away from zero, after enlarging its constant. It remains to
treat \(0<\Delta=\Delta_t\) sufficiently small.

Fix
\[
 S=m(H_0+v_+),\qquad
 K_0=16(S+1),\qquad
 R_\Delta^2=K_0\log(e/\Delta),\qquad
 U_\Delta=\Delta^{-1/8}.
 \tag{JI18}
\]
K_0 is fixed before sending \(\Delta\) to zero. The argument below
works with any larger fixed logarithmic-window constant as well.

### 5.1 The central density and derivative have a matching denominator

For \(|y|\le R_\Delta\), shift Fourier inversion to
\[
 \zeta=\eta+iu,\qquad \eta=\Sigma^{-1}y.
\]
This shift is legitimate for the density and its t derivative. For real
\(\eta,u\), the original expectation gives, with \(K=mH_0\),
\[
 |M_t(\eta+iu)|\le e^{K|\eta|^2/2},\qquad
 |\partial_tM_t(\eta+iu)|
 \le C|\eta+iu|e^{K|\eta|^2}.
 \tag{JI19}
\]
The second inequality uses Cauchy--Schwarz, bounded second moments of V,
and \(Ee^{2\eta\cdot X}\le e^{2K|\eta|^2}\).
Together with the factor \(\exp(\zeta^{\mathsf T}D\zeta/2)\), these
bounds give Gaussian decay in every real Fourier direction. Move one
coordinate contour at a time on finite rectangles. On each vertical
side, the real part of \(\zeta\) stays in a bounded box and
\(u^{\mathsf T}Du\ge v_-|u|^2\); its integral tends to zero. Dominated
convergence and Fubini give the full multivariate contour formula.

On \(|u|\le U_\Delta\), uniformly in the indicated physical window,
\[
 \xi_t(\eta+iu)
 \le C\sqrt{\Delta}
       \bigl(\Delta^{-1/8}+R_\Delta/v_-\bigr)^2
 \longrightarrow0.
\]
JI12 therefore applies throughout this part of the integral. Multiplying
its Gaussian factor by the diagnostic noise factor and the inverse
Laplace factor gives
\[
 e^{-\eta\cdot y+
        \eta^{\mathsf T}\Sigma\eta/2-u^{\mathsf T}\Sigma u/2}
 =e^{-y^{\mathsf T}\Sigma^{-1}y/2}
                 e^{-u^{\mathsf T}\Sigma u/2}.
\]
Integration of the degree-four and degree-six polynomials in
\(|u|+|\eta|\), using \(\Sigma\ge v_-I\) and
\(\Sigma\le(v_++mH_0)I\), proves the central-frequency bounds
\[
 |p_t(y)-\gamma_t(y)|
 \le C\Delta(1+|y|^4)\gamma_t(y),
\]
\[
 |\partial_tp_t(y)-\partial_t\gamma_t(y)|
 \le C\Delta(1+|y|^6)\gamma_t(y).
 \tag{JI20}
\]
We still must include the omitted high frequencies.

For \(|u|>U_\Delta\), use JI19 and the elementary Gaussian-comparator
bounds instead of the cumulant expansion. Relative to \(\gamma_t(y)\),
their entire contribution is at most
\[
 C\,\operatorname{poly}(|\eta|,U_\Delta)\,
       \exp\{K|\eta|^2-c_{v_-}U_\Delta^2\}.
 \tag{JI21}
\]
Indeed the prefactor of the original-transform bound, divided by the
Gaussian density exponential, is at most
\(\exp(K|\eta|^2-\eta^{\mathsf T}C\eta/2)\le e^{K|\eta|^2}\).
The Fourier tail has \(e^{-c_{v_-}U_\Delta^2}\) decay, including all fixed
dimension and derivative polynomial factors. Since
\(|\eta|^2\le K_0v_-^{-2}\log(e/\Delta)\) and
\(U_\Delta^2=\Delta^{-1/4}\), JI21 is smaller than every fixed power of
\(\Delta\). This pays JI20 on the full Fourier integral, for the chosen
arbitrarily large fixed K_0. No nonsingular limiting C is used.

Now \(\Delta(1+R_\Delta^4)\to0\), so JI20 gives
\(p_t\ge\gamma_t/2\) throughout this central window. Since
\(\partial_t\gamma_t=g_t\gamma_t\),
\[
 p_t(a_t-g_t)
 =(\partial_tp_t-\partial_t\gamma_t)
                        -g_t(p_t-\gamma_t).
\]
Thus JI20 and \(|g_t(y)|\le C(1+|y|^2)\) imply
\[
 \int_{|y|\le R_\Delta}p_t(a_t-g_t)^2dy
 \le C\Delta^2
       \int_{\mathbb R^m}(1+|y|^{12})\gamma_t(y)dy
 \le C\Delta^2.
 \tag{JI22}
\]

### 5.2 The actual mixture pays the complementary region

By JI4 each coordinate of U is sub-Gaussian with variance proxy at most
\(H_0+v_+\). A union bound gives
\[
 {\mathbb P}(|U|>R)\le2m\,e^{-R^2/(2S)}.
\]
Put \(T=V^{\mathsf T}D^{-1}G_D\). Its fourth moment is uniformly bounded
by independence of the Gaussian noise and the fourth-moment bound for V.
Conditional Cauchy--Schwarz and then ordinary Cauchy--Schwarz give
\[
 \int_{|y|>R}p_t(y)a_t(y)^2dy
 \le E[T^2{\bf1}_{\{|U|>R\}}]
 \le C e^{-R^2/(4S)}.
 \tag{JI23}
\]
The same final bound holds for
\(E[g_t(U)^2{\bf1}_{\{|U|>R\}}]\), since its fourth moment is bounded.
With the K_0 chosen in JI18, these tails are \(O(\Delta^2)\), and in
fact smaller. Combining them with JI22 proves JI17.

No global lower estimate by the narrower density \(\gamma_D\) was used
to pay the information integral. The matching covariance denominator is
used only where it has been proved; the complement uses the original
mixture score. This is why every fixed \(v_->0\) is allowed. ∎

## 6. An exact covariance energy and the fourth-order correction

Define the actual fourth tensor and its contraction by
\[
 K^{(4)}_{ijkl}(t)
 =\operatorname{cum}(X_i,X_j,X_k,X_l),\qquad
 Q_t(B)=\sum_{i,j,k,l}B_{ij}B_{kl}K^{(4)}_{ijkl}(t).
 \tag{JI24}
\]
The added independent Gaussian does not change this fourth cumulant.
Because the X coefficients are dominated by the same r_t and
\(-U_4\ge0\),
\[
 |K^{(4)}_{ijkl}(t)|\le\Delta_t,\qquad
 |Q_t(B)|\le\Delta_t\left(\sum_{i,j}|B_{ij}|\right)^2.
 \tag{JI25}
\]
There is no sign assertion for Q(B).

The second and fourth moment identities give exactly
\[
 E_p g_t=0,\qquad
 E_p g_t^2={\cal G}_D+\frac14Q_t(B_t),\qquad
 E_p a_tg_t={\cal G}_D.
 \tag{JI26}
\]
For the last equality, hold the displayed matrix B_t fixed at the time
of evaluation and use
\(\int yy^{\mathsf T}\partial_tp_t(y)dy=\dot C_t\) and
\(\int\partial_tp_t=0\).
This is not differentiation of a moving g without its derivative.

Consequently,
\[
 \boxed{
 {\cal J}_D(t)
 ={\cal G}_D(t)-\frac14Q_t(B_t)+{\cal R}_D(t),\qquad
 0\le{\cal R}_D(t)\le C d_t^2.}
 \tag{JI27}
\]
This retains an explicit fourth-order correction and a nonnegative
quadratic-defect remainder. In particular
\[
 |{\cal J}_D-{\cal G}_D|
 \le C d_t^2+
       \frac{\Delta_t}{4}
                 \left(\sum_{i,j}|B_{ij,t}|\right)^2
 \le C d_t.
 \tag{JI28}
\]
The last constant uses the uniform bounds in JI2--JI3. If
\(\dot C_t=0\), then g, B, and the Gaussian energy vanish and
\({\cal J}_D={\cal R}_D\le C d_t^2\).
Even exact Gaussian vectors with a changing covariance can have positive
physical information, so deleting \({\cal G}_D\) would be an error.

## 7. The original Gaussian normalization realizes the hypothesis

Return to the unchanged source in
[the batch-11 dilation-information manuscript](dilation-information-batch-11.md):
\[
 L=e^t,\quad w(u)=e^{-|u|^2},\quad
 A_L^2=E\left(\sum_xw(x/L)\sigma_x\right)^2,\quad
 X_{L,i}=A_L^{-1}\sum_xf_i(x/L)\sigma_x.
 \tag{JI29}
\]
Write \(k_t=\partial_t\log A_{e^t}\).
For any fixed finite real Schwartz list,
\[
 V_{L,i}=A_L^{-1}\sum_x
 \{-u\cdot\nabla f_i(u)-k_tf_i(u)\}_{u=x/L}\sigma_x.
 \tag{JI30}
\]
The needed normalization and envelope bound can be seen directly.
Let \(n=\lfloor L\rfloor\), \(L\ge2\), and tile the lattice by translates
of \(\{0,\ldots,n-1\}^3\). If \(\Gamma_n\) is the standard deviation of
the unweighted tile sum, then positivity and \(w\ge e^{-3}\) on the
origin tile give \(A_L\ge e^{-3}\Gamma_n\). The L² norm of a weighted
tile sum is at most its coefficient supremum times \(\Gamma_n\).
The triangle inequality and summation over tiles therefore give
\[
 A_L^{-1}\left\|\sum_x h(x/L)\sigma_x\right\|_2
 \le C_s\,p_s(h),\qquad
 p_s(h)=\sup_u(1+|u|)^s|h(u)|,\quad s>3.
 \tag{JI31}
\]
This estimate also applies to nonsmooth nonnegative envelopes and
cutoffs. The sum of tile suprema is uniformly bounded by the right side
because \(L/n\in[1,2]\). Applied to
\(-u\cdot\nabla w(u)=2|u|^2e^{-|u|^2}\), it also gives \(|k_t|\le C\)
by differentiating \(A_L^2\) and Cauchy--Schwarz.

Choose p>s>3 and a sufficiently large fixed M so that
\[
 h(u)=M(1+|u|^2)^{-p/2}
 \ge |f_i(u)|,\quad
 h(u)\ge|-u\cdot\nabla f_i(u)-k_tf_i(u)|
\]
for every i and all \(L\ge2\); bounded k and Schwartz decay permit this.
Then \(r_t(x)=h(x/L)/A_L\) satisfies JI2 with one finite H_0, by JI31.
The array is summable, and its relevant local ℓ¹ regularity follows from
smoothness and p>3. Thus the complete original Schwartz vector and its
physical derivative satisfy Theorem JI-A. Neither the field nor its
normalizer has been changed to the envelope source.

### 7.1 A finite Gaussian list has an original-defect power bound

Suppose each \(f_i(u)=\exp(-|u-b_i|^2/s_i^2)\), with fixed centers and
strictly positive fixed widths. Choose a fixed \(b>\max(1,s_1,\ldots,s_m)\).
A sufficiently large constant multiple of \(h(u)=e^{-|u|^2/b^2}\)
dominates all f_i and their JI30 derivatives, including the bounded k
term. This follows by completing the square; the strict inequality of
Gaussian widths pays each polynomial derivative and each fixed shift.

Let \(d_L^{\,g}=3-E(A_L^{-1}S_{w,L})^4\) be the original Gaussian
probe's unit-variance fourth defect. The envelope defect is a fixed
bounded variance-ratio factor times \(d_{bL}^{\,g}\).
[RF04, RF10--RF12](retained-joint-flow-batch-04.md), and the bounded
comparison between A and its compact reference, give for any fixed B>b
\[
 d_{bL}^{\,g}\le C_{b,B}(d_L^{\,g})^\theta,\qquad
 \theta=\frac{b^{-2}-B^{-2}}{1-B^{-2}}>0.
\]
The comparison of A with the compact reference is also the same tile
argument JI31 and the Gaussian lower bound on that reference's support.
Therefore
\[
 \boxed{{\cal R}_D(L)\le
             C_{\boldsymbol f,D,b,B}(d_L^{\,g})^{2\theta}.}
 \tag{JI32}
\]
For example B=2b gives \(\theta=3/(4b^2-1)\).
This bound preserves the original normalization and actual joint
covariance. It uses a broader envelope only in the proof.

For fixed polynomial-Gaussian probes and their JI30 velocities one can
instead take a fixed
\(h_q(u)=M(1+|u|^2)^q e^{-|u|^2}\), with integer q.
The already proved positive four-point tail estimate
[GD04, GD19](gaussian-defect-transfer-batch-04.md), converted by the
same bounded normalizer ratio, yields
\[
 {\cal R}_D(L)
 \le C\{d_L^{\,g}
           [1+\log(D_*/d_L^{\,g})]^{4q}\}^{\,2}.
 \tag{JI33}
\]
D_* is a fixed sufficiently large constant. The logarithmic exponent is
not claimed sharp. For the single standardized original Gaussian,
batch 11's \([d\log(D/d)]^2\) estimate is sharper; JI33 is not a replacement
claim for that established scalar result.

### 7.2 Every fixed Schwartz list has an original-defect logarithmic bound

For each fixed N>0 and every fixed finite real Schwartz list,
\[
 \boxed{
 {\cal R}_D(L)
 \le C_{\boldsymbol f,N,D}
          [1+\log(D_*/d_L^{\,g})]^{-N},
 \qquad L\ge2.}
 \tag{JI34}
\]
All constants may depend on the finite list and on N. There is no
uniformity in a growing number of probes or over all Schwartz functions.

Here are the source-tail details. Choose p>s+2N in the JI31 envelope
construction, with a larger p if necessary, and fix that h once for
this estimate. Let \(\chi\) be a nonnegative cutoff, equal to one on
the unit ball and zero outside radius two, and put
\(h^{(R)}(u)=h(u)\chi(u/R)\), \(R\ge1\).
Both full and cutoff source variances have a common finite bound. JI31
and positive-source Wick domination give
\[
 \|A_L^{-1}S_{h-h^{(R)},L}\|_4
       \le C R^{s-p}.
\]
Writing differences of the second and fourth moments by their elementary
polynomial factorizations and using the uniform fourth moments yields
\[
 |\Delta_{h,L}-\Delta_{h^{(R)},L}|
       \le C R^{s-p}.                         \tag{JI35}
\]
On the radius-2R support, \(h^{(R)}\le C_h e^{4R^2}w\).
Entrywise \(-U_4\ge0\) therefore gives, in the same A_L normalization,
\[
 0\le\Delta_{h^{(R)},L}
       \le C_h e^{16R^2}d_L^{\,g}.             \tag{JI36}
\]
For small \(d_L^{\,g}\), take
\(R^2=\log(D_*/d_L^{\,g})/32\). JI35--JI36 give
\(\Delta_{h,L}\le C_N[1+\log(D_*/d_L^{\,g})]^{-N}\), after increasing
p if needed. The exponentially small square-root defect term is
absorbed in this inverse logarithmic power. Apply JI17 and rename N.
The range of bounded logarithm is covered by the uniform information
bound.

The cutoff is only an estimate on the positive envelope at one fixed
time. It is never differentiated. The information theorem already
controls the full original X and V, so no information norm is passed
through a truncated observation or a moving spatial cutoff.
JI34 upgrades GD04's fixed-moment/fixed-Fourier comparison to this
unbounded, density-weighted physical score.

## 8. What an information-length input would buy

This paragraph is an analytic consequence, not a new payment of the
required original-model length. It also does not use a finite spin-query
kernel.

Under JI1--JI2, with D fixed, there are constants such that
\[
 \sqrt{{\cal J}_D(t)}
 \asymp \sqrt{{\cal R}_D(t)}+\|\dot C_t\|_{\rm F}.
 \tag{JI37}
\]
For the upper bound use \(a=(a-g)+g\) in L²(p), and
\(\|g\|_{L^2(p)}\le C\|\dot C\|_{\rm F}\), from the uniform fourth
moments and \(\Sigma^{-1}\le v_-^{-1}I\). Conversely,
\[
 \dot C_{ij}=\int
       (y_i y_j-\Sigma_{ij})a_t(y)p_t(y)\,dy
\]
bounds \(\|\dot C\|_{\rm F}\le C\sqrt{\cal J}_D\).
The triangle inequality then bounds
\(\sqrt{\cal R}_D\le C\sqrt{\cal J}_D\).
This proves both comparisons with no small-defect premise.

If
\[
 \int_{t_0}^\infty
   \{\sqrt{{\cal R}_D(t)}+\|\dot C_t\|_{\rm F}\}\,dt<\infty,
 \tag{JI38}
\]
then the underlying unsmoothed vector laws converge along every real
t tending to infinity, and every fixed mixed moment converges.
Indeed \(\|\partial_t\sqrt{p_t}\|_2=\frac12\sqrt{{\cal J}_D(t)}\).
Pointwise differentiation and Minkowski's inequality first give local
absolute continuity of \(\sqrt{p_t}\) in L², and JI37--JI38 give its
Cauchy property. Its nonnegative L² limit has norm one, so the smoothed
probability densities converge in total variation. The original vector
laws are tight by JI4. Any subsequential limit convolves with
\(\gamma_D\) to the same smoothed limit; the Gaussian characteristic
factor never vanishes, hence these underlying limits are identical.
The common exponential moment bounds supply all mixed moment passages.

JI38 can allow a non-Gaussian limiting vector. Replacing the true
residual by its small-defect upper bound is only one stronger sufficient
condition, usually directed at a Gaussianizing branch. The original
measure has not been shown to satisfy either length input. For a
countable determining list of Schwartz tests, imposing JI38 on each
finite prefix would combine with the already established one-test
strong-S′ tightness to give a unique variance-normalized field and all
Schwartz mixed moments. A list containing the reference Gaussian gives
a nonzero variance witness. The fixed pure-power amplitude, a
non-Gaussian witness, and full Möbius covariance still require their
separate original-model inputs.

## 9. Contribution and boundary

The retained ingredients are the original positive-source Lee--Yang
product, GD04's signed diagonal interpolation, ordinary Wick-gap
domination, RF04's positive four-point scale comparison, and the
one-test tile envelope. The new paid estimates are the explicit
all-order complex mixed/velocity bound JI8--JI12, the full-vector
fixed-positive-noise Fisher estimate JI17, and the exact
covariance/fourth-tensor energy decomposition JI27, with JI32--JI34 as
their original-source consequences.

The noise eigenvalues, m, and probe list are fixed; no vanishing-noise,
infinite-dimensional Fisher norm, covariance lower eigenvalue,
finite-count observation identification, or signed Lee--Yang theorem
has been assumed. All conditional convergence statements retain
covariance drift, amplitude, and original quantifiers.

The [attempt record](../msg/joint-attempt-batch-12.md) records the
read-only unit audit, source-reading boundaries, discarded weaker route,
and review status. No mathematical program or old checker was run.

