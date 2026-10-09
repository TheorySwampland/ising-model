# Original-clock hazard and two scale-coverage checkpoints

Ising 3.3.4. Author: /root/audit_native. Frozen author candidate for a separate complete nonauthor review; the original research objective remains OPEN. This is a bounded analytical checkpoint, not a new vanishing estimate for the prescribed early clock.

The three assertions are an exact common-alive weighted first-hit reduction, an actual fixed-H incompatibility of a crude source-square rate condition, and loss of initial-mark coverage for APC's present deterministic separated windows at natural-clock depths. FD owns the common-prefix/first-hit mechanism; LC its existing clock application; RUI the Gaussian comparisons and already proved subcubic root moments; the old scale-transfer note the cluster-deletion/Jensen seed. Native formed the combinations and checked the actual measures below. Root requested further research and precise scope; it supplied no new formula or proof step here. Existing authors and reviews are not counted again. All earlier objects remain unchanged.

## 1. Actual laws and a dual common-alive weight

Use the homogeneous critical free zero-field nearest-neighbor model on \(\mathbb Z^3\). At every real \(R\ge1\), let
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=E X_R^2,\quad W_R=\sum_z w_R(z),\quad
 \lambda_R=E(X_R\sigma_0),\quad c_R=E X_R^4/V_R^2=3-2\delta_R\in[1,3].
 \tag{HC1}
\]
The original \(P_R\) draws generating marks with \(w_aw_bG_{ab}/V_R\), currents with sources \((ab,\varnothing)\), and independent targets with \(w_xw_yG_{xy}/V_R\). The proper \(Q_R\) has four-mark prior \(w_aw_bw_xw_yg(abxy)/(c_RV_R^2)\), currents with sources \((abxy,\varnothing)\), and the same nominal policy initialized with \((ab,\varnothing)\). The notation \(abxy\) means symmetric difference only in source sets; all four ordered physical insertions remain.

Keep exactly LC's actual common pre-separation/completion stop \(T\), the permitted common observed \(\nu\le T\), and the two-colour prefix field \(\mathcal F_k^T\). Actual residual sources need not remain pairs and the second source is not reset. The established proper stopped density of \(N_1=c_RQ_R\) against \(P_R\) is
\[
 \mathcal R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
                  {G_{xy}g_{H_k}(S_{1,k})},\qquad \xi=\mathcal R_0 .
 \tag{HC2}
\]
It is the conditional expectation of its integrable terminal density, as inherited from LC3/FD1, not merely a locally computed martingale.

For an initial mark event \(A\), FD's common-alive weight starts at \(L_0=1_A\xi\), obeys \(L_{k+1}=L_k\min(1,q_k(\eta_k)/p_k(\eta_k))\) on \(k<\nu\), and is constant after \(\nu\). Here \(p_k,q_k\) are the supported joint answer kernels, whose second-colour factor is common. Thus
\[
 0\le L_k\le1_A\min(\xi,\mathcal R_{k\wedge\nu}),\qquad
 \theta_k:=\frac{L_k}{\mathcal R_{k\wedge\nu}},\qquad
 \theta_{k+1}=\theta_k\min(1,p_k(\eta_k)/q_k(\eta_k))
 \quad(k<\nu).
 \tag{HC3}
\]
The last equality is under the genuine \(Q_R\) supported prefix law. Set the ratio to zero on irrelevant zero-density prefixes. Before the inherited common stop the supported source probabilities are positive; if a zero common branch is included in a padded representation, its alive weight remains zero. Consequently \(0\le\theta_{k+1}\le\theta_k\le1\) and \(\theta_0=1_A\). Both the numerator and density in HC3 are stopped at \(\nu\).

For any observed stopping time \(\sigma\) and nonnegative \(\mathcal F_\sigma^T\)-measurable \(F_\sigma\), the disjoint finite events \(\{\sigma=k<\nu\}\) and the fixed-prefix density give
\[
 E_{P_R}[L_\sigma F_\sigma;\sigma<\nu]
   =c_R E_{Q_R}[\theta_\sigma F_\sigma;\sigma<\nu].
 \tag{HC4}
\]
Tonelli proves this without \(E\nu<\infty\) or a new optional-stopping uniform-integrability claim. The bounded instances below are finite.

## 2. A precise sufficient high-hazard input

Write \(v_k=\operatorname{TV}(p_k,q_k)\), \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\), and let \(z_k\) be the actual query origin. The clock is the pre-answer quantity
\[
 \mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j).
\]
Let \(0\le b_k\le1\) be predictable. The intended score is the original GN/CE
\[
 b_k=1_{\mathcal E_k}\chi_k,\qquad
 \chi_k=1-\frac{g_{H_k}(S_{1,k})G_{H_k}(x,y)}
                    {g_{H_k}(S_{1,k}\triangle xy)}\in[0,1],
\]
with any allowed predictable retained mask. Its auxiliary vacuum-current interpretation does not change either actual remaining current law.

For \(\epsilon>0,h\ge0\), define
\[
 \mathfrak h_k=\frac{\lambda_Rv_kb_k}{w_R(z_k)},\qquad
 \sigma_{\epsilon,h}=\inf\{k<\nu:\mathcal A_k\le h,\ 
                                      \mathfrak h_k>\epsilon\}.
 \tag{HC5}
\]
Use \(\inf\varnothing=\infty\). Gaussian weights are positive. Every decision in HC5 is pre-answer measurable; equality in the clock threshold belongs to the early sector.

**Weighted first-hit bound.** With \(\sigma=\sigma_{\epsilon,h}\),
\[
 \boxed{\quad
 I_R^{\le h}(b):=E_{P_R}\sum_kd_kb_k1_{\{\mathcal A_k\le h\}}
 \le \frac{c_R\epsilon(h+1)}{\lambda_R}
       +c_R E_{Q_R}[\theta_\sigma;\sigma<\nu].
 \quad} \tag{HC6}
\]
For the low-hazard terms, conditional expectation gives
\(E[d_kb_k\mid\mathcal F_k^T]=1_{\{k<\nu\}}L_kv_kb_k
 \le\epsilon L_kw_R(z_k)/\lambda_R\).
Change measure at each fixed prefix and use \(\theta_k\le1\). Pathwise, the sum of increments whose pre-clock is at most \(h\) is at most \(h+1\), because every increment lies in \((0,1]\). The final overshooting increment is retained. If an infinite sequence had total clock at most \(h\), the same bound would hold; actual \(T\) is finite under the inherited laws.

Every high-hazard term is at or after \(\sigma\). On the original \(P_R\) record, its sum is bounded by \(\sum_{k\ge\sigma}d_k\le L_\sigma\). HC4 now gives the other term. A bounded future completed-record multiplier may first be discarded pathwise in \(P_R\); that future multiplier is not transferred to \(Q_R\).

In particular, for any specified sequence \(R_n\to\infty\), the following is sufficient for early payment at every fixed \(L>0\):
\[
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
 E_{Q_{R_n}}\!\left[\theta_{\sigma_{\epsilon,L\lambda_{R_n}}};
                 \sigma_{\epsilon,L\lambda_{R_n}}<\nu\right]=0.
 \tag{HC7}
\]
Indeed HC6 gives \(3\epsilon(L+1/\lambda_{R_n})\) for the other term, and \(\lambda_R\ge1\). A desired deficit-collapse or fixed-H condition must be explicitly imposed on that same sequence; none is inferred. HC7 is a sufficient input, not proved here or claimed equivalent to the desired cost. It is weaker than demanding the corresponding unweighted proper-\(Q_R\) first-hit probability vanish. Once HC7 is proved, LC's already paid late-clock bound can be combined with it. Root-mass moments do not by themselves establish HC7.

## 3. The actual source-square consequence and its rate obstruction

Keep FD13's original prospective source observable
\[
 Z_k=\max_{\eta\ {\rm feasible}}
          g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k).
\]
Its already proved FD14b budget is
\[
 E_{P_R}\sum_{k<\nu}L_kv_kZ_k^2
       \le C_t\ell_R\le C_t\delta_R,\qquad
 C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c.
 \tag{HC8}
\]
Forced nonseparating answers have \(v_k=0\), and the separating answer is not read. At \(\sigma=\sigma_{\epsilon,h}<\nu\), HC5 and \(b_\sigma\le1\) imply \(w_R(z_\sigma)<\lambda_Rv_\sigma b_\sigma/\epsilon\). Hence, by HC4 and the nonnegative HC8 sum,
\[
 \boxed{\quad
 c_R E_{Q_R}[\theta_\sigma Z_\sigma^2w_R(z_\sigma);\sigma<\nu]
 \le C_t\lambda_R\delta_R/\epsilon.
 \quad} \tag{HC9}
\]
This keeps the real first-hit law and source weight. For deterministic \(0<\alpha,\kappa\le1\), it yields
\[
 c_R E_{Q_R}[\theta_\sigma;\sigma<\nu,\
                 w_R(z_\sigma)\ge\alpha,\ Z_\sigma\ge\kappa]
 \le \frac{C_t\delta_R\lambda_R}{\epsilon\alpha\kappa^2}.
 \tag{HC10}
\]
The remaining weak-source and small-origin-weight first-hit sectors are unpaid.

There is an actual-model obstruction to a common proposed rate branch. The old scale-transfer §3 proves, by source-cluster deletion, switching, GKS and weighted Jensen,
\[
 \delta_R\ge V_R/W_R^2.
\]
RUI7–9 give constants \(c_0,C_1>0\), uniform in real \(R\ge1\),
\[
 V_R\ge c_0R^3\lambda_R,\quad W_R\le C_1R^3,\quad
 \lambda_R\ge R^{3/2}/A_0\quad(R\in\mathcal H_{A_0}).
\]
Here \(A_0\) is one fixed finite envelope constant. The maximal family is exactly the existing pointwise condition
\(G(d)\le A_0\lambda_RR^{-3/2}(1+|d|_\infty)^{-3/2}\) for
\(|d|_\infty\le R\), and \(G(d)\le A_0\lambda_RR^{-3}\) outside. The last displayed bound is just that condition at \(d=0\), where \(G(0)=1\). Therefore
\[
 \boxed{\qquad
 \delta_R\lambda_R\ge
       \frac{c_0}{C_1^2}\frac{\lambda_R^2}{R^3}
       \ge\frac{c_0}{C_1^2A_0^2}>0
       \quad(R\in\mathcal H_{A_0}).
 \qquad} \tag{HC11}
\]
This also holds along any hypothetical collapse sequence in that fixed family. The family may be empty; no intersection with an arbitrary bad sequence is asserted.

Consequently the proposed condition \(\delta_R\lambda_R\to0\) on fixed \(\mathcal H_{A_0}\) is empty. More strongly, for fixed \(L>0\), the two numerical terms obtained by combining HC6 with HC10 cannot jointly tend to zero for any choices of \(\epsilon>0\) and \(\alpha,\kappa\le1\): their sum is at least
\[
 2\sqrt{\,L C_t c_0/(C_1^2A_0^2)\,}.
\]
This is only a statement about that upper-bound certificate, by the arithmetic-geometric mean inequality; any unestimated bad sectors would add nonnegative terms. It is NOT a lower bound on the actual cost or first-hit mass, nor a counterexample to early payment. The old NCS seed incompatibility remains prior work; HC11 is its recalculated implication for this different first-hit conversion.

## 4. Deterministic APC windows cannot directly cover natural-clock depth

Retain the actual finite initial measure
\[
 \Gamma_R(a,b,x,y)=
      \frac{w_aw_bw_xw_y\,g(abxy)}{V_R^2},\qquad \Gamma_R(1)=c_R .
\]
For integer \(M\ge1\), set \(Q_{MR}=\{z:|z|_\infty\le MR\}\) and
\[
 \tau_M=e^{3/2}\sum_{|j|_\infty\ge M}
       \sup_{u\in j+[0,1)^3}e^{-|u|^2/2}\longrightarrow0.
\]
The existing SFC/AC Gaussian-block argument gives
\[
 \left\|\sum_{z\notin Q_{MR}}w_R(z)\sigma_z\right\|_2
       \le\tau_M\sqrt{V_R}.
\]
For a direct check, choose a nearest lattice point to the center
\(R(j+(1/2,1/2,1/2))\) of each scaled unit cube. Every lattice site of that cube is within Euclidean distance \(\sqrt3R\) of this point when \(R\ge1\). Its Gaussian weight is thus bounded by \(e^{3/2}\) times the cube supremum times a translated full Gaussian. Translation invariance gives variance \(V_R\) for every such integer translation. GKS nonnegative covariances permit the stated coefficientwise domination in the spin L2 norm; Minkowski then proves the bound. All outside sites lie in cubes with \(|j|_\infty\ge M\).

Four-point pairing domination, also valid for repeated physical insertions, then yields
\[
 \Gamma_R(a\notin Q_{MR})
 \le\frac3{V_R}\sum_{a\notin Q_{MR}}w_aF_{R,a}
 \le3\tau_M,\qquad
 \Gamma_R(a\text{ or }b\notin Q_{MR})\le6\tau_M .
 \tag{HC12}
\]
The middle step is covariance Cauchy–Schwarz with the original \(X_R\). This is a static original spin/source-prior calculation, not a fresh-spin completion or a root-moment substitution.

APC's current separated theorem at query depth \(m\) requires an integer separation \(L_{\rm sep}>4m+4\) and all four pair distances greater than \(L_{\rm sep}\). In particular \(|a-b|_\infty>4m+4\), so at least one named generating mark is outside \(Q_m\). For any integer sequence \(m_R\) with \(m_R/R\to\infty\), put \(M_R=\lfloor m_R/R\rfloor\). Eventually \(M_R\ge1\), and HC12 gives, uniformly over the allowed separation,
\[
 \boxed{\quad
 \Gamma_R(\text{APC separated mark domain at depth }m_R)
       \le6\tau_{M_R}\longrightarrow0 .
 \quad} \tag{HC13}
\]
Indeed \(M_RR\le m_R\). Normalization by \(c_R\ge1\) does not change convergence.

For fixed \(\mathcal H_{A_0}\), already \(\lambda_R/R\ge R^{1/2}/A_0\to\infty\). On all real scales the adopted SSW §5 susceptibility input gives \(V_R\ge cR^{13/3}\); RUI8's upper bound \(V_R\le CR^3\lambda_R\) therefore gives \(\lambda_R/R\ge c'R^{1/3}\to\infty\). Thus every choice \(m_R\ge L_0\lambda_R\), fixed \(L_0>0\), is in HC13's domain. This uses the existing proved lower bound, not an assumed critical exponent.

AC/APC's direct clock-to-depth comparison also requires
\(m\alpha_M>h\), where \(\alpha_M\le1\), and \(R\ge m\). At \(h=L_0\lambda_R\) that particular sufficient domain cannot hold eventually. HC13 identifies the actual initial-mark coverage loss underlying the current deterministic separation construction. It does not assert that a typical explored set has radius \(m_R\), or rule out a genuinely new random-region or conditional-history comparison. Even removing APC's exponential cylinder constant would not, by itself, repair this domain while retaining the same deterministic cubes.

## 5. Bounded deduplication and the remaining original input

The final APC main/review was read with its proper scope: the paid class is deterministic \(o(\log\log R)\) clock, not a converse. The already reviewed fixed-H RUI square uniform integrability and every \(2<p<3\) moment remain paid. QOM's separately read genuine proper-Q higher-moment bounds are at the static bubble scale; they do not provide an inverse-source or HC7 estimate. Neither theorem may be replaced by a different physical-pair, FK or switched-five-mark law here.

The newly read fixed-e553 LH1–20 and its complete review already prove an exact finite lift of the same original completed chi cost,
\[
 I_R(\gamma)=N_R(\gamma)+X_R^{\min}(\gamma),\qquad
 0\le N_R(\gamma)\le\ell_R\le\delta_R,\qquad
 0\le X_R^{\min}(\gamma)\le I_R(\gamma)\le3.
\]
Its clipped auxiliary hit coefficient is \((m-M_0)_+/M_1\), with the stated zero convention. LH18 keeps the true \(s_2\), \(G_0L\chi/s'\), both ordered partners and actual original future. It does not prove \(X_R^{\min}\to0\). LH20 shows auxiliary hits can be forced on the nonzero first-source-charged query sector; they cannot be dismissed as rare. The generic predictable-mask theorem includes the clock/hazard masks here, but no auxiliary LH hit event is identified with the actual HC5 prefix hit.

Thus the concrete sufficient missing input is HC7 with its retained \(\theta\) weight. HC9 is the exact paid source-square version currently available. HC11 and HC13 exclude two crude extrapolations of existing estimates, not the desired original-law conclusion. The old CE \(L\chi\) balance and its initial source excess are not repackaged as new payment.

## 6. Limits, zero cases, source scope and storage status

The new stopping test is defined directly in the established critical prefix law. Use finite query horizons and the disjoint finite first-hit cylinders, then Tonelli. No strict threshold decision is passed through an unproved finite-volume weak limit. At each fixed real \(R\), full Gaussian physical marks are retained with their exact normalizers; scale limits are taken only afterward. Original source-feasibility and terminal absolute-continuity hypotheses are precisely LC/FD's. There is no new whole-current total-variation claim or late-density moment assumption.

If \(a=b\), the nominal trace is empty. If \(x=y\), the source laws agree and the loss vanishes. Other coincidences remain in the genuine source sums. A null initial event gives zero without conditioning; forced zero-cost answers may still contribute positive clock increments. Gaussian weights and \(V_R,\lambda_R\) are positive. The sigma event is absent when its hazard is always zero. The equality-clock case and last allowed crossing answer were retained in HC5–6.

The source ledger distinguishes fresh, retained and metadata-only readings, canonical fixed pins from the still-scratch APC packet, and old review roles from a future review of this checkpoint. No new primary paper or recursive ancestry audit is claimed. The new source-square and mark-tail combinations use only those stated contracts and the displayed elementary proofs.

This candidate is author-frozen in functions memory and stored only as three immutable GitHub blob objects under root's explicit limited authorization. No repository path, tree, commit or ref is created by the author; path adoption and complete nonauthor review are pending. No old object is regenerated or changed. The execution environment was offline during final preparation. Self-written pure-JavaScript UTF8/SHA metadata was used; no mathematical program, received helper or Python process was used for final preparation. The source ledger preserves the earlier read-only execution failures without treating them as mathematical failures.
