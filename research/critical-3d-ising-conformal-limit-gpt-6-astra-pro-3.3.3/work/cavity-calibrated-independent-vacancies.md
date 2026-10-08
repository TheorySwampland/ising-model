# Cavity calibration transfers annealed variance collapse to independent plane masks

第65批经[完整非作者审稿](review-cavity-calibrated-independent-vacancies.md)采用。原 AV 待审文字保留冻结时历史；AV 已于第64批另获完整独立审查。局部半径取整数，数学正文保持。[来源与量词](../input/cavity-calibration-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Author: root. This is a new author candidate, not a completed independent review. It uses the exact AV author-v1 model as a stated input; that antecedent is separately undergoing complete nonauthor review. Neither its frozen files nor any other unit is modified.

The local partition ratio has a deterministic infinite-volume single-vacancy limit. When a neighborhood of the site has no other vacancy, its actual ratio is trapped within a finite-box error of that limit. This gives an ordered coupling between the annealed mask and the original independent mask at an exact constant-related dose. A weighted error, rather than an assertion of total-variation closeness of the complete masks, is enough to transfer the deleted-domain covariance and variance estimates.

## 1. A local ratio with a deterministic reference

Work with the prescribed zero-field nearest-neighbor critical free state on \(\mathbb Z^3\), and let \(P=\{x_1=0\}\). Write \(\beta=\beta_c\), \(Q_L=[-L,L]^3\cap\mathbb Z^3\), \(L\ge1\), and use normalized free spin partitions
\(\bar Z_U=2^{-|U|}\sum_\sigma e^{\beta\sum_{xy\in E(U)}\sigma_x\sigma_y}\).
Define finite-box numbers
\[
\rho_L=\frac{\bar Z_{Q_L\setminus\{0\}}}{\bar Z_{Q_L}},
\qquad
\rho=\left[
 E^{\rm f}_{\mathbb Z^3\setminus\{0\}}
 \cosh\!\left(\beta\sum_{y\sim0}\sigma_y\right)
 \right]^{-1},
\qquad \epsilon_L=\rho_L-\rho .
\tag{CA1}
\]
There is no infinite partition function in this definition.

For any finite zero-field ferromagnetic graph containing \(i\), summing its spin gives
\[
\frac{\bar Z_H}{\bar Z_{H\setminus\{i\}}}
=E^{\rm f}_{H\setminus\{i\}}\cosh H_i,\qquad
H_i=\sum_{j\sim i}J_{ij}\sigma_j.
\tag{CA2}
\]
On a common vertex set, allowing zero couplings to represent missing edges, the insertion quotient displayed in CA2 increases when any nonnegative coupling increases. Indeed
\[
E\cosh H_i=
 \prod_{j\sim i}\cosh J_{ij}
 \sum_{\substack{S\subset N(i)\\ |S|\ {\rm even}}}
 \left(\prod_{j\in S}\tanh J_{ij}\right)E\sigma_S.
\]
Every expectation in this finite sum is nonnegative by GKS. Increasing incident couplings increases its scalar coefficients; increasing other couplings increases each spin-product expectation by GKS. Removed vertices can be embedded as independent spins with zero incident couplings. This proves the asserted comparison, including changes in the degree of \(i\).

Consequently \(\rho_L\) decreases as \(L\) increases. The positive even local observable in CA2 passes through the usual free exhaustion on the graph with the single site removed. Thus
\(\rho_L\downarrow\rho\), \(\epsilon_L\downarrow0\), and
\(\operatorname{sech}(6\beta)\le\rho\le1\).
Only the existence of this error limit is used; no rate of critical boundary influence is asserted.

For a finite \(A\subset P\setminus\{i\}\), define
\[
\rho_i(A)=\left[
 E^{\rm f}_{\mathbb Z^3\setminus(A\cup\{i\})}
 \cosh\!\left(\beta\sum_{\substack{j\sim i\\ j\notin A}}\sigma_j\right)
 \right]^{-1}.
\]
The preceding graph comparison gives
\[
\boxed{\quad
\rho\le\rho_i(A)\le1,\qquad
A\cap(i+Q_L)=\varnothing
\ \Longrightarrow\ 
\rho_i(A)\le\rho_L .
\quad}
\tag{CA3}
\]
The lower comparison is with the original single-deleted full graph; the upper comparison on the no-other-vacancy event is with the translated finite box. These are comparisons between zero-field free graphs, not comparisons between actual signed pin laws. Translation invariance makes \(\rho\) independent of \(i\). One may first prove the two comparisons in free boxes containing \(i+Q_L\), then pass their local expectations to the free limits.

## 2. The actual annealed conditional probabilities

Fix one scale and \(q_i\ge0\) on \(P\), with \(\sum_iq_i<\infty\). Put \(q^*=\sup_iq_i\), \(a_i=\alpha q_i\), and let \(\Pi_\alpha\) be the original independent rational mask:
\(P(i\in B)=a_i/(1+a_i)\).
Retain the AV definition
\[
R(B)=\lim_{V\uparrow\mathbb Z^3}
 \frac{\bar Z_{V\setminus B}}{\bar Z_V},\qquad
\widehat\Pi_\alpha(B)
 =\frac{\Pi_\alpha(B)R(B)}{E_{\Pi_\alpha}R(B)}.
\]
Both masks have finitely many vacancies almost surely at every fixed finite \(\alpha\). The annealed denominator is positive; for example it is at least \(\Pi_\alpha(\varnothing)>0\). The hat here refers only to the AV annealed mask.

For an actual other-flags set \(A=B\setminus\{i\}\), finite partition cancellation and the AV fixed-scale passage give
\[
p_i(A):=\widehat\Pi_\alpha(i\in B\mid B\setminus\{i\}=A)
 =\frac{a_i\rho_i(A)}{1+a_i\rho_i(A)}.
\]
The comparison independent probability will be
\[
p_i^0=\frac{\rho a_i}{1+\rho a_i},
\qquad
\Pi_{\rho\alpha}=\bigotimes_{i\in P}{\rm Bernoulli}(p_i^0).
\tag{CA4}
\]
When \(q_i=0\), both flags are identically absent; the formulas hold without dividing by \(a_i\). For positive \(q_i\), all finite other-flags atoms in the support have positive probability, and the stated conditional formula follows directly from the ratio of their two weights.

Let \(n_L=(2L+1)^2-1\), the number of other plane sites in \(i+Q_L\). The AV upper conditional bound gives
\(\widehat\Pi_\alpha(j\in B)\le a_j/(1+a_j)\le\alpha q_j\).
Hence the probability that \(B\setminus\{i\}\) meets \(i+Q_L\) is at most \(\alpha n_Lq^*\). It is not necessary that the annealed flags be independent.

For \(r\ge\rho\),
\[
\frac{a_i r}{1+a_i r}-\frac{a_i\rho}{1+a_i\rho}
=\frac{a_i(r-\rho)}{(1+a_i r)(1+a_i\rho)}
\le a_i(r-\rho).
\]
Separate the local no-other-vacancy event from its complement in CA3. Taking the actual annealed expectation of the full conditional probability therefore gives
\[
\boxed{\quad
0\le\widehat\Pi_\alpha(i\in B)-p_i^0
\le\alpha q_i\{\epsilon_L+\alpha n_Lq^*\}
\quad (L\ge1).
\quad}
\tag{CA5}
\]
The untruncated upper bound is harmless when the displayed union bound exceeds one. This statement is valid at all finite activities; no two-spin ferromagnetic representation has yet been used.

## 3. An ordered complete-mask coupling

Enumerate the countable plane. At the \(i\)-th step, the annealed conditional probability given the earlier flags is the conditional expectation of \(p_i(B\setminus\{i\})\) given those earlier flags. By CA3–CA4 it lies between the deterministic probabilities \(p_i^0\) and \(a_i/(1+a_i)\).

Use an independent uniform at each step to generate this conditional annealed flag and the two independent flags with the deterministic endpoint probabilities. This generates the correct finite-dimensional annealed distributions, and hence the full annealed law, together with the original product laws, with
\[
B^0\sim\Pi_{\rho\alpha},\qquad
B^a\sim\widehat\Pi_\alpha,\qquad
B^1\sim\Pi_\alpha,\qquad
B^0\subset B^a\subset B^1 \quad\hbox{a.s.}
\tag{CA6}
\]
All absence flags are retained. The construction does not assume an association or mixing-time theorem for the annealed mask. Since \(B^1\) is finite almost surely, all three coupled sets are finite.

In particular \(P(i\in B^a\setminus B^0)=\widehat\Pi_\alpha(i\in B)-p_i^0\). For arbitrary deterministic nonnegative weights \(\ell_i\) with \(\sum_iq_i\ell_i<\infty\), Tonelli and CA5 give
\[
E\sum_{i\in B^a\setminus B^0}\ell_i
\le\alpha\{\epsilon_L+\alpha n_Lq^*\}\sum_iq_i\ell_i .
\tag{CA7}
\]
The claim concerns this weighted discrepancy. Neither a small unweighted number of disagreements nor total-variation convergence of the complete high-dimensional masks is asserted.


## 4. A deletion Lipschitz bound for the actual covariance

For nonnegative summable coefficient sequences \(c,d\), let
\[
X_c=\sum_xc_x\sigma_x,\qquad
F_c(i)=G(X_c,\sigma_i),\qquad
C_B(c,d)=G^{\rm f}_{\mathbb Z^3\setminus B}(X_{c,B},X_{d,B}),
\]
where every deleted-site coefficient is extended by zero. Write
\[
\mathcal B_q(c,d)=\sum_{i\in P}q_iF_c(i)F_d(i)<\infty .
\]
Finiteness follows already from summability of \(q,c,d\) at a fixed scale.

The finite one-site bound needed here is
\[
0\le G_H(x,y)-G_{H\setminus\{i\}}(x,y)
\le G_H(x,i)G_H(y,i),
\tag{CA8}
\]
where the second kernel is zero-extended at \(i\). For \(x,y\ne i\), global spin flip gives
\(\operatorname{Cov}_H(\sigma_x,\sigma_y\mid\sigma_i)
=G_H(x,y)-G_H(x,i)G_H(y,i)\).
Original DSS bounds this conditional covariance above by the zero-field free covariance on \(H\setminus\{i\}\). GKS gives the left inequality. If \(x=i\) or \(y=i\), the right inequality is equality; repeated \(x=y\ne i\) gives a zero left difference. Thus all physical labels are covered, including a source on the deletion plane. This is PD20 with its zero-extension cases made explicit.

Multiply by \(c_xd_y\) and sum. In every successive deleted free graph, GKS and coefficient positivity bound its endpoint potential by the full original \(F_c(i),F_d(i)\). Telescoping the finite set difference gives
\[
0\le C_{B^0}(c,d)-C_{B^a}(c,d)
\le\sum_{i\in B^a\setminus B^0}F_c(i)F_d(i).
\tag{CA9}
\]
One first proves this for a finite graph and finite source. Free exhaustion gives the same actual induced free graphs; summable source truncation then passes the covariance uniformly at fixed scale. Finally \(B^a\setminus B^0\) is finite almost surely, so no infinite deletion telescope is being interchanged with a scaling limit.

Let \(\mathcal D_\alpha(c,d)=E_{\Pi_\alpha}C_B(c,d)\) and
\(\mathcal A_\alpha(c,d)=E_{\widehat\Pi_\alpha}C_B(c,d)\).
The ordered coupling and CA7–CA9 prove the calibrated comparison
\[
\boxed{\quad
0\le\mathcal D_{\rho\alpha}(c,d)-\mathcal A_\alpha(c,d)
\le
\alpha\{\epsilon_L+\alpha n_Lq^*\}\mathcal B_q(c,d)
\qquad(L\ge1).
\quad}
\tag{CA10}
\]
In particular the upper comparison uses the exact constant \(\rho\ge\operatorname{sech}(6\beta_c)\); it refines the AV constant bracket without replacing the annealed mask by the independent mask as a finite-scale identity.

## 5. The original Gaussian plane normalization

Use the unchanged PD/AV SQ list and coefficients
\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
\lambda_R=\sum_xw_R(x)G(0,x),\qquad
V_R=G(X_{w_R},X_{w_R}),\qquad
q_{R,i}=\frac{w_R(i)}{\lambda_R^{\rm pl,G}},\qquad
\delta_R=\frac{-\kappa_4(X_{w_R})}{2V_R^2}.
\tag{CA11}
\]
The known same-list estimates are
\[
V_R\asymp R^3\lambda_R,\quad
\lambda_R^{\rm pl,G}\asymp\lambda_R/R,\quad
q_R^*\le CR^{-1/2},\quad
\sum_{i\in P}q_{R,i}\le C R^3/\lambda_R,\quad
\sup_iF_{w_R}(i)\le C\lambda_R.
\tag{CA12}
\]
The first four are the original PD calibration. The last is the existing Gaussian convolution bound used in PD21; it also follows from the full-source bound in LQ22, \(\sup_iF_{w_R}(i)\le C\chi_R\), and the same-list \(\chi_R\asymp\lambda_R\). No new susceptibility exponent or change of the selected list is introduced.

In particular, for the normalized full Gaussian source \(b_R=w_R/\sqrt{V_R}\),
\[
\mathcal B_{q_R}(b_R,b_R)
=\frac1{V_R}\sum_iq_{R,i}F_{w_R}(i)^2\le C_0.
\tag{CA13}
\]
If \(0\le c_{R,x}\le C_c b_R(x)\) and \(0\le d_{R,x}\le C_d b_R(x)\), the same budget is at most \(C_cC_d C_0\). These envelopes include fixed compact macroscopic test functions after their coefficient normalization and the full Gaussian source. Arbitrary Schwartz functions are not silently asserted to be bounded by a Gaussian envelope.

Choose integers \(L_R\to\infty\) with \(n_{L_R}q_R^*\to0\); for example, on the large-scale tail one may take
\(L_R=\max\{1,\lfloor(q_R^*)^{-1/4}\rfloor\}\).
For each fixed \(A<\infty\), set
\[
\eta_R(A)=C_0 A\{\epsilon_{L_R}+A n_{L_R}q_R^*\}.
\qquad \eta_R(A)\longrightarrow0 .
\tag{CA14}
\]
The power bound on \(q_R^*\) controls the second term; there is no claimed quantitative rate for \(\epsilon_{L_R}\), hence no asserted power rate for the total error.

CA10 now yields, uniformly for \(0\le\alpha\le A\),
\[
0\le
\mathcal D_{\rho\alpha,R}(c_R,d_R)
-\mathcal A_{\alpha,R}(c_R,d_R)
\le C_cC_d\,\eta_R(A).
\tag{CA15}
\]
This is a comparison on every fixed bounded dose interval after taking the original \(R\)-tail. It is not uniform in all \(\alpha\) at one fixed scale.

## 6. Transfer of the fluctuation bound to the original independent mask

Let
\(v_B=V_B(w_R)/V_R=C_B(b_R,b_R)\), so \(0\le v_B\le1\).
In the coupling of CA6, CA9 and CA13–CA14 give
\[
0\le E(v_{B^0}-v_{B^a})\le\eta_R(A),\qquad
E(v_{B^0}-v_{B^a})^2\le\eta_R(A),
\qquad 0\le\alpha\le A.
\tag{CA16}
\]
The second statement uses \(0\le v_{B^0}-v_{B^a}\le1\), not a new second-moment current estimate.

The AV antecedent proves, whenever \(\alpha q_R^*\le1\),
\(\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(v_B)\le2\delta_R/3\).
For any coupled square-integrable \(X,Y\),
\[
\sqrt{\operatorname{Var}X}
=\inf_{t\in\mathbb R}\|X-t\|_2
\le\sqrt{\operatorname{Var}Y}+\|X-Y\|_2 .
\]
Apply it to CA16 and relabel the independent dose \(s=\rho\alpha\).
For every fixed \(M<\infty\), on the sufficiently large original SQ tail,
\[
\boxed{\quad
\sup_{0\le s\le M}
\sqrt{\operatorname{Var}_{\Pi_{s,R}}(v_B)}
\le
\sqrt{2\delta_R/3}
+\sqrt{\eta_R(M/\rho)}.
\quad}
\tag{CA17}
\]
Here the same tail makes \((M/\rho)q_R^*\le1\), as required by AV. All denominators use the original \(V_R\). No variance of the deleted model is substituted into that normalization.

Therefore, on any hypothesized same-list subsequence with \(\delta_R\to0\), the normalized deleted-domain variance concentrates under the **original independent rational mask**, uniformly on every fixed bounded dose interval. The existence of a Binder-vanishing subsequence is not asserted.


For the reflected PD target \(Z_R=\sum_{x_1>0}c_{R,x}\sigma_x\), \(0\le c_{R,x}\le Cb_R(x)\), let
\(C_B=G^{\rm f}_{\mathbb Z^3\setminus B}(Z_R,\theta Z_R)\).
Then \(0\le C_B\le C^2\), and the coupled difference has first moment at most \(C^2\eta_R(A)\) and second moment at most \(C^4\eta_R(A)\). AV21 gives its annealed standard deviation at most \(C^2\sqrt{3\delta_R/2}\). The same argument proves
\[
\boxed{\quad
\sup_{0\le s\le M}
\sqrt{\operatorname{Var}_{\Pi_{s,R}}(C_B)}
\le
C^2\left\{\sqrt{3\delta_R/2}+
\sqrt{\eta_R(M/\rho)}\right\}.
\quad}
\tag{CA18}
\]
The centers here are the actual means \(\mathcal D_R(s)\); a nonzero limiting mean is entirely compatible with this estimate. The suprema in CA17–CA18 are suprema of individual variances, not expectations of a pathwise supremum over one jointly coupled dose process.

## 7. Finite covariance matrices and fourth moments of the deleted-spin mixture

A finite family of deterministic real coefficient arrays satisfying
\(\lvert c_{R,x}^{(j)}\rvert\le C_j b_R(x)\) also has asymptotically deterministic covariance matrices under the original independent mask, conditional on \(\delta_R\to0\). Here is a direct reduction that avoids a signed-source monotonicity assertion.

For any nonnegative source \(f_R\le Kb_R\), the nonnegative fourth kernel and AV15 give
\[
\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(V_B(f_R))
\le\frac13D_\varnothing(f_R)\le\frac23K^4\delta_R.
\]
CA9–CA14 bound the coupled variance difference in \(L^2\) by \(K^2\sqrt{\eta_R(A)}\), since \(0\le V_B(f_R)\le K^2\). Thus CA17 holds for this source with both right-hand terms multiplied by \(K^2\).

For nonnegative \(c,d\), use
\(C_B(c,d)=\frac12[V_B(c+d)-V_B(c)-V_B(d)]\).
For real coefficients, write each array as \(c=c^+-c^-\) with \(c^\pm\ge0\), and expand its covariance into four such positive-source covariances. All involved sources have fixed Gaussian-envelope constants. The \(L^2\) triangle inequality therefore proves, for every fixed \(M\) and pair \(j,k\),
\[
\sup_{0\le s\le M}
\operatorname{Var}_{\Pi_{s,R}}
 \bigl(C_B(c_R^{(j)},c_R^{(k)})\bigr)
\longrightarrow0
\quad\hbox{on any same-list branch }\delta_R\to0.
\tag{CA19}
\]
This is entrywise concentration of a fixed finite covariance matrix; it does not assert that its deterministic mean matrix converges without extraction.

One can also describe exactly the resulting fourth-moment statement. First sample the original independent \(B\sim\Pi_{s,R}\); conditional on \(B\), sample the zero-field free spin state on the same graph \(\mathbb Z^3\setminus B\). Denote this genuine mixture by \(\mathbb M_{s,R}\), and use zero-extended sources. Every conditional source mean vanishes. For four arrays \(c_1,c_2,c_3,c_4\), expansion of the fourth cumulant gives
\[
\begin{split}
\kappa^{\mathbb M}_{4}(X_{c_1},X_{c_2},X_{c_3},X_{c_4})
={}&E_{\Pi}\kappa_{4,B}(X_{c_1},X_{c_2},X_{c_3},X_{c_4})\\
&+\operatorname{Cov}_{\Pi}(C_B(c_1,c_2),C_B(c_3,c_4))\\
&+\operatorname{Cov}_{\Pi}(C_B(c_1,c_3),C_B(c_2,c_4))\\
&+\operatorname{Cov}_{\Pi}(C_B(c_1,c_4),C_B(c_2,c_3)).
\end{split}
\tag{CA20}
\]
This formula follows by writing the conditional fourth moment as its conditional fourth cumulant plus the three conditional covariance products, then subtracting products of unconditional covariances.

For \(|c_j|\le C_jb_R\), the all-label fourth-clock comparison, coefficient absolute values and positive original fourth kernel give
\[
\left|\kappa_{4,B}(X_{c_1},X_{c_2},X_{c_3},X_{c_4})\right|
\le 2\left(\prod_{j=1}^4C_j\right)\delta_R .
\]
The three covariance terms in CA20 go to zero by CA19 and Cauchy–Schwarz. Hence every such mixed fourth cumulant of \(\mathbb M_{s,R}\) tends to zero, uniformly on bounded dose intervals, on the same hypothesized Binder-vanishing branch. Repeated physical labels and repeated source arrays remain included. This proves a fourth-moment conclusion only; no all-orders Gaussian law or new all-moment limit is inferred from this calculation alone.

## 8. What remains open

CA15 identifies the independent and annealed mean screens at fixed doses up to the exact constant rescaling:
\(\mathcal A_R(\alpha)-\mathcal D_R(\rho\alpha)\to0\)
uniformly on each bounded interval, for the stated envelopes. AV already proves equivalence of the two R-first zero-tail questions by its constant sandwich. Neither argument proves that those tails are zero.

In particular, CA17–CA19 allow a positive deterministic residual cross covariance at large scales. They supply no lower response estimate, no contraction uniform as the dose tends to infinity, and no identification of the limiting mean covariance with a Gaussian Schur complement or a Dirichlet Green function. The free-deletion reference law remains distinct from the actual spin law conditioned on observed spin values.

The original positive Binder amplitude, native/hard recovery, fixed pure-power normalization, full-real-mesh uniqueness, all Schwartz mixed moments and full conformal covariance remain unresolved. No unconditioned current law is replaced by its collision-conditioned law in this argument.

## Sources, scope and roles

Root independently derived the single-cavity calibration, exact-dose ordered coupling, weighted covariance transfer and its independent-mask consequences after receiving the AV derivation. The initial candidate overview was sent to the AV author, but no mathematical feedback or pre-freeze intervention was received from that investigator; the prospective reviewer explicitly paused pending this freeze. Current's AV review is separately independent of the AV proof. These roles do not alter the prior PD/PS/LQ authorships.

The exact frozen AV author-v1 body284 LF, ledger366 LF and freeze162 LF were fully read by root. Its finite two-spin representation and fourth-deficit variance identity were reconstructed; its designated complete nonauthor review was still pending when this candidate was developed. The explicit finite CLK proof303 LF and complete review163 LF were freshly reread by root, including mixed clock normalizers, the finite-group covering, repeated labels and fourth-order comparison. This source is credited to the equal-status defect unit; no general-order monotonicity premise or new original Ginibre-paper audit is claimed.

The earlier complete root PD author234/review285 and their ledgers/freezes, LQ author265/review357 and associated proof work, and QT374/QTR300 reads retain their original scopes. PD164–222 and LQ185–225 were specifically reopened here for the plane normalization, one-site deletion direction and the full Gaussian potential bound. The original primary DSS finite proof and both Corollary1.3 proofs were read in the prior PD batch; no new full-source network or whole-paper reading is claimed in this derivation.

All new steps are finite algebra, GKS graph comparison, the existing exact free-limit construction, sequential conditional sampling, summability and \(L^2\) bounds. No simulation, parameter scan or numerical test is used as a proof. Exact source identities and the author freeze are recorded separately. This candidate still requires complete independent nonauthor review; every historical freeze and peer file remains unchanged.
