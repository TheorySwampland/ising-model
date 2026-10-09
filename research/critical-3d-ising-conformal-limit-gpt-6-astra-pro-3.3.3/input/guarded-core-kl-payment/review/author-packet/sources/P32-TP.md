# P32 tail v2: common-answer payment and a marked reverse-GKS bound for the rare-answer overshoot

Ising 3.3.1, p26_native with root's new reverse-GKS/marked-bound contribution, 2026-10-09 UTC. Complete separate v2 author manuscript. The exact v1 and its old reading/audit records remain unchanged. The original P, proper finite N_1, full Gaussian four marks and CR prospective-guard/crossing observation nu are unchanged. No new success law, observation stop, current source prior or posterior moment premise is introduced. This is a bounded attempt to pay the actual tail in CR34, not an independent review or a completed sublogarithmic tail estimate.

The finite-model entropy decomposition passes to the same actual critical law. Its common-answer terminal overshoot is exponentially small and its truncated-convex-potential part has a finite O(log Lambda) mean without an expected-lifetime assumption. Root's additional reverse-GKS argument now bounds the rare-answer overshoot by an explicit finite initial four-mark integral; no terminal-detour moment is needed. This resolves v1's uncertainty about fixed-R overshoot integrability. O(log Lambda) remains of the same order as CR's required information, and the new marked bound is not proved o(log(1/delta)). Thus v2 proves finite actual tail cost with explicit bounds, not closure of the critical small-deficit problem.

## 1. Keep the CR experiment and its actual tail

Fix real R and the actual original law P=mu times pi_xy, with pi_xy=w_xw_y G_0(x,y)/V and initial four-mark law pi_ab tensor pi_xy. Sources alone reduce by symmetric difference. Let T be the original pre-separation/ordinary-completion stop. Retain CR's observation nu: first stop on R_{1,k}>Lambda (including at T), then stop at T, then guard before an answer whose known next ordinary covariance fraction would be below rho. Otherwise read that actual two-colour parity answer. Here Lambda>1 and 0<rho<1 are the same deterministic CR thresholds.

Write Z_k=R_{1,k wedge nu} to avoid confusing the remaining-graph covariance with the source density. It is the proper uniformly integrable P martingale with terminal density dN_1^nu/dP^nu=Z_nu, initial density xi(U), and total mass c=3−2delta. Its mark marginal is Gamma=xi P_U. On every observed query,

\[
 Z_k\le\Lambda,\qquad
 \kappa_k={G_{H_k}(x,y)\over G_0(x,y)}\ge\rho,
 \qquad \kappa_{k+1}\ge\rho.
 \tag{TP1}
\]

The last observed answer may produce an arbitrarily large Z_nu. It is retained. C is precisely CR's crossing flag. A possible initial crossing at nu=0 produces no query and is never counted as a last-answer contribution below.

For an actual nonbridge query let p_k be its original first-colour odd-parity probability and q_k its unconditioned first-colour changed-source probability. Put

\[
 \alpha_k=\min\{2\ell_k\log(1/t),C(p_k)\},\qquad
 C(p)=\max\left\{{\log(1/p)\over1-p},
                         {\log(1/(1-p))\over p}\right\}.
 \tag{TP2}
\]

All of p,q,ell and alpha use the actual graph and source at this prefix. For a fixed initial mark event A, the actual tail of CR32 is

\[
 \mathcal T_A(K)=E_P\mathbf1_A\sum_{k<\nu}
 \mathbf1_{\{e_k\ {\rm nonbridge},\ \alpha_k>K\}}
 Z_k d_{\rm Ber}(q_k\Vert p_k).
 \tag{TP3}
\]

Take K>2log2 and set epsilon=exp(−K/2)<1/2. CR's proved chord bound gives, on this tail, omega_k=min(p_k,1−p_k)<epsilon. Define its *originally rare answer* to be odd if p_k<1/2 and even otherwise. Its original probability is omega_k. The opposite answer is called common. This is a predictable classification from the original conditional kernel, not an event defined using the future changed-source law. Nonseparating bridges have zero KL and are excluded.

## 2. Finite-graph identity for the two actual answers

On a genuine finite graph H with actual first source S and nonbridge e=uv, put D=H−e and

\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad
 a'=g_D(S\triangle xy),\quad
 b'=g_D(S\triangle uv\triangle xy),\quad N=a+tb.
 \tag{TP4}
\]

All four source partitions are positive on a retained feasible query. The original parity probability, pre-query density and the two possible post-query densities are exactly

\[
 p={tb\over N},\qquad Z={a'+tb'\over N G_0(x,y)},\qquad
 z_0={a'\over aG_0(x,y)},\quad z_1={b'\over bG_0(x,y)}.
 \tag{TP5}
\]

Deletion of e and the first residual-source update determine z_0,z_1; the second-colour answer does not enter them. Consequently

\[
 Z=(1-p)z_0+pz_1,\qquad
 1-q={(1-p)z_0\over Z},\qquad q={pz_1\over Z}.
 \tag{TP6}
\]

These are finite positive partition identities. They also exhibit the first-source martingale step directly. GKS on D gives a'>=a G_D(x,y) and b'>=b G_D(x,y). The prospective guard therefore implies

\[
               z_0,z_1\ge\kappa_{k+1}\ge\rho. \tag{TP7}
\]

If z_r,z_c are the rare/common post-answer densities and omega is the original rare probability, TP6–7 give only

\[
 Z=(1-\omega)z_c+\omega z_r,\qquad
 z_r\le{\Lambda-(1-\omega)\rho\over\omega},\qquad
 z_c\le{\Lambda\over1-\omega}.
 \tag{TP8}
\]

In particular a small original rare probability does not give a small upper bound on the rare post-answer density. The upper bound in TP8 grows as 1/omega. This is a limitation of these proved constraints, not a construction showing that an arbitrary binary kernel is realizable by the actual critical NS experiment.

For f(z)=z log z, TP6 gives the exact local information identity

\[
 Z\,d_{\rm Ber}(q\Vert p)
 =(1-p)f(z_0)+pf(z_1)-f(Z). \tag{TP9}
\]

The ordinary covariance loss is a different finite quantity. With gamma=G_D(u,v), g=G_D(x,y) and h=g_D(uv triangle xy),

\[
 \Delta\kappa={t(h-\gamma g)\over(1+t\gamma)G_0(x,y)}.
 \tag{TP10}
\]

GKS and the guard in TP7 are lower bounds on the two source-insertion ratios. They do not upper-bound TP9's rare ratio b'/b (or a'/a for a rare even answer) by TP10. No such missing comparison is assumed here.

## 3. An exact entropy split using a convex tangent extension

Define the convex function with linear growth

\[
 \phi_\Lambda(z)=
 \begin{cases}
 z\log z,&0\le z\le\Lambda,\\
 (1+\log\Lambda)z-\Lambda,&z>\Lambda,
 \end{cases}
 \qquad
 \psi_\Lambda(z)=f(z)-\phi_\Lambda(z)
 =\mathbf1_{\{z>\Lambda\}}[z\log(z/\Lambda)-z+\Lambda].
 \tag{TP11}
\]

At z=0 use 0 log0=0. Phi's derivative matches at Lambda and is nondecreasing, so its conditional martingale increment has nonnegative expectation. Since every queried pre-density satisfies Z<=Lambda, TP9 becomes

\[
 Z_k d_{\rm Ber}(q_k\Vert p_k)
 =j_k+E_P[\psi_\Lambda(Z_{k+1})\mid\mathcal F_k],
 \qquad
 j_k:=E_P[\phi_\Lambda(Z_{k+1})\mid\mathcal F_k]
                   -\phi_\Lambda(Z_k)\ge0.
 \tag{TP12}
\]

Each expectation here is just the genuine two-answer mean TP5–6, including the unchanged second-colour kernel. This is not a comparison with a new source law. Phi has linear growth and is bounded below by −1/e. Its expectations under the stopped uniformly integrable density martingale are finite and converge at nu. Finite telescoping, followed by the established proper stopping limit, therefore proves

\[
 \begin{aligned}
 0\le \mathcal J_A(K)
 &:=E_P\mathbf1_A\sum_{k<\nu}
       \mathbf1_{\{e_k\ {\rm nonbridge},\ \alpha_k>K\}}j_k\\
 &\le E_P\mathbf1_A[\phi_\Lambda(Z_\nu)-\phi_\Lambda(\xi)]
 \le\Gamma(A)(1+\log\Lambda).
 \end{aligned} \tag{TP13}
\]

For the last inequality, initial GKS gives xi>=1, hence phi_Lambda(xi)>=0, and phi_Lambda(z)<=(1+log Lambda)z. Proper terminal mass gives E_P[1_A Z_nu]=Gamma(A). This budget does not require E_P nu or E_N1 nu. It is all-real and holds for the same full Gaussian marks. It is an upper bound on the tail's truncated-potential part, not on its entire entropy.

Let C_r(K) and C_c(K) be events on the actual nu-observation: C occurs, nu>0, the last observed query is nonbridge with alpha_(nu−1)>K, and its first-colour answer is respectively rare or common in its original pre-query kernel. These disjoint flags are observable at nu. Any queried post-density larger than Lambda causes immediate C at the next prefix by CR's priority, including when that prefix is T. Thus at most one post-query psi term can occur. Summing TP12 gives the exact nonnegative identity

\[
 \boxed{\mathcal T_A(K)=\mathcal J_A(K)
             +\Omega_{A,r}(K)+\Omega_{A,c}(K),}\qquad
 \Omega_{A,j}(K)=E_P\mathbf1_{A\cap C_j(K)}\psi_\Lambda(Z_\nu).
 \tag{TP14}
\]

It is an identity of extended nonnegative quantities. It neither subtracts two infinite history entropies nor loses the crossing answer. An initial hit has no last query and contributes no psi term to TP14. Proper terminal change of measure equivalently gives

\[
 \Omega_{A,j}(K)=\int_{A\cap C_j(K)}
 \left[\log(Z_\nu/\Lambda)-1+{\Lambda\over Z_\nu}\right]dN_1.
 \tag{TP15}
\]

N_1 in TP15 has its original finite mass c and mark marginal Gamma; it is not normalized as the crossing-success probability or as the old E response.

## 4. The common-answer terminal overshoot is actually paid

On C_c(K), TP8 and the pre-query Z<=Lambda imply

\[
       1<Z_\nu/\Lambda\le{1\over1-\omega_{\nu-1}}
                                  \le{1\over1-\epsilon}.
 \tag{TP16}
\]

For u>=1, let h(u)=log u−1+1/u. It is nonnegative, h(1)=0, and h'(u)=(u−1)/u²<=u−1. Hence h(u)<=(u−1)²/2. Combining TP15–16 proves the uniform genuine mean bound

\[
 \boxed{\Omega_{A,c}(K)
 \le{\Gamma(A)\epsilon^2\over2(1-\epsilon)^2}
 \le2\Gamma(A)e^{-K}.} \tag{TP17}
\]

This does not multiply a small per-query bound by an assumed query count: it uses the unique observed terminal crossing and its actual N_1 submeasure. It remains valid if the original observation has infinite expected duration. Both originally common odd answers (when p is near one) and common even answers (when p is near zero) are included.

Combining the preceding bounds yields the actual upper reduction

\[
 \boxed{\mathcal T_A(K)
 \le\Gamma(A)(1+\log\Lambda)
      +\Omega_{A,r}(K)+2\Gamma(A)e^{-K}.} \tag{TP18}
\]

The exact identity TP14 is stronger about the individual parts. Section 6 below supplies a new actual finite marked upper bound for the rare-answer term, so the tail in TP18 is finite at every fixed R. That extra conclusion uses root's additional reverse-GKS input, not merely the original convex-potential decomposition.

## 5. The valid finite-energy comparison and its limited role

For the same actual rare answer, its changed probability is q_r=omega z_r/Z. Therefore at its crossing,

\[
           Z_\nu/\Lambda=(Z_{\nu-1}/\Lambda)
                              {q_r\over\omega}\le1/\omega.
 \tag{TP19}
\]

Use the actual finite alternate path in H minus e, of length ell. Cycle toggling within any feasible source sector gives the original odds interval
t^(ell+1)<=p/(1−p)<=t^(1−ell), exactly own AD13–14. In particular
omega>=t^(ell+1)/(1+t^(ell+1)). Since h(u)<=log u for u>=1, TP15 and TP19 imply

\[
 \Omega_{A,r}(K)
 \le\int_{A\cap C_r(K)}\log(1/\omega_{\nu-1})\,dN_1
 \le\int_{A\cap C_r(K)}
       [(\ell_{\nu-1}+1)\log(1/t)+\log2]\,dN_1.
 \tag{TP20}
\]

This comparison involves a *single actual terminal-query detour moment*, not a sum over a newly chosen path law or restarted source pair. That detour moment is not paid by the available original covariance-loss identity, but v2 does not need it: Section 6 gives a different upper bound directly from the source-insertion ratio. The rare post-answer density in TP15 is explicitly b'/(bG_0) if the rare bit is odd, or a'/(aG_0) if it is even, with TP4's actual evolving feasible source. A source-independent finite-energy lower probability would require a bound on this actual alternate distance; the fixed coupling alone gives no such bound after edge deletion. No terminal detour moment is assumed.

One can also check why a small per-query estimate does not finish the bounded part. If both possible post-densities at a query are at most Lambda, they lie in [rho,Lambda]. The curvature f''(z)=1/z<=1/rho and TP6 give

\[
 Z d_{\rm Ber}(q\Vert p)
 \le{\omega(1-\omega)(z_r-z_c)^2\over2\rho}
 \le{\omega(\Lambda-\rho)^2\over2\rho}.
 \tag{TP21}
\]

Summing omega<epsilon as though the number of these queries had a bounded mean would introduce exactly the forbidden new lifetime assumption. The proper convex-potential telescope TP13 is a valid substitute, but its order is only log Lambda. It does not turn this observation into a sublogarithmic mean.

## 6. Root's reverse-GKS bound and the finite marked overshoot budget

Let H be any actual retained graph, let S be its feasible first source and let x,y be connected targets. Ordinary GKS applied to the two spin monomials with supports S triangle xy and xy gives

\[
 g_H(S)\ge g_H(S\triangle xy)G_H(x,y).
\]

Their product reduces exactly to sigma_S, including all repeated-label cases. Dividing by the positive source correlation and by the positive target correlation proves the reverse insertion bound

\[
 G_H(x,y)\le {g_H(S\triangle xy)\over g_H(S)}
                    \le {1\over G_H(x,y)}.
 \tag{TP22}
\]

The lower side is the usual forward GKS comparison; the upper side is the new use needed here. It is uniform in the actual feasible source S and does not assume that S has two points or controlled cardinality.

CR's prospective guard supplies kappa>=rho at every reached prefix, including its terminal one. Initially kappa=1. An observed query has its known post-deletion kappa>=rho, independent of its parity answer, so this remains true even if that answer immediately triggers an arbitrarily large crossing density. A guard stop keeps the pre-answer graph; the original T stop is before a separating deletion. Initial crossings and crossings at T cause no exception. Therefore TP22 implies, for every fixed initial tuple and every observed path and feasible answer branch,

\[
 Z_k\le {1\over\kappa_k G_0(x,y)^2}
           \le B_{xy}:={1\over\rho G_0(x,y)^2},
 \qquad Z_\nu\le B_{xy}.
 \tag{TP23}
\]

This is a proved late-source bound by the original marked covariance, not an application of an initial moment estimate to an unrelated posterior ratio. B_xy may diverge with the marks and R; it is not a uniform lattice constant. It does not depend on query time, the accumulated source cardinality or the terminal detour.

On the rare-answer crossing event Z_nu>Lambda. Since h(u)=log u−1+1/u<=log u for u>=1, TP15/23 give the explicit upper mean

\[
 \boxed{
 \Omega_{A,r}(K)
 \le\int_{A\cap C_r(K)}[\log(B_{xy}/\Lambda)]_+\,dN_1
 \le\int_A[\log(B_{xy}/\Lambda)]_+\,d\Gamma(U).}
 \tag{TP24}
\]

The second step only discards the terminal event for a nonnegative function of the initial marks. The mark marginal of the proper N_1 is still exactly Gamma. No N_1-to-Q normalization, future-conditioned source kernel or new successful event appears.

Here is an explicit fixed-R proof that this integral is finite under the full original Gaussian four-mark measure. Its exact discrete density is

\[
 \Gamma(a,b,x,y)={w_aw_bw_xw_y\over V^2}
                    \langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle_0.
 \tag{TP25}
\]

The subscript 0 denotes the original critical free state; its spin correlation in TP25 lies between zero and one. Let W_R=sum_z w_z and M_(1,R)=sum_z w_z |z|_1; both are finite for every fixed positive real R. Here W_R denotes the Gaussian weight mass; Theta_R retains its separate susceptibility meaning elsewhere in this unit and is not used for this mass. Restricting the cubic graph to a shortest nearest-neighbour path and then restoring ferromagnetic edges gives G_0(x,y)>=t^{|x−y|_1}. On the isolated path, the parity expansion has exactly the empty subgraph for no source and exactly the whole path for source xy, so its two-point ratio is t^{|x−y|_1}. GKS monotonicity under adding the other edges gives the inequality. The same finite-path statement passes to the established critical free limit.

Since |x−y|_1<=|x|_1+|y|_1, TP25 implies

\[
 \begin{aligned}
 \int\log B_{xy}\,d\Gamma
 &\le c\log(1/\rho)+2\log(1/t)\int|x-y|_1\,d\Gamma\\
 &\le c\log(1/\rho)
       +{4\log(1/t)W_R^3 M_{1,R}\over V^2}<\infty.
 \end{aligned} \tag{TP26}
\]

The log(1/rho) term uses the exact total mass c, while the distance term uses only the Gaussian domination in TP25. This bound is deliberately fixed-R; no uniform scale rate is inferred from it. Because Lambda>1 and B_xy>=1, the integrand in TP24 is at most log B_xy. Thus TP24 is finite for every original initial sector A, without IP-H, without a terminal length moment, and without any expected-lifetime assumption.

Combining this result with TP17–18 gives the now-finite actual tail estimate

\[
 \boxed{
 \mathcal T_A(K)\le\Gamma(A)(1+\log\Lambda)
       +\int_A\left[\log{1\over\rho\Lambda G_0(x,y)^2}\right]_+d\Gamma
       +2\Gamma(A)e^{-K}<\infty.}
 \tag{TP27}
\]

The root-supplied reverse-GKS/guard idea is essential to this improvement. The crude Gaussian integrability estimate verifies its original-law applicability; it does not show that either the marked term or the logarithmic convex-potential term is sublogarithmic in 1/delta. The sharper complete-phase entropy estimate being developed separately by root is not used as a premise of TP27.

## 7. Critical passage and the exact remaining rate gap

TP4–12 and TP19–23 are identities or inequalities on finite graphs with positive, feasible source partitions. The actual critical proof first fixes physical marks and a finite deleted prefix. The same spin-ratio identities pass through the already established free outer-box limit; an actual nonbridge has a finite alternate path eventually contained in that box. Reverse GKS preserves its non-strict inequality in that limit, and its retained denominators are positive. The proper law N_1 and CR's nu are already constructed on that limiting fixed-R experiment. No threshold is passed through weak convergence.

At fixed R, use finite history/target truncations for the nonnegative sums. The complete Gaussian target law and query limits then use Tonelli and the proper uniformly integrable density for the linearly growing phi potential. The psi term is evaluated in the actual terminal N_1 law and bounded by the explicit integrable marked function TP24–26; it is not passed through an unproved outer-box entropy-continuity assertion. All formulas retain repeated physical marks and actual sources; neither a new H premise nor a p=2 estimate is introduced.

On the CR34 family, Lambda=delta^−theta and K=delta^{−(1−theta)}; take sufficiently small delta so that K>2log2, as required in Section 1. TP17 is exponentially small in K, but TP13 is O(log Lambda)=O(log(1/delta)), the same order as CR's necessary lower bound. The rare-answer mean now has the finite original marked upper bound TP24/27, resolving v1's fixed-R integrability gap. No estimate here makes that marked bound o(log(1/delta)) as R varies. Thus this attempt supplies true common-answer payment, a time-free logarithmic bound for one part, and finite explicit control of the other, but **does not pay CR34's long-and-extreme tail by o(log(1/delta))**. It does not prove that such a payment is impossible in the actual Ising model.

The remaining issue for this attempt is a uniform rate, not whether the actual fixed-R tail entropy or rare overshoot is finite. J_A(K) is bounded by TP13 without a vanishing relative-to-log rate; the marked upper envelope for Omega_(A,r)(K) is TP24. The valid use of an initial marked bound in v2 follows from the proved uniform-in-path inequality TP23. It does not apply an initial Lp hypothesis directly to a late ratio. No Gaussian query clock has been treated as an unweighted lifetime bound. This bounded route is closed at the explicit rate gap in TP27. No new graph catalogue, posterior source moment assumption, or further formal condition hierarchy is proposed.

## 8. Exact own source scopes, v1 preservation and contribution

The target CR is `p31-likelihood-crossing-information.md`, final 24,158 B /323 LF, Git blob `1d0474096ce27079b33dad2f3cb36385c39ef168`, SHA256 `44600a8e3c4ad24a9244f6006e6d233cbbbfd5aad317dfb9e3053f2b4d1486d8`. I previously checked its entire final proof, as recorded in `p31-native-author-check-cr.md`; this task retains that full reading and freshly located CR10/28/35. Parent reports P31 publication at content `b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9`; no new independent remote refresh or publication operation was performed by me in this bounded task.

The proper-density foundation is the previously completely read own IH/KS and MC chain, with the same exact hashes recorded in AC and CR. Own `p31-native-retained-amplification-clock.md`, blob `058313b816f4772308efade12ea303b8a9f2567d`, SHA256 `7032b5b29198e5bd4490719ed74b034f858516956ff59d50390a945a96c5b021`, supplies the already explicit nonnegative predictable-score transfer; its author freeze is unchanged. Own AD, `p27-articulation-detour-information.md`, blob `fa12bff38d243fd0cfede5c07e791f51caeae0c7`, SHA256 `86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454`, was previously fully read and freshly reread at raw LF206–326 here, including the complete actual-path odds proof and its source-denominator boundary. SP is used only through the already adopted ordinary-loss identity, not a fresh whole-file or external-primary audit.

The preserved v1 is `p32-tail-rare-answer-entropy.md`, 16,178 B /243 LF, Git blob `00e51e385dbf5d5e7cb7103fc826e61d8f1e8448`, SHA256 `ee1b99495cdedb1fc214f0f9cf666bc24075583c436cf18332b2f29264b21ef2`; its original JSON and any earlier audit record are not rewritten. V2 explicitly supersedes only its overshoot-finiteness boundary and associated conclusions; the preceding exact decomposition and finite-energy comparison remain valid.

No peer or new external primary was read or adopted in this task. Root supplied the reverse-GKS observation, its path-uniform marked upper bound through the prospective covariance guard, and its application to the rare overshoot. Those are root's mathematical contributions, not an independent review. Native checked all actual-source, crossing/guard and repeated-label cases, wrote the full tail application TP22–27 and its explicit Gaussian integrability calculation, and integrated them with native's prior local partition calculation, convex tangent decomposition and rare/common terminal split. Root's separate full-phase entropy estimate and its proposed IM/IP scale analysis are not adopted here before their complete source manuscript is available. No numerical enumeration, simulation or mathematical checker was run. Source hashing is identity work only. Canonical, peer, P31 and all earlier freezes are unchanged. This is an author-stage bounded result, not an independent review vote, a sublogarithmic main estimate or a solution of the original conformal-limit problem.
