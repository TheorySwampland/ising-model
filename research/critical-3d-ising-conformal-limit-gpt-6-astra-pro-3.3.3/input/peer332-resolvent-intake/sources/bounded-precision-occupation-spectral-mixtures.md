# Bounded precision profiles and original occupation spectral mixtures

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New joint author work by branch_energy_audit and this unit's coordinating investigator root. Root proposed keeping the original source/current law while introducing the noncommuting profile operator, the uniform-profile spectral-mixture theorem, the general-rate third-moment check and the spatial occupation extension. The writer reconstructed those steps, used MS's already proved cubic uniform integrability to simplify the uniform endpoint argument, and developed the precise zero-spectrum, measure and strength consequences below. Both are authors; a new nonparticipating review is required. This is not another independent review of MS, GX, GE, SHF, AS or OR. The canonical links the [complete nonauthor review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-bounded-precision-occupation-spectral-mixtures.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The earlier plain-pro OR already proves a conditional restricted occupation-resolvent law and exponential mixtures under a specified Gaussian continuum candidate and additional kernel/envelope hypotheses. Peer333 AS already proves the moving full-bulk scalar law in W2 and all-strength energy consequences. Own MS supplies the paid W3 endpoint without a fixed continuum kernel. The present extension is uniform over ALL deterministic bounded lattice precision arrays, preserving the original source and geometry, and gives whole-space Gaussian-weighted occupation tightness and a conditional moving-resolvent characterization. It does not identify a continuum covariance, give a native lower bound or eliminate the mean-screen and trace questions.

## 1. Original objects and the uniform profile statement

Use exactly the original critical free state and the SQ list in MS/GX/SHF. At each fixed R define
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \lambda=(G*w)(0),\quad q_i=w_i/\lambda,\quad Q=\sum_iq_i,
 \qquad \delta_R=-\kappa_4(X)/(2V^2).
 \tag{OP1}
\]
The retained packet is F=G*w<=lambda, V asymp lambda W on this SQ, and Q<infinity at fixed R. On ell2 put
\[
 K=\sqrt q\,G\sqrt q,\qquad
 a_i=\sqrt{\lambda w_i/V},\qquad v=K^{1/2}a .
 \qquad
 0\preceq K\preceq I,\quad \|v\|^2=\langle a,Ka\rangle=1,
 \quad \|a\|^2=\lambda W/V\le C .
 \tag{OP2}
\]
These facts, including positivity/trace class and the Schur proof, are established in MS. In particular the target remains X/sqrt(V)=sum_i a_i sqrt(q_i) sigma_i. No profile changes w,X,V,lambda,q,K,a or v.

The probability mathcal Q_R is the same original ordered pair-source-plus-independent-vacuum law: endpoints have weights w_aw_bG(a,b)/V; the two actual currents have source sets a triangle b and empty. C is their complete positive-union component through the physical root a. Repeated endpoints retain the root, including a singleton; zero-correlation channels have zero mass and are not divided into conditional laws. At fixed R the complete colored component record is finite almost surely under the adopted summable-source construction. C is not an individual native odd component and its law is not collision-conditioned.

Fix a deterministic number 0<L<infinity. Let mathscr R_L=[0,L]^(Z^3) consist of all deterministic arrays r=(r_i). They may vary arbitrarily with R, with no continuity, support or positive minimum requirement. Define
\[
 D_r=\operatorname{diag}(r_i),\qquad
 A_r=K^{1/2}D_rK^{1/2},\qquad
 M_r=\sum_{i\in C}q_i r_i,\qquad
 \nu_r(B)=\langle v,E_{A_r}(B)v\rangle .
 \tag{OP3}
\]
Thus 0<=A_r<=L I and nu_r is a probability on [0,L]. Let Z_r have the auxiliary scalar law of zE, with z of law nu_r and E an independent mean-one exponential. This definition is made separately for each r; it is not a proposed joint law of the entire family (Z_r)_r. Zero r gives A_r=0, nu_r=delta_0, M_r=Z_r=0 exactly.

On any hypothesized subsequence of the SAME SQ satisfying delta_R->0, the main result is
\[
 \boxed{\quad
 \sup_{r\in\mathscr R_L}
 W_3\big(\mathcal L_{\mathcal Q_R}(M_r),\mathcal L(Z_r)\big)
 \longrightarrow0 .
 \quad}
 \tag{OP4}
\]
The supremum is of deterministic scalar distances. It is not a simultaneous coupling, an expectation of a supremum over random profiles, or permission to choose r after seeing C or the fresh output. Constants may depend on the one fixed L. L=0 is the trivial case already stated; the result does not allow L=L_R growing without additional estimates.

## 2. The linear residual without commuting the profile and covariance

The actual profile channel is Y_i^r(t)=sqrt(t q_i r_i) sigma_i+N_i, with independent standard Gaussian noises. Its target is still X. Write P_r(t) for the complete nonlinear prediction energy and P_lin,r(t) for the projection on the closed deterministic linear span of those same coordinates. Put
\[
 T_r=\sqrt{D_r}\,K^{1/2},\qquad K_r=T_rT_r^*=\sqrt{D_r}K\sqrt{D_r},
 \qquad A_r=T_r^*T_r .
 \tag{OP5}
\]
In this section T_r is a bounded operator; a different notation tau_C(r) below denotes the cubic deletion trace. The output covariance is I+tK_r, and its normalized target covariance vector is sqrt(t) T_r v. Finite observation coefficients are dense, while I+tK_r>=I gives coercivity. Optimizing the actual linear-prediction quadratic form yields
\[
 \begin{split}
 \frac{P_{\rm lin,r}(t)}V
 &=t\langle T_rv,(I+tT_rT_r^*)^{-1}T_rv\rangle,\\
 H_r(t):=1-\frac{P_{\rm lin,r}(t)}V
 &=\langle v,(I+tA_r)^{-1}v\rangle
   =\int_{[0,L]}\frac{\nu_r(dz)}{1+tz}
   =E e^{-tZ_r}.
 \end{split}
 \tag{OP6}
\]
The identity tT_r^*(I+tT_rT_r^*)^(-1)T_r=I-(I+tT_r^*T_r)^(-1) follows by multiplication or the bounded push-through identity. It does not commute K and D_r. No K inverse is taken and zero r coordinates cause no problem. The countable Gaussian sample need not be ell2-valued: finite linear sums converge in L2 through their bounded covariance form, exactly as in MS/SHF.

A source-spectral atom at zero is now allowed. In contrast to the special r=1 measure of MS, nu_r is the spectral measure of the fixed v for A_r, not an expression z times the spectral measure of a for A_r. It would be incorrect to cancel its zero atom by repeating MS7 without an additional lower bound on r.

## 3. Exact original-current identity for every fixed finite strength

For a fixed C let P^0_{C,r,t} be the actual output of the genuine free spin state on the complement of C, with zero signal on C and the original rates t q_i r_i. Let P_{r,t} be the original output. Define, in this exact likelihood direction,
\[
 \Xi_{C,r}(t)=1+\chi^2(P^0_{C,r,t}\Vert P_{r,t}),\quad
 d_r(t)=E_{\mathcal Q_R}e^{-tM_r}(\Xi_{C,r}(t)-1),\quad
 \varepsilon_r(t)=\frac{P_r(t)-P_{\rm lin,r}(t)}V .
 \tag{OP7}
\]
NW's finite identity accepts arbitrary prescribed nonnegative rates. Apply it with q_i r_i, retaining the same source w|_H, its finite V_H and the original two-current mixture. Its genuine infinite completion at each fixed R,r,t gives
\[
 \boxed{\quad
 H_r(t)-E_{\mathcal Q_R}e^{-tM_r}
 =\varepsilon_r(t)+d_r(t)\ge0,\qquad 0\le t<\infty .
 \quad}
 \tag{OP8}
\]
No small-strength restriction is needed for this identity. At zero both excesses vanish.

Here are sufficient details of that completion. The signal of either zero-field genuine domain on any finite observer has mean zero and deterministic squared norm at most LQ. Relative to standard Gaussian noise, Jensen gives p>=exp(-tLQ/2), and the two-replica Gaussian integral gives int p^2<=exp(tLQ). Therefore both genuine output likelihood directions have second moment at most exp(3tLQ/2). This is a FIXED-R,t bound, not a uniform critical estimate.

With finite target and observer, true free outer exhaustion and each fixed finite-hole spin limit pass actual mixture numerators and denominators by an integrable Gaussian envelope. Restore the source through sum_{i outside J}w_i at fixed R; V_H tends to V>0. Complete colored-record TV, followed by bounded convergence over the countable limiting records, passes the current side, whose integrand has the preceding common bound and pointwise convergence on each finite record. This first gives the exact NW identity for finite observers and the full original source.

Increasing observers then completes the actual output laws by mean-one Gaussian-density L2 martingales, with the same fixed-R bound and positive limiting densities. Their finite marginal likelihoods are conditional expectations of the complete likelihood; the second moments converge. M_{r,I} tends to M_r and its damping is bounded by one, so the current expectation converges. Conditional target means and deterministic linear projections each converge in L2. This is the MS all-finite-time argument with Q replaced only in the domination by LQ. It neither reweights Q_R nor samples a new current after choosing r. First fix R and the array; take all these source/outer/observer limits; only afterwards use the uniform estimates below and vary the scale or deterministic array.

## 4. One small interval works for all bounded arrays

The newly read peer SHF22–SHF25 gives the true nonlinear-minus-linear energy for arbitrary deterministic multipliers 0<=d_i<=s, including zeros and targets outside the observation support. Our normalized target has weighted coefficient norm sum_i(w_i/sqrt(V))^2/q_i=||a||^2<=C. Taking d_i=t r_i and s=tL gives
\[
 0\le\varepsilon_r(t)\le C_\beta L^3t^3 e_R,
 \qquad 0<tL\le\beta/4,\quad r\in\mathscr R_L ,
 \tag{OP9}
\]
where beta>0 is fixed in SHF's range, and bounded e_R tends to zero on the same hypothetical branch. This input concerns the actual zero-field prior and actual linear space, not a Gaussian-prior replacement. Its zero-rate and complete-record passages are part of the adopted SHF theorem.

For the deletion term no new anisotropic density comparison is necessary. On the countable output space the single Markov kernel
\[
 Y_i^r=\sqrt{r_i/L}\,Y_i^{\rm bulk}(tL)
             +\sqrt{1-r_i/L}\,N'_i
 \tag{OP10}
\]
maps the full uniform-rate experiment to the profile experiment, for BOTH the original and the same genuinely deleted prior. It is independent of the spin prior and of C. Chi-square contracts under this common kernel, including when some multipliers are zero. This holds either directly for the complete actual probabilities or through their finite marginals and the L2 completion above.

The existing GX19–GX21 theorem supplies a fixed s_0>0 and bounded eta_R->0 on the branch such that E_Q(Xi_{C,bulk}(s)-1)<=s^2 eta_R for 0<s<=s_0. This is its undamped original-law conclusion; peer DX provides a stronger later route but is not needed to improve an error power in the present proof. Drop only the nonnegative damping in OP7 and use OP10:
\[
 0\le d_r(t)\le L^2t^2\eta_R,\qquad
 0<t\le\tau_L:=\min(s_0,\beta/4)/L .
 \tag{OP11}
\]
All profiles use the SAME original Q_R, component C, Gaussian source and SQ list. OP9 and OP11 give a uniform vanishing gap in OP8 on a genuine positive interval. They hold for each prescribed array and can subsequently be supremized; they assert no output-adapted selection rule.

## 5. Uniform law identification and the W3 endpoint

The original one-point identity, or the first general-rate DE identity below, gives E M_r<=L. The laws of M_r are therefore tight uniformly in R and r; the probabilities nu_r lie on compact [0,L]. Suppose uniform bounded-Lipschitz closeness failed. Choose a sequence of radii on the branch and deterministic arrays r_R for which the distance is separated from zero. Extract a common further subsequence with law(M_r) converging weakly to a probability eta and nu_r converging weakly to nu. For any bounded continuous h, z->E h(zE) is continuous on [0,L], including zero, so the comparison laws converge to law(zE), z~nu.

For each fixed t in (0,tau_L], OP8–OP11 identify the two limiting Laplace transforms. Laplace transforms of probabilities on [0,infinity) are analytic for Re t>0: on compact subsets their derivatives are bounded by x^k exp(-c x). The analytic identity theorem extends equality from that interval; uniqueness follows, for example, from polynomial density after the map x->exp(-x). Thus eta is exactly the limiting exponential mixture, contradicting the separation. This proves
\[
 \sup_{r\in\mathscr R_L}
 d_{\rm BL}(\mathcal L(M_r),\mathcal L(Z_r))\to0,\qquad
 \sup_{r\in\mathscr R_L}\sup_{0\le t\le T}
 |H_r(t)-E e^{-tM_r}|\to0\quad(T<\infty).
 \tag{OP12}
\]
The second claim follows because the bounded-Lipschitz norm of exp(-t x) is bounded by a constant depending only on T. No common limit of the moving nu_r is required.

MS proved cubic uniform integrability of the original total mass M=M_1 on this branch by its exact DE/TE/GE third-moment matching. Use that PAID conclusion, not merely E M^3<=10. Since 0<=M_r<=L M on the SAME original current record,
\[
 \sup_{r\in\mathscr R_L}E[M_r^3 1_{\{M_r>B\}}]
 \le L^3 E[M^3 1_{\{M>B/L\}}].
 \tag{OP13}
\]
The right side vanishes in the uniform-integrability limit on the branch. The reference family has uniformly integrable cubes because its defining scalar coupling gives 0<=Z_r<=LE. On each common weak subsequence in the preceding argument, these two cubic tails imply convergence of third moments to that of the common limit. Coupling generalized quantiles on one uniform random variable then gives W3 convergence: quantiles converge almost everywhere, their cubes are uniformly integrable, and |x-y|^3<=|x^3-y^3| for x,y>=0. A second subsequence contradiction proves the full supremum in OP4. This includes zero atoms of the limiting mixture. It does not infer convergence of the probabilities of those atoms from weak or Wasserstein convergence.

## 6. Exact general-rate moment check and explicit errors

For clarity we also check the exact moment normalization independently of the endpoint argument. Let B_C=sqrt(q)(G-G_{complement C})sqrt(q), Gamma_C=Tr B_C^2, and define
\[
 B_C(r)=\sqrt{D_r}B_C\sqrt{D_r},\quad
 \Gamma_C(r)=\operatorname{Tr}B_C(r)^2,\quad
 \tau_C(r)=\operatorname{Tr}\{B_C(r)^2K_r\},\quad
 J_3(r)=\frac{\sum_{i,j,k}q_iq_jq_k r_ir_jr_k
                  \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2}{6V}.
 \tag{OP14}
\]
Every sum is ordered and retains all repeated query and source labels. The symmetric deletion matrix need not be PSD; its square is PSD. The arbitrary-rate finite DE5–DE6 imply, after fixed-R completion,
\[
 \begin{split}
 E M_r&=\langle v,A_rv\rangle,\\
 E[M_r^2+\Gamma_C(r)]&=2\langle v,A_r^2v\rangle,\\
 E[M_r^3+3M_r\Gamma_C(r)+6\tau_C(r)]
       &=6\langle v,A_r^3v\rangle+6J_3(r).
 \end{split}
 \tag{OP15}
\]
Indeed the rate-weighted source-response vector divided by sqrt(V) is sqrt(D_r)K a=T_r v. The DE chain of order k divided by V is therefore <T_rv,K_r^(k-1)T_rv>=<v,A_r^k v>. This proves the resolvent/chain normalization without commuting the profile through K.

The finite cubic identity has a direct check. With the arbitrary prescribed rates qr, the actual likelihood has expansion Xi=1+t^2 Gamma_C(r)/2-t^3 tau_C(r)+O_model(t^4). Hermite orthogonality removes the degree-two/four numerator cross term; retaining the actual posterior density denominator gives the target cubic coefficient Phi_3+U_3/6. Multiplication by exp(-tM_r) in finite NW7 gives coefficient -M_r^3/6-M_r Gamma_C(r)/2-tau_C(r). Comparison gives OP15. It is a fixed finite Taylor identity before limits, not differentiation of a critical-scale asymptotic. The first two identities are the already proved arbitrary-rate NW/DE formulas. At fixed R, M_r<=LQ, Gamma_C(r)<=L^2Q^2 and tau_C(r)<=L^3Q^3 bound the component functions; the source tensor sums are absolutely summable. True finite V_H, finite-hole convergence, rate/source cutoffs and complete-record TV therefore pass them as equalities to the actual infinite law.

Entrywise nonnegativity of the squared summands, positivity of K_r and ||K_r||<=L give
\[
 0\le\Gamma_C(r)\le L^2\Gamma_C,\qquad
 0\le\tau_C(r)\le L\Gamma_C(r),\qquad
 0\le J_3(r)\le L^3 J_3(1),\qquad E M_r^2\le2L^2 .
 \tag{OP16}
\]
No Loewner ordering of deletion covariance differences is used. The trace inequality follows from B_C(r)^2>=0 and K_r<=L I even when they do not commute. Since E Z_r^k=k!<v,A_r^k v>, OP15 implies
\[
 \begin{split}
 E M_r&=E Z_r,\qquad E M_r^2-E Z_r^2=-E\Gamma_C(r),\\
 |E M_r^3-E Z_r^3|
 &\le L^3\{6J_3(1)+3\sqrt{2E\Gamma_C^2}+6E\Gamma_C\}\longrightarrow0 .
 \end{split}
 \tag{OP17}
\]
The old TE/SB bound J_3(1)<=C delta_R^(2/3) and original-law GE square bound pay the braces on this same branch, as fully reconstructed in MS. The signed third difference was not assigned a sign. This is an additional uniform exact-moment verification; OP13 already suffices to transfer MS's endpoint UI. Neither proof infers cube UI from a bounded third moment alone.

Polarizing the first three moment identities gives a useful noncommuting form. For any fixed k<=3 and deterministic nonnegative profiles r_1,...,r_k of bounded heights,
\[
 E_{\mathcal Q_R}\prod_{j=1}^k M_{r_j}
 -\sum_{\pi\in S_k}
       \langle v,A_{r_{\pi(1)}}\cdots A_{r_{\pi(k)}}v\rangle
 \longrightarrow0 .
 \tag{OP18}
\]
For k=1 this is exact. For k=2 the error is minus E sum_{i,j}q_iq_j r_{1,i}r_{2,j}(G-G_{complement C})(i,j)^2. For k=3 use the third polynomial in the rates and its uniform error in OP17: the coefficient with each of k formal parameters once is obtained by finite differences over their subsets. Each difference uses a profile of height at most sum_j||r_j||_infinity. Repeated profiles are permitted; their formal parameter slots remain distinct. Products are kept in their displayed order and then symmetrized, not replaced by products of scalar spectral variables.

## 7. Homogeneous all-strength bounds and the low-spectrum qualification

The exact nonnegative gap in OP8 is at most H_r(t)<=1. Combine the small interval OP9/OP11, uniform compact-time convergence OP12, and the trivial tail bounds t^(-3)epsilon_r<=t^(-3), t^(-2)d_r<=t^(-2). First take the scale limit on the three intervals (0,tau_L], [tau_L,T], [T,infinity), then send T to infinity. This proves
\[
 \sup_{r\in\mathscr R_L}\sup_{t>0}t^{-3}\varepsilon_r(t)\to0,\qquad
 \sup_{r\in\mathscr R_L}\sup_{t>0}t^{-2}d_r(t)\to0 .
 \tag{OP19}
\]
This is the three-interval continuation already used in AS, now applied to the uniform profile bounds. It includes profiles with zeros. It is not an unnormalized high-strength estimate: multiplying these bounds by a diverging t_R power is not justified.

For the absolute all-strength assertion impose instead one fixed 0<c<=r_i<=L. Then A_r>=cK, and for epsilon>0 the resolvent order gives
\[
 \langle v,(A_r+\epsilon I)^{-1}v\rangle
 \le\langle K^{1/2}a,(cK+\epsilon I)^{-1}K^{1/2}a\rangle
 \le c^{-1}\|a\|^2 .
 \tag{OP20}
\]
Monotone spectral integration as epsilon decreases to zero proves nu_r({0})=0 and int z^(-1)nu_r(dz)<=C/c uniformly in these profiles. Consequently H_r(t)<=C/(ct) for positive t. OP12 on compact times and this tail yield
\[
 \sup_{c\le r\le L}\sup_{0\le t<\infty}
 \{\varepsilon_r(t)+d_r(t)\}\longrightarrow0 .
 \tag{OP21}
\]
The same proof works for any class with a uniform inverse first source-spectral moment and no zero atom; pointwise positivity c is a sufficient condition, not asserted necessary.

For a general array with zeros, H_r(t) decreases to nu_r({0}) as t increases. OP4 by itself does not control convergence of zero-atom probabilities or justify interchanging the scale and infinite-strength limits. Sparse observers can leave a component of v in ker A_r. No unnormalized all-strength conclusion for that general class is claimed here. Neither OP19 nor OP21 removes the damping from d_r at arbitrary large strengths, and none constructs an observation at infinite time.

## 8. Whole-space occupation tightness and conditional spectral description

Define the actual finite positive random measure
\[
 \mu_R=\sum_{i\in C}q_i\,\delta_{i/R},\qquad
 \mu_R(g)=M_{(g(i/R))}.
 \tag{OP22}
\]
The established exact one-visit probability is Q_R(i in C)=F_i^2/V. For any nonnegative deterministic lattice observer h,
\[
 E_{\mathcal Q_R}\sum_iq_i h_i1_{\{i\in C\}}
 =\frac1{\lambda V}\sum_i w_i h_iF_i^2
 \le\frac{\lambda}{V}\sum_i w_i h_i
 \le\frac{C}{W}\sum_iw_i h_i .
 \tag{OP23}
\]
Thus E mu_R(1)<=1, E int(1+|x|^2)dmu_R<=C, and the expected mass outside a radius B is bounded by a Gaussian tail tending to zero uniformly over the SQ tail. These tightness statements do not require delta_R->0.

For precision about the topology, take finite positive Radon measures with their weak topology against bounded continuous functions. The set of measures with int(1+|x|^2)dmu<=A is closed by lower semicontinuity and relatively compact by bounded total mass and spatial tightness; hence it is compact. Markov applied to the uniform expectation above gives compact containment for the probability laws of mu_R. They are therefore tight in this space, without retaining a finite observation box or prescribing a continuum covariance kernel.

Now restrict to the hypothetical delta_R->0 branch and any subsequence with mu_R converging in law to mu. For every fixed nonnegative bounded continuous g, OP4 and bounded continuity of the exponential give
\[
 \boxed{\quad
 E e^{-\mu(g)}
   =\lim_R\langle v_R,(I+A_{R,g})^{-1}v_R\rangle,\qquad
 A_{R,g}=K_R^{1/2}\operatorname{diag}(g(i/R))K_R^{1/2}.
 \quad}
 \tag{OP24}
\]
The limit is along the same occupation-measure subsequence. Applying this to sum_j t_j g_j for any finite nonnegative t_j gives the joint Laplace functionals of the actual limit. If these deterministic functionals converge to the same values along the full branch on a countable determining cone of continuous tests, tightness and Laplace uniqueness give a unique occupation-measure limit on that branch. Convergence of such a covariance-functional family is an additional condition, not proved by the theorem.

For each fixed g, one can extract the compact probabilities nu_{R,g} on [0,||g||_infinity]. OP24 with every positive scalar multiple of g identifies any spectral subsequential limit uniquely: derivatives at zero of its bounded-support resolvent determine all its moments, and polynomial density identifies the spectral probability. Hence nu_{R,g} itself has one limit along this occupation subsequence, and mu(g) has its exponential-mixture law, with any zero atom retained. These are one-dimensional representations. They do NOT declare that the finite-R function g-><v,(I+A_{R,g})^(-1)v> is already the Laplace functional of a joint positive measure, or that independently chosen Z_g have the occupation correlations. Consistency in OP24 comes from the existing actual mu limit. Noncommuting products of different A_{R,g} have never been diagonalized together.

MS's total-mass cube UI and ||g||-bounded domination also pass all prelimit mixed occupation moments of degree at most three along this measure subsequence. Equations OP18 then give their symmetrized source-operator limits, with g_j evaluated on the rescaled lattice. No prelimit occupation moment convergence of order above three is asserted.

There is nevertheless a separate all-orders statement for the LIMIT law. The just-identified compact spectral limit for g gives E mu(g)^k=k! lim_R<v_R,A_{R,g}^k v_R> for every fixed k. In particular the total limit mass has every finite moment, since its spectral scales lie in [0,1], so mixed moments of bounded tests are finite. No positive lower spectral gap is assumed. For any fixed nonnegative bounded continuous g_1,...,g_k, finite-difference polarization of the homogeneous polynomial in their nonnegative coefficients gives
\[
 E\prod_{j=1}^k\mu(g_j)
 =\lim_R\sum_{\pi\in S_k}
   \langle v_R,A_{R,g_{\pi(1)}}\cdots A_{R,g_{\pi(k)}}v_R\rangle,
 \qquad k=1,2,\ldots .
 \tag{OP25}
\]
Indeed sum_{J subset [k]}(-1)^(k-|J|)(sum_{j in J}x_j)^k=k! product_j x_j, with formal slots retained even if tests repeat. Apply it to the finite-moment limit variables, and to the operator polynomial without commuting its factors. There are finitely many subsets for each fixed k; the scalar spectral moment limits for those summed tests justify the displayed limit of the SYMMETRIZED product sum. Convergence of each individual ordered product is not needed or asserted. For k>3 this is a statement about the actual limit and its deterministic spectral representation, not convergence of the corresponding prelimit current moments. OR already proves prelimit all-orders convergence under its stronger fixed-candidate and envelope hypotheses; that stronger historical conclusion is not claimed under the present weaker assumptions.

The annealed mean of a limit is bounded by a constant times the standard three-dimensional Gaussian density. Indeed apply OP23 to nonnegative continuous compactly supported g, use Riemann sums for w/W, and pass its expectation using total-mass uniform integrability. This is an annealed domination statement. It does not make every sample measure absolutely continuous or provide a simultaneous pathwise density bound.

## 9. Sparse arrays and the remaining screen/trace gates

The exact mean in OP23 is also an obstruction to misusing the theorem. If bounded arrays r_R satisfy sum_iw_i r_{R,i}/W->0, then E M_r->0. On the branch, domination by the already uniformly integrable total cube implies E M_r^3->0, so OP4 compares two laws both tending to zero. A uniformly bounded profile on one microscopic coordinate plane has sum w_i r_i/W=O(R^(-1)), even before taking a compact portion. Its limiting occupation at this BULK rate is therefore zero. This is consistent with nu_r tending to delta_0, not a positive plane response.

SHF/QT's natural compact-plane normalization has bulk-relative height of order alpha R at fixed natural strength. It is outside one fixed class mathscr R_L. Observing only that plane is not the full bulk experiment at a higher scalar strength. OP21's lower profile condition fails, and OP19's normalized estimates cannot pay an unknown growing height or remove a mean-screen/trace term by multiplication. No high-strength hard-plane or erasure contrast has been supplied.

More generally Tr A_r=sum_iq_i r_i can diverge with R even though ||A_r||<=L and nu_r is a probability. The source-spectral law does not give a uniform trace estimate or convergence of a covariance operator. The genuine deleted spin covariance has not been identified with the Gaussian resolvent-updated covariance. Consequently occupation-law convergence gives neither absorbing/Dirichlet behavior of deleted domains nor a positive fraction of unscreened boundary prediction. An independent trace or mean-screen estimate, or a native information/capacity lower mechanism, remains required for those routes. The original non-Gaussian amplitude, fixed pure-power full field limit, all Schwartz field moments and conformal covariance are still OPEN.

## 10. Attribution, bounded source comparison and exact reading ledger

OR already establishes the resolvent/exponential-mixture phenomenon, restricted occupation-law uniqueness and every fixed mixed occupation moment under its explicit fixed Gaussian candidate, a power envelope with a>3/2, covariance/source-potential convergence and a bounded observation region. Its additional Coulomb/Brownian description is not used here. Its 20-line report is explicitly a SELF-review, not an independent review. The whole-space weighted tightness proof above is an elementary application of the older exact one-point formula. It is not claimed as a new general compactness theorem.

AS already supplies moving full-bulk scalar W2, all-strength normalized/absolute energy consequences and an independent-native upper bound. AS31 concerns bounded-profile TARGETS in a full bulk observation, not the profile occupation theorem proved here. MS's W3 endpoint is stronger than AS's W2 statement and provides OP13's essential already-paid UI. The present content is uniform all-array occupation-projection W3 and its noncommuting moving-operator and spatial consequences without assuming a fixed continuum kernel. OP19 credits AS's continuation argument. No repository-wide or literature-wide priority is claimed.

AS and OR were identified and fully read only during this new profile task, after MS's author freeze and its actual publication. They are not retroactively inserted into MS or GX as premises. SHF is a new input for this extension. The names root in other units refer to their own investigators, not this unit's coauthor. Every review below is used for its documented audit scope; a PASS label substitutes for no formula.

Prefixes: P2=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/; P3=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/; P0=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/; P5=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/. The eight published path objects in the table below were independently fetched at exact pin 9917587321b201b817b3a1730c841a8afab7d2fd and their complete strings matched the listed immutable objects.

| Source/path | Actual blob | UTF-8 B / LF | SHA-256 |
| --- | --- | ---: | --- |
| MS original author, own frozen input | e68896d1a88cd699a506779ae753dca21967d579 | 32777 /294 | 87a19fda5b6dab3e12e23fda9dc81cfc30eeacfdf857f1fd3b160a23849d9e05 |
| MS, P2 work/original-component-mass-spectral-mixture.md | a555917e380c13b7fb9cffe40219809ac2b0b44b | 33700 /294 | 5d38c98c73f9e176b70d911074a835f6e19653ff08ecbb3464b6856c0f6d5ffd |
| MS review, P2 work/review-original-component-mass-spectral-mixture.md | d89e0577737e4d4e8dedaa326d9dbb498898f6b1 | 39572 /252 | 5bd4489503f83574f53c3560f34824c83cad14b84eb29db28f3470c1e8639c6e |
| SHF, P3 work/strength-homogeneous-fisher-and-subset-prediction.md | ac654a24d8d0cbe41e02c59e139643a41964f2dd | 26271 /329 | b47ae27e4c82565378401715f293a28778f8079c9d93848b942132927de9d2dc |
| SHF review, P3 work/review-strength-homogeneous-fisher-and-subset-prediction.md | 02c93cb44308e71e33ce67ff20d78da7cb36cd2f | 23526 /364 | 26e717c71cee0791fb72b386dd3d171a0186e6921e16b25571e3ad4c468b6109 |
| AS, P3 work/all-strength-native-gain-and-mass-resolvent.md | 94afe4569e51456bfddd0d0efa1c4bd5df3bc171 | 31947 /373 | f30f23b4733910477a448e0bda79da6aa14ca458ea9123b5d108edeaca22b68d |
| AS review, P3 work/review-all-strength-native-gain-and-mass-resolvent.md | e17d59e3c44edf03463793e27a788791a5f2e8f7 | 46468 /465 | 966fb7ee2de0c08a594d5f4f8b1d9144b00be82a4b0b1af46ecb8b3da11412c4 |
| OR, P0 work/source-occupation-resolvent.md | 79563a40dd2a9254b457d831afe2876be95129a6 | 18502 /266 | cb2ec075eee99955dbe2db361c53bd60ef6a30432b56942998021af3e1c7783f |
| OR SELF-review, P0 work/review-source-occupation-resolvent.md | 93b3d6ce6ce2da1129cc9bceefc826aff5c6b16e | 5180 /20 | 576dc37ef3789183f78e9eae5fcfa52aeefac4a18906c71a567435c5b6778ea7 |

The fresh complete mathematical reads were MS raw LF1–294 and its final review LF1–252; SHF main LF1–329 and review LF1–364; AS main LF1–373 and review LF1–465; OR main LF1–266 and its self-review LF1–20. The MS canonical was separately path-fetched and compared line by line with the completely read raw; only lines 3 and 294 add history/navigation, and both additions were read. This is precise full mathematical coverage with a provenance binding, not a fictitious second full canonical read. The eight P2/P3/P0 published main/review path bodies match; the additional MS raw is its preserved author object.

GX canonical 36c164f3d6c22406a00155af05351755275402ec, 29255 B /320 LF, SHA256046899c0c1d5ca9719162af66dfc9464210d8672eae526aaf24d967faa094946, and review 4d089afe87a2721df079dd275649872b1f9f1c41, 37805 B /297 LF, SHA25689a80f8d6c928c27b9650034369d08a21ca6cce8cf413b55d35f0ce4c23b3de0, were fully read and path-matched at e76467d5a6175214f95206943c43c9bf968512b2 during MS. Their exact P2 paths are work/gaussian-reference-gluing-actual-deletion-likelihoods.md and work/review-gaussian-reference-gluing-actual-deletion-likelihoods.md. That complete reading is retained, not relabeled as new here. The writer is a GX author. Its full original-Q undamped small-strength bound and true-law completion are the adopted inputs.

The general-rate identity was freshly reopened in DE main LF1–231 and LF276–371, actual17865c6a8961b1b8f948e45893af0626473bb3e1, 28592 B /371 LF, SHA256099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070, path P5 work/deletion-energy-response.md at f93465ecf39d2ed5e3d463e269f907ab161a1e03. Its previously complete main and complete review reading during MS are retained. The review is c122309bbd558bd0f0f116463b769df2bbc09e92, 19987 B /284 LF, SHA25680252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3, P5 work/deletion-energy-review.md at the same pin. No checker or finite fixture was executed here.

NW's full main/review, the complete GE main/final review, and MS's TE main stated ranges/full review remain the exact retained inputs in the published MS source ledger. The writer previously reviewed GE; it is not another independent GE vote. In the immediately preceding ND task GE LF1–200 and ID main LF1–260/review LF1–146 were freshly read, while their historical primary boundaries remained explicit. For the present extension NW's arbitrary prescribed rates and finite original-law identity, GE's static square budget, TE's same-SQ J3 smallness and ID's complete-record/finite-hole passage are adopted with those retained scopes, not newly advertised as an audit of every FE/SQ/FO/CLK or external primary ancestor. SHF's complete proof and review were read for their non-symmetric kernel, zero-rate/exterior-target cancellation and complete-record hypotheses; no additional external-primary search was made.

All new manipulations in OP1–OP25 are author-side work, not an independent review of this note. The older proofs and reviews remain unchanged. No simulation, numerical matrix test, graph enumeration, integer-current cutoff, repository edit or Forum message was used. At this freeze the complete candidate is held only in memory. Any later immutable preservation and complete nonauthor review are separate actions; no path/tree/commit/ref publication is pre-certified. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as f96712e0fc627d1118f30af2d1fb1de0cda7ccad and fully read back at 2026-10-08 16:07:04 UTC. Its separately actual complete raw-review prefix is 556be448bdac4dafb4204fb4888ebefc436aadd8, 36386 B /159 LF, SHA-256 a47857692a1e6bc22f17fe0803c8f93269a38d6a27c51e42913fb46002f66109, read back at 2026-10-08 16:13:22 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
