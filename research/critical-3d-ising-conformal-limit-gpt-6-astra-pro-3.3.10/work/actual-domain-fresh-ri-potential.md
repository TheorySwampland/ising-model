# Actual-domain potential mass and a paid fresh-RI sampling event

NEW exploration, formed by /root/critical_profile_quantitative after the B47/B48 and finite-absorption memo freezes. Created 2026-10-13 04:00:23 UTC. Zero independent votes. The finite absorption memo b2a4d7aeba33cd9ce0e3bf52bd57732381895e30 remains unchanged. No new positive thermal-budget theorem or q_cert bound is claimed here.

## 1. Original objects and the exact current-domain deficit

Keep beta=beta_c(Z^3), E=Z^3, w_R(x)=exp(-|x|^2/(2R^2)), every real R>=1, and original critical G_E. For an arbitrary actual surviving induced domain D, including a random domain determined by past RI, set

    F_R(v)=sum_x w_R(x)G_E(v,x), chi_R=F_R(0),
    W_R=sum_x w_R(x), A_R=sum_x w_R(x)^2,
    f_D(v)=1_D(v) sum_(x in D)w_R(x)G_D(v,x),
    V_D=sum_v w_R(v)f_D(v), L_D=V_R-V_D,
    Q_D=sum_v w_R(v)f_D(v)^2.

All sources are the complete original Gaussian restricted only by the actual domain. Free finite-volume limits define domain covariances. Entrywise GKS gives 0<=f_D<=F_R and

    L_D=sum_v w_R(v)[F_R(v)-f_D(v)]>=0.          (P1)

This identity is a scalar nonnegative weighted deficit. No positive-semidefinite or Loewner comparison of covariance differences is asserted.

## 2. Gaussian lower profile and a stable global squared-potential mass

Symmetry G_E(0,x)=G_E(0,-x) gives the exact formula

    F_R(v)=w_R(v) sum_x G_E(0,x)w_R(x)
                           cosh(x dot v/R^2)
           >=w_R(v) chi_R.

The nonnegative Fourier transform of the full Gaussian and the positive covariance spectral measure give F_R(v)<=F_R(0)=chi_R. This is the same finite-source Fourier argument already personally reconstructed in B47. Thus

    A_R chi_R <= V_R <= W_R chi_R.              (P2)

Weighted Cauchy-Schwarz gives Q_E>=V_R^2/W_R. Since 0<=f_D<=F_R<=chi_R,

    Q_E-Q_D
      =sum_v w_R(v)[F_R(v)-f_D(v)][F_R(v)+f_D(v)]
      <=2chi_R L_D.

Consequently, for EVERY actual domain D,

    Q_D >= V_R^2/W_R-2chi_R L_D
         >=chi_R V_R[A_R/W_R-2L_D/V_R].         (P3)

All quantities converge absolutely; the same proof first works for finitely supported sources. Standard Gaussian Riemann sums along all real R give A_R/W_R ->2^(-3/2). Thus a sufficiently small fixed full-loss fraction leaves a fixed positive fraction of chi_R V_R in the actual domain's weighted squared potential. No convergence rate, power law or critical exponent is used.

A useful finite-bound constant is

    C_w=(1+sqrt(2pi))^3,   W_R<=C_w R^3.        (P4)

Indeed the one-dimensional monotone Gaussian sum is at most 1+sqrt(2pi)R.

## 3. Adapted star PAIR-LEADING mass, without claiming thermal response

For each retained v put z^(v)=w_R 1_(D-v), and F^(v)(x)=sum_y z^(v)_y G_D(x,y). Thus

    F^(v)(v)=f_D(v)-w_R(v),
    F^(v)(a)=f_D(a)-w_R(v)G_D(a,v).

Define the ordered, Gaussian-weighted pair-leading sum

    P_D=sum_(v in D) w_R(v)
             sum_(a~v,a in D) F^(v)(v)F^(v)(a).

It is not a thermal covariance or the BFS proposal budget. For every retained edge va, GKS yields G_D(a,x)>=G_D(a,v)G_D(v,x)>=t G_D(v,x), where t=tanh(beta)>0. Hence f_D(a)>=t f_D(v). Every nonisolated vertex has at least one such neighbor; at an isolated vertex f_D(v)=w_R(v). Therefore the same sum using full f_D values is at least t(Q_D-W_R).

On each ordered edge, replacing full f_D by the adapted F^(v) loses at most 2chi_R w_R(v). Multiplication by w_R(v) and summation over at most six neighbors loses at most 12chi_R A_R<=12V_R. Thus

    P_D >=t Q_D-tW_R-12V_R
         >=t chi_R V_R[A_R/W_R-2L_D/V_R]
              -tW_R-12V_R.                    (P5)

This is a rigorous actual-graph leading-term bound. It does not suppress the truncated four-point correction. The finite absorption memo explains why such a suppression cannot be automatic from local potential size.

## 4. Many high-potential sites remain in the ORIGINAL scale box

Set

    a=exp(-3/2), c=3/4,
    epsilon_0=a^2/(8 C_w), Lambda_R=J_floor(R).

For v in Lambda_R, w_R(v)>=a and F_R(v)>=a chi_R. Call v bad if f_D(v)<a chi_R/2, including vertices already deleted. By (P1), every bad v costs at least a^2 chi_R/2 in L_D. If L_D<=epsilon_0 V_R, then

    number of bad v in Lambda_R
      <=2L_D/(a^2 chi_R)
      <=2epsilon_0 W_R/a^2
      <=R^3/4.

Since |Lambda_R|=(2floor(R)+1)^3>=R^3, the finite set

    A_D={v in D intersect Lambda_R:
                     f_D(v)>=a chi_R/2}

has cardinality

    m=|A_D|>=cR^3.                             (P6)

This conclusion is pathwise for every actual D with small full loss. There is no assumed regular shape of D, no replacement of its correlation by pristine G_E, and no predetermined finite defect. The pristine function appears only in the exact nonnegative deficit (P1) and its original Gaussian profile.

## 5. Explicit isocapacity bound in the required RI normalization

Ordinary RI uses the rate-one-per-directed-nearest-neighbor continuous-time Green function g. The walk generator has Fourier symbol

    lambda(k)=2 sum_(j=1)^3(1-cos k_j)
             >=4|k|^2/pi^2,  k in [-pi,pi]^3.

Fourier inversion and a Gaussian integral give, for every x,y and s>0,

    p_s(x,y)<=pi^(3/2)/(64 s^(3/2)).

For a finite m-point set A, the Markov property also gives sum_(y in A)p_s(x,y)<=1. Integrating the minimum of these two bounds, with split time [m pi^(3/2)/64]^(2/3), gives

    sum_(y in A)g(x,y) <= C_g m^(2/3),
    C_g=3pi/16.                                (P7)

For uniform probability measure on A, its g-energy is at most C_g m^(-1/3). The standard finite Green-energy characterization of capacity, cap_g(A)=1/inf_(mu probability on A)sum_xy mu_x g(x,y)mu_y, therefore gives

    cap_g(A)>=m^(1/3)/C_g
             =16m^(1/3)/(3pi).                 (P8)

The capacity identity is the same original finite RI/Green interface already used in the earlier capacity checkpoint. The heat-kernel estimate above supplies a complete analytic proof of the quantitative constant needed here; it uses no numerical Green value or model exponent.

## 6. Paid conditional fresh-RI hit and R^2 occupied sites

Let I be an independent fresh ordinary RI increment of level u=theta/R, theta>0. Conditional on the entire past domain D, this increment has its original law. On {L_D<=epsilon_0 V_R}, the finite set A_D is determined by D and (P6)-(P8) imply

    P(I intersects A_D | D)
      >=1-exp[-theta c^(1/3)/C_g] >0.           (P9)

This already pays a fixed positive probability of hitting sites whose potential in the ACTUAL pre-increment domain is at least a chi_R/2.

There is also a quantitative mass statement. Put N=|I intersect A_D|, gamma=g(0), p=1-exp(-u/gamma). For distinct x,y, the exact two-point capacity is 2/[gamma+g(x,y)]. RI avoidance therefore gives

    Cov(1_(x in I),1_(y in I))
      =exp[-2u/(gamma+g(x,y))]-exp[-2u/gamma]
      <=2u g(x,y)/gamma^2.

Thus conditional on D,

    E N=mp,
    E N^2 <=mp+m^2 p^2+(2u C_g/gamma^2)m^(5/3).

For R>=max(1,theta/gamma), p>=u/(2gamma). Because m>=cR^3,

    E N>=theta c R^2/(2gamma),
    E N^2/(E N)^2
      <=B_theta
       :=1+8 C_g/(theta c^(1/3))+2gamma/(theta c).

Finite Paley-Zygmund now proves the actually PAID event

    P(N>=theta c R^2/(4gamma) | D)
       >=1/(4B_theta),                         (P10)

uniformly for all such R and all past domains satisfying the small-loss condition. This is the true correlated RI law; no iid occupation or conditional insertion bound is used.

On the event in (P10),

    sum_(v in I intersect A_D) w_R(v)f_D(v)^2
      >=theta c a^3 R^2 chi_R^2/(16gamma).      (P11)

Indeed each summand is at least a^3 chi_R^2/4. All constants are explicit and strictly positive at fixed theta. The statistic is evaluated on the actual domain D BEFORE the fresh increment, as stated; it is not silently substituted for the later sequential graph.

One may also translate this into the pre-increment adapted pair-leading statistic. If chi_R>=4/(at), every v in A_D has f_D(v)>=2/t, is nonisolated, and for any retained neighbor a_v,

    F^(v)(v)>=f_D(v)/2,
    F^(v)(a_v)>=t f_D(v)/2.

Thus its weighted pair-leading star sum is at least (t/4)w_R(v)f_D(v)^2. Combining with (P11) gives a positive-probability pre-increment pair-leading mass >=theta c a^3 t R^2 chi_R^2/(64gamma). Again this is not a covariance lower bound. The original critical divergence chi_R->infinity is a previously named sharpness/susceptibility input; if it is not invoked, the statement simply retains its explicit condition chi_R>=4/(at).

## 7. Application to an honest split of the original RI

For the user's original level alpha/R, split its defining Poisson process into independent increments I_1,I_2 each of level theta/R with theta=alpha/2. Let D=E-I_1. This is an actual first-stage domain, and I_2 is independent of it. All conditional conclusions above apply exactly.

If L_D>epsilon_0 V_R, the final full loss at I_1 union I_2 is already at least epsilon_0 V_R. The static retained-source final response d_final satisfies

    E d_final/V_R
      >=epsilon_0 P(L_D>epsilon_0 V_R)
          -2[1-exp(-alpha/(gamma R))].          (P12)

On the complementary small-loss event, the fresh increment has the quantitative high-potential sampling event (P10). In particular

    P(L_D<=epsilon_0 V_R AND
      |I_2 intersect A_D|>=theta c R^2/(4gamma))
       >=P(L_D<=epsilon_0 V_R)/(4B_theta).       (P13)

This is a paid dichotomy, not an equivalence obtained by renaming the desired thermal event. It gives an actual uniform conditional RI probability on the unresolved branch. It does not conclude that this branch has positive thermal response.

## 8. The exact remaining obstruction

The new positive event measures pre-increment potential and pair-leading mass on the genuine first-stage domain. During the second increment, the source and graph change as vertices are removed. The conditional-variance defect / truncated four-point remainder can cancel pair-leading terms, even at a vertex with large potential; the previously frozen finite examples demonstrate a local instance of that issue.

Accordingly, neither (P10) nor (P11) is identified with the B47/B48 proposal hitting event. The unpaid task is to control cumulative four-point remainders and graph changes for the actually removed second-stage trajectory geometry, with a permissible o(V_R) error. No general local response monotonicity, RI-level concavity, inverse-covariance M-matrix, guessed nu or eta, or unjustified derivative/limit interchange has been used.

The input that is new here is the unconditional actual-domain stability (P3), the original-box high-potential cardinality bound (P6), and the true fresh-RI occupied mass probability (P10). These retain the complete original Gaussian, all real scales, and actual random first-stage domains. They do not establish original macroscopic response positivity or the full non-Gaussian conformal scaling limit.

## 9. Proof provenance and recovery

The author formed and checked the displayed derivations directly in this new phase. Root's preceding messages emphasized cumulative/geometric control and the o(V_R) limitation of a single-site obstruction; they are research direction, not an independent vote. No new external primary retrieval is used here. Original finite GKS, the B47 personally reconstructed Gaussian spectral interface, the original RI avoidance/Poisson decomposition and finite Green-capacity identity are the named inputs; all new quantitative estimates are proved above. This is separate from the independent KS edge-matrix derivation being pursued by another collaborator.

The complete new text is retained in functions.store and a new GitHub blob while filesystem execution is offline. It will be fetched and personally read in full; that actual completion and identity are reported separately. No previous frozen proof, review, source, main, NAV or other unit is edited.
