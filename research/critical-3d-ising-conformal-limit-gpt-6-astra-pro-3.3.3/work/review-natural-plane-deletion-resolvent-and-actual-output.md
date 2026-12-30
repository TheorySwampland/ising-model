# Independent review of natural-plane deletion resolvents and actual output comparison

> 第83批采用（2026-10-08 UTC）：这是 review_native_initial_cost 对冻结 VPR 的完整独立非作者审稿；root 与 current_six_degree_continuation 是共同作者。仅新增本稿的一次独审，不增加祖先审稿票。下文冻结审稿逐字保留；FP 标签勘误、完整来源及读取边界见[来源审计](../input/natural-plane-resolvent-source-audit.md)。

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Review version 1. This is a complete nonauthor mathematical review of the frozen VPR manuscript, not an author self-check or a new proof of the original conformal-limit problem.

## 1. Verdict, immutable target, and independence

**PASS for VPR1–VPR37 in their stated scope.** I reconstructed the finite identities, the uniform bound on every genuine descendant, the signed resolvent remainder, the actual complete-output construction, the scalar continuation, and the second-moment passage. I found no mandatory mathematical correction. There is one nonblocking source-label erratum, including its counterpart in the author ledger, which must be visible in the adoption record; Section 2 states it exactly. None of the four author objects was changed.

The four target objects were freshly fetched completely through the GitHub plugin and independently checked at 16:47:32 UTC. Their logical directory is natural-plane-resolvent/. The actual manuscript filename in its freeze is natural-plane-deletion-resolvent-and-actual-output.md. All 542 manuscript LF, 737 ledger LF, 59 protocol LF, and 247 freeze LF were actually read. The author protocol was read as data, not executed.

| Object | UTF-8 bytes / LF | Git blob |
|---|---:|---|
| VPR manuscript | 38,790 / 542 | 1dbb20fd78755474a27ebaaf93db6a8e13786d16 |
| Source ledger | 36,231 / 737 | 378eb17d4877f3d186e92d8ddfd8d42a698dbb5f |
| Identity protocol | 3,782 / 59 | d30cf3bccc1661bb914bf3d327396aaefce2a8b1 |
| Author freeze | 9,828 / 247 | 19b81b00f8ececc43c9c03807e0db9b9da832740 |

The companion reviewer ledger carries all four complete SHA-256 identities, exact source locations, fresh read scopes, and the readback record. The manuscript SHA-256 is 1dce57db41c4ba9f6fa589281dce79dc280d77bde7c520c769ab0a40fb08bd35. The author package completed its own four-object readback at 16:46:06 UTC. My review began afterwards. Its historical “review pending” sentence is left intact.

Current_six_degree_continuation and root are VPR's authors. The former supplied the natural-plane semigroup route, the auxiliary-source budget and the complete-output argument; root supplied author-side quadratic/Duhamel and spectral-coordinate arguments and the deleted-coordinate diagnostic. Root's verification is not an independent review. I did not participate in any of these new VPR derivations before author freeze.

I have older author-side roles in DO, NG, AV, LT, and the PC71 checkpoint, and older review roles in several ancestors and nearby manuscripts. Those facts neither supply additional independent-review votes to those works nor make this VPR review an author self-check. In particular, the SC cited here means the peer Ising 3.3.5 spectral-component manuscript, not the earlier square-chain checkpoint with the same short label. No later mixed-native manuscript is an input.

## 2. Explicit citation erratum and exact reading boundary

At VPR manuscript LF438, the reference to “the exact finite-R linear formula of [FP16]” must be read as **FP18**, canonical FP LF231–241. The author ledger LF444 repeats the same wrong formula label and also compresses “two visits” into FP21. The precise map in the freshly read canonical [FP] is:

| Actual FP label | Canonical LF | Content relevant here |
|---|---:|---|
| FP16 | 212–219 | Signed-field/current-output identity |
| FP17 | 221–229 | Expected actual conditional variance/current identity |
| FP18 | 231–241 | Exact fixed-radius linear resolvent formula |
| FP19 | 242–246 | Split into two nonnegative errors |
| FP21–FP22 | 257–280 | First and second original-component visits |
| FP23–FP25 | 282–311 | Scalar Laplace continuation |

The author confirmed this map after my report; root confirmed that the adoption layer will state it publicly. This is a citation-label correction, not a replacement premise: VPR Section 4 directly proves the required quadratic formula, and Section 6 directly constructs the required spectral representation. I neither edited VPR nor silently treated a wrongly numbered theorem as its proof.

I freshly read 15 complete source texts or complete source reviews: NP, NPR, DS, DSR, CLK, CLKR, ID, IDR, NW, NWR, canonical FP, peer SC, SCR, QT, and QTR. That is 4,334 source LF. I additionally read PC LF1–135 and PCR LF1–35, a further 170 LF, to verify the admitted profile and natural-plane norm calibration. Thus the fresh source-semantic scope is 4,504 LF, separately from the 1,585 LF in the four author objects. The complete companion reviews are [NPR], [DSR], [CLKR], [IDR], [NWR], [SCR] and [QTR].

The raw FP object was freshly fetched and hashed, and I checked its exact reversible two-LF adoption insertion against the completely read canonical FP. I do not count that as a second full mathematical reread. DO-context, SHF-context and DX-context were freshly identity-checked only in this review. Their old roles and old reading histories are not backfilled as fresh semantic reading. They are not needed for VPR's proof.

No external primary paper was newly read in this round. I reconstructed the finite proofs in DS, CLK and NW themselves, and the complete-record argument in ID, rather than relying on their PASS labels. Their older primary inputs remain declared inputs at their recorded scopes. QT's stated absolute-gradient/SQ premises and ID's earlier FE current construction are not claimed to have received a new whole-paper audit here. PC's later hard-record results were not read or imported. All 21 exact source identities and these distinctions are recorded in the reviewer ledger.

## 3. The original experiment and the theorem's quantifiers: VPR1–VPR6

The source is the original Gaussian lattice weight
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad
 \lambda_R=\sum_xw_R(x)G(0,x),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
The model is the critical nearest-neighbor zero-field free Ising state. The radius belongs to the existing SQ integer sequence, with
\[
 V_R\asymp R^3\lambda_R,\qquad
 cR^{3/2}\le\lambda_R\le CR^2,\qquad G*w_R\le\lambda_R.
\]
The proof does not establish these comparisons at every critical real radius and does not construct a branch with \(\delta_R\to0\). Its conditional limit is along any such branch inside this prescribed SQ. [NP], [QT]

For the fixed plane \(P=\{0\}\times\mathbb Z^2\), the allowed \(\zeta\) is either nonzero, nonnegative and smooth compactly supported, or the specified full Gaussian. The rates and reference probability are
\[
 W_\zeta=\sum_P\zeta_R,\quad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\quad
 q_i=\zeta_R(i)/\lambda_\zeta,\quad
 \mu_i=\zeta_R(i)/W_\zeta,\quad a_{\rm pl}=\lambda_\zeta/W_\zeta.
\]
The same-SQ calibration is \(W_\zeta\asymp R^2\), \(\lambda_\zeta\asymp\lambda_R/R\). The fixed-radius weighted covariance is positive trace class, since its diagonal trace is \(W_\zeta<\infty\); the profile has a positive patch, so its norm is positive. Thus \(\sqrt qG_P\sqrt q\) has norm exactly one, \(\sum q<\infty\), and zero profile sites cause no division. A compact profile observes its positive patch; the Gaussian observes the complete plane. [PC] LF1–135; [PCR] LF1–35; [NP]

The geometry is exactly \(\mathcal Q_R\): choose ordered physical \(x,y\) with weight \(w_xw_yG(x,y)/V_R\), then a current with boundary \(x\triangle y\) and an independent vacuum current, and keep the complete positive-union component \(C\). A repeated root remains present. Its complete countable marked/current law, almost sure component finiteness and finite-box total-variation approximation are the actual [ID] theorem, not a deduction from spin-cylinder convergence.

This geometry is independent of the fresh spin and noise used to define \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\). For each fixed \(C\), the alternative \(P_{C,t}\) uses the genuine free complement state, the unchanged rates on survivors, and pure zero-signal Gaussian noise on \(C\cap P\). The denominator \(P_{0,t}\) is the actual original output law. It is not a matched Gaussian or a posterior selected by \(C\).

The best linear residual \(H_R\) and the conditional variance \(\mathsf A_R\) belong to that same original experiment. Therefore \(\mathfrak D_R=H_R-\mathsf A_R\ge0\) by orthogonal projection. The other term is precisely
\[
 \mathfrak E_R(t)=E_{\mathcal Q_R}
 [e^{-tM_R(C)}\chi^2(P_{C,t}\Vert P_{0,t})],\qquad M_R=\sum_Cq_i.
\]
The manuscript proves existence of this full density before using its nonnegativity. It claims a quantitative small-strength bound for \(H_R-L_R=\mathfrak D_R+\mathfrak E_R\), then a qualitative bound on every fixed compact interval of deterministic strengths on a defect-zero SQ branch. Uniformity in deterministic \(t\) is not a random pathwise supremum. The original current law and normalization survive every step.

## 4. The three current laws and the squared loss: VPR7–VPR12

On a finite induced remainder \(H\), source \(a\ge0\) and rates \(q\) are restricted unchanged. The unnormalized marked measure has total mass \(V_a(H)=a^{\mathsf T}G_Ha\). When this is zero, every statement is interpreted as a zero positive integral, not as a probability under an undefined normalized law.

The kernel \(T_z\) deletes the complete component of a present root in two fresh vacuum currents in the actual remainder. It leaves an absent root alone. An isolated present root is still deleted. This law differs from the sourced-plus-vacuum law \(\mathcal Q_{a,H}\). Later \(a=a_R\) supplies a third, auxiliary positive-source law; it is not the final geometry \(\mathcal Q_R\).

I checked the finite [DS] factorization behind these operations. Summing the two-current weight over connected support partitions gives a positive component activity expansion for \(Z_0(H)^2\), including activity one for singletons. An exposed complete component has zero crossing counts, and its complement contributes exactly the two-vacuum partition function in the true remainder. Thus sequential exposure can be realized from one presampled component partition, proving the commuting and idempotent kernel statements. For the marked numerator, the same complement factor cancels, and complete-component avoidance is exactly the original marked avoidance event. Inclusion-exclusion gives joint visits; independent clocks give the marked Laplace formula. This is the content used from DS, not a claim that the two geometries have the same distribution.

Consequently
\[
 Q_zV_a=(F_z^a)^2,\quad Q_zG(i,j)=G(i,z)G(z,j),\quad
 Q_zF_i^a=F_z^aG(i,z),\quad
 Q_zQ_iV_a=V_a\mathcal Q_{a,H}(i,z\in C),
\]
and \(P_t^qV_a=V_aE_{\mathcal Q_{a,H}}e^{-t\sum_Cq}\). The matrix identity follows by coefficient comparison for nonnegative source polynomials, retaining diagonal terms. Idempotence handles \(i=z\). The \(Q_z=I-T_z\) are not positive operators; no later inequality is propagated through them. [DS], [NW]

Write \(\Delta_zG=G_H-G_{H\setminus C_z}\) for the vacuum-root experiment. Direct expansion before expectation gives
\[
 Q_z[(F_i^a)^2]=2F_i^aF_z^aG(i,z)-E_z^{00}[(\Delta_zF_i^a)^2].
\]
The independently checked [NW] (NW21) identity in the marked law is
\[
 V_a\{\mathcal Q_{a,H}(i,z\in C)+E_{\mathcal Q_{a,H}}[\Delta_CG(i,z)^2]\}
 =2F_i^aG(i,z)F_z^a .
\]
Both contain the identical visit term. Subtraction therefore yields
\[
 E_z^{00}[(\Delta_zF_i^a)^2]
 =V_aE_{\mathcal Q_{a,H}}[\Delta_CG(i,z)^2],
\]
with no leftover factor two and with the square inside the expectation. For \(i=z\), the first loss is \(F_i^a\) deterministically, while \(\Delta_CG(i,i)=1_{\{i\in C\}}\); the first-visit identity makes both sides \((F_i^a)^2\). Absent coordinates are zero. Multiplication by \(q_iq_z\) and summation proves VPR12 exactly.

All losses are entrywise nonnegative by zero-field ferromagnetic comparison. Their matrices are not assumed positive semidefinite. This distinction is needed in the later reoptimization and has been respected.

## 5. Plane inputs and the all-four-slot budget: VPR13–VPR16

The freshly read NP/NPR and QT/QTR give, at this same normalization,
\[
 G(i,j)\le C_\zeta a_{\rm pl}K_R(i,j),\quad
 K_R=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\},\quad
 \mu^{\otimes2}(K_R>L)\le C_\zeta L^{-4/3}.
\]
The two-dimensional ball count and the \(O(R^{-2})\) point mass bound for \(\mu\) retain diagonal atoms. They also give
\[
 T_R^m={R\over\sqrt V}\sum_z\zeta(z/R)\sigma_{(m,z)},\quad
 \|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4},\quad
 \|T_R^m\|_6+\|X_R/\sqrt V\|_6\le C_\zeta .
\]
I read QT's actual layer proof, including its summable overlap at large transverse distances; its stated Schwartz scope contains the full Gaussian. PC's complete calibration portion covers the compact positive patch and the Gaussian Fourier/Schur comparison. No compact support is silently imposed on the Gaussian. The \(m=0\) increment is exactly zero.

The extra row bound in VPR14 follows directly: the constant part of \(K_R\) contributes \(O(R^2)\) to \(\sum_j\zeta_R(j)K_R(i,j)\), and the singular part contributes at most
\[
 C R^{3/2}\sum_{r\le R}(1+r)(1+r)^{-3/2}=O(R^2).
\]
Multiplying by \(a_{\rm pl}\asymp\lambda/R^3\), then dividing by \(\lambda_\zeta\asymp\lambda/R\), proves \(\sup_i\sum_jq_jG(i,j)\le C_\zeta\). The estimates are uniform in the center, observer restriction and genuine descendant, using entrywise GKS comparison.

For fixed \(B\ge1\), set \(a_R=w_R+BR\zeta_R\), \(A=X_{a_R}/\sqrt V=Z+BT_R^0\). Average the exact lattice layers \(-h,\ldots,h\):
\[
 T_h=(2h+1)^{-1}\sum_{m=-h}^hT_R^m,\qquad A_h=Z+BT_h,\quad 0\le h\le R.
\]
Their sixth norms are uniformly bounded, and \(\|A-A_h\|_2\le C_{\zeta,B}(h/R)^{1/4}\), with zero error at \(h=0\). Each positive coefficient of \(A_h\) is bounded by \(C_{\zeta,B}R/(h+1)\) times the original \(w_R/\sqrt V\). Indeed \(\zeta(z)e^{|z|^2/2}\) is bounded in each admitted case, and the inverse normal Gaussian factor for \(|m|\le R\) is at most \(e^{1/2}\).

Entrywise positivity of the negative fourth Ursell kernel controls all four slots:
\[
 0\le-\kappa_4(A_h)\le C_{\zeta,B}\delta[R/(h+1)]^4.
\]
For the replacement by \(A\), expand the fourth power, place the single difference in \(L^2\), and the other three factors in \(L^6\). Expand the squared variance separately and use Cauchy-Schwarz. This proves
\[
 |\kappa_4(A)-\kappa_4(A_h)|\le C_{\zeta,B}\|A-A_h\|_2 .
\]
It does not infer a sixth-moment bound for a signed difference from its small variance.

With \(h=\lfloor R\delta^{4/17}\rfloor\), the two errors are \(O(\delta^{1/17})\). If the floor is zero, the approximation error is exactly zero and \(\delta R^4\le\delta^{1/17}\). At \(\delta=0\), taking \(h=0\) gives zero directly. Hence \(D_{a}^{\rm original}\le C_{\zeta,B}V^2\delta^{1/17}\). This genuinely pays three- and four-plane-slot terms; it does not reuse a two-plane-only bound as though it covered them.

The finite [CLK] (CLK16) comparison is then used exactly in its allowed range:
\[
 |U_\kappa(x_1,x_2,x_3,x_4)|\le -U_J(x_1,x_2,x_3,x_4),\qquad J_e\ge|\kappa_e|.
\]
I read the complete CLK proof and review: the finite half-angle/clock expansion and its parity sectors retain the normalized mixed partition factors, the replica fourth expression is \(-U_4/2\), and repeated physical labels remain legal. To apply it here, embed the finite \(H\), set its external incident couplings to zero, and set removed source coefficients to zero. Increase the embedding box and the summable source in the original model. This gives \(0\le D_{a,H}\le D_a^{\rm original}\). It uses only zero-field fourth order on true descendants, not signed-posterior or general higher-order monotonicity.

## 6. The unnormalized cutoff in every descendant: VPR17–VPR19

Let \(c_H=V_{a,H}/V\). Covariance comparison gives \(c_H\le C_{\zeta,B}\), without any positive lower bound; the row estimate gives \(F_{a,H}(i)\le C_{\zeta,B}\lambda\) on the plane. For \(b_C^H(i,j)=\Delta_CG_H(i,j)/a_{\rm pl}\), NW's exact first deletion response and the GKS nonnegativity of \(\operatorname{Cov}_H(X_a^2,\sigma_i\sigma_j)\) imply
\[
 c_HE_{\mathcal Q_{a,H}}b_C^H(i,j)
 \le {F_{a,H}(i)F_{a,H}(j)\over V a_{\rm pl}}\le C_{\zeta,B}.
\]
The product with \(c_H\) is always an undivided positive integral; it is zero at zero local source mass.

Since \(a_R\ge R\zeta_R\), contracting the same response with the two plane slots gives
\[
 c_Hu_H=
 {-\kappa_{4,H}(X_a,X_a,X_{\zeta,P},X_{\zeta,P})
       \over 2V\lambda_\zeta W_\zeta}
 \le {D_{a,H}\over 2VR^2\lambda_\zeta W_\zeta}
 \le C_{\zeta,B}\delta^{1/17}.
\]
Here \(u_H=\int E b_C^H\,d\mu^{\otimes2}\) when defined. The exact cancellation of \(V_{a,H}\) precedes the bound. The remaining factor \(V/(R^2\lambda_\zeta W_\zeta)\) is of order one. A small local source variance is therefore harmless.

Because \(0\le b_C^H\le C_\zeta K_R\), the cutoff yields
\[
 \begin{split}
 c_HE_{\mathcal Q_{a,H}}\Gamma_{q,H}
 &=\int c_HE[(b_C^H)^2]\,d\mu^{\otimes2}\\
 &\le C_{\zeta,B}\{L\delta^{1/17}
       +\int_{\{K_R>L\}}K_R\,d\mu^{\otimes2}\}\\
 &\le C_{\zeta,B}\{L\delta^{1/17}+L^{-1/3}\}.
 \end{split}
\]
The large-value integral includes its boundary term in the usual tail integration. Set \(L=\delta^{-3/68}\); both powers are \(\delta^{1/68}\). At zero integrated mean, positivity and Tonelli give a zero square integral directly. This proves VPR19 uniformly in every finite genuine \(H\):
\[
 V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{q,H}
 \le C_{\zeta,B}V\delta^{1/68}.
\]
Observer restriction only removes nonnegative summands. Fixed finite-hole infinite domains can be obtained by ID; the finite uniform bound already suffices for the finite semigroup. The right side remains the original \(V,\delta\), not descendant-normalized parameters.

## 7. Exact signed reoptimization and the positive semigroup: VPR20–VPR25

On a finite ambient graph with zero-extended \(G=G_H\), let \(f=w_R\), \(F=Gf\), \(K=\sqrt qG\sqrt q\), and
\[
 \psi_t(G)=f^{\mathsf T}Gf
 -tF^{\mathsf T}\sqrt q(I+tK)^{-1}\sqrt qF,\qquad
 r_t=f-t\sqrt q(I+tK)^{-1}\sqrt qGf .
\]
This is the minimum of \(\|b\|^2+(f-\sqrt t\sqrt q\,b)^{\mathsf T}G(f-\sqrt t\sqrt q\,b)\), so it is the actual best linear residual without a Gaussian-spin assumption.

For a true deletion \(G'=G-\Delta\), evaluate the new quadratic at the old minimizer. Its value drops by \(r_t^{\mathsf T}\Delta r_t\), its half-gradient is \(\sqrt t\sqrt q\,\Delta r_t\), and its half-Hessian is \(I+tK'\). Completing the square gives exactly
\[
 \psi_t(G')-\psi_t(G)
 =-r_t^{\mathsf T}\Delta r_t
 -t(\sqrt q\,\Delta r_t)^{\mathsf T}(I+tK')^{-1}
                    (\sqrt q\,\Delta r_t).
\]
This derivation does not commute \(G,G'\), \(q\), or either resolvent, and does not use \(\Delta\succeq0\).

The identities \(\sqrt qGr_t=(I+tK)^{-1}\sqrt qF\) and \(\partial_t\psi_t=-r_t^{\mathsf T}GqGr_t\), together with \(E_z^{00}\Delta_zG=Ge_ze_z^{\mathsf T}G\), imply
\[
 \mathcal L_q\psi_t=\partial_t\psi_t-t\mathcal R_t,\quad
 \mathcal R_t=\sum_zq_zE_z^{00}
 [(\sqrt q\,\Delta_zG r_t)^{\mathsf T}
   (I+tK')^{-1}(\sqrt q\,\Delta_zG r_t)]\ge0 .
\]
The inverse lies between zero and the identity because \(G'\) is a covariance. No Loewner comparison between \(G'\) and \(G\) is needed.

Choose \(t_\zeta C_\zeta\le1/2\) in the row bound. The Neumann series gives
\(\|(I+tG_{H,P}q)^{-1}F_{H,P}\|_\infty\le2\lambda\) on every descendant and restricted observer. The identity
\[
 r_t(i)=f_i-tq_i[(I+tG_{H,P}q)^{-1}F_{H,P}]_i
\]
uses no inverse of \(q_i\). Outside the observer the correction vanishes. Since \(\lambda/\lambda_\zeta=O_\zeta(R)\), choose fixed \(B\) so that \(2t_\zeta\lambda/\lambda_\zeta\le BR\) on the SQ tail. Then \(|r_t|\le a_R\). The row constant was chosen before \(B\), so this selection is not circular.

Entrywise positivity of \(\Delta_zG\), the inverse bound, and Sections 4–6 now give
\[
 \mathcal R_t(H)\le
 \sum_{z,i}q_zq_iE_z^{00}[(\Delta_zG|r_t|)_i^2]
 \le V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{q,H}
 \le C_\zeta V\delta^{1/68}.
\]
This is the required uniform signed-source bound, including descendants reached after many deletions. It never applies the nonpositive \(Q_z\) to an inequality.

Finally differentiate \(P_s^q\psi_{t-s}\). The derivative is
\(-(t-s)P_s^q\mathcal R_{t-s}\). Positivity of the genuine Markov semigroup, which is the legitimate order operation, yields
\[
 0\le\psi_t(G_{H_0})-P_t^qV_f(H_0)
 =\int_0^t(t-s)P_s^q\mathcal R_{t-s}(H_0)\,ds
 \le C_\zeta Vt^2\delta^{1/68}.
\]
The final Laplace term is \(V_f(H_0)E_{\mathcal Q_{f,H_0}}e^{-tM}\), with \(f=w_R\), not the auxiliary \(a_R\). Empty descendants and zero local masses were already covered. This completes the new finite estimate.

## 8. Fixed-radius outer passage and complete records: VPR26

For a finite plane observer \(I\), first keep \(R,t,q,w_R\) fixed and increase free outer boxes. The current law is passed using the complete [ID] theorem, including ordered physical marks and internal integer counts; it is not reconstructed merely from convergence of Ising covariances. The source normalizer \(V_f(H_0)\) tends to the original \(V_R\).

I checked the ID proof's actual finite-hole mechanism. For a fixed finite removed set, the event that the relevant incident current counts vanish has strictly positive probability bounded below by the finite-energy insertion estimate. Enlarging the finite marked record by the endpoints of these incident edges makes the conditioning event visible to the complete record. Conditional total-variation convergence then gives the genuine complement law. Source compatibility is handled by finite parity paths; incompatible terms are zero. The summable source mixture is passed by its positive coefficient tails. These are stronger inputs than spin-cylinder convergence alone. [ID], [IDR]

At this stage \(M_I\le\sum_Iq_i\), the finite linear covariance matrix and target-covariance vector converge, and deterministic \(\ell^1\) tails recover the full target in \(L^2\). For each fixed finite \(C\), the genuine complement spin marginals converge. A pointwise limit for each such \(C\), together with complete-record TV on a countable space, suffices; no common outer-volume threshold for all random holes is required.

Only afterwards increase \(I\) to the positive-rate plane. The missing component mass is uniformly bounded over all \(C\) by \(\sum_{P\setminus I}q_i\to0\). The best linear predictors are orthogonal projections onto increasing closed linear spans. Their residual variances therefore converge. This passes VPR25 to
\[
 0\le H_R(t)-L_R(t)\le C_\zeta t^2\delta_R^{1/68}
 \quad(0\le t\le t_\zeta)
\]
with exactly the original normalization. Finite source, free outer box, actual component and observer limits are all completed at fixed radius, before any same-SQ limit.

## 9. The actual denominator and the full likelihood: VPR27–VPR30

I separately checked the true-output identity, since the Laplace comparison alone does not supply a likelihood. On a finite graph let
\[
 Z_H(h)=2^{-|H|}\sum_{\sigma_H}
 \exp\{\sum_{e\subset H}J_e\sigma_e+\sum_{i\in H}h_i\sigma_i\}.
\]
For the complete marked component activity \(W_f(C)\) and
\(a_C=Z_{H\setminus C}(0)/Z_H(0)\), the exact normalization is
\[
 V_f(H)\mathcal Q_{f,H}(C)=W_f(C)a_C^2 .
\]
Writing \(r_C(h)=Z_{H\setminus C}(h)/Z_H(h)\), the finite NW identity is
\[
 \operatorname{Var}_h X_f=\sum_CW_f(C)r_C(h)^2 .
\]

The signed-field step is legal. In NW's finite ghost expansion the exponential series is absolutely convergent. At a fixed total edge count, switching preserves its sign even when ghost couplings have signs. Subtracting the product of magnetizations leaves precisely the marked component avoiding the ghost; the complement supplies the squared partition function. Thus this is an algebraic identity, not a positive probability representation of signed currents. Repeated physical source labels retain their root and satisfy the same formula. I read the complete NW derivation and its review.

For the observation field \(h_i=\sqrt{tq_i}\,y_i\), the full spin signal contributes its constant \(-tq_i/2\) in the Gaussian density. On deleted observed coordinates that signal is absent. Therefore
\[
 D_{C,I}(t)=\frac{p_{C,t,I}}{p_{0,t,I}}
 =e^{tM_I(C)/2}\frac{r_C(h)}{a_C}.
\]
The factor has the displayed positive exponent. Replacing deleted coordinates by independent fair-spin signals would change it and invalidate the claimed experiment. Substitution into the covariance identity yields
\[
 \frac{E\operatorname{Var}(X_f\mid Y_I(t))}{V_f(H)}
 =E_{\mathcal Q_{f,H}}\left[e^{-tM_I(C)}
                      E_{P_{0,t,I}}D_{C,I}(t)^2\right].
\]

For fixed finite \(I,R,t\), write \(S=t\sum_Iq_i\). Original zero mean and Jensen give \(p_{0,I}\ge e^{-S/2}\varphi_I\). Every genuine complement output, regardless of the removed set, obeys
\[
 p_{C,I}(y)\le\varphi_I(y)
 \exp\{\sum_{i\in I}\sqrt{tq_i}|y_i|\}.
\]
Thus
\[
 {p_{C,I}(y)^2\over p_{0,I}(y)}
 \le\varphi_I(y)\exp\{S/2+2\sum_{i\in I}\sqrt{tq_i}|y_i|\},
\]
an integrable bound independent of the outer domain and \(C\) at these fixed parameters. This gives genuine density and second-moment convergence from finite spin mixtures and complement convergence. Complete-current TV plus dominated convergence over the countable component space passes the right side. The target's summable deterministic tail and conditional-expectation contraction pass the left side. No infinite partition function or scale-uniform denominator bound is introduced.

Now place all finite-observer likelihoods on the actual joint reference
\(\mathcal Q_R(dC)P_{0,t}(dY)\), with the sigma-field containing the entire \(C\) and the observed \(Y_I\). They are a consistent mean-one likelihood martingale. The already proved finite-observer identity gives
\[
 E_{\mathcal Q_R}E_{P_{0,t}}D_{C,I}(t)^2
 \le e^{t\sum_Pq_i}
 E_{\mathcal Q_R}[e^{-tM_I}E_{P_{0,t}}D_{C,I}(t)^2]
 \le e^{t\sum_Pq_i}.
\]
This is finite for every fixed \(R,t<\infty\). It constructs a joint \(L^2\) limit; it is not a small error or a radius-uniform estimate.

The martingale limit has mass one. Its finite-dimensional marginals agree with \(\mathcal Q_R(dC)P_{C,t}(dY)\), so it identifies precisely the actual complete joint alternative. Uniform integrability preserves its conditional mass one given \(C\); disintegration gives the individual density for \(\mathcal Q_R\)-almost every component. This does not assume full-output absolute continuity before proving it.

Since the martingale converges in \(L^2\), its squares converge in \(L^1\). The survival factors converge uniformly in \(C\), bounded by the deterministic rate tail. The actual conditional expectations and the linear projections converge separately in \(L^2\). One may therefore pass the finite identity and split off the constant-one density moment:
\[
 \mathsf A_R=L_R+\mathfrak E_R,\qquad
 H_R-L_R=\mathfrak D_R+\mathfrak E_R.
\]
Both nonnegative terms exist for every fixed radius and every finite strength. Their difference was not asserted to be monotone along observer exhaustion. Together with Section 8, this proves VPR5 without a matched-reference likelihood theorem.

## 10. The natural-plane spectral representation: VPR31–VPR32

To represent a bulk target when the observation rate is zero off the plane, VPR uses strictly positive bulk rates solely as operator coordinates:
\[
 q_b=w_R/\lambda_R,\quad K_b=\sqrt{q_b}G\sqrt{q_b},\quad
 u_i=\sqrt{\lambda_Rw_R(i)},\quad v=K_b^{1/2}u .
\]
Schur with weight \(\sqrt{w_R}\) gives \(0\preceq K_b\preceq I\). At fixed \(R\), \(u\in\ell^2\) and \(\|v\|^2=V_R\). Let
\[
 \mathsf D_R=\operatorname{diag}(q_i/q_{b,i}),\quad
 A=\sqrt{\mathsf D_R}K_b^{1/2},\quad B_R=A^*A.
\]
The multiplier is bounded at each radius and zero off the plane, but its bound grows as \(O_\zeta(R)\). It is not admitted into FP's radius-uniform bounded-multiplier error estimate.

The product identity
\[
 AA^*=\sqrt qG_P\sqrt q,\qquad
 \|B_R\|=\|A^*A\|=\|AA^*\|=1
\]
is exact and does not commute factors. Also \(Av=\sqrt q\,G w_R\). Inserting these identities into the actual linear residual and using
\(I-tA^*(I+tAA^*)^{-1}A=(I+tA^*A)^{-1}\) gives
\[
 H_R(t)=\frac{\langle v,(I+tB_R)^{-1}v\rangle}{V_R}
       =\int_{[0,1]}(1+t\ell)^{-1}\nu_R(d\ell).
\]
This is the FP18 algebra with the independently verified fixed-radius operators. It invokes no Gaussian law for the spins and no uniform control of \(\mathsf D_R\).

**A zero spectral atom is permitted.** The vector \(v\) is not supplied as \(B_R^{1/2}\) times a vector with a uniform norm budget. The bulk inverse-moment or no-zero-atom statements therefore cannot be carried to this plane operator. The presence of the auxiliary bulk coordinates changes neither the observed plane nor its natural calibration.

The original NW first- and two-visit identities now give
\[
 E_{\mathcal Q_R}M_R
 =\frac{F_w^{\mathsf T}qF_w}{V_R}
 =\frac{\langle v,B_Rv\rangle}{V_R}\le1,
\]
\[
 E_{\mathcal Q_R}(M_R^2+\Gamma_R^{\rm pl})
 =\frac{2F_w^{\mathsf T}qGqF_w}{V_R}
 =\frac{2\langle v,B_R^2v\rangle}{V_R}\le2 .
\]
All sums include repeated physical coordinates. Their fixed-radius passage can be done before extracting these uniform spectral bounds: \(M_R\le\sum q\), \(\Gamma_R^{\rm pl}\le(\sum q)^2\), and the missing rate tails are deterministic. These fixed-radius bounds may grow with radius; only the resulting spectral moment identities supply the uniform constants.

## 11. Scalar rigidity on the whole chosen branch and actual TV: VPR33–VPR34

Consider any selected branch inside the prescribed SQ with \(\delta_R\to0\). The first-moment bound makes the actual laws of \(M_R\) tight; \(\nu_R\) are probabilities on compact \([0,1]\). From any sequence take joint weak limits \(\eta,\nu\). Let \(\rho=\operatorname{Law}(\Lambda E_0)\), with \(\Lambda\sim\nu\) independent of \(E_0\sim\operatorname{Exp}(1)\).

The small-strength estimate, already proved at natural calibration, identifies the Laplace transforms of \(\eta\) and \(\rho\) on \(0<t<t_\zeta\). Each probability Laplace transform is real analytic near every positive \(t\): expansion in \(h\) is absolutely dominated by \(e^{-(t-|h|)x}\le1\) when \(|h|<t\). Equality therefore extends along the connected positive axis. At the positive integers, these are all positive moments of the pushforward by \(x\mapsto e^{-x}\); total mass gives its zeroth moment. Polynomial approximation on \([0,1]\) identifies the pushforward measures and hence the original laws. Tightness has already excluded escape to infinity. Thus \(\eta=\rho\). This is the credited scalar FP mechanism, also present in the bulk peer SC; VPR pays a different small-strength premise.

The argument uses a moving spectral law. It does not require a uniquely convergent covariance or a new subsequence in the theorem's conclusion. Both \(H_R\) and \(L_R\) have Lipschitz constant at most one on the nonnegative strength axis. If uniform convergence on \([0,T]\) failed, a bad \(t_R\) would have a convergent subsequence; the joint weak limits above and these Lipschitz bounds would force its discrepancy to zero. Hence
\[
 \sup_{0\le t\le T}(H_R(t)-L_R(t))\to0
\]
for each fixed finite \(T\), along the entire chosen branch. Exact nonnegativity splits this into control of each of \(\mathfrak D_R,\mathfrak E_R\). There is no stated rate outside the initial interval.

For the actual joint output law, restrict first to \(M_R\le K\). Conditional Cauchy-Schwarz and \(e^{-tM_R}\ge e^{-TK}\) give
\[
 E_{\mathcal Q_R}d_{\rm TV}(P_{C,t},P_{0,t})
 \le\frac12e^{TK/2}\sqrt{\mathfrak E_R(t)}
       +\mathcal Q_R(M_R>K)
 \le\frac12e^{TK/2}\sqrt{\mathfrak E_R(t)}+\frac2{K^2}.
\]
The convention is \(d_{\rm TV}=\sup_A|P(A)-Q(A)|\). The joint TV equals the average conditional TV because the countable geometry marginal is identical on both sides. Take the radius limit with \(T,K\) fixed, then \(K\to\infty\). This proves the complete-record TV statement uniformly on compact deterministic strengths.

This argument does not remove the damping from the chi-square expectation. A survival cutoff plus a polynomial mass bound suffices for TV, but supplies no undamped chi-square or relative-entropy convergence. No natural-plane exponential-\(\Gamma\) estimate is inserted.

## 12. The scalar \(W_2\) consequence and zero-atom boundary: VPR35

Define the moving comparison \(\rho_R=\operatorname{Law}(\Lambda_RE_0)\), \(\Lambda_R\sim\nu_R\). The preceding subsequence argument gives weak comparison of the actual scalar mass and \(\rho_R\). The freshly checked NP1 input adds
\[
 E\Gamma_R^{\rm pl}\le C_\zeta\delta_R^{1/36}\to0.
\]
The exact second identity in Section 10 then yields
\[
 EM_R^2-2\int\ell^2\nu_R(d\ell)=-E\Gamma_R^{\rm pl}\to0 .
\]

On a jointly convergent subsequence, \(\int\ell^2\nu_R\to\int\ell^2\nu\) by compact support, and \(2\int\ell^2\nu=E_\rho x^2\) is the second moment of the same weak limit identified above. Therefore the actual second moments converge to the second moment of their weak limit. Truncation of \(x^2\) now supplies uniform integrability and the \(W_2\) criterion. Merely knowing \(EM_R^2\le2\) would not have sufficed for that step.

The comparison laws themselves have all fixed moments bounded by the corresponding exponential moments because \(0\le\Lambda_R\le1\); their weak convergence thus also implies \(W_2\) convergence. The triangle inequality on common subsequences, followed by the same bad-subsequence argument, proves the claimed moving-law \(W_2\) convergence on the entire chosen branch.

This is one scalar naturally calibrated plane ray. It establishes neither a joint spectral representation for noncommuting profiles, a process law, a third-moment comparison, a unique spectral limit, nor exclusion of a zero atom. In the freshly read peer SC, the bulk vector has an additional range/inverse-moment structure that does exclude the zero atom and yields stronger bulk moment conclusions. That structure is absent here and was not imported. SC's own credit to the earlier peer MS publication is retained as that source's attribution; I did not newly audit the unrefetched MS text.

## 13. The finite matched-density diagnostic: VPR36–VPR37

The diagnostic uses a legal finite induced domain made from isolated even-sublattice plane sites in a positive profile patch. Its remaining edges are absent, so its spins are independent fair signs. Its rates are the original \(q\), not a variance-normalized rate for this new domain. This is a genuine finite-domain test of a proposed uniform-domain route, not a typical-domain claim under \(\mathcal Q_R\).

For one site \(s=tq_i\), whiten the output \(\sqrt{s}\sigma+Z\) by \(\sqrt{1+s}\). Its fourth probabilists' Hermite mean equals its fourth cumulant, \(-2s^2/(1+s)^2\). Under the covariance-matched product Gaussian, the coordinate \(H_4\)'s are orthogonal with squared norm \(24\). Projection of the density ratio minus one onto these coordinates therefore gives
\[
 \chi^2(p_H\Vert g_H)\ge
 \frac16\sum_{i\in H}\frac{s_i^4}{(1+s_i)^4}.
\]
If the chi-square were infinite, this lower bound would still hold. The coefficient \(4/24=1/6\) is correct.

There are order \(R^2\) admitted isolated sites in a fixed positive patch, and \(q_i\asymp_\zeta R/\lambda_R\) there. For fixed positive \(t\), the SQ bounds imply \(\sup_iq_i\to0\), so this necessary term is bounded below by \(c_{\zeta,t}R^6/\lambda_R^4\). The standing lower bound \(\lambda_R\ge cR^{3/2}\) alone does not force this expression to vanish. This is a missing-premise diagnostic, not proof that the actual critical sequence saturates that lower bound or that the defect-zero branch fails.

The contrasting deleted-coordinate term is paid under the exact original geometry:
\[
 E_{\mathcal Q_R}\sum_{i\in C}q_i^4
 =\sum_iq_i^4F_w(i)^2/V_R
 \le(\sup_iq_i)^3EM_R
 \le C_\zeta(R/\lambda_R)^3\to0.
\]
It is just the first-visit identity with the original rates, including repeated roots. It controls this diagonal contribution alone. It does not control the remaining complement cumulants, the original output denominator, or a positive native response.

## 14. Coverage, credit and final boundary

| VPR formulas | Independent reconstruction in this review |
|---|---|
| 1–6 | Original model, SQ, profile calibration, true laws and precise conditional conclusion, Sections 3, 8–11 |
| 7–8 | Positive complete-component kernels, source normalization, diagonal queries, Section 4 |
| 9–12 | Exact squared loss and cancellation of the two-visit term, Section 4 |
| 13–14 | Full profile inputs, diagonal tail and uniform row bound, Section 5 |
| 15–16 | All-four-slot averaging, zero-floor case and finite CLK descendant comparison, Section 5 |
| 17–19 | Local-mass cancellation and unnormalized weak-tail cutoff, Section 6 |
| 20–22 | True linear prediction and noncommuting quadratic deletion identity, Section 7 |
| 23–25 | Uniform signed-source envelope and positive-semigroup Duhamel estimate, Section 7 |
| 26 | Actual fixed-radius source/box/component/observer passage, Section 8 |
| 27–30 | Signed finite normalization, real denominator, joint \(L^2\) likelihood and exact split, Section 9 |
| 31–32 | Growing fixed-radius multiplier, natural norm one and complete visit moments, Section 10 |
| 33–34 | Whole-branch scalar rigidity, compact deterministic strengths and actual joint TV, Section 11 |
| 35 | Weak-plus-matching-second-moment \(W_2\) passage, Section 12 |
| 36–37 | Finite induced-domain diagnostic and exact original deleted-diagonal bound, Section 13 |

The new contribution reviewed here is the natural-plane small-strength payment that is uniform over genuine descendants, and its use with exact original-output identities. The finite kernels and marked Laplace mechanism are DS's prior work; ID supplies the actual critical laws and complete-record passage; NW supplies the original covariance/visit/output identities; CLK supplies its finite all-label fourth comparison; NP and its stated plane ancestors supply the lattice calibration, increment and cutoff inputs. FP and the bulk spectral sources supply the scalar continuation mechanism. Those credits are unaffected by this review.

The proof preserves the original source, \(V_R,\lambda_R,\delta_R\), natural \(q\), geometry and output denominator. No zero-field reset of a posterior, arbitrary-current replacement, Gaussian Schur equality for a true Ising deletion, or spectral-gap assumption is used. In particular, the theorem's geometry is the ordered sourced-plus-vacuum complete component, not a one-color native odd component.

The remaining limits are substantive. The scale conclusions require the unproved same-SQ defect-zero hypothesis. Every \(T\) is fixed before that scale limit. A zero plane spectral atom remains allowed, so no hard-plane recovery follows. Undamped output chi-square, a positive native or Binder floor, a thermal response lower bound, non-Gaussianity of a scaling limit, and conformal invariance are not established. The original problem remains open.

**Final decision:** adopt VPR's stated mathematical results with the explicit FP label correction in Section 2 and the source/role boundaries above. Preserve the four author objects byte for byte. This is one independent review of this new manuscript; it adds no review votes to ancestors. The companion exact ledger, identity protocol and freeze identify this review package.

## Source links

[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-natural-plane-deletion-moments-batch17.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[DSR]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-deletion-semigroup-marked-laplace.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[CLKR]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[IDR]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[NWR]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-review.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
[SC]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/spectral-component-mass-law.md
[SCR]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-spectral-component-mass-law.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
[QTR]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-sq-plane-trace-and-profile-height.md
[PC]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-channel-trace-recovery-batch15.md
[PCR]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-plane-channel-trace-recovery-batch15.md
