# EB80: endpoint Bochner and local Taylor payment boundaries

**Unit:** Ising 3.3.5. **Natural batch candidate:** 80.
**Mathematical coauthors:** /root/resume_slp_reception and /root.
Both are authors with **0 independent votes**. This is a formation-stage
candidate, not a frozen or independently reviewed result. No final root
reading, author acceptance, or publication is pre-recorded.

The finite conclusions are an exact scalar-variance representation of the original moving
HS fee, a genuine uniform Euclidean-field ball bound from the accepted initial tensor
hierarchy, and explicit limits of the resulting Taylor/Gaussian certificates. The scalar
representation retains both marked mean curvature and conditional curvature variance. The
ball bound has positive radius but does not cover a uniform share of the actual
positive-time weighted observation in growing dimension. The specified Gaussian absolute
majorants have zero time radius; this is not divergence of the actual Ising fee. A
fixed-model initial check is included only to verify the endpoint normalization.

The original critical 3D non-Gaussian conformal scaling-limit problem remains **OPEN**. In
particular this paper does not pay H_d(t)<=C Ubar(t) on a uniform positive-time interval.

## 1. Original finite model and exact endpoint weight

Use the accepted finite setup of
[BSR76](../bridge_score_followup/original-gram-bridge-score-reduction.md) and
[DTH78](../deletion_tensor_hierarchy_followup/original-gram-deletion-tensor-hs-hierarchy.md).
The graph is finite, loopless, ferromagnetic, zero-field, and has finite couplings. The
complete original source X=sum_i w_i sigma_i has w>=0; G_ij=E_0 sigma_i sigma_j, F=Gw, and
the original observation rates obey q>=0 and qF<=w. On I_*={i:q_i>0,F_i>0}, put
s_i=sqrt(q_i)sigma_i, f_i=sqrt(q_i)F_i, N=|I_*| and rho=||Cov_0(s)||op<=1. The original
source-plus-vacuum integer-current law is Q_k. Define B_C=Cov_0(s)-Cov_0(s outside C),
P_kij=2 f_k E_Qk B_C(i,j), and T0=||P||HS^2. Exactly one Gram gives

\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)
                    \langle B_C,B_D\rangle_{HS}.
\]

All ordered slots, physical coincidences, full original weights and Gram diagonal terms
remain. Independence under Q_k tensor Q_k is not asserted under Pi0. No-active models are
raw zero and form no normalized law; in an active model T0>0 and rho>0. This paper uses
precisely DTH's internally accepted higher-order deletion premise, not a new attribution
of higher-order results to an external theorem.

Work in the original source-active observed coordinates, after the exact source-free block
factorization from BSR76. For every supported record (k,C,D), use the following notation.

The real field is h_i=sqrt(q_i)z_i. For a vertex set U, zeta_U(z) is Z_U(h)/Z_U(0), with
the usual 2^(-|U|) normalization canceling in this ratio. The actual observation O_t=t
s+W_t has density p_t; W is standard Brownian motion independent of the original initial
spin. Write q_Sigma=sum_i q_i over the active coordinates and let phi_t be the centered
Gaussian density with covariance t I_N. Set

\[
 R_E(z)=\zeta_{V\setminus E}(z)/\zeta_V(z),\quad
 K=R_C^2R_D^2,\quad
 d_E=\mu-\mu_E,\quad \Delta_E=\mathsf C-\mathsf C_E,\quad
 M_E=\sum_{i\in E}q_i .
 \tag{EB1}
\]

Complement means and covariance matrices are zero-extended. Write

\[
 S=d_C+d_D,\quad Y=|d_C|^2+|d_D|^2,\quad
 J_E=\|\Delta_E\|_{HS}^2,\quad \rho=\rho_*\le1.
\]

The separate actual covariance caps are 0 <= C,C_C,C_D <= rho I in Loewner order. They do
not make Delta_E PSD.

For t>0, set u_CD(t)=integral p_t K >0 and

\[
 \nu_{CD,t}(dz)=p_t(z)K(z)\,dz/u_{CD}(t),\qquad
 \mathfrak E_t[F]=E_{\Pi_0}\int p_t(z)K(z)F(C,D,z)\,dz.
 \tag{EB2}
\]

Thus Ubar(t)=mathfrakE_t[1] and H_d(t)=mathfrakE_t[J_C+J_D]. This notation never replaces
Pi0 by a supremum or a bare-Q law.

The exact unnormalized endpoint density contains

\[
 p_tK=\varphi_t(z)e^{-t q_\Sigma/2}
          \frac{\zeta_{V\setminus C}(z)^2
                \zeta_{V\setminus D}(z)^2}{\zeta_V(z)^3}.
 \tag{EB3}
\]

The original 4 f_k^2 Q_k(C)Q_k(D) <B_C,B_D>/T0 coefficients remain outside this density
exactly as in BSR14. The common Gaussian and every source-free output block are handled by
the same actual observation. No new posterior experiment is declared.

## 2. A scalar Stein residual without any third tensor

Let V_CD,t=-log(nu_CD,t density); its additive constant is immaterial. Differentiating EB3
gives

\[
 \nabla V=z/t-\mu+2S,\qquad
 Q_t:=\nabla^2V=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D.
 \tag{EB4}
\]

In particular, for lambda_t=t^{-1}-4rho,

\[
 \lambda_t I\preceq Q_t\preceq(t^{-1}+3\rho)I .
 \tag{EB5}
\]

These are bounds for each pair's endpoint law. No curvature bound for the mixture over
pairs or over the MM77 marked conditional law is inferred.

Use the reversible endpoint operator

\[
 \mathcal L_\nu=\Delta_z-\nabla V\cdot\nabla .
\]

It has diffusion coefficient one, unlike the original filtering generator's one-half. Set
phi_E=log R_E. Then grad phi_E=-d_E, Hess phi_E=-Delta_E. The fixed spin length gives the
exact trace identity

\[
 \Delta_z\phi_E=-M_E+|\mu|^2-|\mu_E|^2.
\]

Consequently

\[
 \boxed{\mathcal L_\nu\phi_E
  =-M_E+(z/t+\mu_E+2S)\cdot d_E=:g_E.}
 \tag{EB6}
\]

Indeed, insert grad phi_E=-d_E in the operator, and use |mu|^2-|mu_E|^2=(mu+mu_E) dot d_E.
This leaves precisely EB6. In particular

\[
 E_\nu g_E=0,\qquad
 E_\nu[(z/t+\mu_E+2S)\cdot d_E]=M_E .
 \tag{EB7}
\]

All these are fixed finite identities. Positive-order derivatives of the log normalized
partitions are bounded, ratios have at most exponential linear growth, and EB3 has a
Gaussian tail times such growth. Thus phi_E and all quantities in EB6 have the required
integrability. A smooth cutoff on balls, followed by dominated convergence, justifies each
integration by parts. The dominating constants may depend on the finite model; their
existence alone is not a uniform estimate.

## 3. Full HS energy is exactly an endpoint scalar variance minus curvature

For two such smooth functions phi,psi, differentiation and integration by parts give the
polarized Bochner identity

\[
 E_\nu[(\mathcal L_\nu\phi)(\mathcal L_\nu\psi)]
 =E_\nu\langle\nabla^2\phi,\nabla^2\psi\rangle_{HS}
   +E_\nu[(\nabla\phi)^TQ_t\nabla\psi].
 \tag{EB8}
\]

For completeness, differentiate L_nu psi: grad L_nu psi=L_nu grad psi-Q_t grad psi. In
E[(L_nu phi)(L_nu psi)]=-E grad phi dot grad L_nu psi, apply integration by parts to each
component of L_nu grad psi. The resulting first term is the Hessian inner product. This
proves EB8, including its coefficient and sign, without a third-cumulant estimate.

Putting phi=psi=phi_E yields

\[
 \boxed{E_\nu J_E=E_\nu g_E^2-E_\nu[d_E^TQ_t d_E].}
 \tag{EB9}
\]

The scalar square is a variance by EB7. This identity removes ambient third tensors
completely, while retaining the exact Z_V^{-3} endpoint density and the original current
coefficient of every record.

Define the unnormalized actual averages

\[
 \mathscr S(t)=\mathfrak E_t[Y],\qquad
 \mathscr G(t)=\mathfrak E_t[g_C^2+g_D^2].
\]

Multiplying EB9 by u_CD and averaging the original Pi0 gives, exactly,

\[
 \boxed{\mathscr G(t)=H_d(t)
       +\mathfrak E_t[d_C^TQ_t d_C+d_D^TQ_t d_D].}
 \tag{EB10}
\]

Thus, if 0<t<1/(4rho),

\[
 H_d+\lambda_t\mathscr S
 \le\mathscr G
 \le H_d+(t^{-1}+3\rho)\mathscr S .
 \tag{EB11}
\]

BSR's already established diagonal odd-score estimate is

\[
 \mathscr S(t)\le\frac{t}{1-4\rho t}H_d(t)=H_d(t)/\lambda_t.
 \tag{EB12}
\]

Combining EB11–12 gives the useful quantitative equivalence

\[
 \boxed{
 H_d(t)\le\mathscr G(t)
 \le\frac{2-\rho t}{1-4\rho t}\,H_d(t),
 \qquad 0<t<1/(4\rho).
 }
 \tag{EB13}
\]

For any fixed rho t <= a <1/4, the two actual unnormalized fees differ by at most the
displayed universal factor (2-a)/(1-4a). The same comparison holds after dividing by the
positive Ubar(t).

This is an equivalence, not payment. A proof of mathscrG(t) <= C Ubar(t) would suffice,
but no such estimate has been proved here. Finite integration-by-parts validity, the
deterministic mass term M_E in g_E, or covariance operator bounds do not by themselves
bound its variance uniformly. The terms z/t and mu_E remain inside the exact scalar square
and cannot be independently discarded.

## 4. The marked conditional curvature variance is explicitly retained

For the ordered label ell=(k,i,j), define exactly

a_ell,C=2 f_k B_C(i,j), Xi_ell(z)=E_Qk[a_ell,C R_C(z)^2], and pi_ell,z(C)=Q_k(C)a_ell,C
R_C(z)^2/Xi_ell(z) when Xi_ell(z)>0. Entrywise positivity of B_C makes these measures
nonnegative. A label with Xi_ell(0)=0 is an identically zero channel and is never divided
by. For a positive label the finite sum is positive at every real z. Expanding the single
original Gram in the displayed Pi0 formula gives the conditional algebraic law pi tensor
pi for C,D at that label and endpoint. This is the finite marked-mixture identity of [MM77
v2](../marked_mixture_followup_v2/original-gram-marked-mixture-cap-entropy.md), W2--7; the
argument here uses no unresolved fixed-mark comparison.

Let V_ell=E_pi ||Delta_C-E_pi Delta_C||_HS^2. Then the entire variance part of the
marked-mixture expansion is exactly

\[
 H_{\rm var}(t):=\frac{2}{T_0}\sum_\ell\int p_t\Xi_\ell^2 V_\ell
       =\mathfrak E_t\|\Delta_C-\Delta_D\|_{HS}^2 .
 \tag{EB14}
\]

No resampling or new physical experiment is used in this equality. Apply EB8 to
phi_C-phi_D. It gives

\[
 \boxed{
 H_{\rm var}(t)=
 \mathfrak E_t\left[
   (g_C-g_D)^2-(d_C-d_D)^TQ_t(d_C-d_D)\right].
 }
 \tag{EB15}
\]

The exact difference residual simplifies to

\[
 g_C-g_D=-(M_C-M_D)
       +(z/t+\mu+S)\cdot(d_C-d_D).
 \tag{EB16}
\]

To verify EB16, subtract EB6 and use mu_C dot d_C-mu_D dot d_D =(mu-S) dot(d_C-d_D). No
ambient third tensor occurs.

The remaining marked mean-curvature energy is H_mean=H_d-H_var. Polarizing EB8 instead
gives

\[
 H_{\rm mean}(t)
 =2\mathfrak E_t[
       g_Cg_D-d_C^TQ_t d_D]
 =\frac{2}{T_0}\sum_\ell\int p_t\Xi_\ell^2
                   \|E_\pi\Delta_C\|_{HS}^2\ge0 .
 \tag{EB17}
\]

The final nonnegativity belongs to the actual expanded average. Neither the pointwise
cross term nor d_C dot d_D is assigned an unsupported sign. EB15 and EB17 account for both
parts of that expansion; bounding only the marked mean gradient would not pay EB15.

## 5. Accepted initial tensor hierarchy

Write D_C^(2r) for the actual deletion tensor of DH4, and distinguish the scalar constants
by the superscript sc:

\[
 T_{r,C}=\|\mathscr D_C^{(2r)}\|_{HS}^2,\qquad
 D_n^{\rm sc}=2^{-n}(\sec^4)^{(2n)}(0),
\]
\[
 E_{\Pi_0}T_{r,C}^m\le A_{r,m},\quad
 A_{r,m}=\frac{2^{1-m}D_{2rm}^{\rm sc}
                   (2r-1)!((2r)!)^{m-1}(m-1)!}{(2rm-1)!}.
                                                               \tag{EB18}
\]

In particular A_r,1=D_2r^sc. For 0<a<pi/2, DH12 gives

\[
 D_n^{\rm sc}\le\frac{\sec^4(a)(2n)!}{2^n a^{2n}}.   \tag{EB19}
\]

## 6. A positive uniform Euclidean-field radius

The finite-model analytic germ of Delta_C at zero is

\[
 \Delta_C(z)=\sum_{r\ge1}\frac{(-1)^{r-1}}{(2r-2)!}
        \mathscr D_C^{(2r)}[\cdot,\cdot,z^{\otimes(2r-2)}].
                                                               \tag{EB20}
\]

Odd orders vanish by spin flip. For k=2r-2, tensor Cauchy--Schwarz and then the actual Pi0
moment bound give

\[
 \left(E_{\Pi_0}\left\|
       \mathscr D_C^{(2r)}[\cdot,\cdot,z^{\otimes k}]
                      \right\|_{HS}^2\right)^{1/2}
 \le\sqrt{D_{2r}^{\rm sc}}\,|z|^k.                 \tag{EB21}
\]

The elementary central-binomial bound implies sqrt((4r)!)<=2^(2r)(2r)!. With x=2R^2/a^2<1,
Minkowski and EB19 yield

\[
 \sum_{r\ge1}\frac{\sqrt{D_{2r}^{\rm sc}}R^{2r-2}}{(2r-2)!}
 \le F_a(R):=\frac{4\sec^2 a}{a^2}\frac{1+3x}{(1-x)^3}.
                                                               \tag{EB22}
\]

Indeed each summand is at most (2 sec^2(a)/a^2)(2r)(2r-1)x^(r-1), and differentiating the
elementary geometric series twice gives sum_r(2r)(2r-1)x^(r-1) =2(1+3x)/(1-x)^3. This is a
summable bound on the sup over |z|<=R.

The convergent series is the actual Delta, not just a formal object. For each fixed finite
model there are finitely many component-set records; every record in the support has
positive Pi0 mass. EB21--22 therefore also give convergence for each supported record on
the ball. For any real unit vector v, restrict to z=u v. The sum is real analytic for
|u|<a/sqrt(2), agrees with the actual finite Ising covariance difference near zero, and
the latter is real analytic on the entire real line because its finite partition functions
are strictly positive. Uniqueness of real analytic continuation along that interval
identifies them. No convergence at arbitrary complex fields is assumed.

Consequently the quantifiers are

\[
 \boxed{\begin{gathered}
 0<a<\pi/2,\quad 0\le R<a/\sqrt2:\\
 \sup_{\text{finite adapted models}}\;
 \sup_{|z|\le R}\big(E_{\Pi_0}J_C(z)\big)^{1/2}
 \le F_a(R).
 \end{gathered}}                                    \tag{EB23}
\]

The same statement holds for D by symmetry of the original Gram law. Thus any R<pi/(2
sqrt(2)) has a uniform finite upper bound. This is a valid available radius; no sharp
radius is claimed.

There is also a pointwise original-weight version. The separate covariance caps
0<=C,C_C<=rho I give ||Delta_C||op<=rho. Since log R_C(0)=0 and grad log R_C(0)=0,
integration on a real segment gives |log R_C(z)|<=rho |z|^2/2. Hence

\[
 e^{-2\rho R^2}\le K_{CD}(z)\le e^{2\rho R^2}\quad(|z|\le R).
                                                               \tag{EB24}
\]

Writing h(z)=E_Pi K(J_C+J_D) and u(z)=E_Pi K, EB23--24 imply

\[
 h(z)\le 2e^{4\rho R^2}F_a(R)^2u(z)\quad(|z|\le R). \tag{EB25}
\]

After integration against the actual p_t this pays exactly the ball-restricted part of
EB2. It does not pay its complement.

## 7. A fixed ball does not cover positive-time observation

For every fixed t>0 the density of O_t is a mixture of Gaussian densities of covariance t
I_N, so p_t(z)<=(2 pi t)^(-N/2). The ball volume satisfies Vol(B_R)<=exp(alpha
R^2)(pi/alpha)^(N/2): multiply its indicator by exp(alpha(R^2-|z|^2)) and integrate over
all Euclidean space. Choose alpha=N/(2R^2) when R>0. Thus

\[
 \Pr(|O_t|\le R)\le\left(\frac{eR^2}{Nt}\right)^{N/2}.
                                                               \tag{EB26}
\]

For R=0 the probability is zero. In particular, for every fixed t>0 and fixed finite R,
the bound tends to zero as N tends to infinity. It holds for arbitrary dependence among
the initial spins.

The same issue remains under the actual K-weighted endpoint, so it cannot be dismissed as
merely an unweighted observation defect. Put

\[
 u_{CD}(t)=\int p_tK_{CD},\qquad
 \nu_{CD,t}(dz)=p_t(z)K_{CD}(z)\,dz/u_{CD}(t).
\]

BSR's exact endpoint potential V=-log(p_tK) up to a constant obeys

\[
 \nabla^2V=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D,
 \quad (t^{-1}-4\rho)I\preceq\nabla^2V
                         \preceq(t^{-1}+3\rho)I.   \tag{EB27}
\]

For 0<t<1/(4rho), V is even and strictly convex, so its minimum is at zero. Set
Lambda=t^(-1)+3rho. Integrating the upper Hessian bound gives V(z)<=V(0)+Lambda |z|^2/2,
and therefore integral exp(-V)>=exp(-V(0))(2 pi/Lambda)^(N/2). The lower bound V(z)>=V(0)
now gives the density bound nu_CD,t(z)<=(Lambda/(2 pi))^(N/2). Consequently

\[
 \nu_{CD,t}(B_R)\le
      \left(\frac{e(t^{-1}+3\rho)R^2}{N}\right)^{N/2}.
                                                               \tag{EB28}
\]

Multiply by the positive weights Pi0(k,C,D)u_CD(t)/Ubar(t) and sum. The same estimate
holds for the normalized original weighted mixture. For fixed 0<t<1/4 and R, rho<=1 makes
this mass tend to zero uniformly over records as the active dimension grows.

Increasing N is possible within connected finite adapted models with strictly positive
full source: take any permutation-symmetric complete ferromagnetic graph, w_i=1 and
q_i=1/chi, where chi=sum_j G_ij. Then qF=w and all N coordinates are active. No
susceptibility asymptotic or source-free extra block is used in this example.

EB26--28 prove a limitation of the fixed-ball coverage argument. They do not give a lower
bound on J or on H_d/Ubar. The HS integrand could be small throughout most of the
complement; that possibility is entirely compatible with these estimates.

## 8. Growth of the explicit DTH certificate constants

Lower bounds in this section are on the explicit constants in EB18, not on any Ising
tensor moment. Write tan z=sum_(n>=0) b_n z^(2n+1). From (tan z)'=1+tan^2 z, b_0=1 and

\[
 (2n+1)b_n=\sum_{i=0}^{n-1}b_i b_{n-1-i}\quad(n\ge1).
\]

Induction gives b_n>=3^(-n), because the sum is at least n 3^(-(n-1)) and 3n>=2n+1. The
coefficient of z^(2n) in sec^2 z is (2n+1)b_n. All coefficients are nonnegative, so the
corresponding coefficient of sec^4 z is at least that of sec^2 z. It follows that

\[
 \boxed{D_n^{\rm sc}\ge\frac{(2n)!(2n+1)}{6^n}.}    \tag{EB29}
\]

Combining EB19 and EB29 with EB18 shows, for every fixed integer r>=1,

\[
 \log A_{r,m}=(2r+1)m\log m+O_r(m)\quad(m\longrightarrow\infty).
                                                               \tag{EB30}
\]

Here the elementary integral bounds on log(n!) give log(n!)=n log n-n+O(log(n+1)); no
mathematical computation is used. The factorials (4rm)!, (m-1)!, and (2rm-1)! contribute
respectively 4r, 1, and -2r to the coefficient of m log m. The other factors contribute
O_r(m). This agrees with DH14's (m!)^(2r+1) growth and the accepted stretched exponent
1/(2r+1).

One might choose an r-dependent higher moment to improve the first moment used in EB21.
Define exactly the Jensen-envelope constants

\[
 B_r^*=\inf_{m\in\{1,2,\ldots\}}A_{r,m}^{1/m};
 \qquad E_{\Pi_0}T_{r,C}\le B_r^*.                 \tag{EB31}
\]

They still satisfy the explicit lower bound

\[
 \boxed{B_r^*\ge \frac{c^r r^{4r}}{4r},\qquad
                   c=\frac{64}{9e^6}>0.}          \tag{EB32}
\]

To verify it, use D_2rm^sc>=(4rm)!/6^(2rm) and rewrite
(2r-1)!((2r)!)^(m-1)=((2r)!)^m/(2r). The bounds n!>=(n/e)^n and (2rm-1)!<=(2rm)^(2rm) then
give

\[
 A_{r,m}^{1/m}\ge
 2^{1/m-1}(2r)^{-1/m}((m-1)!)^{1/m}
               c^r r^{4r}m^{2r}.
\]

The first two factors are at least 1/(4r), and the remaining m-dependent factors are at
least one. This proves EB32 uniformly in m, including m=1. Also B_r^*<=A_r,1, so the
hierarchy supplies both an upper and a lower growth estimate for these certificate
constants. It supplies no corresponding lower estimate for E T_r.

## 9. Zero radius of the initial-Wick DTH certificate

Let G be a standard N-dimensional Gaussian, independent of Pi0, and let H_k(G)=:G^tensor
k: be the multivariate Wick tensor. If T has two free HS indices and is symmetric in its
last k indices, Gaussian orthogonality gives

\[
 E_\gamma\|T:H_k(G)\|_{HS}^2=k!\|T\|_{HS}^2.
                                                               \tag{EB33}
\]

Different k are orthogonal. These identities follow by expanding exp(v dot G-|v|^2/2),
whose pair expectation is exp(v dot w), and equating the homogeneous coefficients. Thus
they include all repeated coordinate indices, without treating ordered tensor entries as
independent scalar Hermite polynomials.

Consider the explicitly auxiliary initial-derivative Wick series

\[
 W_t(C,G)=\sum_{r\ge1}\frac{(-1)^{r-1}t^{r-1}}{(2r-2)!}
                \mathscr D_C^{(2r)}:H_{2r-2}(G).    \tag{EB34}
\]

For its finite partial sums the squared L2(Pi0 x gamma) norm is exactly the corresponding
partial sum of

\[
 \sum_{r\ge1}\frac{t^{2r-2}}{(2r-2)!}E_{\Pi_0}T_{r,C}.
                                                               \tag{EB35}
\]

This identity is an exact criterion for the auxiliary orthogonal series. Substitution of
only the known first-moment upper bounds proposes the sufficient certificate

\[
 \mathcal M(t)=\sum_{r\ge1}
                \frac{D_{2r}^{\rm sc}t^{2r-2}}{(2r-2)!}.
                                                               \tag{EB36}
\]

For every t>0 this particular series diverges: EB29 bounds its r-th term below by (4r)!
t^(2r-2)/(6^(2r)(2r-2)!), and the factorial ratio is a product of 2r+2 integers each at
least 2r-1. Its terms do not tend to zero. Even replacing D_2r^sc by the optimized B_r^*
does not help. Indeed EB32 and (2r-2)!<=(2r)^(2r-2) imply that its r-th term is at least

\[
 \frac{c^r r^{4r}t^{2r-2}}{4r(2r)^{2r-2}},
\]

which again tends to infinity for every fixed t>0.

Thus the explicit DTH positive-term certificate has zero time radius. It does NOT follow
that the exact series EB35 diverges, since its unknown moments can be much smaller than
their upper bounds. It also does NOT follow that Delta_C(sqrt(t)G), H_d(t), or
H_d(t)/Ubar(t) diverges: EB34 is not the ordinary field evaluation in the first place.

## 10. Actual Hermite coefficients are heat-shifted

For the actual function F_C(G)=Delta_C(sqrt(t)G), its unique Gaussian L2 expansion is
sum_k a_k,t(C):H_k(G). In the ordered symmetric tensor convention its coefficients are

\[
 a_{k,t}(C)=\frac1{k!}E_\gamma[
                       \Delta_C(\sqrt tG)\otimes H_k(G)]
          =\frac{t^{k/2}}{k!}
                       E_\gamma[\nabla^k\Delta_C(\sqrt tG)].
                                                               \tag{EB37}
\]

The first equality means componentwise expectation on the two matrix indices and the k
Hermite indices. Gaussian integration by parts proves the second. For a fixed finite model
all real-field cumulants and every fixed-order derivative are bounded; hence the
integration by parts is legitimate. The covariance cap also makes F_C square integrable
for every finite N. None of this yields a dimension-uniform relative HS estimate.

The expectation of the derivative in EB37 is its heat evolution from the origin. Replacing
it by its value at zero is incorrect. Writing that heat evolution as its own formal
Laplacian Taylor series would require an additional convergence proof, including the trace
costs. The initial-derivative series EB34 is a Wick-ordered auxiliary series, formally
related to backward heat, rather than the expansion EB37 of the actual covariance
difference. Under the actual endpoint law the Gaussian Hermites are not orthogonal at all
without retaining the entire non-Gaussian density in EB2.

## 11. Ordinary Gaussian Taylor retains self-contractions

For even k and a symmetric derivative tensor T with two free matrix indices, the exact
finite polynomial identity is

\[
 T[G^{\otimes k}]=\sum_{j=0}^{k/2}
       \frac{k!}{2^j j!(k-2j)!}
                  (\operatorname{Tr}^jT):H_{k-2j}(G).
                                                               \tag{EB38}
\]

Tr contracts pairs among the k field indices only. Expanding exp(v dot
G)=exp(|v|^2/2)exp(v dot G-|v|^2/2) proves the coefficient and includes every possible
self-pairing. EB33 therefore gives

\[
 E_\gamma\left\|\frac{t^{k/2}}{k!}T[G^{\otimes k}]\right\|^2
 =t^k\sum_{j=0}^{k/2}
       \frac{\|\operatorname{Tr}^jT\|^2}
                    {4^j(j!)^2(k-2j)!}.           \tag{EB39}
\]

For a rank-k field tensor, Cauchy--Schwarz on each trace gives ||Tr^j T||<=N^(j/2)||T||.
Using only DTH's untraced HS moments and this contraction inequality leaves the dimension
factor. This does not rule out stronger trace identities specific to Ising spins; the
following claim concerns only the displayed bound. The resulting direct termwise
Minkowski majorant for ordinary Gaussian Taylor evaluation is

\[
 \sum_{r\ge1}\sqrt{D_{2r}^{\rm sc}}\,t^{(2r-2)/2}
 \left[\sum_{j=0}^{r-1}
       \frac{N^j}{4^j(j!)^2(2r-2-2j)!}\right]^{1/2}.
                                                               \tag{EB40}
\]

Already the j=0 part of this upper majorant fails the term test at every t>0, by EB29. The
same holds with D_2r^sc replaced by B_r^*, by EB32. Higher self-contractions therefore
cannot repair this positive-term certificate; discarding them is also not legitimate.

There can be cancellations between different r contributing to the same lower Hermite
chaos. EB40 deliberately loses such cancellations. Neither the term test for EB40 nor that
for EB36 says they are absent in the actual Ising function. Exchanging its Taylor series
with the unbounded Gaussian integral would first require precisely an estimate not
furnished by these majorants.

## 12. Fixed-model small-time consistency check

This paragraph is an initial consistency check, not another positive-time estimate. Hold
one finite active model and its original Pi0 fixed. Writing z=sqrt(t)y gives, for every
fixed y,

\[
 g_E(\sqrt t\,y)\longrightarrow y^TB_E^0y-M_E,\qquad
 K(\sqrt t\,y)\longrightarrow1.
 \tag{EB41}
\]

Indeed d_E(z)=B_E^0z+O(|z|^3) by spin flip and smoothness, whereas mu_E(z) and S(z) are
O(|z|). The trace identity is tr B_E^0=M_E. There is an actual integrable domination, not
just a formal expansion: the global covariance caps imply |d_E(z)|<=rho|z|,
|mu_E(z)|<=rho|z| and |S(z)|<=2rho|z|. Therefore

\[
 |g_E(\sqrt t\,y)|
 \le M_E+(\rho+5\rho^2t)|y|^2.
\]

Also log zeta(z)<=rho|z|^2/2 and |log R_E(z)|<=rho|z|^2/2, using their zero gradients at
zero. The scaled density p_t K is consequently bounded by phi(y) exp((5/2)rho t |y|^2).
Take a fixed t0<1/(5rho). A Gaussian times this envelope and a fourth-degree polynomial is
integrable in the fixed finite dimension. There are finitely many component sets.
Dominated convergence applies to the actual Pi0 sum.

For standard Gaussian y, direct fourth-moment contraction gives E(y^T B y-tr B)^2=2
tr(B^2), also for symmetric indefinite B. Thus the exact fixed-model limit is

\[
 \boxed{\lim_{t\downarrow0}\mathscr G(t)=2H_d(0).}
 \tag{EB42}
\]

The dominating dimension, component masses and remainder bounds need not be uniform over
models. EB42 neither pays mathscrG at positive time nor extends the initial BSR/DC fee to
a uniform time window.

## 13. Exact scope and the remaining uniform fee

The exact endpoint identities EB9/EB13/EB15/EB17 retain both parts of the marked energy
and identify the still unpaid scalar variance. The additional hand conclusions are
EB23--25, the coverage limitations EB26--28, the growth calculations EB29--32, and the
zero-radius statements for the explicitly defined sufficient certificates EB36/EB40.
EB33/EB37--39 specify the coefficients and contractions that prevent identifying those
certificates with the actual fee.

A route through genuine Hermite coefficients would need control of the heat-shifted
derivatives in EB37, with their self-contractions, and then the actual original weighted
endpoint. A route through ordinary Taylor summation would need cancellations or
substantially stronger mixed contracted-tensor bounds permitting integration beyond the
fixed Euclidean ball. DTH's finite-order moments alone have not provided either step
through the criteria audited here.

The zero-radius statement is a failure theorem for these particular positive-term
majorants, not an impossibility theorem for all uses of DTH, and not a counterexample to a
true uniform positive-time HS bound. No conditional-record supremum, alternate root law,
changed q, uniform window inferred from fixed-model continuity, or changed T0 is used.
There is no new payment of the exit tail, full H, or original 3D goal.

## 14. Formation provenance and direct-premise boundary

The writer's original unfrozen [static endpoint
note](../positive_time_hs_followup/slp-static-endpoint-bochner-and-fixed-mark-tests.md)
and [Taylor/Wick
audit](../positive_time_hs_followup/slp-initial-tensor-taylor-wick-radius-audit.md) remain
unchanged historical working objects. Their fixed-mark tests and the separate theta-graph
diagnostic are not theorems of this paper. Root supplied the positive-time target, the
static integration-by-parts route, and the request to audit resummation. Both root and the
writer are mathematical coauthors, not independent reviewers.

The direct mathematical inputs are BSR's exact density, covariance caps, source-free block
cancellation and conditional Poincare estimate; DTH's accepted DH4--6 and DH9--12
hierarchy; and MM77 v2's finite one-Gram marked algebra, also reproduced above. No
all-order external attribution, peer interpolation endpoint estimate, fixed-mark maximum,
or candidate initial-to-positive-time extension is silently added as a premise. DTH
acceptance was actually read by the writer; its old author-formation status sentence is
preserved in the frozen main and is superseded by its separate accepted chain, not by
editing that historical sentence.

All mathematics here was derived by hand. Administrative text assembly and byte checks are
not mathematical computation or independent review. This candidate has not yet been given
a source/freeze pair, a new review, an author final reading control, or a publication
receipt.
