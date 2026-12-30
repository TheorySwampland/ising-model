# Single-current positive-component prediction and the remaining vacuum attachment

> 第88批采用（2026-10-08 UTC）：PT1–PT17 与全部相应极限论证已通过[完整独立非作者审稿](../../../../mce/review-preparation/received-mpc/candidate/sources/review-single-current-positive-component-prediction.md)。冻结正文逐字保留；共同作者为 retained_profile_continuation 与 root，额外真空扩张仍未控制。[来源与采用边界](../../../../../single-positive-current-source-audit.md)。

Ising 3.3.3. Authors: retained_profile_continuation and root. This is a new author manuscript, awaiting a complete nonauthor review. No preceding frozen object is changed.

The new finite comparison enlarges the controlled observation set from the marked odd component of one sourced current to the complete positive-support component of that same current. It does not enlarge it to a sourced-plus-vacuum component. The proof keeps the original ordered endpoint weights, the actual two-sourced-current joining event, and the genuine complementary current laws. It is independent of the SQ hypothesis in finite volume.

## 1. Definitions and result

Let \(H=(U,E)\) be finite, with finite nonnegative ferromagnetic couplings \(J_e\), zero field, and free boundary. Write
\[
 \mathsf w_A(n)=\prod_{e\in E(A)}J_e^{n_e}/n_e!,\qquad
 Z_A=\sum_{\partial n=\varnothing}\mathsf w_A(n),\qquad Z_\varnothing=1,
 \qquad G_A(x,y)=\langle\sigma_x\sigma_y\rangle_A .
 \tag{PT1}
\]
An isolated vertex contributes one to \(Z_A\). These are normalized-spin/current partition functions, with no factor \(2^{|A|}\). Write \(G=G_U\). Let \(w,v\ge0\) be nonzero sources, \(X_w=\sum w_i\sigma_i\), \(X_v=\sum v_i\sigma_i\), \(V_w=\langle X_w^2\rangle\), \(V_v=\langle X_v^2\rangle\), and \(F_v=Gv\).

The original \(w\)-source experiment samples ordered physical marks \(a,b\) with probability \(w_aw_bG(a,b)/V_w\), then its original sourced integer current \(n_1\) with parity \(a\triangle b\). The combined raw weight is
\[
 \mathbb P_w(a,b,n_1)=
 \frac{w_aw_b\,\mathsf w_U(n_1)}{V_w Z_U}
 \mathbf1_{\{\partial n_1=a\triangle b\}}.
 \tag{PT2}
\]
This formula, rather than a conditional law with a zero denominator, also specifies all zero-correlation terms. Repeated marks remain physical roots, even though their parity cancels.

Let \(S_1\) be its marked odd component and \(T_1\) its marked complete positive-support component. For \(a\ne b\), both components contain \(a,b\): every finite odd-support component has an even number of odd-degree vertices. For \(a=b\), retain that root, including when isolated. Append a vacuum \(n_2\), independent on the full graph, and write \(C_{12}\) for the marked positive component of \(n_1+n_2\). Pathwise,
\[
 S_1\subseteq T_1\subseteq C_{12}.
 \tag{PT3}
\]
The first inclusion can be strict: an extra edge of count two attached to a sourced odd path belongs to \(T_1\) but not \(S_1\). The second can be strict when such an edge occurs only in the additional vacuum. These are positive-weight finite configurations when the relevant couplings are positive, not asymptotic counterexamples.

Independently draw the original \(v\)-source current \(n_3\), with ordered marks \(x,y\), and a full-domain vacuum \(n_4\). Let \(C_{34}\) be its marked positive-union component. The mixed physical fourth defect is
\[
 \delta_{w,v}=
 \frac{V_wV_v+2\langle X_wX_v\rangle^2
       -\langle X_w^2X_v^2\rangle}{2V_wV_v}
 =\mathbb P^{w,v}(a\stackrel{n_1+n_3}{\longleftrightarrow}x)
 \in[0,1].
 \tag{PT4}
\]
The equality is the usual two-sourced-current switching identity, with all four ordered physical slots retained. It is the NP12/NA3 identity. Joining in (PT4) is in the total two-color union. It does not mean intersection of the two separately rooted single-color components.

For a deterministic set \(A\), use an independent spin experiment in the original law and set
\[
 \mathscr P_v(A)=
 \left\langle\left\langle X_v\mid\sigma_A\right\rangle^2\right\rangle.
\]
The target has mean zero. Sampling a current set and then evaluating this deterministic spin functional does not condition the spin state on that current.

The result is
\[
 \boxed{\quad
 \frac{\mathbb E_w\mathscr P_v(T_1)}{V_v}
 \ \le\ \mathbb P(T_1\cap C_{34}\ne\varnothing)
 \ \le\ 2\delta_{w,v}-\delta_{w,v}^{\,2}.
 \quad}
 \tag{PT5}
\]
Both experiments in the middle remain independent, with their original endpoint laws. No surviving-variance bias is inserted into the first law.

## 2. Exact single-current exterior and the two avoidance sums

Condition on a legal complete first-current record \(\tau=(a,b,T,n_1|_{E(T)})\), where \(T=T_1\), retaining the statement that every crossing count is zero. Put \(D=U\setminus T\). Formula (PT2) factors into a fixed internal weight times the vacuum weight on \(D\). Therefore
\[
 \mathcal L(n_1|_{E(D)}\mid\tau)=\mathbb P_D^\varnothing .
 \tag{PT6}
\]
The external law is independent of the internal counts and depends on this record only through \(T\). All crossing counts are exactly zero. This differs from conditioning only on the odd component, where nonzero even crossing counts remain possible.

Define
\[
 \rho_T=\mathbb P(a\stackrel{n_1+n_3}{\longleftrightarrow}x\mid\tau),
 \qquad h_T=\mathbb P(C_{34}\cap T\ne\varnothing).
 \tag{PT7}
\]
Because the fixed internal \(n_1\) connects \(T\), \(\rho_T\) is precisely the chance that the component of \(x,y\) in a vacuum on \(D\) together with a sourced current on the full \(U\) reaches \(T\). Outside \(T\), the path may alternate arbitrarily between the two colors. No direct-intersection restriction is made. This description also shows \(\rho_T\) depends only on \(T\), not the retained interior counts.

For a nonempty \(B\subseteq U\) containing physical \(x,y\), define the raw internal weight
\[
 W_{xy}(B)=
 \sum_{\substack{\partial k_1=\varnothing,\ \partial k_2=x\triangle y\\
       \text{the positive union spans and connects }B}}
       \mathsf w_B(k_1)\mathsf w_B(k_2),
 \qquad A_v(B)=\sum_{x,y\in B}v_xv_y W_{xy}(B).
 \tag{PT8}
\]
The order of the two colors in this symmetric internal sum is immaterial. Physical repeated marks are not removed: \(W_{xx}(\{x\})=1\). A disconnected \(B\) has zero weight. This is the component coefficient of HP4/NP4.

Decomposing the full \(v\)-sourced-plus-vacuum law by its exact rooted component, every crossing count in both colors is zero. Both exterior currents are then vacuum on \(U\setminus B\). Thus
\[
 1-h_T=\frac1{V_v Z_U^2}
       \sum_{B\subseteq D} A_v(B)Z_{U\setminus B}^2 .
 \tag{PT9}
\]
Every source in \(T\) is an automatic hit and appears in the complementary mass; it is not silently removed from \(V_v\).

For \(1-\rho_T\), consider instead the genuine mixed-domain pair in (PT6)–(PT7). On avoidance, its component \(B\) carrying \(x,y\) lies in \(D\). Its interior weight is still (PT8). The first exterior color is vacuum on \(D\setminus B\), while the second is vacuum on \(U\setminus B\). The first source normalization is one and the second endpoint normalization is the original \(V_v\). Consequently
\[
 1-\rho_T=\frac1{V_v Z_D Z_U}
       \sum_{B\subseteq D} A_v(B)
                    Z_{D\setminus B}Z_{U\setminus B}.
 \tag{PT10}
\]
Conversely every term in this sum, with zero crossings of \(B\), gives a unique avoiding mixed-domain pair. These statements prove (PT10) directly from the weights. They do not apply an equal-domain switching lemma to unequal-domain currents, and do not replace the full-domain second color by a current on \(D\).

Let
\[
 V_v^D=\sum_{x,y\in D}v_xv_yG_D(x,y),\qquad s_T=V_v^D/V_v.
\]
GKS domain monotonicity and nonnegative sources give \(0\le s_T\le1\). If \(V_v^D>0\), the genuine augmented rooted-component law on \(D\) is
\[
 Q_v^D(B)=\frac{A_v(B)Z_{D\setminus B}^2}{V_v^D Z_D^2},
 \qquad
 a_T(B)=\frac{Z_D Z_{U\setminus B}}{Z_U Z_{D\setminus B}}.
\]
It is a probability by the same complete-component decomposition. Equations (PT9)–(PT10) become
\[
 \boxed{\quad
 1-h_T=s_T\mathbb E_{Q_v^D}a_T(B)^2,\qquad
 1-\rho_T=s_T\mathbb E_{Q_v^D}a_T(B).
 \quad}
 \tag{PT11}
\]
Only \(a_T(B)>0\) is needed. No bound \(a_T(B)\le1\) is claimed or used here.

On the branch \(V_v^D=0\), its diagonal terms show \(v_x=0\) for every \(x\in D\). Both original \(v\)-marks therefore lie in \(T\) almost surely. Hence \(h_T=\rho_T=1\). There is no deleted-source probability or quotient on that branch.

## 3. Cauchy–Schwarz and actual prediction

For \(s_T>0\), (PT11) gives
\[
 (1-\rho_T)^2
 \le s_T(1-h_T)\le1-h_T,\qquad
 h_T\le 1-\frac{(1-\rho_T)^2}{s_T}
       \le 2\rho_T-\rho_T^2 .
 \tag{PT12}
\]
The last inequality also holds on the zero branch just treated. Averaging with the unchanged (PT2), the tower property and (PT4) give \(\mathbb E_w\rho_T=\delta_{w,v}\). Jensen therefore proves the second inequality in (PT5).

For completeness, the precise spin input to its first inequality is the finite HP12/HP14 identity. With
\(H_{xy}(A)=G(x,y)\mathbb P^{xy,\varnothing}(C_x\cap A\ne\varnothing)\),
it gives, for every deterministic \(A\),
\[
 \left\langle\langle\sigma_x\mid\sigma_A\rangle
                   \langle\sigma_y\mid\sigma_A\rangle\right\rangle
 =H_{xy}(A)-R_{xy}(A),\qquad R_{xy}(A)\ge0 .
 \tag{PT13}
\]
HP explicitly expresses \(R_{xy}\) as a sum of the nonnegative internal weights \(W_{xy}(B)\) times variances of conditional partition ratios. Endpoints in \(A\) have zero remainder; diagonal and zero-correlation terms have their undivided meanings. Multiplying by \(v_xv_y\ge0\) and summing proves
\(\mathscr P_v(A)/V_v\le\mathbb P(C_{34}\cap A\ne\varnothing)\).
Apply it for each \(A=T\) and average. No Loewner inequality \(H(A)-P(A)\succeq0\) is assumed.

This immediately also bounds the signed linear projection energy onto the observed spins, since that linear space is a subspace of \(L^2(\sigma_T)\). The source weights \(v\) in the probability statement remain nonnegative.

## 4. What part of the attachment budget is now paid

For \(A\subseteq U\), define the nonnegative trial capacity in the actual covariance by
\[
 \operatorname{Cap}_v(A)=
 \sup_{\substack{b\ge0,\ \operatorname{supp}b\subseteq A\\b\ne0}}
 \frac{(\sum_i b_iF_v(i))^2}{V_v\,b^{\mathsf T}Gb},
 \qquad\operatorname{Cap}_v(\varnothing)=0 .
 \tag{PT14}
\]
Finite spin support makes \(G_A\) positive definite. The numerator equals
\(\langle\langle X_v\mid\sigma_A\rangle X_b\rangle^2\).
Ordinary \(L^2\) Cauchy–Schwarz therefore gives
\[
 0\le\operatorname{Cap}_v(A)\le\mathscr P_v(A)/V_v\le1 .
\]
Where \(F_v>0\), this is equivalently inverse minimum energy of probability measures on \(A\) for the entrywise nonnegative kernel
\(K_v(i,j)=V_vG(i,j)/(F_v(i)F_v(j))\).
Sites with \(F_v=0\) carry no positive numerator and may be omitted. Nonnegativity of \(G\) ensures such sites cannot improve a nonnegative trial by being added.

Prediction energy and this capacity are monotone under inclusion. Thus (PT5) proves
\[
 \frac{\mathbb E_w\mathscr P_v(T_1\setminus S_1)}{V_v}
 \le\frac{\mathbb E_w\mathscr P_v(T_1)}{V_v}
 \le\theta_{w,v},\qquad
 \mathbb E_w\operatorname{Cap}_v(T_1\setminus S_1)
 \le\mathbb E_w\operatorname{Cap}_v(T_1)\le\theta_{w,v},
 \quad \theta_{w,v}=2\delta_{w,v}-\delta_{w,v}^2 .
 \tag{PT15}
\]
This controls the attachment contributed by the first current's positive even edges and other odd pieces linked through them. It does not control the enlargement caused by the independent vacuum.

Indeed, in the unchanged four-current experiment,
\[
 \begin{split}
 I_{CC}&:=\mathbb P(C_{12}\cap C_{34}\ne\varnothing)\\
 &=\mathbb P(T_1\cap C_{34}\ne\varnothing)
 +\mathbb P(C_{12}\cap C_{34}\ne\varnothing,\
                  T_1\cap C_{34}=\varnothing).
 \end{split}
 \tag{PT16}
\]
Only the first term has just been bounded. The second retains every alternating path in \(n_1+n_2\); it is not reduced to direct intersection with the vacuum alone.

For disjoint sets \(A,B\), entrywise nonnegative covariance gives
\(\operatorname{Cap}_v(A\cup B)\le\operatorname{Cap}_v(A)+\operatorname{Cap}_v(B)\).
Here is a direct proof without a matrix ordering: split a nonnegative trial as \(b_A+b_B\), put \(x=F_v\cdot b_A\), \(y=F_v\cdot b_B\), and \(e_A=b_A^{\mathsf T}Gb_A\), \(e_B=b_B^{\mathsf T}Gb_B\). The total energy is at least \(e_A+e_B\), and \((x+y)^2/(e_A+e_B)\le x^2/e_A+y^2/e_B\). Zero trials have zero terms. Taking suprema proves the assertion. Splitting overlapping sets into disjoint pieces and using monotonicity gives the general version.

It follows in the same coupling, without a reverse capacity transfer, that
\[
 \mathbb E\operatorname{Cap}_v(C_{12}\setminus T_1)
 \ge \mathbb E\operatorname{Cap}_v(C_{12})-\theta_{w,v}.
 \tag{PT17}
\]
This is a necessary lower budget for the remaining attachment, not its upper bound. In particular a capacity quantile known only for \(C_{12}\) does not become a quantile for \(T_1\) or \(S_1\). A lower bound tending to zero, such as \(c/\log R\), would still need its precise scale tracked in any comparison with \(\delta_R\).

## 5. Passage to the actual critical state

The finite theorem needs no SQ assumption, dimension, or criticality. The infinite corollary here uses precisely the already constructed critical free-current laws of FE/ID, as adopted in ID1–ID10 and NP Section 7. It makes no assertion that an arbitrary infinite union of three or four currents is finite.

First fix finite source support and fixed physical endpoint tuples. The adopted two-current complete-record theorem gives total-variation convergence, from genuine free outer boxes, of the complete marked components for a pair with fixed even sources. Their integer counts and zero crossing counts are retained. In particular a sourced-plus-vacuum component is finite almost surely. Extracting \(T_1\), and also \(S_1\), from its full record is a deterministic measurable operation: positive first-color counts determine \(T_1\), and first-color parities determine \(S_1\). The auxiliary vacuum is then integrated out. It never changes the original marginal (PT2).

For \(h\), use the product of two independent sourced-plus-vacuum completed records. Product total variation and the record map pass the bounded event \(T_1\cap C_{34}\ne\varnothing\). For (PT4), use instead the adopted two-sourced-current completed record of all four physical marks; it determines their joining event. These are two legitimate two-current constructions, not an assumed common finite component for the union of four currents. Their first-current marginals agree with the original law. The four-current probability in (PT16) itself is a bounded function of the two independent finite pair records, so it also passes without a four-union finiteness claim.

For any fixed finite set \(A\), the finite-spin marginal in the critical state has full support. The conditional expectation defining \(\mathscr P_v(A)\) is a finite sum of spin-marginal ratios with positive limiting denominators, so it converges under the free outer limit. The law of \(T_1\) converges in total variation and is supported on finite sets. Truncate to finitely many such sets, pass their finitely many deterministic predictor energies, and use \(0\le\mathscr P_v(A)\le V_v\) for the remaining probability. This proves convergence of its actual average. The same applies to \(T_1\setminus S_1\), retaining their joint full record.

Thus the averaged (PT5) and (PT15) pass at fixed finite sources. Capacity statements in the limiting state then follow directly from the same Hilbert-space proof of (PT14); no convergence of an infinite covariance inverse is asserted. Every sampled \(T_1\) and \(C_{12}\) is finite. The subadditivity proof and (PT17) apply to them pathwise, using the actual infinite-state \(G\).

Now fix a real source scale \(R\), and allow nonnegative nonzero \(\ell^1\) sources, including the unchanged Gaussian \(w_{R,i}=e^{-|i|^2/(2R^2)}\). After the finite-source outer limit, replace a source by its truncation to increasing finite sets. The ordered endpoint law of the truncated source is exactly the original endpoint law conditioned on both marks lying in that set. Its total-variation error is \(1-V_{w^{(L)}}/V_w\to0\). Applying the same fixed-pair current kernel does not increase this error. The analogous assertion holds for \(v\); all diagonal terms remain.

For the target, \(\|X_v-X_{v^{(L)}}\|_\infty\le\|v-v^{(L)}\|_1\), and conditional expectation is an \(L^2\) contraction. Therefore the square roots of its prediction energies differ by at most that tail, uniformly over finite observed sets. Fourth moments converge by the same deterministic bound. This passes (PT5) and (PT15) to the original full sources, after which (PT14) and (PT17) follow directly. Normalizers converge to the positive \(V_w,V_v\); no lower bound uniform in \(R\) is needed for this fixed-\(R\) step.

Only after these operations may \(R\) follow any scale sequence. In particular along a same-source branch with \(\delta_R\to0\), both mean normalized prediction and mean actual nonnegative capacity of \(T_R\), and of \(T_R\setminus S_R\), tend to zero. This conclusion itself requires no rate for \(\delta_R\) and no SQ input. It supplies no scale-uniform component tightness rate or positive capture probability. All partition ratios in (PT1)–(PT12) are finite-volume expressions; none is assigned an infinite \(Z\).

## 6. Sources, attribution and unresolved step

HP's deterministic hit/prediction identity and NP's Hilbert projection interpretation are used with their original scope. NA and NP already prove the corresponding mixed original-odd/augmented bound. Their original left component is expressly the odd component. The new step here is the single-current full-positive conditioning (PT6), its mixed-domain avoidance sum (PT10), and the resulting enlargement (PT5). It is not advertised as a newly discovered general current switching theorem or a global priority claim.

The official ADC v4 Appendix A.1, including Lemma A.1 and Corollary A.2's proofs, was read for direction and overlap. Its equation (A.4) bounds the two-sourced joining probability from above by a single-positive/augmented intersection. That is a lower bound on the intersection considered here, not (PT5)'s upper bound. Reading those portions is not a review of the whole paper, and the finite proof above does not import a four-augmented meeting upper bound from that source. The source ledger records exact repository identities and actual fresh/historical reading ranges without embedding external paper text.

Root proposed examining the conditional exterior of the original odd record, then checked the positive-\(T\) candidate's total-union meaning, the sufficiency of \(s_T\le1\), the zero-source branch and limit order. Retained_profile_continuation supplied and reconstructed the positive-\(T\) raw component sums and ensuing prediction/capacity consequences. Both roles are author-side; neither is an independent review. The author proof and metadata are to be frozen before a new reviewer sees them.

The remaining concrete obstacle is the second term of (PT16), or an appropriate same-law bound on the actual capacity/information carried by \(C_{12}\setminus T_1\). Neither the original native positive-information floor, nor this extra-vacuum attachment bound, nor the original non-Gaussian conformal scaling-limit problem is resolved here. No numerical enumeration, author helper execution, peer modification, or repository ref mutation was used.
