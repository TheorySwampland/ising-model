# A variance-sensitive fourth-moment budget for the full-target linear predictor

Ising 3.3.3; FUI-v1; author /root/new_unit_intake; 2026-10-09 UTC. New author result requiring complete separate nonauthor review. The full original source, actual spin/noise law and deterministic observer are retained. No NQ, AE, NC or other frozen object is modified.

NQ pays the centered square of the supported-source best linear predictor for the full raw-even target, and correctly leaves a fourth-moment obligation for the full-target best linear predictor. Here that obligation is paid under an explicit joint missing-source/strength budget. The key estimate uses both the true small variance of the omitted-source projection and its physical subGaussian bound. Keeping the variance in the tail integral improves the sufficient budget from a squared-strength cost to strength times its logarithm. This does not prove the unrestricted all-strength upgrade.

## 1. One original experiment

Use precisely NQ1–5. At each actual real radius R at least one, let
\[
 X=\sum_xw_R(x)\sigma_x,\quad V=EX^2,\quad
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda=(G*w_R)_0,\quad
 S_x=\sqrt{w_R(x)/\lambda}\,\sigma_x,\quad
 u_x=\sqrt{\lambda w_R(x)},\quad K=\operatorname{Cov}(S).
 \tag{FUI1}
\]
The original WS calibration gives \(0\preceq K\preceq\mathrm{Id}\) and \(\lambda\sum w_R/V\le\ell_*\). For a deterministic finite or countable observer I, retain the actual record
\(Z_I=\sqrt t\,S_I+N_I\), \(0\le t<\infty\), with original independent standard Gaussian noise. Write
\[
 X_I=\sum_Iw_R\sigma,\quad X_o=X-X_I,\quad
 v=EX_o^2=r_IV,\quad Q_{t,I}=E[X^2\mid Z_I]-V.
 \tag{FUI2}
\]
Neither the source nor its variance is truncated in the target or normalization. The supported and full-target best linear predictors are exactly NQ's \({\cal L}^{\rm in},{\cal L}^{\rm full}\), with explained variances \(p^{\rm in},p^{\rm full}\). Their difference is the actual linear projection of the omitted positive source:
\[
 D={\cal L}^{\rm full}-{\cal L}^{\rm in}
   =t b\cdot S_I+\sqrt t\,b\cdot N_I,\qquad
 d=E[S_I X_o],\quad
 b=(\mathrm{Id}+tK_I)^{-1}d,\quad ED^2\le v.
 \tag{FUI3}
\]
At zero strength D is zero. If v is zero, the projection and d are zero; every subsequent claim has that zero interpretation. In particular there is no division by \(r_I\).

The quantitative fixed-radius moment conclusion is
\[
 \boxed{\quad
 \frac{ED^4}{V^2}\le
       16 r_I^2\,\psi(t),\qquad
 \psi(t)=(1+t)\log(e(1+t)).
 \quad}\tag{FUI4}
\]
It holds at every real R at least one, every deterministic finite or countable I, and every finite t. No deficit-collapse hypothesis is needed for this moment inequality.

For the asymptotic application keep exactly NQ's original UT/PAT/NC SQ list and its stipulated branch \(\delta_R=-\kappa_4(X)/(2V^2)\to0\). Its existence is not asserted. Let \(a_R(\epsilon)\) be the old NQ18 error for the centered supported predictor square; thus \(a_R(\epsilon_R)\to0\) for each prescribed \(\epsilon_R\to0\). Define the joint deterministic class
\[
 {\cal A}_R(\epsilon,\eta)=
 \{(I,t): I\text{ deterministic},\ 0\le t<\infty,\
                   r_I\le\epsilon,\ r_I^2\psi(t)\le\eta\}.
 \tag{FUI5}
\]
The new full-target random-square upgrade is
\[
 \boxed{\quad
 \sup_{(I,t)\in{\cal A}_R(\epsilon,\eta)}
 \frac{E|Q_{t,I}-[({\cal L}^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
 \le 2a_R(\epsilon)+C_{\ell_*}(\sqrt\eta+\eta).
 \quad}\tag{FUI6}
\]
Consequently the left side tends to zero if both prescribed budgets \(\epsilon_R,\eta_R\) tend to zero on that same branch. The class includes the complete observer at every finite strength, since \(r_I=0\) there. This is not the full class in NQ6 without the new joint budget.

## 2. The actual covariance factorization and strength cost

For every finite coefficient vector a, covariance Cauchy–Schwarz gives
\[
 |\langle a,d\rangle|^2
   =|E[(a\cdot S_I)X_o]|^2
   \le v\langle a,K_Ia\rangle .
 \tag{FUI7}
\]
The linear functional on the range of \(K_I^{1/2}\) defined by
\(K_I^{1/2}a\mapsto\langle a,d\rangle\)
is well-defined and bounded by \(\sqrt v\). Riesz representation on its closed range supplies a vector h with
\[
 d=K_I^{1/2}h,\qquad \|h\|^2\le v.
 \tag{FUI8}
\]
This argument works for countable I and singular \(K_I\). It uses no inverse of \(K_I\), no dimension-dependent trace estimate, and no sign of a regression coefficient.

The already proved AE11/NQ12 actual signed-signal bound is
\(E e^{z a\cdot S_I}\le e^{z^2\|a\|^2/2}\).
The signal and noise terms in FUI3 are independent. Therefore D is centered subGaussian with variance proxy \(t(t+1)\|b\|^2\). Applying FUI8 and spectral calculus on \([0,1]\) gives
\[
 t(t+1)\|b\|^2\le
 v\,t(t+1)\sup_{0\le k\le1}\frac{k}{(1+tk)^2}
 =v\,f(t),\qquad
 f(t)=
 \begin{cases}
  t/(1+t),&0\le t\le1,\\
  (t+1)/4,&t\ge1.
 \end{cases}
 \tag{FUI9}
\]
For positive t the maximum is at k equal to one if \(t\le1\), and at \(k=1/t\) if \(t\ge1\); t equal to zero is direct. In particular the looser proxy
\[
 A=v(1+t)
 \tag{FUI10}
\]
is valid for every finite t, and is at least v. The real variance bound \(ED^2\le v\) in FUI3 is kept separately. Replacing it by the larger proxy would discard the improvement below. No statement \( \operatorname{Cov}_h(S)\preceq K \) is made: the signed MGF input is exactly AE's absolute-vector bound followed by \(\|K\|\le1\).

## 3. A variance-sensitive tail integral

The following elementary lemma is used only in the original law. Suppose a centered real Y satisfies \(EY^2\le v\) and \(Ee^{zY}\le e^{A z^2/2}\) for every real z, with \(A=vq\), \(q\ge1\). If v is zero then Y is zero. Otherwise
\[
 {\mathbb P}(Y^2>s)\le
       \min\{v/s,\ 2e^{-s/(2A)}\},\qquad s>0.
 \tag{FUI11}
\]
Set \(H=4A\log(eq)\). Tonelli, the second-moment bound below H, and the subGaussian bound above H give
\[
 \begin{split}
 EY^4
 &=2\int_0^\infty s\,{\mathbb P}(Y^2>s)\,ds\\
 &\le2vH+4\int_H^\infty s e^{-s/(2A)}\,ds\\
 &=8v^2q\log(eq)
       +8A(H+2A)e^{-H/(2A)}\\
 &\le\left(8+\frac{48}{e^2}\right)v^2q\log(eq)
 \le16v^2q\log(eq).
 \end{split}\tag{FUI12}
\]
For the penultimate line use \(e^{-H/(2A)}=e^{-2}q^{-2}\) and \(\log(eq)\ge1\). There is no moment-generating-function Taylor coefficient comparison, no independent-copy assumption and no small-variance division left in the conclusion. Applying the lemma with Y equal to D and \(q=1+t\) proves FUI4. The direct proxy-only fourth-moment bound would instead have the larger order \(v^2(1+t)^2\).

The budget is a sufficient bound, not a claim that the logarithm or its constant is optimal for the actual Ising projection. In particular the proof's growing proxy does not establish any divergence of the true moment at large strength.

## 4. The centered full-target square

NQ13 gives \(E|{\cal L}^{\rm in}/\sqrt V|^4\le C_{\ell_*}\) uniformly over all deterministic observers and finite strengths. On the joint class FUI5, FUI4 gives \(E|D/\sqrt V|^4\le16\eta\). Centering is an L2 contraction. The exact difference between the full and supported centered squares is
\[
 [({\cal L}^{\rm full})^2-p^{\rm full}]
 -[({\cal L}^{\rm in})^2-p^{\rm in}]
 =2{\cal L}^{\rm in}D+D^2-E[2{\cal L}^{\rm in}D+D^2].
 \tag{FUI13}
\]
Hölder now pays what NQ26 left conditional:
\[
 \frac1V\|\text{the difference in FUI13}\|_2
 \le2\|{\cal L}^{\rm in}/\sqrt V\|_4\|D/\sqrt V\|_4
                  +\|D/\sqrt V\|_4^2
 \le C_{\ell_*}\eta^{1/4}+4\sqrt\eta.
 \tag{FUI14}
\]
Its squared norm is at most \(C_{\ell_*}(\sqrt\eta+\eta)\). The old supported-square error and the two-term squared norm inequality prove FUI6. Thus the random quadratic now involves the full-target optimal predictor, and both linear estimators and their difference are functions of the same original record.

For a simpler predetermined strength ceiling \(T_R<\infty\), monotonicity of \(\psi\) shows that the sufficient condition is
\[
 \epsilon_R\to0,\qquad
 \epsilon_R^2(1+T_R)\log(e(1+T_R))\to0 .
 \tag{FUI15}
\]
Then FUI6 holds uniformly over \(r_I\le\epsilon_R\) and \(0\le t\le T_R\). For example, \(\epsilon_R=R^{-\alpha}\), \(\alpha>0\), permits
\(T_R=R^{2\alpha}/(\log R)^{1+\gamma}\), \(\gamma>0\), for large radii on the specified SQ branch. This example is a deterministic budget choice, not a claimed rate for an arbitrary observer's omitted variance or for the deficit.

NQ7 already permits \(p^{\rm full}\) in its scalar energy conclusion over the larger all-strength near-complete class. That older result is not claimed anew. Together with FUI6 it also calibrates the actual full-predictor fourth cumulant on the new budgeted class:
\[
 \sup_{(I,t)\in{\cal A}_R(\epsilon_R,\eta_R)}
       |\kappa_4({\cal L}^{\rm full}_{t,I})|/V^2\longrightarrow0.
 \tag{FUI16}
\]
Indeed NQ bounds \(EQ_{t,I}^2/V^2\le2\); FUI6 bounds the L2 difference of Q and the centered full square. Difference of squared norms then makes their variances agree asymptotically. Subtract the old NQ scalar calibration \(2(p^{\rm full}/V)^2\), and use \(\operatorname{Var}(({\cal L}^{\rm full})^2)=2(p^{\rm full})^2+\kappa_4({\cal L}^{\rm full})\). This is an implication of the new random-square payment, not a substitute for it.

## 5. Limits, genuine scope and the remaining obstruction

All fixed-radius calculations are in the actual original Ising/noise law. At fixed R, \(\sum_xw_R(x)/\lambda<\infty\), so every ell2 signal coefficient has absolutely summable physical spin coefficients by Cauchy–Schwarz. The Gaussian terms are series defined by deterministic ell2 coefficients, not an ell2 white-noise sample. The coercive inverse in FUI3 is bounded by one, and FUI7–8 are directly valid on the countable Hilbert space.

For finite observers the signed MGF input is obtained through true finite free Ising boxes at finite fields, exactly as in AE. The complete summable original source is restored at fixed R. Finite observer exhaustion converges strongly in the compressed covariance operators and source vectors; the resolvent identity gives coefficient convergence at each fixed finite t. The signal and Gaussian bounds then give the finite moments needed here. Alternatively the countable covariance/Riesz argument and the already established signed MGF extension apply directly. No uniform-in-R outer-box convergence, infinite-strength experiment or hard pinning is used.

The suprema in FUI5–6 concern deterministic choices and deterministic expected errors. They do not concern adaptive windows or an expectation of a pathwise strength supremum. Fixed-radius all-real moment bounds do not enlarge the conditional SQ conclusion inherited from NQ. Both deficits in this packet and NQ use the convention \(-\kappa_4(X)/(2V^2)\); the doubled convention used in the separate RM manuscript has no role here.

The explicit still unpaid statement for the unrestricted NQ class is
\[
 \sup_{\substack{I\ {\rm deterministic},\ r_I\le\epsilon_R\\0\le t<\infty}}
               E|D_{t,I}/\sqrt V|^4\longrightarrow0 .
\]
FUI4 does not prove it, since the permitted supremum includes strengths with unbounded \(r_I^2\psi(t)\). No inverse-M property of the actual cubic covariance, nonnegative regression coefficients, or covariance-relative signed subGaussian domination has been supplied. A bounded primary search located a zero-field cycle result, not a theorem justifying those properties here. Failure of this method is not an actual cubic counterexample or impossibility result.

The raw even energy can be positive. Nothing here proves its disappearance under the physical allocation quotient, a general BSC even-information budget, a positive critical non-Gaussian amplitude, or a unique conformally covariant scaling limit.

## 6. Attribution and execution

NQ1–5/12–18/23–26 are the direct old interface; the new deduction is the variance-sensitive full-target projection budget and its actual random-square consequence. NQ's supported-source, scalar full-energy, and full-target odd results remain NQ's. AE supplies the real signed-signal MGF mechanism and NQ supplies its supported all-strength moment, with their WS/DSS/UT/NC ancestry retained at its exact adopted scope.

The author fully read NQ241 and its independent review138 before writing this candidate. AE273 and its old independent review112 retain this author's prior complete reading, with fresh main55–145 and review32–50 scope separately recorded. No whole new DSS primary audit or recursive review of the old SQ theorem is claimed. The independent source-preparation packet is frozen unchanged.

Root selected the fourth-moment/UI research problem and received provisional formulas but supplied no new estimate or repair. Foundation authored NQ/AE and coauthored NC, and is assigned to review only this new deduction after its own independent source preparation and this candidate freeze. It received no new proof in advance. This author's older AE review is not an author role in AE and does not create another ancestor vote.

Zero mathematical programs, scans, simulations, symbolic computations, or received helpers were executed. All derivations above are analytic. Only new scratch source-identity and freeze metadata operations were run through uv; no old packet, repository, remote or other unit was changed. The unrestricted full-target all-strength fourth-moment question remains open.
