# Actual reverse-channel transfer for complete posterior fourth tensors

Publication navigation: [batch report](../../../../../output/continuation-all-strength-posterior-tensor-2026-10-09.md) · [complete nonauthor review](review-posterior-appell-transfer-and-all-strength-tensors.md) · [exact frozen originals](../../../../all-strength-posterior-tensor-intake/frozen-manuscripts.json). Historical author-stage statements below retain their original freeze scope.

Ising 3.3.3. PAT-v1, 2026-10-09 UTC. Author: retained_profile_continuation. Independent nonauthor review pending. This manuscript leaves PFT and all other frozen objects unchanged.

The new conclusion is a vanishing actual posterior fourth-tensor budget on every fixed finite strength interval, uniformly over all deterministic finite observation windows, along the previously specified SQ branch with original Binder defect tending to zero. The complete bulk budget in fact vanishes uniformly over all finite strengths. The proof transfers an already established uniform scalar projection error through the true reverse observation kernel; it does not assume a relative bound by the initial tensor energy.

## 1. Original quantities and statement

Use the original critical free state and unchanged quantities
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad s_i=\sqrt{q_i}\sigma_i .
 \tag{PAT1}
\]
For every fixed real R>=1 these source and rate sums are finite. The output on a finite set I is Y_{t,I}=sqrt(t)s_I+N_I, with independent standard Gaussian noises. The source still involves all lattice sites. Tensor triples are ordered and can repeat physical sites. Write
\[
 \mathcal Q_{4,R}(t;I)
 =\frac1{6V}E\sum_{i,j,k\in I}
   |\kappa_4(X,s_i,s_j,s_k\mid Y_{t,I})|^2.
 \tag{PAT2}
\]
Let Q4all(t) denote the same square sum conditioned on the complete countable record. Its precise existence and fixed-R strong approximation are PFT3-4, not a new infinite-dimensional density here.

For deterministic |b_i|<=B w_i and a deterministic diagonal 0<=D<=M Id, let Delta_{b,R}(D) be the actual Gaussian-versus-linear prediction excess divided by the original V. Put
\[
 \eta_R(B,M)=\sup_{\substack{|b|\le Bw\\0\le D\le M\,\mathrm{Id}}}
               \Delta_{b,R}(D).
 \tag{PAT3}
\]
This is exactly the class in published UT4, including arbitrary zero rates and targets varying with R and D. It has 0<=eta_R(B,M)<=B^2. On the specified original SQ branch with delta_R to zero, UT4 proves eta_R(B,M) to zero for every fixed B,M. No new SQ selection or existence of this branch is asserted.

Fix 0<h<1, let C_h=6/[h^3(1-h)^3], and for an integer n>=0 put
\[
 B_n=1+h(2^{n+1}-1),\qquad r_T=T/(1+T).
\]
For every fixed T>0 the quantitative transfer is
\[
 \boxed{\ 
 \sup_{\substack{0<t\le T\\I\ {\rm finite}}}\mathcal Q_{4,R}(t;I)
 \le C_h\{\sqrt{\eta_R(B_n,T+h)}+h r_T^{\,n+1}\}^{\,2}.
 }\tag{PAT4}
\]
The same bound holds for the complete budget. First taking R along the specified branch with n fixed, then n to infinity, proves
\[
 \sup_{\substack{0\le t\le T\\I\ {\rm finite}}}\mathcal Q_{4,R}(t;I)\to0,
 \qquad \sup_{0\le t\le T}\mathcal Q_{4,R}^{\rm all}(t)\to0 .
 \tag{PAT5}
\]
Zero strength follows by the finite-window continuity stated below.

Two additional conclusions retain different quantifiers:
\[
 \mathcal Q_{4,R}(t;I),\ \mathcal Q_{4,R}^{\rm all}(t)
 \le864 \quad (R\ge1,\ 0\le t<\infty);
 \tag{PAT6}
\]
\[
 \boxed{\quad
 \sup_{0\le t<\infty}\mathcal Q_{4,R}^{\rm all}(t)\to0
 \quad\hbox{on the same SQ branch.}\quad}
 \tag{PAT7}
\]
PAT6 needs no defect hypothesis. The all-strength convergence PAT7 is for the full bulk record. We do not extend the strength supremum in PAT5 to arbitrary partial windows.

## 2. Finite actual curvature and the reverse observation kernel

The inherited original Gaussian convolution bound G*w<=lambda implies, on the full ell2 space,
\[
 K=\sqrt q\,G\,\sqrt q,\qquad 0\preceq K\preceq\mathrm{Id}.
 \tag{PAT8}
\]
Indeed G has a finite positive spectral measure, and the lattice Gaussian has nonnegative Fourier transform (the Poisson-summed Gaussian). Hence G*w has a positive spectral measure too, and its absolute value is at most its value at zero. This proves G*w<=lambda for every real R. Positivity of K and the Schur vector sqrt(w) then give its operator bound. This is the all-real convolution input used in PF15-16 and checked in the PFT review. For I finite let K_I be its compression. If u_i=w_i/sqrt(q_i)=sqrt(lambda w_i), then K_I u_I<=u_I entrywise.

The finite output density p_rho of Z=sqrt(rho)s_I+N is a smooth Gaussian mixture. Finite arbitrary-field DSS and FKG, followed by an absolute-value quadratic form rather than a Loewner comparison, give
\[
 0\preceq \operatorname{Cov}(s_I\mid Z=z)\preceq\mathrm{Id},\qquad
 \mathrm{Id}-\rho\mathrm{Id}\preceq-\nabla^2\log p_\rho(z)
                      \preceq\mathrm{Id}.
 \tag{PAT9}
\]
This holds for every finite rho>=0; its lower bound is permitted to be negative. For the original infinite spin state, fix I and the finite field first and exhaust genuine free boxes. The bounded finite-field tilt and spin marginal convergence pass the covariance inequality and the smooth mixture derivatives. Summable source tails subsequently pass conditional source moments. No arbitrary hard-spin background is introduced.

Now fix t>0, rho=t+h, and realize the weak record from that same strong record by
\[
 Y=\sqrt{t/\rho}\,Z+\sqrt{h/\rho}\,N',
 \tag{PAT10}
\]
where N' is independent. Conditional on spins, this is exactly the original Y_{t,I}. Given Y=y, the actual law pi_y of Z has density
\[
 \frac{p_\rho(z)\,\varphi_{h/\rho}(y-\sqrt{t/\rho}\,z)}{p_t(y)},
\]
where varphi_{h/rho} is the centered Gaussian density with covariance (h/rho)Id. The denominator is the actual p_t(y). It is not a Gaussian reference law or an independent-field average. By PAT9 its potential satisfies
\[
 \frac{\rho(1-h)}h\,\mathrm{Id}
 \preceq\nabla_z^2(-\log\pi_y)
 \preceq\frac\rho h\,\mathrm{Id}.
 \tag{PAT11}
\]
The lower bound follows from 1-rho+t/h=rho(1-h)/h. Thus the reverse kernel is uniformly strongly log-concave even when t or rho exceeds one. Its Poincare constant is at most
\[
 c_{t,h}=\frac h{\rho(1-h)} .
\]
The constant is uniform in y, I and R.

For completeness, this is the same finite-dimensional curvature-to-Poincare argument as PF7, now for pi_y. The potential is smooth with globally bounded Hessian. The diffusion with invariant density pi_y has derivative flow contracting by exp(-a c_{t,h}^{-1}); Jensen gives the corresponding gradient-square contraction. The invariant variance identity and integration over a>=0 give Var_pi F<=c_{t,h} E_pi|grad F|^2. Gaussian tails and smooth cutoffs justify its use for the polynomials below. No infinite-dimensional diffusion or inverse likelihood moment is invoked.

## 3. The conditional third Appell tensor

Here pi is any such finite-dimensional measure with Poincare constant c. Let m=E_pi Z, C=Cov_pi Z, U=Z-m and m_ijk=E_pi U_iU_jU_k. Define
\[
 A_{ijk}(Z)=U_iU_jU_k-C_{ij}U_k-C_{ik}U_j-C_{jk}U_i-m_{ijk}.
 \tag{PAT12}
\]
For a deterministic symmetric tensor H set P_H=sum H_ijk A_ijk. Its mean, each first derivative's mean, and each second derivative's mean are zero. Explicitly,
\[
 \partial_a P_H=3\sum_{jk}H_{ajk}(U_jU_k-C_{jk}),\qquad
 \partial_{ab}P_H=6\sum_kH_{abk}U_k,\qquad
 \partial_{abc}P_H=6H_{abc}.
\]
Three applications of the scalar Poincare inequality, summing the intermediate derivative coordinates, therefore give
\[
 E_\pi P_H^2\le36c^3\|H\|_{\rm HS}^2.
 \tag{PAT13}
\]
This is an operator-norm bound for all tensor directions, not a separate bound on each entry followed by a dimension-sized sum.

For any g in L2(pi), the ordinary joint cumulant formula gives
E_pi[g A_ijk]=kappa_4(g,Z_i,Z_j,Z_k). Conditional Cauchy--Schwarz and Hilbert duality, restricted to symmetric tensors because the cumulant tensor is symmetric, imply
\[
 \sum_{ijk}|\kappa_4(g,Z_i,Z_j,Z_k)|^2
 \le36c^3\operatorname{Var}_\pi g.
 \tag{PAT14}
\]
All repeated coordinate labels are included. Gaussian orthogonality of these Appell polynomials is neither asserted nor required. Their successive centering is the fact paying the three Poincare steps.

## 4. Exact source calibration and the derivative transfer

Keep t,rho,I fixed. Let d=E[s_I X], C_t=Id+tK_I, and
\[
 b_t=C_t^{-1}d,\qquad
 X^*=X+h\,b_t\cdot s_I,\qquad
 g(Z)=E[X^*\mid Z]-L_{\rho,I}(X^*).
 \tag{PAT15}
\]
These coefficients depend only on the original covariance and deterministic parameters; they are not chosen from outputs. The linear coefficient for X^* at strength rho is exactly sqrt(rho)b_t, since
d+hK_Ib_t=C_\rho b_t. In the coupling PAT10, Gaussian conditioning at fixed spins gives
\[
 E[Z\mid s_I,Y]=\sqrt{t/\rho}\,Y+(h/\sqrt\rho)s_I.
\]
The tower property consequently gives the exact identity
\[
 E[g(Z)\mid Y]
 =E[X\mid Y]-\sqrt t\,b_t\cdot Y
 =E[X\mid Y]-L_{t,I}(X).
 \tag{PAT16}
\]
This source-calibration identity is the inverse-parameter version of peer335 PM7-10's terminal-dependent source martingale. It was independently reconstructed before that portion was read, and is credited here rather than claimed as a new identity. The new use is its derivative transfer through PAT11-14.

For a fixed g as in PAT15, differentiating the normalized reverse density in y gives
\[
 \partial_{y_i y_j y_k}E[g(Z)\mid Y=y]
 =\left(\frac{\sqrt{t\rho}}h\right)^3
       \kappa_4(g,Z_i,Z_j,Z_k\mid Y=y).
 \tag{PAT17}
\]
The function g has at most linear growth: its conditional target term is bounded and its subtracted predictor is linear. All finite-dimensional derivatives under this kernel are justified by Gaussian tails, uniformly on compact y sets. Applying PAT14 with c=c_{t,h}, averaging under the true p_t, and using total variance yields
\[
 E\|D_y^3 E[g\mid Y]\|_{\rm HS}^2
 \le\frac{36t^3}{h^3(1-h)^3}\,E|g|^2.
\]
The third derivative of L_{t,I} is zero, and exact exponential-family differentiation of the original posterior inserts t^{3/2} in front of kappa_4(X,s_i,s_j,s_k|Y). Dividing by 6t^3V proves the central finite-window comparison
\[
 \boxed{\quad
 \mathcal Q_{4,R}(t;I)
 \le C_h\,\frac{\|g_{\rho,I}(X^*)\|_2^2}{V}.
 \quad}\tag{PAT18}
\]
All t powers cancel. This is a comparison between an actual fourth tensor and a corrected-source projection error, not an initial derivative calculation.

## 5. The correction norm and uniform target approximation

On the full space X=u dot s in L2 and V=<u,Ku>. The finite covariance vector is d=Pi_I Ku, so
\[
 \|d\|^2\le\|Ku\|^2\le\langle u,Ku\rangle=V.
 \tag{PAT19}
\]
Since C_t>=Id and K_I<=Id, the correction h b_t dot s_I has L2 norm at most h sqrt(V). The residual projection is the difference between projection onto the full observation L2 space and onto its closed linear span. The second range is contained in the first, so their difference is itself an orthogonal projection and is a contraction. Hence ||g_{\rho,I}(X^*)||_2<=(1+h)sqrt(V). PAT18 with h=1/2 proves the finite-window constant 384(3/2)^2=864 in PAT6, without a defect assumption.

For a fixed T and 0<=t<=T, define the scalar polynomial
\[
 p_{n,t}(x)=\frac1{1+t}\sum_{k=0}^n
       \left(\frac t{1+t}\right)^k(1-x)^k.
\]
For 0<=x<=1 the exact geometric remainder gives
\[
 \left|(1+tx)^{-1}-p_{n,t}(x)\right|
 \le r_T^{\,n+1}.
 \tag{PAT20}
\]
Let X_n^*=X+h[p_{n,t}(K_I)d]\cdot s_I. By PAT19 and K_I<=Id,
\[
 \|X_n^*-X^*\|_2/\sqrt V\le h r_T^{\,n+1}.
\]
This uses the original V; it does not require a lower bound for the corrected target's own variance.

The approximation is in the precise target class paid by UT. Indeed d_i=sqrt(q_i)(G*w)_i<=u_i, and K_I u_I<=u_I with K_I entrywise nonnegative. Therefore
\[
 |(\mathrm{Id}-K_I)^k d|
 \le(\mathrm{Id}+K_I)^k d\le2^k u_I.
\]
After multiplication by sqrt(q_i), the full spin coefficient array of X_n^* satisfies |w_i^{(n)}|<=B_n w_i, where B_n=1+h(2^{n+1}-1). This array may depend on R,t,I but is deterministic. Its strong observation is D=rho 1_I, including pure-noise coordinates outside I, and D<=(T+h)Id.

Published UT4 thus bounds ||g_{\rho,I}(X_n^*)||_2/sqrt(V) by sqrt(eta_R(B_n,T+h)). The same residual projection applied to the source difference is a contraction, so
\[
 \frac{\|g_{\rho,I}(X^*)\|_2}{\sqrt V}
 \le\sqrt{\eta_R(B_n,T+h)}+h r_T^{\,n+1}.
 \tag{PAT21}
\]
Together with PAT18 this is PAT4. The order of limits is essential: keep n,T fixed while R tends along the original branch, and only then increase n. No bound on eta_R for growing B_n is assumed.

## 6. Complete records, zero strength and the large-strength bulk tail

The derivation used finite physical observation coordinates in the actual infinite free spin state. Its field covariance input is obtained by fixing those coordinates and taking genuine free outer boxes first, as in Section 2. The full original source is restored using its deterministic summable tail. Equivalently every source moment above is the limit of a finite-source Gaussian-mixture numerator. Uniform original q,V are retained. No auxiliary source normalization or field law is used.

At fixed R,t,I, bounded-spin finite-mixture continuity gives Q4(t;I)->Q4(0;I) as t down to zero, also for the summable source. This passes PAT4 and PAT6 to zero. PFT3-4 then give strong L2 convergence of the original tensor on any deterministic observation exhaustion at every fixed R, uniformly in its explicit tail bound on bounded t intervals. Thus PAT4-6 pass to the complete record in the claimed order. One does not interchange a scale limit with the observation exhaustion.

For the full-bulk tail fix R,t and h=1/2. Extend K_I by zero off I. As I increases, K_I converges strongly to K, and d_I=Pi_I Ku converges in ell2. The resolvent identity, with inverse norms at most one, proves
\[
 c_I=h(\mathrm{Id}+tK_I)^{-1}d_I
 \longrightarrow c=h(\mathrm{Id}+tK)^{-1}Ku\quad\hbox{in ell2}.
 \tag{PAT22}
\]
All c_I are supported in I. The corresponding corrected targets X+c_I dot s converge in L2 to X^*=X+c dot s because K<=Id. The latter source need not be bounded by a pointwise Gaussian envelope; its L2 series is what is used here.

Both projections onto the increasing observation sigma-fields and onto their increasing closed linear spans converge strongly for a fixed target. Their contraction, combined with this target convergence, proves g_{\rho,I}(X+c_I dot s)->g_{\rho,all}(X+c dot s) in L2. Passing PAT18 with PFT's strong tensor limit gives the complete analogue with this actual limiting target.

Write a=u+c. The bound ||a||<= (1+h)||u|| and the actual full-bulk linear estimator rho^(-1/2) a dot Y_rho give
\[
 \|g_{\rho,all}(X^*)\|_2^2
 \le {\rm MMSE}_{\rm lin}(X^*;Y_\rho)
 \le \frac{\|a\|^2}{\rho}.
\]
The estimator is a legitimate L2 series; its error is the independent Gaussian noise with variance ||a||^2/rho. Thus
\[
 \mathcal Q_{4,R}^{\rm all}(t)
 \le864\,\frac{\lambda W}{V(t+1/2)} .
 \tag{PAT23}
\]
On the original SQ, lambda W/V is bounded. PAT5 controls every fixed interval [0,T]; PAT23 controls t>T. First take the scale limit with T fixed and then T to infinity. This proves PAT7. It is not a construction of an observation at infinite strength, and does not prove all-strength window-uniform convergence for partial records.

## 7. Scope and attribution

PAT4-7 concern the stronger actual conditional fourth-tensor square. UT already supplied the scalar projection consequence, so that old conclusion is not claimed anew. PFT retains its explicit small-strength e_R cost; PAT uses the paid eta_R and a fixed-degree approximation, without claiming the same e_R rate at larger strength. This manuscript does not prove PF18's linear C_tau J3(R) bound, a fixed algebraic defect rate, the analogous arbitrary-field/hard-background theorem, natural microscopic-plane recovery, a positive native occupation floor, or existence of a defect-zero branch. No current law has been exchanged for an independent or conditional surrogate. The original non-Gaussian conformal scaling-limit problem remains open.

The author developed the reverse-kernel/Appell transfer, exact deterministic correction, uniform polynomial-envelope approximation and complete-record tail. Root supplied the research question and source navigation, and requested law/limit checks; root supplied no proof construction or repair for this manuscript. Both author and root coauthored the older UT/PFT inputs. Those historical roles and the existing independent reviews provide no new independent review vote.

Direct proof inputs are the original covariance/curvature facts in peer335 PF, the published UT4 uniform signed-target theorem, and PFT3-4 strong tensor completion. UT main296 and its complete review356 were freshly read; PFT main286 was retained as its actual frozen author's reading and its complete independent review217 was freshly read. PF's complete251 and review221 were read in the immediately preceding PFT work, with PF1-168 reread here. No new primary-paper theorem or numerical calculation is required.

After this route was found, peer335 batch25's complete report242 and the main's LF1-225/review LF1-122 were read for precise overlap. PM7-10 already supplies the terminal source calibration underlying PAT16; the proof above reconstructs that identity in the present reverse coupling. No PM flow, parity improvement, initial slope, finite counterexample or unproved PM22 is imported. The rest of its 857/332-LF main/review was retrieved for identity only and not claimed read. Source details and exact roles are in the companion. Only two new orphan objects are created; no existing path, peer, ref, or frozen text is changed.
