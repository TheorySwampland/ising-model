# Charged-cut response and a positive parity law

Research date: 2026-10-08. Two different conditionings retain the normalization of the original mixed fourth response. A binary rotation identifies the actual response on each original collar cut with a covariance of orbit records, up to an absolute error \(CR^6e^{-cR^2}\). A common parity field of four Ising replicas gives nonnegative normalized source and response kernels, and a positive auxiliary source law whose critical relative entropy is at most \(6\log R+C\).

The source law has a bounded likelihood ratio under finite-window cooling. Its thermal derivative nevertheless retains a separate conditional-kernel term, and a finite four-mark example shows that the source and response kernels can have disjoint supports. Neither interface supplies an improved macroscopic endpoint lower bound. The two record laws are distinct and are not identified with a charged-current law.

The [local parity score theorem](parity-local-score.md) approximates the actual matching-vacuum thermal score by an explicit parity-bond statistic. For bounded coefficients on the unchanged \(O(R^3)\)-edge window, its squared \(L^2\) error and Fisher-information loss are \(O(R^3)\). These bounds hold under the vacuum parity law at the same background; they provide no source-law transport improvement or improved macroscopic response bound.

## Original source

Keep the four prescribed nonnegative smooth profiles, their disjoint compact supports, and the unchanged thermal window \(W_R\). Set

\[
\begin{gathered}
w_{i,R}(x)=b_Rf_i(x/R),\qquad
A_R=\prod_{i=1}^4\sum_xw_{i,R}(x)>0,\qquad
\omega_R(\boldsymbol x)=\frac{\prod_iw_{i,R}(x_i)}{A_R},\\
F_R(\theta)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\cos\!\left(\sum_i\theta_{x_i}\right),\qquad |F_R|\le1,\\
\bar c_R(J)=\langle F_R\rangle_J^{\rm clk}
=\frac{D_R(J)}{2A_R},\qquad
D_R(J)=-\operatorname{cum}_J(M_{1,R},M_{2,R},M_{3,R},M_{4,R}).
\end{gathered}
\tag{1}
\]

Here \(M_{i,R}=\sum_xw_{i,R}(x)\sigma_x\). The auxiliary normalization of \(F_R\) leaves every source weight and the physical deficit fixed. The clock interaction is \(2\sum_eJ_e\cos(\theta_{e_-}-\theta_{e_+})\); one clock copy is exactly two independent Ising replicas at \(J\). The cooling coordinate \(u=0\) denotes the homogeneous critical endpoint.

Normalized source laws below require \(D_R>0\). At the prescribed critical endpoint, the retained [source-star estimate](fourth-monotone-response.md#four-source-normalization) and the lower propagator bound give

\[
\bar c_R(0)\ge cR^{-6}.
\tag{2}
\]

Indeed, each source tuple has clock mean at least \(G_c(x_1,x_3)G_c(x_2,x_3)G_c(x_3,x_4)\ge cR^{-6}\). Average its four coordinates with \(\omega_R\). This bound is used after fixed-scale exhaustion in the actual critical state, not uniformly near arbitrary finite free boundaries.

## Binary cut response

Take a complete cut \(B=\partial U\) from the [original collar family](stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar). It lies in \(W_R\), separates the whole first profile from the other three, and excludes the source supports. Its size satisfies \(m=|B|\ge b_*R^2\). Start in a finite free graph containing the cut, \(U\), and all source supports. Scale only the cut's physical couplings to \(\lambda J_e\), with the critical endpoint at \(\lambda=1\), and denote its source mean by \(c_{R,B}(\lambda)\).

Quotient the clock configuration by the half-turn \(\theta_U\mapsto\theta_U+\pi\). Choose the unique representative whose fixed inside anchor lies in \(\{0,\pi/2\}\), and let \(\widehat\pi_\lambda\) be its record law. For that representative put \(H=F_R\) and \(X=\sum_{xy\in B}J_{xy}\cos(\theta_x-\theta_y)\), so \(|H|\le1\). Both quantities change sign under the half-turn. The exact conditional mean and change of record law are

\[
\widehat F_\lambda=H\tanh(2\lambda X),\qquad
\widehat\ell_\lambda=2X\tanh(2\lambda X),\qquad
\frac{d\widehat\pi_\lambda}{d\widehat\pi_0}
=\frac{\cosh(2\lambda X)}{r_\lambda},
\quad r_\lambda=\mathbb E_{\widehat\pi_0}\cosh(2\lambda X).
\tag{3}
\]

Multiplying the conditional derivative by its actual record density gives

\[
\mathbb E_{\widehat\pi_1}|\widehat F'_1|
=\frac{2}{r_1}\mathbb E_{\widehat\pi_0}
\bigl[|XH|\operatorname{sech}(2X)\bigr]
\le\frac1{r_1}
\le\prod_{e\in B}\operatorname{sech}^2J_e.
\tag{4}
\]

The first inequality uses \(2|x|\operatorname{sech}(2x)\le1\). For the second, the clock normalizer is the square of the Ising normalizer, and GKS gives \(G_{J(s)}(e)\ge\tanh(sJ_e)\). Integrating the normalizer derivative yields \(r_1\ge\prod_{e\in B}\cosh^2J_e\). No independence of \(H\) and \(X\) is required.

Differentiating the record law retains
\(c'_{R,B}(1)=\mathbb E_{\widehat\pi_1}\widehat F'_1+\operatorname{Cov}_{\widehat\pi_1}(\widehat F_1,\widehat\ell_1)\).
Let \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), and \(\varkappa_c=a_c/\beta_c\). The tangent response on this cut is \(\delta_R(0;B)=a_c\sum_{e\in B}\partial_{J_e}\log D_R\), evaluated at criticality. Physical dilation and tangent cooling therefore give

\[
\begin{gathered}
\mathcal T_{R,B}
=\frac{\varkappa_c}{\bar c_R(0)}
\operatorname{Cov}_{\widehat\pi_1}(\widehat F_1,\widehat\ell_1),
\qquad
\delta_R(0;B)=\varkappa_c\frac{c'_{R,B}(1)}{\bar c_R(0)},\\
\boxed{
|\delta_R(0;B)-\mathcal T_{R,B}|
\le\frac{\varkappa_c}{\bar c_R(0)}
\operatorname{sech}^{2m}\beta_c
\le CR^6e^{-cR^2}.}
\end{gathered}
\tag{5}
\]

Here \(c_{R,B}(1)=\bar c_R(0)\); the prime denotes cut dilation, while zero denotes the cooling coordinate of (2). Clock positivity gives only \(\mathcal T_{R,B}\ge-CR^6e^{-cR^2}\), not a strictly positive lower bound.

For the \(M\asymp R\) original disjoint collar cuts and their union \(C_R\),

\[
\left|\delta_R(0;C_R)-\sum_{i=1}^M\mathcal T_{R,B_i}\right|
\le CR^7e^{-cR^2},\qquad
\delta_R(0;W_R)\ge\delta_R(0;C_R).
\tag{6}
\]

Each covariance uses its own quotient of the same critical reference. Cut independence is neither needed nor asserted. These bounds concern the actual response and its conditional decomposition; the [minimum-degree certificate cap](cut-prefix-obstruction.md) concerns a different quantity.

## Four-phase sign obstruction

For comparison, quotient by all four rotations of \(U\), fixing its anchor to zero. For the relative inside angles \(\omega\), put
\(X=\sum_BJ_{xy}\cos(\omega_x-\theta_y)\), \(Y=\sum_BJ_{xy}\sin(\omega_x-\theta_y)\), and
\(C=A_R^{-1}(\sum_xw_{1,R}(x)e^{i\omega_x})\prod_{i=2}^4(\sum_xw_{i,R}(x)e^{i\theta_x})\).
The conditional mean is exactly

\[
F_\lambda^{(4)}
=\operatorname{Re}\left[
C\frac{\sinh(2\lambda X)-i\sinh(2\lambda Y)}
{\cosh(2\lambda X)+\cosh(2\lambda Y)}\right].
\tag{7}
\]

An original-source finite cylinder has \(C=i\), \(X=(m-d)\beta_c\), and \(Y=d\beta_c>0\), with \(1\le d\le6\). It sets all inside spins to zero, one outside cut-boundary angle to \(-\pi/2\), the entire second profile to \(\pi/2\), and the remaining prescribed angles to zero. The source and boundary prescriptions are compatible. On its orbit records, \(F_1^{(4)}>0\) but \((F_1^{(4)})'<0\) once \(X\tanh(2X)>2Y\coth(2Y)\), which holds for all sufficiently large \(R\).

The actual critical clock probability of this cylinder is at least \(e^{-CR^3}>0\), by the one-site lower bound \(\tfrac14e^{-24\beta_c}\). No typicality claim is made. Differentiating the full mean still retains the covariance of its conditional mean and orbit score. This diagnostic prevents a pointwise positivity argument on the four-phase quotient; it does not give a sign for either averaged term. The [complete orbit proof](../msg/charged-cut-orbit-response.md) gives the kernel, explicit threshold, and finite-energy construction.

## Common parity kernel

Take independent vacuum clock copies \(\Theta,\Phi\), with labels \(s=2\Theta/\pi\), \(s'=2\Phi/\pi\), and parity \(\epsilon=s+s'\pmod2\). This is the product-parity field of four independent Ising replicas. In finite volume use

\[
\Theta=\frac\pi4(a+b),\quad \Phi=\frac\pi4(a-b),\quad
a,b\in X_\epsilon:=\epsilon+2(\mathbb Z/4\mathbb Z)^V,
\qquad
K_\epsilon(a,b)=e^{4\sum_eJ_e\chi_e(a)\chi_e(b)},
\quad \chi_e(a)=\cos(\pi d_e\cdot a/4),
\tag{8}
\]

where \(d_e=\mathbf1_{e_-}-\mathbf1_{e_+}\), and angles are taken modulo \(2\pi\). The map has two preimages per vertex. With uniform averages over \(a,b\in X_\epsilon\), write \(\langle F,K_\epsilon G\rangle=\mathbb E_{a,b}[F(a)K_\epsilon(a,b)G(b)]\) and \(W_\epsilon=\langle1,K_\epsilon1\rangle\). The actual parity law is \(\pi_J(\epsilon)=W_\epsilon/\sum_{\epsilon'}W_{\epsilon'}\), and \(Z_{\rm clk}(J)^2=2^{-|V|}\sum_\epsilon W_\epsilon\).

For \(C_q(a)=\cos(\pi q\cdot a/4)\) and \(S_{q,e}(a)=\sin(\pi q\cdot a/4)\sin(\pi d_e\cdot a/4)\), define

\[
P_q(\epsilon)=\frac{\langle C_q,K_\epsilon C_q\rangle}{W_\epsilon},
\qquad
R_{q,e}(\epsilon)=\frac{\langle S_{q,e},K_\epsilon S_{q,e}\rangle}{W_\epsilon},
\qquad 0\le P_q,R_{q,e}\le1.
\tag{9}
\]

The exponential series makes \(K_\epsilon\) a sum of rank-one Gram matrices with nonnegative coefficients. Its positive entries give the upper bound by \(W_\epsilon\). Charges modulo four are well-defined, since changing an integer representative multiplies either vector by a constant parity-dependent sign.

The conditional meanings are \(P_q=\mathbb E[(f_q(\Theta)+f_q(\Phi))/2\mid\epsilon]\) and \(R_{q,e}=\mathbb E[(f_q(\Theta)-f_q(\Phi))(g_e(\Theta)-g_e(\Phi))/4\mid\epsilon]\), where \(f_q=\cos(q\cdot\theta)\) and \(g_e=\cos(d_e\cdot\theta)\). For \(q_{\boldsymbol x}=\sum_i\mathbf1_{x_i}\), average (9) with the original \(\omega_R\), obtaining \(P_R,R_{R,e}\). Independence before parity conditioning gives

\[
\bar c_R=\mathbb E_{\pi_J}P_R,\qquad
\operatorname{Cov}^{\rm clk}_J(f_q,g_e)=2\mathbb E_{\pi_J}R_{q,e},
\qquad
\partial_{J_e}\log D_R=
\frac{4\mathbb E_{\pi_J}R_{R,e}}{\bar c_R}.
\tag{10}
\]

The copies are generally dependent after conditioning. Every Gram series has been summed before division by its strictly positive \(W_\epsilon\).

## Positive source law and entropy

Let \(\mathbb V_J\) be the actual four-Ising vacuum law, equivalently the pair of clock copies. Define the auxiliary source law and its lift by

\[
\mu_{R,J}(d\epsilon)=\frac{P_R}{\bar c_R}\pi_J(d\epsilon),
\qquad
\widehat\mu_{R,J}(d\Theta\,d\Phi)
=\frac{P_R(\epsilon)}{\bar c_R}\mathbb V_J(d\Theta\,d\Phi).
\tag{11}
\]

The lift retains the vacuum conditional distribution given parity. Therefore

\[
\begin{gathered}
D_{\rm KL}(\mu_{R,J}\Vert\pi_J)
=D_{\rm KL}(\widehat\mu_{R,J}\Vert\mathbb V_J)
\le\log\frac1{\bar c_R(J)},\\
D_{\rm KL}(\mu_{R,0}\Vert\pi_0)\le6\log R+C,\qquad
D_{\rm KL}(\mu_{R,u}\Vert\pi_u)
\le\log\frac{2A_R}{D_R(0)}+L_R(u),
\quad L_R(u)=\log\frac{D_R(0)}{D_R(u)}.
\end{gathered}
\tag{12}
\]

The first inequality uses \(P_R\le1\); the critical bound uses (2). The cooled bound is not \(O(\log R)\) unless a separate upper bound for \(L_R(u)\) supplies it. The prescribed staircase's loss lower bound does not do so.

## Finite cooling likelihood

The positive Gram expansion can be resummed edge by edge. With \(x=\chi_e(a)\), \(y=\chi_e(b)\),

\[
e^{4Jxy}=
\begin{cases}
1+\sinh(4J)xy+[\cosh(4J)-1]x^2y^2,
&\epsilon_{e_-}=\epsilon_{e_+},\\
\cosh(2J)+2\sinh(2J)xy,
&\epsilon_{e_-}\ne\epsilon_{e_+}.
\end{cases}
\tag{13}
\]

In the first case \(x,y\in\{-1,0,1\}\); in the second they belong to \(\{\pm1/\sqrt2\}\). Thus both \(W_\epsilon\) and the source amplitude \(A_{R,\epsilon}=W_\epsilon P_R\) are nonnegative finite sums of common coefficient products with fixed squared feature amplitudes.

Cool a finite window \(W\) of \(m\) edges by \(t_e(u)=t_e(0)e^{-u}\), where \(t_e(u)=\tanh J_e(u)\) and initially \(J_e(0)\le\beta_c\); all other couplings stay fixed. For \(c=\cosh(2J)\), the logarithmic cooling rates of the five coefficients \(1,\sinh4J,\cosh4J-1,\cosh2J,2\sinh2J\) are respectively

\[
0,\quad 2c-c^{-1},\quad 2c,\quad c-c^{-1},\quad c,
\qquad 0\le-\partial_u\log\kappa\le D_c:=2\cosh(2\beta_c).
\tag{14}
\]

Zero coefficients on absent edges are omitted. For \(u\ge v\), each nonzero product, each nonzero source amplitude, and its total sum have ratios in \([e^{-D_cm(u-v)},1]\). Consequently the support is unchanged and

\[
\boxed{
e^{-D_cm|u-v|}\le
\frac{d\mu_{R,u}}{d\mu_{R,v}}
\le e^{D_cm|u-v|}.}
\tag{15}
\]

This is uniform in the outer volume and uses no deficit lower bound. It compares the same auxiliary source law across temperatures, not the source and response laws at one temperature. Either direction of its relative entropy is at most \(D_cm|u-v|\), a window-size bound.

## Singular response support

On the finite induced path \(1-2-3-4\), take one distinct \(+1\) source at each vertex and positive tangents \(t_1,t_2,t_3\). Its unique charged degrees are \(1,2,1\), so

\[
c_q=t_1t_2^2t_3,\qquad
t_2\partial_{t_2}\log c_q=2,\qquad
\begin{cases}
P_q(\epsilon)=0,&\epsilon_2\ne\epsilon_3,\\
R_{q,23}(\epsilon)=0,&\epsilon_2=\epsilon_3.
\end{cases}
\tag{16}
\]

The vanishing follows by separate evenness of the middle-edge kernel. With \(\alpha_i=\pi(a_{i+1}-a_i)/4\), the source vector is \((-1)^{\epsilon_1}\cos(3\alpha_1+2\alpha_2+\alpha_3)\). Opposite middle parities kill its cosine mode; equal middle parities make the response vector odd in the middle angle.

Both complementary sectors have positive mass. Write \(h(J)=\sinh(4J)/(3+\cosh(4J))>0\). Direct averaging gives \(R_{q,23}(0,0,1,1)=h(J_1)\tfrac12\tanh(2J_2)h(J_3)>0\), whereas \(P_q(0,0,0,0)=h(J_1)[(\cosh(4J_2)-1)/(3+\cosh(4J_2))]h(J_3)>0\). Every parity pattern has positive vacuum probability. Hence the normalized source and middle-response parity laws are mutually singular. This finite calibration does not replace the original smooth macroscopic profiles.

In general the exact normalized response is

\[
\partial_{J_e}\log D_R
=4\mathbb E_{\mu_{R,J}}
\left[\frac{R_{R,e}}{P_R}\mathbf1_{\{P_R>0\}}\right]
+\frac4{\bar c_R}\mathbb E_{\pi_J}
\left[R_{R,e}\mathbf1_{\{P_R=0\}}\right].
\tag{17}
\]

The second term carries the entire middle-bond response in (16). A density calculation under the source law alone would miss it.

## Thermal energy interface

For the same fixed cooling window, set \(a_e(u)=t_e(u)/(1-t_e(u)^2)\) and \(\mathcal E_W^{(4)}=\sum_{e\in W}a_e(u)\sum_{r=1}^4\sigma_{e_-}^{(r)}\sigma_{e_+}^{(r)}\). In finite volume let \(r_0=-\partial_u\log W_\epsilon=\mathbb E_{\mathbb V_u}[\mathcal E_W^{(4)}\mid\epsilon]\) and \(r_S=-\partial_u\log A_{R,\epsilon}\) on its positive support, setting \(r_S=0\) elsewhere. The finite expansion gives \(0\le r_0,r_S\le D_cm\). Differentiating the source/vacuum ratio yields

\[
\boxed{
\begin{aligned}
\delta_R(u):=-\partial_u\log D_R(u)
={}&\mathbb E_{\widehat\mu_{R,u}}\mathcal E_W^{(4)}
-\mathbb E_{\mathbb V_u}\mathcal E_W^{(4)}\\
&+\mathbb E_{\mu_{R,u}}
[-\partial_u\log P_R(\epsilon,u)].
\end{aligned}}
\tag{18}
\]

On the source support, the last integrand is \(r_S-r_0\). It has no sign asserted here. The entropy bound applies to the positive lift and hence to a separately justified energy-entropy estimate on the first line; it does not remove the second line.

## Critical construction and review

All limits take the outer volume to infinity at fixed \(R,W,u\). Define the actual infinite-field kernels by the conditional expectations following (9), under the prescribed four-Ising product state or its finite-window local tilt. Test the finite Gram bounds against nonnegative finite-parity cylinder functions. Their integrands are bounded local spin observables, so local convergence and a monotone-class argument prove \(0\le P_R,R_{R,e}\le1\). No pointwise convergence of finite-box conditionals given the entire parity field is assumed.

For a parity cylinder event \(E\), \(\mu_{R,u}(E)=\mathbb E_{\mathbb V_u}[F_R(\Theta)\mathbf1_E]/\bar c_R(u)\). This numerator equals the one with \(X_R=[F_R(\Theta)+F_R(\Phi)]/2\), and is nonnegative by the Gram projection. The finite measure bounds in (15) therefore pass to cylinders and then to the full parity sigma-field.

The derivative in (18) also has a direct construction. Put \(L_u^{\rm raw}=\exp[\sum_{e\in W}(J_e(u)-J_e(0))\sum_{r=1}^4\sigma_{e_-}^{(r)}\sigma_{e_+}^{(r)}]\), and define

\[
b_u=\mathbb E_{\mathbb V_0}[L_u^{\rm raw}\mid\epsilon],\qquad
a_u=\mathbb E_{\mathbb V_0}[X_RL_u^{\rm raw}\mid\epsilon],\qquad
P_R(\epsilon,u)=\frac{a_u}{b_u},\qquad
\mu_{R,u}(d\epsilon)=\frac{a_u}{\mathbb E_{\pi_0}a_u}\pi_0(d\epsilon).
\tag{19}
\]

Their finite-volume versions are \(W_\epsilon(u)/W_\epsilon(0)\) and \(A_{R,\epsilon}(u)/W_\epsilon(0)\). Their nonnegative cylinder measures inherit the coefficient-ratio bounds of (14). Those inequalities pass to the actual conditional amplitudes; \(b_u>0\), the nonzero support of \(a_u\) is fixed, and their logarithmic cooling rates lie in \([0,D_cm]\) where defined. The bounded smooth local tilt permits differentiation inside conditional expectations. This passes (18) with its full remainder and without an infinite partition function. For the orbit formulas, all required variables are bounded functions of finitely many spins at fixed \(R\); the same local-tilt passage applies before division by the positive limiting deficit.

The [full orbit manuscript](../msg/charged-cut-orbit-response.md) and [full parity manuscript](../msg/parity-gram-response.md) supply the detailed proofs. Both passed the [complete independent source review](../msg/charged-cut-parity-review.md), also read in full by the research lead. This canonical condensation and its two pointer additions passed the [actual-file integration audit](../msg/charged-cut-parity-review.md#canonical-integration-audit) recorded in the same review.

The retained gaps are a positive lower bound for the between-orbit covariance, control of singular response mass, and control of the conditional-kernel remainder. No improved staircase entropy estimate, stronger macroscopic response lower bound, or continuum fourth-amplitude conclusion is inferred.

The subsequent [parity response control](parity-response-control.md) supplies a positive source-kernel floor in the actual full lattice, eliminating its singular response mass, and a length-exponential lower bound for every original cut's normalized orbit covariance. Its two-sided parity-bond comparison and spatial concentration also control the full critical response and the mean conditional-kernel remainder by \(CR^2\log R\). The remainder retains no sign; the lower bounds still vanish, and the cooled entropy bound is \(O(R)\), with the sharper logarithmic estimate confined to the critical endpoint.
