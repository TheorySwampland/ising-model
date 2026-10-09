# Source-determinant domination and a retained common-answer comparison

Ising 3.3.1, complete author draft by native and root, 2026-10-09 UTC. Scratch candidate for a subsequent natural batch; not independently reviewed or canonically adopted. The earlier 280-LF native draft is preserved unchanged. Root contributes the general rate criterion, the stronger power threshold and its pre-source consequences below; the determinant and common-answer information argument are native's. The original NS P, proper first-shift finite measure N1, four Gaussian marks, query policy and CR observation are unchanged. An auxiliary dominated finite measure is used only in the proof. It is not asserted to be a physical current law, and small mass is not used to discard an uncontrolled KL tail.

There are two new applications of established mechanisms. A complete finite double-current allocation argument bounds an arbitrary-source determinant by the ordinary vacuum covariance decrement. It pays the actual weighted local-TV sum at queries having at least one sufficiently large prospective original-source correlation. A common-answer submeasure loses only this paid mass. A monotone entropy potential then forces the necessary original KL into the complementary queries, where **both** feasible post-answer original sources have small correlation. The switching mechanism, original proper-law machinery, CR crossing lower-mass construction, and HC high-target payment retain their existing credit.

## 1. Finite arbitrary-source determinant domination

Let D be any finite graph with nonnegative finite ferromagnetic couplings. Write the factorial-current partition sum and spin correlation as

\[
 Z_A=\sum_{\partial n=A}\prod_{f\in E(D)}\frac{\beta_f^{n_f}}{n_f!},
 \qquad g_D(A)=Z_A/Z_\varnothing.
 \tag{SD1}
\]

All source sets are finite and use symmetric difference. Let E={u,v}, X={x,y}, with repeated target labels canceled in X, and take any source S. The claim, without division by a source correlation, is

\[
 \boxed{
 \left|g_D(S)g_D(S\triangle E\triangle X)
       -g_D(S\triangle E)g_D(S\triangle X)\right|
 \le g_D(E\triangle X)-g_D(E)g_D(X).}
 \tag{SD2}
\]

Here E denotes a pair boundary, not necessarily an edge present in D. This is exactly what will be needed after the query edge uv is deleted.

**Complete allocation proof.** Put B=E triangle X. Combining two currents with total integer current N, boundary B, gives the common weight

\[
 w(N)=\prod_f\frac{\beta_f^{N_f}}{N_f!}
\]

times the number of assignments of N's distinguishable edge copies to the first colour having prescribed boundary A. In every support component of N, the parity incidence map onto even vertex sets has rank |vertices|-1. Therefore that assignment count equals a positive number h(N), independent of A, times the indicator F_A(N) that A has even cardinality in every support component. Isolated vertices are included. Explicitly one may take h(N)=2^{|N|-|V(D)|+k(N)}, where k(N) counts all support components including isolated vertices. The second current's boundary is then B triangle A automatically. Consequently

\[
 Z_AZ_{B\triangle A}
 =\sum_{\partial N=B}w(N)h(N)\mathbf1_{F_A(N)}.
 \tag{SD3}
\]

If u and v are in the same support component, F_S and F_(S triangle E) are identical. If they are in distinct components, those two feasibility events are mutually exclusive: toggling u and v changes the parity in both components. They can both fail, but cannot both hold. Thus

\[
 |\mathbf1_{F_S}-\mathbf1_{F_{S\triangle E}}|
 \le\mathbf1_{\{u\not\leftrightarrow v\}}.
 \tag{SD4}
\]

On the other hand F_empty always holds and F_E holds exactly when u and v are connected. Taking the absolute value of the signed sum in SD3 and then using SD4 proves

\[
 |Z_SZ_{S\triangle E\triangle X}-Z_{S\triangle E}Z_{S\triangle X}|
 \le Z_\varnothing Z_{E\triangle X}-Z_EZ_X.
\]

Division only by Z_empty² proves SD2. All sums converge at finite volume. The proof includes infeasible S, disconnected D and coincident physical target labels. It is an elementary current-allocation proof of the stated interface, not a claim of priority for the underlying switching principle.

## 2. An actual local-TV budget with one good prospective source

Use the unchanged original critical NS experiment and the proper first-shift measure from IH/KS. Its retained original target is xy, its original covariance is G0(x,y), and the finite measure N1 has total mass c=3-2delta<=3. Its original-prefix density is R_k=r_k/G0, and initial mark measure is Gamma with density xi=R0>=1 against the product of the two original Gaussian pair priors.

At a queried nonbridge before the common pre-separation stop T, set e=uv, D=H-e, S=S1, t=tanh(beta_c), and

\[
 a=g_D(S),\ b=g_D(S\triangle E),\ N=a+tb,
 \quad a'=g_D(S\triangle X),\ b'=g_D(S\triangle E\triangle X),
\]
\[
 \gamma=g_D(E),\ g=g_D(X),\ h=g_D(E\triangle X),\ d=1+t\gamma.
 \tag{SD5}
\]

Both original answers are feasible and positive at a nonbridge. The original and shifted odd probabilities and response are

\[
 p=tb/N,\quad q=tb'/(a'+tb'),\quad r=(a'+tb')/N,
 \quad g_H(S)=N/d.
 \tag{SD6}
\]

Restoring the edge gives the ordinary target decrement

\[
 \Delta G=G_H(x,y)-G_D(x,y)=t(h-\gamma g)/d\ge0.
 \tag{SD7}
\]

The exact determinant formula and SD2 now yield

\[
 \begin{split}
 r|q-p|&=\frac{t|ab'-ba'|}{N^2}
 \le\frac{t(h-\gamma g)}{N^2}
 =\frac{\Delta G}{d\,g_H(S)^2},\\
 \boxed{R_k|q-p|&\le
       \frac{\Delta\kappa_k}{d\,g_H(S)^2},\qquad
       \kappa_k=G_{H_k}(x,y)/G_0(x,y).}
 \end{split}                                                       \tag{SD8}
\]

This is a pointwise statement in the actual source and remaining graph. It does not replace a source-weighted mean by a vacuum mean. Nonseparating forced bridges have identical kernels and zero TV; target-separating queries are not answered.

Fix epsilon in (0,1], and let B_k be the predictable query test that at least one feasible first answer eta has

\[
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)\ge\varepsilon.
 \tag{SD9}
\]

At a nonbridge this is max(a,b)>=epsilon. Then N>=t epsilon and d<=1+t, so g_H(S)>=t epsilon/(1+t). Applying SD8, the original ordinary-loss telescope and nonnegativity gives, for any original initial event A and common observation nu<=T,

\[
 \boxed{
 E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k}|q_k-p_k|
 \le b_\varepsilon:=\frac{(1+t)^2}{t^2\varepsilon^2}\,l
 \le\frac{(1+t)^2}{t^2\varepsilon^2}\,\delta.}
 \tag{SD10}
\]

The full original Gaussian remains. The original pair prior cancels G0 in the usual ordinary-loss identity E_P(1-kappa_tau)=l; alternatively the pathwise partial sum is bounded by that nonnegative full loss. The inequality uses no expected query count. It pays a cumulative weighted local-TV quantity, **not** the selected KL. A small KL tail is not asserted.

## 3. A dominated common-answer submeasure

Keep the same P, N1, original stopping rule nu and initial event A. On the common prefix space let P_k(z) and Q_k(z) be the original and first-shift answer probabilities for the two-colour answer z. Their second-colour factor is identical, so TV(Q_k,P_k)=|q_k-p_k|. Define a substochastic comparison kernel

\[
 K_k(z)=
 \begin{cases}\min\{Q_k(z),P_k(z)\},&B_k\hbox{ holds},\\
 Q_k(z),&B_k\hbox{ fails}.
 \end{cases}                                                       \tag{SD11}
\]

Start its alive finite measure with Gamma restricted to A. Its alive-prefix density against P is M0=1_A xi and, on a supported answer,

\[
 M_{k+1}=M_k\frac{K_k(z)}{P_k(z)}.
 \tag{SD12}
\]

After nu, pad the state and density constantly. The stopping rule and test are evaluated from the same observed original record, sources and correlations; they never use the auxiliary density to change the original NS choices. On a selected step, M_next=M min(Q/P,1)<=M pointwise. At every prefix, M_k<=1_A R_k, by induction. This is an auxiliary killed comparison measure; it is not a current law or a new physical generating experiment.

The alive prefix measures are substochastic and need not be the marginals of their terminal surviving measure: later killing still removes mass. Since the proper R_(k wedge nu) family is uniformly integrable, domination makes M_(k wedge nu) uniformly integrable as well. The original/shifted nu is almost surely finite. Thus the terminal surviving measure K, defined by density M_nu against the original terminal P, is well-defined, has the actual terminal limit, and satisfies K<=N1 restricted to A. Its lost mass is exactly

\[
 \Gamma(A)-K(1)
 =E_P\sum_{k<\nu}M_k\mathbf1_{B_k}\operatorname{TV}(Q_k,P_k)
 \le b_\varepsilon.
 \tag{SD13}
\]

Finite telescoping proves the equality at bounded horizons; UI gives the terminal mass equality and Tonelli the nonnegative loss sum. SD10 and M<=1_A R prove the bound. Hence every observed terminal event C obeys the genuine mass-retention statement

\[
 K(C)\ge N1(C\cap A)-b_\varepsilon.
 \tag{SD14}
\]

This does not claim that the killed mass carries small original entropy.

## 4. An increasing entropy potential charges only unselected kernels

Use H(z)=z log(1+z), with H(0)=0. It is nonnegative, increasing and convex. If f(z)=z log z, then

\[
 H(z)-f(z)=z\log(1+1/z),\qquad
 (H-f)''(z)=-\frac1{z(z+1)^2}<0\quad(z>0).
 \tag{SD15}
\]

The difference extends continuously and concavely to zero. On a selected step SD12 contracts M pointwise, so H(M_next)<=H(M). On an unselected step the comparison kernel is Q, and the original conditional mean of M Q/P equals M. Concavity of H-f and the exact f-divergence increment therefore give

\[
 E_P[H(M_{k+1})\mid\mathcal F_k]-H(M_k)
 \le M_kD(Q_k\Vert P_k)
 \le\mathbf1_A R_kd_{\rm Ber}(q_k\Vert p_k).
 \tag{SD16}
\]

Combining the two types of steps, finite iteration and Fatou yields

\[
 \boxed{
 E_PH(M_\nu)
 \le E_P\mathbf1_A H(\xi)
  +E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k^c}
                  d_{\rm Ber}(q_k\Vert p_k).}
 \tag{SD17}
\]

When the right-hand cost is finite, each finite-horizon expectation is finite by induction and Fatou is directly applicable. If that cost is infinite, the upper inequality and the ensuing lower bound are automatic. No terminal entropy UI or subtraction of infinite expectations is used. The positive potential permits this argument even though future killing can bias the terminal distribution of earlier answers.

For a terminal event C let d=P(C intersect A), n'=K(C). If n'>0 then d>0 by absolute continuity. Jensen on C intersect A gives

\[
 E_PH(M_\nu)\ge n'\log(1+n'/d).
 \tag{SD18}
\]

The zero-mass case is interpreted by continuity. This argument uses only an observed terminal event, not a future flag in the initial filtration.

## 5. Application to the original CR crossing event

Now take nu to be the unchanged original CR phase with Lambda=delta^(-theta), 0<theta<1, and fixed rho in (0,1). Let C be its crossing flag, including its original crossing answer, and let n_A=N1(C intersect A). CR supplies P(C intersect A)<=n_A/Lambda<=c/Lambda. Under exactly the original IP-H family, the initial bound ||xi||_p<=B_p for fixed 1<p<2 gives

\[
 E_PH(\xi)\le C_{p,H}<\infty
 \tag{SD19}
\]

uniformly. For example xi>=1 gives H(xi)<=xi log2+xi log xi, and the latter is bounded by its p-moment. At a single fixed Gaussian width, initial entropy is finite by the existing original path lower bound and Gaussian mark moments; uniformity in SD19 is used only on that exact H family.

Since 0<=n'<=c and n' log(n'/c)>=-c/e, SD18 and d<=c/Lambda imply

\[
 E_PH(M_\nu)\ge n'\log\Lambda-c/e
 \ge(n_A-b_\varepsilon)\log\Lambda-c/e.
\]

Using SD17 gives the actual **original-weight complementary-cost lower bound**

\[
 \boxed{
 E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k^c}
                   d_{\rm Ber}(q_k\Vert p_k)
 \ge\theta(n_A-b_\varepsilon)J-C_{p,H}-c/e,
 \qquad J=\log(1/\delta).}
 \tag{SD20}
\]

The left side is evaluated in the original experiment, not under the auxiliary K. Domination M<=R and SD16 are exactly the comparison justifying this. In particular SD20 was not obtained by subtracting the selected original KL, which may be uncontrolled.

Assume explicitly delta_R->0, so J_R=log(1/delta_R)->infinity. The exact theorem SD20 holds for every deterministic epsilon_R in (0,1]. To retain its original leading term with an o(1) loss, the sufficient criterion is

\[
 b_{\varepsilon_R}J_R\longrightarrow0,
 \qquad\hbox{in particular it suffices that}\quad
 \delta_R\varepsilon_R^{-2}J_R\longrightarrow0.
 \tag{SD21a}
\]

There is no source-uniform denominator assumption in this criterion: epsilon_R defines the predictable sector, and SD10 bounds its actual weighted TV. A stronger concrete choice than the earlier subpower example is, for any fixed 0<s<1/2,

\[
 \boxed{\quad
 \varepsilon_R=\delta_R^s,\qquad
 b_{\varepsilon_R}
 \le\frac{(1+t)^2}{t^2}\delta_R^{1-2s},\qquad
 b_{\varepsilon_R}J_R\longrightarrow0.\quad}
 \tag{SD21b}
\]

The strict upper bound s<1/2 is substantive: this estimate alone does not make b_R J_R vanish at s=1/2 or above. The earlier epsilon_R=exp(-sqrt(J_R)) also satisfies SD21a, because its bound is ((1+t)^2/t^2) exp(-J_R+2sqrt(J_R)) J_R->0. No existence of a collapse sequence is asserted. In the remainder of this section fix the power choice SD21b.

Thus the necessary leading logarithmic cost persists on queries failing the **one-good-answer** test at the power threshold delta_R^s, not merely those failing the earlier two-good-answer test. Since delta_R^s<exp(-sqrt(J_R)) eventually for every fixed s>0, this is a stronger residual localization.

To express this in the already existing core/tail decomposition, apply CR's nonnegative allocation. Its canonical and branch parts together cost O(1) on the whole original phase, and hence on B_k-complement. Remove those paid parts. Then remove HC's paid initial region

\[
 B_R^{\rm mark}=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\},
 \qquad0\le\alpha<1-\theta/2,
\]

whose entire cost is o(1). Every removal is of a defined nonnegative subcost. The resulting original core plus tail, masked by initial A intersect (B_R^mark)-complement and predictable B_k-complement, satisfies

\[
 \boxed{C_{\rm both\ bad}(A)\ge\theta n_AJ_R-O_{p,H,t,\rho,\theta}(1)-o(1).}
 \tag{SD22}
\]

The old n_A is unchanged. No new successful mass on the final masks is asserted. At each nonzero-cost query in this complement, HC still gives low original target covariance and small pre-query shifted-source correlation, while SD9-complement gives

\[
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)
       <\delta_R^s
 \quad\hbox{for every feasible first answer }\eta.
 \tag{SD23}
\]

At a nonbridge both answers are feasible; thus this property also holds for whichever answer is actually exposed. It does not estimate that remaining occupation or solve the original problem. The pre-query shifted source on H and the possible post-query original sources on H-e remain distinct.

There are two immediate pre-query consequences, without a new assumption. At every such nonzero-cost query, write a and b as in SD5. Both are less than delta_R^s, so

\[
 g_{H_k}(S_{1,k})=\frac{a+tb}{1+t\gamma}
       \le(1+t)\delta_R^s.
 \tag{SD24}
\]

The actual CR pre-answer cap R_k<=delta_R^(-theta) and the definition of R_k then give, with U_k=S1,k triangle xy,

\[
 \begin{split}
 g_{H_k}(U_k)
 &=R_kG_0(x,y)g_{H_k}(S_{1,k})\\
 &\le(1+t)G_0(x,y)\delta_R^{s-\theta}
  \le(1+t)\delta_R^{s+\alpha-\theta/2}
 \quad\hbox{on }(B_R^{\rm mark})^c.
 \end{split}
 \tag{SD25}
\]

HC's existing bound g_H(U_k)<delta_R^alpha still holds on that initial complement. SD25 is asymptotically stronger than it only when s>theta/2; in that case the additional factor (1+t)delta_R^(s-theta/2) tends to zero. Because theta<1, parameters theta/2<s<1/2 are available. If s<=theta/2, SD25 is merely an additional valid inequality and is not claimed as an improvement over HC. These consequences do not identify the original and shifted sources or their pre/post graphs, and provide no upper bound on the remaining mean.

## 6. Critical/source scope and authorship

SD2 is proved completely at finite volume with arbitrary source sets and then passes at each fixed finite source tuple and fixed deleted prefix by the already established correlation limits. More explicitly, deleting a fixed finite edge set is represented by its bounded positive local spin tilt; each finite source correlation in SD2 therefore has the fixed-source outer free-box limit used in KS. The inequality has no source denominator, so this passage is direct. At an actual nonbridge prefix, common feasibility and finite connecting paths give the positive source normalizers required by SD5–8. The finite integer-current allocation is a proof device, not a simulation or numerical checker. No quantitative critical cluster tail is invoked.

The original proper-law construction, common source feasibility, parity kernels and fixed-source lifetime are the same IH/KS/SE inputs already fully read in previous batches. In particular P and N1 are the already constructed critical measures on the same countable finite killed transcript, not weak limits of an unverified local martingale. Their original T is almost surely finite under both laws, and nu<=T is the same observed stopping map. There are countably many physical mark tuples and finite lattice transcripts. The original full-current finiteness theorem supplies this statement for each fixed tuple before mixing; it supplies no mean lifetime.

K is then defined directly on that actual critical transcript using its actual kernels and source correlations. We do not claim convergence of a discontinuous finite-volume threshold test at equality in SD9. The weak inequality in that test is evaluated on the limiting graph's actual correlations. Prefix domination M<=1_A R, the proper terminal density, and UI prove both the terminal mass formula and the absence of a mass-at-infinite-record branch for this auxiliary comparison. Equivalently its alive mass beyond n is bounded by N1(nu>n), which tends to zero. The same construction can be made on finite graphs, but no entropy or threshold continuity under an outer-volume limit is required.

At fixed real R the entire original Gaussian and all physical mark repetitions remain. The construction order is fixed source truncation, outer free volume, then removal of the cutoff at fixed R. The actual source-ratio mean identities and nonnegative sums are evaluated on the resulting law. SD10 and the mass-loss estimate are all-real statements; the uniform initial entropy, retained crossing lower mass and the HC rate are used only after explicitly restricting to their same H/IP-H collapse family. The auxiliary comparison introduces no uninspected primary theorem or source-conditioned estimate.

Native derived the finite arbitrary-source allocation inequality, its one-good-answer weighted-TV application, the common-answer submeasure and the monotone entropy comparison. Root supplied the general b_R J_R->0 criterion, the power choice 0<s<1/2, and the pre-original/shifted-source consequences SD24–25; both are authors of this complete version. Root's existing CR, HC and source-mass constructions remain explicitly credited inputs. The independent reviewer has not contributed to these new derivations. The general switching/counting and convexity mechanisms are not claimed as new foundational results. This candidate requires complete independent review of this entire version, particularly SD3, SD13 and SD16–25, before any adoption; reading the older 280-LF draft alone is insufficient. All prior frozen manuscripts, including that older draft, canonical/peer files and the remote remain unchanged. O1–O5 and the remaining both-weak-source actual information cost remain open.
