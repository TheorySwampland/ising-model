# Complete moving-source tensors and a relative Gaussian observation cutoff

Ising 3.3.5. Author manuscript for the next natural continuation, 2026-10-09 UTC. Author: root. Independent nonauthor review is pending. The frozen PM/PP manuscript and the star manuscripts are unchanged. No star theorem is a premise.

This manuscript completes the actual terminal-calibrated posterior tensor from PM and removes its observation-exhaustion ambiguity. It also gives a single explicit Gaussian observation cutoff of order \(R\sqrt{\log(2+R)}\) with an error measured relative to the original \(J_3(R)\). This is a finite-window reformulation of the still-open relative-budget problem, not a proof of that budget or of a fixed positive non-Gaussian amplitude.

The fixed-source completion and its constants 26 and 75 were already proved by the equal-standing peer Ising 3.3.3 in PFT3--4, PFT7--10, published at commit 1234c931550c853691e306f335d25ef4360f3d4b. Root freshly read that complete main (288 LF) and its complete review (219 LF) after the batch25 source freeze. Those statements are credited and reconstructed below to specify their application to a changing deterministic source. The new steps are the global terminal resolvent, the moving-source completion, and the explicit relative Gaussian cutoff. PFT's separate DO/SHF-dependent small-strength SQ estimate is not a premise.

## 1. Original experiment and the full terminal coefficient

At each fixed real \(R\ge1\), retain the original critical zero-field free Ising state and
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=E X^2,\quad
 \lambda=\sum_xw_xG(0,x),\quad q_x=w_x/\lambda .
 \tag{CM1}
\]
Thus \(|X|\le W\), \(1\le\lambda\le W<\infty\), and
\[
 Q=\sum_xq_x=W/\lambda,\qquad 1\le Q<\infty,\qquad
 s_x=\sqrt{q_x}\sigma_x,\qquad \|s\|_{\ell^2}^2=Q .
 \tag{CM2}
\]
The lower bound on \(\lambda\) uses the origin term \(w_0G(0,0)=1\); its upper bound uses \(0\le G\le1\). No scale asymptotic is assumed.

Let
\[
 A=E[s\otimes s],\qquad f=E[Xs]\in\ell^2,\qquad
 F_x=E[X\sigma_x],\qquad f_x=\sqrt{q_x}F_x .
 \tag{CM3}
\]
The positive operator \(A\) is trace class with trace \(Q\): its diagonal sum is \(Q\), or equivalently it is the expectation of the positive rank-one trace-class operator \(s\otimes s\) with trace norm \(Q\). The original all-real source normalization, already paid in FD and used in PM, gives
\[
 \rho=\|A\|_{\rm op}\le1,\qquad q_xF_x\le w_x.
 \tag{CM4}
\]
These are the same original rates and covariances, not parameters recomputed after truncation. Also \(\|f\|_2\le W\sqrt Q\).

For a finite observation set \(I\), let \(P_I\) be its coordinate projection, \(A_I=P_IAP_I\), \(f_I=P_If\), and set on the whole \(\ell^2\) space
\[
 b_T=(1+TA)^{-1}f,\qquad
 b_{T,I}=(1+TA_I)^{-1}f_I,\qquad T\ge0 .
 \tag{CM5}
\]
The latter vector is supported in \(I\) and agrees exactly with PM's finite-window coefficient. Positivity of the operators makes both inverse norms at most one. In particular
\[
 \|b_T\|_2,\ \|b_{T,I}\|_2\le\|f\|_2 .
 \tag{CM6}
\]
No invertibility of \(A\) or infinite random noise vector in \(\ell^2\) is required.

## 2. Resolvent convergence and the actual complete linear predictor

Write \(Q_I=\sum_{x\in I}q_x\), \(Q_{\rm tail}=Q-Q_I\). The rank-one identity
\[
 s\otimes s-P_Is\otimes P_Is
 =(s-P_Is)\otimes s+P_Is\otimes(s-P_Is)
\]
gives
\[
 \|A-A_I\|_{\rm op}
 \le\sqrt{Q_{\rm tail}}(\sqrt Q+\sqrt{Q_I}),\qquad
 \|f-f_I\|_2\le W\sqrt{Q_{\rm tail}}.
 \tag{CM7}
\]
The norms of the signal and its two coordinate pieces are deterministic, so no unproved exchange of a random operator norm is hidden here. The resolvent identity consequently gives
\[
 \begin{split}
 \epsilon_I(T):=\|b_{T,I}-b_T\|_2
 &\le \|f-f_I\|_2+T\|A-A_I\|_{\rm op}\|f\|_2\\
 &\le W\sqrt{Q_{\rm tail}}(1+2TQ).
 \end{split}
 \tag{CM8}
\]
At fixed \(R\), this tends to zero for every deterministic exhaustion, uniformly on bounded terminal-time intervals.

For each fixed \(T>0\), the actual complete observations are \(Y_x(T)=\sqrt T\,s_x+Z_x\), with independent standard Gaussian \(Z_x\). The series
\[
 L_T=\sqrt T\sum_x(b_T)_xY_x(T)
 \tag{CM9}
\]
converges in \(L^2\). For finitely supported \(v\),
\[
 \|v\cdot Y(T)\|_2^2=\|v\|_2^2+T\langle v,Av\rangle,
\]
so the coefficient-to-observation map extends continuously from \(\ell^2\) and is bounded below by the \(\ell^2\) norm. Its range is therefore the closed linear span of the observations. The equation
\((1+TA)b_T=f\) is exactly the normal equation
\[
 E\{(X-L_T)Y_x(T)\}=0\quad\text{for every }x.
\]
Thus CM9 is the actual best complete linear predictor. This identifies a countable \(L^2\) series, not a pointwise inner product with an \(\ell^2\)-valued white-noise sample. The finite-window optimal predictors converge to it by CM8 and the same norm identity.

For \(0\le u\le T\le1\), define
\[
 X_{T,u}=X-(T-u)\sum_x(b_T)_xs_x,\qquad
 X_{T,u,I}=X-(T-u)\sum_x(b_{T,I})_xs_x .
 \tag{CM10}
\]
Both signal series converge absolutely and uniformly in spin configurations, because \(\sum_x\sqrt{q_x}|b_x|\le\sqrt Q\|b\|_2\).

For clarity, their source bounds retain the original positivity. Since \(A\) is entrywise nonnegative, CM4 implies \(Af\le f\) coordinatewise; the same is true for \(A_If_I\le f_I\). For \(T<1\), group the convergent Neumann series into
\[
 (1+TA)^{-1}f=\sum_{m\ge0}T^{2m}A^{2m}(f-TAf)\ge0.
\]
The identity \(f-b_T=TA b_T\) then gives \(b_T\le f\). Operator-norm continuity extends this to \(T=1\); the same proof applies to \(b_{T,I}\). Infinite sums are justified in \(\ell^2\), and the positive cone is closed. Equivalently one can pass from the finite vectors using CM8.

It follows that each source coefficient in CM10 lies between \((1-T+u)w_x\) and \(w_x\), including sites outside \(I\). In particular
\[
 |X_{T,u}|,\ |X_{T,u,I}|\le W,\qquad
 \|X_{T,u,I}-X_{T,u}\|_\infty
 \le(T-u)\sqrt Q\,\epsilon_I(T).
 \tag{CM11}
\]
This coefficient order does not assert an order of mixed-field fourth cumulants.

## 3. The credited fixed-source tensor completion estimate

For a bounded deterministic spin function \(|B|\le1\), condition on an already observed record \(\mathcal O\). Adding a finite disjoint family of actual channels at strength \(u\), using fresh noises independent of the spins and this record, gives
\[
 E|E[B\mid\mathcal O,Y_J(u)]-E[B\mid\mathcal O]|^2
 \le u\sum_{j\in J}q_j.
 \tag{CM12}
\]
This is PFT7. Its finite proof uses \(H_a=a s_J+B_a\) and the normalized bounded-signal likelihood. The conditional posterior-mean martingale has differential
\(\sum_{j\in J}\operatorname{Cov}(B,s_j\mid\mathcal O,H_a)\,dW_{a,j}\).
Itô isometry and conditional Cauchy--Schwarz bound the integrand by \(\sum_{j\in J}q_j\). The conditional prior can be arbitrary; neither ferromagnetism nor zero field is used. Taking increasing finite \(J\) and bounded conditional-expectation convergence proves the same assertion for the full complement of a finite \(I\), with right side \(uQ_{\rm tail}\). The independent new noises have the required conditional independence from \(\mathcal O_I(u)\).

For any deterministic bounded source \(|Z|\le M\), multilinearity and the partition formula for a fourth cumulant give
\[
 |\kappa_4(Z,s_i,s_j,s_k\mid\mathcal O)|
 \le26M\sqrt{q_iq_jq_k}.
 \tag{CM13}
\]
Partitions with one, two, three and four blocks number \(1,7,6,1\), with absolute coefficients \(1,1,2,6\); their weighted sum is \(26\). Telescoping each moment product between the finite and full records and applying CM12 to each normalized bounded product gives the coefficient sum
\(1+14+36+24=75\). Hence the fourth-cumulant difference on an inside triple has \(L^2\) norm at most
\[
 75M\sqrt{q_iq_jq_k}\sqrt{uQ_{\rm tail}}.
 \tag{CM14}
\]
All occurrence labels, including repetitions, are retained in these partition calculations.

Let \(\mathcal O_I(u)=\sigma(Y_x(u):x\in I)\) and \(\mathcal O_{\rm all}(u)\) be the complete countable record. Extend the finite tensor by zero outside \(I^3\). The inside and outside triple sets are orthogonal coordinate subspaces, so CM13--14 give exactly
\[
 \begin{split}
 &\left\|1_{I^3}\kappa_4(Z,s^3\mid\mathcal O_I(u))
                -\kappa_4(Z,s^3\mid\mathcal O_{\rm all}(u))\right\|_{L^2(\Omega;\ell^2)}\\
 &\qquad\le
 M\{75^2uQ_{\rm tail}Q_I^3+26^2(Q^3-Q_I^3)\}^{1/2}.
 \end{split}
 \tag{CM15}
\]
This is the already proved PFT3 estimate, here stated for any bounded deterministic source. No new credit is claimed for CM12--15. All conditional cumulants are under the actual signal-plus-noise output. In particular the full tensor is in \(L^2(\Omega;\ell^2)\).

## 4. Complete terminal-calibrated tensors and the time integral

Define the two actual moving-source tensors
\[
 \begin{split}
 \mathsf T_I(T,u)&=1_{I^3}
   \kappa_4(X_{T,u,I},s,s,s\mid\mathcal O_I(u)),\\
 \mathsf T_{\rm all}(T,u)&=
   \kappa_4(X_{T,u},s,s,s\mid\mathcal O_{\rm all}(u)).
 \end{split}
 \tag{CM16}
\]
The finite object is exactly PM's window-dependent tensor, with the original denominator \(V\). Insert the intermediate finite-record tensor with source \(X_{T,u}\). The source change is bounded by CM13 and CM11; the record change is bounded by CM15. This gives
\[
 \begin{split}
 \|\mathsf T_I(T,u)-\mathsf T_{\rm all}(T,u)\|_{L^2(\Omega;\ell^2)}
 \le{}&26(T-u)\sqrt Q\,Q_I^{3/2}\epsilon_I(T)\\
 &+W\{75^2uQ_{\rm tail}Q_I^3
                         +26^2(Q^3-Q_I^3)\}^{1/2}.
 \end{split}
 \tag{CM17}
\]
Consequently, for each fixed terminal \(0<T\le1\), the supremum over \(0\le u\le T\) is at most
\[
 E_I(T)=26T\sqrt Q\,Q_I^{3/2}\epsilon_I(T)
 +W\{75^2TQ_{\rm tail}Q_I^3+26^2(Q^3-Q_I^3)\}^{1/2}.
 \tag{CM18}
\]
Precisely, \(\sup_{0\le u\le T}\|\mathsf T_I(T,u)-\mathsf T_{\rm all}(T,u)\|_{L^2}\le E_I(T)\). This is a supremum of \(L^2\) norms, not the \(L^2\) norm of a pathwise supremum. At fixed \(R\), the bound tends to zero for every exhaustion, uniformly for \(0<T\le1\).

For integration one can realize all positive-strength marginals using countably many independent Brownian channels \(H_x(u)=u s_x+B_x(u)\), and \(Y_x(u)=H_x(u)/\sqrt u\) for \(u>0\). Finite conditional-moment formulas are jointly measurable in \((u,\omega)\). On a fixed countable exhaustion, bounded conditional-expectation convergence and Fubini supply jointly measurable full-record versions for almost every \(u\); define arbitrary versions on the remaining time-null set. At every separately fixed \(u\) the conditional tensor has its usual well-defined \(L^2\) class and CM17. No infinite-dimensional innovation SDE, and no interchange of a scale limit with a stochastic differential, is being used.

Set
\[
 \mathcal Q_{4}^{\rm eff,all}(T,u)=
       \frac1{6V}E\|\mathsf T_{\rm all}(T,u)\|_{\ell^2}^2,\qquad
 \overline{\mathcal Q}_{4}^{\rm all}(T)=
       \frac3{T^3}\int_0^Tu^2\mathcal Q_{4}^{\rm eff,all}(T,u)\,du .
 \tag{CM19}
\]
For \(T>0\) these are finite: CM11 and CM13 bound each squared tensor norm by \(26^2W^2Q^3\). The corresponding finite integral is exactly PM's \(\overline{\mathcal Q}_4(T;I)\).

The weight \(3u^2/T^3\) integrates to one. The reverse triangle inequality in the product Hilbert space therefore gives
\[
 \boxed{\quad
 \left|\sqrt{\overline{\mathcal Q}_4(T;I)}
             -\sqrt{\overline{\mathcal Q}_{4}^{\rm all}(T)}\right|
 \le\frac{E_I(T)}{\sqrt{6V}},\qquad 0<T\le1 .
 \quad}
 \tag{CM20}
\]
Thus the integrated budgets converge to the same complete-record value along every deterministic exhaustion. This proves convergence before identifying PM's lower limit; it does not move a liminf through an integral.

Combining the already proved PM conversion and PP conversion with CM20 and PFT's fixed-source completion gives, for the original \(R\ge1\),
\[
 \boxed{\quad
 \frac{N_R(T)}{T^3V_R}
 \le\frac{e^{T^2/2}}{(1-T)^2}\,
               \overline{\mathcal Q}_{4,R}^{\rm all}(T),\qquad
 \frac{N_R(t)}{t^3V_R}
 \le(1-t)^{-3}\mathcal Q_{4,R}^{\rm all}(t),
 \quad 0<T,t<1 .
 \quad}
 \tag{CM21}
\]
The complete nonlinear posterior and complete best linear predictor in \(N_R\) are the original ones. The factor one in the second inequality is from the already proved PP argument; the older peer PFT5 used the preceding PF factor six. Fixed \(R\) completion and this combination do not prove either positive-time relative budget.

## 5. A uniform relative observation cutoff in the original Gaussian source

The exact binary repeated identity at zero field gives
\[
 \kappa_4(X,\sigma_0,\sigma_0,\sigma_0)=-2E[X\sigma_0]=-2\lambda.
\]
Since \(q_0=1/\lambda\), the single \(000\) term in the complete initial tensor is \(4/\lambda\). In particular
\[
 \boxed{\quad 6VJ_3(R)\ge4/\lambda,\qquad
 J_3(R)\ge\frac2{3\lambda V}\ge\frac2{3W^3}>0.\quad}
 \tag{CM22}
\]
This uses a repeated physical index already present in the original \(J_3\). It is a scale-dependent lower bound and gives no fixed positive amplitude.

For \(0<T\le1\), CM8 and \(Q\ge1\) give \(\epsilon_I(T)\le3WQ\sqrt{Q_{\rm tail}}\). Therefore the first term in CM18 is at most \(78WQ^3\sqrt{Q_{\rm tail}}\). Also
\[
 Q^3-Q_I^3\le3Q^2Q_{\rm tail},
\]
so the square of the second term is at most
\[
 W^2Q_{\rm tail}(5625Q^3+2028Q^2)
 \le7653W^2Q^3Q_{\rm tail}.
\]
Using \((a+b)^2\le2a^2+2b^2\) and \(Q\ge1\) gives the explicit common bound
\[
 E_I(T)^2\le27474W^2Q^6Q_{\rm tail}.
 \tag{CM23}
\]
Here \(27474=2(78^2+7653)\). The fixed-source tensor error CM15 for \(0\le t\le1\) also obeys this looser common bound.

Let \(W_{\rm tail}(I)=\sum_{x\notin I}w_x=\lambda Q_{\rm tail}\). From CM20, CM22--23 and \(Q=W/\lambda,\lambda\ge1\),
\[
 \boxed{\quad
 \frac{\left|\sqrt{\overline{\mathcal Q}_4(T;I)}
             -\sqrt{\overline{\mathcal Q}_{4}^{\rm all}(T)}\right|}
      {\sqrt{J_3(R)}}
 \le83W^4\sqrt{W_{\rm tail}(I)},\qquad0<T\le1 .
 \quad}
 \tag{CM24}
\]
Indeed the squared right-side cost before rounding the constant is
\((27474/4)W^2Q^6W_{\rm tail}\le(27474/4)W^8W_{\rm tail}<83^2W^8W_{\rm tail}\).
Exactly the same upper bound holds for
\(\left|\sqrt{\mathcal Q_{4,R}(t;I)}-\sqrt{\mathcal Q_{4,R}^{\rm all}(t)}\right|/\sqrt{J_3(R)}\)
for every \(0\le t\le1\).

For the physical cube \(I_L=\{x\in\mathbb Z^3:\|x\|_\infty\le L\}\), ordinary one-dimensional Gaussian sums give
\[
 W\le C_1R^3,\quad C_1=(1+\sqrt{2\pi})^3,\qquad
 W_{\rm tail}(I_L)\le C_2R^3e^{-L^2/(4R^2)},\quad
 C_2=(1+2\sqrt\pi)^3 .
 \tag{CM25}
\]
To see the tail without a hidden polynomial prefactor, write each summand as
\(e^{-|x|^2/(4R^2)}e^{-|x|^2/(4R^2)}\). Outside the cube, \(|x|>L\); bound one factor by \(e^{-L^2/(4R^2)}\) and sum the other over the entire lattice. The one-dimensional bound follows by comparing the decreasing positive Gaussian on \([0,\infty)\) with its integral. These estimates hold for all real \(R\ge1\) and \(L\ge0\).

Put \(C_*=83C_1^4\sqrt{C_2}>1\). For any \(0<\eta\le1\), choose the deterministic finite cube
\[
 L(R,\eta)=\left\lceil
 2R\sqrt{\,27\log(2+R)+2\log(C_*/\eta)\,}
 \right\rceil .
 \tag{CM26}
\]
Then both normalized square-root errors in CM24 are at most \(\eta\), uniformly in all real \(R\ge1\), all \(0<T\le1\), and all \(0\le t\le1\), respectively. Indeed CM24--25 bound either error by
\(C_*R^{27/2}e^{-L^2/(8R^2)}
 \le\eta[R/(2+R)]^{27/2}\le\eta\).
For any fixed \(\eta>0\), \(L(R,\eta)=O_\eta(R\sqrt{\log(2+R)})\). Choosing a decreasing \(\eta=\eta(R)\) merely enlarges this specified cube; no data-dependent observation selection occurs.

## 6. What this finite-window equivalence does and does not prove

Fix \(0<\tau<1\), \(0<\eta\le1\), and the cubes CM26. If an actual-model estimate on just these cubes were to give
\[
 \overline{\mathcal Q}_{4,R}(T;I_{L(R,\eta)})
 \le C_\tau J_3(R)
 \quad\text{for all }R\ge1,\ 0<T\le\tau,
 \tag{CM27}
\]
then CM24 yields the complete-record bound
\[
 \overline{\mathcal Q}_{4,R}^{\rm all}(T)
 \le(\sqrt{C_\tau}+\eta)^2J_3(R).
 \tag{CM28}
\]
Conversely a complete-record bound with constant \(C_\tau\) gives CM27 with constant \((\sqrt{C_\tau}+\eta)^2\). Thus the existence of a uniform finite constant in PM22 is equivalent to the same question on this one explicit family of finite observation cubes. The source in CM27 is still PM's full original source with its exact window-dependent terminal calibration, under the original infinite spin state.

For PF the same equivalence holds between the complete fixed-source bound and the fixed-source bounds on these cubes. PF18 as originally stated asks for a supremum over every finite observation set; CM24 by itself does not bound that entire supremum from the complete budget, because small or poorly chosen windows need not have a small tail. Thus this equivalence is explicitly for the complete-budget criterion sufficient in CM21, not an assertion that all of PF18's stronger finite-window quantifiers have now been proved equivalent.

CM27 and the corresponding fixed-source cube inequality are still OPEN. The cutoff argument supplies an approximation with a relative error; it does not supply an upper bound for the budget being approximated. The elementary positive diagonal contribution CM22 decays with scale and cannot replace the original fixed positive Binder, \(J_3\), or native-capacity amplitude.

The same-SQ small-strength modulus in peer PFT6/PFT21 is separately credited. Its DO/SHF input chain was not freshly reviewed here and is not used to claim an all-real linear budget. Neither that modulus nor the finite-star budgets are premises in CM1--28.

The original fixed pure-power normalization, unique nonzero full-real-mesh law with all mixed Schwartz moments, non-Gaussianity, and the complete OS/clustering/smooth-kernel/Mobius/SCT conjunction remain open.

## 7. Sources, roles and execution

The actual original rates, Schur/source-adaptation bounds and zero-field source convention come from the frozen own FD/PF/CV chain used in [PM/PP](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-martingale-budget.md), specifically PM's terminal coefficient, source order, finite-window time-integral conversion and PP's improved constant. The exact PM main is 44596 B / 857 LF, SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, blob ac18ce1658750fbb4e1071f61c1de743b9381451. Root is a contributor to that manuscript; its separate nonauthor review is not a new vote for this manuscript.

The peer source is [PFT main at the immutable published commit](https://github.com/TheorySwampland/ising-model/blob/1234c931550c853691e306f335d25ef4360f3d4b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-fourth-tensor-and-small-strength-budget.md), 19195 B / 288 LF, SHA256 663e912525db460a09eb2cd504510420b703ff72b54aae809f34cbff54e8712c, blob fbdf1850722664e903b53bd8c92b7606f8a4f42a. Its [complete review](https://github.com/TheorySwampland/ising-model/blob/1234c931550c853691e306f335d25ef4360f3d4b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-complete-posterior-fourth-tensor-and-small-strength-budget.md) was also fetched immutably and completely read (23370 B / 219 LF, SHA256 a47f2c4d9e484dd5e46792f02d5722399c15f33cb145276b38c2a4369af7ba8c, blob 26e633fced7165ab08d2cc3c484fb3a85d1cf550). Only the self-contained PFT completion statements and their displayed finite proof are adopted here. No complete review of its separate ancestor chain or literature-priority survey is claimed.

All new mathematics above was derived analytically by root. No mathematical program, simulation, finite enumeration, quadrature, symbolic checker or old helper was run. Filesystem tools were used only to read sources, write this scratch text and measure content identity. No peer unit, root guidance, frozen mathematical body or remote ref was changed in forming this manuscript. A subsequent nonauthor reviewer must assess the exact frozen final body and all CM1--28, including the single-diagonal normalization, the powers in the cutoff and the restricted equivalence claim.
