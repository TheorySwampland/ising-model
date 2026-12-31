# Independent review of the mixed-source native process at natural plane strengths

> 第84批采用（2026-10-08 UTC）：这是冻结 MNP 的一次完整独立非作者审稿。root 与 current_six_degree_continuation 是该主稿作者；既有祖先角色另行披露。以下冻结审稿逐字保留；[完整来源与范围](../input/native-plane-and-extinction-source-audit.md)。

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: retained_profile_continuation. This is the complete nonauthor review of the frozen MNP version 1 by current_six_degree_continuation and root. It is a separate review from the VPR review and from every earlier ancestor review.

## 1. Decision, exact object, and independence

**PASS for MNP1–MNP26 and the unnumbered limiting arguments in their stated scope. No mandatory mathematical or scope revision is required.** I independently reconstructed the auxiliary-target estimate, its genuine-domain square budget, the finite-measure continuation, the original mixed native comparison, and the complete process/covariance passage. The proof preserves the natural plane rates and the original native geometry. Its conclusions require the same prescribed SQ branch with vanishing original Binder deficit and a fixed finite time interval.

The reviewed manuscript is 33,439 UTF-8 bytes / 421 LF, SHA-256 b9c54fc9f04d4753b90948fbd51ba90da5bb8edf001c571a84c59a7ce08f2ef8, Git blob 0a6e28318bba935bfc0a0f2c7211ebf7063d2205. Its logical path is mixed-native-natural-plane/mixed-native-natural-plane-process.md in TheorySwampland/ising-model. All four author objects were fetched and independently checked in full.

| Author object | Bytes / LF | Exact Git blob |
|---|---:|---|
| Manuscript | 33,439 / 421 | 0a6e28318bba935bfc0a0f2c7211ebf7063d2205 |
| Source ledger | 44,822 / 1,041 | 99bf12f8de387df5c2815eb538f01fb14c380771 |
| Identity protocol | 5,260 / 98 | 79b560c0000a4c8ba73fdb49fecc694511e592d5 |
| Freeze manifest | 14,727 / 320 | 05cff530b9577c8c67edf798909ef59ed8970ce5 |

I read the entire 421-LF manuscript and all author metadata. An initially truncated display of the ledger was repaired by separately reading its affected NW/FP region. The protocols were read as data; neither author's identity helper nor mathematical program was executed. The new review uses my own earlier identity implementation and creates only new orphan blobs.

I had not read an unfrozen MNP text, supplied an MNP proof step, or participated in its new interface repair before the four-object author freeze. Root and current_six_degree_continuation are its authors; their checks do not constitute this independent review. My earlier authorship of HG, CS, PD, D, IH, SHF, DX, AS, FP, UT, SPC and the later XC work, and my earlier independent review roles including CT and NG, remain historical roles. In particular, I am an FP author, not an independent FP reviewer. The earlier roles create no extra ancestor review votes. XC is not an MNP premise.

The separate VPR review became available after MNP's author source work. I freshly fetched all four of its frozen objects and read the full 476-LF review. It passes VPR with a source-label clarification: VPR's prose reference to the linear formula at FP16 means FP18; its visit references mean FP21–FP22. MNP already uses those correct labels and supplies the quadratic proof directly. No MNP or VPR bytes were changed, and MNP's historical statement that VPR review was then ongoing is not rewritten.

## 2. Source depth and the scope of this review

The companion ledger records 30 exact source objects: 24 mathematical texts/reviews and six VPR metadata objects. Among the mathematical texts I freshly read 15 in full and nine to the stated ranges, totaling 6,015 source LF. This is separate from MNP's four author objects. Complete new reads include VPR, its later independent review, FNC/FNCR, NPG/NPGR, NA/NAR, PNP/PNPR, CLK/CLKR, DS/DSR and IDR. NW, NP, NPR, their relevant reviews, GN, ID and FP were read to the precise fresh ranges listed in the ledger; several also have explicitly retained earlier full-reading histories.

The mathematical uses are narrow. [FNC] supplies the already proved finite general-rate process inequalities, not a plane likelihood estimate. [NPG] explains the additional full-bulk recovery needed for its half-axis theorem; that recovery is not an MNP input. [NA] already proves the arbitrary nonnegative mixed-source comparison. [PNP] supplies the natural-plane calibration, lattice-layer continuity and weak-tail inputs. [CLK] supplies the finite fourth-cumulant comparison. [DS] and [ID] supply different finite and infinite current constructions. [NW] supplies the finite signed-field output and visit identities. [VPR] pays the genuine-domain natural-plane budget. [FP] supplies credited linear and scalar-continuation algebra, never its bounded-multiplier error theorem at a growing plane height.

No external primary paper was newly opened or archived in this round. I reconstructed the needed finite arguments in the identified repository sources. The critical current-continuity/nonpercolation and SQ inputs remain their stated earlier inputs; reading ID or PNP does not amount to rereading all their primary papers. The DSS application is the explicit normalized single-pin consequence in GN9, with its binary-regression and deleted-domain interface checked below. No full upstream literature or repository priority audit is claimed.

## 3. Original normalization and three distinct laws: MNP1–MNP6

The unchanged source is
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_w=\sum_xw_R(x)\sigma_x,\quad V=EX_w^2,\quad
 \lambda=\sum_xw_R(x)G(0,x),\quad
 \delta=-\kappa_4(X_w)/(2V^2).
\]
The state is the prescribed zero-field critical free nearest-neighbor Ising state. The inherited comparisons \(V\asymp R^3\lambda\), \(cR^{3/2}\le\lambda\le CR^2\) and \(G*w_R\le\lambda\) are used on the already specified SQ integer radii. A defect-zero branch is a hypothesis, not a constructed object. The normalization \(V\) is the actual source variance and is not the original problem's requested fixed pure-power normalization.

For the fixed plane and either admitted fixed profile,
\[
 P=\{0\}\times\mathbb Z^2,\qquad
 q_i=\zeta_R(i)/\lambda_\zeta,\qquad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|
       \asymp\lambda/R .
\]
Here \(\zeta\) is nonzero nonnegative smooth compactly supported, or precisely the specified Gaussian. The full profile has \(W_\zeta=\sum_P\zeta_R\asymp R^2\); \(q=0\) off its support. The positive covariance operator has natural norm one after weighting by \(\sqrt q\). At each fixed radius, \(\sum q_i\) and \(\sum\sqrt{q_i}\) are finite. A compact profile observes its positive patch; the Gaussian observes the entire plane. Neither noise rates nor reference variance are recomputed after deletion.

The auxiliary positive source is \(a=w_R+BR\zeta_R\), with fixed \(B\ge1\). All new energies are divided by the original \(V\), even though \(V_a=EX_a^2\) appears in the auxiliary endpoint law. The quantity \(m_R=V_a/V\) has a uniform upper bound; no descendant variance lower bound is inserted.

The following distinctions are essential and are correctly kept:

| Object | Actual law | Role |
|---|---|---|
| \(U,S_w\) | Original ordered \(w\)-pair mixture, one sourced current, its marked odd-edge component | Independent geometry selecting the hard spins |
| \(C\) under \(\mathcal Q_a\) | Ordered \(a\)-pair mixture, sourced current plus an independent vacuum, complete positive-union component | Actual-output and marked-mass comparison |
| Rooted deletion in a remainder | Two fresh vacuum currents on that genuine free induced remainder | Positive Markov semigroup used in the proof |

Ordered marks are physical occurrences. Coincident endpoints cancel parity but retain a marked root, which can be isolated. Positive even edges do not enlarge \(S_w\). The comparison component is not sampled with the native source, and the two-vacuum transition is not either of the first two laws.

Both geometries are independent of each other and of the fresh spins and Brownian noises. The hard values \(\sigma_{S_w}\) are values of those fresh spins and are not independent of them. All positive-rate Gaussian coordinates, including already pinned ones, remain in both filtrations. Given \(U\), the spin law is conditioned only on the chosen hard values. At each fixed positive time the channel endpoint divided by \(\sqrt t\) is the static Gaussian channel; the Brownian bridges are independent of the spin/geometry data. This identifies the static output identities with the stated path filtrations.

The quantities \(h_a,\mathcal A_a,l_a,e_a\) are thus defined in one actual experiment. Projection onto the full output contains the closed linear observation span, so \(h_a-\mathcal A_a\ge0\). The existence of the actual density in \(e_a\) is established later, not assumed from a covariance comparison.

## 4. The inherited plane estimates and all four source slots: MNP16

I reconstructed the part of [VPR] used in MNP16 rather than inferring it from its review status. Write
\[
 a_{\rm pl}=\lambda_\zeta/W_\zeta,\quad \mu_i=\zeta_R(i)/W_\zeta,\quad
 K_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}.
\]
[PNP] supplies \(G(i,j)\le C_\zeta a_{\rm pl}K_R(i,j)\) on the plane and \(\mu^{\otimes2}(K_R>L)\le C_\zeta L^{-4/3}\). The latter follows by counting at most \(CR^2L^{-4/3}\) sites around each \(i\), then using \(\sup_i\mu_i\le C_\zeta R^{-2}\). It includes the diagonal and remains valid for the untruncated Gaussian profile.

These estimates also give the required row bound. The constant part of \(K_R\) contributes \(O(R^2)\) to \(\sum_j\zeta_R(j)K_R(i,j)\); its singular part is at most
\[
 CR^{3/2}\sum_{r\le R}(1+r)(1+r)^{-3/2}=O(R^2).
\]
Since \(a_{\rm pl}\asymp\lambda/R^3\), this proves \(\sup_i\sum_jq_jG(i,j)\le C_\zeta\). Domain and observer restriction only decrease the relevant nonnegative entries. It follows that, for each fixed \(D\ge1\), \(F^{a^{(D)}}_H(i)\le C_D\lambda\) on \(P\).

[PNP]'s actual layer variable \(T_R^m=R\sum_z\zeta(z/R)\sigma_{(m,z)}/\sqrt V\) has bounded sixth norm and satisfies
\(\|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4}\). The same positive-source moment bound controls \(X_w/\sqrt V\). Thus \(V_{a^{(D)}}/V\le C_D\), and positive covariance comparison preserves this upper bound in every genuine descendant.

Average exactly the \(2h+1\) layers from \(-h\) through \(h\), and let \(A_h\) be the resulting approximation to \(X_{a^{(D)}}/\sqrt V\). Its positive coefficient envelope is at most \(C_D R/(h+1)\) times \(w_R/\sqrt V\). This holds also for the Gaussian transverse profile: \(\zeta(z)e^{|z|^2/2}=1\), while the normal Gaussian ratio is bounded for \(h\le R\).

Every negative fourth-kernel coefficient is nonnegative, including repeated physical labels. Comparing all four slots gives
\[
 0\le-\kappa_4(A_h)\le C_D\delta [R/(h+1)]^4.
\]
Expanding the fourth moment of \(A_h\) and the exact plane target puts the one difference in \(L^2\) and the other three factors in \(L^6\). Expanding the squared variance uses Cauchy–Schwarz. Hence the fourth-cumulant error is at most \(C_D(h/R)^{1/4}\). This pays the three- and four-plane terms; a two-plane-slot estimate alone would not suffice.

With \(h=\lfloor R\delta^{4/17}\rfloor\), both errors are \(O_D(\delta^{1/17})\). If \(h=0\), the layer approximation is exact and \(\delta R^4\le\delta^{1/17}\); at \(\delta=0\), the same exact choice gives zero directly. There is no additional microscopic-layer remainder or assumed rate of \(\delta\).

The fourth comparison used to pass to descendants is [CLK]16. Its finite proof uses the two-Ising-replica four-state clock representation. The matched-parity half-angle map has two preimages per vertex; its products of character sums/differences reduce to parity-coset squares, with odd sine parity making the inner sums zero. Expanding the two mixed Gibbs weights retains their product of partition functions and proves normalized character domination for \(J\ge|\kappa|\). The all-plus fourth character equals \(-U_4/2\), including repeated labels. Consequently \(|U_\kappa|\le-U_J\). Removing incident interactions and source coefficients, then taking the original free limit, gives
\[
 0\le-\kappa_{4,H}(X_{a^{(D)}})\le
       -\kappa_4(X_{a^{(D)}})\le C_DV^2\delta^{1/17}.
\]
This uses finite zero-field fourth order only. It is neither a signed-posterior nor a general higher-cumulant monotonicity premise.

## 5. The local source mass cancels before the cutoff

Let \(c_H=V_{a^{(D)},H}/V\) and \(b_C(i,j)=\Delta_CG_H(i,j)/a_{\rm pl}\), where the deleted covariance is zero-extended. [NW]18 and the GKS positivity of \(\operatorname{Cov}_H(X_{a^{(D)}}^2,\sigma_i\sigma_j)\) give
\[
 c_HE_{\mathcal Q_{a^{(D)},H}}b_C(i,j)
 \le {F_H^{a^{(D)}}(i)F_H^{a^{(D)}}(j)\over V a_{\rm pl}}
 \le C_D.
\]
The exact mean identity is \(-\kappa_4(X_a,X_a,\sigma_i,\sigma_j)/(2V_{a,H})\). Its factor two and the diagonal \(\Delta_CG_H(i,i)=1_{\{i\in C\}}\) are retained.

Contracting against the full plane probability yields the undivided integrated mean
\[
 c_H\int Eb_C\,d\mu^{\otimes2}
 ={ -\kappa_{4,H}(X_{a^{(D)}},X_{a^{(D)}},
                           X_{\zeta,P},X_{\zeta,P})\over
                           2V\lambda_\zeta W_\zeta}
 \le {-\kappa_{4,H}(X_{a^{(D)}})\over
                           2VR^2\lambda_\zeta W_\zeta}
 \le C_D\delta^{1/17}.
\]
The comparison uses \(a^{(D)}\ge R\zeta_R\) and \(V/(R^2\lambda_\zeta W_\zeta)\asymp1\). In particular \(V_{a^{(D)},H}\) has already canceled. If it is zero, the whole positive-source measure is zero; no normalized conditional law is introduced.

Since \(0\le b_C\le C_\zeta K_R\),
\[
 c_HE\Gamma_{q,H}
 \le C_D\left\{L\delta^{1/17}
                +\int K_R1_{\{K_R>L\}}\,d\mu^{\otimes2}\right\}
 \le C_D\{L\delta^{1/17}+L^{-1/3}\}.
\]
The high part uses the pointwise mean as well as the weak tail; its tail integration includes the boundary term. Taking \(L=\delta^{-3/68}\) proves the final bound in MNP16. A zero integrated mean gives zero square integral by positivity. This proof is uniform in every finite genuine descendant and finite observer, without a hidden lower bound on its source variance.

For \(a=a^{(B)}\), \(q_iF^a(i)\le C_B R\zeta_R(i)\le\rho a_i\), with a fixed \(\rho\); off the plane the left side is zero. This is the needed process envelope. Separately,
\[
 m_R(2\delta_{w,a}-\delta_{w,a}^2)
 \le 2m_R\delta_{w,a}
 ={ -\kappa_4(X_w,X_w,X_a,X_a)\over V^2}
 \le C_B\delta^{1/17}.
\]
The denominator \(V_a\) cancels exactly, and \(w_R\le a\) justifies the last fourth-kernel comparison. This proves MNP11, not a new mixed-source comparison theorem.

## 6. Signed reoptimization in each genuine remainder: MNP17–MNP19

In a finite graph put \(K=\sqrt qG\sqrt q\). The actual linear risk is the minimum, over finite observation coefficients \(b\), of
\[
 \|b\|_2^2+(a-\sqrt t\sqrt q\,b)^{\mathsf T}G
                         (a-\sqrt t\sqrt q\,b).
\]
No Gaussian-spin assumption enters this quadratic risk. Minimization gives MNP17 and the corrected source
\(r=a-t\sqrt q(I+tK)^{-1}\sqrt qGa\).

For \(G'=G-\Delta\), evaluate the new quadratic at the old minimizer. Its value changes by \(-r^{\mathsf T}\Delta r\), its half-gradient is \(\sqrt t\sqrt q\,\Delta r\), and its half-Hessian is \(I+t\sqrt qG'\sqrt q\). Completing the square therefore gives
\[
 \psi_t^a(G')-\psi_t^a(G)
 =-r^{\mathsf T}\Delta r
 -t(\sqrt q\Delta r)^{\mathsf T}
       (I+t\sqrt qG'\sqrt q)^{-1}(\sqrt q\Delta r).
\]
This uses neither commutation nor the generally unavailable Loewner sign of \(\Delta\). The new covariance is positive semidefinite, so the inverse in its second term lies between zero and the identity.

The coordinate form of \(r\) is
\(r_i=a_i-tq_i[(I+tG_Pq)^{-1}F_P^a]_i\).
Choose \(t_0C_\zeta\le1/2\). The row Neumann series bounds the bracket by \(2C_B\lambda\). A fixed \(B'>B\), chosen after \(B,t_0,C_B\), satisfies
\(2t_0C_B\lambda/\lambda_\zeta\le(B'-B)R\), so \(|r|\le a^{(B')}\) uniformly in every genuine descendant. The correction vanishes at zero-rate sites. There is no division by \(q\) or circular choice using a constant for the as-yet-unchosen \(B'\).

For clarity, the squared-loss identity that pays this signed source can be rederived from the original finite kernels. Let \(Q_z=I-T_z\), with \(T_z\) the true two-vacuum deletion. [DS] clearing gives
\[
 Q_zG_{ij}=G_{iz}G_{zj},\quad Q_zV_d=(F_z^d)^2,\quad
 Q_zQ_iV_d=V_d\mathcal Q_d(i,z\in C).
\]
Expanding the square of the realized loss yields
\[
 Q_z[(F_i^d)^2]=2F_i^dF_z^dG_{iz}
                   -E_z^{00}[(\Delta_zF_i^d)^2].
\]
[NW]21, obtained from its actual finite filtering/second-visit identity, is
\[
 V_d\{\mathcal Q_d(i,z\in C)+E_{\mathcal Q_d}(\Delta_CG_{iz})^2\}
            =2F_i^dG_{iz}F_z^d.
\]
Subtracting cancels the same visit term and gives
\[
 E_z^{00}[(\Delta_zF_i^d)^2]
       =V_dE_{\mathcal Q_d}(\Delta_CG_{iz})^2.
\]
There is no residual factor two. At \(i=z\), both sides equal \((F_i^d)^2\); an absent query gives zero. Squaring occurs before expectation.

The source-splitting and true-complement factorization in [DS] prove the positive finite Markov semigroup and its marked Laplace law. Complete component crossings have zero counts; multiplying its vacuum kernel by the descendant marked numerator cancels the descendant squared partition factor. Thus \(P_t^qV_a=V_{a,H}E_{\mathcal Q_{a,H}}e^{-tM}\). Repeated queries use idempotence. These facts do not identify either marked law with the vacuum law and do not make \(Q_z\) positive on arbitrary functions.

Differentiating the quadratic risk gives \(\partial_t\psi_t^a=-r^{\mathsf T}GqGr\). Combining with the mean matrix loss gives
\[
 \mathcal L_q\psi_t^a=\partial_t\psi_t^a-t\mathcal R_t^a,\qquad
 0\le\mathcal R_t^a
 \le V_{a^{(B')},H}E_{\mathcal Q_{a^{(B')},H}}\Gamma_{q,H}
 \le C_BV\delta^{1/68}.
\]
The last bound uses the fixed enlarged source only as an envelope. Differentiating \(P_s^q\psi_{t-s}^a\) and integrating gives
\[
 \psi_t^a-P_t^qV_a
   =\int_0^t(t-s)P_s^q\mathcal R_{t-s}^a\,ds
   \le C_BVt^2\delta^{1/68}.
\]
Only positivity of \(P_s^q\) propagates the estimate. The final Laplace law still has the original auxiliary target \(a\), not \(a^{(B')}\). All zero local masses are read undivided.

## 7. Actual outer and full-output passage: MNP20 and MNP7

At fixed \(R\), first restrict source and observer and exhaust free outer boxes. [ID] supplies the actual complete marked-current passage, not just convergence of spin cylinders. Its proof conditions zero counts on the finitely many edges incident to a fixed removed set, an event with probability at least \(e^{-2\beta_c|E(F)|}\) for two vacua. Compatible sourced sectors use finite parity paths; incompatible sectors have zero weight. Adding endpoints of the conditioned edges to the finite mark record makes this conditioning visible and permits complete-record TV.

For every fixed finite hole the free spin state is the original spin law reweighted by the finite interaction-removal exponential. The same complete-record argument, followed by bounded convergence over the countable finite-hole space, handles a random hole. It does not require one outer threshold for every possible hole. Nonnegative summable endpoint coefficients control the source tails. These are precisely the fixed-source ID inputs.

The target \(a\) has a deterministic \(\ell^1\) tail, so its finite-source approximation converges in \(L^2\), uniformly for either conditional or linear projections. With finite observer, the covariance matrices and vectors in the quadratic formula converge. With source then completed, the missing component mass is bounded by \(\sum_{i\notin I}q_i\), uniformly in \(C\); increasing closed linear spans pass the linear risk. This gives the small-time linear-minus-Laplace estimate at the original \(V\).

The finite actual-output identity needs a separate normalization check. With normalized spin partitions and the connected internal weight \(W_a(C)\),
\[
 V_{a,H}\mathcal Q_{a,H}(C)=W_a(C)
       [Z_{H\setminus C}(0)/Z_H(0)]^2.
\]
Signed-field switching is an absolutely convergent finite algebraic identity, not a signed probability law. Subtracting magnetization products leaves the complete source component avoiding the ghost and gives
\[
 \operatorname{Var}_hX_a=\sum_CW_a(C)
           [Z_{H\setminus C}(h)/Z_H(h)]^2.
\]
The fields inside \(C\), as well as its incident interactions, are removed in the numerator. Coincident source marks retain their rooted channel.

Expanding the two physical Gaussian mixtures gives
\[
 D_{C,I}(t)=p_{C,t,I}/p_{0,t,I}
  =e^{tM_I(C)/2}
    {Z_{H\setminus C}(h)/Z_H(h)\over
     Z_{H\setminus C}(0)/Z_H(0)}.
\]
The sign of the exponent is positive. The alternative has pure noise on deleted observed sites; substituting fair-spin signals would add unwanted cosh factors. Squaring and averaging yields
\[
 E\operatorname{Var}(X_a\mid Y_I)
   =V_{a,H}E_{\mathcal Q_{a,H}}
       [e^{-tM_I(C)}E_{P_{0,t,I}}D_{C,I}^2].
\]

For fixed \(R,t,I\), put \(S=t\sum_Iq_i\). Symmetry and Jensen imply \(p_{0,I}\ge e^{-S/2}\varphi_I\), while every genuine complementary mixture obeys
\(p_{C,I}(y)\le\varphi_I(y)\exp(\sum_I\sqrt{tq_i}|y_i|)\).
Thus \(p_{C,I}^2/p_{0,I}\) has the common integrable bound
\(\varphi_I\exp(S/2+2\sum_I\sqrt{tq_i}|y_i|)\).
Together with complete-current TV and fixed-hole spin convergence, this passes the finite-observer identity with equality. The bound is deliberately fixed-radius and finite-observer.

On \(\mathcal Q_a(dC)P_{0,t}(dY)\), with the entire \(C\) always retained, the increasing finite-observer densities form a consistent mean-one likelihood martingale. The just-passed variance identity supplies
\[
 E_{\mathcal Q_a}E_{P_{0,t}}D_{C,I}^2
 \le e^{t\sum q_i}\,
       E\operatorname{Var}(X_a\mid Y_I)/V_a
 \le e^{t\sum q_i}<\infty .
\]
This gives a genuine joint \(L^2\) limit at each fixed \(R,t<\infty\). Its marginals identify the original geometry times the actual deleted output; conditional mass one follows by uniform integrability. Hence it supplies the individual density for \(\mathcal Q_a\)-almost every \(C\), rather than presuming countable-output absolute continuity.

The squares converge in \(L^1\), the survival factors converge uniformly in \(C\), and the posterior and linear projections converge in \(L^2\). Therefore
\[
 \mathcal A_a=l_a+e_a,\qquad
 g_a=(h_a-\mathcal A_a)+e_a\ge0
\]
for the complete record and all fixed finite strengths. Combining with Section 6 proves MNP7. No infinite white-noise vector in \(\ell^2\), compatible infinite whitening, or scale-uniform version of \(e^{t\sum q_i}\) is used.

## 8. Finite positive spectral measures and compact strengths: MNP21–MNP22

To represent an off-plane target, use the positive bulk rates only as coordinates:
\[
 q_b=w_R/\lambda,\quad K_b=\sqrt{q_b}G\sqrt{q_b}\preceq I,\quad
 u_a=a/\sqrt{q_b},\quad v_a=K_b^{1/2}u_a.
\]
Schur with the Gaussian weight gives the stated bulk operator bound. At fixed radius \(u_a\in\ell^2\), because \(\sum a_i^2/w_R(i)<\infty\) in both admitted profile cases. Put \(D_R=\operatorname{diag}(q/q_b)\) and \(A=\sqrt{D_R}K_b^{1/2}\). Although \(\|D_R\|=O_\zeta(R)\), it is bounded at each fixed radius, and
\[
 AA^*=\sqrt qG_P\sqrt q,\quad
 \mathsf B_R=A^*A,\quad \|\mathsf B_R\|=1,\quad
 Av_a=\sqrt qGa,\quad \|v_a\|^2=V_a.
\]
The \(A^*A/AA^*\) argument does not commute any factors. This is not an application of FP's scale-uniform bounded-multiplier theorem.

The identity \(I-tA^*(I+tAA^*)^{-1}A=(I+tA^*A)^{-1}\) gives the actual linear residual
\[
 h_a(t)=V^{-1}\langle v_a,(I+t\mathsf B_R)^{-1}v_a\rangle
       =\int_{[0,1]}(1+t\ell)^{-1}\nu_R^a(d\ell).
\]
The measure has total mass \(m_R\le C_B\), not necessarily the normalization one in FP's original statement. A zero atom is legal. First and second visits in the same \(a\)-source law give
\[
 m_REM=V^{-1}\langle v_a,\mathsf B_Rv_a\rangle\le m_R,\qquad
 m_RE(M^2+\Gamma_q)=2V^{-1}\langle v_a,\mathsf B_R^2v_a\rangle\le2m_R.
\]
The second formula retains every repeated query. These exact identities pass at fixed radius using \(M\le\sum q\) and \(\Gamma_q\le(\sum q)^2\); only the spectral identities afterwards yield uniform constants.

Let \(\omega_R^a=m_R\operatorname{Law}_{\mathcal Q_a}(M)\). Bounded mass and its first moment make these finite positive measures tight. Along any sequence on the stipulated defect-zero SQ branch, take joint weak limits of \(\omega_R^a,\nu_R^a\); tightness preserves the common limiting total mass. The small-time estimate identifies the first limit's Laplace transform with that of the pushforward of \(\nu^a(d\ell)\operatorname{Exp}(1)(ds)\) by \((\ell,s)\mapsto\ell s\), on the open interval \(0<t<t_0\).

This identification is valid for finite positive measures, including zero total mass. For each \(a>0\), their Laplace power series at \(a\) is dominated by \(e^{-(a-|h|)x}\) when \(|h|<a\). Analyticity extends equality through the positive axis. Values at positive integers and the total mass identify every polynomial moment of the compact pushforward by \(x\mapsto e^{-x}\). Polynomial approximation identifies that measure and hence the original one. No extra covariance limit or final scale selection is assumed.

Both \(h_a\) and \(l_a\) have Lipschitz constant at most \(C_B\) on \(t\ge0\). A bad sequence of times in a fixed compact interval has a convergent subsequence; the joint measure limits just identified and equicontinuity force its discrepancy to zero. This proves MNP8 on the whole hypothesized branch. It provides no rate beyond the small interval and no removal of the zero spectral atom.

## 9. Original mixed native comparison: MNP9–MNP12 and MNP23–MNP24

This step is [NA]'s existing mixed theorem with native source \(w\) and comparison source \(a\). It is not restricted to equal sources. For a fixed complete native odd record \(S\), let \(D=H\setminus S\) and \(s=V_{a,D}/V_a\). On a complete inside augmented record \(C\subset D\), define
\[
 A_S={Z_{H\setminus C}/Z_H\over Z_{D\setminus C}/Z_D},
 \qquad B_S=\prod_{e:C\leftrightarrow S}\operatorname{sech}J_e .
\]
The ordered endpoint correlation cancels the sourced-current normalizer. The full/deleted inside-record density is therefore \(sA_S^2\). Conditional on the original odd record, first-current crossings are even; physical nonmeeting switches the independent \(a\)-pair into the exterior first current and retains the even-crossing zero factors. Its density is \(sA_SB_S\).

The even-partition vertex-insertion proof gives \(A_S=B_S/R_{\rm ev}\), \(R_{\rm ev}\ge1\), so \(0<A_S\le B_S\le1\). Consequently
\[
 1-\mathfrak h_a=sEA_S^2,\qquad 1-\rho_a=sE(A_SB_S),\qquad
 (1-\rho_a)^2\le s^2EA_S^2\,EB_S^2\le1-\mathfrak h_a.
\]
This yields \(\mathfrak h_a\le2\rho_a-\rho_a^2\). At zero surviving variance, all positive \(a\)-sites are in \(S\), so both probabilities are one and no quotient is used. Original physical switching, retaining repetitions and ordered coefficients, gives \(E_{Q_w^{\rm nat}}\rho_a=\delta_{w,a}\); concavity then gives the claimed averaged bound. No two augmented components are identified with that physical collision probability.

For an arbitrary deterministic independent pin set, [NW]16's signed-field proof gives
\[
 \operatorname{Var}_h(E_h[X_a\mid\sigma_S])
 \le\sum_{C:C\cap S\ne\varnothing}W_a(C)r_C(h)^2.
\]
It does not require sampling \(S\) with the \(a\) source. Its pin ratio observable cancels all interactions incident to \(C\) and all fields inside \(C\); for components avoiding the pins, the remaining ratio variance has the favorable sign. Averaging the actual Gaussian background and the independent original \(S_w\) gives MNP24 exactly.

Split \(\Xi_C=1+(\Xi_C-1)\). The first term is at most \(m_RE\mathfrak h_a\). For the second retain \(e^{-tM}\) and only discard the bounded hit indicator; it is at most \(e_a(t)\le g_a(t)\). Section 5 pays the mixed defect term. This proves MNP10–MNP12 at all fixed finite strengths without an undamped large-strength chi-square estimate.

For infinite native records, fixed endpoints are localized by appending an independent vacuum and keeping the first current's zero/positive-even/odd data. The complete positive-union record determines the smaller odd set when localized; union support alone does not. The vacuum is then integrated out. Fixed-source record TV and the exact endpoint cutoff errors \(1-V_{w|K}/V_w\), \(1-V_{a|K}/V_a\) pass the two separate mixtures. The joint \(L^2\) likelihood construction also permits the independent bounded hit indicator. No spin-current conditioning or native-law retuning occurs.

## 10. Finite filtering, signed targets, and exact constants: MNP25–MNP26

The general finite mechanism is already [FNC]'s. I reconstructed it with an arbitrary fixed positive normalizer \(V\), positive target \(X_a\), and the actual rate condition \(q_i(Ga)_i\le\rho a_i\). Let \(Z=m^+-m\), \(d_i=m_i^+-m_i\), and \(c_i,c_i^+\) be the two conditional covariances of \(X_a\) with \(\sigma_i\).

Given \(U,\mathcal G_t\), the pin marginal is FKG. The pin-conditional spin means are increasing, so
\[
 R_{ij}=E[d_id_j\mid U,\mathcal G_t]\ge0,\qquad
 Z=\sum_i a_id_i .
\]
Independence of \(U\) from the original spin/noise pair ensures that the conditional average of \(d_i\) is zero. This is entrywise nonnegativity in one true background, not an order comparison of two domain covariance matrices.

For the covariance bound, binary regression writes
\(\operatorname{Cov}_h(\sigma_x,\sigma_i)
 =\operatorname{Var}_h(\sigma_i)\,
   [E_h(\sigma_x\mid\sigma_i=+)-E_h(\sigma_x\mid\sigma_i=-)]/2\).
The normalized DSS single-pin consequence bounds the half-difference by the zero-field two-point function in the same remaining graph, with all common real fields and pins allowed. Multiplying by variance at most one and summing \(a_x\ge0\) gives \(0\le c_i,c_i^+\le(Ga)_i\). Already pinned coordinates have covariance zero. FKG alone would not supply this upper bound.

In the larger filtration's innovation Brownian motion the exact difference equation is
\[
 dZ=\sum_i\sqrt{q_i}(c_i^+-c_i)\,d\widetilde B_i-\beta\,dt,
 \qquad \beta=\sum_iq_ic_id_i .
\]
The smaller-filtration posterior is not a martingale in this larger filtration. Expanding the two quadratic forms in the entrywise nonnegative \(R\), and using \(0\le q_ic_i\le\rho a_i\), yields
\[
 0\le E(Z\beta)\le\rho J_a,\qquad E\beta^2\le\rho^2J_a.
\]
These are averaged inequalities, not a samplewise estimate \(|\beta|\le\rho|Z|\).

For the deterministic finite target arrays in MNP13, ordered plus/minus coupling at each actual pin history bounds the half-difference of \(F\) by \(L/\sqrt V\) times that of \(X_a\). The finite ferromagnetic heat-bath coupling remains ordered with arbitrary common signed fields and pins. Both martingale jumps use the same centered binary multiplier, so orthogonality gives
\[
 EZ_F(t)^2\le L^2J_a(t)/V,\quad
 |c_i^F|\le Lc_i/\sqrt V,\quad |c_i^{F,+}|\le Lc_i^+/\sqrt V .
\]
Zero half-difference of the positive target also makes the other half-difference zero. Coefficients may have signs because absolute values enter after coupling. A zero \(\ell_j\) coordinate can be omitted. The displayed target class does not license coefficients selected from unobserved spins or an enlarged posterior using additional selection information.

The corresponding drift \(\beta_F=\sum_iq_ic_i^Fd_i\) satisfies
\(E\beta_F^2\le L^2\rho^2J_a/V\), by taking absolute coefficients in the same \(R\)-quadratic form. Itô and Cauchy–Schwarz now give
\[
 \int_0^T E\sum_iq_i(c_i^{F,+}-c_i^F)^2dt
 \le {L^2\over V}\left[J_a(T)+2\rho\int_0^T J_a(t)dt\right].
\]
The negative initial square was dropped only in this upper bound. The martingale part starts at zero; Doob's factor four, the three-term square inequality, and \(T\int\beta_F^2\) for the squared drift supremum give
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le {L^2\over V}\left[3J_a(0)+12J_a(T)
        +(24\rho+3\rho^2T)\int_0^TJ_a(t)dt\right].
\]
These are precisely MNP25–MNP26. Inserting the full-record \(J_a/V\le k_R(T)\) gives the constants \(1+2\rho T\) and \(15+24\rho T+3\rho^2T^2\), respectively. There is no exchange of expectation with a pointwise-in-time supremum.

## 11. Why the full-record order in Section 8 is necessary and sufficient

MNP7 supplies a complete-record damped error. For a smaller observer \(I\), the survival weight is \(e^{-tM_I}\), which is larger; contraction of the undamped likelihood norm does not by itself pay the same damped bound. MNP explicitly avoids this trap. At every finite stage MNP25–MNP26 retain the actual \(J_{a,I}\), unestimated.

Fix \(R,T\) first. Choose finite source restrictions containing the finite observer, retaining the original \(q,V\); on those observer sites \(a\) has its original coefficients, and covariance comparison preserves \(q_iF^a_H(i)\le\rho a_i\). The signed targets have the same positive envelope. Free outer limits for finite pins and finite outputs use positive pin probabilities, finite Gaussian mixture domination, and the respective fixed-source current record convergence. Removing source cutoffs uses the deterministic \(\ell^1\) tails, including \(|X_a|\le\|a\|_1\). No SQ error estimate is assigned to each finite outer box.

Once on the original infinite spin/noise probability space, increasing hard restrictions and observation sigma-fields give \(L^2\) convergence of each posterior at each fixed time. Their difference energies need not be monotone in the Gaussian window. The uniform fixed-radius bound \(J_{a,I}(t)\le\|a\|_1^2\) permits dominated convergence for the right-side time integrals before inserting a scale bound.

For a finite time grid \(D\), the elementary Lipschitz inequality for a maximum gives
\[
 \|\max_{t\in D}|Z_{F,n}(t)|-\max_{t\in D}|Z_F(t)|\|_2
 \le\left(\sum_{t\in D}\|Z_{F,n}(t)-Z_F(t)\|_2^2\right)^{1/2}.
\]
Thus the expected squared maximum passes. Increasing rational grids and using monotone convergence or Fatou passes the left supremum without needing uniform-in-time convergence of projections. Fixed-coordinate conditional covariances converge in \(L^2\); their fixed-radius target bound and \(\sum_iq_i<\infty\) pass the integrated square, or nonnegativity and successive finite-coordinate Fatou suffice.

The continuous versions are explicit. On a bounded interval,
\[
 E\sum_i\sqrt{q_i}\sup_{t\le T}|B_i(t)|
     \le C\sqrt T\sum_i\sqrt{q_i}<\infty .
\]
The deterministic drift contributes at most \(T\sum q_i\). Hence the actual field \(h_i(t)=\sqrt{q_i}Y_i(t)\) is a continuous \(\ell^1\) path. Without hard pins and with the regular conditional original spin law given \((U,\sigma_S)\), respectively, the posterior is reweighting by \(\exp(\sum_i h_i(t)\sigma_i)\). The normalizer is at least \(e^{-\|h(t)\|_1}\); fixed-radius bounded targets therefore have continuous posterior paths. This argument also handles a complete hard record without assigning positive mass to an infinite pin event. The rational supremum is the desired full-time supremum.

Only after all those fixed-radius limits does the proof insert MNP12 and take the specified SQ scale limit with \(T\) fixed. This is sufficient for MNP14–MNP15. It neither claims a full infinite-dimensional filtering SDE by automatic limit exchange nor needs one to pass these inequalities.

## 12. Coverage, credit, and remaining obligation

| MNP statements | Independently checked content |
|---|---|
| 1–6 | Same SQ, natural rate and original variance, independent original laws, actual targets/output |
| 7–8 | Genuine-domain small-time budget, true-output nonnegative split, finite-measure compact-strength continuation |
| 9–12 | Existing mixed physical defect and native comparison, exact variance cancellation, complete-record gain |
| 13–15 | Deterministic signed positive-envelope targets, expectation of time supremum, covariance integral and constants |
| 16 | All four plane-source slots, discrete zero-layer case, finite clock descendant comparison and undivided cutoff |
| 17–19 | Actual quadratic minimization, signed \(B'\) envelope, repeated-query squared-loss identity and positive Duhamel |
| 20 | Normalized signed current identity, zero-signal alternative, true denominator and joint \(L^2\) completion |
| 21–22 | Fixed-radius noncommuting operators, finite positive spectral measure, original visit moments |
| 23–24 | Original odd \(w\)-native law, independent \(a\)-augmentation, physical avoidance normalization, damped actual gain |
| 25–26 and Section 8 | Two-filtration drift, general FNC process proof, unestimated finite-window passage and continuous versions |

MNP correctly credits the mixed-source theorem to [NA], the ordered pin mechanism to [NPR], and the general finite process bounds to [FNC], with NPG's finite/large-time distinction kept visible. Its new contribution is the natural-plane auxiliary-target estimate with an enlarged signed-resolvent envelope and original \(V_w\) normalization, followed by the finite-positive-measure continuation and the original \(S_w\) process conclusion. VPR remains a separately authored and separately reviewed prerequisite, not an extra independent-review vote supplied here.

The plane multiplier relative to the bulk rate grows as \(R\), which explains why a bounded-bulk profile theorem alone is insufficient. MNP pays this rate through its genuine plane budget. It still allows a zero plane spectral atom: off-plane coordinates have no signal and the full-bulk MMSE recovery tail is unavailable. NPG's whole-half-axis process theorem, hard-plane recovery, and large-strength undamped chi-square convergence do not follow.

The conclusion is a necessary condition on a hypothetical same-SQ defect-zero branch. A positive response in exactly this independent original native/natural-plane experiment, for a target and interval covered here, would contradict that branch; no such positive lower bound is proved. The original non-Gaussian amplitude, fixed pure-power normalization, full-mesh limiting law, uniqueness and complete conformal covariance remain open.

**Final review decision: PASS, with no required revision to the four MNP author objects.** The VPR citation-only correction is retained as a postfreeze source fact. No numerical search, source or author helper execution, tree/ref/peer mutation, or Forum message was used. The companion ledger, independent identity protocol and freeze bind this exact complete review.

## Source links

[VPR]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/1dbb20fd78755474a27ebaaf93db6a8e13786d16
[NA]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[NAR]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision-review.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/nonlinear-prediction-response.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[GN]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-gain-response.md
[FNC]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/fixed-dose-native-collapse.md
[NPG]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-process-globalization.md
[PNP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
