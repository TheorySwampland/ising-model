# Spatial localization and four-mark law of the original extinction clock

> 第84批采用（2026-10-08 UTC）：XC1–XC26 已通过 current_six_degree_continuation 的[完整独立非作者审稿](review-localized-source-extinction-clock.md)。冻结正文逐字保留；P23 后冻结接入的较强标记边际另行归属，不回填为本稿前提。加权质量、原概率与容量的边界见[来源审计](../input/native-plane-and-extinction-source-audit.md)。

Ising 3.3.3. Author-stage continuation, 2026-10-08 UTC. Authors: retained_profile_continuation and root. This is a new application of the existing original NS stop, P22 extinction identities and killed-source passage, and CT component containment. It preserves their source law and normalizers. It is not a new independent review.

The result is a spatial budget for the first-color extinction clock. Its four physical marks have a finite positive measure within total absolute mass \(3\delta\) of the two cross-Wick pairings. Its query origins outside a fixed macroscopic cube have normalized clock mass at most \(C/M+\delta\). Consequently, on a vanishing-deficit branch, a positive variance-scale clock mass occurs on actual unmatched remaining-graph bridges, with query origins and all marks in a fixed macroscopic cube and with both original and target pairs macroscopically separated. These are weighted clock conclusions. Scale-uniform amplitude truncation, a scale-uniform positive original-query probability, actual retained-potential mass and a positive stopped capacity remain unproved.

## 1. The original finite experiment and its marked clock

Let \(G=(\mathcal V,E)\) be a finite connected loopless free zero-field ferromagnet, all present edges having coupling \(J>0\). Put \(t=\tanh J\), \(0\ne w\ge0\),
\[
 X_w=\sum_z w_z\sigma_z,\qquad V=E_G X_w^2,\qquad
 \delta=\frac{3V^2-E_GX_w^4}{2V^2},\qquad
 g_G(A)=E_G\prod_{z\in A}\sigma_z .
 \tag{XC1}
\]
Physical ordered marks are never discarded when their parity cancels. Write \(ab=\{a\}\triangle\{b\}\) and \(abxy=ab\triangle\{x\}\triangle\{y\}\).

The original law \(\mu=\mu_{G,w}\) draws \((a,b)\) with weight \(w_aw_bg_G(ab)/V\), followed by independent currents of sources \(ab,\varnothing\). It runs the existing [SP] synchronous odd-parity NS query: the next edge is the first unread incident edge at the first currently charged vertex, under fixed orders. Both colors are queried on that edge; the stop \(\tau\) occurs when both original residual source sets are empty. Let \(H_k\) be the actual graph after the first \(k\) edges have been removed, and \(S_{j,k}\) the original residual sources immediately before query \(k\), for \(k<\tau\). Write \(u_k\) for that charged query origin, \(e_k=u_kv_k\), and \(H_\beta=H_\tau\). No record or current is resampled.

For parity partition sums \(\mathcal Z_S(H)=\sum_{\partial\eta=S}t^{|\eta|}\), the two original conditional query bits are independent with probabilities
\[
 p_{j,k}(\varepsilon)=
 t^\varepsilon
 \frac{\mathcal Z_{S_{j,k}\triangle\varepsilon\partial e_k}(H_k\setminus e_k)}
      {\mathcal Z_{S_{j,k}}(H_k)} .
 \tag{XC2}
\]
All denominators on actual histories are positive. For each ordered target pair define the first-color predictable loss
\[
 d_k^{xy}=
 \frac{\mathbf1_{\{k<\tau\}}}{\mathcal Z_{S_{1,k}}(H_k)}
 \sum_{\varepsilon:\,\mathcal Z_{S_{1,k}\triangle\varepsilon\partial e_k}(H_k\setminus e_k)=0}
 t^\varepsilon
 \mathcal Z_{S_{1,k}\triangle\varepsilon\partial e_k\triangle xy}(H_k\setminus e_k).
 \tag{XC3}
\]
An originally impossible branch retains its shifted numerator; no \(0/0\) cancellation is made. Then \(d_k^{xy}\ge0\), and the existing [SE] first-color loss is \(\mathcal L_{1,k}=\sum_{x,y}w_xw_y d_k^{xy}\).

Define a finite positive measure on physical marks and pre-query records by
\[
 \mathcal K(\Psi)=
 \frac1V E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y d_k^{xy}
       \Psi(a,b,x,y,\mathcal F_k,e_k),\qquad \Psi\ge0.
 \tag{XC4}
\]
The history \(\mathcal F_k\) here includes the original marks and all previous answers; it contains no answer to the prospective query. Thus all restrictions below are predictable. Let \(\Lambda(a,b,x,y)\) be the four-mark marginal of \(\mathcal K\), and put \(\ell=1-V_{H_\beta}(w)/V\). The inherited exact [SE7–SE8][SE] identities are
\[
 \mathcal K(1)=2-2\delta+E_\mu\ell,\qquad
 V^{-1}E_\mu\sum_{k<\tau}\mathcal L_{2,k}=E_\mu\ell,\qquad
 0\le E_\mu\ell\le\delta.
 \tag{XC5}
\]
This is a finite measure, not a new probability on original records.

## 2. Binary source switching with all four physical labels

Use integer-current weights \(\omega(n)=\prod_eJ^{n_e}/n_e!\), and \(Z_0(G)=\sum_{\partial n=\varnothing}\omega(n)\). The integer sums satisfy \(Z_A/Z_0=g_G(A)\); their ratios agree with the parity ratios above because the common product of \(\cosh J\)'s cancels.

Consider the following finite positive measure, with the original normalization:
\[
 d\mathsf M_{4,0}
 =\frac{w_aw_bw_xw_y}{V^2Z_0(G)^2}
   \omega(n)\omega(m),\qquad \partial n=abxy,\quad\partial m=\varnothing .
 \tag{XC6}
\]
Its total mass is \(3-2\delta\). For each of the three pairings
\(\pi=(ab\mid xy),(ax\mid by),(ay\mid bx)\), define \(\mathsf M_\pi\) by the same expression with the two corresponding pair source sets. Each \(\mathsf M_\pi\) has total mass one. Comparisons between these measures in this section are on the common space of the four ordered physical marks and total current \(N=n+m\), with the color allocation summed out.

Regard the \(N_e\) copies of every edge as distinct. Then
\(\omega(n)\omega(m)=\omega(N)\prod_e\binom{N_e}{n_e}\).
For fixed \(N\), the number of subsets of its labeled copies with a prescribed feasible boundary is the cardinality of the cycle space,
\(2^{|E_N|-|\mathcal V|+c_N}\). Here \(|E_N|\) counts edge copies and \(c_N\) counts components on \(\mathcal V\), including isolated vertices. The number is independent of which feasible boundary is prescribed. Feasibility means an even number of that boundary's vertices in every component, including isolated vertices. This proves the required binary switching without choosing a random path or dropping multiplicity factors.

Since \(\partial N=abxy\), every positive-union component contains an even number of the four physical labels, counted with multiplicity. Retain a singleton component when a repeated mark has no incident positive edge. The four labels therefore either lie in one component, an event denoted \(\mathsf A\), or split into two components with two labels each, denoted \(\mathsf S\). In the split case exactly one of the three labeled pairings is feasible. In the one-component case all three are feasible. Equal feasible allocation counts give the exact measure identity
\[
 \sum_\pi\mathsf M_\pi=\mathsf M_{4,0}+2\,\mathsf M_{4,0}|_{\mathsf A}.
 \tag{XC7}
\]
Integration, using total masses \(3\) and \(3-2\delta\), yields
\[
 \mathsf M_{4,0}(\mathsf A)=\delta,\qquad
 \mathsf M_{4,0}(\mathsf S)=3(1-\delta).
 \tag{XC8}
\]
For any fixed pairing the restriction to \(\mathsf A\) is the same total-current measure as \(\mathsf M_{4,0}|_{\mathsf A}\); it is the usual meeting submeasure of the original two sourced currents. Equations XC7–XC8 retain all repeated marks, including four equal marks. They also prove, pointwise in the physical tuple, the nonnegativity of the fourth Ursell deficit used below.

## 3. The separated-component marginal is dominated by the original pair-plus-vacuum law

Let \(\mathcal Q_w\) denote the original complete positive component of a pair-source current plus one independent vacuum, retaining the ordered pair and both internal integer records. Fix a pairing \(\pi\), and on \(\mathsf S\) retain the complete component \(C\) of its first source pair \((r,s)\). Denote the internal two counts by \(\gamma\), with the first color sourced at \(rs\), the second vacuum, and their positive union connected on \(C\).

All crossing counts vanish in both colors. In \(D=G\setminus C\), the first color is vacuum and the second has the remaining pair of sources. Summing its ordered marks with their unchanged \(w\) weights gives exactly \(Z_0(D)^2V_D(w)\). In contrast, the outside sum in \(\mathcal Q_w\) is \(Z_0(D)^2\). Thus, including both inside and outside normalizers,
\[
 \begin{aligned}
 \mathsf M_\pi((r,s,C,\gamma),\mathsf S)
 &=\frac{w_rw_s\,\omega(\gamma_1)\omega(\gamma_2)
                Z_0(D)^2 V_D(w)}{V^2Z_0(G)^2}\\
 &=\frac{V_D(w)}V\,\mathcal Q_w(r,s,C,\gamma)
 \ \le\ \mathcal Q_w(r,s,C,\gamma).
 \end{aligned}
 \tag{XC9}
\]
Here \(V_D\) extends covariance by zero on removed vertices; GKS gives \(V_D\le V\). Repeated outside marks are present in \(V_D\), and repeated inside marks retain their root. The second component has the same bound after interchanging the color roles. This is a marginal domination after the indicated source summation, not an assertion that two source components are independent or that their conditional laws equal \(\mathcal Q_w\).

For any deterministic vertex set \(U\), let \(\mathsf E_U\) be the event that a component carrying one of the four labels is not contained in \(U\). On \(\mathsf S\), XC7 is a disjoint feasible-pairing allocation, and XC9 bounds each of the two components for each of the three pairings. The one-component contribution is at most XC8. Hence
\[
 \mathsf M_{4,0}(\mathsf E_U)
 \le 6\,\mathcal Q_w(C\not\subset U)+\delta .
 \tag{XC10}
\]
No conditional-current comparison, new source tilt, or positivity of a covariance difference as a matrix is used.

## 4. First-kill pushforward and the location of clock mass

For a fixed tuple \((a,b,x,y)\), draw the changed currents with sources \((abxy,\varnothing)\), but run the original nominal charge rule \((ab,\varnothing)\). Kill at the first reveal making an original residual source infeasible; otherwise stop when the original charges vanish. This is the [KS4][KS] device, with its exact killing convention. Let \(\widehat k\) be the killing index if killing occurs.

For every nonnegative pre-query test \(\Psi\), finite cylinder cancellation gives
\[
 \mathcal K(\Psi)
 =\int_{\{\mathrm{killed}\}}
       \Psi(a,b,x,y,\widehat{\mathcal F}_{\widehat k},\widehat e_{\widehat k})
       \,d\mathsf M_{4,0}.
 \tag{XC11}
\]
To verify the normalization, fix a feasible original prefix and a forbidden first-color bit \(\varepsilon\). Multiply its original prefix probability by the corresponding summand in XC3. The residual first-color denominator cancels, leaving the shifted completion numerator. Summing the other queried color's bits gives one under its unchanged conditional law; that color cannot select an original-infeasible branch with positive probability. The remaining ratio between initial normalizers is \(g_G(abxy)/g_G(ab)\). The original endpoint factor \(w_aw_bg_G(ab)/V\), together with target factor \(w_xw_y/V\), leaves exactly \(w_aw_bw_xw_yg_G(abxy)/V^2\), the source-sector mass in XC6. Prefixes that were killed earlier are excluded on both sides. Summing the finite prefixes proves XC11. Tests depending on a later original answer or on the eventual original stopping graph are not justified by this argument.

Before the kill, every original residual charge lies in the explored odd union rooted at \(a,b\). Revealing an odd edge attaches its other endpoint to that union; revealing two zeros adds no charge. Thus every prospective query origin belongs to a complete positive-total component containing an original root, and therefore to one of the labeled components in XC10. It follows that
\[
 \boxed{\quad
 \mathcal K(u_k\notin U)
 \le 6\,\mathcal Q_w(C\not\subset U)+\delta .
 \quad}
 \tag{XC12}
\]
The quantity localized here is the charged origin. A query edge can leave \(U\) by one lattice spacing even if its origin is inside. Any statement for both edge endpoints needs the corresponding one-step buffer.

## 5. The exact four-mark Wick comparison

For fixed \(a,b,x,y\), apply the one-step recurrence to
\(r_k^{xy}=\mathcal Z_{S_{1,k}\triangle xy}(H_k)/\mathcal Z_{S_{1,k}}(H_k)\).
Its drift is \(-d_k^{xy}\); at the original stop its value is \(g_{H_\beta}(xy)\). Finite telescoping gives
\[
 \Lambda(a,b,x,y)=
 \frac{w_aw_bw_xw_y}{V^2}
 \left[g_G(abxy)-g_G(ab)\,E_{P^{ab,0}}g_{H_\beta}(xy)\right].
 \tag{XC13}
\]
For \(a=b\), the empty trace makes the bracket zero. For \(x=y\), the response is identically one and its loss is zero. Mixed coincidences remain in the displayed formula.

Define three measures on the same ordered physical tuples:
\[
 \begin{aligned}
 W_\times(a,b,x,y)&=\frac{w_aw_bw_xw_y}{V^2}
     [g_G(ax)g_G(by)+g_G(ay)g_G(bx)],\\
 U_4(a,b,x,y)&=\frac{w_aw_bw_xw_y}{V^2}
     [g_G(ab)g_G(xy)+g_G(ax)g_G(by)+g_G(ay)g_G(bx)-g_G(abxy)],\\
 B_\beta(a,b,x,y)&=\frac{w_aw_bw_xw_y}{V^2}g_G(ab)
     E_{P^{ab,0}}[g_G(xy)-g_{H_\beta}(xy)] .
 \end{aligned}
 \tag{XC14}
\]
Equation XC7 at fixed marks proves \(U_4\ge0\). Ordinary deletion GKS proves \(B_\beta\ge0\). Their exact total masses are respectively
\[
 W_\times(1)=2,\qquad U_4(1)=2\delta,\qquad
 B_\beta(1)=E_\mu\ell\le\delta .
 \tag{XC15}
\]
The factor \(2\delta\) is essential; it is the full four-point Ursell mass in normalization \(V^2\), twice the meeting mass XC8. Combining XC13–XC14 proves
\[
 \boxed{\quad
 \Lambda=W_\times-U_4+B_\beta,\qquad
 \|\Lambda-W_\times\|_{\rm abs}
 :=\sum_{a,b,x,y}|\Lambda-W_\times|
 \le 2\delta+E_\mu\ell\le3\delta .
 \quad}
 \tag{XC16}
\]
This convention is total absolute mass, without a factor of \(1/2\). For any event of marks one also has the useful one-sided bound
\(\Lambda(E)\le W_\times(E)+E_\mu\ell\).

Put \(F(z)=\sum_yw_yg_G(zy)\) and \(\rho(z)=w_zF(z)/V\), a probability on vertices. The marginal of \(W_\times\) on \((a,b)\) is \(2\rho\otimes\rho\); its marginal on \((x,y)\) is also \(2\rho\otimes\rho\). Each single-mark marginal is \(2\rho\). This follows by summing the two cross pairings separately. The four marks together are not asserted independent.

## 6. Genuine critical passage and all-real spatial constants

Now take the original critical free nearest-neighbor model on \(\mathbb Z^3\) and the full Gaussian
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad
 \lambda_R=\sum_z w_R(z)G(z),\quad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(x-y).
 \tag{XC17}
\]
Real \(R\ge R_0\) is permitted. Write \(Q_s=\{z:|z|_\infty\le s\}\), so real cube radii are rounded on the lattice.

The existing [CT3–CT9][CT] theorem gives model constants, without an SQ choice or any Binder hypothesis,
\[
 W_R\asymp R^3,\qquad 0\le F_R(z)\le\lambda_R,\qquad
 cW_R\lambda_R\le V_R\le W_R\lambda_R,\qquad
 \mathcal Q_{w_R}(C\not\subset Q_{MR})\le C_{\rm CT}/M
 \quad(M\ge4).
 \tag{XC18}
\]
The \(M^{-1/2}\) estimate elsewhere in CT is a squared Hilbert-coordinate tail; it is not the component escape probability used here.

The finite version of CT is unnormalized. If a finite induced free graph \(H\) contains \(Q_{\lfloor MR\rfloor}\) and its external vertex boundary, with no holes in that cube, applying CT6 to \(w_R/\sqrt{V_R}\) restricted unchanged to \(H\) gives
\[
 \mathcal Q_{H,w_R|H}(C\not\subset Q_{MR})
 \le \frac{C_{\rm CT}V_R}{M V_H(w_R|H)} .
 \tag{XC19}
\]
Here \(V_R\) is the infinite original variance. Replacing it by \(V_H\) without the displayed factor would be incorrect.

Define the actual infinite clock by the same original NS law and the fixed-history free correlations on graphs with finitely many deleted edges, as in [KS]. At fixed marks and a fixed finite prefix, original feasibility stabilizes in genuine free outer boxes: feasible residual sources have finitely many witnessing paths; an infinite-graph disconnection persists in every subgraph. The deterministic next-edge choice also stabilizes once all neighbors of the finitely many queried vertices are included. All parity-cylinder probabilities and all fixed shifted correlation ratios then converge. Consequently every finite-history, fixed-mark atom of the nonnegative clock measure converges.

Fix \(R,M\) before exhausting by connected free boxes \(H\). Apply XC12 and XC19 in those boxes, with the source and target both restricted unchanged. Nonnegative Fatou over the countable marked prefixes, together with \(V_H\to V_R\) and \(\delta_H\to\delta_R\), gives
\[
 \boxed{\quad
 \mathcal K_R(u_k\notin Q_{MR})
 \le 6C_{\rm CT}/M+\delta_R .
 \quad}
 \tag{XC20}
\]
Moment convergence follows from Gaussian \(\ell^1\) summability at this fixed \(R\). This proof of the upper bound needs no new global four-source infinite-current probability or exchange of whole-history weak convergence with an unbounded clock.

Equality in XC13 and the total clock identity require more than that Fatou argument. For each fixed tuple, use [KS5–KS9][KS] with the single response \(r^{xy}\): its surviving-prefix expectation is \(g(abxy)/g(ab)\) times the probability that the corresponding killed source change is still alive. The killed lifetime is almost surely finite by the established fixed-even-source localization. Thus this response tail tends to zero; it is not inferred from original-record TV alone. The terminal response is bounded by one. Fixed-tuple telescoping therefore proves XC13 in the actual infinite law. Summing with \(w_aw_bw_xw_y\) is legitimate at fixed \(R\); the source-averaged changed mass is bounded by \(W_R^4/V_R^2\), and nonnegative losses permit Tonelli. This recovers XC5 and XC14–XC16 with the full Gaussian, using precisely the P22 no-loss passage.

The order throughout is fixed marks and finite histories, true free outer boxes, full summable Gaussian at fixed \(R\), and only then growing \(R\). CT supplies the displayed constants for all real \(R\ge R_0\), but this does not assert a rate for an outer box chosen as a prescribed function of \(R\). The statements do not require \(\delta_R\to0\); that assumption enters only the positive-mass consequence below.

## 7. Macroscopic marks and unmatched remaining-graph bridges

From XC18,
\[
 \rho_R(z)=\frac{w_R(z)F_R(z)}{V_R}
 \le C R^{-3}w_R(z),\qquad
 \rho_R(Q_{MR}^{\,c})\le C e^{-cM^2}.
 \tag{XC21}
\]
The Gaussian sum estimate is uniform for real \(R\ge1\), \(M\ge4\). For every \(\eta>0\),
\[
 (\rho_R\otimes\rho_R)(|z-z'|_\infty\le\eta R)
 \le C(\eta+R^{-1})^3 .
 \tag{XC22}
\]
Indeed the inner sum has at most \(C(1+\eta R)^3\) terms, each at most \(CR^{-3}\).

Let \(\mathsf B_{M,\eta}\) be the event of marks that some mark lies outside \(Q_{MR}\), or \(|a-b|_\infty\le\eta R\), or \(|x-y|_\infty\le\eta R\). Use the two separate pair marginals \(2\rho_R\otimes\rho_R\) and the four separate single-mark marginals \(2\rho_R\), followed by a union bound. No four-mark independence is needed. XC16 then gives
\[
 \Lambda_R(\mathsf B_{M,\eta})
 \le C e^{-cM^2}+C(\eta+R^{-1})^3+E_{\mu_R}\ell_R .
 \tag{XC23}
\]

A loss is supported on bridges of the actual remaining graph \(H_k\). If deleting \(e_k=u_kv_k\) splits its component into \(U\ni u_k\) and \(W\ni v_k\), put
\(r_j=|S_{j,k}\cap U|\bmod2\),
\(A_{j,U}=(S_{j,k}\cap U)\triangle r_j\{u_k\}\),
and \(A_{j,W}=(S_{j,k}\cap W)\triangle r_j\{v_k\}\).
Call the bridge matched when both anchored source sets agree between colors, and unmatched otherwise. These definitions depend only on the actual prefix. The existing [SE11, SE16–SE18][SE] factorization gives
\[
 \mathcal L_{1,k}\le t^{-2}\mathcal L_{2,k}
 \quad\hbox{on matched bridges},\qquad
 \mathcal K_R(\hbox{matched})\le t^{-2}E_{\mu_R}\ell_R .
 \tag{XC24}
\]
All loss is zero at nonbridges. A positive \(d_k^{xy}\) at a bridge requires \(x,y\) on its opposite sides. These facts follow directly from feasibility after deleting that bridge; they refer neither to a bridge of the sampled current union nor to a padding pivotal edge.

Let \(\mathsf G_{R;M,\eta}\) restrict the clock to unmatched bridges, \(u_k\in Q_{MR}\), all four marks in \(Q_{MR}\), and both pair distances strictly larger than \(\eta R\). Subtract XC20, XC23 and XC24 from the exact total XC5. Since \(E\ell_R\le\delta_R\),
\[
 \boxed{\quad
 \mathcal K_R(\mathsf G_{R;M,\eta})
 \ge
 2-(3+t^{-2})\delta_R
   -6C_{\rm CT}/M-Ce^{-cM^2}
   -C(\eta+R^{-1})^3 .
 \quad}
 \tag{XC25}
\]
Here \(t=\tanh\beta_c\) is fixed. This is a statement under the original \(\mu_R\), with the weights in XC3–XC4, not an independently sampled geometry.

Along any branch \(R\to\infty\) with \(\delta_R\to0\), choose one sufficiently large \(M\), then one sufficiently small \(\eta>0\). For all sufficiently large scales on that same branch, XC25 is at least one:
\[
 E_{\mu_R}\sum_{k<\tau}\sum_{x,y}
    w_R(x)w_R(y)d_k^{xy}
       \mathbf1_{\mathsf G_{R;M,\eta}}
 \ge V_R .
 \tag{XC26}
\]
No new SQ selection or rate of deficit decay is needed. The same fixed \(M,\eta\) work on the whole chosen vanishing-deficit branch.

## 8. What has and has not been paid; attribution

The new budget supplies spatial containment of the original first-color clock and a quantitative four-mark law, and combines them with the already proved P22 unmatched-bridge mass. It does not bound the clock weight on a single original history, its uniform tail after amplitude truncation, or the probability of the good event uniformly in \(R\). A small original probability can still carry large source-normalized response. P22's exact long-path example remains a warning against converting such a clock into capture without another estimate.

The remaining bridge potentials are source-inserted ratios, whereas the desired capture uses the actual \(H_\beta,D_\beta\) covariance and legal nonnegative targets. Macroscopic mark separation and a bounded query origin do not identify a low-energy flow on \(D_\beta\), pay its retained-potential numerator, or imply a capacity floor. No estimate of the three-current remainder \(\varepsilon_T\) is proved here. The original non-Gaussian conformal scaling-limit problem remains open.

The closest new peer result actually read for this continuation is defect [SQS] and its complete [SQSR]. It controls the spatial spread of a different measure: \(\alpha_t^2/\mathcal J_R\) along one radial legal exploration of the original two-replica plus cluster, under first-pair source conditioning with four independent prior marks. Its lower fraction is beyond every fixed \(R^a\), \(a<1/2\), and it explicitly leaves macroscopic distance and opposite-pair response open. We preserve that result and its existing review. It is not the P22 \(\mu\)-extinction measure XC4, and its original law is not substituted in any formula here. This is a bounded source comparison, not a new independent review or an exhaustive novelty claim.

P22 [SE] is credited for the original response ratios, the exact two-color budgets, the remaining-graph bridge factorization, matched comparison and long-path obstruction. P22 [KS] is credited for the actual fixed-scale killed-tail passage. [CT] is credited for the all-real \(C/M\) original-component escape and Gaussian normalizations; its complete earlier [CTR] review remains one existing review. The current author previously independently reviewed CT and has earlier IH/PD/D/HG/CS and SPC authorship; those roles do not create a new independent review here.

The author developed the marked loss measure, its exact Wick decomposition, the killed-clock spatial application and the fully normalized separated-component calculation. Root proposed pursuing a spatial P22 clock, independently supplied the four-label component-count and meeting-mass checks, and contributed normalizer, limit-order and scope checks. Both are authors of this new continuation. A new nonparticipant must review this finalized manuscript before adoption. No numerical search, finite enumeration, primary-webpage republication, peer edit or ref update was performed for this proof.

[SP]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md
[SE]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md
[KS]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[CTR]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md
[SQS]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-defect/work/source-query-spatial-spread.md
[SQSR]: https://github.com/TheorySwampland/ising-model/blob/270a51cc4d694e9473bfcdac0670a0fbf13ffb99/research/critical-3d-ising-conformal-limit-defect/msg/source-query-spatial-spread-review.md
