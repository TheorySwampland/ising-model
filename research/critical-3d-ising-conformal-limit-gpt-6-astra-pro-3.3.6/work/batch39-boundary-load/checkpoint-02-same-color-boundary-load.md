# Same-color contacts and a necessary growing boundary load

**OCP continuation, Ising 3.3.6, 2026-10-13 UTC. New proof author: /root/noncollision_response_review.** Root assigned the research direction and checked the stated comparison with the pending PB manuscript; root supplied no formula or proof step below. The current candidate has **zero independent review votes**. The earlier `checkpoint-01-heavy-answer-payment.md` remains unchanged: its heavy-answer decomposition is an unpaid diagnostic, not a premise establishing a floor. All mathematics here was derived by hand.

This note proves an exact same-color contact identity in the actual free-hole kernel. Its remainder is nonnegative by the product-color argument already stated in RPF. Keeping every original cut edge, including repeated exterior endpoints, gives a deterministic upper bound for OWC's mass-spread score and for actual root-mediated coalescence. Under the stipulated original collapse assumptions, all their contribution below a growing source-weighted boundary-load cutoff vanishes. A possible positive floor must therefore be carried by the complementary load tail in the **same original weighted expectation**. No estimate paying that tail is proved.

## 1. The experiment, complete root and source field

Retain the original critical free zero-field homogeneous nearest-neighbor model on \(G=\mathbb Z^3\), with \(J_*=\beta_c>0\). For each real \(R\ge1\), use the full original Gaussian \(w=w_R\), \(W=\sum_z w_z<\infty\), \(\lambda=\lambda_R>0\), \(V=V_R>0\), \(p=\tanh^2J_*\), and \(\eta=1-e^{-2J_*}\). The original law \(P=P_R\) draws both independent ordered priors \(\pi_R(a,b)\pi_R(x,y)\), where \(\pi_R(u,v)=w_uw_vG_c(u,v)/V\), then the original currents with sources \((a\triangle b,\varnothing)\). All repeated physical labels, source normalizers, original nominal policy and ordinary future are unchanged.

Let \(K=K_a(n_1+n_2)\) be the complete finite positive-support root. Its complete record \(\mathscr K\) includes the four marks, the vertex set, the two internal integer arrays and the two zero arrays on its entire edge boundary. Retain the actual completed pool \(E\), including queried-zero endpoints, and \(X=W_E/\lambda\). Throughout the scale statements, \(j=j^\chi\) or \(j^{\min}\) is exactly RPF2's genuine density, with its original corridor/image, cap/guard, late horizon and retained mask; an already permitted parity-measurable extra mask may remain. RPF proves
\[
 0\le j\le B,\qquad E_PX\le p^{-1},\qquad
 j,X\text{ are }\mathscr K\text{-measurable}.
 \tag{OCP5}
\]
The field identities and upper estimates also apply to other bounded nonnegative \(\mathscr K\)-measurable weights; this observation does not enlarge the density class in the scalar comparison \(\mathcal J_R\ge p^2\mathcal R_R\).

Fix a supported complete record and put \(H=G\setminus K\). RPF14 and its complete construction in Section 9 identify the actual exterior currents as two independent vacua on this fixed hole graph. Let \(\mathcal B_H\) denote those currents together with their original independent fair raw-component overlap colors \(q\), original augmentation coins and independent fair first-spin signs on augmented components. Its physical spin marginal is \(\mu_H^{\otimes2}\), the product of two free states at the **original** interaction. This is the original conditional exterior, not a query-root auxiliary current, an ordinary one-replica FK graph marginal, or a product law for \(q\) conditional on its augmented graph.

For \(u\in H\), define the deterministic hole source field
\[
 F_H(u)=\sum_{z\in H}w_zG_H(u,z)
       =E_{\mu_H}[M_{w1_H}\sigma_u],\qquad
 0\le F_H(u)\le\sum_{z\in G}w_zG_c(u,z)\le\lambda.
 \tag{OCP6}
\]
The first inequality uses nonnegative correlations. The second uses free ferromagnetic edge/vertex deletion, first in finite free volumes and then in the fixed free states. The last is the original homogeneous Gaussian convolution bound explicitly used in RPF's pool-moment paragraph. No translation invariance of the hole graph is asserted.

## 2. Exact same-color contact identity

In the exterior augmented graph \(\Omega_H\), write \(C_u\) for the component containing \(u\) and \(W_C=\sum_{z\in C}w_z\). Its overlap color is constant on \(C\). Set
\[
 f_{uv}=q_{C_u}1_{\{C_u=C_v\}},\qquad
 b=\sum_{C\in\mathcal C(\Omega_H)}q_CW_C^2
   =\sum_{z,z'\in H}w_zw_{z'}f_{zz'}.
 \tag{OCP7}
\]
All sums are absolutely bounded by \(W^2\). At this point \(b\) is a signed random variable, not a nonnegative conditional variance.

For every \(u,v\in H\), including \(u=v\), the actual hole law satisfies
\[
 \boxed{
 2E_{\mathcal B_H}\!\left[
 W_{C_u}W_{C_v}1_{\{C_u\ne C_v\}}1_{\{q_{C_u}=q_{C_v}\}}
 \right]
 =F_H(u)F_H(v)-E_{\mathcal B_H}[b f_{uv}].}
 \tag{OCP8}
\]
Here is the complete first-spin calculation. Write \(\sigma_z^1=\epsilon_{C_z}\) and \(\sigma_z^2=q_{C_z}\epsilon_{C_z}\). By the actual product spin marginal,
\(E[(M_{w1_H}^1\sigma_u^1)(M_{w1_H}^2\sigma_v^2)]=F_H(u)F_H(v)\).
Condition on the exterior currents, overlap colors and augmentation, and average only the independent \(\epsilon\)'s. If \(C_u\ne C_v\), the two surviving pairings place the two summation vertices in \((C_u,C_v)\) or \((C_v,C_u)\). Their sum is \(W_{C_u}W_{C_v}(1+q_{C_u}q_{C_v})\), which is the left integrand in OCP8. If \(C_u=C_v\), then \(\sigma_u^1\sigma_v^2=q_{C_u}\), and the surviving sum is \(q_{C_u}\sum_Cq_CW_C^2=b f_{uv}\). This proves OCP8 with its factor two and with no posterior-color independence.

The remainder has the averaged sign
\[
 0\le E_{\mathcal B_H}[b f_{uv}]\le F_H(u)F_H(v),\qquad
 E_{\mathcal B_H}\!\left[W_{C_u}W_{C_v}1_{\{C_u\ne C_v\}}1_{\{q_{C_u}=q_{C_v}\}}\right]
 \le\tfrac12F_H(u)F_H(v).
 \tag{OCP9}
\]
For precision, this uses RPF Section 4's existing fixed-current product-color positivity; the short proof is repeated here. Fix the two exterior currents and a single full augmentation-coin array. On the quotient of raw components, the colors are independent fair signs. Each \(f_{uv}\) is odd under global sign reversal, since the agreement graph is unchanged. It is coordinatewise increasing: when the root color at \(u\) is plus, changing another raw color from minus to plus can only add plus connectivity; when it is minus, such a change can only destroy minus connectivity, moving \(f_{uv}\) from \(-1\) to \(0\), if it changes. Flipping the root's own color moves a value in \(\{-1,0\}\) into \(\{0,1\}\). This also covers equal raw roots. Product-color association and the zero means give \(E_q[f_{zz'}f_{uv}]\ge0\). Summation with \(w_zw_{z'}\ge0\) and then the current/coin average prove the first sign in OCP9. The other sign and the upper contact bound follow from OCP8 and its nonnegative contact term. At \(u=v\), the contact term is zero and \(E[b f_{uu}]=F_H(u)^2\).

The nonnegative remainder is not claimed pointwise in the colors, nor after conditioning on \(\Omega_H\). No association of current supports, same-color versus opposite-color ordering, or positive covariance for the late mask is used. The product-color positivity is credited old input; the actual same-contact identity and the load consequences below are the new deductions of this candidate.

## 3. All true cut edges, with their multiplicities

Orient each original edge of \(\partial_EK\) once from \(K\) to \(H\), and denote its exterior endpoint by \(u_e\). This is a finite edge list. Distinct edges may have the same exterior endpoint. Define
\[
 B_R^{\partial}(K)=\sum_{e\in\partial_EK}F_H(u_e),\qquad
 \mathfrak a_R(K)=B_R^{\partial}(K)/\lambda,\qquad
 \Delta_R(K)=(B_R^{\partial}(K))^2-\sum_{e\in\partial_EK}F_H(u_e)^2\ge0.
 \tag{OCP10}
\]
The letter \(\mathfrak a_R\) denotes this deterministic source-weighted boundary load, not the original pool, IRM image radius, or an observer variable. OCP6 gives \(\mathfrak a_R(K)\le|\partial_EK|\), but no uniform bound or moment bound for this load is assumed.

Use the distinct touching exterior components \(\mathcal A_K\) from OWC, with \(d_C=W_C\) and \(n_C=|E(K,C)|\ge1\). Thus \(S_K=\sum_{C\in\mathcal A_K}d_C\), \(Q_K=\sum_{C\in\mathcal A_K}d_C^2\), and \(\Psi_R(K)=V^{-1}E_{\mathcal B_H}(S_K^2-2Q_K)_+\). OWC5's pointwise two-color identity gives
\[
 (S_K^2-2Q_K)_+
 \le4\sum_{C<C'}1_{\{q_C=q_{C'}\}}d_Cd_{C'}
 \le4\sum_{e<f}W_{C_{u_e}}W_{C_{u_f}}
       1_{\{C_{u_e}\ne C_{u_f}\}}1_{\{q_{C_{u_e}}=q_{C_{u_f}}\}}.
 \tag{OCP11}
\]
Each component pair on the first sum occurs exactly \(n_Cn_{C'}\ge1\) times in the edge-pair sum. This is an inequality, not a claim that every pair has exactly one cut edge. A pair of edges sharing the same exterior vertex contributes zero to the distinct-component sum. Averaging OCP11 with OCP9 yields the deterministic bound
\[
 \boxed{0\le\Psi_R(K)\le\frac{\Delta_R(K)}{V}
       \le\frac{\lambda^2}{V}\mathfrak a_R(K)^2.}
 \tag{OCP12}
\]
Indeed the edge-pair average is at most \(2\sum_{e<f}F_H(u_e)F_H(u_f)=\Delta_R(K)\). The displayed upper bound need not be sharp for repeated exterior endpoints; retaining their actual multiplicities is necessary for the stated inequality.

## 4. The same bound for actual exterior coalescence

Let \(\mathfrak M_K\) be OSF3's unordered mass of distinct exterior components joined through the actual root. Conditional on \(\mathscr K,q,\Omega_H\), the independent root color and the genuine cut coins give the already credited OWC background formula
\[
 E[\mathfrak M_K\mid\mathscr K,q,\Omega_H]
 =\tfrac12\sum_{C<C'}1_{\{q_C=q_{C'}\}}a_Ca_{C'}d_Cd_{C'},\qquad
 a_C=1-(1-\eta)^{n_C}\le\eta n_C.
 \tag{OCP13}
\]
The last inequality is the union bound for the actual independent edge coins; it remains valid when \(\eta n_C>1\). The root color has already been averaged once. Using the exact multiplicity in OCP11 and then OCP9 proves
\[
 E[\mathfrak M_K\mid\mathscr K]\le\frac{\eta^2}{8}\Delta_R(K),\qquad
 \mathcal C_R(g):=\frac2V E_{\overline P}[gX\mathfrak M_K]
 \le\frac{\eta^2\lambda^2}{4V}E_P[gX\mathfrak a_R(K)^2]
 \tag{OCP14}
\]
for bounded nonnegative \(\mathscr K\)-measurable \(g\). Here \(\overline P\) is the unchanged original physical-kernel extension, and \(\mathcal C_R=\mathcal C_R(j)\). This is an upper bound for actual coalescence, not a replacement exterior law or an upper bound for the entire scalar \(\mathcal J_R\). An unrestricted right-hand load moment may be infinite; no finiteness of that moment is asserted or needed below.

## 5. A proved disappearance sector on the original selected law

For a deterministic cutoff \(L_R\ge0\), define the analytic split \(A_{R,L}=\{\mathfrak a_R(K)\le L_R\}\). This event is used inside the expectation on the existing law; it is not inserted into a new IRM selector, given a retained-mass estimate, or revealed to the observer. By OCP5, OCP12 and OCP14,
\[
 \begin{aligned}
 0\le E_P[jX\Psi_R(K)1_{A_{R,L}}]
 &\le\frac{B}{p}\frac{\lambda^2}{V}L_R^2,\\
 0\le\mathcal C_{R,\le L}
 :=\mathcal C_R(j1_{A_{R,L}})
 &\le\frac{\eta^2B}{4p}\frac{\lambda^2}{V}L_R^2.
 \end{aligned}
 \tag{OCP15}
\]
These are unnormalized original \(jX\)-weighted bounds. In particular the proof uses \(E_PX\le1/p\), not an identification of \(j\), \(jX\), or a late answered decrement with an ordinary-future probability.

Use IRM3 at its exact original homogeneous/full-Gaussian scope: for constants \(c_V,C_0>0\), \(V_R\ge c_VR^3\lambda_R\) and \(\lambda_R/R^3\le C_0\delta_R\). Thus, with \(C_{\rm amp}=C_0/c_V\),
\[
 \kappa_R^2:=\frac{\lambda_R^2}{V_R}\le C_{\rm amp}\delta_R.
 \quad\boxed{\quad
 \delta_R L_R^2\longrightarrow0
 \ \Longrightarrow\ 
 E_P[jX\Psi_R(K)1_{A_{R,L}}]\longrightarrow0,
 \qquad\mathcal C_{R,\le L}\longrightarrow0.\quad}
 \tag{OCP16}
\]
The implication is along an **already stipulated** family \(R\to\infty\), \(\delta_R\to0\), with the original fixed corridor/image assumptions and a uniform fixed \(B\). It chooses no such family and proves no existence statement. Any fixed cutoff works; more generally every \(L_R=o(\delta_R^{-1/2})\) works. The result allows roots with arbitrarily many vertices or cut edges, provided their source-weighted load lies in this sector.

There are two separate necessary tail consequences. If the OWC score has \(\liminf E_P[jX\Psi_R(K)]\ge s_*>0\), then for every cutoff in OCP16,
\[
 \liminf_R E_P[jX\Psi_R(K)1_{\{\mathfrak a_R(K)>L_R\}}]\ge s_*.
 \tag{OCP17}
\]
If instead actual coalescence has \(\liminf\mathcal C_R\ge c_*>0\), its analogous tail \(\mathcal C_R(j1_{\{\mathfrak a_R>L_R\}})\) has lower liminf at least \(c_*\). Each follows by subtracting its vanishing nonnegative low-load part. Neither statement makes the two floor criteria equivalent. Neither gives positive ordinary probability, positive \(j\)-mass, or an upper tail bound for this event: the associated scores need not have a scale-uniform pointwise bound. They say exactly that a positive score floor must be carried beyond every smaller load cutoff in its own original weighted expectation.

The complete root route has the same low-load disappearance. Write \(\mathcal R_{R,\le L}=E_P[jXr_K1_{A_{R,L}}]\). The nonnegative OSF5 decomposition, together with OSF7's already proved unrestricted error estimate, gives
\[
 0\le\mathcal R_{R,\le L}
 \le\frac{\eta^2B}{4p}\kappa_R^2L_R^2
      +B\frac{\sqrt{376}}p(\kappa_R^2+2\kappa_R)
 \longrightarrow0
 \tag{OCP18}
\]
under OCP16. Restricting the nonnegative discarded terms can only decrease their unrestricted bounds. The constant in OCP18 is inherited from the completely read OSF argument and its paired review; this is not a new GRM/CMU moment proof. RPF7 retained only a root-block contribution, so a small \(\mathcal R_{R,\le L}\) or even a small whole \(\mathcal R_R\) does **not** imply a small full-pool \(\mathcal J_R\).

## 6. A fixed cut-edge budget cannot carry this coalescence floor

One concrete consequence concerns choices made before the exterior is exposed. For each complete record, let \(I_K\subseteq\partial_EK\) be a \(\mathscr K\)-measurable edge set of size at most an integer \(m_R\ge0\). Retain the same exterior realization and root color, and use only the original boundary coins on \(I_K\) when defining a sub-coalescence \(\mathfrak M_{K,I}\). Its exterior fragments are still those of the full \(\Omega_H\), counted once each, and \(0\le\mathfrak M_{K,I}\le\mathfrak M_K\). Replacing \(n_C\) in OCP13 by \(|I_K\cap E(K,C)|\) and using OCP9 gives
\[
 E[\mathfrak M_{K,I}\mid\mathscr K]
 \le\frac{\eta^2}{4}\sum_{\substack{e<f\\e,f\in I_K}}F_H(u_e)F_H(u_f)
 \le\frac{\eta^2}{8}m_R(m_R-1)\lambda_R^2.
 \tag{OCP19}
\]
For \(m_R=0\) or \(1\), both the actual sub-coalescence and this bound are zero. Consequently
\[
 \frac2{V_R}E_{\overline P}[jX\mathfrak M_{K,I}]
 \le\frac{\eta^2B}{4p}\kappa_R^2m_R(m_R-1)\longrightarrow0
 \quad\text{if }\delta_Rm_R^2\longrightarrow0.
 \tag{OCP20}
\]
This applies to every complete-root-informed pre-exterior choice, which is broader than genuinely observer-determined choices. It does not apply to a set chosen after seeing exterior currents, colors, augmented fragments, or their largest masses: such a choice must retain its conditional weight, and OCP9 cannot be inserted after that selection. This corollary bounds a retained actual coalescence term, not an arbitrary physical observable or all of \(\mathcal J_R\).

## 7. Countable construction, cutoffs and zero cases

First prove the finite free-graph algebra with the genuine two-vacuum physical kernel and a nonnegative finite source. For the actual critical experiment, fix a supported finite \(\mathscr K\) before using RPF Section 9's established free-hole construction. That source pays the zero-boundary conditioning, positive fixed-hole conditioning probability, complete-component passage and product free-spin marginal. No monotonicity of current laws on deleted domains is used here; OCP6 uses only free spin correlation monotonicity.

At fixed currents and coins in the already constructed countable exterior, there are at most countably many raw-color coordinates. The bounded increasing functions in the proof of OCP9 satisfy product association by conditioning on increasing finite sets of coordinates, applying finite product association to the resulting increasing functions, and taking their bounded \(L^2\) limits. Global reversal still gives zero mean. This argument treats connections in the complete graph through finite paths; it assumes no independence of colors given \(\Omega_H\).

For each fixed \(R,K\), the full positive source sum is finite. The spin products, \(b\), all contact integrands and their finite-source versions are bounded by deterministic powers of \(W_R\). Finite source subsums therefore pass by dominated convergence; the nonnegative series in OCP6 also pass monotonically. There are finitely many actual cut edges, so their possibly repeated endpoint sums pass without an interchange of infinite edge sums. Every augmented component has finite weighted mass even if it is infinite as a vertex set.

Only after this fixed-hole calculation do we disintegrate over the supported countable complete-root records and both full original ordered priors. The targets never become exterior sources. The actual finite-root localization and the full-prior passage are the already paid RPF construction, not a new continuity assertion for a stopping mask. At a fixed scale, \(X\le W_R/\lambda_R\), \(\Psi_R\le W_R^2/V_R\), and \(\mathfrak M_K\le W_R^2/2\), so the score integrals are finite. The load moment in an unrestricted upper bound may be infinite; restricting \(\mathfrak a_R\le L_R\) avoids needing any additional integrability. Nonnegative disintegration/Tonelli or the fixed-scale bounds justify all averages. Scale limits come last, with no uniform convergence claim for growing random holes.

An empty cut gives \(B_R^\partial=\Delta_R=\Psi_R=\mathfrak M_K=0\). With a single cut edge there is at most one touching component, hence the same last three quantities vanish. Coinciding exterior endpoints contribute no distinct-component term. No ratio by a random mass or by a zero completed mass is taken. Actual IRM masks retain their old positive-deficit conventions; no new mask at \(\delta_R=0\) is defined.

## 8. Paid advance, remaining payment and source boundary

The paid advance is the actual same-color identity OCP8, its nonnegative remainder at the correct averaging level, the all-cut-edge estimate OCP12, and the resulting original selected disappearance and necessary tail statements OCP15–20. This addresses the exact \(jX\Psi\), coalescence and sufficient root route, rather than a finite-singleton witness or a positive-plaquette count. RPF's fixed-current mixed positivity, original pool first moment, complete-root disintegration, IRM's amplitude comparison, OWC's pointwise spread inequality and OSF's root decomposition/error estimate remain credited inputs.

What is still unpaid is a positive lower bound for the complementary **same-law high-load score**, or a different positive contribution to the original full scalar. IRM's retained late decrement pays completed mass with terminal score one. It has not been shown to supply high source-weighted boundary load, spread among distinct same-color components, or favorable heavy-versus-light continuation scores. OCP17 is a necessary growth requirement, not a tail estimate, a lower floor, a counterexample to that floor, or a claim that the late mask has a definite covariance sign. Arbitrary-graph or external-graph monotonicity, fixed exponents, full-mesh scaling and the critical non-Gaussian conformal target remain **OPEN**.

The companion ledger binds the complete RPF/IRM/OSF source pairs and the actually accepted OWC source, distinguishing current full rereading from this author's exact prior whole readings. The OWC actual author reception was completed at 2026-10-13 00:06:38.138282 UTC; its source acceptance does not add an OCP independent vote. OSF's later actual reception is not newly adopted here. Root and Bridge reported that the pending PB body instead contains the boundary saturation formula, an opposite-color covariance identity and a separate defect comparison. I have not read or adopted that pending PB manuscript or its peer CS/MP sources; its source-specific conclusions are not proof premises or review votes here. No repository-wide priority claim is made.

No mathematical, symbolic, numerical, enumeration, scan, simulation or received helper program was run. Python, where used, is self-written `uv run --no-project` text/file/JSON/hash metadata only. No AGENTS2 contents, Actions or external writes were used. All earlier author and review packages, the first pending payment checkpoint and their acceptance records remain immutable. A fresh whole independent review of this complete candidate is still required.
