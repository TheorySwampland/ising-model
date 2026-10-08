# A Binder-sensitive complete degree-five budget and compatible strengths

Ising 3.3.1. Author: survey_early, 2026-10-08. This is a composition of established finite projection and spatial budgets with the current AS strength-transfer derivation. It leaves every frozen input unchanged and is submitted for a complete non-author review.

Peer 3.3.3 already proved the complete fifth Schur step QF29 and its original full-mask quintic upper theorem at c70adc7864f29793bc1c3332f1f6aed7d625c2b2. FI4 already gives the exact H35 correction bound. The contribution here is a Binder-sensitive estimate on the specified BR scale set, with the five FS sampling terms kept separately, its compatible small-strength consequence, and the exact scope of what strength transfer does and does not improve. No first-quintic or positive-amplitude claim is made.

## 1. Actual model, target, scale set and unchanged observation law

Use the prescribed infinite-volume zero-field critical free nearest-neighbor Ising state on Z^3. All correlations below are its actual G(x)=E sigma_0 sigma_x. Let
\[
 \begin{split}
 g_N(x)&=e^{-|x|_2^2/(2N^2)},&
 W_N&=\sum_xg_N(x),\\
 \lambda_N&=\sum_xg_N(x)G(x),&
 L_N&=W_N/\lambda_N,\\
 \pi_x(a)&=\frac{a g_N(x)/\lambda_N}{1+a g_N(x)/\lambda_N}.
 \end{split}
 \tag{CQ1}
\]
The observed set B has these independent inclusion probabilities and is independent of the spins. All absent-site flags are retained. No mask is pruned. At fixed N and a>0, B is finite almost surely.

The target profile f is either g(x)=exp(-|x|_2^2/2), or any fixed nonzero nonnegative f in C_c^infinity(R^3). Put
\[
 X_{f,N}=\sum_x f(x/N)\sigma_x,\qquad
 V_{f,N}=E X_{f,N}^2,\qquad
 \delta_{f,N}=\frac{-\kappa_4(X_{f,N})}{2V_{f,N}^2}.
 \tag{CQ2}
\]
The compact target does not replace the Gaussian observation profile or lambda_N. For all sufficiently large N, V_f>0 and 0<delta_f<=1. Although the finite FS direct estimate permits any deterministic nonnegative summable source, the Binder comparison used below is asserted only for these fixed profiles.

Let H be exactly the BR2 endpoint scale set: for
H_n=sum_(k=0)^n (k+2)G(k e_1), one fixed finite C_H satisfies
H_m/H_N<=C_H sqrt(m/N) for every 1<=m<=N and N in H. The already proved BR geometry gives
\[
 W_N\asymp N^3,\qquad
 cN^{3/2}\le\lambda_N\le CN^2,\qquad L_N\ge cN .
 \tag{CQ3}
\]
This set is unbounded. It is not identified with the different UB susceptibility record set. Its intersection with an arbitrary prescribed defect-vanishing branch is not asserted.

For each realized B, use the complete ordinary spin-L2 projections P_(<=k,B), with arbitrary mask-dependent optimizing coefficients. Define
\[
 \begin{split}
 \Delta_{3,B}^f&=\|P_{\le3,B}X_f\|^2-\|P_{\le1,B}X_f\|^2,\\
 \Delta_{5,B}^f&=\|P_{\le5,B}X_f\|^2-\|P_{\le3,B}X_f\|^2,\\
 \mathcal T_5^f(N,a)&=E_a[\Delta_{3,B}^f+\Delta_{5,B}^f].
 \end{split}
 \tag{CQ4}
\]
Spin flip makes even degrees irrelevant for this odd target. Every mask satisfies
0<=Delta_3+Delta_5<=V_f. Thus T_5 is the full degree-at-most-five gain over the full linear predictor, not a selected fifth trial or a fifth-only coefficient sum.

## 2. The exact finite projection bound and one exceptional-mask cost

Let the original good event G(B) be the same as FS/BR/AS: every off-diagonal row of G_infinity restricted to B is at most the fixed q_0<1. Its rule is independent of a. In a finite free box containing the fixed observations, the same original good event implies the finite covariance row bound.

In FS notation, after complete linear projection write
t_5(S)=kappa_6(X_f-P_(<=1,B)X_f,sigma_S), with S an unordered distinct five-set. Let h_5=H_35^T S_3^(-1)r_3. The complete fifth response is r_5=t_5-h_5; its Gram is the ordinary top-degree Schur complement after eliminating every degree below five. DS gives that Gram >=c_*^5 I, with c_*=2^(-7)exp(-12 beta_c). Consequently
\[
 \Delta_{5,B}^f
 \le 2c_*^{-5}\left[\sum_{|S|=5}|t_5(S)|^2
                         +\|h_{5,B}^f\|^2\right].
 \tag{CQ5}
\]
This is exactly the credited QF28--QF29 / FS6 and FS18 projection step; neither the actual cubic correction nor repeated formal cumulant labels are discarded.

Define D_5^f(N,a)=E_a[1_good sum_S |t_5(S)|^2] and
C_5^f(N,a)=E_a[1_good ||h_5||^2]. Split the whole increment CQ4 into good and bad masks before applying CQ5. Then
\[
 \boxed{\quad
 \mathcal T_5^f(N,a)\le
 V_f P_a(\mathsf G^c)
 +E_a[\mathbf1_{\mathsf G}\Delta_{3,B}^f]
 +2c_*^{-5}\{D_5^f(N,a)+C_5^f(N,a)\}.
 \quad}
 \tag{CQ6}
\]
Only the first term charges bad masks at strength a. In particular no separate bad-mask costs are added for the cubic and fifth layers. This is the same complete-mask accounting as QF30.

## 3. All-strength substitution with every sampling term retained

Set
\[
 \begin{split}
 \varepsilon_{f,N}&=\delta_{f,N}^{2/3}+N^{-1},\\
 \mathfrak k_{f,N}(a)
 &=(1+a^2)\delta_{f,N}^{2/3}
                  +a/L_N+(N/\lambda_N)^2,\\
 \mathfrak d_N(a)
 &=a^5+\frac{a^4N}{\lambda_N}
       +\frac{a^3N^2}{\lambda_N^2}
       +\frac{a^3\log(2+N)}{\lambda_N}
       +\frac{a^2}{\lambda_N}.
 \end{split}
 \tag{CQ7}
\]
For the original profile class and the same full mask the adopted inputs give:

- BR17: E_a[1_good Delta_3]/V_f<=C_f a^3 mathfrak k_(f,N)(a).
- FS17: D_5^f(N,a)/V_f<=C mathfrak d_N(a). This holds for every deterministic nonnegative summable spin-linear target, with its own unchanged variance; it therefore includes both targets in CQ2.
- FB11 recomputed on the BR scales as BR18: P_a(bad)<=C a^3 N^(-1), uniformly for all sufficiently large N in H and 0<a<=a_0.
- AS21, using the already established FI4 same-mask correction and exact rational-odds transfer: with b=a+L_N^(-1),
  C_5^f(N,a)/V_f<=C_f a^5 b^(-2) epsilon_(f,N).

For the last input, choose the common model strength cap a_0<=1, restrict 0<a<=a_0/2, and increase the common spatial threshold until L_N^(-1)<=a_0/2. Then b<=a_0. This threshold is independent of a. The full cubic upper bound at the auxiliary strength b is used only as an upper bound inside the correction estimate; it is not another charge of the original strength-a bad event.

Substitution into CQ6 proves the complete all-strength theorem:
\[
 \boxed{\quad
 \frac{\mathcal T_5^f(N,a)}{V_{f,N}}
 \le C_f\left[
      \mathfrak d_N(a)
      +a^3\mathfrak k_{f,N}(a)
      +\frac{a^5}{(a+L_N^{-1})^2}\varepsilon_{f,N}
      +a^3N^{-1}\right],
 \quad N\in\mathcal H,\ N\ge N_f,\quad0<a\le a_0/2.
 \quad}
 \tag{CQ8}
\]
No lower strength cutoff is imposed. All constants and N_f are independent of a. The five terms in mathfrak d_N are genuine FS distinct-vertex walk strata; the smaller powers of a have not been removed by declaring repeated vertices independently observed.

Using CQ3 and a<=a_0<=1 gives mathfrak k_(f,N)(a)<=C epsilon_(f,N). A convenient normalized consequence, still for every permitted positive a, is
\[
 \boxed{\begin{split}
 \frac{\mathcal T_5^f(N,a)}{a^5V_{f,N}}
 \le C_f\bigg[
  &1+\frac{N}{a\lambda_N}
       +\left(\frac{N}{a\lambda_N}\right)^2
       +\frac{\log(2+N)}{a^2\lambda_N}
       +\frac1{a^3\lambda_N}\\
  &+\frac{\varepsilon_{f,N}}{a^2}
       +\frac{\varepsilon_{f,N}}{(a+L_N^{-1})^2}
 \bigg].
 \end{split}}
 \tag{CQ9}
\]
The single a^3 N^(-1) bad cost in CQ8 has been absorbed into the displayed epsilon/a^2 term, rather than omitted. An equally useful coarser consequence is
\[
 \frac{\mathcal T_5^f(N,a)}{a^3V_{f,N}}
 \le C_f\left[a^2+\delta_{f,N}^{2/3}
                       +N^{-1}+\frac1{a\lambda_N}\right].
 \tag{CQ10}
\]
To check CQ10 directly, multiply CQ9 by a^2. The term aN/lambda is at most a^2+(N/lambda)^2 by 2xy<=x^2+y^2; CQ3 bounds the latter by C/N. Also log(2+N)/lambda<=C/N, and a^2/(a+L_N^(-1))^2<=1. The surviving very-small-strength collision term is 1/(a lambda_N); no uniform vanishing at a approaching zero without a schedule is asserted.

## 4. A compatible defect-dependent strength schedule

Consider any sequence N_j in H tending to infinity for which delta_(f,N_j) tends to zero. This is a conditional sequence premise, not a claim that every vanishing-defect branch intersects H. Put
\[
 a_j=\varepsilon_{f,N_j}^{1/4}.
 \tag{CQ11}
\]
Then a_j tends to zero, so it eventually lies in (0,a_0/2]. Moreover epsilon>=N^(-1) gives a_j>=N_j^(-1/4), while CQ3 gives lambda>=cN^(3/2). All quantities remain those of the same original target and Gaussian-profile mask.

In CQ9 the two defect terms are at most epsilon^(1/2), because b>=a. The four nonconstant direct terms are respectively bounded by
\[
 \frac{N}{a\lambda}\le CN^{-1/4},\quad
 \left(\frac{N}{a\lambda}\right)^2\le CN^{-1/2},\quad
 \frac{\log(2+N)}{a^2\lambda}\le C\frac{\log(2+N)}N,\quad
 \frac1{a^3\lambda}\le CN^{-3/4}.
\]
Thus CQ9 proves
\[
 \boxed{\quad
 \mathcal T_5^f(N_j,a_j)\le C_f a_j^5 V_{f,N_j}
 \quad\text{eventually},\qquad
 \frac{\mathcal T_5^f(N_j,a_j)}{a_j^3V_{f,N_j}}\longrightarrow0 .
 \quad}
 \tag{CQ12}
\]
More explicitly, the first normalized ratio in CQ9 is bounded by C_f times
1+epsilon^(1/2)+N^(-1/4)+N^(-1/2)+log(2+N)/N+N^(-3/4).
The leading constant term comes from the direct six-point response. No o(a^5 V) conclusion is obtained, and no lower bound on that leading term is asserted.

The schedule is a deterministic function of the actual scalar Binder defect. It is a theorem about this choice of observation strength, not an implementable estimate of an unknown defect from one observed sample.

## 5. Fixed strength first, and the exact role of the tilt

Along the same N_j sequence, fix any a in (0,a_0/2] before taking j to infinity. All nonconstant direct terms in CQ9 vanish, as do its two epsilon terms. The constant C_f is independent of this fixed a. Therefore
\[
 \boxed{\quad
 \limsup_{j\to\infty}
 \frac{\mathcal T_5^f(N_j,a)}{a^5V_{f,N_j}}\le C_f,
 \qquad
 \lim_{a\downarrow0}\limsup_{j\to\infty}
 \frac{\mathcal T_5^f(N_j,a)}{a^3V_{f,N_j}}=0 .
 \quad}
 \tag{CQ13}
\]
This order of limits is part of the statement. It does not exchange limsup in N with a supremum over strengths approaching zero, nor assert a single O(a^5 V) rate for all large N and every a without the terms in CQ9.

The exact strength tilt has a genuine but specific role. It improves the isolated full cubic-regression correction from C a^3 epsilon to C a^5 epsilon/(a+L^(-1))^2. For the complete fifth increment alone, CQ5 likewise gives the bound obtained from CQ8 after dropping the a^3 mathfrak k term while retaining the once-only a^3/N exceptional cost.

However, T_5 also contains the actual cubic gain. Its budget already supplies epsilon/a^2 in CQ9, which dominates epsilon/(a+L^(-1))^2. Consequently the final coarse total bound CQ10 and the existence of the schedule CQ12 can also be obtained by combining FI4 at the same strength with the Binder-sensitive cubic theorem. They must not be advertised as a consequence uniquely unlocked by the strength tilt. The useful total-degree advance over the displayed all-real QF1 bound is the inserted Binder-sensitive BR estimate on H, with its exact normalization and explicit strength/scale dependence. The tilt preserves the sharper separation of the fifth correction inside CQ8.

## 6. Limits, source attribution and remaining original question

Begin with finite source and observation restrictions inside a finite free outer box. Every projection and Schur complement uses that one spin law and the same full realized observation set. The original G_infinity, lambda_N, observation probabilities and good-mask rule remain fixed; monotonicity gives G_box<=G_infinity for the finite estimates. No finite free box is assigned the infinite susceptibility lower bound CQ3.

At fixed N and fixed positive a, exhaust the outer boxes through fixed finite moments and positive finite Grams. Then remove the deterministic summable source cutoff; for f compact the source support is already finite at fixed N. Finally increase the observation window under the one countable independent mask. It is finite almost surely and its full polynomial spaces eventually stabilize. CQ4 is bounded by V_f, and AS15 bounds the correction on good masks by K_5 V_f, so these fixed-scale passages require no optimizer coefficient bound. The direct FS walk sums also pass by their nonnegative summable majorants. Only afterward are N and, where stated, a varied as in CQ11 or CQ13.

The finite same-mask step QF29 and FI4 is credited to the already published peer c70 source; its full-mask theorem is not called new here. FS17 supplies the five-term direct budget for any positive summable target. DS supplies the complete fifth quotient, and BR17--BR18 supplies the compact/Gaussian source Binder budget and the original once-only exceptional probability on H. AS21 supplies the additional exact rational-strength transfer. The source manifest binds exact files and states which sections were freshly read; it does not claim a new full audit of every primary paper or of the entire concurrent peer batch.

This bound concerns degree at most five only. It gives no approximation uniform in growing polynomial degree and no full nonlinear-posterior tail. It neither establishes a positive native prediction gain nor transfers augmented-current energy to the different native odd-component law. A positive ordinary-fold connector amplitude Gamma, an endpoint native-capacity lower bound, and the original non-Gaussian conformal-limit obligations O1--O5 remain open.
