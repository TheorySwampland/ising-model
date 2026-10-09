# Positive-field nonlinearity at the original Gaussian amplitude: a research checkpoint

**Unit:** Ising 3.3.2. **Historical formation label:** 95. **Author:** /root/batch93_magnetic. **Date:** 2026-10-09 UTC. **Status at author freeze:** a bounded research checkpoint, not a proposed new theorem batch or an independent review. The original non-Gaussian conformal-limit problem and the homogeneous magnetic bound below remain **OPEN**.

The initial immutable source checkpoint is remote main 075aeab9bfbb1950695337fe09aac18f0d47a174, where the actual publication94 GFR and its complete review have the same bytes as the previously frozen local objects. The current ENTRY was read only through its requested first 42 lines; its entire historical body is not certified here. Before this checkpoint froze, parent identified the later P339 publication d90ad0b5e398312870dc36ba1bd21c15818af628. Its complete batch12 report, SFR main/review and corrected OSG main/review were then read at that immutable commit. This late intake changes the attribution and continuation below; it is not retrospectively assigned to the initial intake. Full root AGENTS.md was read; AGENTS2 was not read. All writes for this checkpoint are confined to the new local intake directory.

The useful outcome is a precise obstruction to zero-field linear thermal compensation, adoption of the already stronger P339 even-ghost result, and a deterministic-box estimate for actual homogeneous-field odd marks. The latter controls their local covariance and box-void probability, but not their meeting with an adaptively selected response component. SFR contains and strengthens the earlier tentative insertion-cost diagnostic, which is not offered as new. Its actual odd-incidence kernel and OSG's marked-source comparison provide the continuation objects. No fixed positive-field reduction needed by GFR is obtained.

## 1. Original objects and the already paid implication

Use the nearest-neighbor Ising model on the original \(\mathbb Z^3\), with exponent \(\beta\sum_{\{x,y\}:x\sim y}\sigma_x\sigma_y+h\sum_x\sigma_x\). Let \(m_\beta(h)\) be its homogeneous positive-field thermodynamic magnetization. The field \(h\) is dimensionless; it is not silently multiplied by a varying inverse temperature.

The source remains the full Gaussian:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_x w_R(x)\sigma_x,\qquad
 W_R=\sum_x w_R(x),\qquad
 C_R=\langle X_R^2\rangle_{\beta_c,0},\qquad
 \lambda_R=\frac{C_R}{W_R}.
\]
All real \(R\) are retained. The inherited original-source estimates are
\[
 W_R\asymp R^3,\qquad C_R\asymp R^3\chi(R),\qquad
 \chi(R)\longrightarrow\infty,\qquad C_R\lesssim R^5 .
\]
Here \(\chi(R)\) is the finite-radius spatial sum of the original zero-field two-point function; it is different from the full subcritical susceptibility \(\chi(\beta)\) used below.
Explicitly, use \(\chi(R)=\sum_{|x|_\infty\le R}G_0(0,x)\) and
\(\delta_R=(3C_R^2-E_{\beta_c,0}X_R^4)/(2C_R^2)\).

For a fixed \(u\ge2\), set \(h_R=u/\sqrt{C_R}\) and
\[
 E_R(u)=\frac{m_{\beta_c}(h_R)}{h_R\lambda_R}.
\]
GFR already proves a positive source-shape subtraction from this homogeneous comparator. In particular, with its already fixed constant \(c_*>0\) and
\[
 \varepsilon(u)=\frac{c_*}{32u^4},\qquad A=1+\varepsilon(u),
\]
where GFR's explicit constants ensure \(0<\varepsilon(u)<1\), an actual all-real-\(R\) tail bound \(E_R(u)\le A\) implies the original Binder lower bound
\[
 \delta_R\ge \frac{3\varepsilon(u)}{u^2(1-\varepsilon(u))}>0.
\]
No such tail bound is proved in this checkpoint. GFR has no H or exponent-existence premise. Its conditional conclusion must not be confused with the differently scoped H/IP-H statements in other current arguments. Bounded \(E_R(u)\) alone also does not yield a contradiction to Binder collapse: GFR gives a definite excess above one in that case, and no unconditional reverse susceptibility growth is available from its sliding upper-ratio inequality.

## 2. Why zero-field thermal linearization cannot close

Fix \(0\le\beta<\beta_c\). Write
\[
 Q_\beta(h)=\frac{m_\beta(h)}h,\qquad
 \chi(\beta)=\sum_x\langle\sigma_0\sigma_x\rangle_{\beta,0}<\infty,\qquad
 D=6(\beta_c-\beta).
\]
The row budget \(D\) counts the six neighbors of one cubic-lattice site; the Hamiltonian counts each unordered edge once.

The already proved finite GHS barrier in MCF, applied from the actual coupling \(\beta\) to the actual coupling \(\beta_c\), gives
\[
 m_{\beta_c}(h)
 \le \frac{m_\beta(h)}{1-DQ_\beta(h)}
 \quad\hbox{whenever } DQ_\beta(h)<1.                         \tag{1}
\]
This use does not assume a covariance ordering in the coupling parameter. In each finite containing graph, all site means at the base coupling are bounded by the same thermodynamic \(m_\beta(v)\). The finite scalar barrier applies with row budget at most \(D\). Exhaust the containing graph at fixed \(\beta,h>0\) to obtain (1).

Finite nonnegative-field GHS concavity gives
\[
 m_{\Lambda,\beta}(h)\le
 h\sum_{x\in\Lambda}\langle\sigma_0\sigma_x\rangle_{\Lambda,\beta,0}
 \le h\chi(\beta).
\]
Taking the free exhaustion at fixed \(h\) yields \(Q_\beta(h)\le\chi(\beta)\). Conversely, the fixed finite-box derivative comparison used in the next paragraph and then increasing those boxes gives \(\liminf_{h\downarrow0}Q_\beta(h)\ge\chi(\beta)\). Thus \(Q_\beta(h)\to\chi(\beta)\) at zero by a sandwich, without an infinite derivative interchange. The tempting substitution in (1) would work if \(D\chi(\beta)<1\). But that strict inequality is impossible for this actual critical endpoint.

Indeed, if it held, (1) would imply, for every \(h>0\),
\[
 \frac{m_{\beta_c}(h)}h
 \le \frac{\chi(\beta)}{1-D\chi(\beta)}<\infty.                \tag{2}
\]
For each fixed finite box \(\Lambda\ni0\), positive-field monotonicity gives
\(m_{\beta_c}(h)\ge m_{\Lambda,\beta_c}(h)\). Finite analyticity and spin-flip symmetry at zero field give
\[
 \liminf_{h\downarrow0}\frac{m_{\beta_c}(h)}h
 \ge \sum_{x\in\Lambda}
       \langle\sigma_0\sigma_x\rangle_{\Lambda,\beta_c,0}.
\]
Now enlarge \(\Lambda\). The right side tends to infinity by monotone convergence to the original critical correlations and their divergent susceptibility. This contradicts (2). Thus
\[
                 6(\beta_c-\beta)\chi(\beta)\ge1
                 \qquad(0\le\beta<\beta_c).                 \tag{3}
\]

This is a diagnostic consequence of the existing MCF barrier and actual criticality. It is not a new non-Gaussian theorem. In particular, improving constants in a *zero-field linear* susceptibility estimate cannot by itself certify the strict denominator in (1). The limiting statement above uses fixed finite-box derivatives followed by exhaustion; it does not interchange an infinite-volume derivative with a limit.

The general variational MCF barrier \(v-Dm_\beta(v)\ge h\) is not contradicted. At zero its linear slope is \(1-D\chi(\beta)\le0\), so its useful positive value must come from the actual nonlinear fall of \(m_\beta(v)/v\), not that linearization.

## 3. One definite unpaid positive-field quantity

Fix \(s>0\), in addition to the fixed \(u\ge2\). For all sufficiently large real \(R\), \(\lambda_R\to\infty\) makes
\[
 \beta_R=\beta_c-\frac{s}{6\lambda_R}>0,\qquad
 q_R(s,u)=\frac{m_{\beta_R}(h_R)}{h_R\lambda_R}               \tag{4}
\]
well defined. This is a response of the original nearest-neighbor coupling family. It is not a radial proxy, a substituted source variance or a power-law ansatz.

Equation (1) now says
\[
 E_R(u)\le\frac{q_R(s,u)}{1-sq_R(s,u)}
 \quad\hbox{if }sq_R(s,u)<1.                                 \tag{5}
\]
Therefore the single concrete estimate
\[
 \boxed{\quad
 q_R(s,u)\le\frac{A}{1+sA}
 \quad\hbox{for every sufficiently large real }R
 \quad}                                                     \tag{6}
\]
would pay GFR's homogeneous premise. Its denominator is automatically strict, since \(sA/(1+sA)<1\). Substitution into (5) gives \(E_R(u)\le A\), and then Section 1's original Binder bound. This is only a sufficient continuation target, not a claimed equivalence or an established estimate.

The demanded nonlinear reduction has a fixed size. By (3), the zero-field comparator at the same \(\beta_R\) obeys
\[
 \frac{\chi(\beta_R)}{\lambda_R}\ge\frac1s.
\]
Consequently (6) would require at least
\[
 \chi(\beta_R)-Q_{\beta_R}(h_R)
 \ge \frac{\lambda_R}{s(1+sA)},\qquad
 \frac{Q_{\beta_R}(h_R)}{\chi(\beta_R)}
 \le\frac{sA}{1+sA}<1.                                      \tag{7}
\]
The first lower bound uses only the minimal possible zero-field value; the required absolute drop is larger when \(\chi(\beta_R)/\lambda_R\) is larger. No upper estimate for \(q_R(s,u)\) meeting (6) has been obtained. Writing (6) does not count as paying it.

The order of limits remains finite-graph comparison, exhaustion at each fixed \(R,\beta_R,h_R>0\), and then \(R\to\infty\). No thermal exponent, existence of \(\eta\), pure-power normalization, H, IP-H or near-critical finite-size scaling assumption is inserted into (3)–(7).

## 4. Late P339 input supersedes the tentative even-ghost diagnostic

Ott's primary positive-field paper fixes \(h>0\) for its asymptotic theorem. Its Theorem 1.2 and Lemma 3.2 give the factor \(\cosh(h)^{-d(0,x)}\), with the untruncated two-point function at that field as prefactor. Appendix A.1 conditions edge counts on parity. For an even-required ghost edge, the conditional zero-count probability is \(1/\cosh(h)\).

The first draft of this checkpoint noted that, at \(h=h_R\) and distances \(n\asymp KR\),
\[
 0\le n\log\cosh(h_R)\lesssim_K \frac{u^2R}{C_R}
 \longrightarrow0.                                        \tag{8}
\]
Even one factor for every vertex of a fixed \(KR\) box, in any fixed number \(a\) of current copies, has total cost at most
\[
 a|\Lambda_{\lceil KR\rceil}|\log\cosh(h_R)
 \lesssim_{a,K} \frac{u^2R^3}{C_R}
 \asymp_{a,K}\frac{u^2}{\chi(R)}
 \longrightarrow0.                                        \tag{9}
\]
These evaluate only the universal even-count estimate. They do not assert that the actual avoidance probability tends to one, or exclude forced odd counts and collective correlations.

The later full reading of P339 SFR shows that (8)–(9) are already included in its SFR22–SFR28, with a stronger actual-law statement. Write \(G_b(x,y)=E_b(\sigma_x\sigma_y)\) and \(\Gamma_b(x,y)=G_b(x,y)-E_b\sigma_xE_b\sigma_y\). On each finite graph at the actual nonnegative field \(b\), its exact formula is
\[
 \Gamma_b(x,y)=G_b(x,y)
 E_{\mathbb R_b^{\varnothing,B_{xy}}}
 \left[1_{\mathcal A_{xy}}
       e^{-2\sum_{z\in C_x}\log\cosh b_z}\right].
\]
Here \(B_{xy}=\{x\}\triangle\{y\}\), \(C_x\) is the union component of two actual physical currents, and \(\mathcal A_{xy}\) says that it avoids both forced odd ghost sets. The physical current law keeps
\[
 \mathbb R_b^B(n)=
 \frac{w_J(n)\prod_{z\in\partial_E n\triangle B}\tanh b_z}
      {Q_B(b)}.
\]
Both source-dependent normalizers remain. With
\(\Gamma_b^{\rm odd}(x,y)=G_b(x,y)
 \mathbb R_b^{\varnothing,B_{xy}}(\mathcal A_{xy})\),
SFR proves the relative inequality
\[
 0\le\Gamma_b^{\rm odd}-\Gamma_b
 \le (e^{D(b)}-1)\Gamma_b,\qquad
 D(b)=2\sum_z\log\cosh b_z\le\sum_zb_z^2.
\]
This is an entrywise statement, not a PSD assertion or a covariance ordering under changed couplings. For the full Gaussian shape, SFR23–SFR30 give the actual finite graphical approximation with
\[
 D(b)\le t^2\frac{\sum_xw_R(x)^2}{C_R}
       =O(t^2/\chi(R)),
\]
uniformly in outer graph and observation points, throughout \(T_R^2=o(\chi(R))\). Its complete-source passage concerns the physical tilted variance and suitable finite graphical approximants; it does not invent an independent infinite odd-kernel law.

Thus the even sector is already paid at a stronger level than the tentative diagnostic here. The unresolved collective loss belongs to the retained odd constraint. For a homogeneous field on an entire finite patch the error instead includes its actual volume; the analogous total square sum is infinite on the full infinite lattice. That scope prevents this finite-source estimate from automatically bounding \(q_R(s,u)\).

The complete corrected OSG main and review separately pay repeated-occupation removal and the source-count comparison. Its OSG28c identifies the original moment-weighted source list and its physical current in a fixed even-count sector, with error \(q(b)/\mathbb Q_b(J=2k)\). Uniform activity requires fixed \(k,t>0\) and \(0<v_-\le v\le v_+<\infty\). The complete physical-current comparison remains finite-graph; the infinite extensions concern source/count marginals and spin moments. OSG26 ties the odd half-count's non-Poisson distance to the original fourth defect, plus the already vanishing square-sum error. It does not prove a fixed non-Poisson distance.

This adoption changes the useful work to do: retain SFR's actual odd-incidence kernel when estimating the positive-field response. At finite volume, magnetization is the integral of the origin covariance row over the applied field, and SFR supplies an upper kernel for that row without deleting odd incidences. A uniform estimate on that retained collective quantity strong enough for (6) would be useful. Repeating the even-sector budget, or replacing its odd points by independent spatial marks from OSG's count representation, would not pay (6).

## 5. A deterministic-box odd-activity estimate, and the missing random-component hit

OSG29 already bounds odd-source intensity in deterministic regions from above. Its complete main and review do not state the exact distinct-site odd-indicator covariance below or the resulting deterministic-box variance and void estimates. This section uses the same canonical one-ghost-edge convention and actual factorial law. It supplies a local activity estimate; it does not assert a positive non-Poisson margin.

### 5.1 Finite graph: an exact local formula

In an arbitrary finite free ferromagnetic graph at a homogeneous exponent field \(h>0\), take one actual augmented sourceless current. Let \(I_x\) indicate that its ghost number at \(x\) is odd. Put
\[
 a_h=\sinh h\cosh h,\qquad c_h=\sinh^2h,\qquad
 p_x=E I_x,\qquad m_x=E_h\sigma_x .
\]
For any finite set \(T\) of distinct sites, sum the ghost series with its count required odd at each site of \(T\). Relative to the full spin tilt this gives
\[
 E\prod_{x\in T}I_x
 =E_h\prod_{x\in T}
       \bigl(\sinh h\,\sigma_x e^{-h\sigma_x}\bigr)
 =E_h\prod_{x\in T}(a_h\sigma_x-c_h).                       \tag{10}
\]
The signed factors on the last side are an algebraic identity for moments, not conditional probabilities given the spins. The first equality follows directly by replacing \(e^{h\sigma_x}\) by its odd part \(\sigma_x\sinh h\) in the finite spin/current expansion. Physical couplings and the complete field normalizer are unchanged.

Taking one and two distinct sites yields
\[
 p_x=a_hm_x-c_h=a_h(m_x-\tanh h),\qquad
 \operatorname{Cov}(I_x,I_y)=a_h^2\Gamma_h(x,y)
       \quad(x\ne y).                                     \tag{11}
\]
The diagonal is instead \(p_x(1-p_x)\). Neither a diagonal equality nor FKG for all odd-mark events follows from (11).

For a deterministic site set \(S\), write \(N_S=\sum_{x\in S}I_x\). Entrywise nonnegative spin covariance gives
\[
 \operatorname{Var}N_S
 =\sum_{x\in S}p_x(1-p_x)
       +a_h^2\sum_{\substack{x,y\in S\\x\ne y}}\Gamma_h(x,y)
 \le\sum_{x\in S}p_x+
       \frac{a_h^2}{h}\sum_{x\in S}m_x .                  \tag{12}
\]
Indeed finite GHS makes \(h\mapsto m_x(h)\) concave with \(m_x(0)=0\), so its homogeneous-field derivative satisfies
\(\sum_{y\in H}\Gamma_h(x,y)=m_x'(h)\le m_x(h)/h\).
Every derivative in this argument is finite-dimensional. Formula (12) is uniform in the containing graph.

### 5.2 Fixed-parameter local odd marginals in the infinite lattice

Fix \(\beta\ge0\), \(h>0\), and the finite observation set \(S\) before exhausting finite free boxes. Positive-field uniqueness gives convergence of each spin moment on \(S\). Formula (10) gives convergence of every moment of its binary odd indicators; finite inclusion-exclusion then gives their full joint law on \(S\). Denote these limiting local marginals by \(\mathbb P^{\rm odd}_{\beta,h}\). This notation requires no limiting physical current, no infinite ghost-count total and no disintegration over an infinite current component.

Translation invariance makes
\[
 p_{\beta,h}=a_hm_\beta(h)-c_h,\qquad
 E^{\rm odd}_{\beta,h}N_S=|S|p_{\beta,h},\qquad
 \operatorname{Var}^{\rm odd}_{\beta,h}N_S
 \le |S|\left(p_{\beta,h}
                    +a_h^2\frac{m_\beta(h)}h\right).       \tag{13}
\]
This limit uses only finitely many local odd moments. The summation over all spin sites was already eliminated by the finite concavity bound, so there is no infinite susceptibility derivative interchange.

Set \(A_0=\sinh(2)/2\) and \(C_0=1+2A_0^2\). For \(0<h\le1\), convexity of \(\sinh(2h)\) gives \(h\le a_h\le A_0h\), and \(\tanh h\le h\). If \(m_\beta(h)\ge2h\), then
\[
 p_{\beta,h}\ge \tfrac12hm_\beta(h),\qquad
 \operatorname{Var}^{\rm odd}_{\beta,h}N_S
 \le C_0E^{\rm odd}_{\beta,h}N_S .
\]
Chebyshev therefore proves the actual deterministic-set bound
\[
 \mathbb P^{\rm odd}_{\beta,h}(N_S=0)
 \le \min\left\{1,\,
        \frac{2C_0}{|S|h\,m_\beta(h)}\right\}
 \quad(0<|S|<\infty).                                    \tag{14}
\]
The magnetization condition is explicit here. A small square-sum source budget or a count factorization alone would not have given it.

### 5.3 The required activity premise is paid at \(\beta_R,h_R\)

For (4), the actual comparison (5) yields, unconditionally,
\[
 q_R(s,u)\ge\frac{E_R(u)}{1+sE_R(u)}.
\]
If \(sq_R<1\), this follows by multiplying (5) by its positive denominator and rearranging. If \(sq_R\ge1\), it follows directly from
\(q_R\ge1/s>E_R/(1+sE_R)\). Thus no strict-denominator hypothesis is being assumed in this lower comparison.

The original source has \(0\le\delta_R\le1\): its fourth moment lies between \(C_R^2\) by Cauchy–Schwarz and \(3C_R^2\) by the finite Wick bound followed by the fixed-source limit. GFR26's inherited Jensen response lower bound and homogeneous domination give
\[
 E_R(u)\ge\frac1{1+\delta_Ru^2/3}
          \ge\frac1{1+u^2/3},\qquad
 q_R(s,u)\ge\frac1{1+s+u^2/3}.                            \tag{15}
\]
This is a consequence of existing magnetic comparisons, not a new upper response. Because \(\lambda_R\to\infty\), (15) makes
\(m_{\beta_R}(h_R)/h_R=\lambda_Rq_R(s,u)\to\infty\).
Also \(h_R\to0\). Hence the hypotheses of (14) hold for every sufficiently large real \(R\), at each fixed \(s>0,u\ge2\).

Let \(S_{K,R}=\{x:|x|_\infty\le\lfloor KR\rfloor\}\), with fixed \(K\ge1\). The exact identity
\(h_Rm_{\beta_R}(h_R)=u^2q_R(s,u)/W_R\)
and \(W_R\le C_W R^3\), \(|S_{K,R}|\ge K^3R^3\) for \(R\ge1\), give
\[
 \boxed{\quad
 \mathbb P^{\rm odd}_{\beta_R,h_R}
       (N_{S_{K,R}}=0)
 \le \min\left\{1,\,
       \frac{2C_0C_W}{K^3u^2q_R(s,u)}\right\}
 \le \min\left\{1,\,
       \frac{2C_0C_W(1+s+u^2/3)}{K^3u^2}\right\}.
 \quad}                                                   \tag{16}
\]
In particular, at a sufficiently large fixed \(K\), this actual odd-mark experiment has a uniformly positive probability of finding a mark in the deterministic source-scale box. The bound holds on an all-real-\(R\) tail, and it improves as \(K\) increases after \(s,u\) are fixed. No exponent-existence assumption was used. The construction order is finite graph, fixed \(\beta,h,S\) local-marginal exhaustion, substitution of each fixed \(R\), and finally the all-real scale statement.

### 5.4 What this does not pay

Equation (16) concerns the sourceless current's local odd marginal and a deterministic set. SFR's loss instead uses the component \(C_x\) under the product of an actual sourceless physical-current law and an actual \(B_{xy}\)-sourced physical-current law. That component depends on the odd sets themselves. Its avoidance event also keeps both source-dependent normalizers. A mark somewhere in \(S_{K,R}\) need not belong to \(C_x\). Conditioning on a realized \(C_x\), changing the second current's source law, or treating odd positions as independent would not preserve (12)–(16).

The missing spatial estimate is therefore a lower control of the event that these actual odd marks meet the actual response component, with enough weight in the origin covariance row and the field integral to reduce (4) below (6). This has not been obtained. The deterministic-box activity is stronger information than an unestimated mark count, but it is not the required adaptive-component intersection, not a non-Poisson margin and not a decrease of \(q_R(s,u)\). The ordinary finite identity integrating the covariance row remains valid; no new estimate for that integral is claimed.

## 6. Primary-source boundaries checked for this attempt

**AF86.** Its loop-corrected magnetic inequalities use the untruncated *zero-field* bubble \(B_0(\beta)\) at the same temperature. Positive \(h\) does not change that named input into a finite positive-field bubble. Its power-divergence case \(B_0\lesssim t^{-\zeta}\) supplies the stated magnetic upper result only for \(\zeta<1/3\); the displayed nearest-neighbor infrared estimate has \(\zeta=(4-d)/(d-2)\). In \(d=3\) this is outside that range. The integration discussion, its cancellation restriction and the zero-field convention were read directly. No replacement by a local or positive-field bubble is justified here.

**Duminil-Copin–Panis.** Theorem 1.8 and its complete short proof explicitly give \(B(\beta_c)=\infty\) for \(d=3,4\), without an exponent hypothesis. Theorem 1.5's conclusion \(\eta\le1/2\) expressly assumes that \(\eta\) exists. These are different statements. Neither supplies a magnetic upper estimate in (6).

**EGPS v2.** The complete magnetic subsection, the warm-up boundary-upper subsection and the three-dimensional subsection were read. Theorem 2.21 gives the magnetic upper bound in \(d\ge4\); the subsequent upper-bound method calls that input. The \(d=3\) subsection assumes existence of \(\eta\) and proves a lower bound on an FK one-arm probability. It does not remove the magnetic premise. MCF already recorded a bounded reading of the earlier v1; the v2 check here is a version/scope check, not a newly discovered theorem.

An actual equation-of-state upper bound with the matching source scaling could supply (6) or the direct GFR premise. Assuming it would not be a deduction from susceptibility growth alone. The previously read MC manuscript already records the matching-power diagnostic and the remaining plus-boundary amplitude; those reductions are credited there and are not republished as new results.

## 7. Reading, attribution and disposition

The complete current MC main and its complete review were freshly read. The complete MCF main and complete review were freshly reread locally and then matched byte-for-byte to independent remote fetches at the immutable checkpoint. The complete GFR main was reread and both its main and full review were fetched and matched to their frozen originals; the prior complete personal reading of the GFR review is retained, not relabelled as a new post-intake reading. Its author-side acceptance was already separate from its nonauthor review. HVB's complete earlier personal reading is retained; selected lines were reread for orientation, and its existing necessary variance budgets are not new results here.

The author of this checkpoint is a GFR author; parent contributed to that ancestor and supplied the present research assignment and source coordination. The formulas and proofs in Sections 5.1–5.3, including removal of the provisional high-response premise, were derived by this author; parent supplied no formula, proof or repair for them before freeze. MCF's recorded author is the historical actor /root/batch90_magnetic; a matching task-name suffix is not an identity proof and does not create an additional present authorship or review vote. Parent's direction, publication receipt and late P339 discovery are not independent proof reviews. P339 SFR is authored by patch_response and reviewed by its root / Lacia; OSG is authored by that root and reviewed by multi_terminal. Their four complete mathematical bodies were read here, but their reading of older sources or rendered primary pages is not transferred to this author. Other-unit MC and all primary sources remain separately credited. No new independent PASS is claimed for this checkpoint.

The accompanying source/actor ledger states exact local and remote identities, actual complete versus bounded reading, failed versioned-PDF and screenshot attempts, and the limits of the literature check. The complete papers behind the selected primary passages were not recursively reviewed. No claim of exhaustive literature absence or priority is made.

The next magnetic task is to estimate the actual quantity (4) strongly enough for (6), using a positive-field collective-current argument that retains the dependencies just identified. The deterministic-box bound (16) removes a mark-activity premise from that possible route, but leaves the component-hit estimate unpaid. Neither the original homogeneous threshold nor a Binder floor nor the original conformal-limit goal has been solved. This is an author research checkpoint requiring whatever complete review is assigned before adoption; it is not offered as another theorem batch.

## Direct references

- Own GFR and complete review, immutable publication94 copies: source/GFR.md and source/GFR-review.md.
- Own MCF and complete review: source/MCF.md and source/MCF-review.md.
- P336 MC and complete review: source/MC.md and source/MC-review.md.
- P339 SFR and complete review, immutable d90ad0b5e398312870dc36ba1bd21c15818af628: source/P339-SFR.md and source/P339-SFR-review.md.
- P339 corrected OSG and complete review, same immutable commit: source/P339-OSG.md and source/P339-OSG-review.md.
- Michael Aizenman and Roberto Fernández, *On the critical behavior of the magnetization in high-dimensional Ising models*, Journal of Statistical Physics 44 (1986), 393–454: https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf.
- Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, arXiv:2404.05700v2: https://arxiv.org/html/2404.05700v2.
- Sébastien Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, actual PDF arXiv:1810.06869v2, 26 June 2019: https://arxiv.org/pdf/1810.06869.
- Diederik van Engelenburg, Christophe Garban, Romain Panis and Franco Severo, *One-arm exponents of the high-dimensional Ising model*, arXiv:2510.23423v2, 16 December 2025: https://arxiv.org/html/2510.23423v2.
