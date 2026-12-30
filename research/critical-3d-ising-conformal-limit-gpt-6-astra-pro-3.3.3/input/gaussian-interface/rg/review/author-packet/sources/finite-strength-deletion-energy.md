# Finite-strength deletion energy and a uniform cubic upper bound

Ising **3.3.5**, batch 22. Research date: 2026-10-08 UTC. Author: root. This is a new continuation of [NW](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md), [DE](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md), and [PE](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md). A separate complete nonauthor review is required before adoption. The original non-Gaussian conformal scaling-limit problem remains open.

The first result is a finite-strength lower bound for the **actual Ising output likelihood**, retaining the squared covariance-deletion energy and its cubic correction. Subtracting this likelihood cost from DE's actual occupation identity cancels both the quadratic deletion term and its two cubic corrections. It gives
\[
 0\le\frac{P_G(R,t)-P_{\rm lin}(R,t)}{V_R}
 \le t^3J_3(R)+2t^4
 \qquad(R\ge1,\ t\ge0).
 \tag{FD1}
\]
Here the source and observations are the original full Gaussian ones, on every real scale. There is no SQ assumption or logarithmic restriction on \(t\) in FD1. It is a **one-sided** estimate with the original cubic energy. The two-sided energy approximation and the explicit cubic posterior estimator in PE remain at their own stronger hypotheses.

## 1. Exact finite experiment

Let \(H\) be any finite zero-field free pair-Ising graph, with finite ferromagnetic couplings. Let \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(V=EX^2>0\), \(G_{ij}=E\sigma_i\sigma_j\), and \(F_i=E[X\sigma_i]\). Fix a finite observation set \(I\) and deterministic rates \(q_i\ge0\). Unobserved coordinates may equivalently have rate zero.

Write
\[
 A=\sqrt{D_q}\,G_I\sqrt{D_q},\qquad
 f=\sqrt{D_q}F_I,\qquad \rho=\|A\|_{\rm op}.
 \tag{FD2}
\]
The spins on \(I\) retain their original marginal in \(H\); they are not replaced by the free model on \(I\). Independently add standard Gaussian noises and observe
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i,\qquad i\in I,\quad t\ge0.
 \tag{FD3}
\]
Its law is \(P_t\). Let \(P_G(t)=E(E[X\mid Y(t)])^2\) and
\[
 P_{\rm lin}(t)=t f^{\mathsf T}(I+tA)^{-1}f.
 \tag{FD4}
\]
The latter is the exact linear projection in the same output law, so \(P_G\ge P_{\rm lin}\).

For a fixed vertex set \(C\subset H\), put \(G^C=G_{H\setminus C}\), extended by zero at deleted coordinates, and set
\[
 B_C=\sqrt{D_q}(G_I-G^C_I)\sqrt{D_q},\quad
 \Gamma_C=\operatorname{Tr}B_C^2,\quad
 T_C=\operatorname{Tr}(B_C^2A),\quad
 S_C=\operatorname{Tr}(B_CA B_CA).
 \tag{FD5}
\]
The symbol \(B_C\) in this note is the **weighted** difference; NW's unweighted difference has the two explicit \(D_q\) factors restored in FD5. Domain GKS gives entrywise \(B_C\ge0\). We do not assert \(B_C\succeq0\). Nevertheless
\[
 \Gamma_C\ge0,\qquad T_C\ge0,\qquad S_C\ge0,\qquad
 T_C\le\rho\Gamma_C,\quad S_C\le\rho^2\Gamma_C.
 \tag{FD6}
\]
Indeed \(T_C=\|B_CA^{1/2}\|_{\rm HS}^2\), and
\(S_C=\|A^{1/2}B_CA^{1/2}\|_{\rm HS}^2\). The operator-norm bounds follow from these formulas.

The alternative output law \(P^0_{C,t}\) uses the actual free Ising model on \(H\setminus C\), the same rates outside \(C\), and **pure Gaussian noise** on \(I\cap C\). It does not put independent fair spins at deleted sites. Put
\[
 \Xi_C(t)=1+\chi^2(P^0_{C,t}\Vert P_t)
 =E_{P_t}\left(\frac{dP^0_{C,t}}{dP_t}\right)^2.
 \tag{FD7}
\]
Both are positive finite Gaussian mixtures. The displayed second moment is finite at each fixed finite graph, rate array, and time, as in NW5–6. None of the ensuing constants pays the sum of the rates or the number of observations.

## 2. A finite-strength quadratic statistic

For \(\Gamma_C>0\), the principal deterministic bound is
\[
 \boxed{\quad
 \Xi_C(t)-1\ \ge\
 \frac{t^2\Gamma_C^2}
 {2(\Gamma_C+2tT_C+t^2S_C)}
 \ \ge\ \frac{t^2\Gamma_C}{2(1+t\rho)^2}.
 \quad}
 \tag{FD8}
\]
For \(\Gamma_C=0\), every lower bound here is defined to be zero. This is a bound between the two **actual** output laws, not between Gaussian laws with their covariances.

To prove it, take the observable \(Q_C(Y)=Y^{\mathsf T}B_CY\). The two output covariance matrices are \(I+tA\) and \(I+t(A-B_C)\). Thus
\[
 E_{P_t}Q_C-E_{P^0_{C,t}}Q_C=t\Gamma_C.
 \tag{FD9}
\]
The finite zero-field Lebowitz inequality, including repeated labels, says
\(\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\le0\).
It is the same finite fourth-order input used in NW and DE. The switching formula is
\[
 -\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)
 =2G_{ij}G_{kl}\,
 P_H^{\,i\triangle j,\,k\triangle l}
       (i\leftrightarrow k\text{ in the two-current union})\ge0.
\]
It retains four physical marks, including coincidences; only source parity uses symmetric difference. Zero source partitions have the undivided zero interpretation. No higher-Ursell sign is being assumed.

Let \(s_i=\sqrt{q_i}\sigma_i\). Gaussian independence and the exact fourth-moment decomposition give
\[
 \begin{aligned}
 \operatorname{Var}_{P_t}Q_C
 &=2\operatorname{Tr}\{B_C(I+tA)B_C(I+tA)\}\\
 &\quad+t^2\sum_{i,j,k,l}(B_C)_{ij}(B_C)_{kl}
                  \kappa_4(s_i,s_j,s_k,s_l)\\
 &\le2(\Gamma_C+2tT_C+t^2S_C).
 \end{aligned}
 \tag{FD10}
\]
The sign uses **entrywise** nonnegativity of the two coefficients in each summand. It would not follow from positive semidefiniteness of an arbitrarily chosen test matrix, nor would it allow arbitrary signed quadratic coefficients.

For \(D=dP^0_{C,t}/dP_t\), Cauchy–Schwarz in the actual \(P_t\) law yields
\[
 t^2\Gamma_C^2
 =\{E_{P_t}[(D-1)(Q_C-E_{P_t}Q_C)]\}^2
 \le(\Xi_C(t)-1)\operatorname{Var}_{P_t}Q_C.
 \tag{FD11}
\]
Together with FD6 and FD10 this proves FD8. A nonzero \(B_C\) defines a nonconstant quadratic under a positive Gaussian-mixture density, so its variance is positive. At \(t=0\) both sides of FD8 vanish.

We need a more precise consequence than the last bound in FD8. For \(\Gamma>0\) and \(d\ge0\),
\(\Gamma^2/(\Gamma+d)\ge\Gamma-d\). Therefore
\[
 \boxed{\quad
 \Xi_C(t)-1\ge
 \frac{t^2}{2}\Gamma_C-t^3T_C-\frac{t^4}{2}S_C
 \qquad(t\ge0).
 \quad}
 \tag{FD12}
\]
The right side is allowed to be negative. The useful content is that its first two terms have the **exact coefficients** in DE11, now with a uniform explicit lower remainder. No Taylor remainder of a density has been differentiated or bounded in this proof.

## 3. Averaging in the unchanged original current law

Now sample \(C\) under NW's original sourced-plus-vacuum law \(\mathcal Q_X\): choose ordered marks \((a,b)\) with probability \(w_aw_bG_{ab}/V\), sample independent currents with sources \(a\triangle b\) and \(\varnothing\) on the same graph, and retain their complete positive component containing the physical marks. Repeated marks are retained even when parity cancels. This record is independent of the new spin/noise experiment used in FD3.

Let \(m_C=\sum_{i\in C\cap I}q_i\). The previously proved exact NW7 identity is
\[
 \frac{P_G(t)}V
 =E_{\mathcal Q_X}(1-e^{-tm_C})
   -E_{\mathcal Q_X}[e^{-tm_C}(\Xi_C(t)-1)].
 \tag{FD13}
\]
Neither the current law nor its normalizer is tilted by the likelihood factor. Define
\[
 a_r=\frac{f^{\mathsf T}A^{r-1}f}{V}\quad(r=1,2,3),
 \qquad
 J_3=\frac1{6V}\sum_{i,j,k\in I}
 q_iq_jq_k[-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)]^2.
 \tag{FD14}
\]
DE5–7 supply the repeated-inclusive identities and bound
\[
 Em_C=a_1,\quad E(m_C^2+\Gamma_C)=2a_2,
\]
\[
 E(m_C^3+3m_C\Gamma_C+6T_C)=6a_3+6J_3,
 \qquad 0\le J_3\le\tfrac23a_3.
 \tag{FD15}
\]
All expectations in this section are in the same original \(\mathcal Q_X\).

Multiplying FD12 by \(e^{-tm_C}\) and using \(e^{-u}\ge1-u\), \(e^{-u}\le1\), and the nonnegative \(\Gamma_C,T_C,S_C\) gives
\[
 \boxed{\quad
 E[e^{-tm_C}(\Xi_C(t)-1)]
 \ge \frac{t^2}{2}E\Gamma_C
     -\frac{t^3}{2}E(m_C\Gamma_C)
     -t^3ET_C-\frac{t^4}{2}ES_C .
 \quad}
 \tag{FD16}
\]
This is valid even when its right side is negative. Applying \(e^{-u}\ge1-u\) to an already signed polynomial would not have justified it; the positive quadratic term and the two negative terms were handled separately.

## 4. The exact cancellation and the cubic upper bound

The scalar inequality
\[
 1-e^{-u}\le u-\tfrac12u^2+\tfrac16u^3,\qquad u\ge0,
\]
and the exact resolvent expansion, using \(0\preceq A\preceq\rho I\), give
\[
 \frac{P_{\rm lin}(t)}V
 =t a_1-t^2a_2+
 \frac{t^3}{V}f^{\mathsf T}A^2(I+tA)^{-1}f
 \ge t a_1-t^2a_2+\frac{t^3}{1+t\rho}a_3.
 \tag{FD17}
\]
Substitute FD15 to obtain the precise soft-occupation bound
\[
 \begin{aligned}
 E(1-e^{-tm_C})-\frac{P_{\rm lin}(t)}V
 \le{}&\frac{t^2}{2}E\Gamma_C+t^3J_3
       -\frac{t^3}{2}E(m_C\Gamma_C)-t^3ET_C\\
 &+\frac{t^4\rho}{1+t\rho}a_3.
 \end{aligned}
 \tag{FD18}
\]
For \(\rho=1\) this is DE26 before discarding its nonpositive terms. Subtract FD16 in the exact FD13. The three deletion terms cancel with their original coefficients:
\[
 \boxed{\quad
 0\le\frac{P_G(t)-P_{\rm lin}(t)}V
 \le t^3J_3+t^4\left\{
           \frac{\rho a_3}{1+t\rho}+\frac12ES_C\right\}.
 \quad}
 \tag{FD19}
\]
This cancellation, rather than a new zero-time coefficient, is the additional conclusion.

For completeness, \(a_r\le\rho^r\). Extend \(q\) by zero to \(H\), write \(z=G^{1/2}w\) and \(K=G^{1/2}D_qG^{1/2}\). Then \(V=\|z\|^2\), \(f^{\mathsf T}A^{r-1}f=z^{\mathsf T}K^rz\), and \(K,A\) have the same nonzero spectrum. Thus \(\|K\|=\rho\). FD15 and FD6 imply
\[
 E\Gamma_C\le2a_2\le2\rho^2,\qquad
 ES_C\le\rho^2E\Gamma_C\le2\rho^4.
 \tag{FD20}
\]
Consequently the finite theorem also has the convenient dimension-independent form
\[
 \boxed{\quad
 0\le\frac{P_G(t)-P_{\rm lin}(t)}V
 \le t^3J_3+
 t^4\rho^4\left(1+\frac1{1+t\rho}\right)
 \le t^3J_3+2t^4\rho^4 .
 \quad}
 \tag{FD21}
\]
If \(\rho=0\), all effective observation rates vanish and the formulas have their zero interpretation. The constants do not require \(\operatorname{Tr}A^2\) to be small.

## 5. Every real critical scale and the full record

Return to the exact three-dimensional critical free state in the problem. For each real \(R\ge1\), keep
\[
 w_R(i)=e^{-|i|^2/(2R^2)},\quad
 X_R=\sum_iw_R(i)\sigma_i,\quad
 \lambda_R=(G*w_R)_0,\quad
 q_{R,i}=w_R(i)/\lambda_R,\quad V_R=EX_R^2.
 \tag{FD22}
\]
The Gaussian convolution maximum \(G*w_R\le\lambda_R\), proved in DE20 by the positive covariance spectral measure and the positive lattice-Gaussian Fourier transform, holds on **all real scales**. For every genuine finite free subgraph \(H\), including any fixed finite holes, GKS gives \(G_H\le G\). A Schur test with the positive vector \(\sqrt{w_R}\) therefore gives
\[
 \|\sqrt{D_{q_R}}G_H\sqrt{D_{q_R}}\|_{\rm op}\le1
 \tag{FD23}
\]
on every finite observation restriction. The normalization remains the original infinite-state \(\lambda_R\), not a hole-dependent or observation-dependent response.

Apply FD21 first with \(X_H=\sum_{x\in H}w_R(x)\sigma_x\), a fixed finite observation set \(I\), and \(\rho\le1\). At fixed \(R,t,I\), exhaust \(H\) by the genuine free boxes. The full source is summable, so its deterministic tail bound and finite spin-marginal convergence give \(V_H\to V_R\), \(F_H\to F\), and every fixed-index fourth cumulant in FD14 converges. There is no monotonicity assertion for those cumulants. The actual finite-dimensional Gaussian mixtures and their posterior numerators converge with a common integrable Gaussian/exponential-linear envelope; \(X_H\) is bounded by the fixed \(\sum_xw_R(x)\). This passes the two predictors and FD21 to the infinite spin state at fixed \(I\).

Now exhaust the observation coordinates at that fixed \(R,t\). Both the posterior and the linear projection converge in \(L^2\) through their increasing closed subspaces. The nonnegative fourth-square sum defining \(J_{3,I}(R)\) increases to the full \(J_3(R)\). The finite bound \(J_{3,I}\le2/3\) passes as well. FD21 thus proves FD1 for the full actual Gaussian record. This proof of FD1 needs no infinite deleted-output density or current record: those objects were eliminated before the two limits.

The deterministic FD8 and FD12 also remain valid for every fixed finite observation restriction of the original infinite state and a fixed finite deleted set, by the same finite-marginal limit. If one uses the actual complete-current law constructed in DE §6, its original finite-source complete-record passage additionally permits averaging these nonnegative finite-window bounds. This is an available formulation, not an extra premise of the simpler FD1 passage just given.

## 6. Consequences and the direction still missing

FD1 implies a uniform **upper** cubic comparison on every vanishing strength schedule:
\[
 0\le
 \frac{P_G(R,t_R)-P_{\rm lin}(R,t_R)}{t_R^3V_R}
 \le J_3(R)+2t_R,\qquad t_R>0.
 \tag{FD24}
\]
It does not require \(t_R\log R\to0\). In particular, on the same original SQ family where the already reviewed TE/PE bound \(J_3(R)\le C\delta_R^{2/3}\) holds, **if** \(\delta_R\to0\), then
\[
 \frac{P_G(R,t_R)-P_{\rm lin}(R,t_R)}{t_R^3V_R}\longrightarrow0
 \quad\text{for every prescribed }t_R\downarrow0.
 \tag{FD25}
\]
No rate comparison between \(t_R\), \(\delta_R\), and \(\log R\) is needed. The SQ assumption and deficit collapse in this consequence are explicit; FD1 itself needs neither.

The proof does not give a matching lower bound
\((P_G-P_{\rm lin})/(t^3V)\ge J_3-o(1)\) uniformly over all real scales or all strength schedules. It also does not construct a uniformly accurate cubic estimator at these enlarged strengths. PE8–9 retain those two-sided/estimator conclusions on the stated original SQ logarithmic window. There is no reason to overwrite their frozen proofs.

The new likelihood lower bound is in the direction needed to subtract a positive response cost. It is not an upper bound on \(\Xi_C-1\). In particular, small \(E\Gamma_C\) alone has not been shown here to make the actual deletion likelihood close to one at a fixed positive time; its higher-order information and original native hard/soft remainder still require their own control. No positive \(J_3\), native capacity, Binder, or conformal amplitude has been obtained.

## 7. Sources, overlap and closed attempts

Direct inputs are NW5–8 and NW20–21, DE5–7 and DE19–27, and the usual finite repeated-label Lebowitz sign. Their source laws, signed-field finite identity, and fixed-source constructions remain those of the published texts. Root reread NW's finite experiment/decomposition and second-order budget, DE in full, and PE in full for this manuscript; the exact read ranges and immutable identities are recorded in the batch source. A fresh review of all their primary-current or infinite-volume ancestors is not claimed.

PE's exact finite cubic coefficient and logarithmic two-sided approximation are prior own-unit results. Peer 3.3.2's [quartic actual deletion-likelihood coefficient](https://github.com/TheorySwampland/ising-model/blob/a6b635ee3226ae73f2ccac7c27933a2dcabcc96a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quartic-actual-deletion-likelihood-coefficient.md) already retains the same negative cubic coefficient and a fixed-finite quartic expansion; its [two-coordinate deletion bound](https://github.com/TheorySwampland/ising-model/blob/a6b635ee3226ae73f2ccac7c27933a2dcabcc96a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/two-coordinate-actual-output-deletion-bound.md) gives an actual likelihood **upper** bound for at most two observers. Those are related prior results, not premises or independent reviews of FD8–25. The selected overlap intake read their complete main texts and did not claim a fresh reading of their reviews. No repository-wide or literature-wide priority claim is made for quadratic testing, Cauchy–Schwarz, or general small-signal expansions.

Two preliminary routes were improved rather than adopted as the final argument. Using only the last denominator in FD8 loses the exact \(T_C\) coefficient and gives a weaker cubic error proportional to \(E\Gamma_C\). Keeping the explicit quadratic variance in FD10 gives FD12 and makes the exact cancellation possible. Separately, the fixed-finite expansion DE11 identifies the desired coefficients but has no uniform remainder; replacing it by FD12 is essential for the all-real statement. An arbitrary signed quadratic optimizer would invalidate the Lebowitz sign used in FD10, so that unproved optimization was not used.

All new steps above are finite analytic inequalities, followed by explicitly stated limits. No critical simulation, fitted exponent, numerical density integration, or old checker execution is used as evidence for this theorem. Metadata checks certify only text and source identity. Only this research unit may be changed. The original fixed pure-power, unique all-real-mesh field law, all Schwartz moments, non-Gaussianity, OS/clustering, smooth separated kernels, and full finite-admissible Möbius covariance remain the original unsolved conjunction.
