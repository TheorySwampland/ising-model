# Source-averaged allocation tails and the target-forgotten completion density

Ising 3.3.4. **SAD-v1, author-checked candidate, not independently reviewed.** Author: Lacia, in the current single-agent continuation, 2026-10-13. Source snapshot: `1a30b057a79ef19e229e5cf5bdce4e74f2c0977a`. The earlier FSD-v1 remains byte-for-byte unchanged and is not a premise of this proof. The original fixed-model non-Gaussian conformal full-limit proposition remains OPEN.

## 1. What is obtained and what is already owned by another source

All results below concern the prescribed free, zero-field, nearest-neighbour critical Ising model on the cubic lattice and its original full Gaussian source, at every real radius R>=1. They hold for each admitted finite physical cap, uniformly in that cap, and for arbitrary bounded completed precolor attachment masks. There is no H/corridor assumption and no spatial envelope on the mask.

Write
\[
 D_R=1+\lambda_R^{3/2}/R^2,\qquad
 \Theta_R=\lambda_R D_R^2,\qquad
 \Upsilon_R=\lambda_R D_R^3,\qquad
 h_R=1+\log\Upsilon_R.
 \tag{SAD1}
\]
D_R is a deterministic pair scale, not the terminal-clearing random variable. The first scale controls the **actual allocation** in the original pointed fee. The second controls the **completion density after forgetting the independent target pair**, not the unaveraged four-mark density.

The principal bounds are
\[
 \mathfrak C_F(a_k>v\Theta_R)
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{3/2}\},\quad v\ge1,
 \tag{SAD2}
\]
\[
 E_{P_R^0}[\bar j_F1_{\{\bar j_F>v\Upsilon_R\}}]
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{9/4}\},\quad v\ge1.
 \tag{SAD3}
\]
Here all original source ratios, complete currents, future masks and normalizations remain. Neither bound contains the physical cap or an assumed allocation-square cost. The definitions and complete proofs follow below.

P60/AGO/RADM/APT own the cancellation and permitted current projection. QH owns the ordinary full-query half-power tail. FPM/SPL own exact target averaging, the pair comparison and the pointwise inverse-correlation estimate. AFC already pays full-space strict fractional allocation/density moments at a larger explicit initial-likelihood budget. CWE already pays cap-dependent weak endpoints and actual square truncation. AOC already pays the initial generating-pair marginal. None of those mechanisms is claimed first here. SAD supplies a quantitative composition through the smaller **target-averaged initial likelihood**, the resulting allocation scale and the target-forgotten density estimate. The generic all-real logarithmic pool-cost corollary also follows from prior AFC plus prior SPL; section 10 explicitly verifies that overlap.

## 2. Original law and exact adopted interfaces

Let G denote the original critical covariance, g the even source correlation, and retain
\[
 \begin{gathered}
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 F_a=\sum_z w_R(z)G(a,z),\quad\lambda_R=F_0,\quad
 V_R=\sum_a w_R(a)F_a,\\
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R,\qquad
 P_R^0(d\omega)=\pi_R(a,b)P^{a\triangle b,\varnothing}(dN_1,dN_2),\\
 P_R(d\omega,dx,dy)=P_R^0(d\omega)\pi_R(x,y),\qquad
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G(a,b)G(x,y)}\ge1,
 \quad E_{P_R}\xi_R\le3.
 \end{gathered}\tag{SAD4}
\]
The independent object is the target **pair**, not its two coordinates. All physical repetitions and both full integer currents are retained. The second current is genuinely vacuum at time zero, with its true later residual sources. Symmetric difference is only the source-boundary convention.

The ordinary nominal NS policy is target-blind and fixed before sampling, and its full lifetime is \(\tau\). The proper observation \(\nu\le\tau\), initial event and masks may depend on the target pair but restrict that same ordinary run. Any policy randomness must be independent of the target pair and included in \(\omega\). The compact-radius argument below requires the same ordinary policy at different radii. An arbitrary target-dependent or independently R-retuned policy is not inserted.

With the original supported heavy answered losses \(h_k=h_k^+\), original allocation \(a_k=m_k\omega_k/\varpi_k\), true physical test fraction \(t_k\in[0,1]\), and completed precolor \(0\le F_k\le1\), put
\[
 j_F=\sum_{k<\nu}h_ka_kt_kF_k,\quad
 d\mathfrak C_F(\omega,x,y,k)=h_ka_kt_kF_k\,dP_R,
 \quad m_F=E_Pj_F\le3.
 \tag{SAD5}
\]
The old predictable factor b is included in F exactly once. The true second-answer/count mixture, both factorial magnitude kernels, positive even counts, original exterior source square and heavy-answer probability are those of P60. Unsupported and zero-denominator terms are zero before division. The auxiliary current defining t is not the actual second current. These conventions also admit the original bounded P60.28 remainder.

The exact interfaces used are
\[
 \sum_{k<\nu}h_k\le\xi_R,\qquad h_ka_k\le\xi_R,
 \qquad
 E_P\sum_{k<\nu}h_ka_kt_k\psi_k
 \le E_P\sum_{k<\nu}h_k\psi_k .
 \tag{SAD6}
\]
The last inequality is only for nonnegative scores measurable in the permitted coarse field at index k. This includes initial marks, a_k and deterministic index indicators. A future F must be discarded first. The unread first current is then integrated with its original source; the genuine second-answer/magnitude probability kernel is retained; only afterwards is the original completed trajectory restored. Unbounded nonnegative scores are truncated and finite horizons precede monotone convergence. The individual coarse fields need not be a filtration. No pointwise \(a_kt_k\le1\) or \(j_F\le\xi_R\) is assumed.

These interfaces are stated and proved in RAD7-9, AFC3/6-7 and P60/APT. The first bound may be strengthened to the old capped loss budget, but that strengthening is unnecessary here. In particular the proof does not confuse a loss-sum cap with a bound on L_0.

## 3. A stretched-exponential tail for the averaged initial likelihood

Define the deterministic source-pair quantities
\[
 \mu_R(a)=w_R(a)F_a/V_R,\quad
 d_{ab}=\frac{F_aF_b}{V_RG(a,b)},\qquad
 r_{ab}=E_{\pi_R(x,y)}\xi_R
       =\frac{\langle\sigma_a\sigma_b M_w^2\rangle}{V_RG(a,b)}.
 \tag{SAD7}
\]
They satisfy the credited FPM/SPL6 identities
\[
 \pi_Rd=\mu_R\otimes\mu_R,\quad
 \max(1,d)\le r\le1+2d,\quad
 \pi_Rr\le\pi_R+2\mu_R\otimes\mu_R,\quad
 E_P[\xi_R Z]=E_{P^0}[r_{ab}Z]
 \tag{SAD8}
\]
for nonnegative target-blind Z. These equalities leave the conditional sourced-current law unchanged. The remaining factor G(a,b) has not been canceled a second time. In particular r is not xi and this identity does not apply to an arbitrary target-dependent mask.

SPL7/11/13 supply, for every real R>=1 and n=|a-b|_1,
\[
 \begin{gathered}
 F_a\le\lambda_R,\quad V_R\ge cR^3\lambda_R,\quad
 1\le\lambda_R\le CR^2,\quad W_R\asymp R^3,\\
 \frac1{G(a,b)}\le C\left[\lambda_R(1+n/R)^3
       +n\sqrt{\lambda_R}(1+n/R)^{3/2}\right].
 \end{gathered}\tag{SAD9}
\]
This is the pointwise original-lattice denominator estimate, including the diagonal, not a bound for a deleted random covariance. Its primary origin is the Duminil-Copin--Panis lower bound and the MMS/infrared inputs explicitly recorded in SPL. The present proof adopts SPL's complete derivation; it does not claim a new lower bound on G or the existence of a critical exponent.

Put U=(|a|_2+|b|_2)/R. From SAD9,
\[
 d_{ab}\le C\left[\frac{\lambda_R^2}{R^3}(1+n/R)^3
       +\frac{\lambda_R^{3/2}}{R^2}\frac nR(1+n/R)^{3/2}\right]
 \le CD_R(1+U)^3.
 \tag{SAD10}
\]
The last step uses n/R<=sqrt(3)U, \(\sqrt{\lambda_R}/R\le C\), and \(u(1+u)^{3/2}\le(1+u)^3\). Thus r<=CD_R(1+U)^3 as well.

Also \(\mu_R(a)\le C R^{-3}w_R(a)\). For a sufficiently small fixed b>0,
\(E_\mu e^{b|a|_2^2/R^2}\le C\): the sum is bounded by C R^3 after changing the Gaussian radius by a fixed factor. For either the joint probability pi or mu tensor mu, the two individual marginals are mu. The deterministic inequalities
\[
 U^2\le 2(|a|_2^2+|b|_2^2)/R^2,\qquad
 e^{2b(A+B)}\le\tfrac12(e^{4bA}+e^{4bB})
\]
therefore control \(e^{bU^2}\) without assuming the coordinates of pi are independent. By the positive-measure comparison in SAD8, the same Gaussian exponential integral is finite in pi r. Combining this with SAD10 proves, for fixed model constants c,C>0,
\[
 \boxed{\quad E_{\pi_R}\left[r_{ab}
          e^{c(r_{ab}/D_R)^{2/3}}\right]\le C.\quad}
 \tag{SAD11}
\]
The factor r remains inside this integral. Its total mass is E r=E xi<=3, not one. Consequently
\[
 T_r(s):=E_{\pi_R}[r1_{\{r>s\}}]
 \le C\exp\{-c(s/D_R)^{2/3}\},\qquad s\ge0.
 \tag{SAD12}
\]
This is a tail of the averaged likelihood r. It is explicitly **not** a new tail theorem for the four-mark xi.

A useful quantitative form is the following. If Z is target-blind, 0<=Z<=1 and p=E_{P^0}Z, then, for 0<D_Rp<=1,
\[
 E_P[\xi_R Z]\le C D_Rp
                 [\log(e^2/(D_Rp))]^{3/2}.
 \tag{SAD13}
\]
Indeed split r at s: E rZ<=sp+T_r(s). For d=D_Rp choose \(s=D_R[c^{-1}\log(C_0/d)]^{3/2}\), with fixed C_0 sufficiently large and the coefficient enlarged to make s>=1. Then the two terms are at most C d[log(e^2/d)]^{3/2}. At p=0 the integral is zero; for D_Rp>1 use E r<=3. The function d[log(e^2/d)]^{3/2} is increasing on (0,1], since its derivative has the sign of log(e^2/d)-3/2>0. Thus a deterministic upper bound for p can be used within that domain. Future dependence of Z on the original currents is allowed, but dependence on the extra target pair is not.

## 4. Ordinary lifetime at every real radius

QH20 in the unchanged unweighted ordinary generating-pair/current law gives
\(P_R^0(\tau>t)\le\min(1,C\sqrt{\lambda_R/t})\) for R>=R_0, where R_0 is fixed. This is not an attachment-weighted lifetime theorem.

For completeness the compact interval 1<=R<=R_0 can be covered without assuming the printed QH domain extends itself. Pointwise w_R<=w_R0 and V_R>=1 imply
\(\pi_R(a,b)\le V_{R_0}\pi_{R_0}(a,b)\). The conditional current kernel and ordinary policy coincide. Sum out the independent target pair and apply QH at R_0. Since lambda_R>=1, one enlarged fixed constant gives
\[
 \begin{gathered}
 P_R^0(\tau>t)\le\min(1,C_\tau\sqrt{\lambda_R/t})\quad(t>0),\\
 E\min(\tau,n)\le 2C_\tau\sqrt{\lambda_R n},\qquad
 E\min(1,\tau/A)\le\min(1,2C_\tau\sqrt{\lambda_R/A}).
 \end{gathered}\tag{SAD14}
\]
All real R>=1 are now covered. The last two bounds are nonnegative tail integrals, and require no finite ordinary mean lifetime. Only one generating-pair prior is compared across radii. Target-dependent completed observables are not compared by that argument.

Apply SAD13 to \(Z=1_{\{\tau>v\Theta_R\}}\), and separately to \(Z=\min(1,\tau/(v\Theta_R))\). By SAD14, D_R E Z<=C/sqrt(v). For v beyond a fixed model threshold this is in (0,1]; the remaining compact v interval is bounded by mass three. Hence both costs are at most
\[
 C v^{-1/2}[\log(ev)]^{3/2},\qquad v\ge1.
 \tag{SAD15}
\]
The first is a full-lifetime statement in the initial finite measure xi P. It is not yet a full-lifetime statement in j_F P.

## 5. Actual full-space allocation and a paid square truncation

For a fixed deterministic A>0, use only the coarse score 1_{a_k>A} in SAD6, discarding F first. After restoration,
\[
 \sum_kh_k1_{\{a_k>A\}}
 \le\xi_R\min(1,\tau/A).
\]
The first bound in the minimum is the original loss telescope; the second follows from h_k a_k<=xi and at most tau terms. The full tau was not held fixed in the current projection. Thus the exact cap-free interface is
\[
 \mathfrak C_F(a_k>A)
 \le E_P[\xi_R\min(1,\tau/A)].
 \tag{SAD16}
\]
SAD15 at A=v Theta proves SAD2. In precisely the same order, the pre-answer indicator 1_{k+1>v Theta}, then the loss telescope, gives
\[
 \mathfrak C_F(k+1>v\Theta_R)
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{3/2}\}.
 \tag{SAD17}
\]
This is a selected **unweighted prefix**, not the whole future under the attachment measure. For every fixed 0<alpha<1/2, layer cake in that actual pointed measure gives
\[
 \mathfrak C_F(a_k^\alpha)\le C_\alpha\Theta_R^\alpha,
 \qquad
 \mathfrak C_F(((k+1)/\Theta_R)^\alpha)\le C_\alpha.
 \tag{SAD18}
\]
Below scale Theta use mass<=3; above it integrate v^{alpha-3/2}[log(ev)]^{3/2}. No strong half-power endpoint is obtained.

For any original bounded completed precolor 0<=G_k<=1, define the **actual** truncated square cost
\[
 \kappa_G(A)=E_P\sum_kh_ka_k^2t_kG_k1_{\{a_k\le A\}}
           =\mathfrak C_G(a_k1_{\{a_k\le A\}}).
\]
The pointwise inequality a1_{a<=A}<=min(a,A) and SAD2 imply, for A>=Theta,
\[
 \kappa_G(A)\le C\sqrt{\Theta_RA}
                   [\log(e+A/\Theta_R)]^{3/2}.
 \tag{SAD19}
\]
To check the integral, the part up to Theta is at most 3Theta; above it bound the logarithm by its value at A and integrate the remaining u^{-1/2}. This is a real squared allocation, with the same source factors, not a cost proxy declared equal to kappa.

For any 0<epsilon<=1 there is a fixed model constant M such that the analytical cutoff
\[
 A_\epsilon=M\Theta_R\epsilon^{-2}[\log(e/\epsilon)]^3
\]
satisfies
\[
 \boxed{\quad
 \mathfrak C_F(a>A_\epsilon)\le\epsilon,\qquad
 \kappa_G(A_\epsilon)\le
 C\Theta_R\epsilon^{-1}[\log(e/\epsilon)]^3 .\quad}
 \tag{SAD20}
\]
Indeed log(e A_epsilon/Theta)<=C(1+log M)log(e/epsilon). Choose M so that the tail constant times M^{-1/2}(1+log M)^{3/2} is at most one, then use SAD19. The constants are uniform over F and G. Taking G=1 bounds the retained deterministic-unit square cost; taking G=F^2 bounds the actual quadratic cost of the retained mask F1_{a<=A}. No bound for an unbounded cost weight is inferred. The removed mass is real first-power fee, and a retained mass floor exists only when an original m_F larger than epsilon has separately been supplied. The full untruncated square remains unpaid.

## 6. Likelihood-relative density: a second direct consequence

Because xi>=1 is initial-mark measurable, define f_F=j_F/xi_R on the original four-mark sample. Splitting the sum at a deterministic allocation A gives the pointwise bound
\(j_{F,\le A}/\xi_R\le A\). Hence on {f_F>B}, with A=B/2, one has j_F<=2j_{F,>A}. It follows directly from SAD2 that
\[
 E_P[j_F1_{\{j_F/\xi_R>v\Theta_R\}}]
 \le\min\{m_F,Cv^{-1/2}[\log(ev)]^{3/2}\},\quad v\ge1.
 \tag{SAD21}
\]
For fixed 0<alpha<1/2, integration in the finite measure xi P gives
\[
 E_P\left[\frac{j_F^{1+\alpha}}{\xi_R^\alpha}\right]
 \le C_\alpha\Theta_R^\alpha.
\]
This is a likelihood-relative density moment. The denominator xi must not be dropped to produce a raw P moment. No initial four-mark uniform-integrability statement follows.

## 7. The target-forgotten marginal is preserved exactly

Define the conditional expectation in the actual original product law
\[
 \bar j_F(\omega)=E_{\pi_R(x,y)}j_F(\omega,x,y)
               =E_P[j_F\mid\omega].
 \tag{SAD22}
\]
It is nonnegative, finite P^0-almost surely and has exactly the same mass m_F. If an appended probability kernel depends on omega but not on the unused target pair, then for every nonnegative or integrable target-blind output statistic Q,
\[
 E_{P_R K}[j_F Q]=E_{P_R^0 K}[\bar j_F Q].
 \tag{SAD23}
\]
This is Tonelli/conditional expectation, not a new physical resampling. It preserves the entire unnormalized marginal on the ordinary generating record, original currents and that output. At positive mass it also preserves its normalized probability. It does not preserve the joint law retaining (x,y), or a predictor whose conditioning explicitly uses those targets. The complete raw-color/augmentation/first-sign kernel and ordinary-pool noise used by SPL/BSC have the required target-blindness; the selector remains fixed before those variables and before dose variation.

An initial function of r is allowed in SAD6. Thus
\[
 E_{P^0}[\bar j_F1_{\{r>s\}}]\le T_r(s).
 \tag{SAD24}
\]
This is only an initial-pair marginal bound. It does not assert bar j<=r.

## 8. A genuine norm for the target-forgotten complete density

Write \(U_n=\sum_{k<\nu\wedge n}h_ka_kt_kF_k\), and
\(\bar U_{s,n}=1_{\{r\le s\}}E_{x,y}U_n\),
\(\bar V_{s,n}=1_{\{r\le s\}}\bar j_F-\bar U_{s,n}\), s>=1, n>=1 integer.
The full key estimate is
\[
 E_{P^0}\bar U_{s,n}^2\le s^2E_{P^0}\min(\tau,n),\qquad
 E_{P^0}\bar V_{s,n}\le sP_R^0(\tau>n).
 \tag{SAD25}
\]
For the first part, weighted Cauchy over the target pair gives
\((E_{x,y}U_n)^2\le r E_{x,y}(U_n^2/\xi_R)\).
For each target pair, weighted Cauchy over the query list and sum h t<=xi gives
\(U_n^2/\xi_R\le\sum_{k<\nu\wedge n}h_ka_k^2t_kF_k^2\le\sum h_ka_k^2t_k\).
Now integrate and use SAD6 with the permitted score
\(1_{\{r\le s\}}1_{\{k<n\}}r a_k\). The result is at most
\[
 E_P\left[1_{\{r\le s\}}r\sum_{k<\nu\wedge n}h_ka_k\right]
 \le E_P[1_{\{r\le s\}}r\xi_R\min(\tau,n)]
 = E_{P^0}[1_{\{r\le s\}}r^2\min(\tau,n)]
 \le s^2E\min(\tau,n).
\]
The equality uses exact target averaging only after the ordinary target-blind clock has appeared on the restored sample. Every operation before it retains the actual h, a, t and target pair. Nonnegative truncation pays an unbounded a score. In particular this is not a Cauchy inequality which illegally assumes j and xi are conditionally independent.

For the late part, drop F and use the predictable index k>=n and initial r<=s. After projection the restored loss is bounded by xi 1_{tau>n}. Average the target pair then use r<=s, proving the second part. At tau=n there is no late term, consistent with zero-based queries.

For u,v>=0 and B>0,
\((u+v)1_{u+v>B}\le2v+2u^2/B\).
Apply this with u=bar U_s,n and v=bar j-u. Equations SAD14/24/25, with n=ceil(B/s) for B>=s, imply
\[
 E[\bar j_F1_{\{\bar j_F>B\}}]
 \le\min\left\{m_F,\inf_{s\ge1}
      [2T_r(s)+C s^{3/2}\sqrt{\lambda_R/B}]\right\}.
 \tag{SAD26}
\]
For B<s use mass<=3 and enlarge the same fixed constant; the displayed square-root term is then bounded below by a fixed constant. This completes that branch rather than defining a zero horizon.

Take B=v Upsilon_R and
\(s=D_R[M_1\log(ev)]^{3/2}\), with fixed M_1 large enough. SAD12 makes the first term at most C v^{-2}; the second is
\(C v^{-1/2}[\log(ev)]^{9/4}\). This proves SAD3 for all v>=1. Tail integration then gives
\[
 \boxed{\quad
 E_{P_R^0}\bar j_F^q\le C_q\Upsilon_R^{q-1},\qquad
 \|\bar j_F\|_q\le C_q\Upsilon_R^{1-1/q},
 \quad1<q<3/2.\quad}
 \tag{SAD27}
\]
The constants depend on the separately fixed q, not on the cap or mask. No strong 3/2 endpoint, raw four-mark j moment at this scale, or full-future natural-scale tail under j P is asserted.

## 9. Consequence for the original pool and actual scalar observation

Use the original target-blind physical kernel. Write X=W_E/lambda, rho=V^{-1}sum_C W_C^2, p=tanh^2(beta_c), and Y=sqrt(pX)+rho. Prior SPL19 gives the unselected joint bound \(Ee^{Y/4}\le K\) at every real R>=1. It already includes the true field source bias and actual ordinary-pool construction; there is no independence of X and rho.

By SAD23/27 at q=4/3 and its conjugate 4,
\[
 E_{P K}[j_F e^{Y/16}]
 =E_{P^0 K}[\bar j_F e^{Y/16}]
 \le C\Upsilon_R^{1/4}.
\]
Interpolate on the actual finite measure j_F P K, of mass m_F<=3, with exponent 1/h_R. At zero mass all terms vanish; otherwise Holder gives
\[
 \boxed{\quad E[j_F e^{Y/(16h_R)}]\le C,\qquad
 E[j_F X^u\rho^v]\le C_{u,v}h_R^{2u+v},\quad u,v\ge0\text{ fixed}.\quad}
 \tag{SAD28}
\]
Indeed the first bound is at most
\(m_F^{1-1/h_R}(C\Upsilon_R^{1/4})^{1/h_R}\le C'e^{1/4}\).
For 2u+v>0 use X^u rho^v<=p^{-u}Y^{2u+v} and the scalar exponential supremum; order zero uses actual mass. These bounds concern the **actual unaveraged attachment j** multiplying target-blind pool/field observables. The target-forgotten density is only a device to prove them. The marginal identity does not preserve a target-dependent observable. An additional unbounded target factor requires its own estimate; bounded nonnegative restrictions remain controlled by positivity.

The bounds lambda<=CR^2 and D<=C(1+R) give
\(\Theta_R\le CR^4\), \(\Upsilon_R\le CR^5\), and h_R<=C log(eR). More intrinsically SPL1 also gives \(\lambda_R^{3/2}/R^2\ge c>0\), because its static L>=1. Thus Theta_R is comparable up to fixed constants to lambda_R^4/R^4, and Upsilon_R to lambda_R^{11/2}/R^6. These are scale comparisons, not critical asymptotics or a new exponent theorem.

BSC6/7/12 applies to an arbitrary finite-mass precolor j, with its genuine hidden-selector posterior and j fixed before dose alpha. Its actual scalar is linear in j and its visible pooled sign/tanh statistic uses only the original pool and observed coordinates. BSC proves
\(0\le\mathcal J_R(j)\le E[jX\rho]\) and
\(|\mathscr R_{\psi,j}(\alpha)/\alpha-c_\psi^2\mathcal J_R(j)|\le2\alpha E[jX^2\rho]\).
The moment variables on the right and this particular visible response are target-blind; SAD23 preserves their actual marginal. Substitution of SAD28 yields the explicit composition
\[
 \boxed{\quad
 0\le\mathcal J_R(j_F)\le Ch_R^3,\qquad
 \left|\frac{\mathscr R_{\psi,j_F}(\alpha)}\alpha
       -c_\psi^2\mathcal J_R(j_F)\right|\le C\alpha h_R^5,
 \quad\psi\in\{\operatorname{sgn},\tanh\}.\quad}
 \tag{SAD29}
\]
Here c_sign=sqrt(2/pi)>0 and c_tanh=E sech^2 Z>0 for a standard normal Z. No conditional posterior or likelihood denominator is replaced by an unselected one. The new density bounds do not justify forgetting targets in a different observer that actually reveals and uses them.

For any supplied unbounded family of real radii and deterministic positive doses with alpha_R h_R^5->0, each divided response is its fixed positive c_psi^2 times the same nonnegative J plus an additive error tending to zero. Thus vanishing and positive-liminf equivalences hold for these two tests and that same J. The all-real example alpha_R=[log(eR)]^{-5-epsilon}, epsilon>0 fixed, is valid. This proves no positive J. Dividing by actual positive m_F divides the error by m_F; a mass floor or alpha_R h_R^5/m_F->0 is needed. At zero mass no probability is normalized. No general equivalence to an optimal/matrix coefficient with growing S_1 follows from this statement.

## 10. Overlap audit, failed continuation and original obligation

There is a simple overlap calculation that must accompany SAD28-29. Prior AFC15 with alpha=1/3 and v=3/4 gives
\(E_P j_F^{4/3}\le C K_R^{13/12}\lambda_R^{1/3}\), where \(K_R=C_*R^2\lambda_R\).
For the source's real radii R>=R_0, combining this with prior SPL19 and the same finite-measure interpolation already implies mixed log-costs with scale
\(h_R^{\rm AFC}=1+\log(\lambda_R K_R^{13/4})\le C\log(eR)\).
Substituting those costs in prior BSC12 gives the same coarse log^5 dose conclusion as real R tends to infinity; no extension of AFC's printed compact-radius domain is being assumed. Thus SAD must not claim the first general all-real logarithmic payment for the full attachment class merely because that consequence was not printed in the limited report read. SAD's quantitative additions are SAD11-20's source-averaged tail/truncation scale, SAD23-27's exact target-forgotten density and its smaller explicit budget, and their recorded application. The source comparison is limited, not a repository-wide priority certificate.

The cap-free allocation budget is an alternative to CWE, not an upper bound that is uniformly sharper in every parameter regime. For a fixed small physical cap, CWE's explicit cap-dependent budget can be smaller than the new growing D_R budget. The useful comparison depends on the actual cap schedule and original source scale.

The retained-square cutoff does not make its actual error small automatically. Its upper cost grows like Theta_R/epsilon up to logarithms; there is no proved compensating decay at the original deficit scale. Likewise the moment and observation upper bounds do not produce a positive scalar. The low-cost region can still carry zero or insufficient macroscopic response. Neither the whole uncut square nor the high-allocation/clearing signed relationship has been solved.

The principal invalid shortcuts remain excluded: r is not xi; averaging target marks is legal only after a genuinely target-blind quantity is reached; a future mask cannot be held fixed through the unread-first projection; a norm for bar j does not imply the same norm for j; a marginal equality does not preserve a target-informed posterior; source constants and physical caps are not selected after observing currents; and a controlled numerator error does not prove a positive numerator.

All calculations start in the already constructed fixed-radius original law. Finite horizons and bounded coarse scores precede nonnegative passage. Gaussian sums retain all tails; no complete-component event is passed through bare cylinder convergence, and no source cutoff or outer-volume limit is coupled to R. Source reviews retain their own status; this manuscript has **zero independent review votes**, and the current author's rechecking is not a substitute. It does not adopt FSD's pending proof as a source.

The original target still requires one fixed anomalous exponent and amplitude, the unique every-real-mesh tempered field and all Schwartz mixed moments, non-Gaussianity of that same field, full scalar OS/clustering, and the smooth normalized separated hierarchy with all permitted Mobius/SCT maps. None of those conjunctions is declared closed by SAD. The next substantive step is an original weighted lower or cancellation estimate, rather than further renaming of an upper-budget condition.
