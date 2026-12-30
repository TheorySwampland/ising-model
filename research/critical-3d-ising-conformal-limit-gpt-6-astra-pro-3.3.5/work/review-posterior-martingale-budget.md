# Complete independent review: posterior martingale budgets and parity improvement

2026-10-09 UTC. Ising 3.3.5, batch 25. Reviewer: scale_review24 (/root/scale_review24). This is an independent, nonauthor, nonblind mathematical review. The manuscript authors are posterior_budget25 and root; root's substantive derivations and integration reads are author work, not independent review votes.

## 1. Verdict, exact object, and independence

**PASS for PM1–PM34 and PP1–PP6 with the conditions and limitations stated in the frozen manuscript. No mandatory mathematical correction was found.** PM22 remains an unproved positive-time budget hypothesis. PM23 is a conditional implication. PF18, CV28 as an unconditional uniform upper-budget target, and the original three-dimensional critical non-Gaussian conformal full scaling-limit problem remain OPEN.

The exact reviewed object is [batch25-posterior-martingale-budget.md](posterior-martingale-budget.md):

| Identity | Value |
|---|---|
| UTF-8 bytes / literal LF | 44596 / 857 |
| SHA256 | bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e |
| Git blob SHA-1 | ac18ce1658750fbb4e1071f61c1de743b9381451 |
| Freeze receipt | batch25-posterior-freeze.md, 3544 B / 35 LF, SHA256 690033af272c3cd968cc960a8708adfcd3f4ed56791d5013dd1a114cdee65e4c |

I read the whole 857-LF manuscript in four complete outputs, LF 1–220, 221–440, 441–660, and 661–857, and read the whole freeze receipt. None of these four manuscript outputs was truncated. I subsequently reread the parity section while checking its hypotheses. This verdict binds the displayed bytes; it is not a review of a future modified manuscript.

Before the author freeze I had only read the existing PF/CV background, recorded in batch25-review-background.json. I did not read or comment on the developing batch25 author draft and made no construction suggestions. After the freeze I independently reconstructed the displayed arguments, personally checked the primary statements used below, and read the complete FD main as a direct-source check.

I also commissioned a bounded, read-only cross-check from pp25_audit. That agent independently checked PP1–PP6, their PM14 application, PF's limit interface, and the CFM/BJ sources; it found no required correction. Its manuscript reading was LF 1–180, 200–287, and 615–857. This was a local partial cross-check under this review, not another complete review of PM1–PM34 and not an additional full-review vote. My own complete reading and primary checks do not depend on treating that partial read as complete.

## 2. What is established, and what remains conditional

| Formulas | Accepted scope |
|---|---|
| PM1–PM6 | The finite actual observation process, posterior innovations, mixed-field covariance domination, and a dimension-free posterior-mean matrix bound |
| PM7–PM12 | A fixed-terminal residual martingale, its exact energy representation, exact mean cancellation, and operator rather than trace control |
| PM13–PM16 | A finite time-integrated posterior fourth-square upper bound, with the terminal-dependent moving source retained |
| PM17–PM21 | Adapted nonnegative-source bounds and the unchanged original-law passage through free boxes and then observation windows |
| PM22–PM24 | An explicitly OPEN time-integrated budget target; its conditional response implication; a proven lower bound and fixed-window zero-time normalization |
| PM25–PM30 | The occurrence-indexed cumulant SDE, exact fourth-square energy flow, and a nonpositive bounded right derivative at zero |
| PM31–PM34 | An adapted two-spin counterexample to a universal entrywise posterior-square comparison, under the actual output distribution |
| PP1–PP6 | The weak Poisson justification, the known even-function improvement, a sharp general odd-residual derivative inequality, and the improved PF conversion constant |

The new integral in PM21 is a lower limit of whole finite-window time integrals. It is not silently replaced by an integral of pointwise lower limits or by a full-record posterior tensor. Its moving source depends on both the terminal strength and the finite window. Consequently PM22 has not been proved equivalent to, or strictly weaker than, PF18.

## 3. PM1–PM6: the actual observation law and the matrix bound

The finite experiment retains the original zero-field ferromagnetic Ising marginal on the observed coordinates. With \(s_i=\sqrt{q_i}\sigma_i\), the process
\[
H_u=us+B_u
\]
has the required strength-\(u\) marginal after division by \(\sqrt u\). The zero-time endpoint is handled through \(H\), without dividing by zero. For a fixed positive \(u\), every bridge \(H_v-(v/u)H_u\) is the corresponding Brownian bridge and is independent of both the spins and \(H_u\). This pays the sufficient-statistic assertion for the whole observation filtration.

The normalized finite likelihood has the term \(-u|s|^2/2\). Here \(|s|^2=\sum_iq_i\) is constant in the spins, so the posterior is precisely the same pair ferromagnet with external field \(\sqrt{q_i}(H_u)_i\) at each observed site. The fields can have mixed signs. No deletion law, source tilt, Gaussian surrogate prior, or conditional-spin replacement has been introduced.

The posterior quotient formula gives
\[
dE[F\mid\mathcal F_u]
=\operatorname{Cov}(F,s\mid\mathcal F_u)\cdot dW_u
\]
for each bounded spin observable \(F\), where \(W_u=H_u-\int_0^u m_v\,dv\). The adapted drift cancellation and quadratic variation show that \(W\) is Brownian in the observation filtration. Boundedness in the fixed finite experiment supplies the required square integrability. This verifies PM2–PM4, including the special cases \(dm=C\,dW\) and \(dM=r\cdot dW\).

DSS Corollary 1.3 is applicable to arbitrary real fields on the same finite ferromagnetic graph. Together with FKG it gives the entrywise inequalities \(0\le C_u\le A\). Each \(C_u\) is separately a covariance matrix. For every real vector \(z\),
\[
z^{\mathsf T}C_uz
\le |z|^{\mathsf T}C_u|z|
\le |z|^{\mathsf T}A|z|
\le \rho |z|^2.
\]
Thus \(0\preceq C_u\preceq\rho I\), as asserted. This argument does not establish \(C_u\preceq A\), and the manuscript does not use that false substitution.

Itô isometry for \(m_0=0\) now gives
\[
E[m_um_u^{\mathsf T}]
=\int_0^u E[C_v^2]\,dv
\preceq u\rho^2I.
\]
No factor \(|I|\), \(\operatorname{Tr}A\), or sum of rates appears. If \(\rho=0\), the diagonal entries \(A_{ii}=q_i\) vanish, so all effective rates vanish. The zero interpretation of the observation response and tensors is correct. The generic finite martingale and upper-bound arguments permit signed deterministic source weights; the later source-order statements explicitly add nonnegativity.

## 4. PM7–PM12: fixed-terminal martingale and exact mean cancellation

The distinction between fixed and moving terminal strength is essential and has been observed. Fix \(T\), and keep \(b_T=(I+TA)^{-1}f\) constant while \(u\) varies. Since future Brownian increments are independent of the present observation filtration,
\[
E[H_T\mid\mathcal F_u]=H_u+(T-u)m_u.
\]
Consequently
\[
R_{T,u}=M_u-(T-u)b_T\cdot m_u-b_T\cdot H_u
=E[D_T\mid\mathcal F_u].
\]
It starts at zero and ends at the actual residual \(D_T=M_T-b_T\cdot H_T\). This establishes a genuine square-integrable martingale, not merely a family of projection residuals with zero mean.

Differentiating this expression, the two finite-variation terms \(b_T\cdot m_u\,du\) cancel. Its diffusion coefficient is exactly
\[
d_{T,u}=\operatorname{Cov}(X-(T-u)b_T\cdot s,s\mid\mathcal F_u)-b_T.
\]
Therefore \(F_T'(u)=E|d_{T,u}|^2\) and \(N(T)=\int_0^T E|d_{T,u}|^2\,du\). PM9 is valid at every fixed finite \(T\ge0\), before the curvature restriction is imposed.

For \(X_{T,u}=X-(T-u)b_T\cdot s\), its prior covariance vector is
\[
f_{T,u}=f-(T-u)Ab_T=(I+uA)b_T.
\]
The exact linear coefficient for this source in the strength-\(u\) experiment is thus still \(b_T\). In particular \(E[R_{T,u}H_u]=0\). The identification of \(F_T(u)\) as a residual energy for \(X_{T,u}\) is valid; it is not an identification with the original-source curve \(N(u)\).

Writing \(c_u=\operatorname{Cov}(X_{T,u},s\mid\mathcal F_u)\) and using \(E[m_uH_u^{\mathsf T}]=uA\),
\[
E[c_u]-b_T
=f_{T,u}-(I+uA)b_T-E[R_{T,u}m_u]
=-E[R_{T,u}m_u].
\]
This proves the sign and all terms of PM11. For a unit vector \(z\), scalar Cauchy–Schwarz and PM6 then give
\[
|z\cdot E[d_{T,u}]|^2
\le F_T(u)\,E(z\cdot m_u)^2
\le u\rho^2F_T(u).
\]
Taking the supremum over \(z\) proves PM12. Summing coordinatewise bounds instead would have lost the dimension-free constant; that summation is not used.

## 5. PM13–PM16: parity, normalization, and the time integral

For the actual \(Y(u)\) output density, the potential satisfies
\[
\nabla^2(-\log p_u)=I-uC_u.
\]
The curvature lower bound is \(\gamma=1-u\rho>0\); the upper bound is \(I\). The density is even by zero-field spin-flip symmetry. Fixed finite-spin support also gives bounded higher derivatives and Gaussian tails with a finite exponential-linear envelope. These are sufficient for both the ordinary Poincaré estimate and the parity version justified in Section 9 of this review.

Each \(c_i(y)\) is even. Its first derivative is \(\sqrt u\) times a third cumulant, which is odd and hence has zero output mean. Its next derivative is \(\sqrt u\) times the indicated fourth cumulant. Applying the even Poincaré inequality first and the ordinary one second yields
\[
\sum_i\operatorname{Var}(c_i)
\le \frac{u^2}{2(1-u\rho)^2}
E\sum_{i,j,k}
|\kappa_4(X_{T,u},s_i,s_j,s_k\mid Y(u))|^2.
\]
The factor \(1/2\) is justified and is actually used. All sums retain ordered indices and repeated physical labels.

The budget is normalized by the original \(6V\), not by the variance of the moving source. Combining the last display with PM12 gives
\[
F_T'(u)
\le u\rho^2F_T(u)
+\frac{3Vu^2}{(1-u\rho)^2}\mathcal Q^{\rm eff}_4(T,u;I).
\]
The coefficient \(3V\) is exactly \(6V/2\). The integrating factor \(e^{-\rho^2u^2/2}\), the initial value \(F_T(0)=0\), and evaluation at \(T\) give PM16 with
\[
3V\int_0^T
e^{\rho^2(T^2-u^2)/2}
\frac{u^2}{(1-u\rho)^2}\mathcal Q^{\rm eff}_4(T,u;I)\,du.
\]
Its stated domain \(0<T\rho<1\) is correct; zero response for \(\rho=0\) has already been dealt with separately. The finite martingale identity is broader than this curvature-based estimate. Nothing here bounds the positive-time tensor by its initial value.

## 6. PM17–PM24: source adaptation and both limits

Under \(w\ge0\), \(\rho\le1\), and \(q_iF_i\le w_i\), entrywise positivity of \(G\) gives \(Af\le f\). For \(T<1\),
\[
b_T=\sum_{k\ge0}T^{2k}A^{2k}(f-TAf)\ge0.
\]
The resolvent equation gives \(b_T=f-TAb_T\le f\). Continuity of the finite-dimensional resolvent extends these inequalities to \(T=1\). Multiplying coordinates by \(\sqrt{q_i}\) proves the displayed bounds
\[
(1-T+u)w\le w^{\rm eff}_{T,u}\le w
\qquad(0\le u\le T\le1).
\]
This is a prior deterministic coefficient comparison. It does not order the mixed-field fourth cumulants in the posterior and does not supply a hidden proof of PM22.

For every real \(R\ge1\), the original source \(w_R\), full source \(X_R\), covariance \(G\), normalization \(\lambda_R\), and rates \(q_R=w_R/\lambda_R\) are retained. The reviewed FD interface gives the finite-free-box Schur bound with this original \(\lambda_R\). It also gives the source bound needed for PM17. Neither a hole-dependent \(\lambda\), a window-dependent normalization, nor a new SQ restriction is introduced.

With \(\rho\le1\), the integrand multiplier in PM16 is bounded above by \(e^{T^2/2}/(1-T)^2\). Since
\[
\overline{\mathcal Q}_R(T;I)
=\frac3{T^3}\int_0^T u^2\mathcal Q^{\rm eff}_{4,R}(T,u;I)\,du,
\]
the \(3\) cancels exactly. This verifies PM19–PM20, with constant \(e^{T^2/2}/(1-T)^2\). At \(u=T\) the moving source is the original source, as in PM18; at earlier times that simplification is unavailable.

The two limiting steps are justified in their stated order:

1. Fix \(R,T,I\), with \(0<T<1\), and exhaust the spin system through genuine finite free boxes. The summable source has the uniform deterministic bound \(\sum_xw_R(x)\). Its tail and finite-marginal convergence give convergence of prior covariances, \(V\), finite resolvents, and the moving-source coefficients, uniformly in \(u\in[0,T]\). The normalized posterior moments converge in the finite window. Bounded sources and a common Gaussian times exponential-linear density envelope give dominated convergence in both the output variable and the compact time interval. Since \(V_R>0\), the fixed normalization passes as well. This proves the infinite-spin, finite-window version of the integral inequality.
2. Fix \(R,T\) in that original state, and use one common product-noise realization as \(I_n\) increases. Conditional expectations and linear projections converge separately in \(L^2\), so their residual energies converge. Their difference need not be monotone. The finite-window inequalities have a common constant, hence their right sides admit a lower-limit bound for the limiting left side.

The resulting PM21 keeps \(\liminf_n\overline{\mathcal Q}_R(T;I_n)\) intact. It neither commutes that lower limit through the time integral nor assumes convergence of the window-dependent effective source. A smaller full-record tensor obtained by a different Fatou argument could not be substituted on this upper-bound side.

PM22 states precisely the missing uniform budget on one deterministic exhaustion. If it holds, taking \(0<T\le\tau<1\) in PM21 gives PM23 with the stated factor \(e^{\tau^2/2}C_\tau/(1-\tau)^2\). This is a correct conditional implication. Pointwise control for every smaller source would suffice for some related estimates, but PM17 has not established such control.

Combining the existing CV finite-window lower bound \(N_{R,I}(T)/(T^3V_R)\ge c(T)J_{3,I}(R)\) with PM20 gives
\[
\overline{\mathcal Q}_R(T;I)
\ge (1-T)^2e^{-T^2/2}c(T)J_{3,I}(R),
\quad
c(T)=\frac{(1-T)^2}{(1+T)^3+2T^3}.
\]
The direction and factors in PM24 are correct for \(0<T<1\). Finally, at fixed finite experiment or fixed \(R,I\), write \(u=Tz\). The effective source tends to \(X\), the posterior tends to the prior, and \(\int_0^1 3z^2\,dz=1\). Thus \(\overline{\mathcal Q}(T;I)\to J_{3,I}\). This is a fixed-window statement and pays no uniformity in \(R\) or in an increasing observation window.

## 7. PM25–PM30: cumulant flow and the initial slope

The normalized posterior generating function is essential. Applying Itô's formula to its logarithm gives the diffusion coefficient \(m_u(z)-m_u\) and drift \(-|m_u(z)-m_u|^2/2\) in PM25. Replacing this with an unnormalized tilted partition function would give a different drift.

Differentiating in \(k\) separately labelled occurrences produces PM26. Each nonempty proper subset selects one factor in the quadratic drift; complementary subsets give the same product, and the prefactor \(1/2\) cancels that duplication. This remains valid when different occurrences refer to the same physical spin or observable. Finite bounded observables justify the differentiation and all fixed-order moment operations.

For four occurrences there are four singleton/triple splits and three pair/pair splits. Thus PM27 has one \(rK\) term, three \(CU\) terms, and three \(\Theta T\) terms, with precisely the displayed coefficients and no assumption that the spatial indices are distinct. The fifth cumulant is the diffusion coefficient.

Applying Itô to the complete ordered-index square and summing gives PM28:
\[
\mathcal E_4'
=E\sum W^2
-6E\sum UCU
-2E\sum UrK
-6E\sum U\Theta T.
\]
The three equivalent \(CU\) contractions become the factor \(6\); the three pair/pair contractions become the other factor \(6\). The factor \(2\) in the \(rK\) term comes from differentiating the square. The first term is nonnegative, and the \(C\) term is nonpositive because \(C\) is positive semidefinite. The remaining two terms have no general positive-time sign. In particular this exact identity is not a monotonicity theorem for the entire energy.

At time zero, odd cumulants vanish, including the fifth cumulant and both third-order tensors. For a nonnegative source, the zero-field fourth-order sign gives \(a=-U\ge0\) and \(a^{(s)}=-K\ge0\). This proves the sign and normalization of PM29:
\[
\mathcal Q_4'(0)
=-\frac{6\sum aAa+2\sum a\beta}{6V}.
\]
The tensor \(\beta\) is the negative fourth-cumulant tensor for the auxiliary source \(\sum_l f_ls_l\). Its physical source coefficients are \(q_lF_l\), which lie between zero and \(w_l\). Multilinearity and the same zero-field fourth sign therefore give \(0\le\beta\le a\) entrywise. This comparison is only made at zero field.

For each pair of fixed observation indices, the remaining \(a\)-vector has quadratic contraction at most \(\rho\) times its squared norm. Summing those scalar bounds yields \(\sum aAa\le\rho\|a\|^2\), without a trace cost. Also \(\sum a\beta\le\|a\|^2\). Since \(\|a\|^2=6VJ_3\), PM30 follows exactly:
\[
-2(3\rho+1)J_3\le\mathcal Q_4'(0)\le0,
\qquad
-8J_3\le\mathcal Q_4'(0)\le0\quad\hbox{when }\rho\le1.
\]
The right derivative is well defined at a fixed finite experiment, and at a fixed full summable source with finite observation set through the already specified finite-dimensional posterior formulas. There is no derivative/window exchange or uniform positive-time interval in this conclusion.

## 8. PM31–PM34: the adapted two-spin example

The displayed law \(P_r(\sigma_1,\sigma_2)=(1+r\sigma_1\sigma_2)/4\) is the finite pair ferromagnet with coupling \(\operatorname{arctanh}r\). For \(0<r\le1/2\), \(w=(1,r)\) is positive,
\[
F=(1+r^2,2r),\quad \lambda=\max_iF_i=1+r^2,
\quad q=(1,r)/(1+r^2).
\]
The adaptation inequalities are \(q_1F_1=w_1\) and \(q_2F_2\le w_2\). The same positive-vector Schur argument gives \(\rho\le1\). This is an adapted algebraic example, though it is not the original three-dimensional Gaussian source.

The initial repeated-label cumulants give
\[
-\kappa_4(X,s_1,s_2,s_2)
=\frac{4r^3}{(1+r^2)^{3/2}},
\qquad
a_{122}^2=\frac{16r^6}{(1+r^2)^3}.
\]
The \(r^3\) is the product of the unweighted source cumulant of order \(r^2\) and the observation-weight factor of order \(r\). The repeated-label terms in the source contraction have both been included.

For arbitrary real fields, the mixed derivatives of \(\log Z\) reduce to those of \(\log(1+r\alpha\beta)\), where \(\alpha=\tanh h_1\) and \(\beta=\tanh h_2\). These are the separate uncoupled tanh parameters, not the coupled posterior means. The leading mixed derivative in PM33 is
\[
4r\alpha\beta(1-\alpha^2)(1-\beta^2).
\]
The remaining term is uniformly \(O(r^2)\) over all real fields: the needed derivatives of tanh are bounded, and \(1+r\alpha\beta\ge1-r\ge1/2\). Thus there is a genuine deterministic remainder bound before random output fields are substituted.

Under the actual signal-plus-noise law, \(h_i=uq_i\sigma_i+\sqrt{uq_i}Z_i\). The stated explicit coupling with a fair \(S\) and independent uniform variable has exactly \(P_r\). It gives \(h_1\to uS+\sqrt uZ_1\), while \(h_2/\sqrt r\to\sqrt uZ_2\). The bound \(|\tanh h_2|/\sqrt r\le C_u(1+|Z_2|)\), together with boundedness of the other tanh factors, pays the needed finite moments and the \(L^2\) product limit.

After multiplying by \(\sqrt{q_1}q_2=r/(1+r^2)^{3/2}\) and dividing by \(r^{5/2}\), the uniformly bounded remainder becomes \(O(\sqrt r)\). The actual weighted posterior cumulant therefore converges in \(L^2\) to
\[
4\sqrt u\,\tanh(uS+\sqrt uZ_1)
\operatorname{sech}^2(uS+\sqrt uZ_1)Z_2.
\]
For every fixed \(u>0\), \(d(u)>0\), since the first-coordinate argument has a nondegenerate density and the squared tanh-sech factor is positive away from zero. The second noise is independent with variance one. This gives both the coefficient \(16u\,d(u)\) and the ratio \(u\,d(u)/r\) in PM34.

The conclusion concerns an actual output-averaged square, so it does rule out a universal entrywise comparison even after averaging over the signal and noise. Its logical scope remains limited to that proof step. The complete initial tensor has \(a_{111}=2/\sqrt{1+r^2}\); hence its norm does not go to zero. The example neither refutes a whole-tensor budget nor provides a counterexample to PF18, PM22, CV28, or the original lattice model.

## 9. PP1–PP6: weak Poisson justification and the factor \(1/6\)

The assumed two-sided Hessian bound \(\gamma I\preceq\nabla^2U\preceq KI\), with \(\gamma>0\) and \(K<\infty\), is enough for the regularity passage used here. The centered inverse of \(-\mathcal L\) is a convergent \(L^2\) semigroup integral by the spectral gap. For an operator-core approximation \(v_n\), graph-norm convergence implies
\[
\|\nabla(v_n-v_m)\|_2^2
=\langle v_n-v_m,-\mathcal L(v_n-v_m)\rangle\longrightarrow0.
\]
Applying the core Bochner identity to differences shows that the Hessians are Cauchy in \(L^2\). Smooth positive density identifies their limits as weak derivatives locally. The bounded upper Hessian then passes the curvature term. This pays the equality in PP1, not merely an inequality from weak lower semicontinuity.

Evenness and strong convexity give Gaussian tails. Coordinates belong to the form domain \(H^1(\nu)\), and smooth cutoffs justify their use as weak tests. The weak first derivatives of the Poisson solution are themselves in \(H^1\), so the subsequent Poincaré applications are legitimate. Reflection commutes with the operator, inverse, and suitably symmetrized core approximations. No unproved third- or fourth-order regularity of a Poisson solution is required.

For centered even \(g\), its Poisson solution \(v\) is even and each \(\partial_i v\) is odd with mean zero. Ordinary Poincaré and PP1 give \(Eg^2\ge2\gamma E|\nabla v|^2\). Weak integration by parts and Cauchy–Schwarz then give PP2 with \(1/(2\gamma)\). CFM already proves the curvature-one even-function inequality; the manuscript correctly credits it.

The delicate centering in PP3 is correct. If \(r=M-\ell\) is the residual after the whole optimal linear projection, then \(E[r y_i]=0\). For \(u=(-\mathcal L)^{-1}r\),
\[
E\partial_i u=E[r y_i]=0.
\]
It is the gradient of the Poisson solution that is centered. Linear orthogonality does not in general imply \(E\partial_i r=0\), and the proof does not make that substitution. Since \(u\) is odd, its first derivatives are centered even functions. Applying PP2 to them and then PP1 gives \(Er^2\ge3\gamma E|\nabla u|^2\).

For \(v_i=(-\mathcal L)^{-1}\partial_i u\), the even inverse estimate now yields
\[
\sum_i E|\nabla v_i|^2
\le\frac{1}{2\gamma}E|\nabla u|^2
\le\frac{Er^2}{6\gamma^2}.
\]
The identity
\[
Er^2=E[rM]
=\sum_{i,j}E[\partial_jv_i\,\partial_{ji}M]
\]
uses exactly the two permitted weak integrations by parts. Cauchy–Schwarz over the full ordered array gives \(Er^2\le E\|D^2M\|^2/(6\gamma^2)\). Each second derivative of the odd \(M\) is centered odd. Ordinary Poincaré supplies the final \(1/\gamma\), proving PP4. The zero-norm case requires no division and is correctly separated.

For \(Y\sim N(0,\gamma^{-1})\) and \(M(Y)=Y^3-3Y/\gamma\), the linear projection is zero, \(EM^2=6/\gamma^3\), and \(E(M''')^2=36\). Thus equality holds. Sharpness is established for the stated general derivative inequality; it does not claim that an Ising posterior saturates it.

In the finite posterior application \(M_t\) is odd, the output is even, and its Hessian bounds are \((1-t\rho)I\preceq\nabla^2U\preceq I\). The finite partition-function derivative is \(t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y)\). Substitution in PP4 gives PP5 exactly. Dividing by \(t^3V\) cancels the \(6\) in the definition of \(\mathcal Q_4\), so the normalized coefficient is \((1-t\rho)^{-3}\), and then \((1-t)^{-3}\) in the original setting.

The unchanged PF free-box and observation-window passages yield PP6 with the same finite-window lower limit. Accordingly PF18, if established, would imply CV28 with \(C_\tau/(1-\tau)^3\), and CV's lower bound gives \(\mathcal Q_{4,R}(t;I)\ge(1-t)^3c(t)J_{3,I}(R)\). These are improved constants and conditional conversions. They do not establish PF18.

## 10. Direct-source identities and actual reading

The following own-unit bodies were personally read in full. Their bytes were recomputed during this review and agree with the prefreeze background record where applicable. The paths below are relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/.

| Body | Actual complete reading | Bytes / LF | Git blob |
|---|---|---:|---|
| posterior-fourth-budget.md | Background LF 1–251 | 16351 / 251 | 04bbe331f2c69f5800ebf0832f70e7a6af47d298 |
| review-posterior-fourth-budget.md | Background LF 1–221 | 19365 / 221 | 17a77c088f1771753627ef9f18d31c644d801f71 |
| cubic-variance-cancellation.md | Background LF 1–260 and 261–494 | 34170 / 494 | 261f1dcec6eb14f25b8306609990bd82698aecc1 |
| review-cubic-variance-cancellation.md | Background LF 1–262 | 23590 / 262 | e7381f72304b6e5d50e168ce2591691eb861e26b |
| finite-strength-deletion-energy.md | Current review LF 1–273 | 16779 / 273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f |

The companion batch25-review-source-identity.json records SHA256 values, absolute locations, the background receipt identity, and actual ranges. I am not newly assigning the later PF/CV bodies to the older commit 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c. FD's displayed body matches the older source identity recorded in CV; no fresh remote repository authentication was performed by me in this review.

The direct inputs adopted are the already reviewed PF posterior/limit interface, CV's original-law lower response comparison, and FD's original-rate Schur/source and finite-box interface. Reading FD does not amount to rereviewing the whole NW/DE current construction behind it. Likewise I did not freshly review UC, PT, PE, GN, their entire ancestor chains, or their checkers.

The primary-source reading was bounded as follows. Rendered line numbers identify this retrieval, not permanent journal line numbers.

- **Ding–Song–Sun:** [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), whose version banner is 28 March 2022. I read the banner and rendered L30–95, including finite setup, Theorem 1.1, Corollary 1.3, and Remarks 1.2/1.4. Corollary 1.3 supplies arbitrary-field covariance domination, including diagonal entries; the remarks prevent a false monotonicity-along-mixed-rays interpretation. I did not read or certify its full induction proof. The HTML regeneration date is not a new mathematical version.
- **Montanari:** [arXiv:2305.10690v2](https://arxiv.org/html/2305.10690v2), version banner 2 September 2025. I read the title/version banner, L115–180, and L250–282, covering Section 1.3 equations (1.16)–(1.19), Proposition 1.1, and the Section 4.1 observation/innovations restatement. This is prior background for the actual Gaussian observation construction. The manuscript's bounded finite posterior quotient and fixed-terminal residual calculations are independently reconstructed, not attributed as new general filtering theory. The rest of the survey was not read in full.
- **Cordero-Erausquin–Fradelizi–Maurey:** [author PDF](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/CFM.pdf), J. Funct. Anal. 214 (2004), 410–427, DOI 10.1016/j.jfa.2003.12.001. I read the curvature-one setup and L231–450, including all of Lemma 2's statement/proof and Remark 1's alternative even-function argument. I inspected PDF pages 5–7, using zero-based page indices, to verify the formula typography. Lemma 2 uses centered gradient; Remark 1 directly supplies the even-function version. I did not rereview the complete (B)-conjecture argument or Lemma 3's proof.
- **Bonnefont–Joulin:** [author PDF](https://perso.math.univ-toulouse.fr/joulin/files/2021/03/Studia_online.pdf), Studia Mathematica, Online First version, DOI 10.4064/sm200407-7-11. The title page records receipt 7 April 2020 and revision 19 October 2020; its online publication date is a placeholder. I read L0–215, the selected L650–711 Poisson context, and L1561–1785 on the two distinct centering conditions, including Corollary 4.4 and its proof, and inspected zero-based page 18. Section 2.1 explicitly supplies the operator core; L688–698 supplies the spectral-gap Poisson construction. Its written setup has \(d\ge2\); the manuscript's finite-dimensional argument also applies in dimension one under its stronger regularity hypotheses. This is a harmless scope distinction, not a missing one-dimensional step or a required correction.

These primary statements support the cited interfaces and attribution, not an exhaustive literature-priority claim. The author-hosted PDFs were identified by title, DOI, URL, and inspected scope; I did not obtain or claim a fresh immutable hash of the original PDF binary.

## 11. Peer overlap and unreviewed ancestry

For a bounded independent overlap check, I read the complete peer 3.3.3 [fixed-matching-sixth-ursell-and-initial-fourth-budget.md](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md), LF 1–277. The received raw-source container is batch25-peer-initial-budget-raw.json. Its peer_main body has 24049 B / 277 LF, SHA256 7b97e16a1bf3b76d537179850143491c6752a769ad8fb7785d3388e09b740d1e, and blob 5e3351da943f6e806f4743979ae4b14213e9fb6f. The received pin is a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33, and the body identity matches the peer source identified in CV. I checked the received body's bytes; I did not independently refetch the remote pin.

That peer manuscript supplies a fixed-matching sixth-Ursell inequality and an initial fourth observation derivative for a two-replica allocation experiment with even conditional source \(m=E[X^2/V\mid\sigma\tau]\). It explicitly leaves the positive-time remainder open. The current manuscript uses the single-replica Gaussian spin observations, an odd linear source \(X\), and the first derivative of the squared posterior fourth-cumulant tensor. The original law, source parity, tensor, and differentiated quantity are distinct. Both discussions delimit initial information from a positive-time budget. PM25–PM30 do not claim to be the first initial-tensor result across the units.

This peer body is overlap context, not an additional mathematical premise for PM1–PM34. I did not read its separate review in this task, or freshly certify its SI, TD, CH, QL, defect-clock, Sylvester, or related ancestors. The peer report-level DSS application cited by the older PF source was not freshly read here either. Those attributed older source records are not turned into new independent reading claims. The author's discarded all-order CJN route is not a premise and was not reviewed.

All research units have equal standing as mathematical sources. The verdict is based on the checked statements, laws, and proofs, without priority assigned to the current unit. Known filtering, even Poincaré, and mixed-field covariance mechanisms remain credited as prior tools. No repository-wide or literature-wide novelty claim is certified.

## 12. Final scope and execution record

No hypothesis was weakened during this review. The source moving with terminal strength and observation window is retained; all zero-field signs are used only where available; the actual output law is retained in both the proof and the counterexample; every displayed limit keeps its stated order. The initial nonpositive slope and the entrywise obstruction are not promoted to a whole-budget theorem.

**Required amendments: none.** Adoption of the exact reviewed body is mathematically supported with its present OPEN labels and domains. The original fixed pure-power normalization, unique all-real-mesh non-Gaussian field law, all Schwartz moments, OS/clustering, smooth separated kernels, and full finite-admissible Möbius covariance remain the original unsolved conjunction.

I read the complete root AGENTS.md and did not read AGENTS2.md. Mathematical programs executed: zero. Numerical enumeration, simulation, symbolic computation, quadrature, and legacy checker replay: zero. Python was invoked only through uv for source parsing and identity metadata; no numerical mathematical result was inferred from it. The reviewer wrote only permitted batch25-review-* scratch artifacts and did not modify the author manuscript, repository, peer bodies, remote state, or any external person-directed communication.

The source ledger binds this review after its body is finalized. This review does not contain a hash of that ledger, and the ledger does not contain its own hash, avoiding a self-referential identity cycle.
