# Actual positive-field current tilt and the exterior response budget

Unit **Ising 3.3.6**. Candidate **TF22**, 2026-10-12 UTC. Author: /root/peer_survey_recent. Status: complete analytic candidate for independent review. The original non-Gaussian conformal-limit problem remains **OPEN**.

The coordinator suggested retaining the homogeneous full-normalizer beyond its pressure-times-volume relaxation. This manuscript applies the already proved CL17 one-pin likelihood identity to the total covariance row. It obtains an exact positive-field current expression for a strengthened GHS susceptibility flow, including the original cubic infinite-volume limit on every compact positive-field interval. The coordinator contributed the incident-edge cost bound in Section 6 and development checks of the spatial domination used in Section 4. These are author-side contributions. CL17 and the signed-field component identity are inputs, not new claims of this manuscript; the result does not settle CL18 for a restricted hit subset.

## 1. Finite partitions, physical labels, and the direction of the tilt

First let H be a finite graph with one finite nonnegative coupling J_e per unordered edge, no fixed boundary spins, and homogeneous exponent field h. Use normalized partitions

\[
 Z_H(h)=2^{-|H|}\sum_{\sigma_H}
 \exp\left(\sum_{e\in E(H)}J_e\sigma_{e_-}\sigma_{e_+}
              +h\sum_{x\in H}\sigma_x\right).
\]

For a finite nonempty vertex set C, remove C and every incident edge, with the original field restricted to H\C. Define the raw partition ratio and the full field-normalizer ratio by

\[
 r_{H,C}(h)=\frac{Z_{H\setminus C}(h)}{Z_H(h)},\qquad
 R_{H,C}(h)=\frac{r_{H,C}(h)}{r_{H,C}(0)},\qquad
 F_{H,C}(h)=-\log R_{H,C}(h).
 \tag{TF1}
\]

In particular R is the deleted model's field transform divided by the original model's transform. No field on a deleted vertex is removed from the original denominator. HC9 gives the local formula

\[
 r_{H,C}(h)=(\cosh h)^{-|C|}
             \left\langle e^{-\mathcal E_C}\right\rangle_{H,h},
 \quad
 \mathcal E_C=\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e,
 \quad J_C=\sum_{e:e\cap C\ne\varnothing}J_e.
 \tag{TF2}
\]

For two physical labels x,y, let W_{xy}(C) be CL's sum of two internal current weights on the induced graph C, with sources ({x} symmetric-difference {y}, empty), whose positive union connects all of C. Each crossing current is zero. The root label is retained for x=y; in particular W_{xx}({x})=1. These weights are independent of h and nonnegative. The signed-field component identity, used only as a finite partition identity when any field has a negative sign, is

\[
 \Gamma_{H,h}(x,y)
 :=\operatorname{Cov}_{H,h}(\sigma_x,\sigma_y)
 =\sum_{C\supset\{x,y\}}W_{xy}(C)r_{H,C}(h)^2.
 \tag{TF3}
\]

At nonnegative h this is a positive decomposition. When its left side is positive, it defines the actual pair component law

\[
 \nu_{H,h}^{xy}(C)
 =\frac{W_{xy}(C)r_{H,C}(h)^2}{\Gamma_{H,h}(x,y)}
 =\frac{G_H(x,y)}{\Gamma_{H,h}(x,y)}
       \mathbb P_{H,0}^{xy,\varnothing}(\mathcal C_x^{12}=C)
       R_{H,C}(h)^2.
 \tag{TF4}
\]

Here G is the zero-field correlation, and the two original currents in the probability on the right have their own exact source normalizers. Zero-weight pairs are skipped. TF4 tilts that original zero-field law by R squared; it is not a new zero-field current law or an FK cluster law.

For finite translation-invariant H, in particular a cubic torus, set

\[
 m_H(h)=\langle\sigma_0\rangle_{H,h},\quad
 v_H(h)=1-m_H(h)^2,\quad
 \chi_H(h)=\sum_y\Gamma_{H,h}(0,y)=m_H'(h).
\]

The exact endpoint-and-component probability measure is

\[
 \nu_{H,h}(y,C)
 =\frac{W_{0y}(C)r_{H,C}(h)^2}{\chi_H(h)}
 =\frac{\chi_H(0)}{\chi_H(h)}
      \nu_{H,0}(y,C)R_{H,C}(h)^2.
 \tag{TF5}
\]

The endpoint weights at positive field are the truncated covariance row. They are not the original Gaussian two-endpoint weights. The infinite critical version below is defined directly at positive field and never requires a critical probability measure normalized by the infinite zero-field susceptibility.

## 2. One visit and its exact exterior square

For z outside C, define

\[
 d_{H,C}(z,h)
 =m_{H,h}(z)-m_{H\setminus C,h}(z).
 \tag{TF6}
\]

At nonnegative field it is nonnegative by GKS coupling comparison. Its square has an exact occurrence in a one-visit identity. Fix x,y,z in a finite H, and put v_z=1-m_{H,h}(z)^2>0. Then

\[
 \boxed{\quad
 \sum_{\substack{C\supset\{x,y\}\\ z\in C}}
       W_{xy}(C)r_{H,C}(h)^2
 =\frac{\Gamma_{H,h}(x,z)\Gamma_{H,h}(z,y)}{v_z}
  +\frac1{v_z}
    \sum_{\substack{C\supset\{x,y\}\\ z\notin C}}
       W_{xy}(C)r_{H,C}(h)^2d_{H,C}(z,h)^2 .
 \quad}
 \tag{TF7}
\]

This includes repeated labels. If z=x or z=y, the second sum is empty and the first term is the entire covariance.

For completeness, condition on the actual spin at z. With p_eta=(1+eta m_z)/2 and p_eta^{del}=(1+eta m_z^{H\C})/2, the original and deleted marginal atoms give

\[
 p_\eta r_{C,h}^{z,\eta}=r_{H,C}(h)p_\eta^{\rm del},\qquad
 \mathbb E_{H,h}(r_{C,h}^{z,\sigma_z})^2
   =r_{H,C}(h)^2\left(1+\frac{d_{H,C}(z,h)^2}{v_z}\right)
       \quad(z\notin C).
 \tag{TF8}
\]

This is exactly CL17, with the deleted-to-original marginal likelihood direction retained. Pinning z subtracts z and adds J_{zj}sigma_z to the original field on each remaining neighbor. The minus-pin fields may be signed. Applying TF3 to that conditional finite graph is an algebraic identity between absolutely convergent partition expansions; no signed-current probability measure is asserted.

Because sigma_z is binary, its conditional prediction is affine:

\[
 \mathbb E(\sigma_x\mid\sigma_z)
 =m_x+\frac{\Gamma(x,z)}{v_z}(\sigma_z-m_z).
\]

The total covariance formula therefore reads
E Cov(sigma_x,sigma_y | sigma_z)=Gamma(x,y)-Gamma(x,z)Gamma(z,y)/v_z.
Insert the conditional TF3 decomposition and TF8. Subtracting the nonvisited part of TF3 proves TF7. This uses the full covariance sum; it supplies no sign for the restricted C-hit sums left open in CL18.

On a translation-invariant finite graph, write

\[
 D_{H,C}(h)=\sum_{z\notin C}d_{H,C}(z,h),\qquad
 Q_{H,C}(h)=\sum_{z\notin C}d_{H,C}(z,h)^2.
\]

Sum TF7 first over y and then over z. Translation invariance gives sum_y Gamma(z,y)=chi_H. With expectation under TF5, the result is

\[
 \boxed{\qquad
 v_H(h)\,\mathbb E_{\nu_{H,h}}|C|
       =\chi_H(h)+\mathbb E_{\nu_{H,h}}Q_{H,C}(h).
 \qquad}
 \tag{TF9}
\]

At zero field the square vanishes, recovering the original susceptibility-normalized first visit. At positive field the excess component volume is an exterior deletion-response square, measured under the actual positive-field tilt.

## 3. The finite susceptibility flow

Direct finite differentiation of TF1 gives

\[
 F_{H,C}'(h)
 =|C|m_H(h)+D_{H,C}(h)
 \tag{TF10}
\]

on a translation-invariant graph. Differentiating the actual row decomposition then gives

\[
 -\frac{\chi_H'(h)}{2\chi_H(h)}
 =\mathbb E_{\nu_{H,h}}F_{H,C}'(h)
 =m_H(h)\,\mathbb E_{\nu_{H,h}}|C|
        +\mathbb E_{\nu_{H,h}}D_{H,C}(h).
 \tag{TF11}
\]

Use TF9 and v_H'=-2m_H chi_H. Define

\[
 \mathscr D_H(h)
 =\mathbb E_{\nu_{H,h}}
     \left[D_{H,C}(h)+\frac{m_H(h)}{v_H(h)}Q_{H,C}(h)\right].
\]

The exact flow is

\[
 \boxed{\qquad
 -\frac{d}{dh}\log\frac{\chi_H(h)}{1-m_H(h)^2}
       =2\mathscr D_H(h)\ge0.
 \qquad}
 \tag{TF12}
\]

Since 0<=d_{H,C}<=m_H, one also has
E_nu D <= mathscr D_H <= (E_nu D)/v_H. The sign of TF12 says that arctanh m_H(h) is concave on the nonnegative field ray. This is a strengthening of the usual GHS consequence m_H''<=0. No novelty claim for that scalar concavity is needed here. TF12 records its exact linear-plus-square exterior response budget under the physical full-normalizer tilt.

For 0<=epsilon<=h, finite h and a finite H, the full law evolves by

\[
 \nu_{H,h}(y,C)
 =\frac{\chi_H(\epsilon)}{\chi_H(h)}
   \nu_{H,\epsilon}(y,C)
   \exp\{-2[F_{H,C}(h)-F_{H,C}(\epsilon)]\}.
 \tag{TF13}
\]

For a bounded field-independent function T of (y,C), its derivative is
d E_nu T/dh = -2 Cov_nu(T,F_{H,C}'). Neither TF13 nor positivity of F' gives monotonicity for an arbitrary geometric event: no association property of this component law is assumed.

## 4. Positive-field domination pays the cubic infinite-volume passage

Fix 0<beta<=beta_c and a compact field interval [epsilon,H_*], where epsilon>0. Take cubic tori of side 2L+1>=5, with one coupling beta on each nearest-neighbor edge. This avoids the nonconstant boundary magnetization of finite free boxes in TF9--TF12. At h>0 their local spin laws converge to the unique original homogeneous state. At zero field, the already adopted uniqueness for beta<=beta_c implies the same prescribed zero-field state as the free-box exhaustion. For each fixed finite C, severing or weakening its incident edges is a bounded positive local change of density, so all corresponding local hole and interpolated laws have the same well-defined limiting construction.

All bounds below are uniform in the torus size. They also hold on finite free induced subgraphs and on the incident-edge interpolations used in the proof.

### 4.1 A uniform covariance kernel with no coupling monotonicity claim

HC8, applied to each finite graph at homogeneous h, gives R_C(h)^2<=exp(-p_epsilon |C|), where

\[
 p_\epsilon=2\log\cosh\epsilon>0,\qquad
 k_\epsilon(x)=e^{-p_\epsilon(|x|_1+1)},\qquad
 K_\epsilon=\sum_{x\in\mathbb Z^3}k_\epsilon(x)
       =e^{-p_\epsilon}\coth^3(p_\epsilon/2)<\infty.
 \tag{TF14}
\]

A connected current component containing x,y has at least dist_graph(x,y)+1 vertices. Applying TF3 at fields h and zero, and using G_H(x,y)<=1, yields

\[
 0\le\Gamma_{H,h}(x,y)
 \le e^{-p_\epsilon(\operatorname{dist}_H(x,y)+1)}
 \le e^{-p_\epsilon(\operatorname{dist}_{\rm ambient}(x,y)+1)}.
 \tag{TF15}
\]

The ambient distance is the torus nearest-neighbor distance, or the lattice l1 distance in a free subgraph. A disconnected pair contributes zero. The torus sum of this kernel is at most K_epsilon. No comparison of a positive-field truncated covariance as bonds are added is used.

For later compact-interval convergence, finite GKS/GHS also gives

\[
 0\le\frac{d}{dh}m_{H,h}(x)=\sum_z\Gamma_{H,h}(x,z)\le K_\epsilon,
 \qquad
 -2K_\epsilon\le\frac{d}{dh}\Gamma_{H,h}(x,y)\le0.
 \tag{TF16}
\]

Indeed the third cumulant is nonpositive by GHS. Its decomposition as
Cov(sigma_x sigma_y,sigma_z)-m_x Gamma(y,z)-m_y Gamma(x,z), with the first covariance nonnegative by GKS, gives the lower bound after summing z. The argument includes repeated indices. Thus local means and covariances, and their hole analogues, converge uniformly on [epsilon,H_*]; the uniformly summable TF15 kernel then passes each original covariance row uniformly. In particular

\[
 M_\beta'(h)=\chi_\beta(h):=\sum_y\Gamma_{\beta,h}(0,y)<\infty
 \quad(h>0).
 \tag{TF17}
\]

This differentiability follows by passing the finite identity
m_H(h)-m_H(epsilon)=integral_epsilon^h chi_H(t)dt. Uniform convergence of the row makes the limiting integrand continuous.

### 4.2 The exterior infinite sum and the derivative of the fixed-hole ratio

For a finite C, interpolate all incident edges from zero to their original values: J_e(t)=t J_e on e meeting C, and keep every other edge unchanged. For z outside C, GKS and the GHS third-cumulant decomposition give

\[
 \begin{aligned}
 0\le d_{H,C}(z,h)
 &=\int_0^1\sum_{e=\{a,b\}:e\cap C\ne\varnothing}
       J_e\operatorname{Cov}_{t,h}(\sigma_z,\sigma_a\sigma_b)\,dt\\
 &\le
 \sum_{e=\{a,b\}:e\cap C\ne\varnothing}
       J_e\,[k_{\epsilon,H}(z-a)+k_{\epsilon,H}(z-b)] .
 \end{aligned}
 \tag{TF18}
\]

Here k_{epsilon,H} denotes the torus or lattice kernel just specified. The last step uses
0<=Cov(sigma_z,sigma_a sigma_b)
<=m_a Gamma(z,b)+m_b Gamma(z,a)
<=Gamma(z,b)+Gamma(z,a)
at each interpolated ferromagnet, followed by TF15.

For a fixed C and z, the original and hole means converge locally. TF18 has a uniformly summable spatial tail around the finitely many endpoints of incident edges. Hence the actual infinite-lattice quantities

\[
 \begin{aligned}
 d_{\beta,C}(z,h)&=M_\beta(h)-m_{\beta,h}^{\setminus C}(z),\\
 D_{\beta,C}(h)&=\sum_{z\in\mathbb Z^3\setminus C}d_{\beta,C}(z,h),\\
 Q_{\beta,C}(h)&=\sum_{z\in\mathbb Z^3\setminus C}d_{\beta,C}(z,h)^2
 \end{aligned}
\]

are well defined, and their finite-torus sums converge uniformly on [epsilon,H_*]. In taking the torus limit, use coordinates centered at 0; for fixed incident endpoints, the torus kernel tail outside a growing centered box is uniformly small. The local limits are the actual original homogeneous and finite-hole laws, not an independently chosen boundary state.

In particular,

\[
 0\le D_{\beta,C}(h)\le2J_CK_\epsilon
           \le12\beta K_\epsilon |C|,\qquad
 0\le Q_{\beta,C}(h)\le M_\beta(h)D_{\beta,C}(h).
 \tag{TF19}
\]

The same bounds hold before the limit. Local means are uniformly continuous by TF16, so these sums are continuous in h. The raw ratio has the finite local limiting definition

\[
 r_{\beta,C}(h)=(\cosh h)^{-|C|}
          \langle e^{-\mathcal E_C}\rangle_{\beta,h},
 \qquad R_{\beta,C}(h)=r_{\beta,C}(h)/r_{\beta,C}(0).
 \tag{TF20}
\]

It is not a quotient of infinite partitions. Its logarithm converges at each h by local spin convergence. TF10 and TF18 give, on the present interval,

\[
 |F_{H,C}'(h)|\le(1+12\beta K_\epsilon)|C|.
\]

Thus F converges uniformly; the already proved uniform convergence of its derivative's explicit mean sum passes the integrated finite derivative identity. Consequently

\[
 \boxed{\quad
 F_{\beta,C}'(h)=|C|M_\beta(h)+D_{\beta,C}(h),\qquad h>0 .
 \quad}
 \tag{TF21}
\]

This proves both differentiability and the value of the actual exterior infinite sum. It does not infer absolute summability by formally differentiating an infinite partition quotient.

### 4.3 Actual source rows, polynomial moments, and derivative convergence

For a finite connected C containing 0 and y, define

\[
 \begin{aligned}
 w_{\beta,h}(y,C)
 &=W_{0y}(C)r_{\beta,C}(h)^2\\
 &=G_\beta(0,y)\,
     \mathbb P_{\beta,0}^{0y,\varnothing}(\mathcal C_0^{12}=C)
        R_{\beta,C}(h)^2,\qquad
 \nu_{\beta,h}(y,C)=w_{\beta,h}(y,C)/\chi_\beta(h).
 \end{aligned}
 \tag{TF22}
\]

The second equality follows by the local source-count and finite-component atom passage in HC15--HC19; the same proof applies to the torus because its zero-field local spin limit is the same state. HC17 and TF15 show that sum_{y,C} w=chi_beta(h). Thus nu is an actual probability measure at every positive h, including beta_c. There is no critical chi_beta(0)-normalized probability in this definition. For beta<beta_c, the second equality in TF5 passes as well with the finite actual zero-field susceptibility.

Here is a single uniform tail estimate that pays all following rearrangements. For any fixed integer k>=0 and N>=0, write n=|C|. In every containing torus and for h in [epsilon,H_*],

\[
 \begin{aligned}
 \sum_y G_H(0,y)\,
  \mathbb E_{H,0}^{0y,\varnothing}
       [n^k R_{H,C}(h)^2\mathbf1_{\{n>N\}}]
 &\le
 \left(\sup_{n>N}n^k e^{-p_\epsilon n/2}\right)
       e^{-p_\epsilon/2}\coth^3(p_\epsilon/4).
 \end{aligned}
 \tag{TF23}
\]

Use n>=dist_H(0,y)+1, split the exponential in half, and sum its remaining distance kernel. Zero source weights are interpreted as zero terms, with no conditional law assigned to them. The right side tends to zero as N increases. For n<=N, only finitely many rooted connected vertex sets occur; for L>N they do not wrap around the torus and all their possible endpoint labels belong to these sets. Each such weight converges uniformly in h by the fixed-set ratio passage. Therefore all the weighted row sums used below, including first and second component moments, have uniform integrable tails.

The normalizer is also uniformly separated from zero. Finite energy gives
v_H(h)>=sech^2(H_*+6beta), and chi_H(h)>=v_H(h); the same holds in the limit. Thus the probability laws in TF22 and their displayed moment averages converge with no vanishing denominator.

For each fixed C, TF19--TF21 show uniform convergence of D, Q and F'. They are all bounded by a constant times n on the positive interval. TF23 therefore passes TF9 and the entire right side of TF11. It also passes differentiation of the row itself: each finite row has derivative -2 sum_{y,C} w F', and these derivatives converge uniformly. Passing the integrated row derivative proves that chi_beta is continuously differentiable on h>0 with that limiting derivative. Hence no derivative is exchanged with an uncontrolled infinite exterior sum, endpoint sum, or complete-component limit.

## 5. The original cubic flow at and below criticality

Write m=M_beta(h), v=1-m^2 and chi=chi_beta(h). Equations TF9--TF12 now hold for the actual infinite cubic state and the actual law TF22:

\[
 \boxed{\quad
 v\,\mathbb E_{\nu_{\beta,h}}|C|
    =\chi+\mathbb E_{\nu_{\beta,h}}Q_{\beta,C}(h),
 \qquad
 -\frac{d}{dh}\log\frac{\chi}{v}
   =2\mathscr D_\beta(h),
 \quad}
 \tag{TF24}
\]

\[
 \mathscr D_\beta(h)
 :=\mathbb E_{\nu_{\beta,h}}
       \left[D_{\beta,C}(h)+\frac{M_\beta(h)}{1-M_\beta(h)^2}
                         Q_{\beta,C}(h)\right]\ge0.
 \tag{TF25}
\]

Every quantity is finite and continuous on a compact positive-field interval. In particular E_nu D <= mathscr D_beta <= E_nu D/v there. The individual one-visit TF7 passes as well by the same finite-set and cardinality argument, with finite positive v_z and the actual hole mean in TF18.

For 0<epsilon<=h<infinity, the rigorous integrated formulation is

\[
 \boxed{\begin{aligned}
 \frac{\chi_\beta(h)}{1-M_\beta(h)^2}
 &=\frac{\chi_\beta(\epsilon)}{1-M_\beta(\epsilon)^2}
       \exp\left(-2\int_\epsilon^h\mathscr D_\beta(t)\,dt\right),\\
 \operatorname{arctanh}M_\beta(h)
       -\operatorname{arctanh}M_\beta(\epsilon)
 &=\frac{\chi_\beta(\epsilon)}{1-M_\beta(\epsilon)^2}
       \int_\epsilon^h
        \exp\left(-2\int_\epsilon^t\mathscr D_\beta(s)\,ds\right)dt .
 \end{aligned}}
 \tag{TF26}
\]

Likewise TF13 holds in infinite volume between any two positive fields, with nu_beta in place of nu_H. For bounded field-independent T its covariance derivative also passes, since F'_C is bounded by a constant times |C| and TF23 pays its expectation. These statements use the actual full-normalizer at both fields.

For beta<beta_c, GHS gives Gamma_beta,h(x,y)<=G_beta(x,y). The finite zero-field susceptibility and local continuity therefore give chi_beta(h)->chi_beta(0) as h decreases to zero. Taking epsilon to zero in the first line of TF26 proves that the nonnegative improper integral of mathscr D is finite on [0,h]. Taking the same limit in the second line gives

\[
 \begin{aligned}
 I_\beta(h)&=\int_0^h\mathscr D_\beta(t)\,dt<\infty,\\
 \frac{\chi_\beta(h)}{1-M_\beta(h)^2}
    &=\chi_\beta(0)e^{-2I_\beta(h)},\\
 \operatorname{arctanh}M_\beta(h)
    &=\chi_\beta(0)\int_0^h e^{-2I_\beta(t)}\,dt .
 \end{aligned}
 \tag{TF27}
\]

At beta_c, the zero-field susceptibility is infinite. Pointwise critical continuity and Fatou imply chi_beta_c(epsilon)->infinity, while M_beta_c(epsilon)->0. TF26 consequently implies

\[
 \int_\epsilon^h\mathscr D_{\beta_c}(t)\,dt
       \longrightarrow\infty\quad(\epsilon\downarrow0,\ h>0\ {\rm fixed}).
 \tag{TF28}
\]

This is an exact qualitative response-budget consequence of the already known critical susceptibility divergence. No rate follows. TF27 is not used at criticality with an infinite prefactor, and no limit of beta approaching beta_c is interchanged with a zero-endpoint integral.

The positive-field endpoint itself leaves every fixed ball at criticality:

\[
 \nu_{\beta_c,h}(Y\in B_L)
 =\frac{\sum_{y\in B_L}\Gamma_{\beta_c,h}(0,y)}{\chi_{\beta_c}(h)}
 \le\frac{\sum_{y\in B_L}G_{\beta_c}(0,y)}{\chi_{\beta_c}(h)}
 \longrightarrow0\qquad(h\downarrow0).
\]

Since each C contains 0 and Y and is connected, its cardinality and lattice diameter also leave each fixed bound in probability. This direct endpoint observation supplies no moving scale or concentration rate. It explains why the vanishing fixed-C integrated cost in TF32 is compatible with the divergent budget in TF28 under a field-dependent law. The coordinator suggested making this distinction explicit; it is not a new critical tail estimate.

## 6. Incident-edge interpolation: a uniform moving-hole upper cost

This direct GKS/GHS consequence was proposed by the coordinator. For a finite C, interpolate its incident couplings by t as in Section 4. At t=0, every spin in C is isolated, so its full-normalizer loss is |C| log cosh h. Finite differentiation with respect to t gives

\[
 F_{H,C}(h)-|C|\log\cosh h
  =\int_0^1\sum_{e:e\cap C\ne\varnothing}
      J_e\,[\langle\sigma_e\rangle_{t,h}
                   -\langle\sigma_e\rangle_{t,0}]\,dt .
 \tag{TF29}
\]

At each interpolated ferromagnet the energy gap is nonnegative by GKS. GHS along the nonnegative field ray gives Gamma_{t,h}(a,b)<=G_{t,0}(a,b), so

\[
 0\le\langle\sigma_a\sigma_b\rangle_{t,h}
                     -\langle\sigma_a\sigma_b\rangle_{t,0}
 \le m_{t,h}(a)m_{t,h}(b)\le m_H(h)^2
 \tag{TF30}
\]

on the original homogeneous torus. The last comparison concerns means as couplings are added. For free boxes one can instead use the limiting original mean M_beta(h) as an upper bound. Pass only the finite endpoints using the local ratio formula and local magnetization convergence. The result is uniform over every deterministic finite C:

\[
 \boxed{\quad
 0\le F_{\beta,C}(h)-|C|\log\cosh h
     \le J_C M_\beta(h)^2
     \le6\beta |C|M_\beta(h)^2.
 \quad}
 \tag{TF31}
\]

With the actual pressure P_beta(h)=integral_0^h M_beta(t)dt, HC11 implies
S_beta(C,h)=F_beta,C(h)-|C|P_beta(h)>=0. Since P_beta(h)>=log cosh h, the same upper bound applies to S. Moreover TF21, first on [epsilon,h], and fixed-C zero-field continuity from HC12--HC14 pay the improper integral

\[
 \boxed{\quad
 \int_0^h D_{\beta,C}(t)\,dt
     =S_\beta(C,h)
     \le J_C M_\beta(h)^2,\qquad
       C\ {\rm fixed\ finite},\quad 0<\beta\le\beta_c.
 \quad}
 \tag{TF32}
\]

The equality follows by letting epsilon decrease to zero in
S(C,h)-S(C,epsilon)=integral_epsilon^h D_C(t)dt, with D>=0. It does not exchange a critical endpoint-row mixture with that integral. In particular the time-dependent law nu_beta,t in TF25 cannot be replaced by a single field's law when averaging TF32. Neither TF30 nor TF31 gives a lower energy gap proportional to M_beta(h)^2.

## 7. What the flow does and does not pay at the original Gaussian scale

The following consequences keep the actual homogeneous field h and the original Gaussian normalizer lambda_R=C_R/W_R. Set

\[
 a=h\lambda_R=u\sqrt{q_R},\qquad
 D=\chi_\beta(0)/\lambda_R,\qquad
 s=6(\beta_c-\beta)\lambda_R,\qquad
 q_R=C_R/W_R^2 ,
 \tag{TF33}
\]

with beta<beta_c and s>0. These are the same parameters as HC/MUI. The actual MUI thermal input gives sD>=1. It does not control the current budget in TF25.

### A sign-only upper certificate still cannot cross the shrinking-field window

If TF27 is used only through I>=0, it gives
M_beta(h)<=tanh(h chi_beta(0)). Hence the proposed normalized subcritical upper certificate is
U=tanh(aD)/a. MUI can use U only if sU<1. In that case, its resulting critical upper value obeys

\[
 \boxed{\qquad
 \frac{U}{1-sU}\ge\frac1a .
 \qquad}
 \tag{TF34}
\]

Indeed tanh x>=x/(1+x), which is equivalent to exp(2x)>=1+2x. Thus U>=D/(1+aD). The denominator sU<1 also makes the lower certificate's denominator positive. The increasing map x/(1-sx), followed by D>=1/s, gives
U/(1-sU)>=D/[1+(a-s)D]>=1/a. If sU>=1 the input fails MUI's positive-denominator gate. Therefore the sign of the strengthened GHS flow still cannot give a bounded critical upper amplitude along a->0, including the full FC finite field grid. TF34 is a lower bound on this proposed upper certificate, not on the physical magnetization.

### The time at which an actual exterior budget would have to accumulate

TF27 also quantifies a necessary feature of a successful actual estimate. Suppose B>0, Ba<1, and the actual subcritical response satisfies M_beta(h)<=Ba. For a fixed K>0 let
tau_K=inf{t>0:I_beta(t)>=K}, with inf(empty)=infinity. Since I is continuous and nondecreasing,

\[
 \min(\tau_K,h)
 \le\frac{e^{2K}\operatorname{arctanh}(Ba)}{\chi_\beta(0)}.
 \tag{TF35}
\]

This follows by lower bounding exp(-2I(t)) by exp(-2K) before tau_K in the exact last line of TF27. If a->0 and D->infinity with B,K fixed, the displayed right side is less than h for all sufficiently large indices. Thus the required order-one budget must be present by a time

\[
 \frac{\tau_K}{h}
 \le \frac{e^{2K}\operatorname{arctanh}(Ba)}{aD}
       =O(D^{-1}),\qquad
 \tau_K=O(a/\chi_\beta(0)).
 \tag{TF36}
\]

This specifies an actual positive-field exterior-response feature. Compared with the pressure-volume relaxation's field scale 1/chi_beta(0), it demands an order-one cost on a smaller field scale by the factor a when a tends to zero. It is a necessary condition under the stated bounded-response premise, not a proved uniform lower estimate for mathscr D_beta. The moving-hole upper TF31 cannot supply that missing lower estimate.

The total budget by the terminal field must also be large enough. Since the integrand in TF27 is nonincreasing,
arctanh M_beta(h)>=h chi_beta(0) exp(-2I_beta(h)). Under the same actual bound M_beta(h)<=Ba this gives

\[
 \boxed{\quad
 I_\beta(h)\ge
  \left[\frac12\log\frac{aD}{\operatorname{arctanh}(Ba)}\right]_+ .
 \quad}
 \tag{TF37}
\]

For a->0 and D->infinity with B fixed, the right side is
(1/2)log D-(1/2)log B+o(1). TF35--TF36 specify the early location of each fixed budget level; TF37 specifies a necessary terminal budget amount. These are consequences of the assumed bounded actual response, not independent lower inputs that prove it. The coordinator suggested recording TF37 alongside the timing statement during development.

## 8. Adopted inputs, roles, and remaining gap

The new content proposed here is the total-covariance application TF7 of CL17, its actual endpoint-row identity TF9/TF24, the explicit exterior linear-plus-square representation TF12/TF25, and the fully paid positive-field passage TF14--TF26. TF31--TF32 give a uniform moving-hole cost upper bound from standard correlation inequalities. TF34--TF37 record exact limits and requirements of using the resulting flow at the original normalizer. The scalar concavity alone is not asserted as a new general inequality.

The remaining mathematical gap is a lower estimate on the actual tilted exterior response budget at the moving beta/h/R parameters. This would have to control the joint law of C and the surviving spins' deletion response, with the same full normalizer. Neither mere component volume nor positivity of the budget closes it. This manuscript proves no positive Binder floor, critical exponent, non-Gaussian field limit, uniqueness of a scaling limit, or conformal covariance.

Directly read sources:

* **CL**: [conditional-current-likelihood-and-erasure-budget.md](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-current-likelihood-and-erasure-budget.md), full 264-LF text read at the fixed commit. Git blob 6de5d42da401a98627380983940f6c155f04f3a8; exact UTF-8 source SHA256 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49, 19551 bytes. Used CL1--CL3 for normalized internal weights, CL6's stated signed-field partition identity, and CL16--CL17 for the exact one-pin ratios. CL18's restricted-subset sign remains open. Its earlier HP source is not represented as a new independent full review here.
* **HC21**: [batch21-critical-homogeneous-normalizer.md](https://github.com/TheorySwampland/ising-model/blob/2b3be30e2139654fd5ad7ad4953d7534b76b66e0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch21-critical-homogeneous-normalizer.md), previously authored and fully read, adopted frozen SHA256 673825db494a836fbbb9534de19146b6c1e8d01cde2fc287bc4a9a070682ae02. Used HC8--HC14 for the cavity ratio and fixed-set continuity, HC15--HC19 for local source laws and exact complete-component passage, and HC20--HC32 for the already recorded pressure-volume scale obstruction. Its continuity/percolation inputs retain their previously stated source scope.
* **EFNR**: [exterior-field-normalizer-loss-and-subcritical-response.md](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), full 333-LF text read; Git blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93. Its finite full-normalizer derivative and original source law underlie HC/TF; the susceptibility-row small-field specialization is not newly packaged as a fourth-cumulant theorem.
* **MUI**: [magnetic-upper-input.md](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-upper-input.md), full 297-LF text read; Git blob 0a1135e79c96f6b0859bdb82bb437781ea438e78. Used the physical exponent-field normalization, standard GKS/GHS setting, thermal inequality 6(beta_c-beta)chi_beta(0)>=1, and the finite positive-denominator transfer. No independent non-Gaussian amplitude input is extracted from it.

All derivations above are analytic. The companion check-tilted-current-flow.py sums the complete zero/even-positive/odd current sectors and compares them with exact rational finite spin sums. Its 81 checks pass on a finite triangle, a four-cycle and a nonuniform path; they cover actual source normalizers, the positive-field mass, TF7's repeated labels, TF9, TF11 and TF12. There is no current-count cutoff or floating-point tolerance. This only tests finite conventions and cannot replace the infinite-volume proof. Only this unit's scratch development was written by this author. Other units are read-only and have equal evidentiary standing.
