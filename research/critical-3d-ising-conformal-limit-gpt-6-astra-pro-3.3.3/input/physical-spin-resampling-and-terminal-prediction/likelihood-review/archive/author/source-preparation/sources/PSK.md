# Physical spin parities and the original whole-record experiment

Ising 3.3.3. PSK-v1. Sole author: foundation_audit. Author candidate awaiting a complete nonauthor review. Root supplied the problem and review coordination, with no formula, construction or repair. The original non-Gaussian conformal-limit problem remains OPEN.

GN's vanishing whole-record approximation requires complete FK feasibility events. This note does not transfer that vanishing bound through a projection. Instead, a smaller event already measurable in the original two spins gives a common statistical kernel with exact proper-Q output and original-P error at most 1/4+O(R^(-2/3)), on the unchanged full Gaussian mark law at every real R>=1. The event's original-input mass itself tends to 1/4. That is an exact limitation of this particular parity certificate, not a lower bound on the optimal error of kernels using all spins. Neither a vanishing spin-input error nor a physical selected-spin/online/completed-response construction is proved.

## 1. Actual physical input and record conventions

Use the same infinite critical free zero-field nearest-neighbor Ising state mu on Z³. Write eta=mu tensor mu for the original independent spin pair (sigma,tau), q=sigma tau, and B for NFK's natural colored-FK law together with its original spin/coin joint construction. Conditional on (q,Omega), the first-spin signs on complete Omega components are independent fair signs, and tau=q sigma. Each open Omega edge preserves q. These are the inherited actual critical statements, not a newly asserted conditional kernel on an arbitrary agreement graph.

For a finite even source S, let F_S mean that every complete Omega component intersects S evenly. Define
\[
 g(S)=E_\mu\sigma_S=B(F_S),\qquad
 r_S(\sigma,\tau)=B(F_S\mid\sigma,\tau),\qquad
 h_S=r_S/g(S).
 \tag{PSK1}
\]
Conditional expectations are chosen on the fixed original spin/coin probability space. For the countably many finite source sets needed below, versions can be fixed simultaneously off one eta-null set. On feasible sources h_S eta is exactly the spin projection of B_S=1_(F_S)B/g(S). It is a positive probability; it is not the signed insertion sigma_S/g(S). Empty sources give r_empty=h_empty=1. The positive even-source input definition is NA/GN's existing extension and does not require an arbitrary-source integer-current disintegration.

At each physical U=(a,b,x,y) put A=a triangle b, X=x triangle y, C=A triangle X, and s=g(A),u=g(X),z=g(C). On this graph s,u,z>0, including all repeated physical labels with their modulo-two source convention. The two physical input laws are
\[
 \alpha_U=h_A\eta,\qquad \beta_U=h_C\eta.
 \tag{PSK2}
\]
Their desired record laws P^U,Q^U are exactly NFK/GN's original and proper first-shift laws: independent currents (mu_A,mu_empty) or (mu_C,mu_empty), driven by the identical original nominal (A,empty) rule. The target pair is x,y. Proper T retains the ordinary-completion answer and excludes the answer for the next target-separating deletion. All queried integer magnitudes may be retained. The fixed-mark likelihood is (s/z)r_T in GN2, with its proper terminal UI and finite-lifetime contract; no future-success conditioning, new source normalizer or shortened record is used.

For the original complete Gaussian w_R, full V_R=E X_R² and c_R=E X_R⁴/V_R², the two original mark priors remain
\[
 p_R(U)=\frac{w_aw_bw_xw_y s u}{V_R^2},\qquad
 q_R(U)=\frac{w_aw_bw_xw_y z}{c_RV_R^2},\qquad R\ge1.
 \tag{PSK3}
\]
The joint physical inputs are these priors followed by PSK2. In particular the conditional input is generally tilted relative to eta. Calling it a physical-spin input does not erase that tilt or assert independent replicas under the marked input itself.

Kernels below preserve U and use only (U,sigma,tau) plus common auxiliary randomness. They may sample complete desired record distributions and need not be local or adapted. This is an arbitrary statistical kernel on a smaller genuine input sigma-field than GN's, still not a selected-spin response realization.

## 2. A spin-visible feasibility certificate and its exact original-input mass

For any finite even S define the spin-visible event
\[
 J_S=\{\sigma_S=1,\ \tau_S=1\}.
 \tag{PSK4}
\]
On F_S each component contributes an even number of first-spin factors and an even number of q factors. Thus sigma_S=tau_S=q_S=1 almost surely in the joint construction. Consequently r_S=0 eta-almost surely outside J_S, and h_S eta is supported on J_S. This proves the support claim from the actual physical joint law, not by replacing r_S with the indicator of J_S.

Set h=B(F_A intersection F_X)=B(F_A intersection F_C), the original unnormalized FK intersection mass of GN4. Three elementary identities give
\[
 E_{\alpha_U}\sigma_X=E_{\alpha_U}\tau_X=h/s,
 \qquad E_{\alpha_U}q_X=u z/s.
 \tag{PSK5}
\]
For the first, the conditional first-spin product given (q,Omega) is 1_(F_X), so its expectation under B_A is h/s. For the second replica, the same conditional product is q_X 1_(F_X)=1_(F_X), giving the identical result.

For the last identity a direct duplicate-spin calculation avoids any new infinite-current connection limit. Given (q,Omega),
\[
 E\left[\frac{\sigma_A+\tau_A}{2}\,\middle|\,q,\Omega\right]
 =\frac{1+q_A}{2}\,\mathbf1_{F_A}
 =\mathbf1_{F_A}.
 \tag{PSK6}
\]
Indeed q_A=1 on F_A; the other case contributes zero. Multiply by the q-measurable q_X and integrate in the original joint law. Independence of the two original eta replicas gives
\[
 s E_{\alpha_U}q_X
 =E_\eta\left[\frac{\sigma_A+\tau_A}{2}\sigma_X\tau_X\right]
 =g(A\triangle X)g(X)=zu.
 \tag{PSK7}
\]
The signed expression in this calculation is only an integrable observable identity. It is not used as an input probability density. All products include repeated-label cancellation exactly. The underlying component-sign and duplicate-spin identities are existing NFK ingredients; their use here computes the visible-event mass, not a new general random-current representation.

Under alpha_U the event J_A holds. Therefore J_C equals J_X up to alpha_U-null sets. Expanding 1_(J_X)=(1+sigma_X)(1+tau_X)/4 and using PSK5 proves the exact formula
\[
 j_U:=\alpha_U(J_C)
 =\frac14\left(1+\frac{2h}{s}+\frac{u z}{s}\right),
 \qquad \frac14\le j_U\le1.
 \tag{PSK8}
\]
The upper bound is because j_U is a probability, not an additional correlation inequality. For A=empty, this is (1+u)²/4, as obtained directly from two independent spins. For X=empty, it is one. The actual desired records coincide in either empty-source case, so their approximation error below is zero despite this harmless event-mass upper bound. In no case are the physical marks omitted from PSK3.

## 3. A common physical-spin kernel for the entire proper record

At fixed U define K_U to output a fresh sample from Q^U on the observed event J_C, and a fresh sample from P^U off J_C. This is the same measurable probability kernel under both hypotheses. It only uses the two marked spin products; it does not inspect Omega, an unobserved current, or a future success flag. Its possible reliance on the model's full target probabilities is permitted in the declared statistical class and is not an algorithmic reconstruction claim.

Because beta_U is supported on J_C, its output is exactly Q^U. The output under alpha_U is (1-j_U)P^U+j_U Q^U. If dTV_U=TV(P^U,Q^U), the exact conditional errors are
\[
 e_Q^U=0,\qquad e_P^U=j_U\,dTV_U.
 \tag{PSK9}
\]
A common uniform auxiliary variable can realize the countably many conditional samplers. Alternatively the displayed probability kernel itself is sufficient. The actual entire record space and original last-answer convention are preserved.

Since marks are retained, joint TV is the corresponding original-prior sum. Put W_4=w_aw_bw_xw_y and
\[
 H_R=\frac1{V_R^2}\sum_U W_4 u h_U,\quad
 K_R^{\rm par}=\frac1{V_R^2}\sum_U W_4 u^2z,\quad
 Z_R=\frac1{V_R^2}\sum_U W_4 u z.
 \tag{PSK10}
\]
The K_R^(par) symbol is not the fourth-cumulant deficit. Event inclusion h_U<=z and 0<u<=1 give 0<=H_R,K_R^(par)<=Z_R. In particular the probability of selecting the Q sampler under the original joint input is exactly
\[
 J_R:=\sum_U p_R(U)j_U
 =\frac14+\frac12 H_R+\frac14 K_R^{\rm par}.
 \tag{PSK11}
\]
For any deterministic sector D of the ordered physical marks, retain the original measure without renormalizing onto D. Define S_R(D)=sum_(U in D)p_R(U)dTV_U. PSK8–9 yield
\[
 E_Q^{K,D}=0,\qquad
 E_P^{K,D}
 \le\frac14 S_R(D)+\frac34 Z_R
 \le\frac14 P_R(D)+\frac34 Z_R.
 \tag{PSK12}
\]
The correction terms were restricted to D before being bounded by their full positive sums. The same single kernel works simultaneously on every sector. In particular D can be the complement of FKM's repeated-pair marks. No varying source ratio is replaced by a positive uniform coefficient before the weighted sum.

GN14–19, already independently reviewed, prove for this unchanged source and state
\[
 Z_R\le\frac{B_R^{(w)}}{V_R}+\frac{2\lambda_R^2}{V_R}
 \le C\left(\lambda_R^{-1/2}+\frac{\lambda_R}{R^3}\right)
 \le C R^{-2/3},
 \tag{PSK13}
\]
where B_R^(w)=sum_(x,y)w_xw_y G(x-y)² and lambda_R=sum_v w_R(v)G(v). This is GN's full-label Lebowitz/weighted-bubble calculation, WS/GW's actual full Gaussian comparisons, the infrared bound, and SSW's already paid all-real V_R>=c R^(13/3). It is not reproved or claimed as new here, and no additional SG or primary reading is inherited.

Taking D to be all marks gives the new spin-input payment
\[
 \boxed{\ E_Q^K=0,\quad E_P^K\le\frac14+ C R^{-2/3},\qquad
           \frac14\le J_R\le\frac14+C R^{-2/3}.\ }
 \tag{PSK14}
\]
The TV bound can of course be intersected with the trivial bound one. The statement is all-real R>=1 and does not assume deficit collapse or select another sequence. It treats whole records of arbitrary actual duration, not only the early prefixes already controlled by SSW. It holds for the genuine spin projection with no FK feasibility bit retained.

## 4. What the quarter does and does not prove

PSK11 and PSK13 prove J_R tends to 1/4. Thus the direct event inclusion F_C subset J_C does not supply a vanishing original-input event-mass estimate: its best possible such assertion would contradict this exact limit. That is a quantitative limitation of this certificate. However the actual record error is the smaller expression sum p_R j_U dTV_U. The computation gives no positive lower bound for that expression and no lower bound of 1/4 for the optimal all-spin common kernel. A different spin statistic, a refined probability kernel, or a proved decrease of the actual dTV_U could improve it. None is established here.

GN's attainable overlap criterion cannot be imposed as sufficient on PSK2 after forgetting E and F. Conversely, GN's O(R^(-2/3)) simulated-law error does not imply that the spin-input error vanishes. FKM's stronger fixed-tuple spin lower bound survives, but its original mark mass may vanish and does not give a uniform macroscopic lower error. The present result neither contradicts nor strengthens that local lower bound; it supplies a global upper payment in the smaller declared input class.

The exact physical projected densities remain r_A/s and r_C/z throughout. This proof uses their support and the first two replica products, rather than approximating them by endpoint sign indicators as probability densities. The latter substitution would be false and would change both marked inputs. The sampler is permitted to condition its output rule on that indicator, which is a different and legitimate operation.

## 5. Limits, attribution and unpaid original objective

All identities are taken on the existing infinite critical spin/coin probability space. Their conditional-expectation operations are bounded at fixed finite sources. They do not assert that a full connectivity event is continuous under local current limits. GN/NFK supply the full component-sign law, and PCC supplies the proper actual record including terminal UI; these are the two independent existence contracts being used. A finite free-volume argument is not silently substituted for either.

At each fixed real R, the complete w_R is summable and source correlations are at most one. The source sums defining p_R,q_R,H_R,K_R^(par),Z_R are nonnegative and finite. Finite mark sums may be restored by monotone convergence with the unchanged full V_R,c_R. Physical coincidences are included throughout. Countable U makes the family K_U a single measurable mark-preserving kernel. Only after these constructions is R allowed to grow. There is no moving-source uniform finite-volume approximation or hidden covariance envelope.

For a bounded signed score |f|<=B on the entire marked record, the simulated-P expectation error is at most 2B E_P^K; for 0<=f<=1 it is E_P^K. Proper-Q expectations are exact. These are statistical simulation statements. They do not identify a selected original spin, provide an adapted NS channel, pay an unbounded completed likelihood weight, or imply a positive native response. In particular the nonvanishing upper bound in PSK14 is not an o(delta_R) estimate on any collapse family. Original non-Gaussianity, fixed-power scaling, and conformal covariance remain unresolved.

NFK owns the actual positive spin projection and component-sign contract; NA owns the general even-source positive extension; FKM owns the strict fixed-tuple projection distinction and repeated-sector preprocessing payment; GN owns the Gaussian Z_R bound. The present contribution is the spin-visible certificate's exact original-input mass, its unchanged-prior whole-record sampler and the explicit quarter boundary. The independent replicas used in PSK6–7 are the original eta replicas; the signed observable identity is not a new signed source experiment. No literature-wide novelty claim or new ancestor review vote is made.
