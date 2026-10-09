# Guarded target secants and source-weighted core KL payment

Ising 3.3.3; author /root/foundation_audit; 2026-10-09 UTC. New author manuscript requiring complete separate nonauthor review. No earlier frozen packet or repository object is changed.

P32's reverse GKS bound controls both possible post-query target-insertion ratios. Combined with the already paid source-square variation bound, it pays a source-square KL account on the same prospectively covariance-guarded observation, including extreme original parity odds. The target coefficient is averaged against an actual ordinary covariance-loss submeasure of the original pair prior. Its mass is at most delta. Full Gaussian tails then give an explicit small-mass bound. The certified-core reference of CO also converts this payment into a discounted, origin-weighted KL estimate without a deterministic clock budget. Neither result removes its source or core weights, and neither includes an answer rejected by the prospective covariance guard.

## 1. Exact original laws and the guarded observation

Begin with a finite connected loopless free zero-field graph, common finite J>0 and t=tanh J. Degrees are at most a fixed integer Delta>=1. Take a nonzero nonnegative source w, unchanged after deletions, and write
\[
W=\sum_z w_z,\quad F_z=E_G[\sigma_zX_w],\quad
V=E_GX_w^2,\quad \delta=-\kappa_4(X_w)/(2V^2),\quad
c=3-2\delta,\quad \pi_{xy}=w_xw_yG_0(x,y)/V.
\tag{CK1}
\]
Here G0 is the original covariance, 0<=delta<=1 and 1<=c<=3. All ordered physical marks and repetitions remain in the sums; spin-source sets alone use symmetric difference.

Use exactly SFN/DH/CP's P and Q. Under P the generating pair (a,b) and target pair (x,y) are independent draws from pi, and the currents have sources (a triangle b,empty). Q has four-mark density w_aw_bw_xw_y g_G(a triangle b triangle x triangle y)/(cV^2), changes only the first current source to a triangle b triangle x triangle y, and keeps the original nominal (a triangle b,empty) two-color NS rule. The common T is ordinary nominal completion or the prefix before a target-separating deletion; its separating answer is not observed.

P32 uses the proper finite measure N1 and density Z_GI. The exact translation, throughout this manuscript, is
\[
N_1=cQ,\qquad Z_{\rm GI}=cZ_{\rm DH},\qquad
Z_{{\rm DH},k}=\frac{r_k}{cG_0(x,y)}.
\tag{CK2}
\]
Its successful conditional source law, also called Q in some older peer notation, is a different measure. All expectations below use the normalized full Q of CK2. Thus P32's unnormalized query-KL account equals c times the corresponding Q account.

Fix 0<rho<1 and a legitimate common observation sigma<=T with the original kernels and
\[
G_{H_{k+1}}(x,y)\ge\rho G_0(x,y)
\quad\hbox{for every query actually observed at }k<\sigma.
\tag{CK3}
\]
For example take P32's prospective covariance guard, optionally combined with its likelihood crossing stop and additional original predictable restrictions. The next deleted graph is known before either answer. An edge failing CK3 is not read. An answer which is read and then causes a likelihood or other permitted exit remains counted. This class has terminal covariance at least rho G0, as in GI3. It does not include the full HC/RB first-exit observation when its final answer drives covariance below that threshold.

Let B_k be any valid CP consistent target-retaining core, with B0=G, projected nominal first source A_k and s_k=g_{B_k}(A_k)>0. No certified-root restriction is needed until Section 5. Ordinary component/attachment factorization makes every exterior query cost zero. The local kernels, insertion ratio and target covariance decrement of an internal query are their true core values. Both colors and their full exterior history remain in the actual law; this is no core restart.

## 2. A target-covariance secant for the actual Bernoulli kernels

Consider an internal nonbridge e=uv and D=B_k-e. Put
\[
a=g_D(A_k),\quad b=g_D(A_k\triangle uv),\quad
a'=g_D(A_k\triangle xy),\quad b'=g_D(A_k\triangle uv\triangle xy),
\quad g=G_D(x,y)>0,\quad\gamma=G_D(u,v)>0.
\]
All four source correlations are positive because deleting a nonbridge preserves component feasibility. The genuine kernels and response are
\[
p=\frac{tb}{a+tb},\qquad q=\frac{tb'}{a'+tb'},\qquad
r=\frac{a'+tb'}{a+tb},\qquad s=\frac{a+tb}{1+t\gamma}.
\tag{CK4}
\]
P32 GI4/TP22 applies separately to the sources A_k and A_k triangle uv:
\[
g\le a'/a\le g^{-1},\qquad
g\le b'/b\le g^{-1}.
\]
Consequently
\[
\left|\operatorname{logit}q-\operatorname{logit}p\right|
=\left|\log\frac{b'/b}{a'/a}\right|
\le 2\log(1/g).
\]
The exact Jeffreys identity from AD15 and nonnegativity of the reverse KL prove
\[
\boxed{\quad
\mathcal D_k:=D(\operatorname{Ber}q\Vert\operatorname{Ber}p)
\le 2\log(1/G_D(x,y))\,|q-p|.
\quad}
\tag{CK5}
\]
When x=y, g=1 and both sides are zero. Coincident source/target/query labels need no distinctness assumption. An allowed bridge has p=q and zero KL; an excluded separating bridge is not observed. In the actual core decomposition the post-deletion target covariance g is exactly G_(H_k-e)(x,y), since one-vertex exterior pieces have no vacuum target factor.

This uses the target pair, whereas the already established P2/AD13–17 comparisons use the queried endpoints or a genuine alternate path. In particular one may retain the minimum of the coefficients 2log(1/g), 2log(1/gamma), the actual detour coefficient and the old original-p chord coefficient whenever applicable. Only CK5 is used below. No uniform lower bound for p, 1-p, gamma or a deleted-core source correlation has been asserted. The actual finite coupling by itself does not supply any such bound.

Set the nonnegative function of original target marks
\[
B_{xy}:=\log\frac1{\rho G_0(x,y)}.
\tag{CK6}
\]
This B is a logarithmic coefficient, not P32's likelihood ceiling 1/(rho G0^2). CK3 makes CK5 at most 2B_xy |q-p|. It is a pathwise marked bound on each allowed query, not a moment estimate for an initial variable wrongly assigned to late histories.

SFN8 and CP13's local target-preserving application give
\[
s_k^2 r_k|q_k-p_k|
\le\frac{\Delta_{xy,k}}{1+t\gamma_k}\le\Delta_{xy,k},
\quad\Delta_{xy,k}=G_{H_k}(x,y)-G_{H_k-e_k}(x,y).
\]
Thus on every observed nonbridge
\[
\boxed{\quad s_k^2r_k\mathcal D_k\le2B_{xy}\Delta_{xy,k}.\quad}
\tag{CK7}
\]
The source normalization is present as s_k^2. The projected source and core may depend on the target marks, as in CP; the proof is target by target before summation.

## 3. The ordinary loss submeasure pays the original average

Let mu be the unchanged ordinary generating experiment, with its entire nominal observation tau. Define a measure on ordered target pairs by
\[
\nu(x,y)=\frac{w_xw_y}{V}
 E_\mu\sum_{k<\tau}\Delta_{xy,k}.
\tag{CK8}
\]
All ordinary queries, including bridges, are permitted in this positive majorant. Finite telescoping, or bounded horizons followed by monotone convergence, gives
\[
0\le\nu\le\pi,\qquad \nu(1)=l\le\delta.
\tag{CK9}
\]
Indeed each pathwise total target loss is at most the original G0(x,y); its full weighted sum is exactly the ordinary relative variance loss l already paid by SP/SFN. Neither a new target draw nor independence of a lost target from the record is used.

The proper prefix density in CK2 cancels the original target covariance against pi. SFN10 holds equally with any nonnegative local KL cost, first through bounded histories. Applying CK7 and dropping only nonnegative history restrictions yields
\[
\boxed{\quad
E_Q\sum_{k<\sigma,\,\mathrm{nb}}s_k^2\mathcal D_k
\le \frac2c\int B_{xy}\,d\nu(x,y).
\quad}
\tag{CK10}
\]
The time mask sigma may depend on the targets, both observed colors and the actual graphs. It is retained before the majorization by the full ordinary loss. The measure nu is defined under mu, not under Q, and its mass is l, not c or the successful/crossing mass from P32. This distinction provides the small-deficit factor absent from the unweighted whole-phase ceiling.

For any fixed epsilon_s>0, restricting CK10 to the actual sector s_k>=epsilon_s proves
\[
E_Q\sum_{k<\sigma,\,\mathrm{nb}}1_{\{s_k\ge\epsilon_s\}}\mathcal D_k
\le\frac2{c\epsilon_s^2}\int B\,d\nu.
\tag{CK11}
\]
There is no additional balanced-parity-odds condition in CK11. This pays the prospective-guarded strong-source sector at all original odds; it gives no lower bound for that sector's critical frequency and no estimate for its small-source complement.

## 4. Full Gaussian mark selection, with the loss mass retained

Now take the original full Gaussian w_R(z)=exp(-|z|_2^2/(2R^2)) on the actual free critical cubic lattice at a fixed real R>=1. IM4–7 give the original endpoint marginal rho_R(z)=w_RF_R/V_R<=C R^-3 exp(-|z|_2^2/(2R^2)). Use a different symbol Y for target distance:
\[
Y(x,y)=\frac{|x|_1+|y|_1}{R}.
\]
There are fixed a0>0 and C0>=e such that
\[
E_{\pi_R}e^{a_0Y^2}\le C_0.
\tag{CK12}
\]
For example Y^2<=6(|x|_2^2+|y|_2^2)/R^2. The arithmetic-geometric mean bound on the exponential reduces the joint expectation to the sum of one-coordinate exponential moments, and a0<1/24 leaves Gaussian decay. No independence of the two targets is needed.

For any submeasure nu<=pi of mass 0<l<=1, its normalized density is at most 1/l. Jensen gives
\[
\exp\left(a_0\int Y^2\,d\nu/l\right)
\le\int e^{a_0Y^2}\,d\nu/l\le C_0/l,
\qquad
\int Y\,d\nu\le l\sqrt{a_0^{-1}\log(C_0/l)}.
\tag{CK13}
\]
This is an actual loss-selected target estimate. It does not require the loss event or time to be independent of the marks. At l=0 every nu integral is zero and all subsequent expressions use the continuous zero convention.

The original path bound G0(x,y)>=t^{|x-y|_1} therefore gives, at every real R>=1 without H,
\[
\int B\,d\nu
\le l\log(1/\rho)+C_t Rl\sqrt{\log(e/l)},\qquad
\int B\,d\pi\le\log(1/\rho)+C_tR.
\tag{CK14}
\]
These are finite full-Gaussian bounds, not source truncations. Constants are independent of R and l.

For the sharper comparison impose exactly the one fixed IM-H envelope on its existing family of real scales. Put S_R=log(2+R^3/Theta_R), with Theta_R=F_R(0). IM13 applies only to the original covariance and yields log(1/G0(x,y))<=S_R+C_H+C_HY. Hence
\[
\boxed{\begin{aligned}
J_\nu:=\int B\,d\nu
&\le l[\log(1/\rho)+S_R+C_H\sqrt{\log(e/l)}],\\
J_\pi:=\int B\,d\pi
&\le\log(1/\rho)+S_R+C_H.
\end{aligned}}\tag{CK15}
\]
Constants can be enlarged to cover bounded real scales and absorb the constant term. No new H family or intersection with a hypothetical collapse list is formed. The function l sqrt(log(e/l)) increases on [0,1], so one may replace l by delta in the first upper bound. In particular CK10 is a true source-square KL budget of order delta[log(1/rho)+S_R+sqrt(log(e/delta))] on that exact family.

P32 GI24 gives an unweighted whole-phase upper bound whose scale term has the old successful mass as coefficient. CK10/15 instead pays a source-weighted account with the ordinary loss mass. Neither assertion implies the other's stronger scope by discarding its retained factor. A quantitative rate contradiction for the original problem is not supplied.

## 5. A certified-core discounted KL consequence

This section additionally uses CO's full theorem for the certified-root erasure rule and B0=G. Its separate complete nonauthor review reached PASS with zero mandatory changes before this CK freeze; that entire 138-LF review was then read and is bound here. It is not a review of CK. The rule only erases a one-vertex attachment at a vertex already connected to a or b by historical positive edges that were queried inside the core. The actual exterior kernels and every post-answer common theta killing remain in that theorem.

Write L'_k=cG0(x,y)e^{-C_k^B}/s'_k, as in CP/CO. Let sigma satisfy CK3 and additionally pre-query Z_DH,k<M on its counted sector. Its last allowed likelihood-crossing answer is still counted. CO realizes L'_kdQ as a common killed reference of initial mass alpha=W^2/V, with independent initial roots drawn from w/W and targets drawn from pi. Its pathwise internal-origin occupation is bounded by Delta times the sum of the two original physical FK cluster masses.

Multiply that pathwise bound by the nonnegative initial target function B_xy. The root/target independence holds in this auxiliary initial sampling, not in Q's four-mark prior. Since the physical FK configuration is also sampled independently before running the target-dependent rule, the root average gives
\[
E_Q\sum_{k<T}I_k L'_kw(z_k)B_{xy}
\le2\Delta W J_\pi.
\tag{CK16}
\]
Survival and core choices may depend on targets and FK; no independence after conditioning on those events is invoked. This is exactly CO8's pathwise majorant followed by its original initial average.

On the guarded sector CK5 gives D_k<=2B_xy since |q-p|<=1. Also e^{-C^B}/s=Z_DH L'. Consequently
\[
E_Q\sum_{k<\sigma,\,\mathrm{nb}}
\frac{w(z_k)e^{-C_k^B}}{s_k}\mathcal D_k
\le4\Delta MW J_\pi.
\tag{CK17}
\]
Apply Holder with exponents 3 and 3/2 to the genuine time-labelled measure D_kdQ and use CK10:
\[
\boxed{\quad
E_Q\sum_{k<\sigma,\,\mathrm{nb}}
\bigl(w(z_k)e^{-C_k^B}\bigr)^{2/3}\mathcal D_k
\le (2J_\nu/c)^{1/3}(4\Delta MWJ_\pi)^{2/3}.
\quad}\tag{CK18}
\]
The exact factorization is (s^2)^(1/3)(we^{-C^B}/s)^(2/3)=(we^{-C^B})^(2/3). Bounded history truncation followed by nonnegative convergence handles a cost measure which is not known finite before the estimate. No deterministic clock budget or expected query count is inserted. CK14 or CK15 makes both right-hand factors finite for the original full Gaussian. Delta=6 in the actual cubic case.

The crucial differences from CO's TV consequence are the genuine KL cost on both sides of Holder and the original target factors J_nu,J_pi paid separately. Replacing D_k by |q-p| without proving these factors would be invalid. The source-square factor has been interpolated, but the core discount and Gaussian origin weight remain. The inverse reference tilt is still 1/L'=Z_DH e^{C^B}s. Neither CK18 nor P32 cancels it.

## 6. Scope, limits and remaining payment

Every finite local formula holds with arbitrary feasible projected source and all repeated marks. For the actual critical model, first fix physical marks and a finite actual deleted prefix. Feasible source correlations and true one-vertex factors pass through the inherited NS/DH/CP free-box construction. Apply the two GKS inequalities on the actual post-deletion graph; no H envelope is used there. The guard and erasure rules are imposed on the already constructed prefix law, without passing a discontinuous chosen-core or threshold indicator through an unproved weak limit.

Next use bounded histories, finite nonnegative target sums and the proper prefix identity. The ordinary loss measure is dominated pairwise by the original pi. Positive convergence yields CK10 and the full actual nu. At each fixed R, IM's Gaussian bound pays its logarithmic target coefficient by CK12–14, with the complete original w,V,F,pi and Q retained. For CK18, CO supplies the actual reference occupation and the same order of critical/source limits. Only then use the stated IM-H family in CK15. No entropy continuity through an outer-box limit, terminal UI for L', or finite reference lifetime is assumed. P32's separate proper-density/UI theorem is not replaced by a claim of UI for the killed reference.

CK5 is valid before any nonseparating query, but CK6's initial-mark majorant needs the post-deletion covariance guard. In the ordinary HC/RB first-exit observation, the last allowed answer may have G_(H-e)(x,y)<rho G0. This answer retains its CK5 coefficient 2log(1/G_(H-e)(x,y)); it is not covered by CK10 with B_xy. Deleting it and calling the resulting cost the original HC/RB account would change the requested observation. No payment of that final low-covariance term is claimed here.

Likewise CO's certified-root geometry alone does not bound the deleted target covariance or any local odds. It certifies internal origin locations in the reference FK configuration. That suffices for CK16, while CK3 independently supplies the KL coefficient. This proof does not replace one premise by the other, and does not infer undeleted short plaquettes from the original ambient lattice. The all-odds source-square payment and CK11 genuinely enlarge the earlier strong-source-and-balanced-odds sector only within the prospective-guarded observation class.

The unweighted guarded whole KL already has P32's finite fixed-R and same-H logarithmic ceiling. The remaining rate problem there is not fixed-R integrability. The present source-square and discounted accounts leave the small-source/inverse-discount costs and source-scale factors intact. They do not give the required sublogarithmic rate for every hypothetical Gaussianizing branch, a positive delta floor, or the original non-Gaussian conformal scaling limit.

Before this author freeze, peer331 P33 was published and its HC, SA, complete review and report were read in full at fixed commit 54c00422ec49feb9ffc016ab7e60c7b707b82b2d. To avoid the existing own HC name collision, call its high-covariance theorem P33-HC here. It already pays the entire original guarded history on high original-covariance target marks, and on a hypothetical same-H collapse family obtains o(1) for G0>=d delta^q with fixed q<1. Its GKS implication further pays actual queries whose **full shifted** source U=S1 triangle xy has g_H(U)>=delta^alpha, alpha<1-theta/2, including all source-annihilation and the stated current-graph finite-boundary certificates. P33-SA separately gives an all-real guarded constant for the incident source-annihilation sector. Their distinct TIP-policy application is not transferred to the original NS law.

These are genuine previously paid unweighted sectors and take precedence over any claim that source-correlation payment is generally absent. Their mathematical object differs from CK10's arbitrary **nominal projected core** s=g_B(A), with actual ordinary-loss measure nu and mass l. In a CP factorization the full shifted correlation is chi s', whereas this weight is s^2. Neither chi nor the insertion ratio can be dropped to identify the two sectors. For instance the nominal-core-vacuum algebra has s=1 while the shifted core correlation is the small target covariance; this observation asserts no frequency for that sector. CK11 should be read with this distinction, not as a uniform improvement over P33's stronger conclusions on their own sectors.

The complete P33 proofs inspected do not state CK5/10's particular target-secant/loss-submeasure composition or CK18's certified-reference interpolation. This is a bounded formula comparison, not a repository-wide priority conclusion. P33's magnetic-saturation and high-target-mass proofs are not additional premises of CK1–18. Its paid cost may be removed from the same nonnegative residual in a later composition only with the same original stop and normalization; no such new capture or rate statement is asserted here. The four exact newly fetched bodies and their complete read scope are bound separately.

## 7. Attribution and author/reviewer boundary

P32 GI/TP and their complete review were read in full after their frozen intake. Its proper-law normalization, reverse GKS, prospective guard, whole-KL ceiling and actual rare/common overshoot results retain peer331 attribution. The later P33 full reads supply the preceding frontier comparison without a new review vote. AD's Jeffreys identity and true alternate-path odds, and peer334 P/T's endpoint/source secants, remain antecedents. No general GKS or scalar entropy inequality is claimed new. The new composition is the two post-answer target-ratio secant CK5, its target-wise source-square KL application, the actual loss submeasure average and full-Gaussian small-mass bound, and the stated CO interpolation.

SFN and CO are this author's prior work; CP was authored by new_unit_intake and independently reviewed by this author. Those roles do not certify this new manuscript. Root supplied only the research direction and received formula announcements, without any proof step. No other agent has supplied a derivation or repair for CK. This packet requires a separate complete nonauthor review, with its precise source and limit scope. All exact source copies, fresh/retained/selected reading ranges and current CO status are recorded separately.

The bounded local text searches and selected P/T checks are not full current-remote peer audits or a repository-wide priority claim. No old freeze is rewritten to anticipate P32 or this deduction. No mathematical program, graph enumeration, symbolic checker, simulation or numerical scan was used. Metadata hashing/copying, if run, uses uv run and is not mathematical evidence. All earlier objects and the repository remain unchanged.
