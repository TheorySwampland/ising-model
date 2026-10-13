# Potential decay and a response-preserving allocation cutoff

Ising 3.3.4. **PDC-v1; complete author-checked candidate, zero independent nonauthor reviews.** Lacia, 2026-10-13. Mathematical source pin: `18226a989f5150322710ad2910ac176ce8408197`. The original fixed-model non-Gaussian conformal full-limit problem remains OPEN.

The new calculation combines the prior QH spatial-potential estimate with the prior SPL inverse-correlation estimate. Retaining the two spatial potential factors improves the SAD source-pair tail from stretched exponential to exponential at the same deterministic pair scale. The main application is not just a small discarded fee: an allocation cutoff preserves the actual scalar and explicit bounded-observer responses with a prescribed error, while its genuine retained square cost is bounded. No positive response is manufactured.

SAD is an author candidate published for preservation, not an independently adopted theorem. All SAD-style intermediate steps required here are rederived below from the stated P60/RADM, QH, FPM/SPL and BSC contracts. This is not a review of SAD, FSD, LDC or their ancestors. Existing projection, clock, source averaging and observer mechanisms keep their prior attribution.

## 1. Original law and the operative contract

Use the prescribed infinite-volume free, zero-field, critical nearest-neighbor Ising state on the cubic lattice. Write g(A)=<prod_{z in A} sigma_z> and M_w=sum_z w_R(z)sigma_z. At each real R>=1, with the full Gaussian and the original covariance G, put
\[
\begin{gathered}
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 F_a=\sum_z w_R(z)G(a,z),\quad \lambda_R=F_0,\quad V_R=\sum_a w_R(a)F_a,\\
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R,\quad
 P_R^0(d\omega)=\pi_R(a,b)P^{a\triangle b,\varnothing}(dN_1,dN_2),\\
 P_R(d\omega,dx,dy)=P_R^0(d\omega)\pi_R(x,y),\quad
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G(a,b)G(x,y)}\ge1,
 \qquad E_P\xi_R\le3 .
\end{gathered}\tag{PDC1}
\]
Here omega includes the generating marks, both complete integer currents and the original nominal ordinary record. The two pair priors are independent; coordinates inside a pair are not. All physical repetitions, positive even counts and true later second-current sources are retained. Symmetric difference affects only source boundaries.

The nominal ordinary policy is fixed, target-blind, and the same across radii. Its physical edge-query count is tau. The proper observation nu<=tau and original masks may depend on (x,y), but only restrict that same run. Any exogenous policy randomness is target-independent and included in omega. No newly target-dependent edge ordering is allowed by this theorem.

Keep the actual supported heavy answered loss h_k=h_k^+, the actual allocation a_k=m_k omega_k/varpi_k, physical test fraction t_k in [0,1], and any original completed precolor mask F_k in [0,1]. Define
\[
 j_F=\sum_{k<\nu}h_ka_kt_kF_k,\qquad
 d\mathfrak C_F(\omega,x,y,k)=h_ka_kt_kF_k\,dP_R,\qquad
 m_F=E_Pj_F\le3 .                                           \tag{PDC2}
\]
The auxiliary current defining t_k is never the physical second current. Both genuine answer/count mixtures, the original source normalizers and exterior source square occur exactly as in P60. The old predictable b occurs once in F. Unsupported or zero-denominator terms are zero before division. Precolor measurability excludes later physical colors, augmentation coins, first signs and Gaussian noises. In particular, the exact bounded P60.28 remainder is permitted. Each original physical cap stays finite and unchanged; constants below are independent of its value.

The operative P60/AGO/RADM/APT inputs are
\[
 \sum_kh_k\le\xi_R,\qquad h_ka_k\le\xi_R,\qquad
 E_P\sum_kh_ka_kt_k\psi_k\le E_P\sum_kh_k\psi_k .           \tag{PDC3}
\]
The last relation holds only for nonnegative permitted coarse scores, including initial marks, a_k and deterministic query-index indicators. A future F must first be discarded. At each supported history, integrate the unread first current in its actual source law, retain the genuine second-answer/magnitude probability kernel, then restore the original heavy answer and completed trajectory. Nonnegative truncation and finite horizons precede passage to unbounded scores and sums. The full future tau, j_F, and physical output are not held fixed in this operation. No pointwise a_k t_k<=1, j_F<=xi_R, or equality between L_0 and a clipped loss bound is asserted.

Retain the same deterministic scales as SAD,
\[
 D_R=1+\lambda_R^{3/2}/R^2,\qquad
 \Theta_R=\lambda_RD_R^2,\qquad
 \Upsilon_R=\lambda_RD_R^3,\qquad
 \ell_R=1+\log\Upsilon_R\ge1 .                             \tag{PDC4}
\]
D_R is not a clearing random variable. These are paid upper-bound scales, not claimed critical asymptotics. Model constants may change between lines, never depending on R, admitted cap or bounded mask. Constants indexed by a moment order may depend on that fixed order.

## 2. Keep the spatial decay in both potential factors

The credited QH6 and QH20, in their ordinary unweighted law and printed R>=R_0 domain, state
\[
 F_a\le\frac{C\lambda_RR}{R+|a|_\infty},\qquad
 P_R^0(\tau>t)\le\min\{1,C\sqrt{\lambda_R/t}\},\quad t>0 . \tag{PDC5}
\]
They do not assert finite mean lifetime. Both can be extended over the fixed compact interval 1<=R<=R_0 for this same policy. For the potential, nonnegative monotonicity gives F_R(a)<=F_{R_0}(a). Apply QH at R_0; since R<=R_0 and lambda_R R>=1, enlarge the fixed constant by lambda_{R_0}R_0. For the lifetime, w_R<=w_{R_0} and V_R>=1 give pi_R<=V_{R_0}pi_{R_0}. The conditional current law and policy are unchanged. Only the generating-pair marginal is compared, after summing out the independent target pair. Again lambda_R>=1 absorbs the fixed compact constant. Thus PDC5 is valid for all real R>=1 with enlarged model constants. This does not compare arbitrary target-dependent observables between radii.

Prior SPL7/11/13 gives, with n=|a-b|_1,
\[
\begin{gathered}
 1\le\lambda_R\le CR^2,\qquad W_R\asymp R^3,\qquad V_R\ge cR^3\lambda_R,\\
 G(a,b)^{-1}\le C\left[\lambda_R(1+n/R)^3
              +n\sqrt{\lambda_R}(1+n/R)^{3/2}\right].
\end{gathered}\tag{PDC6}
\]
The covariance and denominators are original, not those of a random deleted graph. This contract includes the diagonal and comes from the original lower two-point input explicitly analyzed in SPL, not from an assumed anomalous exponent.

Set u=|a|_2/R, v=|b|_2/R and U=u+v. The norm comparison in PDC5 gives
\(F_aF_b\le C\lambda_R^2/[(1+u)(1+v)]\).
For the original deterministic pair comparison and averaged likelihood,
\[
 d_{ab}=\frac{F_aF_b}{V_RG(a,b)},\qquad
 r_{ab}=E_{\pi_R(x,y)}\xi_R
       =\frac{\langle\sigma_a\sigma_bM_w^2\rangle}{V_RG(a,b)},
 \qquad \mu_R(a)=w_R(a)F_a/V_R,                            \tag{PDC7}
\]
use (1+u)(1+v)>=1+U and n/R<=sqrt(3)U. Multiplying PDC6 by the two decaying potentials gives
\[
\begin{split}
 d_{ab}
 &\le C\left[\frac{\lambda_R^2}{R^3}(1+U)^2
       +\frac{\lambda_R^{3/2}}{R^2}(1+U)^{3/2}\right]\\
 &\le CD_R(1+U)^2,
 \qquad r_{ab}\le CD_R(1+U)^2 .
\end{split}\tag{PDC8}
\]
The last r bound uses the prior Wick comparison r<=1+2d and D_R>=1. The ratio of the two deterministic coefficients is sqrt(lambda_R)/R, bounded by PDC6. One factor (1+U) has been retained in the denominator rather than lost by replacing both F's with lambda. The resulting quadratic growth is the addition relative to SAD10's cubic bound.

FPM/SPL owns the exact relations
\[
 \pi_Rd=\mu_R\otimes\mu_R,\quad
 \max(1,d)\le r\le1+2d,\quad
 \pi_Rr\le\pi_R+2\mu_R\otimes\mu_R,\quad
 E_P[\xi_RZ]=E_{P_R^0}[r_{ab}Z]                             \tag{PDC9}
\]
for nonnegative target-blind Z. These retain the remaining G(a,b) denominator. Both pi and mu tensor mu have individual marginals mu, with mu(a)<=CR^-3 w_R(a). For sufficiently small fixed b>0, Gaussian summation gives E_mu exp(4b|a|_2^2/R^2)<=C. Since U^2<=2(u^2+v^2) and exp(2b(u^2+v^2))<=(exp(4bu^2)+exp(4bv^2))/2, it follows that
\(E_{\pi_R}[r e^{bU^2}]\le C\).
No pair-coordinate independence was used. Combine this with PDC8, reducing a fixed exponent if necessary, to obtain the genuine exponential pair estimate
\[
 \boxed{E_{\pi_R}[r_{ab}e^{c r_{ab}/D_R}]\le C,\qquad
 T_r(s):=E_{\pi_R}[r_{ab}1_{\{r_{ab}>s\}}]
          \le Ce^{-cs/D_R}\quad(s\ge0).}                   \tag{PDC10}
\]
This is about r, not xi; its measure pi r has total mass at most three, not one. It does not give a uniform unscaled pair norm as D_R grows.

## 3. A smaller actual allocation truncation cost

Let Z be target-blind with 0<=Z<=1, p_Z=E_{P^0}Z. If 0<d_0:=D_Rp_Z<=1, split r at s=(D_R/c)log(K/d_0), where fixed K is large enough that s>=1. Equations PDC9-10 give
\[
 E_P[\xi_RZ]\le sp_Z+T_r(s)
 \le C d_0\log(e^2/d_0).                                  \tag{PDC11}
\]
The logarithmic function on the right is increasing on (0,1]. At p_Z=0 the integral is zero; for d_0>1 use mass three. In this proof Z may depend on the full original currents and ordinary future, but not the extra target pair.

For any fixed A>0, use only the allowed score 1_{a_k>A} in PDC3, after dropping F. On the restored same sample the remaining loss is simultaneously at most xi and at most xi tau/A. Thus
\[
 \mathfrak C_F(a_k>A)\le E_P[\xi_R\min(1,\tau/A)].          \tag{PDC12}
\]
This projection-and-telescope interface is already present in SAD16 and in cap-dependent form in CWE; it is not claimed new. PDC5 gives
\(E\min(1,\tau/A)=A^{-1}\int_0^A P(\tau>t)dt
 \le\min(1,2C\sqrt{\lambda_R/A})\).
For A=v Theta_R, D_R times this mean is at most 2C/sqrt(v). Apply PDC11 above a fixed v threshold and use mass three on the remaining compact interval. The result is
\[
 \boxed{\mathfrak C_F(a_k>v\Theta_R)
       \le\min\{m_F,Cv^{-1/2}\log(ev)\},\quad v\ge1 .}    \tag{PDC13}
\]
All real radii and arbitrary original completed precolor masks are covered, with no H family and no cap factor. This improves SAD's logarithmic exponent 3/2 to 1 at the same allocation scale. It is not a strong half-power allocation moment, nor a natural-scale whole-future theorem.

For any original bounded completed precolor weight 0<=G_k<=1, define
\[
 \kappa_G(A)=E_P\sum_kh_ka_k^2t_kG_k1_{\{a_k\le A\}}.
\]
This is the actual allocation squared, with the unchanged source-normalized a. By a1_{a<=A}<=min(a,A), layer cake in the actual measure C_G and PDC13, for A>=Theta_R,
\[
 \kappa_G(A)\le C\sqrt{\Theta_RA}\log(e+A/\Theta_R).       \tag{PDC14}
\]
Indeed the integral below Theta costs at most 3Theta; the remainder costs at most C sqrt(Theta) log(e+A/Theta) times the integral of u^-1/2. For 0<epsilon<=1 choose a fixed sufficiently large M and set
\[
 A_\epsilon=M\Theta_R\epsilon^{-2}\log^2(e/\epsilon).
\]
Then
\[
 \boxed{\mathfrak C_F(a>A_\epsilon)\le\epsilon,\qquad
 \kappa_G(A_\epsilon)\le
 C\Theta_R\epsilon^{-1}\log^2(e/\epsilon).}                \tag{PDC15}
\]
The choice works because M^-1/2(1+log M) tends to zero. This is the same actual removed first-power fee and retained square cost, not a proxy. G=1 is allowed; G=F^2 is precisely the quadratic weight of F1_{a<=A}. A preassigned unbounded f is not upper-bounded merely because F^2<=f. A_epsilon is an analytical cutoff, not a replacement physical cap. The whole uncut square remains unpaid.

## 4. Recover the complete target-forgotten norm used for response control

To avoid relying on an unreviewed predecessor, the necessary marginal-density calculation is repeated. Put bar j_F(omega)=E_target j_F. This has mass m_F and preserves exactly E[j_F Q]=E[bar j_F Q] for any nonnegative or integrable target-blind Q, including after a target-blind appended physical kernel. It does not preserve the joint law keeping (x,y), a target-informed posterior, or the raw four-mark norm of j_F.

For U_n=sum_{k<nu wedge n}h_k a_k t_k F_k and bar U_{s,n}=1_{r<=s}E_target U_n, weighted Cauchy over the target pair and then over queries gives
\[
 (E_{\rm target}U_n)^2\le r E_{\rm target}(U_n^2/\xi),
 \qquad U_n^2/\xi\le\sum_{k<\nu\wedge n}h_ka_k^2t_kF_k^2 .
\]
Drop F^2 and apply PDC3 with the allowed score 1_{r<=s}1_{k<n}r a_k. Only after projection, use h_k a_k<=xi and at most min(tau,n) terms; only then average targets. This yields
\[
 E\bar U_{s,n}^2\le E[1_{\{r\le s\}}r^2\min(\tau,n)]
                    \le s^2E\min(\tau,n).                 \tag{PDC16}
\]
The same projection with the initial indicator and deterministic index k>=n gives late mass at most sP(tau>n). With only the initial event r>s, it gives E[bar j_F1_{r>s}]<=T_r(s). No completed event is made coarse-measurable.

Using (u+v)1_{u+v>B}<=2v+2u^2/B, the three preceding estimates and n=ceil(B/s) for B>=s give
\[
 E[\bar j_F1_{\{\bar j_F>B\}}]
 \le\min\{m_F,\inf_{s\ge1}[2T_r(s)+Cs^{3/2}\sqrt{\lambda_R/B}]\}.
                                                                  \tag{PDC17}
\]
Here E min(tau,n)<=2C sqrt(lambda_R n) follows from PDC5. For B<s use mass three; the displayed square-root term is bounded below by a fixed constant, so the same inequality remains valid. Set B=v Upsilon_R and s=M_1D_R log(ev), with M_1 fixed large enough. PDC10 makes the first term at most Cv^-2 and gives
\[
 E[\bar j_F1_{\{\bar j_F>v\Upsilon_R\}}]
 \le\min\{m_F,Cv^{-1/2}\log^{3/2}(ev)\},\qquad
 E\bar j_F^q\le C_q\Upsilon_R^{q-1}\quad(1<q<3/2).          \tag{PDC18}
\]
For the moment use (q-1) integral B^{q-2} E[bar j1_{bar j>B}]dB, with mass three below Upsilon. The power integral above Upsilon converges precisely in the asserted strict range. The tail improves SAD's logarithmic exponent 9/4 to 3/2; the strict moment order and deterministic density scale are unchanged. No strong endpoint is claimed.

In the original target-blind physical extension, let X=W_E/lambda_R, rho=V_R^-1 sum_C W_C^2, p=tanh^2(beta_c)>0 and Y=sqrt(pX)+rho. E is the ordinary completed pool including queried-zero endpoints, and C ranges over actual complete augmented components. Prior SPL19 gives E exp(Y/4)<=K_0. It already includes the correct source bias of the colored field. The field, pool and currents need not be independent.

Apply Holder with q=4/3 to bar j and exponent Y/16. PDC18 and the exact target-forgotten marginal give E[j_F exp(Y/16)]<=C Upsilon_R^{1/4}. Interpolation with exponent 1/ell_R in the actual finite measure j_F P K, of mass <=3, gives a fixed C_0>=e with
\[
 \boxed{E[j_Fe^{Y/(16\ell_R)}]\le C_0,\qquad
 E[j_FX^u\rho^v]\le C_{u,v}\ell_R^{2u+v}\quad(u,v\ge0).} \tag{PDC19}
\]
At zero mass the measure vanishes; otherwise Holder gives
m_F^{1-1/ell}(C Upsilon^{1/4})^{1/ell}<=C' e^{1/4}.
The mixed moment follows from X^u rho^v<=p^-u Y^{2u+v} and the scalar exponential bound. The density here is the original unaveraged j_F multiplying target-blind statistics. This is a repeated SAD28-style consequence, not a new claim of first all-real logarithmic moments. The prior AFC+SPL+BSC route already implies their coarse log R form.

## 5. Convert discarded fee mass into discarded response

The following elementary finite-measure estimate supplies the additional response control. Let mu be a finite measure with integral exp(Y/L)dmu<=C_0, Y>=0 and L>0, and let 0<=nu<=mu with nu(1)<=epsilon<=1. For each fixed s>0,
\[
 \int Y^s\,d\nu\le C_s\epsilon L^s[\log(K/\epsilon)]^s,
 \qquad K\ge\max(e,C_0)\text{ fixed}.                     \tag{PDC20}
\]
At epsilon=0 it is immediate. Otherwise nu(Y>t)<=min(epsilon,C_0e^{-t/L}). Split the nonnegative layer cake at T=L log(K/epsilon). Below T pay epsilon T^s. Above T put t=T+Lv. The integral is at most epsilon sL^s integral_0^infinity (log(K/epsilon)+v)^{s-1}e^{-v}dv. Since the logarithm is >=1, this is at most a fixed multiple of epsilon L^s log^s(K/epsilon). For s<1 the negative exponent only reduces the integral. No independence is used.

This logarithmic loss cannot generally be removed using only that measure contract. For epsilon in (0,1/2], let a probability mu put mass epsilon at Y=L log(1/epsilon), the rest at zero, and let nu be the high atom. Its exponential integral is 2-epsilon and its s moment is exactly epsilon L^s log^s(1/epsilon). This is only an abstract measure calibration, not an Ising counterexample or a claim about its optimal response modulus.

Now use the original allocation cutoff of PDC15. On the same completed sample set
\[
 j_A=\sum_kh_ka_kt_kF_k1_{\{a_k\le A\}},\qquad
 j^>=j_F-j_A\ge0,\qquad A=A_\epsilon,
 \qquad E j^>\le\epsilon.                                 \tag{PDC21}
\]
The original a, currents, stop and base physical kernel are unchanged. The analytical restriction changes the selection, whose posterior must be computed with its own density; it does not assert equality of the selected posteriors. After the same physical probability kernel is appended, the finite measure j^> P K is dominated by j_F P K and has the same small mass. Apply PDC20 with L=16ell_R, and use Xrho<=p^-1Y^3 and X^2rho<=p^-2Y^5:
\[
\begin{gathered}
 E[j^>X\rho]\le C\epsilon\ell_R^3\log^3(K/\epsilon),\\
 E[j^>X^2\rho]\le C\epsilon\ell_R^5\log^5(K/\epsilon).
\end{gathered}\tag{PDC22}
\]
Neither cutoff event nor future mask has been pushed through a source sum or unread-current projection here. All these are restrictions of actual finite measures after PDC19 was proved.

Use BSC's genuine finite-mass precolor construction. Its scalar J(j) is nonnegative and linear in j after the full physical-kernel average, and satisfies J(j)<=E[jXrho]. Its fixed visible pool sign/tanh function has response R_{psi,j}(alpha), linear in j, and
\[
 |R_{\psi,j}(\alpha)/\alpha-c_\psi^2J(j)|
       \le2\alpha E[jX^2\rho],\qquad
 c_{\rm sign}=\sqrt{2/\pi},\quad
 c_{\tanh}=E\operatorname{sech}^2Z>0.                      \tag{PDC23}
\]
Here Z in c_tanh is a standard normal variable. The observer is the original one: T_i=sum_{z in E}sqrt(w_z/W_E)Y_z^i, F_psi=(1+psi(T_1)psi(T_2))/2, with Y_z^i=sqrt(alpha w_z/lambda_R)sigma_z^i+Z_z^i and response 2E[j(M_w^1M_w^2/V_R)F_psi]. It does not use the hidden j in its formula. These properties belong to BSC; no general monotonicity of the optimal predictor, conditional matrix or energy under hidden density truncation is being inferred.

Apply the scalar property and PDC23 to j^>. PDC22 proves
\[
 \boxed{0\le J(j_F)-J(j_A)
       \le C\epsilon\ell_R^3\log^3(K/\epsilon),}            \tag{PDC24}
\]
\[
 \boxed{\frac{|R_{\psi,j_F}(\alpha)-R_{\psi,j_A}(\alpha)|}{\alpha}
 \le C\epsilon\ell_R^3\log^3(K/\epsilon)
       +C\alpha\epsilon\ell_R^5\log^5(K/\epsilon).}        \tag{PDC25}
\]
This is quantitative preservation of the actual scalar and the same visible response, not merely preservation of selected mass. The original selector and analytical cutoff are fixed before varying alpha. Although the proper stop and F can depend on the targets, no target-informed posterior is silently replaced by a target-forgotten one. BSC is applied with each true density, and only its target-blind moment budgets used the marginal identity.

## 6. Prescribe a scalar error, with its actual square cost

For a deterministic absolute scalar tolerance 0<zeta<=1 set
\[
 H_R(\zeta)=\log(e\ell_R^3/\zeta)\ge1,\qquad
 \epsilon=c_*\frac{\zeta}{\ell_R^3H_R(\zeta)^3},            \tag{PDC26}
\]
where the fixed model constant c_* in (0,1) is chosen sufficiently small. Indeed
log(K/epsilon)<=C(1+log(1/c_*))H_R(zeta). Since c_*(1+log(1/c_*))^3 tends to zero, PDC24 is <=zeta for one choice valid at every R and zeta. With A=A_epsilon, PDC15 and the same logarithmic bound then give
\[
\boxed{\begin{gathered}
 E(j_F-j_A)\le\epsilon,\qquad 0\le J(j_F)-J(j_A)\le\zeta,\\
 \kappa_{F^2}(A)\le
 C\Theta_R\ell_R^3\zeta^{-1}H_R(\zeta)^5,\qquad
 A\le C\Theta_R\ell_R^6\zeta^{-2}H_R(\zeta)^8 .
\end{gathered}}                                             \tag{PDC27}
\]
The bounded deterministic-unit square cost kappa_1(A) obeys the same upper bound. All constants absorb the fixed c_* and M, not R or zeta. Powers five and eight arise by direct substitution into the log-squared cost and threshold, not by an unproved logarithmic equivalence. No actual square-integrability of the uncut density is used.

Conditionally, if the same supplied family has J(j_F)>=J_0>0, choose any fixed zeta<=min(1,J_0/2). Then J(j_A)>=J_0/2, with the cost in PDC27. PDC19 and the domination j_A<=j_F give the same whole-pool linearization error C alpha ell_R^5 for j_A. Therefore sufficiently small positive doses with alpha_R ell_R^5 tending to zero retain the positive divided sign/tanh response on that same family. **The original J_0 hypothesis is not proved or constructed here.** A positive retained scalar does not establish a uniform lower bound for its selected mass, since per-sample coefficients need not be uniformly bounded in R.

All assertions are unnormalized. For fixed R with positive actual m_A=E j_A, normalized bounds require division by m_A. Comparing normalized responses of j_F and j_A additionally accounts for their different masses; PDC25 is not that normalized difference. A zero mass defines no selected probability.

## 7. Scope, failed stronger conclusions and adoption boundary

This improves the logarithms of SAD's allocation and marginal-density tails by using QH6 rather than just the constant potential bound. It also turns small discarded actual fee into a quantitative response error. A fixed-small-cap CWE estimate may remain smaller than this cap-independent but D_R-dependent bound. No uniform numerical superiority over every cap schedule is asserted. The common projection/clock truncation mechanism and elementary Holder, Cauchy and finite-measure calculus are credited, not claimed as new general inequalities.

There are three failed shortcuts worth retaining. Small fee alone does not preserve a response against an unbounded coefficient; PDC20 and the actual exponential budget are necessary inputs here, and its two-atom example isolates that gap. A good target-forgotten norm is not a norm for the full four-mark density; no such transfer is used. Finally a positive upper truncation budget is not a positive response certificate: the retained region may have zero or insufficient scalar mass unless J_0 is supplied.

The main scale loss has not disappeared. Theta_R still grows; the kappa bound in PDC27 is not shown to satisfy the original terminal-clearing/deficit balance. The existing same-H lower bound lambda_R delta_R>=c_H obstructs some earlier sufficient products but does not lower-bound the actual error. The present argument supplies neither a new signed cancellation between clearing and restoration nor a positive original macroscopic response. That is still the essential next Ising-specific input, rather than another choice of an upper-budget threshold.

All new arguments are on already constructed fixed-radius original laws. Finite query lists and bounded coarse scores precede nonnegative limits. QH's compact-radius extension uses the same policy and one generating prior; all Gaussian tails stay in the sums. No complete-component event is transported through bare cylinder convergence. Actual density/marginal identities are not claimed for a changed observer. No inverse-mass factor or physical cap is removed by setting it to one.

The source ledger records complete, partial and inherited readings separately. The proof, the two-atom check, source comparison and current self-check all come from Lacia in this continuation; they add zero independent votes. Publication preserves a candidate, not an adopted theorem. One fixed anomalous exponent and amplitude, the unique all-real-mesh field with every Schwartz mixed moment, non-Gaussianity of that same field, OS/clustering and full separated Mobius/SCT covariance remain outside this candidate's conclusion.
