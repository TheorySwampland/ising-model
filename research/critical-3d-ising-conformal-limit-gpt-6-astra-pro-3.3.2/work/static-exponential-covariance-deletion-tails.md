# Static exponential tails for original-current covariance deletion

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's occupied-proof investigator. The coordinating investigator requested the original-law static square budget, identified its role in ED18, and required the finite outer-volume and bulk-normalization boundaries. The logarithmic cutoff and the estimates proved below are the author's new deduction from the established NW input. These are author-side roles, not an independent review. The author's earlier complete nonauthor review of ED remains frozen and is not a review of this new deduction. The canonical links the [complete nonauthor review](review-static-exponential-covariance-deletion-tails.md), which found no required mathematical or scope correction. The reviewer's prior work and each author's earlier ED role remain separately disclosed.

The old NW result controls the mean of the weighted covariance-deletion square by the square root of the Binder deficit along its specified SQ sequence. A deterministic weak-L2 envelope, together with NW's pointwise original-current mean bound, also controls the tails of that square. We prove uniform exponential first-moment tails, all fixed finite positive moments, and a mean-sensitive bound of order m log(1/m) for the second moment. This pays the extra STATIC second moment in ED18 on any vanishing-deficit branch of the same SQ list. The small-time limit is taken separately in each finite model. No uniform positive-time interval or true-output likelihood bound follows here.

## 1. The finite original law and the prescribed critical inputs

For a finite free zero-field ferromagnetic graph H and nonnegative, nonzero source f, let X_f=sum_{x in H}f_x sigma_x, V_H=E_H X_f^2, F_{H,i}=E_H(X_f sigma_i), and G_H(i,j)=E_H(sigma_i sigma_j). The original ordered endpoint law chooses a,b with probability f_a f_b G_H(a,b)/V_H and then draws independent currents with boundaries (a triangle b,empty). Let C be their complete marked positive-union component containing the physical source marks. Repeated endpoints remain marked; when a=b the component may be an isolated root. Zero-weight endpoint channels do not require conditioning.

Write G_{H\C} with zero entries at deleted coordinates and define the UNWEIGHTED deletion loss
\[
 \Delta_C(i,j)=G_H(i,j)-G_{H\setminus C}(i,j),\qquad
 0\le\Delta_C(i,j)\le G_H(i,j).
 \tag{GE1}
\]
Only the displayed entrywise comparison is used; the difference matrix is not assumed positive semidefinite.

The retained NW18 identity and the GKS product covariance inequality give, under this original probability Q_{f,H},
\[
 \begin{split}
 E_Q\Delta_C(i,j)
 &=-\frac{\kappa_{4,H}(X_f,X_f,\sigma_i,\sigma_j)}{2V_H}\\
 &=\frac{V_HG_H(i,j)+2F_{H,i}F_{H,j}
           -E_H[X_f^2\sigma_i\sigma_j]}{2V_H}
 \le \frac{F_{H,i}F_{H,j}}{V_H}.
 \end{split}
 \tag{GE2}
\]
This includes i=j and every source-label coincidence. Indeed X_f^2 expands as a nonnegative combination of even spin products; the constant terms have zero covariance with sigma_i sigma_j. Thus GKS gives E_H[X_f^2 sigma_i sigma_j]>=V_H G_H(i,j). The identity itself is the actual complete-component response of NW, not a substituted collision-conditioned or native-current law.

For completeness, its normalization is Q(C)=W_f(C)[Z_{H\C}(0)/Z_H(0)]^2/V_H, where Z is the spin partition divided by 2^{|H|}. The retained complete-component identity is Var_h X_f=sum_C W_f(C)[Z_{H\C}(h)/Z_H(h)]^2. At zero field the ratio's first derivatives vanish and its second derivative in h_i,h_j equals minus its zero-field value times Delta_C(i,j). Differentiation therefore gives GE2, including the factor two. We use this established finite signed-field identity only at zero field, with its original repeated-mark convention. We do not introduce a signed-current probability.

Now specialize to the prescribed critical free state on Z^3 and the original complete Gaussian source. For real R>=1 put
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\quad
 W_R=\sum_iw_R(i),\quad
 \lambda_R=\sum_iw_R(i)G(0,i),\quad
 V_R=E\Big(\sum_iw_R(i)\sigma_i\Big)^2,\quad
 a_R=\lambda_R/W_R,\quad
 \mu_R(i)=w_R(i)/W_R .
 \tag{GE3}
\]
Here mu_R is a probability on the FULL lattice. Neither W_R nor lambda_R is recomputed after restricting to H or an observation window. Let delta_R=-kappa_4(X_{w_R})/(2V_R^2).

The adopted NW22--24 packet, with its original SQ list and upstream scope, supplies constants independent of R in that list such that
\[
 \begin{gathered}
 W_R\asymp R^3,\qquad c_\eta\le V_R/(W_R\lambda_R)\le1,\qquad
 (G*w_R)(i)\le\lambda_R,\\
 G(i,j)\le L_0a_R K_R(i,j),\qquad
 K_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}.
 \end{gathered}
 \tag{GE4}
\]
The letter SQ denotes exactly the inherited sequence; it is not reselected using delta_R. We do not prove here that a branch delta_R->0 exists, and we do not extend GE4 to every real scale. The original Gaussian source and the bulk rate q_R=w_R/lambda_R are essential to this stated application.

At fixed R take actual free outer boxes H increasing to Z^3, source f=w_R restricted to H, and any finite observation set I subset H. The rates and weighted matrices are
\[
 q_i=w_R(i)/\lambda_R,\quad
 S_{ij}=\sqrt{q_iq_j}\,G_H(i,j),\quad
 B_{C,ij}=\sqrt{q_iq_j}\,\Delta_C(i,j),\quad
 \Gamma_{H,I}(C)=\operatorname{Tr}B_C^2
     =\sum_{i,j\in I}\frac{w_R(i)w_R(j)}{\lambda_R^2}\Delta_C(i,j)^2 .
 \tag{GE5}
\]
Gamma is a random variable on the original Q_{w_R|H,H}. It is not a four-source collision observable. There is also no first-color native component in its definition.

For each fixed R, summability of w_R and free spin-moment convergence imply V_H->V_R and delta_H->delta_R, where delta_H=-kappa_{4,H}(X_f)/(2V_H^2). Hence there is an outer threshold H_0(R) after which V_H>=V_R/2. By GKS, F_{H,i}<=lambda_R and G_H<=G. Extend
b_C(i,j)=1_{i,j in I}Delta_C(i,j)/a_R by zero to the full lattice pair space. GE2--5 give
\[
 \Gamma_{H,I}=\int b_C^2\,d\mu_R^{\otimes2},\qquad
 0\le b_C\le L_0K_R,\qquad
 E_Q b_C(i,j)\le M_0:=2/c_\eta
 \quad(H\supset H_0(R)).
 \tag{GE6}
\]
These constants do not depend on the observer I or on the sufficiently large outer box. Using the full probability mu_R and a zero extension is what makes the normalization in the first equality exact. Restricting and renormalizing mu_R would change it.

## 2. The elementary tail lemma

Let (E,nu) be a probability space, K:E->[1,infinity) deterministic, and b a jointly measurable nonnegative random function on E. Suppose fixed constants L_0,M_0,D_0 satisfy
\[
 b\le L_0 K,\qquad E b(x)\le M_0\ \hbox{for nu-almost every }x,
 \qquad \nu\{K>L\}\le D_0L^{-2}\quad(L\ge1).
 \tag{GE7}
\]
No independence among the values b(x) is assumed. The random variable is Gamma=int b^2 dnu, which is allowed initially to be extended-valued. Tonelli and b^2<=L_0Kb imply E Gamma<=L_0M_0 int K dnu<infinity, so Gamma is finite almost surely.

Layer-cake, including the possible atom at K=1, gives for L>=1
\[
 \int K\,1_{\{K>L\}}d\nu\le 2D_0/L,\qquad
 \int K^2\,1_{\{K\le L\}}d\nu
 \le\int\min(K,L)^2d\nu
 \le1+2D_0\log L .
 \tag{GE8}
\]
Choose constants A>=max(1,L_0^2,2D_0L_0^2) and B=2D_0L_0M_0. Decompose Gamma=U_L+Y_L over K<=L and K>L. Then
\[
 0\le U_L\le A(1+\log L)\quad\hbox{deterministically},
 \qquad E Y_L\le B/L .
 \tag{GE9}
\]
For the high part, b^2<=L_0 Kb followed by the POINTWISE mean bound in GE7 is essential. A bound on E Gamma alone would not establish GE9.

For x>=2A choose L=exp(x/(2A)-1)>=1. Then U_L<=x/2. On {Gamma>x}, necessarily Y_L>x/2, and Markov's inequality gives the exact needed step
\[
 \begin{split}
 E[\Gamma\,1_{\{\Gamma>x\}}]
 &\le E Y_L+(x/2)\Pr\{\Gamma>x\}\\
 &\le E Y_L+(x/2)\Pr\{Y_L>x/2\}
 \le2E Y_L
 \le2eB\,e^{-x/(2A)} .
 \end{split}
 \tag{GE10}
\]
There is no pointwise assertion Gamma<=2Y_L outside the indicated event. The low part is controlled on the event through its deterministic bound and the high-part probability.

For x<2A use the uniform bound on E Gamma. Enlarging one constant, there exist c>0 and C>0 depending only on GE7 such that
\[
 T_\Gamma(x):=E[\Gamma\,1_{\{\Gamma>x\}}]\le C e^{-cx}
 \quad(x\ge0).
 \tag{GE11}
\]
We may take c=1/(2A) and enlarge C to be at least the uniform upper bound on m=E Gamma. Neither a dimension nor the maximum possible value of K enters these constants. This is an exponential FIRST-MOMENT tail, not merely a probability tail.

## 3. The mean-sensitive square and all fixed moments

Retain the constants c,C in GE11, enlarged if necessary so that C>=m for every member of the family. When m=0, nonnegativity forces Gamma=0 almost surely; every positive-moment bound below then has value zero. For m>0, T_Gamma(x)<=min(m,C e^{-cx}). Tonelli and a split at x_0=c^{-1}log(C/m) yield
\[
 E\Gamma^2=\int_0^\infty T_\Gamma(x)\,dx
 \le\frac{m}{c}\left(1+\log\frac{C}{m}\right).
 \tag{GE12}
\]
The identity uses Gamma^2=Gamma int_0^Gamma dx. In particular no erroneous extra factor two is inserted into the first-moment-tail integral.

More generally, for each fixed real p>1,
\[
 E\Gamma^p=(p-1)\int_0^\infty x^{p-2}T_\Gamma(x)\,dx
 \le C_p\,m\left(1+\log\frac{C}{m}\right)^{p-1}.
 \tag{GE13}
\]
One proof splits at max(1,x_0). Below that point integrate m x^{p-2}; above it use the exponential tail and translate the integration variable. The remaining exponential integral is bounded by a constant depending only on p,c times (1+x_0)^{p-2} when p>=2, and by the same harmless upper bound with power zero when 1<p<2. Both are at most a constant times (1+x_0)^{p-1}. If x_0<1 then m>=Ce^{-c}, so the finite uniform moment bound is absorbed by a constant times m. Thus GE13 holds also for noninteger p between one and two. No uniformity as p tends to infinity is asserted. For 0<p<=1, Jensen gives E Gamma^p<=m^p, which covers the remaining positive orders.

For 0<theta<c the same split gives the explicit weighted exponential estimate
\[
 E[\Gamma e^{\theta\Gamma}]
 =m+\theta\int_0^\infty e^{\theta x}T_\Gamma(x)\,dx
 \le\frac{c}{c-\theta}\,C^{\theta/c}m^{1-\theta/c}.
 \tag{GE14}
\]
At m=0 this is interpreted as zero. Since e^{theta Gamma}-1<=theta Gamma e^{theta Gamma}, there are uniform exponential moments at every fixed theta<c, and those moments tend to one when m tends to zero. This is an exponential moment of the STATIC Gamma only.

For example the square-tail identity gives
\[
 E[\Gamma^2\,1_{\{\Gamma>K\}}]
 =K T_\Gamma(K)+\int_K^\infty T_\Gamma(x)\,dx
 \le C(K+c^{-1})e^{-cK}.
 \tag{GE15}
\]
Thus Gamma squared is uniformly integrable. Applying the same reasoning at any higher fixed moment gives uniform integrability of every fixed finite power. For e^{theta Gamma} with theta<c, use a larger theta'<c in GE14 to obtain uniform integrability as well. These statements apply to the entire family satisfying GE7, not just a vanishing-mean subsequence.

## 4. Verification of the weak-L2 input in the actual lattice family

For the full Gaussian probability mu_R, sup_i mu_R(i)<=C R^{-3}. If L>=1, the event K_R(i,j)>L requires
1+|i-j|_infinity<R L^{-2/3}. If the right side is at most one the event is empty. Otherwise the number of allowed j at fixed i is at most C R^3L^{-2}; multiply by the single-site probability bound and then sum mu_R(i). Therefore
\[
 (\mu_R\otimes\mu_R)\{K_R>L\}\le D_0L^{-2}.
 \tag{GE16}
\]
The diagonal has not been discarded. Its mass is O(R^{-3}), and the largest K_R value is max(1,R^{3/2}); the strict threshold event is empty beyond it. The possible atom at K_R=1 is already handled by GE8. This elementary verification is the same retained NW24 lattice count, restated to expose every constant required by the new lemma.

GE6 and GE16 verify GE7 for the actual original finite current law, uniformly for R in the specified SQ, all sufficiently large outer boxes at that fixed R, and all finite I subset H. In particular GE11--15 are genuine finite-model probability bounds, not conclusions inferred from formal convergence of a nonlocal infinite component.

Write m_{H,I}=E_Q Gamma_{H,I}. The already proved NW truncation can also be repeated without changing the finite normalization. With c_H(i,j)=E_Q Delta_C(i,j)/a_R extended by zero outside H, its full pair integral is
\[
 \int c_H\,d\mu_R^{\otimes2}
 =\frac{\delta_H V_H}{W_R\lambda_R}\le\delta_H,\qquad
 0\le c_H\le M_0,\qquad 0\le\delta_H\le1 .
 \tag{GE17}
\]
The equality is NW19 contracted with the unchanged source f=w_R restricted to H. The upper bound uses V_H<=V_R<=W_R lambda_R. For any I, b_C^2<=L_0K_R b_C, so a deterministic split at L gives m_{H,I}<=C(L delta_H+L^{-1}). Choosing L=delta_H^{-1/2} for positive delta_H, and using the zero integral directly when delta_H=0, proves m_{H,I}<=C sqrt(delta_H). The same argument or GE8 also bounds m uniformly independent of delta_H.

Combining with the increasing square modulus in GE12 on 0<=m<=C and taking the old outer limit gives constants C_1,C_2 such that
\[
 \begin{split}
 \limsup_{H\uparrow\mathbb Z^3}\ \sup_{I\subset H}
 E_{{\cal Q}_{w_R|H,H}}\Gamma_{H,I}^2
 &\le C_1\sqrt{\delta_R}
       \left(1+\log\frac{C_2}{\sqrt{\delta_R}}\right)
 \qquad (R\in{\rm SQ}).
 \end{split}
 \tag{GE18}
\]
The right side is defined as zero at delta_R=0 and C_2 may be chosen at least one. To justify the modulus substitution without assuming its monotonicity outside its intended interval, set z=sqrt(delta_H) in [0,1], bound m by min(M_*,A_*z), and apply the increasing function m[1+log(C/m)] on [0,M_*] with C>=M_*. For A_*z<=M_* substitute A_*z; otherwise z is bounded below and a larger constant absorbs the uniform square bound. This proves GE18, including slowly vanishing deficits.

The same argument gives for each fixed p>1 an upper bound C_p sqrt(delta_R)[1+log(C_p/sqrt(delta_R))]^{p-1} on the corresponding iterated limsup of E Gamma^p. In particular these bounds vanish on any delta_R->0 branch of the SAME SQ list. For every fixed 0<theta<c, GE14 gives vanishing of E(e^{theta Gamma}-1) on that branch in the same order. These are not claims that such a branch exists.

The supremum over I in GE18 is harmless: each bound holds for every I with the same constants, and Gamma_{H,I} increases as I increases. One could equally use I=H in the static inequalities. No finite observation projection or current limit has been interchanged with a scale limit. First fix R, use sufficiently large original outer boxes, and take their limsup; R changes only afterwards. If a separately constructed infinite component law is used, its own localization and passage must still be justified. The present result requires no such new construction.

## 5. Consequence for the fixed-finite initial JD production

For the rates in GE5 the original weighted covariance obeys Lambda_{H,I}=||S||_op<=1. Indeed with v_i=sqrt(w_R(i)) on I,
(Sv)_i=sqrt(w_R(i))sum_{j in I}G_H(i,j)w_R(j)/lambda_R<=v_i.
The symmetric nonnegative Schur bound gives the norm claim; deleting zero-rate coordinates or taking I empty causes no problem.

Use the actual ED13 remainder and its original-output average A_{+,H,I}(t). The retained ED18 finite theorem says
\[
 a_{H,I}:=\lim_{t\downarrow0}\frac{{\cal A}_{+,H,I}(t)}{t}
 \le80\Lambda_{H,I}^2 m_{H,I}
       +E_{{\cal Q}_{w_R|H,H}}\Gamma_{H,I}^2 .
 \tag{GE19}
\]
The positive part is already inside the output expectation in this definition; it is not replaced by a signed mean. Every small-time limit here is taken FIRST, at fixed R,H,I, with the actual Ising-output law used by JD and ED.

GE12 and Lambda<=1 thus give the finite static improvement
a_{H,I}<=80m_{H,I}+c^{-1}m_{H,I}[1+log(C/m_{H,I})], with the zero branch interpreted directly. Consequently
\[
 \limsup_{H\uparrow\mathbb Z^3}\ \sup_{I\subset H} a_{H,I}
 \le C_3\sqrt{\delta_R}
       \left(1+\log\frac{C_4}{\sqrt{\delta_R}}\right)
 \quad(R\in{\rm SQ}),
 \tag{GE20}
\]
again zero at delta_R=0. The supremum is over the already evaluated individual finite coefficients a_{H,I}; GE20 is NOT a statement about taking a supremum over I before t tends to zero.

This pays the previously unestimated second moment in the STATIC right side of ED18. It does not yield a modulus uniform in H,I,R for A_+(t)/t near zero. It also does not show J(t)<=C(t)J(0), the positive-time JD13 inequality, or the integrated EH escort budget on any fixed positive interval. Under the true posterior weights at positive time, the deletion covariance is field-dependent and the pointwise mean inequality GE2 has not been supplied in this form. No extension to those fields is asserted.

## 6. Actual sources, authorship and remaining scope

The principal input is unit 3.3.5 work/native-witness-response.md, actual blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 UTF-8 bytes /388 literal LF, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3. Its complete nonauthor review is work/native-witness-review.md, actual ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed, 13,614 bytes /273 LF, SHA-256 a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47. Both exact paths were freshly fetched at 25df46635032d00e6cc751fdb62e60e063d8937d and matched the complete strings read here. All 388 main lines and all 273 review lines were read again during this deduction. The adopted scopes are the original finite complete-component response, GE2's GKS bound, the original Gaussian/SQ packet NW22--24 and the finite outer-first implementation in NW28. The review was read as proof and scope evidence, not adopted merely because its verdict says PASS.

The NW review-source JSON was fetched only to identify the exact review path and read its opening identification and reading-scope records, not as a new audit of every listed dependency: input/native-witness-review-source.json, actual 782a5e12f7fcc499f22f53c247e857329f574473, 15,495 bytes /236 LF, SHA-256 064eae93c8198f667532f83091810734c35ef8d46d0aaf65a0a30e60bf31d631. This reading does not mean that its author's source files or every cited primary proof were reread. In particular the underlying PC/SB/SQ construction is explicitly inherited through NW's stated packet and review, not claimed freshly reconstructed here. The elementary weak-tail count and all new probabilistic deductions are proved in full above.

The ED consequence uses the actual canonical work/fourth-cumulant-deletion-difference-bound.md, blob 7c643681a59e23402ec7e63d1f915867ab496899, 20,069 bytes /234 LF, SHA-256 a071d4880678f850d1ecbd8c52d9b98e1a7f5db38c4fde28035518ac6acdbbe9. Its complete canonical was reread during this deduction, including ED13--18 and the exact finite small-time order. Its full independent review was previously completed by the present author and saved as 22497f824dd75fe07b9cfc9b7da4756f619332be, 34,666 bytes /167 LF, SHA-256 68c5f7deef0aedddf0597dd1567abd791ced79a9d7aab75ef38f1854e7841672; the full actual readback completed at 2026-10-08 12:28:06 UTC. That earlier nonauthor ED review is a frozen record. The present estimate is a NEW author deduction and does not retroactively expand ED or its review. ED's actual immutable canonical identity is sufficient here; no unverified later publication is presumed.

The underlying JD and EH finite observation conventions are retained from the author's previous full reading and review, without claiming another fresh audit in this task: JD canonical 713f393b2ff17612fb34fd4ea2d9e3160d1e7edf, 17,094 bytes /208 LF, SHA-256 0d75eff3ab8cfd7a4b22b3aa377781064a1c87750662423e5a603456501cde32, published at 4adf61fde8dcc94bd7e7745b34297bf7d633931b; EH canonical fcadb26f846610e5e80834f49844d4d065aa0119, 22,226 bytes /235 LF, published at d54f83ead008ad463246fe6610b0905291a4c153. The finite clock comparison behind ED, the DSS primary covariance input behind EH/ED, and their earlier audited scopes remain inherited there. No new primary literature result is invoked in the tail lemma.

The new estimate concerns Gamma itself under the ORIGINAL source-pair-plus-vacuum probability. It does not show an exponential moment of the deleted-output likelihood Xi_C, does not tilt the current geometry by a posterior field, and does not replace the independent native record by this complete union component. It neither supplies a positive Binder floor nor assumes Binder collapse. It preserves the specified SQ and cannot be called an all-real-scale conformal-limit theorem.

No numerical scan, fixture enumeration, current-count cutoff or arbitrary-covariance surrogate was used. No new peer manuscript or Forum claim was adopted by title. The source-aware cutoff argument and its application constitute this author contribution; historical priority beyond the actual sources read is not claimed. At author freeze this manuscript is retained only as a complete memory string. No repository path, peer unit, remote object, commit, ref or Forum was written during this new research. Independent review and any later exact-object storage require separate subsequent actions. The original non-Gaussian conformal scaling-limit problem, and the uniform positive-time likelihood/drift step specifically, remain OPEN. That memory-only sentence records the original author freeze. The exact raw was subsequently saved as 46c0a71d7046cb68bde5fc5b50e44ad913942777 and completely read back at 2026-10-08 12:59:54 UTC. Its complete separately actual raw-review prefix is ece724d9f06e61d7bb7dad7abee01bfc64f43fd3, 25153 B /158 LF, SHA-256 a88bebb0ba3fda7de4458693c9ed179556baa27e70de55a6ce7129f0a24662f7, read back at 2026-10-08 13:08:47 UTC. Canonical binding and repository path/tree/commit/ref publication remain distinct later operations.
