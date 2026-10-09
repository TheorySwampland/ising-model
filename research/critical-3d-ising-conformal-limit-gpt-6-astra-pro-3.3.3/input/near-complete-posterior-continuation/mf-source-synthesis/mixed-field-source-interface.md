# What one Gaussian source deficit already controls

Ising 3.3.3, 2026-10-09 UTC. Bounded source-interface memorandum by foundation_audit. This is a deduction and attribution record, not a claim of a new Gaussianity mechanism or an independent review of its ancestors. No repository or earlier frozen object is changed. The original non-Gaussian conformal-limit problem remains open.

The old results already pay the static finite-projection bridge. FO19–21 and peer 3.3.4 GD(3.2), (3.3), (5.2) supply all fixed mixed moments from one positive envelope. Peer 3.3.4 VF supplies actual distribution-space tightness and MT supplies all-moment passage. Their consequences below use the original Gaussian variance normalization. AH, AE, UT and PAT concern stronger conditional-observation questions and are not needed to prove static joint Gaussianity. Thus this memorandum does not repackage those old results as a new posterior theorem.

## 1. Exact original source and the old positive-envelope payment

Use the prescribed infinite critical free zero-field nearest-neighbor Ising state on Z^3. At every real R>=1 put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad V_R=EX_R^2>0,\quad
 D_R=-\kappa_4(X_R),\quad \delta_R=D_R/(2V_R^2).
 \tag{MF1}
\]
The scale assumption, only when a vanishing conclusion is drawn, is the specified branch of the already fixed SQ list R_j=floor(n_j/16), with delta_R->0. SQ9–14 define that list. Neither its intersection with another selector nor the existence of a deficit-zero branch is proved. The finite/source inequalities below hold before any SQ restriction.

For a fixed number d of deterministic real coefficient arrays, allow dependence on R and assume |f_i(x)|<=C_i w_R(x), with fixed finite C_i. Define Y_i=V_R^(-1/2) sum_x f_i(x)sigma_x and Sigma_R(i,j)=EY_iY_j. Positivity gives |Sigma_R(i,j)|<=C_i C_j. All source labels, including physical coincidences, are retained.

The old all-label Lebowitz sign immediately gives
\[
 |\kappa_4(Y_{i_1},Y_{i_2},Y_{i_3},Y_{i_4})|
 \le 2\delta_R\prod_{a=1}^4 C_{i_a}.
 \tag{MF2}
\]
The higher-order step does not require a higher-Ursell sign. Write S_2m for the ordinary spin moment and W_2m for its Wick pairing sum at a labelled tuple. The old current recursion gives W_2m-S_2m>=0 pointwise, even at repeated sites. Multiply by the absolute coefficients and then use the common Gaussian envelope in every slot. Summing yields, for every fixed m>=2,
\[
 \left|E\prod_{a=1}^{2m}Y_{i_a}
       -\operatorname{Wick}_{\Sigma_R}(i_1,\ldots,i_{2m})\right|
 \le 2 b_m\delta_R\prod_{a=1}^{2m}C_{i_a},\qquad
 b_m=\binom{2m}{4}(2m-5)!!.
 \tag{MF3}
\]
Indeed the resulting positive sum is at most prod(C_i) V_R^(-m) times [(2m-1)!! V_R^m-EX_R^(2m)], and FO19/GD(3.2) bounds the latter by b_m V_R^(m-2) D_R. Odd moments and odd Gaussian moments are both zero; order two agrees by definition. This is exactly the old positive Wick-gap/envelope argument, not polarization of an inequality into an unsupported coefficientwise fourth-defect measure bound. The withdrawn actual-Ising-spectator formula remains withdrawn.

For completeness, the old stronger absolute cumulant induction FO20–21 gives, for constants t_m depending only on fixed m,
\[
 |\kappa_{2m}(Y_{i_1},\ldots,Y_{i_{2m}})|
 \le 2t_m\delta_R\prod_aC_{i_a}.
 \tag{MF4}
\]
Its triangle inequality is taken before common positive-source summation; it allows arbitrary signs of cumulants above order four. No new uniform mixed-source hypothesis is needed for MF2–4.

The explicitly summable version is useful for tracking the quantifiers. For z in C^d let L(z)=sum_i C_i |z_i|. Applying MF3 to the scalar complex linear combination, and using
b_m/(2m)!=1/[24*2^(m-2)*(m-2)!], gives
\[
 \left|E e^{\sum_i z_iY_i}
          -e^{z^\mathsf T\Sigma_Rz/2}\right|
 \le {\delta_R\over12}L(z)^4 e^{L(z)^2/2}.
 \tag{MF5}
\]
This multivariate notation is a direct combination of old GD(3.3) and its signed-envelope mechanism GD(5.2), not a new Lee–Yang theorem for signed sources. The scalar positive-source constant 1/24 already appears in GD and its earlier peer repair. All series here converge absolutely: at fixed R the sources have deterministic summable bounds; the old Wick bounds also provide scale-uniform exponential control for bounded L. Sigma is bilinear in this formula, with no complex conjugation.

At fixed finite support, all algebra is first done on genuine finite free graphs. Exhaust free graphs at fixed source, then remove each summable source cutoff at fixed R. Moments and entire transforms pass by deterministic tails. Only then take the scale branch. There is no claim that a finite marginal is itself an Ising graph with only pair interactions.

## 2. Covariance-matched conclusions and the exact remaining covariance condition

Let Z_R be the centered d-dimensional Gaussian vector with covariance Sigma_R, allowing singular matrices. MF3 says that every fixed mixed polynomial moment of Y_R differs from that of Z_R by O(delta_R), uniformly over the displayed envelope class. MF5 gives locally uniform convergence of their entire transforms on C^d when delta_R->0. In particular their characteristic functions agree asymptotically on every fixed compact frequency set.

These are conclusions with a moving covariance. They do not assume or prove that Sigma_R converges. One may state equivalently that their bounded-Lipschitz distance tends to zero. To check this uniformly, any purported bad sequence has a further subsequence of covariance matrices converging in the compact set of positive semidefinite matrices with bounded entries. MF5 and the characteristic-function continuity criterion then force Y_R and Z_R to the same Gaussian vector, a contradiction. No such extracted covariance subsequence changes the full-branch assertion about distance to Z_R.

The same conclusion holds in every fixed finite Wasserstein order p>=1. The old positive-envelope Wick/subGaussian bounds give uniform absolute moments of every order for Y_R, and the Gaussian vectors have the same bounded covariance. Truncating |x|^p outside a large ball reduces Wasserstein convergence to weak convergence on a common compact ball. Likewise all mixed absolute moments of fixed positive real orders converge to those of the moving Gaussian vectors. There is no assertion uniform in the number of projections, moment order or unbounded C_i.

If Sigma_R->Sigma on the specified branch, then Y_R converges jointly, with all mixed moments and locally uniform entire transforms, to N(0,Sigma). Conversely, convergence of these finite-dimensional laws forces covariance convergence because their squares are uniformly integrable. Thus within the stated class a covariance limit, rather than a further high-moment or mixed-source assumption, is the remaining condition for one fixed joint Gaussian limit.

Normalization matters. These statements use sqrt(V_R) for every target. They do not automatically hold after division by each target's possibly much smaller own standard deviation. In the actual original spin law, the allowed array f_R(x)=1_{x=0} has its own standardized observable sigma_0, always a fair two-point spin. In original units sigma_0/sqrt(V_R) tends to zero since V_R>=sum_xw_R(x)^2 grows. This is an exact normalization boundary, not a counterexample to MF3 or to existence of the conditional deficit-collapse branch.

## 3. Uniform Schwartz tails and the existing S-prime compactness

Define the actual random tempered distribution, with its original Gaussian variance,
\[
 \Phi_R(\varphi)=V_R^{-1/2}\sum_x\varphi(x/R)\sigma_x,
 \qquad \varphi\in\mathcal S(\mathbb R^3).
 \tag{MF6}
\]
It is a continuous linear functional at each fixed R by absolute summability. It is not the field with a prescribed fixed power normalization from the original problem.

The old VF cube argument already supplies the needed uniformity, without even GW's critical sliding input. Let L=floor(R)>=1, s=L/R in [1/2,1], Q_L={0,...,L-1}^3, and Gamma_L^2=E(sum_{Q_L}sigma)^2. For a function h put p(h)=sum_{z in Z^3} sup_{u in z+[0,1]^3}|h(u)|. VF proves
\[
 \left\|\Gamma_L^{-1}\sum_x h(x/L)\sigma_x\right\|_2\le p(h),
 \tag{MF7}
\]
also for the coefficientwise absolute value. This uses translation invariance and the L2 triangle inequality for cubes, not independence. Since w_R>=e^(-3/2) on Q_L and G>=0, while g_s(u)=exp(-s^2|u|^2/2),
\[
 e^{-3}\Gamma_L^2\le V_R\le p(g_s)^2\Gamma_L^2,
 \qquad \sup_{1/2\le s\le1}p(g_s)<\infty.
 \tag{MF8}
\]
The upper bound is MF7 for the full source. Thus the change from block variance to Gaussian variance is bounded in both directions for every real R>=1. It is not an asymptotic power-law identification.

Writing varphi_s(u)=varphi(su), MF7–8 imply ||Phi_R(varphi)||_2<=e^(3/2)p(varphi_s), with the same bound for absolute coefficients. In particular, for any N>3 and M>=1,
\[
 \sup_{R\ge1}
 \left\|V_R^{-1/2}\sum_{|x|>MR}
                   \varphi(x/R)\sigma_x\right\|_2
 \le C_N\,s_N(\varphi)\,M^{3-N},\qquad
 s_N(\varphi)=\sup_u(1+|u|)^N|\varphi(u)|.
 \tag{MF9}
\]
To verify the uniform tail, sum the cube supremum only over cubes meeting |su|>M. Outside a fixed boundary enlargement those cubes have |z|>=cM. Their coefficients are bounded by C_N s_N(varphi)(1+|z|)^(-N), uniformly in s in [1/2,1]. The summable three-dimensional tail is C_N M^(3-N). The finitely many boundary cases for small M are absorbed into the constant. The nonsmooth indicator is only a coefficient cutoff, not asserted to be a Schwartz test. A smooth cutoff equal to one on the radius-M ball and zero outside radius-2M has the same error bound. Ordinary Wick domination upgrades MF9 to every fixed Lp norm, with a p-dependent constant.

For the exact question about GW and WS, they also suffice and give the sharper weight threshold N>5/2. GW4b proves V_(bR)<=C_5 b^5 V_R for every real R>=R_0 and b>=1; equivalently its lambda bound combined with WS5 and Gaussian volume comparisons yields that variance comparison. On the dyadic annulus 2^j M<|x|/R<=2^(j+1)M, the positive absolute coefficient is bounded by s_N(varphi)(2^j M)^(-N) and its support indicator is at most e^(1/2) w_(2^(j+1)MR). The L2 triangle inequality and GW4b give
\[
 \sup_{R\ge R_0}\|\text{the tail in MF9}\|_2
 \le C_N s_N(\varphi) M^{5/2-N}
             \sum_{j\ge0}2^{j(5/2-N)}
 \le C_N' s_N(\varphi)M^{5/2-N}.
 \tag{MF10}
\]
All annular bounds refer to the same infinite spin state and original V_R. The larger Gaussian sources here are positive deterministic majorants, not substituted physical source laws. GW's all-real quantifiers are exactly what permits these dilations; no assertion that the dilated radii lie on SQ is made or needed. The current memo only freshly reads GW1–GW5/GW4a–c and their complete proofs in LF1–210; its later propagation theorems are not premises. MF9 alone is already sufficient for Schwartz tests.

The actual S-prime tightness is credited to VF, not inferred from scalar tightness alone. For explicit normalization transfer, use its oscillator H=-Delta+|x|^2+1 and real product Hermite basis h_n, with eigenvalues lambda_n=2|n|+4. The old ladder/Sobolev proof gives p((h_n)_s)<=C lambda_n^3 uniformly for s in [1/2,1]. MF7–8 therefore give
\[
 \sup_{R\ge1}E\|\Phi_R\|_{-5}^2
 \le C\sum_{n\in\mathbb N^3}\lambda_n^{-4}<\infty.
 \tag{MF11}
\]
These are harmonic-oscillator Hilbert spaces, not unweighted Sobolev notation. A bounded H^(-5) ball is compact in H^(-6): above eigenvalue A the squared H^(-6) tail is at most A^(-2) times the squared H^(-5) norm. Markov gives tightness in separable H^(-6); its embedding in strong S-prime is continuous. VF proves that the Hermite coordinates represent the original distribution and its measurability. This argument preserves every real R and in particular the unchanged SQ list.

Fixed translations and fixed positive macroscopic dilations of tests are still Schwartz tests. Uniformity also holds when these parameters range over compact sets and the test family is bounded in Schwartz seminorms. In particular, if the original selected lattice mesh is written as 1/n with R=floor(n/16), the exact test conversion is varphi(x/n)=varphi_c(x/R), c=R/n->1/16. This is a bounded Schwartz family and keeps the same original V_R and SQ list; it does not change R to n in the source. No uniform claim over unbounded dilation ratios, translating a defect center while dropping its envelope cost, deleted graphs, or adaptive targets is inferred. Exact lattice translation invariance and approximation of a fixed real translation by lattice translations retain the usual stationary-limit conclusion, as already proved by VF; it does not establish continuous scale covariance.

## 4. All Schwartz projections, moving Gaussian fields and covariance uniqueness

For compactly supported varphi, there is a finite constant C_varphi with |varphi(u)|<=C_varphi exp(-|u|^2/2). Hence MF3–5 apply to the original Phi_R(varphi), with constants independent of R. For general fixed Schwartz tests use their smooth cutoffs at radius M. Keep M fixed while taking the original delta-collapse branch; then take M to infinity. MF9 and its all-Lp extension bound every mixed moment error by a finite product telescoping argument. They also bound differences of covariances and therefore of every fixed Wick polynomial. This proves covariance-matched mixed-moment convergence for all fixed Schwartz tests without a new mixed-source hypothesis.

Entire-transform convergence on complex compact sets follows in the same order. The old absolute-source subGaussian bound gives a uniform exponential moment for each fixed finite Schwartz family via MF7–9. For complex A,B, |exp(A)-exp(B)|<=|A-B|[exp(Re A)+exp(Re B)]. Cauchy–Schwarz and the doubled-real-source exponential bounds control the cutoff difference uniformly over compact complex parameters. Apply MF5 at fixed cutoff, then remove it. The same argument is uniform on any fixed bounded family in Schwartz space and any fixed number of tests; it does not sum an uncontrolled posterior-degree tail.

One may introduce, solely as a comparison law, a centered Gaussian lattice field with covariance G and form its field with the same V_R normalization. Call the resulting random distribution mathcal G_R. Positive definiteness of G defines its finite-dimensional laws; sampled Schwartz sums converge in L2 and the common Hermite bound MF11 gives its genuine H^(-6) realization. It has exactly the bilinear covariance form
\[
 B_R(\varphi,\psi)=V_R^{-1}\sum_{x,y}
       \varphi(x/R)\psi(y/R)G(x-y)
 \tag{MF12}
\]
of Phi_R. Both field families are tight in H^(-6). Their bounded-Lipschitz distance there tends to zero on the conditional branch. Indeed, along any sequence extract weak limits for both tight families. The fixed Hermite evaluation vectors have the same limiting Gaussian transforms by the preceding finite-projection argument; these countably many separating coordinates identify the two field laws. A bad-distance subsequence is impossible. This is a comparison of laws, not a replacement of an Ising prior in an observation or current experiment.

Every subsequential field law on this branch is therefore Gaussian and nonzero: with g(u)=exp(-|u|^2/2), E Phi_R(g)^2=1 exactly, and the uniform fourth moments pass this identity to a field limit. The Gaussian law may include a contact/white-noise covariance component. No contact-removal or separated-analyticity theorem is required for this implication.

An exact remaining static condition can now be stated. On this same deficit-collapse branch, convergence of B_R(varphi,psi) for every pair of Schwartz tests is sufficient for one full-branch field-law limit and all mixed moments: tightness supplies limits, Gaussianity fixes each limit from this common covariance, and thus every subsequence has the same limit. It is also necessary for field-law convergence by MT's moment passage. It suffices to check the covariance on a dense countable Hermite span, together with the uniform bound already proved. None of the bounds here proves that covariance convergence. In particular they do not fix a Riesz kernel or a scaling exponent.

This field conclusion is an explicit normalization transfer and combination of old VF/MT/GD/FO. The old compact-detector(3.2) already states that vanishing of one prescribed positive four-test detector is equivalent to every actual block-variance tangent being Gaussian. The everywhere-positive Gaussian detector is covered in particular. Its stronger compact-detector result uses additional separated analyticity, which is not an input in the direct envelope argument here. No priority or new field-construction claim is made.

## 5. What the posterior results do and do not add

UT4–5 already pay the actual nonlinear-minus-linear prediction loss uniformly for signed deterministic Gaussian-envelope targets, with the original source denominator and fixed observation ceilings, and at all finite strengths for full bulk. For finitely many targets in the same actual record, summing those squared residual norms gives their joint vector L2 approximation; no new independence assumption is needed. This is an old UT consequence, separate from the unconditional Gaussian moment bridge above.

AH18–19 pay centered source-Hessian collapse and retain the actual mu_t^2-P_t. AE8–9 replace that particular raw even posterior by the centered square of its actual best linear predictor and compute its energy. Their strength suprema are suprema of expected errors, not expectations of a timewise supremum. Neither their statements nor MF3 permit dropping that quadratic term. AE26 retains conditional expectation of the quadratic after the genuine allocation quotient; static finite-dimensional Gaussian convergence does not remove its off-diagonal or common-orientation terms.

This memorandum does not establish an all-target, all-strength mixed posterior-Hessian theorem, a joint conditional law for growing observation records, a uniform-in-degree predictor approximation, or a general-weight allocation/BSC budget. If such a claim is wanted, its actual corrected-source/tensor or joint-loss scope must be checked separately in UT/PAT/PM/CM and later sources; scalar MF3 is not a substitute. AH/AE themselves are not merely weak-convergence statements and retain their independent value for those conditional questions.

The concurrently received own106/107 bounded intake reports that own106 IFP overlaps AH's centered-Hessian contract, WTC covers specified partial-source windows, and own107 SOC restricts direct allocation linear certificates. This memo has not freshly read those six new mathematical bodies. That report is recorded as notice only, not used as a mathematical premise or a repository-wide absence claim. The static old-source deductions above do not require any of those new statements.

## 6. Source, role and stopping record

Exact copies, fixed commit/tree paths, hashes and reading ranges are in source-identities.json. Fresh complete reads include AH257, AE273, UT296, PAT262; FO and its complete old review; peer334 GD and its complete review, VF and its complete review, MT and compact-detector; and own AM. SQ is selected through LF180, WS through LF150, and GW through LF210. Reflection-deficit was retrieved and only keyword-selected for attribution, not treated as a fully read proof input. An initial combined read of GW and another combined peer output were truncated; only subsequent complete selected/full reads are claimed. The source acquisition uses fixed commit 9d7a97e419f894315d7f5bdb63cc441cda47dfc8, true tree 9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e, wherever canonical bytes bind there; AH/AE remain exact earlier frozen objects.

At the task's start AE had only its author freeze. Its complete nonauthor PASS, zero mandatory changes, was received later from new_unit_intake: review SHA256 dddd80d2614a90219da5d62e37c4214c783556d3f705d1d1aab8daedeb967baf, freeze f61ea7a55ba6d0c19951b3d2fcffc040fc27aaa49549fa15589ddbd6a8afab44. The review's LF1–25 were then actually read for verdict, exact target identity and roles; its later proof sections are not claimed read in this task. That status does not retroactively turn this author's own AE reading into an independent review. Foundation authored AE and several current/history/geometry ancestors and previously reviewed AH/RH/RG/BS; none of those roles creates an additional review vote here. Root asked the static/Schwartz-interface questions and pointed to GW/WS but supplied no new proof construction. Transport supplied only a bounded old-source locator/absence-memory message.

This is a completed bounded source synthesis with zero new independent review votes, zero mathematical programs, zero numerical scans and zero received-helper executions. Metadata programs only copy exact sources, verify hashes and freeze this new packet. No primary-paper proof is newly claimed read: GD/FO give the required scalar argument in full, with their primary ancestry expressly retained. The original positive non-Gaussian amplitude, existence or exclusion of the conditional collapse branch, prescribed fixed-power normalization, two-point uniqueness/shape, full-real-scale limit and complete conformal conjunction are not resolved.
