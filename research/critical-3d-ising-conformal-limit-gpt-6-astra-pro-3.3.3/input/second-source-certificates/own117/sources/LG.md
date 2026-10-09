# Logarithmic target costs and tight original-query cost measures

Ising 3.3.3; LG-v1; author /root; 2026-10-09 UTC. Complete candidate for a separate nonauthor review. No review verdict is anticipated. All upstream frozen manuscripts retain their original bytes.

The existing critical full-space two-point lower bound replaces the coordinate-path growth in SO/RM by a logarithmic scale factor. The result applies to the original proper four-source Q, its original Gaussian source and original pre-target-separation NS observation. It pays the joint target/root moment with normalization lambda_R log(2+R), and hence the corresponding spatial, weighted-clock and high-core tails. A separate application improves the all-real, covariance-guarded GI ceiling without assuming H. Neither application removes the core discount or proves positive odd-spin response.

## 1. Original model, probability and observations

Use the actual zero-field critical free nearest-neighbour Ising state on Z^3 with bare coupling one, t=tanh(beta_c). The full source and its moments are
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad
V_R=EX_R^2,\quad \lambda_R=E(X_R\sigma_0),\quad c_R=EX_R^4/V_R^2\in[1,3].
\tag{LG1}
\]
All R below are real, R>=1. The original complete mark/current probability is exactly RM2:
\[
Q_R(a,b,x,y)=\frac{w_a w_b w_x w_y\,g(a\triangle b\triangle x\triangle y)}
 {c_RV_R^2},\qquad
(n_1,n_2)\mid(a,b,x,y)\sim P^{a\triangle b\triangle x\triangle y,0}.
\tag{LG2}
\]
The four physical marks and canceled roots are retained. The nominal NS starts with (a triangle b,0), reads both actual colors, and uses OQ's T before the target-separating answer. Other permitted overshoot answers remain. Core formulas concern an actual CP-consistent target-retaining rule initially equal to the full cubic graph.

Write M_R=sum_(K_a) w_R+sum_(K_b) w_R and U=|K_a|+|K_b|, counting coincident components twice. U may be infinite. Let D_k denote the actual first-color conditional KL and C_k the prequery core compensator. In particular the initial target quantity
\[
B_{xy}=h_t+\log(1/G_{xy}),\qquad
D_k/(1+C_k)\le2B_{xy},\qquad
C_k\le\kappa_{\max}\Delta_{\rm deg}U
\tag{LG3}
\]
is exactly the established FF/OQ quantity; h_t>0 and kappa_max=log(1+t) are their fixed constants. No covariance guard or CO certification is imposed on LG3.

For the root-tail application define delta_R=3-c_R, as in corrected RM-v2. PCC's collision deficit is delta_R/2. The existing RM tail uses the explicitly relaxed delta_R; no collision-mass identity is changed here.

## 2. Existing critical lower bound and a Gaussian mark identity

The established full-space critical bound supplies a fixed a_star in (0,1] such that
\[
G_{xy}\ge \frac{a_\star}{(1+|x-y|_\infty)^2}.
\tag{LG4}
\]
For distinct points this is the d=3 specialization of the Simon critical lower bound recorded in Duminil-Copin--Panis, arXiv:2404.05700v2, equation (1.7); reduce the constant to cover the diagonal. That source explicitly fixes the infinite free state and does not assume existence of eta. This is an old input, not a newly proved exponent or a finite/deleted-domain lower bound.

Set
\[
S_R=\frac{|a|_2^2+|b|_2^2+|x|_2^2+|y|_2^2}{R^2},
\qquad s_\eta=(1-2\eta)^{-1/2},\quad0\le\eta<1/2.
\]
Inside the original positive four-mark sum, multiplication by exp(eta S_R) changes each of the four coefficients exactly to w_(s_eta R). Thus the exact normalization identity is
\[
E_{Q_R}e^{\eta S_R}
=\frac{c_{s_\eta R}V_{s_\eta R}^2}{c_RV_R^2}
\le\frac{3s_\eta^{12}}{c_R}.
\tag{LG5}
\]
The inequality is the existing GW4 bound V_(sR)<=s^6 V_R. No independence of marks is used. Their conditional integer-current kernel is unchanged. This identity holds for the complete mark law before any observation or extra conditioning.

For completeness GW4 follows from the homogeneous covariance's positive torus spectral measure and the positive periodized Gaussian:
hat w_(sR)<=s^3 hat w_R pointwise for s>=1; integration of its square gives V_(sR)<=s^6 V_R. It applies after the actual infinite-state construction, not in a finite free box or random core. Its earlier proof and attribution are retained.

## 3. A logarithmic marked bound

Put
\[
u_R=\frac{|x|_2^2+|y|_2^2}{R^2},\quad
\ell_R=1+\log(1+R),\quad
A_R=h_t+\log(1/a_\star)+2\log(1+R),\quad
H_R=2A_R^2+64/e.
\tag{LG6}
\]
Since |x-y|_infty<=|x|_2+|y|_2<=R sqrt(2u_R),
\[
1+|x-y|_\infty\le(1+R)(1+\sqrt{2u_R}).
\]
Applying LG4 and log(1+v)<=v yields B_xy<=A_R+2 sqrt(2u_R). Consequently
\[
B_{xy}^2\le2A_R^2+16u_R
\le H_R e^{u_R/4},\qquad H_R\le C_J\ell_R^2.
\tag{LG7}
\]
The second inequality uses u exp(-u/4)<=4/e; the constant is independent of R and the targets.

Taking eta=1/4 in LG5, and using u_R<=S_R, gives
\[
E_{Q_R}B_{xy}^2\le\frac{192}{c_R}H_R\le C_J\ell_R^2.
\tag{LG8}
\]
In particular the same bound holds under the actual target marginal q_tar. It has not been replaced by pi. More generally, for every fixed p>0,
\[
E_{Q_R}G_{xy}^{-p}\le C_p(1+R)^{2p}.
\tag{LG9}
\]
Indeed LG4 bounds the integrand by a_star^(-p)(1+R)^(2p)(1+sqrt(2u_R))^(2p), and this last polynomial is bounded by a p-dependent constant times exp(u_R/4). The retained scale loss is essential; this is not a uniform inverse-correlation moment.

## 4. A paid joint target/root moment

The corrected RM12 already proves E_Q M_R^2<=60 lambda_R^2/c_R. With s=sqrt2, multiply the original target coefficients by exp(u_R/4), enlarge the a,b coefficients and the observer weights to w_(sR), and retain the true four-mark normalizers. The same positive comparison as RM15 gives
\[
\begin{aligned}
E_{Q_R}[B_{xy}^2M_R^2]
&\le H_R\,\frac{c_{sR}V_{sR}^2}{c_RV_R^2}
                 E_{Q_{sR}}M_{sR}^2\\
&\le\frac{60s^{18}}{c_R}H_R\lambda_R^2
\le C_J\lambda_R^2\ell_R^2.
\end{aligned}
\tag{LG10}
\]
The source kernel at every tuple of physical marks is identical on both sides. In the second line c_(sR) cancels, the squared variance ratio costs s^12, and the response square costs s^6. This is a domination of positive sums, not a resampling of the original experiment on the left.

Hence any event E of the original complete marked experiment, including its actual deterministic-history functions, satisfies
\[
E_{Q_R}[B_{xy}M_R\,1_E]
\le C_J\lambda_R\ell_R\sqrt{Q_R(E)}.
\tag{LG11}
\]
An event here may depend on a future completed current. The assertion is an inequality for the original expectation; it is not the KL of a newly conditioned observation.

By original rooted-origin containment, sum_(k<T)w_R(z_k)<=Delta_deg M_R. Thus the original discounted cost restricted by E obeys
\[
E_{Q_R}1_E\sum_{\substack{k<T\\{\rm internal\ nb}}}
 w_R(z_k)\frac{D_k}{1+C_k}
\le C_J\lambda_R\ell_R\sqrt{Q_R(E)}.
\tag{LG12}
\]
The full expectation is therefore finite and O(lambda_R ell_R) without H or deficit collapse. Alternatively its first-moment bound follows directly from OQ's target-conditional clock and LG8. No expected unweighted query count is needed.

## 5. Spatial, clock and high-core tails on the same record

For a spatial cutoff M>=0 and a fixed 0<eta<1/2, SO's original weighted occupation bound is
E_Q sum_(k<T)w_R(z_k)1_(|z_k|_2>MR)<=C_eta lambda_R exp(-eta M^2).
Apply Cauchy--Schwarz on the finite time-labelled occupation measure. Its B_xy^2 integral is at most 2 Delta_deg lambda_R E_(q_tar)B_xy^2, because OQ's conditional clock bound is 2 Delta_deg lambda_R at every actual target pair. LG8 and LG3 give
\[
E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\|z_k|_2>MR}}
 w_R(z_k)\frac{D_k}{1+C_k}
\le C_{J,\eta}\lambda_R\ell_R e^{-\eta M^2/2}.
\tag{LG13}
\]
This use of a time-labelled finite measure does not square a random clock first moment. It does not assert a probability bound for ever visiting a far point.

Let A_k=sum_(j<k)w_R(z_j) be the original prequery Gaussian clock. If A_k>=L lambda_R, then Delta_deg M_R>=L lambda_R. RM13 bounds the probability of that complete-root event by 60 Delta_deg^2/(c_R L^2). Applying LG12 proves, for L>0,
\[
E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\A_k\ge L\lambda_R}}
 w_R(z_k)\frac{D_k}{1+C_k}
\le C_J\lambda_R\ell_R/L.
\tag{LG14}
\]

For the high-core part, use LG3 and the already reviewed RM23, with its stated CT/GW/PCC inputs and delta convention. For R>=R_0 and L>=16,
\[
\frac1{\lambda_R\ell_R}
E_{Q_R}\sum_{\substack{k<T,\ {\rm internal\ nb}\\
 C_k\ge\kappa_{\max}\Delta_{\rm deg}\lambda_R L}}
 w_R(z_k)\frac{D_k}{1+C_k}
\le C_J\sqrt{\frac{\delta_R+C_*L^{-1/2}}{c_R}}.
\tag{LG15}
\]
The entire past is bounded through U, so a far excursion followed by a near return remains included. The constants do not depend on a newly selected scale family. For a fixed positive deficit, the displayed flat remainder remains; no full-U moment follows.

A precise joint formulation is available. Define a finite positive measure on R^3 x [0,infinity)^2 by
\[
\int f\,d\Xi_R=
\frac1{\lambda_R\ell_R}E_{Q_R}
\sum_{\substack{k<T\\{\rm internal\ nb}}}
 \frac{w_R(z_k)D_k}{1+C_k}\,
 f\!\left(\frac{z_k}{R},
 \frac{C_k}{\kappa_{\max}\Delta_{\rm deg}\lambda_R},
 \frac{A_k}{\lambda_R}\right).
\tag{LG16}
\]
Its total mass is uniformly bounded. The mass outside
{|z|_2<=M, core<=L, clock<=B} is at most
\[
C_{J,\eta}e^{-\eta M^2/2}
+C_J\sqrt{(\delta_R+C_*L^{-1/2})/c_R}
+C_J/B,\qquad L\ge16,\ B>0,\ R\ge R_0.
\tag{LG17}
\]
This is just the union bound for the three nonnegative restrictions, not a joint-law independence claim.

On any actual R-to-infinity family with delta_R-to-zero, these finite measures are asymptotically tight by first choosing M,L,B and then taking the given family limit. If that family is the original prescribed SQ branch, its exact list and constants are kept. The measures are not probabilities, their limiting mass may vanish, and their tightness is not a field scaling-limit or positive-response theorem.

## 6. Separate application to the existing guarded GI observation

This section keeps GI's own observation and measures. Let Gamma=c_R(Q_R)_marks be its proper initial four-mark finite measure, Gamma_E its old full-T successful submeasure, and m_A=Gamma_E(A) for an initial four-mark event A. GI's observation sigma<=T must satisfy its actual retained covariance guard G_(H_sigma)(x,y)>=rho G_xy with fixed 0<rho<1. In particular its prospective-guard convention keeps every actually read crossing answer. These assumptions are not inserted into Sections 1--5, nor removed here.

GI17, already proved and reviewed, states
\[
\mathcal C_A^\sigma\le
m_A\log(1/\rho)
+2\int_A\log(1/G_{xy})\,d\Gamma_E+\Gamma(A)/e.
\]
The elementary distance bound used in LG7, now without h_t, gives
log(1/G_xy)<=log(1/a_star)+2log(1+R)+2sqrt(2u_R).
Gamma_E<=Gamma and LG5 uniformly bound the integral of sqrt(u_R) against Gamma. Since Gamma(1)<=3, this proves the all-real ceiling
\[
\boxed{\quad
\mathcal C_A^\sigma
\le4m_A\log(1+R)+m_A\log(1/\rho)+C_J .
\quad}
\tag{LG18}
\]
The constant is uniform over the permitted A, sigma and real R>=1. No H envelope or eta-existence assumption is used. The coefficient still uses GI's old successful mass, not a newly defined crossing probability.

Likewise GI26 and LG9 with exponent 2(p-1) prove
\[
E_P Z_\sigma^p
\le C_p\,\rho^{\,1-p}(1+R)^{4(p-1)},\qquad p>1.
\tag{LG19}
\]
Here Z is GI's actual stopped finite-measure density, with initial density xi and mean c_R, not a mean-one likelihood at fixed marks. Its fixed-mark likelihood is Z/xi. The displayed moment includes the actual retained crossing overshoot and explicitly grows with scale.

GI had already established fixed-R finiteness, its all-real O(R) bound, and a sharper covariance-scale O(log(2+R^3/lambda_R)) ceiling on its exact H family. LG18--19 only add the unconditional coarse logarithmic/radius-power consequences of the old critical polynomial lower bound. They do not newly prove the entropy chain, reverse GKS, normal-completion domination, or guarded late-density bound. On an H family the old sharper result remains available. The unguarded whole-T KL is not bounded by LG18, and no sublogarithmic-in-defect contradiction is asserted.

## 7. Passage, provenance and unfilled inputs

The original critical spin/current law, all proper NS observations and FF prefix inequalities are inherited in their exact established scopes. SO and RM have already supplied their finite-graph proofs, fixed-source positive-path witness passage, fixed-R Gaussian-source completion and nonnegative time sums. This manuscript starts from those actual infinite-state laws. The critical lower bound LG4 and spectral comparison are used only there. They are never imposed uniformly on a finite free box or random deleted graph.

LG5 is an exact summable four-mark identity at each fixed R; LG10 compares two actual summable mixtures with unchanged tuple-conditional kernels. All integrations are positive or bounded by the displayed integrable majorants. In particular no passage of unbounded finite-volume entropy, random complete components or discontinuous stopping flags through local weak convergence is required. The GI application uses its already proper stopped law and finite entropy identity, not a new approximation of that law.

The adopted theorem in arXiv:2404.05700v2 is the already established Simon/Simon--Lieb lower bound (1.7) in d=3, with the free-state setup read directly. Theorem 1.5's statement about eta, conditional on its existence, is not used as a new pointwise power law. GW4's exact powers, OQ's target-conditional clock, FF's secant/core factor, SO's spatial occupation, RM-v2's second root moment and size tail, and GI's guarded entropy remain credited old inputs. Reading a joint GI/TP review does not mean the separate TP main was newly read or adopted.

The author independently chose the critical-lower-bound route while inspecting the still-growing target factor. No subagent supplied this new proof. A source-navigation message accidentally paired the label GI with the exact title of CP; transport identified the mismatch before adoption. GI is the preserved peer331 P32 guarded-information manuscript, while CP is the separate own-unit core-compensator manuscript. Their source identities and measures are not conflated. The reviewer froze an independent old-source preparation before receiving this candidate.

Root's current fresh source reading for this followup is GI303 plus its complete shared review132 LF and GW76--205 plus GW-review43--85, 608 LF. Retained complete SO314, RM-v2 main/review393, FF375, OQ357 and WS314 LF total1753; these are root's own completed readings, not inherited agent counts. The first aggregate GI/review display was truncated; the missing GI tail and full review were explicitly read in separate bounded displays. The adopted primary ranges are recorded separately; this is not a whole-paper proof audit.

No mathematical program, simulation, enumeration, symbolic computation or received helper is used. Only author-written metadata identity/copy/freezing operations are run. The new normalization remains lambda_R ell_R, the information measure retains w_R/(1+C_k), and the core cutoff still scales with lambda_R. High source-amplitude weights on dynamic HSA/BAC auxiliary laws, a lawful positive odd-spin response, fixed pure-power unique field convergence and full conformal covariance remain unproved.
