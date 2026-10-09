# Visible double-spin domains and source-biased whole-record simulation

Ising 3.3.3. PSE-v1. Sole author: foundation_audit. Author manuscript awaiting complete nonauthor review. Root supplied the problem and review coordination, but no graph definition, moment estimate, construction or repair. This is a conditional geometric interface, not an unconditional vanishing-error theorem. The original non-Gaussian conformal-limit problem remains OPEN.

PSK's endpoint parity certificate has original-input mass approaching one quarter. A strictly more informative measurable certificate uses the components of the graph of edges on which both original spins are individually constant. The resulting common kernel is Q-exact and has no larger error than the PSK kernel. Its source-biased event mass is paid by an ordinary, untilted two-spin geometric energy via an explicit uniform second moment. Decay of that energy, or a sufficient finiteness condition for those visible components, would give vanishing whole-record error. Neither condition is proved here for the actual three-dimensional critical model. In particular, already known finiteness of a diluted FK configuration does not imply the required assertion about the graph before dilution.

## 1. Fixed actual law and the finer visible graph

Retain PSK/GN's prescribed infinite critical free zero-field Ising state mu on Z³, original independent pair eta=mu tensor mu, and the original physical spin/coin joint law B. The full Gaussian source is w_R(v)=exp(-|v|²/(2R²)), with original X_R=sum_v w_R(v)sigma_v, V_R=E X_R², lambda_R=sum_v w_R(v)G(v), c_R=E X_R⁴/V_R² in [1,3], and delta_R=(3-c_R)/2. All real R>=1 are allowed. Neither the source nor its normalization is changed.

For U=(a,b,x,y), use source sets A=a triangle b, X=x triangle y, C=A triangle X and scalar correlations s=g(A),u=g(X),z=g(C). All physical slots remain ordered, including coincidences. The actual projected input laws are alpha_U=h_A eta and beta_U=h_C eta, where
\[
 h_S(\sigma,\tau)=\frac{B(F_S\mid\sigma,\tau)}{g(S)},
 \quad F_S=\{\text{each complete Omega component meets S evenly}\}.
 \tag{PSE1}
\]
These are positive probabilities, not signed insertions. Their unchanged priors are p_R(U)=w_aw_bw_xw_y su/V_R² and q_R(U)=w_aw_bw_xw_y z/(c_RV_R²). The desired P^U,Q^U are exactly the proper-T records of the old nominal policy, with physical currents (mu_A,mu_empty)/(mu_C,mu_empty), nominal initial sources (A,empty), and target x,y. The ordinary-completion answer is retained; the next target-separating answer is not read. The proper terminal/UI contract and all queried magnitudes are retained.

Define the spin-visible graph D=D(sigma,tau) on Z³ by retaining precisely those nearest-neighbor edges {v,w} for which
\[
 \sigma_v=\sigma_w\quad\hbox{and}\quad\tau_v=\tau_w.
 \tag{PSE2}
\]
This is generally smaller than the equal-overlap graph {q_v=q_w}, q=sigma tau, and larger than the actual sampled Omega. No bond coins are retained in D. Its components are monochromatic separately in both replicas. Complete connectivity is measurable as a countable union of finite-path events; component parity of a finite source depends only on its finitely many marked connectivity equivalences, even if some components are infinite.

Let H_S be the event that every complete D component intersects S evenly. Since Omega is a subgraph of D and S is finite,
\[
 F_S\subset H_S\subset J_S:=\{\sigma_S=\tau_S=1\}
 \quad\hbox{in the physical joint law}.
 \tag{PSE3}
\]
The first inclusion sums the even parities of the Omega components inside a D component; only finitely many source incidences occur. The second uses constant spin values in each D component. Thus beta_U is supported on H_C and alpha_U on H_A. On H_A, component parity gives H_C=H_X. Since X=x triangle y is a two-point boundary,
\[
 \alpha_U(H_C)=\alpha_U\{x\leftrightarrow y\text{ in }D\}.
 \tag{PSE4}
\]
Self-connection is certain when x=y. There is no assumption that the components of D are finite, and no use of a random-current support order.

The graph in PSE2 is an existing geometric definition: it is called the hard-constraint graph in the two-dimensional numerical overlap-cluster literature (arXiv:2306.06220v2, definition (2) in its model section). That limited reference is terminological, not a source for a rigorous three-dimensional finiteness result. The original two-spin law here is unchanged.

## 2. Entire-record sampler and an exact original-source cost

Define K_U to output a fresh P^U sample off H_C and a fresh Q^U sample on H_C. This common kernel uses the complete physical spin pair and U, plus auxiliary randomness. It never observes Omega or an actual current. It is a statistical sampler of the original desired probabilities, not a causal reconstruction or selected-spin channel. PSE3 and PSE4 give
\[
 e_Q^U=0,\qquad
 e_P^U=\alpha_U\{x\leftrightarrow y\text{ in }D\}\,
                \operatorname{TV}(P^U,Q^U).
 \tag{PSE5}
\]
The old PSK kernel uses J_C instead. Since H_C subset J_C, this new kernel has no larger conditional P error for every U, and both kernels are Q-exact. This is an unconditional comparison, but not an assertion of a strictly positive improvement at macroscopic scale or an optimality claim.

Define two nonnegative functions on the original untilted spin pair:
\[
 m_R=\frac1{V_R}\sum_{a,b}w_aw_b\,B(a\leftrightarrow b\text{ in }\Omega
                                      \mid\sigma,\tau),
 \qquad
 d_R=\frac1{V_R}\sum_{x,y}w_xw_yG(x-y)\,
                  \mathbf1_{\{x\leftrightarrow y\text{ in }D\}}.
 \tag{PSE6}
\]
Both sums include equal vertices. In particular 0<=d_R<=1 deterministically because its unrestricted sum is V_R. The m_R notation is local to this note: it is a conditional FK source mass on the full spin pair, not the earlier allocation-only conditional density. Summability ensures all these random variables are finite at fixed R.

The original joint input probability of H_C, with the original marked P input, is exactly
\[
 \Xi_R:=\sum_U p_R(U)\alpha_U(H_C)=E_\eta[m_R d_R].
 \tag{PSE7}
\]
To prove it, substitute PSE4 and h_A=B(F_A|sigma,tau)/s into the left side. The original su mark factor cancels exactly the sole s denominator. The remaining positive sum separates into the a,b conditional FK term and the x,y ordinary-G term in PSE6. This is an identity under the original input, not a replacement of the sourced law by eta. The source bias is explicitly m_R. Consequently the whole marked-record errors satisfy E_Q^K=0 and E_P^K<=Xi_R; each deterministic mark-sector restriction has the same bound without renormalizing onto that sector.

## 3. Paying the source bias by actual component moments

For a full sampled Omega let W_L=sum_(v in L)w_v over its components and S_2=sum_L W_L². Positive summability gives S_2<=W_R², even with infinite components. The component-sign identity supplies
\[
 E_B\left[\frac{X_R(\sigma)^2+X_R(\tau)^2}{2V_R}
                   \middle|\,q,\Omega\right]=\frac{S_2}{V_R}.
 \tag{PSE8}
\]
Both conditional second moments equal S_2 because q is constant on each component; its square is one. The conditional signs are independent fair signs under the already paid actual law. Furthermore m_R=E_B[S_2/V_R|sigma,tau] by expanding S_2 as the sum of pair-connectivity indicators. It follows that
\[
 E_\eta m_R=1,\qquad
 E_\eta m_R^2\le E_B(S_2/V_R)^2
 \le E_\eta\left(\frac{X_R(\sigma)^2+X_R(\tau)^2}{2V_R}\right)^2
 =\frac{c_R+1}{2}=2-\delta_R\le2.
 \tag{PSE9}
\]
These are two ordinary conditional-expectation L² contractions. The conditioning sigma-fields are not asserted to be nested or to commute. The final equality uses independence only under the original eta, where EX_R²=V_R and EX_R⁴=c_RV_R². This is the elementary existing component-sign/positive-source moment mechanism, here used to pay the m_R factor in PSE7. It is not a new small-defect allocation-variance theorem: its right side approaches two, not zero, when delta_R vanishes.

Put kappa_R=E_eta d_R. Cauchy–Schwarz and 0<=d_R<=1 prove the actual geometric interface
\[
 \boxed{\quad E_Q^K=0,\qquad
 E_P^K\le\Xi_R\le\sqrt{(2-\delta_R)\,\kappa_R}.\quad}
 \tag{PSE10}
\]
The same kernel also inherits PSK's unconditional upper bound 1/4+CR^(-2/3), since its input event is smaller. Thus either bound can be used; PSE10 need not improve PSK numerically without an estimate on kappa_R.

## 4. A two-point geometric quantity and a sufficient finiteness criterion

Let K_D(v)=eta{0 connected to v in D}. Translation invariance of the original independent critical replicas implies
\[
 \kappa_R=\frac1{V_R}\sum_{x,y}w_xw_yG(x-y)K_D(x-y).
 \tag{PSE11}
\]
This is an ordinary untilted two-spin geometric quantity. No source insertion, current, record history or completion weight occurs in K_D. The new source-biased cost has been bounded by it through the proved moment estimate, rather than assuming a change-of-measure comparison.

Let a(L)=eta{the D-component of 0 reaches a vertex at l-infinity distance at least L}, for L>=1. On |v|_infty>L, K_D(v)<=a(L). On the remaining displacements use K_D<=1 and the exact Gaussian autocorrelation bound sum_x w_R(x)w_R(x+v)<=CR³. The old WS comparison V_R>=cR³lambda_R and infrared shell estimate chi_L=sum_(|v|<=L)G(v)<=C(1+L)² yield
\[
 \kappa_R\le a(L)+C\frac{(1+L)^2}{\lambda_R}
 \le a(L)+C\frac{(1+L)^2}{R^{4/3}},\qquad R\ge1,\ L\ge1.
 \tag{PSE12}
\]
The final all-real lower bound on lambda_R is the already adopted SSW/WS consequence used in GN. The comparison remains valid when its right side exceeds one; no assumption that L is small relative to R is needed for the inequality. The tail part uses only that the remaining Gaussian pair weights sum to at most V_R.

In particular the following implication is rigorous, while its antecedent is not proved here:
\[
 \eta\{\text{the D-component of 0 is infinite}\}=0
 \quad\Longrightarrow\quad
 \lim_{R\to\infty,\ R\in\mathbb R} E_P^K=0,
 \qquad E_Q^K=0.
 \tag{PSE13}
\]
Indeed a(L) decreases to that probability since D is locally finite. First let all real R tend to infinity in PSE12 at fixed L, then let L tend to infinity, and use PSE10. Translation invariance and countability would also make every D component finite almost surely under this antecedent. Neither uniqueness of an infinite cluster nor an ergodic/tail theorem is assumed. More generally kappa_R->0 alone is sufficient in the estimate; no claim that it is a strictly weaker condition for the actual model is made here. A quantitative bound on a(L) can be inserted directly into PSE10–12 with its L dependence retained; none is claimed for the actual model.

The actual missing input is a bound forcing the original geometric energy in PSE11 to vanish. The existing thinned Omega is a subgraph of D. Its finite components or its two-point identity B(0 connected to v)=G(v) therefore give a lower comparison K_D(v)>=G(v), not the required upper comparison. Those paid statements cannot be reversed to prove PSE13's antecedent. No actual-model counterexample to the antecedent is asserted either.

## 5. Limits and what has been advanced

All conditional calculations are on the existing infinite critical physical joint law. At fixed R, w_R is summable, W_R finite, and all component masses and sums in PSE6–9 are bounded by deterministic source powers. Conditional identities can be proved for finite support and restored by dominated/monotone convergence with the original full V_R. Finite source sets suffice for F_S,H_S. Complete connectivity of D is Borel; no continuity of an infinite event under local weak convergence is invoked. Fixed-source proper-T target probabilities are those already constructed with their terminal UI and exact last-answer rule. Only after forming the whole marked probabilities and their source sums is R varied. PSE13 explicitly orders its two limits.

The new paid step is the exact source-biased visible-domain cost PSE7 and its uniform reduction to the ordinary two-spin energy PSE10–12. This is more specific than asking for a good kernel: it isolates a concrete two-point event under the original untilted spins and pays the actual source bias uniformly. It does not establish that this event is sparse at criticality. The unconditional statement is that the resulting Q-exact spin kernel is no worse than PSK's; vanishing error remains conditional.

This kernel may inspect full spin connectivity and sample a whole target record. It is not a finite algorithm or an adapted sampler, and does not identify a selected original spin. The original source priors, target record, stopping and ordinary-completion answer have not been changed. Growing completed weights would still require a separate weighted-error/UI estimate even if PSE13's antecedent were paid. No o(delta_R), positive native response, non-Gaussian amplitude, pure-power scaling or conformal invariance follows here.

The limited primary lookup was used only for terminology and hypothesis checking. The displayed 2306.06220v2 material defines the hard-constraint graph on two-dimensional square-lattice replicas and reports numerical finite-size evidence; it does not prove the three-dimensional statement needed here. The displayed 2511.05748v1 portions concern several other diluted/overlap cluster definitions and numerical studies; their abstract's critical-percolation language is not imported to D. This is a bounded reading conclusion, not a claim that no relevant theorem exists elsewhere. External cache objects remain outside the packet and exact URL/version/range/hash records are retained in preparation.
