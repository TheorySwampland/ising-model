# Gaussian summation of a repeated-index slice and an original response bound

Ising 3.3.5. Development manuscript 33, 2026-10-09 UTC. Authors: complex_strip_author and root. complex_strip_author identified the complete diagonal and repeated-slice Gaussian combinations; root supplied the research direction, checked the stronger slice calculation, and required the comparison with the already proved response estimate. This is author work for a separate complete nonauthor review. The development number does not assign a natural publication batch.

The increment concerns the original critical free Ising state, its original full Gaussian source, and its actual Gaussian observations at every real \(R\ge1\). It combines previously available repeated-label identities and Gaussian comparisons with a new full-slice summation. No complex-field or infrared estimate is needed for the main result. The original non-Gaussian conformal full scaling-limit problem remains **OPEN**.

## 1. Original quantities and the main lower bound

Use the prescribed state \(\mu_{\beta_c}^f\) on \(\mathbb Z^3\). It is the free-boundary limit appearing in the original problem. Its translation and spin-flip symmetries are retained; no critical uniqueness or vanishing-magnetization theorem is used to replace this state. Put
\[
 \begin{gathered}
 G(z)=E[\sigma_0\sigma_z],\qquad
 w_i=e^{-|i|^2/(2R^2)},\qquad
 W_p=\sum_iw_i^p\quad(p>0),\qquad W=W_1,\\
 X=\sum_iw_i\sigma_i,\qquad F_i=E[X\sigma_i],\qquad
 \lambda=F_0=\sum_iw_iG(i),\qquad
 V=EX^2,\qquad q_i=w_i/\lambda .
 \end{gathered}
 \tag{SL1}
\]
All quantities in this manuscript depend on the same \(R\). In particular, neither \(\lambda\) nor \(V\) is recalibrated after restricting observations. The source series converges absolutely and \(|X|\le W\). The previous Gaussian interface gives
\[
 0\le G\le1,\qquad G(0)=1,\qquad
 1\le\lambda\le W<\infty,\qquad
 \lambda w_i\le F_i\le\lambda,\qquad
 0<V\le\lambda W.
 \tag{SL2}
\]
Section 2 states the precise earlier sources and reconstructs the Gaussian comparisons needed here.

For a finite observation set \(I\), and for the complete countable set, respectively, define
\[
 \mathcal T_{0,I}=
 \sum_{(i,j,k)\in I^3}q_iq_jq_k
       \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2,
 \qquad J_I=\frac{\mathcal T_{0,I}}{6V},
\]
\[
 \mathcal T_0=\sum_{(i,j,k)\in(\mathbb Z^3)^3}q_iq_jq_k
       \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2,
 \qquad J=\frac{\mathcal T_0}{6V}.
 \tag{SL3}
\]
These are the same original fourth-square energies as in CV and CM. The indices are ordered physical occurrences, including all coincidences. At zero field, the four-moment formula bounds each absolute cumulant by \(4W\); since \(\sum_iq_i=W/\lambda<\infty\), the complete sum is finite. The previously proved sharper bound \(J\le2/3\) is available but not needed for the lower bound.

Introduce a distinct symbol for the weighted two-point square sum,
\[
 \mathcal B_R=\sum_z w_zG(z)^2.
\]
This is a deterministic zero-field quantity. It is unrelated to the scalar cubic-variance factor \(B_{\rm cub}(t)\) used later. The new complete-slice estimate is
\[
 \boxed{\quad
 \mathcal T_0\ge\frac{4W_5}{\lambda}\mathcal B_R,
 \qquad
 J\ge\frac{2W_5\mathcal B_R}{3\lambda V}.
 \quad}
 \tag{SL4}
\]
Using only the Gaussian sum comparison and Cauchy--Schwarz gives the convenient form
\[
 \boxed{\quad
 J\ge\frac{2W_5}{3W}
        \max\{\lambda^{-2},W^{-1}\}
 \ge\frac{2}{3\,5^{3/2}\,a_R},
 \qquad a_R:=\min\{\lambda^2,W\}.
 \quad}
 \tag{SL5}
\]
In particular \(J>0\) at every finite real scale. The bound depends on the scale; it is not a positive limiting non-Gaussian amplitude.

For every finite \(I\), a simpler bound retaining only the complete diagonal is
\[
 \boxed{\quad
 J_I\ge\frac{2}{3\lambda V}\sum_{i\in I}w_i^5.
 \quad}
 \tag{SL6}
\]
The full source and original denominator are still those of SL1. We do not use the complete convolution summation in SL4 as though it held unchanged after restricting both slice indices to an arbitrary \(I\).

## 2. The earlier Gaussian input and explicit constants

The Gaussian lower comparison is already present in peer Ising 3.3.4 **SR20**, in [shared-root source splitting at the immutable checkpoint](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md), and is adopted in own [RC5](original-component-riesz-capacity.md). It is not a new lemma of this manuscript. Evenness of \(G\), nonnegativity, and the exact Gaussian product give
\[
 \begin{aligned}
 F_i
 &=w_i\sum_zG(z)w_z e^{i\cdot z/R^2}\\
 &=w_i\sum_zG(z)w_z\cosh(i\cdot z/R^2)
 \ge\lambda w_i .
 \end{aligned}
 \tag{SL7}
\]
The first exponential is real: \(i\) is a lattice vertex, not the imaginary unit. Absolute convergence follows from the Gaussian weight and \(|G|\le1\). The upper bound \(F_i\le\lambda\) is the existing positive covariance spectral measure/lattice-Gaussian Fourier argument of FD22, also explicitly credited in SR. It holds in the original translation-invariant state. Summing \(w_iF_i\le\lambda w_i\) proves \(V\le\lambda W\). No lower cosh comparison is being asserted for an arbitrary finite free box or a deleted domain.

The original source-sum comparison is **SR21**, which holds for every pair of positive real radii \(0<r\le R\):
\[
 W_1(r)\ge(r/R)^3W_1(R).
 \tag{SL8}
\]
Here \(W_1(r)=\sum_xe^{-|x|^2/(2r^2)}\). For clarity, its Poisson formula at zero frequency is
\[
 W_1(r)=(2\pi)^{3/2}r^3
       \sum_{k\in\mathbb Z^3}e^{-2\pi^2r^2|k|^2}.
\]
When \(r\le R\), every exponential in this last sum is at least the corresponding one at \(R\). Thus SL8 follows without a pure-power assumption on \(\lambda_R\) or on a covariance. Taking \(r=R/\sqrt p\) proves
\[
 W_p\ge p^{-3/2}W\quad(p\ge1).
 \tag{SL9}
\]
In particular, \(W_5/W\ge5^{-3/2}\) explicitly. The auxiliary radius \(R/\sqrt5\) can be below one; SR21 and the displayed Gaussian formula have positive-real-radius scope, so this does not extend a theorem restricted to \(R\ge1\) beyond its hypotheses.

For the original \(R\ge1\), the ordinary decreasing-Gaussian/integral comparison gives
\[
 W\le(1+\sqrt{2\pi}R)^3\le C_1R^3,
 \qquad C_1=(1+\sqrt{2\pi})^3.
 \tag{SL10}
\]
This is already CM25. Therefore SL5 implies the completely explicit all-real-scale lower bound
\[
 J\ge\frac{2}{3\,5^{3/2}C_1}\,R^{-3}.
 \tag{SL11}
\]
The more informative scale parameter remains \(a_R=\min(\lambda_R^2,W_R)\). No infrared bound, spectral atom removal or asymptotic formula for \(\lambda_R\) has entered SL7--11.

## 3. The old repeated identity and its full Gaussian summation

The repeated identity itself is already explicit in own [NL6 and its accompanying discussion](three-pin-native-link.md), with \(U_X=-\kappa_4(X,\cdot,\cdot,\cdot)\). It also occurs in the specialized zero-field star formulas SW15. No new identity or switching theorem is claimed here.

It can be checked directly in the original state. Its spin-flip symmetry gives zero means for \(X\) and each spin; \(\sigma_i^2=1\). The four-moment decomposition hence gives
\[
 \begin{aligned}
 \kappa_4(X,\sigma_i,\sigma_i,\sigma_k)
 &=E[X\sigma_k]
   -2E[X\sigma_i]E[\sigma_i\sigma_k]
   -E[X\sigma_k]E[\sigma_i^2]\\
 &=-2F_iG(i-k).
 \end{aligned}
 \tag{SL12}
\]
This includes \(k=i\), where it reduces to \(-2F_i\). It needs only the specified symmetric free state, not a choice of an extremal state or a separate critical magnetization theorem. The bounded source permits this moment calculation directly; no infinite current law is introduced.

For each finite \(I\), the map \((i,k)\mapsto(i,i,k)\) is one-to-one into \(I^3\). Keeping that single ordered slice in SL3 gives
\[
 \mathcal T_{0,I}
 \ge4\sum_{i,k\in I}q_i^2q_kF_i^2G(i-k)^2
 \ge\frac4\lambda
       \sum_{i,k\in I}w_i^4w_kG(i-k)^2.
 \tag{SL13}
\]
Only one placement of the repeated index has been retained. There is no factor three, and \(k=i\) is counted exactly once. Keeping just those diagonal terms proves SL6.

In the complete sum, write \(k=i+z\). For every \(z\), a separate Gaussian calculation gives
\[
 \begin{aligned}
 \sum_iw_i^4w_{i+z}
 &=w_z\sum_iw_i^5e^{-i\cdot z/R^2}\\
 &=w_z\sum_iw_i^5\cosh(i\cdot z/R^2)
 \ge w_zW_5.
 \end{aligned}
 \tag{SL14}
\]
The equality with cosh uses the entire symmetric lattice sum over \(i\). It cannot be inserted for an arbitrary restricted slice without controlling the restriction. The sums converge absolutely, and their terms are nonnegative before any rearrangement.

Tonelli's theorem, SL13 and SL14 give
\[
 \mathcal T_0
 \ge\frac4\lambda\sum_zG(z)^2\sum_iw_i^4w_{i+z}
 \ge\frac{4W_5}\lambda\sum_z w_zG(z)^2.
 \tag{SL15}
\]
This is SL4. It is the new Gaussian full-slice combination, as distinguished from its old repeated-label and Gaussian ingredients.

The origin term gives \(\mathcal B_R\ge1\), while weighted Cauchy--Schwarz gives
\[
 \lambda^2=\left(\sum_z w_zG(z)\right)^2
 \le\left(\sum_z w_z\right)
      \left(\sum_z w_zG(z)^2\right)
 =W\mathcal B_R.
 \tag{SL16}
\]
Consequently \(\mathcal B_R\ge\max(1,\lambda^2/W)\). Divide SL15 by the same original \(6V\), use \(V\le\lambda W\), and then SL9. This proves every inequality and the direction of the minimum in SL5. All divisions are valid: \(\lambda\ge1\), \(W>0\), \(V\ge\sum_iw_i^2>0\), and SL4 makes \(J>0\).

The elementary bound using only \((0,0,0)\), already published in CM22, is \(J\ge2/(3\lambda V)\). Keeping all \((i,i,i)\) gives \(J\ge2W_5/(3\lambda V)\). The full repeated slice supplies the additional factor \(\mathcal B_R\ge1\). None of these estimates establishes a nonzero limiting amplitude; all use microscopic coincident labels that remain in the original definition of \(J\).

## 4. Finite windows and the complete-observation limit

For every nonempty finite \(I\), SL6 is strictly positive because all original Gaussian weights are positive. If \(I\) is empty, \(\mathcal T_{0,I}=0\), and no normalized ratio by \(J_I\) is formed. The denominator \(V\) is the original full-source variance for all these windows.

For the cube \(I_L=\{i:\|i\|_\infty\le L\}\), let \(W_{5,I_L}=\sum_{i\in I_L}w_i^5\). The tail estimate used here is explicit:
\[
 \begin{aligned}
 W_5-W_{5,I_L}
 &=\sum_{\|i\|_\infty>L}
       e^{-5|i|^2/(4R^2)}e^{-5|i|^2/(4R^2)}\\
 &\le e^{-5L^2/(4R^2)}W_{5/2}
 \le e^{-5L^2/(4R^2)}W.
 \end{aligned}
 \tag{SL17}
\]
Outside the cube, Euclidean \(|i|>L\); the first factor is bounded uniformly and the second is summed over the whole lattice. The final inequality uses \(w_i^{5/2}\le w_i\). No coordinatewise union bound or hidden polynomial factor is needed.

If \(L\ge2R\), then
\[
 \frac{W_{5,I_L}}W
 \ge b_*:=5^{-3/2}-e^{-5}>0,
 \qquad
 J_{I_L}\ge\frac{2b_*}{3\lambda^2}.
 \tag{SL18}
\]
For example, positivity of \(b_*\) follows from \(e^5>1+5+25/2>5\sqrt5\). Thus every such original observation cube has an explicit lower bound with the same original calibration. SL18 does not assert that \(J_{I_L}\) is comparable to the complete \(J\), nor that the full-slice \(W^{-1}\) bound holds for this cube by simply restricting SL14.

The complete energy in SL3 is the monotone sum over finite coordinate restrictions of the same original infinite-state cumulant tensor. If one starts from finite spin systems, the limits are taken in the established order: first fix \(R\) and the observed indices, exhaust genuine free spin boxes while the Gaussian source tail tends to zero deterministically, and then exhaust the observed coordinates. The lower Gaussian bound SL7 is used after recovering the original translation-invariant state. It is not imposed inside arbitrary free boxes.

For the response and estimator statements below, the required actual complete observation objects and cubic \(L^2\) limits are already constructed in CV Section 7 and CM Sections 1--4. We retain their original source, rates, probability law and limit order. No observation monotonicity of the nonlinear advantage itself is needed.

## 5. Direct consequence for the already proved cubic response

For a finite \(I\), set \(s_i=\sqrt{q_i}\sigma_i\) and \(Y_i(t)=\sqrt t\,s_i+Z_i\), with independent standard Gaussian \(Z_i\) independent of the original spins. Let \(M_{t,I}=E[X\mid Y_I(t)]\), let \(L_{t,I}\) be its best linear predictor, and write
\[
 N_{t,I}=E|M_{t,I}-L_{t,I}|^2.
\]
Use the complete versions \(M_t,L_t,N_t\) when all coordinates are observed. Define
\[
 B_{\rm cub}(t)=(1+t)^3+2t^3,\qquad
 c(t)=\frac{(1-t)^2}{B_{\rm cub}(t)},\qquad
 \alpha_t=\frac{1-t}{B_{\rm cub}(t)}.
 \tag{SL19}
\]
For finite \(I\), the actual covariance-normal-ordered cubic is
\[
 H_{t,I}=\frac16\sum_{i,j,k\in I}d_{ijk}
 [Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i],
\]
\[
 d_{ijk}=-\kappa_4(X,s_i,s_j,s_k),\qquad
 C_t=\operatorname{Cov}(Y_I)=\mathrm{Id}+tA_I,\qquad
 (A_I)_{ij}=\sqrt{q_iq_j}\,G(i-j).
 \tag{SL20}
\]
The complete \(H_t\) is the same exhaustion-independent \(L^2\) limit established by CV27. Set \(\widetilde X_{t,I}=L_{t,I}-\alpha_t t^{3/2}H_{t,I}\) and analogously \(\widetilde X_t\) for the complete record. These are functions of their actual observed records, with deterministic coefficients.

The previously proved CV22--25, with the all-real FD calibration and the CV complete-record passage, say for \(0<t<1\)
\[
 c(t)J_I\le\frac{N_{t,I}}{t^3V}\le J_I+2t,
 \qquad
 \frac{E|M_{t,I}-\widetilde X_{t,I}|^2}{t^3V}
       \le2t+[1-c(t)]J_I,
 \tag{SL21}
\]
and the same formulas hold with \(I\) removed. Also \(0\le1-c(t)\le5t\). The lower response direction in CV21--22 uses Cauchy--Schwarz with the actual cubic; its upper direction is the separately proved FD estimate. No inequality is reversed in the combination below.

For the complete record, SL4 gives the data-dependent coefficient
\[
 D_R:=\frac2J\le
 \frac{3\lambda V}{W_5\mathcal B_R}
 \le3\,5^{3/2}a_R.
 \tag{SL22}
\]
Consequently
\[
 \boxed{\quad
 c(t)\le\frac{N_t}{t^3VJ}
 \le1+3\,5^{3/2}t a_R,
 \quad}
\]
\[
 \boxed{\quad
 \frac{E|M_t-\widetilde X_t|^2}{t^3VJ}
 \le5t+3\,5^{3/2}t a_R.
 \quad}
 \tag{SL23}
\]
The sharper coefficient in the middle of SL22 may be retained instead of its explicit upper bound. Since \(a_R\ge1\), these inequalities prove, for any sequence of real scales \(R_m\ge1\) and strengths \(0<t_m<1\) with \(t_ma_{R_m}\to0\),
\[
 \frac{N_{t_m}}{t_m^3V_{R_m}J(R_m)}\longrightarrow1,
 \qquad
 \frac{E|M_{t_m}-\widetilde X_{t_m}|^2}
      {t_m^3V_{R_m}J(R_m)}\longrightarrow0.
 \tag{SL24}
\]
This is a uniform statement with an explicit error, allowing \(J(R_m)\to0\). Either \(t_m\lambda_{R_m}^2\to0\) or \(t_mW_{R_m}\to0\) is sufficient. In particular, as \(R\to\infty\) through arbitrary real scales, the simple condition
\[
 t_RR^3\longrightarrow0
 \tag{SL25}
\]
is sufficient by SL10. No pure-power susceptibility law has been inserted. Using only the complete diagonal would give the weaker sufficient bound \(t_RR^6\to0\) from \(\lambda\le W\le C_1R^3\); the old CM single-term estimate combined with CV gave \(t_RR^9\to0\). These are comparisons of sufficient bounds, not necessary strength thresholds.

For a nonempty finite \(I\), SL6 and SL21 instead give the precisely windowed coefficient
\[
 \frac2{J_I}\le\frac{3\lambda V}{W_{5,I}},
 \qquad W_{5,I}=\sum_{i\in I}w_i^5.
 \tag{SL26}
\]
For cubes in SL18 this is at most \(3\lambda^2/b_*\), so \(t_R\lambda_R^2\to0\) suffices for the corresponding finite-window ratios normalized by \(J_{I_L}\). We do not replace that denominator by \(J\) or identify the cube response with the complete response. The original source and \(V\) remain unchanged in both statements.

The error bounds still grow with the displayed scale parameter at fixed positive strength. They do not prove the fixed-strength relative upper criterion, the original positive amplitude, or a continuum field. Coincident-index energy can supply these scale-dependent bounds without supplying the non-Gaussian continuum witness demanded in the original problem.

## 6. Why the proposed absolute even-Taylor route is not the improvement

This section records a separate analytic exploration prompted by CS. It is **not a premise of SL1--26**. The main results above use only old NL/SR/RC/FD/CV inputs and their displayed Gaussian summation.

On a finite graph in CS notation, the four-cumulant \(\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)\) is even under \(h\mapsto-h\), so its first derivative along a field ray vanishes at zero. CS17 with four independent auxiliary variables gives
\[
 |\kappa_{6,h}(X_a,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell,\sigma_m)|
 \le\frac{262144}{49}\min(F_i,F_j,F_k,F_\ell,F_m)
 \le5350\min(F_i,F_j,F_k,F_\ell,F_m).
 \tag{SL27}
\]
No sixth-cumulant sign is needed. The one-variable Taylor formula with integral remainder \(\int_0^1(1-v)g''(v)\,dv\) therefore gives, with
\(S=\sum_{I_*^3}q_iq_jq_k\min(F_i,F_j,F_k)^2\),
\[
 \|K_a(h(u))-K_a(0)\|_{L^2(\ell^2)}
 \le\frac{5350}{2}\sqrt S\,
       \left\|\sum_{\ell\in I_*}|h_\ell(u)|\right\|_{L^4}^{2}.
 \tag{SL28}
\]
Here \(K_a\) is the weighted fourth-cumulant vector of CS28, and the irrelevant \(F=0\) coordinates are removed from its argument as in CS25, without changing the observation law.

If the effective set is empty, the unnormalized tensor difference in SL28 is zero, and no ratio by its zero initial norm is formed. Otherwise the initial diagonal gives \(\mathcal T_q(0;w)>0\). For the actual \(h_i(u)=uq_i\sigma_i+\sqrt{uq_i}Z_i\),
\[
 E h_i(u)^4=u^2q_i^2(3+6uq_i+u^2q_i^2).
\]
Only Gaussian centering, its second/fourth moments and independence from the spin are used. If \(q_{\max}=\max_{I_*}q_i\), the \(L^4\) triangle inequality yields
\[
 \frac{\|K_a(h(u))-K_a(0)\|_{L^2(\ell^2)}}
      {\sqrt{\mathcal T_q(0;w)}}
 \le\frac{5350}{2}\sqrt{\frac S{\mathcal T_q(0;w)}}
     \left(\sum_{I_*}\sqrt{q_i}\right)^2
     u\sqrt{3+6uq_{\max}+u^2q_{\max}^2}.
 \tag{SL29}
\]
Under adaptation, \(q_{\max}\le1\) on the effective set and \(S/\mathcal T_q(0;w)\le n^2/4\). This gives the proposed simpler coefficient
\((5350/4)n^3u\sqrt{3+6u+u^2}\). In the original Gaussian calibration,
\((\sum\sqrt q)^2=W_{1/2}^2/\lambda\); there is **no further factor \(1/\lambda\)** after writing the expression in terms of \(q\).

A deterministic comparison explains the cost of this particular absolute-value argument. Define, using the complete original zero-field quantities,
\[
 S_R=\sum_{i,j,k}q_iq_jq_k\min(F_i,F_j,F_k)^2,
 \qquad
 E_R=\frac{5350}{2}\sqrt{\frac{S_R}{\mathcal T_0}}
                  \frac{W_{1/2}^2}{\lambda}.
 \tag{SL30}
\]
These sums are finite. They define the coefficient charged by the proposed full-window scalar envelope; no infinite-dimensional posterior Taylor theorem is assumed to compare them. The existing exact CV additive relative coefficient is \(D_R=2/J=12V/\mathcal T_0\).

Because \(F_i\ge\lambda w_i\), \(0<w_i\le1\), and \(\min(w_i,w_j,w_k)\ge w_iw_jw_k\),
\[
 S_R\ge W_3^3/\lambda.
\]
Combine this with SL4, \(W_{1/2}\ge W\), \(V\le\lambda W\), and SL9 at \(p=3,5\). Directly,
\[
 \begin{aligned}
 \frac{E_R}{D_R}
 &=\frac{5350}{24}\frac{W_{1/2}^2}{\lambda}
              \frac{\sqrt{S_R\mathcal T_0}}V\\
 &\ge c_*\frac{W^3\sqrt{\mathcal B_R}}{\lambda^3}
 \ge c_*\frac{W^{5/2}}{\lambda^2}
 \ge c_*\sqrt W,
 \qquad c_*:=\frac{5350}{12\,3^{9/4}5^{3/4}}>1.
 \end{aligned}
 \tag{SL31}
\]
The penultimate step uses \(\mathcal B_R\ge\lambda^2/W\), and the last uses \(\lambda\le W\). Positivity of \(c_*-1\) follows already from \(3^{9/4}<27\), \(5^{3/4}<5\) and \(5350>12\cdot27\cdot5\).

The roles of the two coefficients differ: \(E_R\) multiplies a prospective tensor \(L^2\) increment, whereas \(D_R\) multiplies the already proved additive relative response error. The following conditional translation makes their comparison at the same strength precise. Suppose this particular scalar envelope has also been justified through the original-state and complete-observation passages, so that its budget is
\(\liminf_n\mathcal Q_{4,R}(t;I_n)\le J[1+tE_R g_R(t)]^2\) along the exhausting sequence in PP6, where
\(g_R(t)=\sqrt{3+6t/\lambda+t^2/\lambda^2}\); here the full original \(q_{\max}=1/\lambda\) is retained. Existing [PP6](posterior-martingale-budget.md) would then give, at the same \(0<t<1\),
\[
 \frac{N_t}{t^3VJ}\le
 U_{\rm even}(t):=\frac{[1+tE_Rg_R(t)]^2}{(1-t)^3},
 \qquad
 U_{\rm CV}(t):=1+tD_R
 \quad\hbox{is already proved by SL21}.
 \tag{SL32}
\]
This is an implication from the stated prospective budget, not a newly asserted infinite-dimensional Taylor theorem. In every finite experiment where the SL29 budget applies and \(t\rho<1\), PP5 gives the analogous actual response bound with \(1-t\rho\) and that experiment's \(E,q_{\max},J\).

Since \(g_R(t)\ge\sqrt3\) and \((1-t)^{-3}\ge1\), SL31 implies
\[
 U_{\rm even}(t)-1
 \ge2tE_Rg_R(t)
 \ge2\sqrt3\,c_*\sqrt W\,tD_R
 =2\sqrt3\,c_*\sqrt W\,[U_{\rm CV}(t)-1].
 \tag{SL33}
\]
Thus the sufficient upper certificate produced by this precise absolute-Hessian, field-\(\ell^1\) payment would be larger than the existing CV certificate for every such \(t\), even if its additional limit passage were supplied. The comparison concerns these displayed upper bounds; it is not an ordering of the actual errors or an impossibility result for all even-Taylor methods. Retaining signed Gaussian contractions or additional spatial information could lead to a different argument not covered here. The original response improvement in this manuscript is the independent repeated-slice summation in Sections 1--5.

## 7. Provenance, actual reading and adoption boundary

| Input or overlap | Exact role and new reading in this exploration |
|---|---|
| Own NL6, `three-pin-native-link.md`, and `three-pin-native-link-review.md` | The identity \(U_X(i,i,k)=2F_iG_{ik}\) is already explicit. Main LF 1--132 and review LF 72--112 were freshly read. No new current-law theorem is claimed here. |
| Peer 3.3.4 SR at `48a729d15f7fff5f7a7746963349c7dfac334e9e` | The original cosh inequality is **SR20**, and the positive-real-radius Gaussian comparison is **SR21**. The complete main body was fetched for identity/search; mathematical reading was its header and LF 225--313, including complete Section 6. No claim of a new full main/review reading is made. |
| Own RC5 and its review | The adopted SR Gaussian mechanisms and their original-state scope are already recorded there. Main LF 1--115 and review LF 40--92 were read. The RC table's broad SR21--24 citation is not substituted for the exact SR20--21 labels in the fetched original. |
| Own CM | The complete 320 LF were freshly read in bounded segments: original calibration, completion, CM22 single diagonal, and explicit Gaussian cutoff. This author reading is not a new independent review vote. |
| Own CV | This task freshly read LF 253--447, including the complete relevant lower response, calibrated estimate and original complete-record passage. The preceding author task had read LF 1--110 and fetched the whole unchanged CV body at immutable commit `0e618aac9bc9d9567b46f627d9ea60d309b55c55`. |
| Own FD | LF 210--273 were newly read, with the earlier task's LF 1--160 retained as history. The all-real Gaussian calibration and whole-response upper bound remain credited to FD. |
| Own PP5--6 in PM | LF 664--806 were freshly read, covering the parity proof and its finite/original complete-observation conversion. PP is used only in the conditional comparison SL32--33. Its general analytic sources are already attributed in PM; no fresh reading of those whole primary papers is claimed here. |
| Own SW15--16 | LF 130--195 were read as overlap: repeated-index identities and full collision sums were already used in a finite-star setting. This manuscript's new statement is the original full Gaussian slice summation. |
| Frozen CS17 and CS25--28 | Used only for the separate finite-graph exploration SL27--29, not the original-model main result. The old CS author files were left unchanged. |

Targeted searches in this unit's existing `work/` and `output/` found the old CM single-term lower bound, the repeated identity in NL, finite-star diagonal sums, and the separately conditional BH/SQ lower bounds. They did not find the displayed \(W_5\mathcal B_R\) summation or SL5. A text search is not a theorem-priority proof. The fetched SR main does not contain a \(J_3\) statement. No repository-wide or literature-wide priority assertion is made.

The deterministic IR bound recorded in IB was read for orientation, but no IR estimate is adopted here. In particular, this manuscript neither infers a pointwise correlation bound from a Fourier comparison nor removes a possible spectral atom by assertion. No IR refinement is needed for SL25.

The conditional local checker strip_smalltime_audit examined the supplied repeated-slice candidate, its counting, Gaussian payment, original state and norm denominators. That check is not a complete independent review of this manuscript or of its input chain. Root and complex_strip_author remain authors. A separate complete nonauthor review must cover SL1--33 and all unnumbered claims before adoption.

All work was analytic. There was no mathematical program, enumeration, symbolic computation, simulation or legacy-checker replay. Tool use was limited to reading, source retrieval, writing new `batch33-*` scratch files, and metadata identity checks. No repository file, peer unit, old freeze or remote ref was modified. The original fixed-power normalization, full-mesh field law and moments, non-Gaussianity, OS/clustering, smooth separated kernels and full conformal covariance remain unproved.
