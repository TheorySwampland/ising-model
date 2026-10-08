# Independent complete review of the natural-plane deletion moments, batch 17

2026-10-08 UTC. Reviewer: **flow17**, a nonauthor of this manuscript. **Disposition: PASS; no mandatory mathematical correction.** The conclusion applies to the exact author v1 identified below and to its stated original-current, same-SQ experiment. It does not establish a positive Binder floor or actual natural-plane output comparison.

The reviewer read and reconstructed the complete 366-LF manuscript, including every displayed statement NP1–NP27, the endpoint example, the volume/record passages, the failed transfers and the source/authorship boundary. The principal new estimates are valid:
\[
 \eta_R\le C_\zeta\delta_R^{1/9},\qquad
 E_{\mathcal Q_R}\Gamma_R^{\rm pl}\le C_\zeta\delta_R^{1/36},
\]
with the exact discrete \(h=0\) case included. The first-moment tail is uniformly \(O((1+x)^{-1/2})\), the stated deficit-sensitive moments hold for every \(0<p<3/2\), and the two directions of Gaussian-reference KL are at most \(C_\zeta\alpha^2\delta_R^{1/36}\) for every finite \(\alpha\ge0\).

## 1. Version, independence and actual source scope

The reviewed file is [natural-plane-deletion-moments-batch17.md](natural-plane-deletion-moments-batch17.md), exactly **26,485 UTF-8 bytes / 366 LF**, SHA-256 **b1adab352d2548ce36e33ebed3997693419681b924a4b262ebcf8f2c7c5d2127**, Git blob **6707a5c144a9bd738648740b2611dfca0ed74434**. A byte-exact pre-review snapshot was retained. The final verification below checks the same identity again. No author file, older frozen file, other unit file or navigation was edited.

The author found and wrote NP before this review was assigned. The reviewer supplied no NP argument before the author freeze and did not direct its development. The reviewer's separate batch-17 low-cycle-rank source-flow manuscript is not an input to NP. Root's task assignment and subsequent coordination do not constitute a second review by this reviewer.

The common source checkpoint is commit **49750f735354bbf8060266fbb64bbda159d47dee**, full tree **e9f07d21b10bb536e9bd32f2b5fc0c6282f28ca4**. The author intake [batch-17-plane-source-intake.md](../input/batch-17-plane-source-intake.md) was read in full as a source map. Its author's full-reading claims are not substituted for this reviewer's own reading. The following ranges are the actual substantive reads by this reviewer; LF numbers refer to the exact checkpoint bodies, including their adoption/history lines.

| Source in its unit's work directory | Actual fresh read | Use in this review |
|---|---:|---|
| 3.3.4, sq-plane-trace-and-profile-height.md (QT) | All 374 LF | Same-SQ plane envelope, normal increment, positive sixth-moment envelopes, compact-profile calibration |
| 3.3.4, review-sq-plane-trace-and-profile-height.md | All 300 LF | Complete prior review of those QT inputs |
| 3.3.2, static-exponential-covariance-deletion-tails.md (GE) | All 241 LF | Exact original-current pointwise mean, normalization, credited bulk cutoff antecedent |
| 3.3.2, review-static-exponential-covariance-deletion-tails.md | All 174 LF | Complete prior review, including source and adoption boundary |
| 3.3.3, uniform-genuine-deletion-output-relative-entropy.md (DO) | All 491 LF | Complete marked-current passage, genuine free complements, finite Gaussian KL Hessian, actual bounded-bulk density scope |
| 3.3.3, review-uniform-genuine-deletion-output-relative-entropy.md | All 277 LF | Complete prior review of those interfaces |
| 3.3.4, plane-channel-trace-recovery-batch15.md (PC) | LF 1–135 of 361 | Both admitted profiles; actual Gaussian-profile calibration proof PC9 and its near/far bounds |
| 3.3.4, review-plane-channel-trace-recovery-batch15.md | LF 1–35 of 76 | Calibration review; no fresh complete PC audit |
| 3.3.4, plane-local-information-decoupling-batch16.md (MD) | LF 1–109 and 146–246 of 294 | Plane rows, stated rate normalization, actual finite-set information and macroscopic limitation |
| 3.3.4, review-plane-local-information-decoupling-batch16.md | LF 1–61 and 96–175 of 265 | Corresponding row, information, record and scope checks |
| 3.3.3, strength-homogeneous-fisher-and-subset-prediction.md (SHF) | LF 9–50 and 275–329 | Original strong input, bounded profile/target statement, signed-posterior and plane-height restriction |
| 3.3.3, review-strength-homogeneous-fisher-and-subset-prediction.md | LF 61–85 and 321–364 | Corresponding input and strength/scope review |
| 3.3.3, actual-original-current-output-chi-square.md (DX) | LF 1–75, 122–229 and 246–312 | True density denominator, original-current average, exponential cost, full actual output and native/plane restrictions |
| 3.3.3, review-actual-original-current-output-chi-square.md | LF 35–98, 147–227 and 250–355 | Corresponding density, unchanged current, countable-output and limitation review |
| 3.3.4, plane-output-linear-response-budget-batch16.md (LR) | LF 9–58 and 188–289 of 329 | Actual target/channel; complete finite residual identity, ordered passage and remaining nonlinear tail |
| 3.3.4, review-plane-output-linear-response-budget-batch16.md | LF 62–95 of 113 | Corresponding corrected-target martingale and volume/record review |

Every source body above was independently hashed against the common complete tree. The scratch record **flow17-NP-review-source-ledger.json** contains the full repository paths, byte counts, LF counts, SHA-256 and Git identities, exact read ranges and roles. It also binds the reviewed manuscript and the intake. Only the six QT/GE/DO main/review bodies are claimed freshly read in full among the upstream mathematical sources. PC, MD, SHF, DX and LR were read to the bounded ranges just listed. Their omitted sections are not represented as newly audited.

The complete AGENTS.md and original problem were read earlier in this same batch. AGENTS2.md was not read. The known local extra-final-LF difference in AGENTS.md is recorded without editing it. No Forum body, referenced DE/GN/PE/PN/TO/QD manuscript, ID/NW/FE ancestor, or primary spectral/MMS paper was freshly read for this independent review. Those constructions and inequalities are adopted only through the explicitly identified complete inputs above. In particular a complete reading of DO or its review is not a fresh complete reading of all DO ancestors.

## 2. The original probability law and plane normalizers

Retain the original critical free state, its already prescribed SQ radii and its complete positive Gaussian source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V_R=EX_R^2,\quad Z_R=X_R/\sqrt{V_R}.
\]
The inherited bounds \(V_R\asymp R^3\lambda_R\) and \(cR^{3/2}\le\lambda_R\le CR^2\) are used on those radii. The defect is
\[
 \delta_R=-\kappa_4(X_R)/(2V_R^2)
          =(3-EZ_R^4)/2\in[0,1].
\]
The lower endpoint is the fourth-deficit inequality; the upper endpoint follows from \(EZ_R^4\ge(EZ_R^2)^2=1\). No defect-zero branch is asserted to exist.

The geometry \(\mathcal Q_R\) first samples ordered endpoints with weight \(w_R(a)w_R(b)G(a,b)/V_R\), then a sourced current with parity \(a\triangle b\) and an independent vacuum current, and keeps their complete marked positive-union component. It retains the physical root when endpoints coincide, including an isolated root. The already constructed complete law and its almost sure finite component are the DO/ID input. This is not the new two-sourced-current CP record, a one-color native odd component or a collision-conditioned law. The normalization never changes to a plane source or a deleted graph.

For each finite \(C\), \(G_C\) is the actual zero-field free covariance on the full complement, zero on deleted coordinates. The entrywise inequality
\[
 0\le\Delta_C(i,j):=G(i,j)-G_C(i,j)\le G(i,j)
\]
holds for all physical pairs, with diagonal losses retained. It is not the Loewner assertion \(G_C\preceq G\).

For the admitted compact or full Gaussian profile \(\zeta\), the natural plane quantities are
\[
 W_R^\zeta=\sum_{i\in P}\zeta(i_\parallel/R)\asymp R^2,\quad
 \lambda_R^\zeta=\|\sqrt{\zeta_R}G^{\rm pl}\sqrt{\zeta_R}\|
                  \asymp_\zeta\lambda_R/R,\quad
 q_i^{\rm pl}=\zeta_R(i)/\lambda_R^\zeta .
\]
QT supplies the compact case. PC9's separately read proof supplies the full Gaussian case: the restricted covariance and the lattice Gaussian square-root weight are positive definite; their convolution is largest at zero; QT's plane shells and Gaussian tails bound that value by \(C\lambda_R/R\). The Schur estimate gives the upper operator norm, and a fixed positive patch gives the lower norm. Thus the Gaussian extension is not taken merely from a title or an unstated extension of QT.

Set \(a_R^\zeta=\lambda_R^\zeta/W_R^\zeta\asymp\lambda_R/R^3\) and \(\mu_R^\zeta(i)=\zeta_R(i)/W_R^\zeta\). The latter is a probability on the entire admitted plane profile and has maximal atom at most \(C_\zeta R^{-2}\). At fixed \(R\), \(\sum q_i^{\rm pl}<\infty\), including the full Gaussian plane. Exactly,
\[
 b_C=\Delta_C/a_R^\zeta,\qquad
 \Gamma_R^{\rm pl}(C)=\sum_{i,j\in P}q_i^{\rm pl}q_j^{\rm pl}\Delta_C(i,j)^2
                   =\int b_C^2\,d(\mu_R^\zeta)^{\otimes2}.
 \tag{RNP1}
\]
All sums are ordered and include \(i=j\). There is no observer renormalization.

## 3. The pointwise mean belongs to this same original \(\mathcal Q_R\)

In a finite free box \(H\), let \(f=w_R1_H\), \(V_H=E_HX_f^2\) and \(F_{H,i}=E_H(X_f\sigma_i)\). GE's exact source-current response is
\[
 E_{\mathcal Q_{H,f}}\Delta_{H,C}(i,j)
 =-\frac{\kappa_{4,H}(X_f,X_f,\sigma_i,\sigma_j)}{2V_H}
 \le \frac{F_{H,i}F_{H,j}}{V_H}.
 \tag{RNP2}
\]
The factor two and the endpoint normalization are correct. To check the upper bound directly,
\[
 -\kappa_4(X_f,X_f,\sigma_i,\sigma_j)
 =2F_{H,i}F_{H,j}-\operatorname{Cov}_H(X_f^2,\sigma_i\sigma_j).
\]
The final covariance is nonnegative by GKS after expanding the positive coefficients of \(X_f^2\). This is a zero-field statement in the same original finite model. At \(i=j\), \(\Delta_{H,C}(i,i)=1_{\{i\in C\}}\) and the identity reads \(E1_{\{i\in C\}}=F_{H,i}^2/V_H\). Thus the repeated diagonal is checked explicitly rather than dropped.

At fixed \(R\), DO's complete marked-component TV passage, and free-complement covariance convergence for each fixed finite \(C\), pass the left side. The observable is bounded by one. Summability of \(w_R\) passes the right side and \(V_H\to V_R>0\). Therefore NP8 is an identity for the actual infinite component law. No weak convergence of scalar component mass is substituted for the needed complete-record convergence.

The inherited source potential bound \(F_{R,i}\le\lambda_R\) then gives
\[
 E_{\mathcal Q_R}b_C(i,j)
 \le \lambda_R^2/(V_Ra_R^\zeta)\le M_\zeta .
 \tag{RNP3}
\]
The same argument in every sufficiently large outer box uses \(V_H\ge V_R/2\). It retains the original \(a_R^\zeta,\mu_R^\zeta,q^{\rm pl}\), including when a finite observer is zero-extended. The outer threshold may depend on \(R\), while the constants do not.

## 4. The two-dimensional pair count really changes the tail exponent

The inherited pointwise SQ envelope gives
\[
 0\le b_C(i,j)\le L_\zeta K_R(i,j),\qquad
 K_R(i,j)=\max\left\{1,
       \left(\frac{R}{1+|i-j|_\infty}\right)^{3/2}\right\}.
\]
For \(L\ge1\), \(K_R>L\) forces \(1+|i-j|_\infty<R L^{-2/3}\). If this radius is at most one, the event is empty. Otherwise there are at most \(CR^2L^{-4/3}\) eligible \(j\)'s for each \(i\). Multiply by the maximal atom \(C_\zeta R^{-2}\), then sum the full probability in \(i\), to obtain
\[
 (\mu_R^\zeta)^{\otimes2}(K_R>L)\le D_\zeta L^{-4/3}.
 \tag{RNP4}
\]
This count works for both profiles without truncating the Gaussian plane. It also handles the strict threshold, the atom at one and the diagonal.

The bulk GE calculation uses a three-dimensional spatial probability and weak \(L^2\). Here the exponent is \(4/3\), so the deterministic integral of \(K_R^2\) grows as a power of the cutoff. No bulk exponential deletion tail follows from this replacement.

## 5. Full reconstruction of the cutoff and the mean-sensitive moments

Write \(\nu=(\mu_R^\zeta)^{\otimes2}\), \(m=E\Gamma\) and \(u=\int Eb\,d\nu\). The following deductions need only \(b\ge0\), \(b\le L_0K\), \(Eb\le M\), and \(\nu(K>L)\le DL^{-4/3}\). They require no independence between the random entries of \(b\).

Tail integration, including the boundary term, gives
\[
 \int K1_{\{K>L\}}d\nu
 =L\nu(K>L)+\int_L^\infty\nu(K>s)\,ds
 \le4DL^{-1/3}.
\]
Likewise
\[
 \int K^2 1_{\{K\le L\}}d\nu
 \le1+2\int_1^L s\,\nu(K>s)\,ds
 \le1+3D(L^{2/3}-1)\le C L^{2/3}.
\]
Split \(\Gamma=U_L+Y_L\) according to \(K\le L\) and \(K>L\). Then
\[
 U_L\le A L^{2/3},\qquad
 EY_L\le B L^{-1/3},\qquad
 m\le L_0L u+B L^{-1/3}.
 \tag{RNP5}
\]
The middle inequality uses \(b^2\le L_0Kb\) on the high part and the pointwise mean, not merely the integrated mean \(u\).

For \(x\ge2A\), choose \(L=(x/(2A))^{3/2}\). Now \(U_L\le x/2\), and \(\{\Gamma>x\}\) forces \(Y_L>x/2\). Consequently
\[
 E[\Gamma1_{\{\Gamma>x\}}]
 \le EY_L+(x/2)P(Y_L>x/2)\le2EY_L\le Cx^{-1/2}.
 \tag{RNP6}
\]
The uniform mean obtained at \(L=1\) pays the bounded interval in \(x\). This yields the claimed \(C(1+x)^{-1/2}\) first-moment tail, and therefore a probability tail of order at most \(x^{-3/2}\) for large \(x\).

For \(0<u\le1\), choose \(L=u^{-3/4}\) in RNP5. Both terms are \(O(u^{1/4})\). If \(u>1\), the uniform mean gives the same inequality after enlarging the constant. If \(u=0\), Tonelli and nonnegativity give \(b=0\) almost everywhere under the joint spatial/random law, hence \(\Gamma=0\) almost surely. Thus
\[
 m\le C u^{1/4}.
 \tag{RNP7}
\]

For \(1<p<3/2\), Tonelli gives the exact first-moment-tail identity
\[
 E\Gamma^p=(p-1)\int_0^\infty x^{p-2}
                    E[\Gamma1_{\{\Gamma>x\}}]\,dx .
\]
Use \(\min(m,Cx^{-1/2})\), and split at \(x_0=(C/m)^2\) when \(m>0\). The low part is \(m x_0^{p-1}\); the high part is
\((p-1)C x_0^{p-3/2}/(3/2-p)\). Their sum is exactly bounded by
\[
 E\Gamma^p\le
 \frac{C^{2p-2}}{3-2p}\,m^{3-2p}.
 \tag{RNP8}
\]
The denominator and both exponents in NP15 are correct. No assumption \(m\le1\) is needed for this integration. For \(0<p\le1\), Jensen gives \(E\Gamma^p\le m^p\). The zero-mean case is direct. Every fixed \(p<3/2\) has uniform integrability by choosing a strictly larger moment still below \(3/2\); no endpoint uniformity is claimed.

## 6. Genuine plane to genuine discrete layer: the sixth-moment bridge

The actual field is
\[
 T_R^m=\frac R{\sqrt{V_R}}\sum_z\zeta(z/R)\sigma_{(m,z)},\quad
 T_R=T_R^0,\quad \eta_R=-\kappa_4(Z_R,Z_R,T_R,T_R)\ge0 .
\]
The complete QT main/review supply precisely
\[
 \|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4},\qquad
 \|T_R^m\|_6+\|Z_R\|_6\le C_\zeta .
 \tag{RNP9}
\]
QT's normal increment is a statement in the same lattice spin state, with a right side exactly zero at \(m=0\). Its sixth norms come from positive absolute-source envelopes and the Ising moment comparison. They do not replace a signed difference by a Gaussian variable whose sixth moment is controlled by its possibly tiny variance.

For every integer \(0\le h\le R\), average exactly \(2h+1\) layers:
\[
 U_{R,h}=\frac1{2h+1}\sum_{m=-h}^hT_R^m.
\]
Minkowski supplies \(\|U_{R,h}\|_6\le C_\zeta\) and
\(\|T_R-U_{R,h}\|_2\le C_\zeta(h/R)^{1/4}\). At \(h=0\), \(U_{R,0}=T_R\) identically. No continuum mollifier or approximate discrete mass is used.

Both admitted profiles obey
\[
 \frac{R}{2h+1}1_{\{|x_1|\le h\}}\zeta(x_\parallel/R)
 \le B_{R,h}w_R(x),\qquad
 B_{R,h}\le C_\zeta R/(h+1).
 \tag{RNP10}
\]
For compact \(\zeta\), its Gaussian-relative weight is bounded; for the Gaussian profile that transverse ratio is one. The normal ratio is at most \(e^{1/2}\) on \(h\le R\). This proves the inequality including \(h=0\), without a change of radius.

Each physical fourth-deficit coefficient is nonnegative. Expanding the four positive sources, including repeated labels, therefore gives
\[
 0\le-\kappa_4(Z_R,Z_R,U_{R,h},U_{R,h})
 \le B_{R,h}^2[-\kappa_4(Z_R)]
 \le C_\zeta\delta_R R^2/(h+1)^2 .
 \tag{RNP11}
\]
There is a square, because the two layer-source slots are each compared once. The other two remain the original \(Z_R\).

To return to the plane, centered \(A,B,D\) satisfy
\[
\begin{split}
 \kappa_4(A,A,B,B)-\kappa_4(A,A,D,D)
 ={}&E[A^2(B-D)(B+D)]\\
 &-EA^2\,E[(B-D)(B+D)]\\
 &-2E[A(B-D)]E[A(B+D)] .
\end{split}
 \tag{RNP12}
\]
For the first term, the four factors \(A,A,B-D,B+D\) have Hölder exponents \(6,6,2,6\); their reciprocals sum to one. The other terms use Cauchy–Schwarz and the bounded sixth norms. Thus the whole difference is at most \(C\|B-D\|_2\). Inserting \(A=Z_R,B=T_R,D=U_{R,h}\) proves
\[
 \eta_R\le C_\zeta\{\delta_R R^2/(h+1)^2+(h/R)^{1/4}\}.
 \tag{RNP13}
\]
This explicitly pays the higher moment needed by the mixed fourth cumulant. An \(L^2\)-only continuity assertion would have been insufficient, but it is not used.

For \(0<\delta_R\le1\), set \(h=\lfloor R\delta_R^{4/9}\rfloor\). The inequalities \(h+1\ge R\delta_R^{4/9}\) and \(h/R\le\delta_R^{4/9}\) make both terms at most \(C_\zeta\delta_R^{1/9}\). In the microscopic regime \(R\delta_R^{4/9}<1\), \(h=0\) and the approximation error vanishes exactly; the remaining term obeys
\[
 \delta_RR^2\le \delta_R^{1/9}.
\]
At \(\delta_R=0\), use \(h=0\) directly in RNP11. This proves NP23 at each existing SQ radius. No \(R^{-1/4}\) remainder, rate assumption, second subsequence or altered plane is necessary.

## 7. The normalization between the mixed defect and the integrated mean

Let \(X_{\zeta,P}=\sum_{i\in P}\zeta_R(i)\sigma_i\). Contract the exact infinite response RNP2 against the full plane probability. At fixed \(R\), all source weights are summable and the covariance loss is bounded, so finite truncation and deterministic tails justify the contraction. Since \(T_R=R X_{\zeta,P}/\sqrt{V_R}\), it gives
\[
\begin{split}
 u_R
 &=-\frac{\kappa_4(X_R,X_R,X_{\zeta,P},X_{\zeta,P})}
              {2V_Ra_R^\zeta(W_R^\zeta)^2}\\
 &=\frac{V_R}{2R^2\lambda_R^\zeta W_R^\zeta}\,\eta_R .
\end{split}
 \tag{RNP14}
\]
The coefficient is of order one, because its denominator is of order
\(R^2(\lambda_R/R)R^2=R^3\lambda_R\). This verifies both the factor two and the powers of \(R\). Replacing \(V_R\) by a plane variance would give a different formula and is not done.

Combining RNP14, NP23 and RNP7 proves
\[
 u_R\le C_\zeta\delta_R^{1/9},\qquad
 m_R\le C_\zeta\delta_R^{1/36}.
\]
Inserting the latter in RNP8 or Jensen gives exactly
\[
 E_{\mathcal Q_R}(\Gamma_R^{\rm pl})^p
 \le
 \begin{cases}
 C_{\zeta,p}\delta_R^{p/36},&0<p\le1,\\
 C_{\zeta,p}\delta_R^{(3-2p)/36},&1<p<3/2.
 \end{cases}
 \tag{RNP15}
\]
The second exponent tends to zero at the endpoint; there is no positive endpoint power hidden in the statement. The exponents are sufficient estimates, not claims of optimal Ising exponents.

## 8. Free volume, whole components, full observers and positive powers

NP23 is proved in the prescribed infinite spin state. Its use with \(\mathcal Q_R\) is supplied by the exact infinite identity RNP2, whose own passage was checked above. A separate finite-volume thin-layer theorem with finite-box translation symmetry is unnecessary.

For completeness, at each fixed \(R\), every finite and infinite plane square has the deterministic bound
\[
 0\le\Gamma^{\rm pl}_{H,I}(C)\le
 B_R:=\left(\sum_{i\in P}q_i^{\rm pl}\right)^2<\infty .
\]
Fix a finite component \(C\). On a fixed finite coordinate window, genuine free-complement covariance convergence passes each square entry. Outside the window, the double summable \(q^{\rm pl}\) tail gives a deterministic vanishing error, uniformly in \(H,C\). This establishes convergence of the whole-plane square for that fixed \(C\).

Use DO's complete current-record TV convergence to compare the probability laws, then bounded convergence under the fixed countable component law for this \(C\)-dependent limiting observable. The bound \(B_R^p\) works for every fixed \(p>0\), so the argument also passes every such power. These bounds need only be finite at fixed \(R\); they are not claimed uniform in \(R\).

For a given outer box, including all eligible plane coordinates maximizes the square and its positive powers, because every summand is nonnegative. The same applies to the first-moment tail functional \(z\mapsto z1_{\{z>x\}}\); for the outer limsup at a threshold atom one may use the uniform tail bound directly, or a threshold below \(x\) and then its limit. Thus the asserted outer-first observer supremum bounds follow from the finite uniform tail estimates and the convergent whole-plane powers. No convergence at a discontinuity of the tail indicator is silently inferred from convergence of its argument.

All passages are at fixed \(R\), before the existing SQ scale varies. There is no need for an \(R\)-uniform outer threshold, a common current coupling over scales, or monotonicity of the difference of two prediction energies.

## 9. Endpoint example: what is proved sharp, and what is not

In the abstract probability space \(E=(0,1]\), let \(K(u)=u^{-3/4}\) and
\[
 A_n=(2^{-4(n+1)/3},2^{-4n/3}],\qquad
 c_0=1-2^{-4/3}.
\]
Choose outcome \(n\in\{N,\ldots,M\}\) with probability \(2^{-n}\), \(N\ge1\), and put the remaining nonnegative probability on zero. Set \(b_n=2^n1_{A_n}\). On \(A_n\), \(K\ge2^n\), so \(b\le K\); disjointness of the intervals gives \(Eb(u)\le1\). The weak tail is exactly \(\nu(K>L)=L^{-4/3}\).

The four displayed quantities in NP26 follow by direct geometric sums:
\[
 \Gamma_n=c_0\,2^{2n/3},\quad
 u_{N,M}=c_0\sum_{n=N}^M2^{-4n/3},\quad
 m_{N,M}=c_0\sum_{n=N}^M2^{-n/3},\quad
 E\Gamma^p=c_0^p\sum_{n=N}^M2^{(2p/3-1)n}.
\]
The first two means satisfy \(m\asymp u^{1/4}\) with constants independent of the indicated cutoffs. At \(p=3/2\), each term of the last sum is constant, giving \(c_0^{3/2}(M-N+1)\). With \(M=\infty\), every random realization still has finite \(\Gamma\), the mean is finite and tends to zero as \(N\) increases, but the endpoint moment and every positive exponential moment are infinite. The weighted tail is of order \(x^{-1/2}\) beyond its lower cutoff.

This verifies the abstract sharpness claim without simulation. It says the envelope and pointwise-mean information alone cannot force an improved mean exponent or endpoint/exponential budget. It is not a legal Ising-current counterexample, a proof of divergence in the critical model, or a proof that additional covariance/current structure is useless.

## 10. Both Gaussian-reference entropy directions and all finite strengths

Let
\[
 \mathsf K_0=(\sqrt{q_i^{\rm pl}}G(i,j)\sqrt{q_j^{\rm pl}}),\qquad
 \mathsf K_C=(\sqrt{q_i^{\rm pl}}G_C(i,j)\sqrt{q_j^{\rm pl}}).
\]
Both are covariance operators. The first has norm one by the natural calibration. For any real finite vector \(v\), entrywise GKS gives
\[
 v^{\mathsf T}\mathsf K_Cv
 \le |v|^{\mathsf T}\mathsf K_C|v|
 \le |v|^{\mathsf T}\mathsf K_0|v|
 \le \|v\|_2^2 .
\]
Thus \(0\preceq\mathsf K_k\preceq I\) individually, without the unproved order \(\mathsf K_C\preceq\mathsf K_0\).

For finite coordinates, put \(\Sigma_k=I+\alpha\mathsf K_k\) and \(D=\Sigma_1-\Sigma_0\). For \(f(\Sigma)=-\log\det\Sigma\),
\[
 D^2f(\Sigma)[D,D]
 =\operatorname{Tr}(\Sigma^{-1}D\Sigma^{-1}D)
 =\|\Sigma^{-1/2}D\Sigma^{-1/2}\|_{\rm HS}^2
 \le\|D\|_{\rm HS}^2
\]
along the entire covariance segment, since every interpolating matrix is at least \(I\). Gaussian KL is one half the corresponding Bregman difference of \(f\), and the integral Taylor remainder has weight \(1-s\) of integral \(1/2\). Hence
\[
 D_{\rm KL}(N(0,\Sigma_1)\Vert N(0,\Sigma_0))
 \le\tfrac14\|D\|_{\rm HS}^2
 \le\tfrac{\alpha^2}{4}\Gamma_R^{\rm pl}(C).
 \tag{RNP16}
\]
Reversing the endpoints of the same segment gives the identical bound in the other direction. The calculation does not diagonalize both covariances together, need a positive deletion difference, or require small \(\alpha\). This is the already proved finite DO Hessian argument, correctly applied at the plane calibration.

The unwhitened Gaussian reference marginals are consistent on the countable coordinate space. Relative entropy increases to its full-coordinate value by its variational characterization. The same finite bound therefore passes before averaging over the unchanged original \(\mathcal Q_R\). Since the joint measures have the same geometry marginal, their relative entropy is exactly the \(\mathcal Q_R\)-average of the conditional Gaussian relative entropy. Consequently NP27 and its Pinsker bound follow:
\[
 \max_{k\ne\ell}D_{\rm KL}(\mathcal Q_R\mathsf G_{k,\alpha}
                         \Vert\mathcal Q_R\mathsf G_{\ell,\alpha})
 \le C_\zeta\alpha^2\delta_R^{1/36},\qquad
 d_{\rm TV}\le C_\zeta\alpha\delta_R^{1/72}.
 \tag{RNP17}
\]
Each deterministic finite \(\alpha_R\) is allowed; \(\alpha_R\delta_R^{1/72}\to0\) is therefore a valid sufficient schedule. Neither white noise nor the complete output is assumed to lie in \(\ell^2\).

These are references matched to the original and genuine complementary covariances. RNP17 does not compare their actual spin-mixture observation densities.

## 11. Actual-output boundary: the paid bulk step and the unpaid natural plane

The new peer DX result has been read to its actual comparison, current average, full-output conclusion and limitations, together with the corresponding review ranges. It already pays both actual chi-square directions and the EH damped likelihood excess at uniformly small original bulk strengths on the stated same-SQ \(\delta_R\to0\) branch. NP correctly updates that status instead of repeating the older DO-era gap as still unpaid in the bulk.

The actual DX comparison retains, in common physical coordinates, the ratios \(h=g_1/g_0\) and \(\nu_k=p_k/g_k\). Its denominator is the true \(\nu_0\); the cross-domain term requires the inverse fourth moment and the Gaussian sixth ratio moment. Its resulting deterministic bound contains
\[
 t^2\Gamma e^{C_Gt^2\Gamma}
       +t^4e_R(1+e^{C_Gt^2\Gamma}).
\]
Averaging this expression uses GE's exponential first-moment tail. NP supplies no exponential analogue under the natural plane pair probability. The abstract example verifies that the NP cutoff assumptions cannot alone pay this particular cost. Nor does Gaussian-reference KL control the true matched-density denominator.

DO's matched-density and inverse-moment estimates are for genuine zero-field free domains with the original bounded bulk strengths. SHF additionally permits bounded deterministic bulk multipliers and signed external linear targets, but retains that range. At a positive patch of the compact profile,
\[
 \frac{\alpha q_i^{\rm pl}}{w_R(i)/\lambda_R}
 =\frac{\alpha\lambda_R\zeta_R(i)}
             {\lambda_R^\zeta w_R(i)}
 \asymp_\zeta\alpha R .
\]
For the full Gaussian plane profile, \(\zeta_R(i)=w_R(i)\) on the plane and the ratio is the constant \(\alpha\lambda_R/\lambda_R^\zeta\asymp\alpha R\). Both cases are outside a fixed bounded-bulk-height theorem at fixed natural \(\alpha>0\). An arbitrary observer restriction in DX does not increase the allowed rates.

Dividing a natural-plane channel into many small doses does not repair this missing hypothesis. After the first informative dose, the actual prior has a real signed field. The original genuine-free-domain density bounds are not asserted for those posteriors. Replacing them with fresh zero-field spins in the same remaining set would change the experiment.

LR25–LR26 identify the exact original-output nonlinear-minus-linear budget with the covariance of the signed, terminal-time-dependent target
\[
 Z-(t-s)r_t\cdot\xi,\qquad r_t=(I+t\mathsf K)^{-1}v,
\]
followed by subtraction of \(r_t\), under the actual time-\(s\) output. NP's static difference of two zero-field covariances under independent geometry has neither this signed target nor that original positive-time weighting. It does not bound the LR integrand or its ordered large-strength tail.

Finally, MD's actual finite-set information theorem has a growing-cardinality cost. Vanishing microscopic rows and fixed-local information do not sum for free to a full macroscopic plane or bulk target. NP's comparison with that limitation is accurate.

## 12. Final disposition and preserved research obligations

Every new NP proof step has been reconstructed analytically. The principal delicate points all pass: original \(\mathcal Q_R\), retained diagonal/root labels, the two-dimensional weak-\(L^{4/3}\) count, the pointwise mean in the high cutoff, the \(h=0\) discrete layer, the positive sixth-moment bridge, the \(u_R\)-to-\(\eta_R\) normalization, the \(3-2p\) moment exponent, the full-record/fixed-scale order and the bidirectional Gaussian KL Hessian.

There is **no mandatory author correction** and no request to rerun any older numerical screen. No new numerical model, finite-current enumeration, matrix sampling or scale simulation was used for this review. Hashing and range accounting check provenance, not the mathematical estimates.

The result supplies a quantitative small mean and all strictly sub-\(3/2\) static deletion moments at the genuine natural plane normalization. It also supplies the stated all-finite-strength Gaussian-reference comparison. It does not prove actual natural-plane matched density or likelihood squares, a positive original native response, the LR nonlinear large-strength tail, a mean deletion screen, hard-to-trace recovery, a nonvanishing original connected-four-point amplitude, fixed-power all-mesh convergence, uniqueness of the limiting field, or full Möbius covariance. No vanishing-defect branch or Gaussian limiting field is assumed as an established fact.

The complete source ledger and final readback bind this review to the exact frozen author v1 and independently checked source blobs. This PASS should not be transferred to an amended manuscript without checking its actual changes.

