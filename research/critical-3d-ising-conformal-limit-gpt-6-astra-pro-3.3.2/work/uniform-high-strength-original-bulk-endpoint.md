# A uniform high-strength endpoint rate for the original Gaussian bulk channel

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Joint author contribution by this unit's coordinating investigator root and branch_energy_audit. Root proposed combining the frozen HS sign decoder with the checkerboard finite-energy lower bound and Gaussian source summation. The writer reconstructed the countable conditional kernel and operator comparison, located the already published SE5 coercivity input, and obtained the explicit logarithmic rate below; root independently checked that rate and the all-real-scale source comparison. Both are authors. This is a new continuation of HS, not an independent review of HS, and it leaves that frozen manuscript unchanged. Complete nonauthor review of the present text is pending. The canonical links the [complete nonauthor review](review-uniform-high-strength-original-bulk-endpoint.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts. Later source-attribution clarification: the Gaussian-cosh lower comparison reproduced as QH7 is the previously published SR20 of peer Ising 3.3.4, [shared-root-source-splitting-batch17.md](https://github.com/TheorySwampland/ising-model/blob/3adb982ecb10570ee97f56512b92574e885ef91e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md), actual source blob 4ea05ef25c6de8851f465e191bbe4da0d314fa91. It is an old input, as the frozen proof already states. This explicit later credit leaves the original proof and author-freeze reading chronology unchanged; the complete review and adoption audit distinguish branch's retained complete SR reading from root's later selected reading.

The fixed-scale endpoint and decoder are already proved in HS, while the finite checkerboard covariance lower bound is already SE5. Here their combination gives an explicit rate uniform in every real source scale R>=1. If A=t/lambda_R>=1, the errors in the two strength-multiplied endpoints are at most C(1+log A)^(3/2)/A. In particular every deterministic schedule t_R/lambda_R tending to infinity reaches those endpoints uniformly. Neither the statement nor its proof assumes a vanishing Binder defect or restricts R to the SQ sequence.

## 1. Unchanged experiment and statement

All spin quantities refer to the prescribed infinite critical free zero-field nearest-neighbor Ising state on Z^3, at its fixed finite coupling beta_c. For real R>=1 define
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda .
 \tag{QH1}
\]
Here G(i,j)=E sigma_i sigma_j, with translation invariance and G(y)=G(-y)>=0. We use the existing Gaussian-potential inequality (G*w)_i<=lambda. It concerns the original homogeneous infinite state, not an arbitrary finite box or a deleted graph. Every q_i is positive, 1<=lambda<=W<infinity and 0<V<infinity at this fixed R.

Let Y_i(t)=sqrt(tq_i)sigma_i+N_i for independent standard Gaussian noises independent of the spins. The full countable observation is retained. Define the actual nonlinear and linear projection energies and normalized residuals by
\[
 \begin{split}
 P(t)&=E[E(X\mid Y(t))^2],\\
 P_{\rm lin}(t)&=\|\operatorname{Proj}_{\overline{\operatorname{span}}\{Y_i(t)\}}X\|_2^2,\\
 u_R(t)&=1-P(t)/V,\qquad H_R(t)=1-P_{\rm lin}(t)/V,\\
 \epsilon_R(t)&=(P(t)-P_{\rm lin}(t))/V=H_R(t)-u_R(t),\\
 c_R&=\lambda W/V .
 \end{split}
 \tag{QH2}
\]
The deterministic linear span is closed in the original output L2 space. There is no assertion that a realization of the Gaussian noise sequence belongs to ell2.

For the current terms, keep the original ordered endpoint law w_aw_bG(a,b)/V, one current with sources a triangle b and one independent vacuum current. Let C be their complete positive-union component containing the physical root a and set M_R=sum_{i in C}q_i. A repeated endpoint cancels parity but keeps the marked root, including a singleton. Zero-correlation endpoint choices have zero mixture weight. Write
\[
 L_R(t)=E_{\mathcal Q_R}e^{-tM_R},\qquad
 \Xi_C(t)=1+\chi^2(p^0_{C,t}\Vert p_t),\qquad
 d_R(t)=E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)] .
 \tag{QH3}
\]
The denominator p_t is the actual original output law. The numerator p^0_{C,t} uses fresh free complementary spins on Z^3\C and zero signal on C, with the same original rates q. Its output experiment is independent of the current geometry before the specified disintegration. These are the already constructed full-source and complete-record laws of MS/AS and HS. In particular the adopted exact identity, at every fixed R and finite positive t, is u_R=L_R+d_R. Section 6 recalls the limit order.

Define a deterministic rate function
\[
 \rho(A)=
 \begin{cases}
 1,&0<A\le1,\\
 (1+\log A)^{3/2}/A,&A\ge1 .
 \end{cases}
 \tag{QH4}
\]
There is a constant C depending only on the fixed cubic model and dimension such that, for every real R>=1 and every finite t>0,
\[
 \boxed{\begin{gathered}
 0\le t u_R(t)\le C\rho(t/\lambda),\qquad
 0\le c_R-tH_R(t)\le C\rho(t/\lambda),\\
 0\le tL_R(t),\,td_R(t)\le C\rho(t/\lambda),\\
 0\le c_R-t(\epsilon_R(t)+d_R(t))
       \le c_R-t\epsilon_R(t)\le C\rho(t/\lambda).
 \end{gathered}}
 \tag{QH5}
\]
The constant is independent of R, t, the endpoint pair and any SQ or Binder-defect choice. For each fixed 0<alpha<1 this also implies
\[
 \max\{t u_R,\ c_R-tH_R,\ tL_R,\ td_R,\
       c_R-t\epsilon_R,\ c_R-t(\epsilon_R+d_R)\}
 \le C_\alpha(\lambda/t)^\alpha .
 \tag{QH6}
\]
All the terms in this maximum are nonnegative. The logarithmic bound is an upper rate, not a claim that its logarithmic factor is optimal.

## 2. All-real Gaussian normalization and a summation lemma

The old Gaussian source comparison can be checked directly here. Set F_R=G*w and pair y with -y:
\[
 \begin{split}
 F_R(x)
 &=w_x\sum_y G(y)w_y e^{x\cdot y/R^2}\\
 &=w_x\sum_yG(y)w_y\cosh(x\cdot y/R^2)
 \ge\lambda w_x,\\
 \lambda\sum_iw_i^2&\le V=\sum_iw_iF_R(i)\le\lambda W .
 \end{split}
 \tag{QH7}
\]
The sums converge absolutely for every fixed x: G<=1 and a shifted Gaussian majorizes the exponential factor. The upper variance bound uses the separately retained original-potential inequality F_R<=lambda. The lower bound is a translation-invariant infinite-state calculation; we do not apply it to a finite outer box, a punctured graph, or a different source profile.

Elementary discrete Gaussian sums give, uniformly over R>=1 and 0<tau<=1,
\[
 cR^3\le\sum_iw_i^2\le W\le CR^3,\qquad
 \sum_iw_i^\tau\le C\tau^{-3/2}R^3,\qquad
 1\le c_R\le C .
 \tag{QH8}
\]
For the lower bound retain |i|_infinity<=R, where w_i^2>=e^{-3}; the number of those lattice points is at least R^3. For the upper bounds use the product of the one-dimensional estimate
sum_{n in Z}exp[-tau n^2/(2R^2)]<=1+sqrt(2pi)R/sqrt(tau), obtained by comparison of each decreasing half-line sum with its integral. This also proves the displayed constants for noninteger R. No susceptibility exponent, SQ estimate or comparison of different Binder defects enters.

For A>0 let
\[
 J_R(A)=\frac1W\sum_i w_i\min\{1,(Aw_i)^{-1}\}.
 \quad\text{Then}\quad
 J_R(A)\le C\rho(A).
 \tag{QH9}
\]
For A<=1 the minimum is at most one, so the conclusion is immediate. For A>=1 put b=log A and v_i=|i|^2/(2R^2). On v_i<=b the summand is 1/A. The number of these sites is at most CR^3(1+b)^{3/2}, so their total is at most CR^3 A^{-1}(1+b)^{3/2}. This includes b=0 and the lattice origin.

For the exterior use the disjoint shells b+j<v_i<=b+j+1, j=0,1,... . On the j-th shell, w_i<=A^{-1}e^{-j}, and its cardinality is bounded by the whole ball v_i<=b+j+1. Hence
\[
 \sum_{v_i>b}w_i
 \le CR^3 A^{-1}\sum_{j\ge0}e^{-j}(2+b+j)^{3/2}
 \le CR^3 A^{-1}(1+b)^{3/2}.
 \tag{QH10}
\]
The last step uses 2+b+j<=(1+b)(2+j) and the convergent numerical series sum e^{-j}(2+j)^{3/2}. Dividing by the lower bound W>=cR^3 proves QH9. This proof counts actual lattice sites, including tiny-radius balls, rather than replacing the sum by an integral without a uniform error bound.

A separate useful consequence is J_R(A)<=C_alpha A^{-alpha} for each fixed 0<alpha<1. Indeed min(1,s^{-1})<=s^{-alpha}, and QH8 bounds sum w^(1-alpha)/W by C(1-alpha)^(-3/2). The range alpha<1 is essential to this summation argument: the unweighted sum sum_i w_i^0 is infinite. The logarithmic estimate QH9 avoids that divergent endpoint sum.

## 3. The HS decoder with a uniform scale bound

We restate the needed sign-decoder calculation to expose the constants and the countable limit. Let Phi and phi be the standard Gaussian distribution and density. With
\[
 m(s)=2\Phi(\sqrt s)-1,\qquad
 F(s)=s[m(s)^{-2}-1]\quad(s>0),
 \qquad F(s)\le C\min\{1,s^{-1}\},
 \tag{QH11}
\]
the constant is numerical. For 0<s<=1, m(s)>=2phi(1)sqrt(s), so F(s)<=1/[4phi(1)^2]. For s>=1 put p=Phi(-sqrt(s)). Then
m(s)^(-2)-1=4p(1-p)/(1-2p)^2<=4p/m(1)^2 and
p<=phi(sqrt(s))/sqrt(s).
Thus F(s)<=C sqrt(s)e^{-s/2}, and sF(s) is bounded on [1,infinity). This proves QH11 without assuming the large-s asymptotic uniform in the lattice index. The weaker F(s)<=C_alpha s^(-alpha) for each positive alpha follows as well.

Condition on the entire spin configuration. The random variables
eta_i=sign(Y_i(t))/m(tq_i)-sigma_i have conditional mean zero, conditional variance m(tq_i)^(-2)-1, and are conditionally independent over i. Consequently they are unconditionally orthogonal, and their weighted sum satisfies
\[
 E\left|\sum_iw_i\eta_i\right|^2
 =\sum_iw_i^2[m(tq_i)^{-2}-1]
 =\frac{\lambda}{t}\sum_iw_iF(tw_i/\lambda)<\infty .
 \tag{QH12}
\]
The displayed variance is at most C lambda W/t by boundedness of F. Thus the error series converges in L2. The target X converges absolutely, since W<infinity. Along any finite exhaustion the observation-measurable sums sum w_i sign(Y_i)/m(tq_i) therefore converge in L2 to an estimator of X. An L2 limit of variables measurable with respect to the completed full observation field remains measurable. We do not assume absolute convergence of this estimator's series.

The conditional expectation minimizes mean-square error. Combining QH9, QH11 and QH12 gives
\[
 0\le t u_R(t)
 \le\frac{\lambda}{V}\sum_iw_iF(tw_i/\lambda)
 \le Cc_R J_R(t/\lambda)
 \le C\rho(t/\lambda).
 \tag{QH13}
\]
This is the HS decoder, with an additional explicit Gaussian-source sum bound. It does not use independence of the spins, Gaussianity of X, a posterior approximation, or any fourth-defect hypothesis.

## 4. The credited checkerboard bound and the weighted operator

Let eta=one half of sech^2(6beta_c). The finite-support form of the following inequality is the already published SE5:
\[
 \operatorname{Var}\!\left(\sum_i b_i\sigma_i\right)
 \ge\eta\sum_i b_i^2\qquad(b\text{ finitely supported}),\qquad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0 .
 \tag{QH14}
\]
For completeness, divide the finite support into the even and odd checkerboard colors. Condition on every spin outside the finite even subset. Its spins are independent under the finite-set Gibbs conditional kernel, and their conditional variances are at least sech^2(6beta_c), since every local field has absolute value at most 6beta_c. The contribution from the other supported sites is fixed under this conditioning. The variance decomposition bounds the unconditional variance below by sech^2(6beta_c) times the sum of b_i^2 over that even subset. Do the same with the odd subset, add the two inequalities, and divide by two. This is valid directly under the infinite-state DLR kernel, with no assumption about correlations at infinity. Finite free cubic subgraphs with absent edges and couplings 0<=J<=beta_c satisfy the same finite-support inequality, but no translation invariance is inferred for them.

One can also condition on all spins of the opposite color, if desired. For any finite same-color subset E, its conditional law given the whole complement is the product of the one-site kernels, and that product depends only on the opposite-color neighbors. Taking its conditional expectation given the whole opposite color preserves exactly that product. Thus every finite marginal of the same-color conditional law is the stated product, and these marginals determine the countable conditional law. This justifies the complete-color formulation without positing an independent tail variable. The finite-subset proof above already suffices for QH14.

Retain the actual weighted covariance and target vector
\[
 K_{ij}=\sqrt{q_iq_j}G(i,j),\qquad
 D_q=\operatorname{diag}(q_i),\qquad
 a_i=\sqrt{\lambda w_i/V},\qquad
 \langle a,Ka\rangle=1,\quad \|a\|_2^2=c_R,\qquad
 K\succeq\eta D_q .
 \tag{QH15}
\]
The covariance operator K is positive trace class because sqrt(q)sigma is ell2-valued of deterministic squared norm sum q=W/lambda. The old Schur estimate from F_R<=lambda gives K<=I: use the positive comparison vector sqrt(w) on finite restrictions, then density. In particular K is bounded. The diagonal D_q is bounded as well.

Apply QH14 to b_i=v_i sqrt(q_i) for each finitely supported v. This gives the quadratic-form inequality <v,Kv> >= eta <v,D_qv>. Density of finite vectors in ell2 extends the inequality to every v. Equivalently the random spin series sum v_i sqrt(q_i)sigma_i converges absolutely by Cauchy--Schwarz and sum q<infinity; its variance realizes the same quadratic form. The displayed lower order compares the original covariance with a diagonal operator. It is not an order between covariances on nested domains. Since q_i tends to zero, it does not give a positive uniform lower spectral gap K>=eta I.

The exact complete linear residual is the old MS/AS and HS formula H_R(t)=<a,K(I+tK)^(-1)a>. Therefore
\[
 \begin{split}
 0\le c_R-tH_R(t)
 &=\langle a,(I+tK)^{-1}a\rangle\\
 &\le\langle a,(I+t\eta D_q)^{-1}a\rangle
 =\frac{\lambda}{V}\sum_i\frac{w_i}{1+\eta(t/\lambda)w_i}\\
 &\le C_\eta c_R J_R(t/\lambda)
 \le C\rho(t/\lambda).
 \end{split}
 \tag{QH16}
\]
The inverse comparison is valid although K and D_q generally do not commute. Indeed for any bounded positive coercive operator B,
<a,B^(-1)a>=sup_v[2<a,v>-<v,Bv>]; order of the quadratic energies reverses the displayed supremum. Apply this with I+tK and I+t eta D_q. Also (1+eta s)^(-1)<=max(1,eta^(-1))min(1,s^(-1)), which gives the sum estimate. No inverse covariance sign assumption is used.

## 5. The two endpoints and uniform schedules

The adopted exact actual-output identity and the definitions imply
\[
 \begin{split}
 u_R&=L_R+d_R,\qquad 0\le L_R,d_R\le u_R,\qquad
 \epsilon_R=H_R-u_R\ge0,\\
 c_R-t\epsilon_R
   &=(c_R-tH_R)+t u_R,\\
 c_R-t(\epsilon_R+d_R)
   &=(c_R-tH_R)+t L_R .
 \end{split}
 \tag{QH17}
\]
Inserting QH13 and QH16 proves every inequality in QH5. In particular no cancellation of unknown signed terms is needed. The nonnegative likelihood excess is controlled with its original exponential damping only.

For each fixed 0<alpha<1, the elementary function A^alpha rho(A) is bounded on (0,infinity), so QH6 follows. More explicitly, rho is decreasing on [e,infinity). Thus for each B>=e,
\[
 \sup_{R\ge1}\ \sup_{t\ge B\lambda_R}
 \max\{t u_R,\ c_R-tH_R,\ tL_R,\ td_R,\
       c_R-t\epsilon_R,\ c_R-t(\epsilon_R+d_R)\}
 \le C\frac{(1+\log B)^{3/2}}B\longrightarrow0 .
 \tag{QH18}
\]
Every strength in the supremum is finite; the experiment at t=infinity is not required. In particular for any real sequence R_n>=1 and finite t_n with t_n/lambda_{R_n}->infinity,
t_n epsilon_{R_n}(t_n)-c_{R_n}->0 and
t_n(epsilon_{R_n}(t_n)+d_{R_n}(t_n))-c_{R_n}->0.
No convergence of c_{R_n} is asserted or needed. A same-SQ sequence, with or without a vanishing Binder defect, is a special case.

HS already proved that, at each fixed R, sup_{t>0}t epsilon_R(t)=sup_{t>0}t(epsilon_R(t)+d_R(t))=c_R. QH18 adds a common explicit sufficient approach window t/lambda_R->infinity. It does not say this window is necessary or optimal. Neither endpoint quantity is asserted monotone in t; tH_R is the monotone linear quantity from HS.

## 6. Actual laws, passage and limitations

All the estimates above are first statements in the already constructed original infinite spin experiment at one fixed R and finite t. The target is absolutely summable, the sign error is an actual L2 series, and the covariance inequality is proved directly from finite-set DLR kernels. These arguments require no rate of finite-volume convergence uniform in t or R.

For QH3 and QH17 we adopt the full current/output completion already proved in MS/AS and retained explicitly as HS17. Its order is: fix R and finite t; take true free outer limits with fixed finite observers and controlled source cutoffs; restore the summable original source and complete marked component record; then exhaust the observer set. At fixed R,t the original and deleted finite output likelihood ratios in both directions have the common joint L2 bound exp(3t sum_i q_i/2), and the resulting likelihood martingales converge in L2. Source tails and complete-record TV pass the actual mixture, including cancelled physical endpoints. This gives the equality u_R=L_R+d_R, not just a one-sided Fatou statement.

That fixed-R bound is not uniform when t or R changes. We do not need such uniformity: QH13 and QH16 are subsequent, direct inequalities for every member of the completed family, with the explicitly proved uniform constants. Only after constructing each member do we take QH18 or a prescribed schedule. In particular the all-real-scale source comparison QH7 is never inserted into a finite nonhomogeneous or deleted graph.

The result concerns complete Gaussian bulk observations and the original pair-source-plus-vacuum positive-union component. It is not a theorem for a hard plane, a shrinking strip, missing coordinates, a vanishing spatial observation profile, collision conditioning, or a first-color native odd component. It gives no bound on the undamped E_Q(Xi_C-1), no positive native mass/capacity/information event, and no new positive Binder amplitude. The original fixed-lattice non-Gaussian conformal scaling-limit question remains open. An absolute gap tending to zero across scales on a hypothetical Gaussianizing branch remains compatible with the nonzero high-strength coefficient c_R: the latter multiplies the gap by t.

## 7. Exact inputs, duplication scope and roles

The new assertion is the uniform endpoint rate QH5/QH18. The sign decoder, the fixed-R endpoints, the finite checkerboard lower bound, the scalar linear resolvent and the exact NW identity retain their prior sources. This is a bounded source comparison, not a repository-wide or literature-wide priority claim.

Let P332 be research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ and P333 be research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. The published SE, MS, AS, UE and CS paths below were matched to the complete actual tree at 3adb982ecb10570ee97f56512b92574e885ef91e: 4,885 entries, truncated=false. HS is an actual immutable author object, not claimed as a published path at the time of this reading.

| Input or comparison source | Exact Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| HS frozen author, Fixed-scale high-strength sharpness for the original bulk channel | 092e249a0ccaff3c6b1ba6a764655c3113d429f8 | 20654 / 228 | f24bb1a4146dab0b4c9696884c07447357baea6da4120a10b34921aa0f9091aa |
| SE, P332 work/signed-native-energy-geometric-obstruction.md | 14084a4d111471ea6214b54fd8a2af88fd424c72 | 22229 / 307 | 698d7c7fc0e6d2c107d1fcdd844c3e1fd699bfd234a4e29d148c296fbc295368 |
| MS, P332 work/original-component-mass-spectral-mixture.md | a555917e380c13b7fb9cffe40219809ac2b0b44b | 33700 / 294 | 5d38c98c73f9e176b70d911074a835f6e19653ff08ecbb3464b6856c0f6d5ffd |
| AS, P333 work/all-strength-native-gain-and-mass-resolvent.md | 94afe4569e51456bfddd0d0efa1c4bd5df3bc171 | 31947 / 373 | f30f23b4733910477a448e0bda79da6aa14ca458ea9123b5d108edeaca22b68d |
| UE, P333 work/all-strength-smooth-record-energy.md | 517b70813e586a9c8ec60024eddb8e3b3b076b90 | 16151 / 221 | ec8f22d70da02cf6419b2cb04c316ce1ef671a60ea28d80addd89b2f8aaf1dc5 |
| UE review, P333 work/review-all-strength-smooth-record-energy.md | 3d1177e763c083a91ecb8dcdb40a4ca0d42fabdf | 25599 / 256 | b977936188d9dc62674ed4bd30d21c892be352333854eb13120fe52f65418dac |
| CS, P333 work/finite-energy-channel-sandwich.md | 965f898d43132afa97701b776c46307d73387eb2 | 15327 / 220 | 76baffec3570ee09a8011a456901613e5005333c71205ee38ad05d33221655c5 |

Personal reading and adoption are separated as follows.

- HS was freshly fetched, hashed and read in full, all 228 LF. The writer reconstructed its decoder and the exact endpoint algebra for this author continuation. HS was already under a separate nonauthor review; that review is not assumed read or counted as a review of QH.
- SE was fully read and independently reviewed by this writer in its original batch29. This task freshly fetched the exact canonical and read lines 1--176, especially the entire SE5 proof at lines 67--83. QH14 is credited to SE5. Its old review is not a second new independent vote for this writer's QH proof.
- The writer authored MS and previously read its complete canonical and independent review. This task searched the retained full author string, fetched and hashed the exact canonical, and freshly read canonical lines 53--136 in full, including the weighted covariance, resolvent, completed exact output identity and its passage. Other Gaussian-source and all-strength clauses were keyword-relocated in the retained author text. The underlying full NW/current-law proofs are retained inputs, not freshly audited primary ancestry here.
- AS and its complete review were read previously during OP preparation. This task freshly fetched and hashed the exact main, searched the complete string for endpoint assertions, and read main lines 1--15, 100--136, 153--194 and 290--308 plus the returned search-hit lines. AS16--18 provide the actual countable-output equality and resolvent in precisely the needed normalization. AS29 already gives a uniform O(1/t) upper bound on the residual, rather than the present quantitative approach of tH to c_R.
- UE was freshly read in full, all 221 LF. Its review was freshly fetched and hashed but read only at lines 1--21, 77--105 and 179--235, together with the returned keyword-hit lines. UE7--15 already give direct reconstruction and unscaled high-strength energy control; they do not, within this explicitly read scope, assert QH5's endpoint rate.
- CS was freshly read in full, all 220 LF. It gives actual finite-energy Gaussian/erasure comparison with retained conditional half-jumps and a different R-first tail statement. It is a scope comparison, not a premise of QH5; its review and ancestor HG/EG sources were not freshly fully read in this task.
- A bounded title and keyword screen also fetched P333 work/gaussian-source-logarithmic-comparison.md, blob 643e6f11dca64694caf0532582f3bb62423025d3, and plain-pro work/all-strength-original-target-cubic-budget.md, blob 1f1121cf418ce6ef377819e167704ba225bd6c46. The former was only partially displayed and keyword-inspected; the latter only its opening and keyword hits. Neither is adopted as a new mathematical input, and neither is represented as a complete reading.

Root proposed the QH combination and the first power-rate target. The writer identified the older SE5 provenance and supplied the detailed Gaussian-shell logarithmic bound and complete conditional-kernel justification; root then independently checked those contributions and the all-real-R range. During bounded source checking the writer sent frontier_intake one candidate summary asking only for already-known source pointers. Frontier, then handling HS final binding, explicitly declined to analyze or extend the unfrozen QH proof and supplied no mathematical result; this passive contact is not a QH review or an HS premise. Occupied_proof_review has not been sent this unfrozen QH proof for consultation. A complete new review will occur only after author freeze.

No numerical tests were performed. No existing frozen manuscript, peer unit, repository path, remote blob, commit, reference or Forum entry was changed in preparing this text. At author freeze this new complete manuscript is retained in memory only. The unresolved native and conformal-limit gates are not declared solved. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 061baf289c39d4e28dcf6d63edd7656b60d41000 and fully read back at 2026-10-08 17:44:33 UTC. Its separately actual complete raw-review prefix is 30b5bccb8083099eeecfa457cee04851a9d30199, 31619 B /171 LF, SHA-256 b2fb9463c17bf5f18db01f3875e1ba2119ab9a636ab67974cae5d124c6b23ffe, read back at 2026-10-08 18:02:59 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
