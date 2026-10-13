# Linear critical Gaussian susceptibility and a variance-scale fresh-RI pair-leading event

Status: author-side exploration addendum to blob 4d6940956d47ea2f268d013ed212f0f681ff8cd0; not an independent review or an adopted batch. The preceding 200-LF object is unchanged. This addendum proves a scale bound and uses the preceding exact-domain sampling estimate. It does not turn pair-leading terms into thermal covariance or a stopped BFS certificate.

## A1. Fixed model and notation

The model is the original nearest-neighbor ferromagnetic Ising model on Z^3 at beta=beta_c, with t=tanh(beta_c)>0. Correlations G are the original zero-field infinite-volume correlations. Write w_R(x)=exp(-|x|^2/(2R^2)), chi_R=sum_x w_R(x)G(0,x), and V_R=sum_xy w_R(x)w_R(y)G(x,y). R is real, not an integer subsequence.

Let a=exp(-3/2), c=3/4, C_w=(1+sqrt(2*pi))^3, gamma=g(0), C_g=3*pi/16, and epsilon_0=a^2/(8*C_w). The capacity convention is g=(-Delta)^(-1) for rate-one-per-directed-nearest-neighbor continuous-time random walk.

## A2. Bounded primary interface actually received

H. Duminil-Copin and V. Tassion, A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model, arXiv:1502.03050v3, manuscript date January 23, 2018; https://arxiv.org/pdf/1502.03050.

The operative named input is their modified Simon inequality, Lemma 2.7. For finite S containing 0 and z outside S, it bounds G^+(0,z) above by sum_{x in S,y outside S} tanh(beta J_xy) G_S(0,x) G^+(y,z). Their section 2.2 also states phi_beta_c(S)>=1 for every finite S containing 0. We only need nearest-neighbor couplings and boxes.

Actual writer retrieval completed 2026-10-13 04:06:38 UTC. Displayed ranges: full title/setup 0-89 in turn346view0; 518-707 in turn346view2 (with a displayed gap 540-547); 1395-1554 in turn346view1; additionally find-result text in turn344view2 displayed the complete contiguous operative range 1446-1608, including Lemma 2.7, its proof, and its iteration. Other disjoint find snippets were also displayed; they are not claimed as a whole-paper read. The theorem is a named interface; we do not claim to reconstruct the entire backbone representation or sharpness proof.

The following argument reconstructs the needed finite-size consequence from this interface and critical non-summability already present in the original route. Original critical zero-field correlations agree with the plus-state correlations by the established critical zero-magnetization/uniqueness interface; alternatively, the quoted critical phi statement immediately supplies the same finite-volume conclusion without that identification.

## A3. Explicit finite-box criterion and shell mass

For J_n={x: |x|_infinity<=n}, n>=1, put

phi_n=t sum_{x in J_n,y outside J_n,x~y} G_{J_n}(0,x).

Suppose phi_n=q<1. Let M(r)=sup_{|z|_infinity>=r} G^+(0,z), with M(r)<=1. Translation invariance and modified Simon give, whenever r>n+1,

M(r)<=q M(r-(n+1)).

Indeed every exit point y has |y|_infinity<=n+1, so |z-y|_infinity>=r-(n+1). Iterating until this radius is at most n+1 yields exponential decay in |z|_infinity, with a fixed finite prefactor. Since each shell has polynomial size, sum_z G^+(0,z)<infinity. This contradicts the critical non-summability interface. Hence phi_n>=1. No multiplication or subtraction involving an infinite susceptibility is used.

Every interior endpoint x of an edge leaving J_n belongs to the shell J_n\J_{n-1}, and at most six exiting edges share x. GKS gives G_{J_n}(0,x)<=G(0,x). Consequently

sum_{x in J_n\J_{n-1}} G(0,x)>=1/(6t).             (A3)

The constant six is deliberately coarse; no exact boundary-degree optimization is needed.

## A4. All-real Gaussian lower bound

For real R>=2 and all x in J_floor(R), one has |x|^2<=3R^2 and hence w_R(x)>=a. Sum the disjoint shells in (A3) for n=1,...,floor(R):

chi_R>=a floor(R)/(6t)>=b_beta R,
where b_beta=a/(12t)>0.                           (A4)

This is a lower bound, not an asserted critical power law, exponent, or amplitude asymptotic. It retains every term of the original Gaussian; restriction to a box is used only to lower-bound that sum.

The earlier exact Gaussian profile and spectral-positivity argument give V_R<=C_w R^3 chi_R. Combining with (A4),

R^2 chi_R^2 >= (b_beta/C_w) V_R.                  (A5)

Thus the scale in the fresh-RI event from the preceding object is already at least the original variance scale.

## A5. Actual-domain fresh sampling event

Fix any actual surviving induced domain D, including a domain measurable with respect to all trajectories in an earlier RI increment. Set

f_D(v)=1_D(v) sum_{x in D} w_R(x)G_D(v,x),
L_D=V_R-sum_v w_R(v)f_D(v).

Assume L_D<=epsilon_0 V_R. The preceding 200-LF proof gives the set

A_D={v in D intersect J_floor(R): f_D(v)>=a chi_R/2},
m=|A_D|>=cR^3.

Let I be an ordinary RI increment of level theta/R independent of the entire sigma-field determining D, where theta>0 is fixed. Put

B_theta=1+8*C_g/(theta*c^(1/3))+2*gamma/(theta*c).

For R>=max(2,theta/gamma), the preceding exact two-point RI covariance and Paley-Zygmund proof give

P( |I intersect A_D| >= theta*c*R^2/(4*gamma) | D )
   >=1/(4*B_theta).                              (A6)

On this event,

sum_{v in I intersect A_D} w_R(v) f_D(v)^2
 >= theta*c*a^3 R^2 chi_R^2/(16*gamma)
 >= [theta*c*a^4/(192*gamma*t*C_w)] V_R.           (A7)

All constants are independent of D and R. This is a paid conditional event, provided the increment is fresh and independent; it is not a conditional occupied hazard for an adaptive query in that same increment.

## A6. Adapted-source neighbor pair-leading version

For each v in A_D, let z^(v)=w_R 1_{D\{v}}, and write F^(v)(x)=sum_y G_D(x,y)z^(v)_y. If chi_R>=4/(a*t), then f_D(v)>=2/t. Such a vertex cannot be isolated, since at an isolated vertex f_D(v)=w_R(v)<=1. Choose a retained neighbor a_v by a fixed deterministic order.

GKS for the two pairs {a_v,v} and {v,x}, together with G_D(a_v,v)>=t, gives f_D(a_v)>=t f_D(v). Removing the coefficient at v gives

F^(v)(v)=f_D(v)-w_R(v)>=f_D(v)/2,
F^(v)(a_v)=f_D(a_v)-w_R(v)G_D(a_v,v)
          >=t f_D(v)-1>=t f_D(v)/2.

By (A4), the sufficient condition chi_R>=4/(a*t) holds for every real R>=48/a^2. Define

P_fresh(D,I)=sum_{v in I intersect A_D}
             w_R(v) F^(v)(v) F^(v)(a_v),
k_theta=theta*c*a^4/(768*gamma*C_w)>0.

For every real R>=R_0=max(2,theta/gamma,48/a^2), on the same event as (A6),

P_fresh(D,I)>=k_theta V_R.                        (A8)

Therefore P(P_fresh(D,I)>=k_theta V_R | D)>=1/(4*B_theta) on the low-loss event. This is a genuine original-variance-scale leading-pair event for the actual pre-increment graph D, using its actual one-vertex adapted source.

## A7. Original RI split and exact remaining gap

Take theta=alpha/2, split the original level-alpha/R RI into independent I_1 and I_2, and let D=Z^3\I_1. If P(L_D>epsilon_0 V_R) is bounded below, full-loss monotonicity plus the existing O(1/R) endpoint source fee already gives a positive mean retained-response lower bound. On the complementary event, (A6)-(A8) pay a fixed conditional probability of a V_R-scale pair-leading mass in I_2.

This disjunction leaves two specific barriers, neither removed here:

1. A positive product F^(v)(v)F^(v)(a_v) does not by itself lower-bound Cov_D(U_v^2,sigma_v sigma_{a_v}); the connected four-point correction may cancel it. The independently reviewed finite obstruction remains relevant.
2. All quantities in (A8) are evaluated in D before I_2 is deleted. During actual sequential deletion of I_2, the domain and adapted source change. This manuscript proves no monotonicity of the thermal response under those changes.

In particular (A8) is not q_cert>0, not a positive stopped-BFS thermal event, and not a proof of the original non-Gaussian conformal-field goal. The substantive new conclusion is that the independent increment already samples enough actual-domain leading mass at the required V_R scale without any guessed exponent.

## A8. Formation scope

Writer: /root/critical_profile_quantitative. Root supplied the continuing macro-budget task and earlier checks of the preceding actual-domain/capacity formation. The linear susceptibility deduction and the explicit scale conversion here were formed by the writer, with the bounded primary interface above. No independent review vote is claimed. No frozen B45-B49 object, FK manuscript, shared file, repository branch, or remote ref is modified by this addendum.
