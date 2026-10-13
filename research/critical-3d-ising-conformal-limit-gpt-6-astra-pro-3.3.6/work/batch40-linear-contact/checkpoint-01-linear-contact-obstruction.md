# A limitation of linear cut-return certificates on the actual high-load law

**Pending HLC research checkpoint, Ising 3.3.6, 2026-10-13 UTC. Sole new proof author: /root/noncollision_response_review.** Root assigned the research direction; no formula or proof step below was supplied by root. This is an independent new development after actual OCP author reception, with **zero independent review votes**. It changes no OCP/OWC object. All mathematical calculations are by hand.

The route tested here is to turn the true hole two-point potential into a lower certificate for coalescence by replacing each component's attachment probability with a nonnegative linear sum of cut-edge weights fixed before the exterior is exposed. On any one connected hole-graph component, every such valid linear minorant has total weight at most one. Its entire original `jX`-weighted lower certificate is consequently at most `B lambda_R^2/(4p V_R)`, including the high-load tail. This is a proved limitation of that class of certificates, not disappearance of actual coalescence or a payment of the tail. A second calculation shows why a moment-only Cauchy estimate for the same-color remainder gives no positive lower certificate even before this saturation issue.

## 1. Unchanged experiment and information fields

Retain exactly the accepted OCP original critical free experiment: both ordered priors \(\pi_R(a,b)\pi_R(x,y)\), original currents with sources \((a\triangle b,\varnothing)\), the same nominal policy and ordinary future, full Gaussian \(w=w_R\), original \(\lambda=\lambda_R\), \(V=V_R\), actual pool \(X=W_E/\lambda\), and genuine \(j=j^\chi\) or \(j^{\min}\) with all its original corridor/image, cap/guard and retained-mask conditions. Thus \(0\le j\le B\), \(E_PX\le1/p\), where \(p=\tanh^2\beta_c\). The augmentation parameter is the distinct constant \(\eta=1-e^{-2\beta_c}\in(0,1)\).

Condition first on a supported full original root record \(\mathscr K\): the four marks, complete finite raw root \(K\), both internal integer arrays and the zero full cut. Both \(j\) and \(X\) are measurable here. On \(H=G\setminus K\), the actual conditional exterior is the RPF/OCP kernel \(\mathcal B_H\): two vacua, independent fair raw-component overlap colors, the original independent augmentation coins and independent fair first-spin signs on augmented components. Its physical spin marginal is \(\mu_H^{\otimes2}\) at the original interaction. Target marks are not exterior sources.

Let \(\mathscr F_H\) retain the two exterior currents, their raw overlap colors and the full internal augmentation-coin array, but not the independent first-spin signs. For any fixed nonnegative summable source \(v\) on \(H\), write
\[
 M_v=\sum_{z\in H}v_z\sigma_z,\quad
 V_H(v)=E_{\mu_H}M_v^2,\quad
 v(C)=\sum_{z\in C}v_z,\quad
 b_v=\sum_{C\in\mathcal C(\Omega_H)}q_Cv(C)^2
     =E[M_v^1M_v^2\mid\mathscr F_H].
 \tag{HLC1}
\]
For the original source use \(v=w1_H\), abbreviated as \(w\) in hole expressions. The scalar field \(F_H(u)=\sum_{z\in H}w_zG_H(u,z)\) satisfies \(0\le F_H(u)\le\lambda\) by OCP6. There is no assumption that \(\Omega_H\) has an ordinary one-replica FK marginal or that its colors are independent given \(\Omega_H\).

## 2. The exact linear contact form

For any finite nonnegative source \(h\) on \(H\), set
\[
 B_H(h)=\sum_uh(u)F_H(u)=E_{\mu_H}[M_wM_h],\qquad
 \Gamma_H(h)=B_H(h)^2-E_{\mathcal B_H}[b_wb_h].
 \tag{HLC2}
\]
Multiply OCP8 by \(h(u)h(v)\) and sum over all ordered \(u,v\), including their diagonal. Each unordered pair of distinct components is counted twice. The exact result is
\[
 \boxed{\quad
 \Gamma_H(h)
 =4E_{\mathcal B_H}\sum_{C<C'}
 1_{\{q_C=q_{C'}\}}W_CW_{C'}h(C)h(C'),
 \qquad 0\le\Gamma_H(h)\le B_H(h)^2.
 \quad}
 \tag{HLC3}
\]
The upper inequality uses the old fixed-current/fixed-coin product-color sign from OCP9, summed with nonnegative \(h(u)h(v)\), to obtain \(E[b_wb_h]\ge0\). The lower sign also follows directly from the exact contact sum. This is a linear-source summation of the accepted same-contact identity; it is not a new general association assertion or a redefinition of the unpaid score as a proof of its positivity at scale.

## 3. Which linear cut minorants are actually valid?

At the fixed complete record, choose a connected component \(D\) of the deterministic graph \(H\). This choice may depend on \(\mathscr K\). Let \(E_D\) be the actual cut edges with exterior endpoint in \(D\), and \(m_D=|E_D|\). Choose finite nonnegative weights \(r_e\), measurable in \(\mathscr K\), for \(e\in E_D\), and set them to zero on the other cut edges. Repeated exterior endpoints are retained by defining
\[
 h_r(u)=\sum_{e\in E_D:\,u_e=u}r_e,\qquad
 \ell_C=h_r(C)=\sum_{e\in E_D:\,u_e\in C}r_e.
 \tag{HLC4}
\]
These choices precede the exterior currents, colors and augmentation. No condition below is used to create a new density or give the observer the complete root.

To use \(\ell_C\) as an attachment-probability minorant, impose the literal required property
\[
 \ell_C\le a_C:=1-(1-\eta)^{n_C},\qquad n_C=|E(K,C)|,
 \quad\text{for every touching }C,
 \quad\mathcal B_H\text{-almost surely}.
 \tag{HLC5}
\]
For components outside \(D\), \(\ell_C=0\). HLC5 is an actual pointwise minorization requirement, not an independence claim about the exterior. The result below also applies if it is required for every realization rather than almost surely.

**Necessary total budget.** Every such minorant satisfies
\[
 \boxed{\quad\sum_{e\in E_D}r_e\le a_{m_D}\le1,\qquad
 a_m=1-(1-\eta)^m.\quad}
 \tag{HLC6}
\]
For \(m_D=0\), there are no weights and the statement is zero. Otherwise choose a finite connected subgraph \(T\subset D\) containing every exterior endpoint of \(E_D\). Such a finite subgraph exists because \(D\) is connected and the endpoint set is finite. At any fixed exterior-current realization, at most \(|V(T)|\) raw components meet \(T\). Give all those components color plus and require all original augmentation coins on \(E(T)\) to succeed. Conditional on the currents, this event has probability at least
\[
 2^{-|V(T)|}\eta^{|E(T)|}>0.
 \tag{positive-support event}
\]
Already positive raw edges need no coin, but requiring their unused full-array coin to succeed is harmless. On the event all endpoints in \(E_D\) belong to one augmented component \(C_*\subset D\). It has exactly \(n_{C_*}=m_D\) cut edges and \(\ell_{C_*}=\sum_{e\in E_D}r_e\). Both the sum and \(a_{m_D}\) are fixed by the complete record. If HLC6 failed, HLC5 would fail on this positive-probability event, a contradiction. No lower bound uniform in the root size or in the source radius is claimed for that event; positivity alone proves the necessary budget.

The budget is attainable within this class. For \(m=m_D\ge1\), choose \(r_e=a_m/m\) on every edge of \(E_D\). The ratio
\(a_n/n=(\eta/n)\sum_{k=0}^{n-1}(1-\eta)^k\)
decreases with positive integer \(n\), since it is the average of the first \(n\) terms of a decreasing sequence. Thus \((a_m/m)n_C\le a_{n_C}\) whenever \(1\le n_C\le m\), proving HLC5. Its total weight is exactly \(a_m\). This uniform construction uses actual multiplicities; it does not replace a saturated attachment probability by \(\eta n_C\) as a lower bound.

## 4. Every certificate in this class vanishes, including its high-load part

The actual root-color/coin identity gives
\[
 E[\mathfrak M_K\mid\mathscr K]
 =\tfrac12E_{\mathcal B_H}\sum_{C<C'}1_{\{q_C=q_{C'}\}}a_Ca_{C'}W_CW_{C'}
 \ge\tfrac18\Gamma_H(h_r).
 \tag{HLC7}
\]
The inequality uses HLC5 and nonnegativity; the factor \(1/8\) is the root-color half times the factor \(1/4\) in HLC3. Components outside \(D\) have zero minorant and their other actual coalescence contributions remain nonnegative. Thus this really defines a valid original-law lower certificate
\[
 \mathcal L_R(r):=\frac1{4V_R}E_{P_R}[j_RX_R\Gamma_{H_K}(h_r)]
 \le\mathcal C_R.
 \tag{HLC8}
\]
For the unchanged genuine RPF density, the existing \(\mathcal J_R\ge p^2\mathcal C_R\) also transmits this certificate. This uses no new parity measurability claim for \(r\): the original \(j\) remains unchanged and the minorant is used only inside an analytical comparison of its actual coalescence integral.

HLC3, OCP6 and HLC6 now give the deterministic ceiling
\[
 \Gamma_H(h_r)\le B_H(h_r)^2
 =\left(\sum_{e\in E_D}r_eF_H(u_e)\right)^2
 \le\lambda_R^2\left(\sum_{e\in E_D}r_e\right)^2\le\lambda_R^2.
\]
Consequently, for **every** allowed record-dependent choice of \(D\) and \(r\),
\[
 \boxed{\quad
 0\le\mathcal L_R(r)\le\frac{B}{4p}\frac{\lambda_R^2}{V_R}
 \le\frac{BC_{\rm amp}}{4p}\delta_R\longrightarrow0.
 \quad}
 \tag{HLC9}
\]
The last implication has exactly OCP16's already stipulated original fixed-\(B\) collapse scope; no such family is chosen or proved to exist. The bound is independent of \(m_D\), total boundary load and root size. Any nonnegative high-load restriction of this certificate is bounded by its whole value and therefore also vanishes. This does not bound \(\mathcal C_R\) from above: only one particular, rigorously dominated lower certificate is small.

For a finite set \(K\subset\mathbb Z^3\), the complement has a unique infinite connected component: outside a box containing \(K\), the lattice is connected, and every infinite component meets that exterior. Hence the theorem applies in particular to weights supported on all cut edges entering this actual unbounded hole-graph component. A rule supported on several disconnected deterministic hole components is not covered by the single-component total budget one; HLC6 applies separately on each. No assertion for that larger class or for arbitrary exterior attachments is inferred.

This identifies the loss in the proposed high-load route. Replacing nonlinear per-component saturation by a universally valid pre-exterior linear minorant consumes the entire total weight in a unit budget. The uniform rule is an averaged finite-port certificate in this respect; this does not evade OCP's already paid finite cut-budget obstruction. The new positive-support argument shows why **every** nonnegative deterministic linear minorant on a connected hole component has that limitation, even with optimized unequal edge weights and arbitrarily many cut edges. It is not presented as a new positive-response mechanism.

## 5. Moment-only Cauchy bounds cannot repair the remainder step

There is an earlier failure even for an arbitrary finite nonnegative \(h\), before asking whether it defines a valid attachment minorant. HLC1 and conditional-expectation contraction on the actual hole product-spin marginal give
\[
 E_{\mathcal B_H}b_w^2\le V_H(w)^2,\qquad
 E_{\mathcal B_H}b_h^2\le V_H(h)^2,
 \qquad E_{\mathcal B_H}[b_wb_h]\le V_H(w)V_H(h).
 \tag{HLC10}
\]
But Cauchy in the same single-replica free state gives
\[
 B_H(h)^2=\bigl(E_{\mu_H}M_wM_h\bigr)^2\le V_H(w)V_H(h).
 \tag{HLC11}
\]
Therefore the proposed lower bound obtained from HLC2 and only HLC10,
\(\bigl[B_H(h)^2-V_H(w)V_H(h)\bigr]_+\),
is **identically zero**. Moving this coarse Cauchy bound outside the original selected average does not improve it. With the actual nonnegative weight \(a=j_RX_R\), whenever the displayed moments are finite,
\[
 E_P[a B_H(h)^2]
 \le E_P[a V_H(w)V_H(h)]
 \le\sqrt{E_P[a V_H(w)^2]\,E_P[a V_H(h)^2]}.
 \tag{HLC12}
\]
Thus the corresponding averaged difference is again nonpositive. If the moments are not finite, this contraction-based bound is vacuous; complete-root-measurable finite-moment cutoffs give the same nonpositive inequality before any limit. Zero weight or zero source gives zero without normalization. This does not assert that the actual remainder saturates its Cauchy ceiling or that the actual \(\Gamma_H(h)\) vanishes. It rules out precisely the proposed replacement of that remainder by its basic second-moment contraction bound.

## 6. Construction, reading boundary and remaining work

All static identities start in finite free graphs with the actual vacuum physical kernel. At a supported fixed original finite root, use the complete fixed-hole construction already paid in RPF/OCP. The positive-support argument fixes a finite connecting subgraph inside the complete countable hole; it does not use a new infinite-component convergence theorem or a uniform connection probability. Finite \(h\), summable \(w_R\) and the deterministic bounds by powers of \(W_R\) justify the signed source sums and the HLC3 summation. The actual cut list is finite even when its selected deterministic hole component is infinite. Repeated exterior endpoints are combined exactly in \(h_r\), rather than discarded.

Only afterward disintegrate over \(\mathscr K\) and both original ordered priors. For valid minorants, HLC6 supplies \(\sum h_r\le1\), so HLC9 is integrable using the original \(E_PX\le1/p\); no new moment for the random cut size is needed. The same limits, mask conventions and conditional collapse scope as OCP remain in force. No exterior-dependent choice of weights, altered ordinary future, conditioning on a favorable late mask, or change of either prior appears.

Immediate proof sources are the exact accepted OCP main192 and independent report180, together with RPF main294 and paired report200 already completely read by this author. The OCP main is SHA256 `1d63725fd440d06554f1ec7774158b938366fc9c401dec92560ecf095ece53de`; its review is `f45fb653ab65172f51e5368d030430020f9cbbd093859d4373fdd13b32f7f390`. RPF main is `f1daf3771fda1fb490795e2ba7d1c5bc35411da6af15d3239c92dcd5d74cfecc`; its report is `4f8a6e6e6109538ddd035d83f943f947fb8e2470dc4098dda4a7e38f8c0b7864`. Their exact personal whole-reading events, current/prior distinctions and ancestor limits remain in the frozen OCP ledger and actual acceptance identity. OCP actual author reception was completed at `2026-10-13T01:01:39.467657+00:00`, with both saved reception records wholly read and externally verified afterward. This source vote is not an HLC vote. No PB body, peer CS/MP proof, new external GET or additional deep-ancestor whole reading has been used here.

The original high-load score remains unpaid. These calculations show two definite failures of this selected potential route: a valid single-component linear saturation minorant has a vanishing whole certificate, and basic moment contraction cannot make the same-color remainder gap positive. Progress beyond them would require an estimate retaining the nonlinear component attachments or a quantitatively stronger bound for the actual remainder, or a genuinely different full-scalar contribution. No new event has been renamed as if it were paid. The larger-class analysis and the original critical CFT target remain **OPEN**.

Only this new investigation directory has been written. No old author, review, source or acceptance record was changed. No mathematical program, numerical or symbolic check, enumeration, scan, simulation, received helper, AGENTS2 contents, Actions or external write was used. This checkpoint is pending independent checking and carries zero independent votes.
