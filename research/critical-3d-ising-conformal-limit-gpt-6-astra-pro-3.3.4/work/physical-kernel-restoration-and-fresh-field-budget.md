# Physical-kernel restoration, seed collisions and the fresh-field budget

Ising 3.3.4. RRC-v1, 2026-10-12 UTC. Sole new proof author: /root/explore_activation. This is a new author candidate, requiring a complete nonauthor review. No review vote is asserted. Root supplied the research question and old-source navigation, but no formula, repair or proof step in this candidate. The original three-dimensional critical non-Gaussian conformal-limit problem remains **OPEN**.

The new statement is a pointwise comparison between the physical kernel of the true terminal residual currents and the full original physical kernel after its actual queried edges are restored. It keeps the collision of several seeded residual raw components, rather than iterating a two-root fusion formula while silently freezing coefficients that have changed. Genuine original padding then gives a finite-scale lower bound for the same gated pool response used by PPD and MGC. We also prove a bounded-density extension cost for a general pre-color selection.

This does not pay a scale-uniform positive native response. The explicitly paid exponential-moment version of the new certificate vanishes as the original Gaussian ratio \(\lambda_R^2/V_R\) tends to zero at bounded density and gate. A second, sharper diagnosis uses the already published NPF whole-pool fresh-field prediction budget: the new vacuum overlap capacity is itself at most that old fresh-field budget. These conclusions concern the displayed lower certificates, not an upper bound on the actual response.

## 1. The unchanged original experiment

Use first a finite connected loopless free graph \(G\), common coupling \(J>0\), and a nonzero nonnegative source \(w\). Put
\[
 V=\langle M_w^2\rangle_G,\qquad
 \delta=\frac{3V^2-\langle M_w^4\rangle_G}{2V^2},\qquad
 p=\tanh^2J\in(0,1),\qquad \lambda>0.
 \tag{RRC1}
\]
The arbitrary positive comparison unit \(\lambda\) is allowed only for the finite algebra. In the critical application all units are the original full Gaussian ones:
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_z w_R(z)G_G(0,z),\qquad
 V_R=\sum_{a,b}w_R(a)w_R(b)G_G(a,b),\quad R\ge1\text{ real}.
 \tag{RRC2}
\]
Here \(G=\mathbb Z^3\) has the prescribed critical free zero-field nearest-neighbor state. We do not change the center, width, normalization or support of this source.

The original probability \(P\) samples \((a,b)\) and independently \((x,y)\) under
\(\pi(a,b)=w_aw_bG_G(a,b)/V\), then the original independent currents with sources \((a\triangle b,\varnothing)\). Both ordered priors and all repeated physical labels are retained. The original nominal two-color NS rule runs to ordinary completion; no new stopping rule is introduced. Let
\[
 \bar\beta=(a,b,F,\eta_1,\eta_2),\quad
 \mathscr H_{\rm par}=\sigma(\bar\beta,x,y),\quad
 H=G\setminus F,\quad E=A_{\bar\beta}\cup V(F).
 \tag{RRC3}
\]
Deletion of edges retains every vertex and every target weight. The actual richer completed record retains queried integers and the stipulated proper history. The connected positive queried marked block is \(T\), and \(K\) is the complete root component of the actual union \(N=n_1+n_2\). SP3–5 give \(A\subseteq T\subseteq E\), \(T\subseteq K\), every queried edge touching \(A\), and
\(K=\bigcup\{C:C\text{ is a raw component of }N_H,\ C\cap T\ne\varnothing\}\).
Thus \(E\) includes terminal isolated vertices and the marked singleton of an empty repeated-pair trace.

SP's genuine completion and RPF3 give, conditional on this exact coarse field, two independent vacuum currents on \(H\), independent of the actual double-even queried union bits, which are independent Bernoulli(\(p\)). A queried edge from \(A\) to \(E\setminus A\) is double-even. This is disintegration of the actual integer samples at ordinary completion; it is not an added vacuum current or an auxiliary replacement of their future. Conditioning on an arbitrary richer integer selection would not preserve that assertion.

Append the original full \(K_G(N)\) physical kernel: independent fair signs \(q\) on complete raw components, independent coins \(1-e^{-2J}\) on equal-\(q\) original edges, and independent fair first-spin signs on the resulting augmented components. The second spin is \(q\sigma^1\). Write
\[
 U=M_1M_2/V,\quad
 Y_N=E_N[M_1^2]/V,\quad
 r_K(N)=E_N[Uq_K],\quad
 W_E=\sum_{z\in E}w_z,\quad Z=W_E/\lambda.
 \tag{RRC4}
\]
Throughout, \(E_N\) integrates this kernel on the indicated graph while holding the current record fixed. RPF13 gives \(0\le r_K\le Y_N\). For the original supported pair, \(a\in E\) and \(w_a>0\), so \(W_E>0\).

Let
\[
 \mathcal T_N=E_N[M_1M_2M_{w1_E}^1M_{w1_E}^2],\qquad
 D_N=\frac{\mathcal T_N}{\lambda V W_E},\qquad
 \mathcal J_L(j)=E_P[jD_N1_{\{Z\le L\}}],\quad L>0.
 \tag{RRC5}
\]
The unchanged PPD/MGC coefficient satisfies \(0\le D_N\le ZY_N\). It is the coefficient for the original pool channel
\(Y_z^i=\sqrt{\alpha_R w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i\), \(z\in E\), with independent unit Gaussian noises. The proof weights introduced below neither replace this profile nor enlarge the observer. The symbol \(Y_N\) in RRC4 is a scalar kernel moment, distinct from these channel observations.

## 2. A pointwise restoration and collision lemma

Fix an actual completed record, all actual queried counts, and both residual currents on \(H\). The present subsection is deterministic in these data; it asserts no ordering between current laws. Let \(\mathcal C_H\) be the raw components of \(N_H\), and let
\[
 S=\{C\in\mathcal C_H:C\cap T\ne\varnothing\}.
\]
Restoring the positive queried edges identifies exactly the components in \(S\) into the final root \(K\). Every other restored edge is a zero-current edge with one endpoint in \(A\subset K\). Let \(W=\sum_z w_z<\infty\).

For any graph with a fixed raw-component partition, integrate only the first-spin signs and write
\[
 b_H(q,\zeta)=\sum_{D\in\mathcal C(\Omega_H)}q_D W_D^2,\qquad
 r_C^H=\frac1V E_{q,\zeta}[b_Hq_C].
 \tag{RRC6}
\]
The denominator is the original \(V\), not \(V_H\). The sum is absolutely bounded by \(W^2\). The component-flip argument behind RPF4 shows that \(b_H\) is odd and coordinatewise nondecreasing in its independent raw signs with the augmentation coins fixed. Here is the needed direct verification. Remove a raw component \(C\) and keep the outside augmented graph. For sign \(s\in\{+,-\}\), let \(\mathcal B_s\) be its outside components of sign \(s\) touched by at least one successful potential coin from \(C\). Relative to the same outside value of \(b\), the new contribution is
\[
 s\left[\left(W_C+\sum_{D\in\mathcal B_s}W_D\right)^2
              -\sum_{D\in\mathcal B_s}W_D^2\right].
\]
Therefore the value with \(q_C=+\) minus the value with \(q_C=-\) is a sum of two nonnegative square differences, at least \(2W_C^2\). In particular \(r_C^H\ge W_C^2/V\ge0\), which is used when the seed probabilities are bounded below by \(p\). Simultaneously flipping every raw sign preserves eligible edges and negates \(b_H\). No current association has been invoked.

Hold \(q\) outside \(S\) and the original \(H\) coins fixed, and let \(b_+\) and \(b_-\) be \(b_H\) with all signs of \(S\) set respectively to plus and minus. The full-kernel root sign is a single fair sign \(Q\); its outside raw signs have exactly the law just specified. Couple all old coins. When \(Q=+\), every restored forced edge and every newly successful zero-current edge joins plus augmented components through the restored root, so each merge increases \(b\) by \(2W_DW_{D'}\) or zero. When \(Q=-\), each such merge decreases it by that amount. Additional zero-current edges are still incident to the root because every edge of \(F\) touches \(A\). Consequently
\[
 \boxed{\quad
 r_K(N)\ \ge\
 \frac1{2V}E_{q_{S^c},\zeta_H}[b_+-b_-].
 \quad}
 \tag{RRC7}
\]
This also includes an empty \(F\): its marked \(T=\{a\}\) still identifies the one residual root component. The extra full-graph augmentation coins are integrated on the left, and do not weaken the deterministic sign comparison.

Now choose any \(\mathscr H_{\rm par}\)-measurable probability weights
\(h_z\ge0\), \(\sum_{z\in E}h_z=1\). The set \(E\) is finite at each completed record. For \(z\in A\), put \(I_z=1\). For each \(z\in E\setminus A\), choose one queried anchor edge from \(A\) to \(z\) in a fixed deterministic edge order and let \(I_z\) be its actual positive union bit. These exterior edges are distinct. Thus \(I_z=1\) implies \(z\in T\), and conditional on \(\mathscr H_{\rm par}\),
\(P(I_z=1)\ge p\), independently of \(N_H\).

For the actual residual currents define the collision score
\[
 \mathscr C_h(N_H)
   =\sum_{z,t\in E}h_zh_t1_{\{z\leftrightarrow t\text{ in }N_H\}},
 \qquad 0<\sum_z h_z^2\le\mathscr C_h\le1.
 \tag{RRC8}
\]
This notation is unrelated to an ordinary FK cluster-mass square. Then
\[
 \boxed{\quad
 \sum_{z\in E}h_zI_z\,r_{C(z)}^H
       \ \le\ r_K(N)\sqrt{\mathscr C_h(N_H)} .
 \quad}
 \tag{RRC9}
\]
To prove this, at fixed residual currents and padding let
\(Q_h=\sum_z h_zI_z q_{C(z)}\). Its signs lie in \(S\). Conditional on outside signs and coins it has mean zero and
\[
 E_{q_S}Q_h^2=\sum_{z,t}h_zh_tI_zI_t1_{\{C(z)=C(t)\}}
             \le\mathscr C_h.
\]
Coordinatewise monotonicity places \(b_H(q)\) between \(b_-\) and \(b_+\). Centering it at their midpoint therefore gives
\[
 E_{q_S}[b_HQ_h]
  \le \tfrac12(b_+-b_-)\,E_{q_S}|Q_h|
  \le \tfrac12(b_+-b_-)\sqrt{\mathscr C_h}.
\]
Integrate outside signs and coins, divide by the original \(V\), and use RRC7. This proof permits overlapping seeds in the same raw component. It never adds the old coefficients of all merged components after successive fusions: such coefficients can change during fusion, so that shortcut is not justified by RPF5.

## 3. Averaging under the original law

For a fixed completed coarse record let \(G_H\) be the actual free covariance on the edge-deleted graph, and define
\[
 F_H(z)=\sum_u w_uG_H(u,z),\quad V_H=\sum_u w_uF_H(u),\qquad
 f_\beta(h)=\frac1V\sum_{z\in E}h_zF_H(z)^2,\quad
 c_\beta(h)=\sum_{z,t\in E}h_zh_tG_H(z,t)^2 .
 \tag{RRC10}
\]
The subscript \(\beta\) here abbreviates the whole coarse value including the original target marks if the rule \(h\) uses them. In particular \(c_\beta\ge\sum h_z^2>0\).

Two exact vacuum identities are
\[
 E_H^{0,0}r_{C(z)}^H=F_H(z)^2/V,\qquad
 P_H^{0,0}(z\leftrightarrow t)=G_H(z,t)^2.
 \tag{RRC11}
\]
One direct derivation uses the credited CFK kernel at repeated marks: under two vacuum currents, the full kernel outputs two independent free spins on \(H\). Conditional on raw currents, \(E[q_zq_t]\) is their raw connectivity indicator; unconditionally \(q_z=\sigma_z^1\sigma_z^2\), giving the second identity. For the first,
\(E[U_Hq_z]=V^{-1}\sum_{u,v}w_uw_vG_H(u,z)G_H(v,z)\), where \(U_H=M_w^1M_w^2/V\). This also proves the diagonal and isolated-vertex cases. There is no denominator \(G_H(x,y)\), and no infeasible sourced sector is sampled. Both identities use a vacuum kernel only on the actual residual graph in the already paid disintegration; the conclusion below is in the original sourced \(P\).

Let \(0\le j\le B<\infty\) be \(\mathscr H_{\rm par}\)-measurable, with \(B>0\), and fix \(L>0\). Set
\[
 g=jZ1_{\{Z\le L\}},\quad b=BL,\quad
 \mu=E_Pg,\quad a=E_P[g f_\beta],\quad d=E_P[g c_\beta],\quad
 \mathfrak v=E_P[gY_N\mathscr C_h(N_H)],\quad
 \mathcal R_L(j)=E_P[g r_K].
 \tag{RRC12}
\]
The letter \(b\) in this subsection is the deterministic density/gate cap, not a source label. No selected probability has been renormalized by \(\mu\). All these are expectations in the same original \(P\), and \(0\le g\le b\).

Independence of the genuine seed bits from the actual residual vacuum pair, followed by RRC9–11, gives
\[
 p\,a\le E_P[g r_K\sqrt{\mathscr C_h}],\qquad
 E_P[g\mathscr C_h]=d.
 \tag{RRC13}
\]
Cauchy–Schwarz in the finite positive measure \(g r_K\,dP\) and \(r_K\le Y_N\) now yield
\[
 p^2a^2
 \le \mathcal R_L(j)\,E_P[g r_K\mathscr C_h]
 \le \mathcal R_L(j)\,\mathfrak v .
 \tag{RRC14}
\]
RPF9's genuine-padding transfer for precisely this parity-measurable \(j\) and this same gate is \(\mathcal J_L(j)\ge p^2\mathcal R_L(j)\). We obtain the new finite-scale response bound
\[
 \boxed{\qquad
 \mathcal J_L(j)\ge p^4\,\frac{a^2}{\mathfrak v}.
 \qquad}
 \tag{RRC15}
\]
The denominator is a concrete original-law joint collision/physical-variance cost. It has not been bounded by a free \(H\)-spin variance or by a proper-\(Q\) moment.

If \(\mu=0\), then \(g=0\) almost surely and \(a=d=\mathfrak v=0\); the quotient in RRC15 is defined to be zero. If \(\mu>0\), then \(d>0\). Also \(Y_N\ge(\sum_z w_z^2)/V>0\), because its augmented-component square sum includes all diagonal terms, so \(\mathfrak v>0\). At fixed \(w\in\ell^1\), \(Y_N\le W^2/V\), which ensures finiteness. For the original full positive Gaussian, \(F_H(z)\ge w_z>0\) at every vertex, so \(a>0\) whenever \(\mu>0\). This gives a finite-scale positive number but supplies no uniform lower floor as \(R\) changes.

The designated IRM whole-chi and minimum-hit densities identified in RPF2 satisfy the coarse measurability and fixed bound used here. An arbitrary actual attachment density does not acquire that property from its name, and is treated separately in Section 5.

## 4. The paid exponential-moment form

MGC gives the original-law uniform bound
\[
 E_P e^{Y_N/8}\le3.
 \tag{RRC16}
\]
This is a statement in \(P\), not a selected conditional exponential bound. Let \(X=g\mathscr C_h\). Then \(0\le X\le b\) and \(E_PX=d\). For \(d>0\), the probability with density \(X/d\) has relative entropy at most \(\log(b/d)\). Jensen's inequality, or its elementary entropy variational inequality, implies
\[
 \mathfrak v=E_P[XY_N]\le8d\log(3b/d).
 \tag{RRC17}
\]
For completeness, under that probability Jensen applied to
\(e^{Y_N/8}/(X/d)\) gives
\(E[ Y_N/8]-E[\log(X/d)]\le\log E_P[e^{Y_N/8}1_{\{X>0\}}]\le\log3\);
the logarithmic density is at most \(\log(b/d)\). Zero values of \(X\) have zero tilted mass. This is only an analytic inequality; the original physical experiment is not changed.

Combining RRC15 and RRC17 gives the completely paid bound
\[
 \boxed{\qquad
 \mathcal J_L(j)\ \ge\
 \mathcal L_{\rm exp}(j,h,L)
 :=\frac{p^4a^2}{8d\log(3BL/d)} .
 \qquad}
 \tag{RRC18}
\]
The value is zero when \(\mu=0\). Otherwise \(0<d\le\mu\le BL\), so its logarithm is positive. The precise magnitude, and the limitations below, are part of the statement.

## 5. Cost for a general actual pre-color density

Let \(j\ge0\) be any integrable actual pre-color density on the same completed original \(P\). It may depend on queried magnitudes, the full current record, or an auxiliary restriction already projected onto that record. It is not permitted to depend on subsequently sampled physical colors or Gaussian observations. Fix a truncation cap \(B>0\) and define, using the same original \(P\),
\[
 \eta=j\wedge B,\qquad
 \bar\eta=E_P[\eta\mid\mathscr H_{\rm par}],\qquad
 e_{B,q}=\|\eta-\bar\eta\|_{L^q(P)},\quad
 q>1,\quad q'=\frac q{q-1},\quad
 H_q=\frac{8q'}e\,3^{1/q'} .
 \tag{RRC19}
\]
The norm is finite because both bounded densities lie in \([0,B]\). MGC's RRC16 and
\(y^{q'}\le(8q'/e)^{q'}e^{y/8}\) imply \(\|Y_N\|_{q'}\le H_q\).
Since \(D_N1_{\{Z\le L\}}\le LY_N\), ordinary Hölder gives
\[
 \left|\mathcal J_L(\eta)-\mathcal J_L(\bar\eta)\right|
       \le LH_q e_{B,q}.
 \tag{RRC20}
\]
Nonnegativity of the same \(D_N\) gives \(\mathcal J_L(j)\ge\mathcal J_L(\eta)\). Apply RRC12 to \(\bar\eta\), retaining the original \(h,E,w,V,\lambda\), and denote its numbers by \(a_B,d_B,\mathfrak v_B\). Then
\[
 \boxed{\quad
 \mathcal J_L(j)\ge
 \left(\frac{p^4a_B^2}{\mathfrak v_B}-LH_qe_{B,q}\right)_+
 \ \ge\
 \left(\mathcal L_{\rm exp}(\bar\eta,h,L)-LH_qe_{B,q}\right)_+ .
 \quad}
 \tag{RRC21}
\]
The zero-mass convention is the one already specified. This comparison does not identify \(\bar\eta P\) with the actual selected experiment; it pays their response difference. For a bounded parity-measurable density, choosing its actual cap gives zero error. For a general attachment density, neither smallness nor scale decay of \(e_{B,q}\) has been proved. Fixed \(1<q<2\) is allowed with the displayed cost, but that range creates no large-pool tail theorem by itself. The general Hölder mechanism is old; the new application is to RRC15–18. No monotonicity of normalized selected projection energy under replacing \(j\) by \(\eta\) is asserted.

## 6. Two precise limits of these certificates

### 6.1 The paid logarithmic certificate vanishes at bounded cap and gate

Under two independent free \(H\)-spin replicas let
\(Q_h=\sum_{z\in E}h_z\sigma_z^1\sigma_z^2\) and
\(U_H=M_w^1M_w^2/V\). Their means vanish and
\[
 E[U_HQ_h]=f_\beta,\quad E Q_h^2=c_\beta,\quad
 E U_H^2=(V_H/V)^2,\qquad
 f_\beta^2\le (V_H/V)^2c_\beta\le c_\beta.
 \tag{RRC22}
\]
This fresh vacuum spin experiment is used only to evaluate deterministic coefficients of the original record. It is not the selected physical law of Section 1.

For the original Gaussian, GM5 and ferromagnetic edge-deletion monotonicity give \(F_H(z)\le F_G(z)\le\lambda_R\). Hence, with \(\epsilon_R=\lambda_R^2/V_R\),
\[
 f_\beta\le\epsilon_R,\qquad
 a\le\mu\epsilon_R,\qquad a^2\le\mu d.
 \tag{RRC23}
\]
The last inequality is Cauchy–Schwarz applied to RRC22 in \(g\,dP\). In particular one cannot demand a squared-capacity gain \(c_\beta\ll f_\beta^2\): the exact vacuum covariance already forbids it.

Assume \(0<\epsilon_R\le1\), as holds eventually by the all-real critical Gaussian estimate recalled in PPD8. For \(\mu>0\),
\[
 0\le\mathcal L_{\rm exp}
 \le\frac{p^4\mu}{8\log\!\bigl(3BL/(\mu\epsilon_R^2)\bigr)}
 \le\frac{p^4BL}{8\log(3/\epsilon_R^2)}.
 \tag{RRC24}
\]
To verify the first upper bound without optimizing random parameters, split at \(d_0=\mu\epsilon_R^2\). If \(d\le d_0\), use \(a^2\le\mu d\). If \(d\ge d_0\), use \(a^2\le\mu^2\epsilon_R^2\) and that \(d\log(3BL/d)\) is increasing for \(0<d\le\mu\le BL\); its derivative is at least \(\log3-1>0\). Both cases give the same displayed value. The \(\mu=0\) bound is immediate.

Thus, when \(B,L\) remain bounded and \(\epsilon_R\to0\), the paid number in RRC18 tends to zero. This upper bound on a lower certificate is not an upper bound on \(\mathcal J_L\), \(\mathcal R_L\), or native energy. For growing caps or gates the explicit \(BL\) cost remains, and RRC24 alone no longer asserts decay.

### 6.2 The fresh overlap capacity is already charged to NPF

Let the old full-pool fresh-field prediction of NPF7 be
\[
 q_\beta^{\rm full}
 =\frac1V E_H\!\left[E_H(M_w\mid\sigma_E)^2\right],
 \qquad 0\le q_\beta^{\rm full}\le V_H/V\le1.
\]
Its whole-pool budget NPF8 is
\(E_P q_\beta^{\rm full}\le\delta/p\); the independent original target prior integrates to one before any bounded density domination. This result includes all isolated and repeated-label cases.

The variable \(Q_h\) in RRC22 is measurable in the two independent observations \((\sigma_E^1,\sigma_E^2)\). Conditional independence of the two fresh replicas gives
\[
 E_H\!\left[E_H(U_H\mid\sigma_E^1,\sigma_E^2)^2\right]
        =(q_\beta^{\rm full})^2.
\]
Cauchy–Schwarz against \(Q_h\), with \(c_\beta>0\), therefore proves the direct NPF consequence
\[
 \frac{f_\beta^2}{c_\beta}
      \le(q_\beta^{\rm full})^2\le q_\beta^{\rm full},\qquad
 \frac{a^2}{d}
      \le E_P\!\left[g\,\frac{f_\beta^2}{c_\beta}\right]
      \le BL\,\frac{\delta}{p}.
 \tag{RRC25}
\]
These hold for any measurable choice of \(h\), including dependence on the original target marks. No general nonlinear Bernoulli-thinning inequality is needed: NPF already paid the whole possible pool through its hitting-form comparison.

In particular,
\[
 \mathcal L_{\rm exp}\le
       \frac{p^3BL\,\delta}{8\log3}.
 \tag{RRC26}
\]
On a family on which the original \(\delta_R\) actually tends to zero, at fixed cap and gate this second upper bound also vanishes. It does not establish any collapse family or any intersection with a positive attachment-mass family. The fresh-field capacity \(a^2/d\) cannot have a fixed positive floor there. NPF owns the fresh prediction budget; RRC25 is its explicit application to this candidate's overlap certificate, not a new whole-pool prediction theorem.

The exact cost \(\mathfrak v\) in RRC15 has not been bounded above by a scale-small quantity proportional to \(a^2\). Nor has a scale-independent lower bound on \(\mathfrak v/d\) been used to turn RRC25 into an upper bound on RRC15. Such deductions would require their own estimates. The restored-root oscillation in RRC7 can contain response missed by the particular linear overlap statistic \(Q_h\); this manuscript does not upper-bound that omitted response. A possible further route must control the actual mixed cost, or retain additional restored response, rather than relabeling the fresh-field capacity as a paid positive native amplitude.

## 7. Fixed-scale completion, support and history

The finite pointwise proof precedes any limiting argument. At the prescribed critical state, SP's completed parity records have finite \(F,A,E,T\). Its actual residual vacuum law on each finite-edge-deleted \(H\) is the required one. The fixed-source component and full physical-kernel passage uses CFK's complete-component total variation and SP's finite-edge-deletion extension, not convergence of local current cylinders alone. In particular the finitely many residual raw components meeting \(E\) are complete components. The set \(S\) is finite, and forcing its signs changes only a finite union of raw components and their finitely many incident edges. Every root color used in RRC7 is a color of the actual full raw component.

The fixed-deletion transfer has a concrete reason. For a fixed finite \(F\), the double-vacuum law on \(H\) is the double-vacuum law on \(G\) conditioned on both currents vanishing on \(F\); this local event has a strictly positive probability in the finite-box passage and its limit. Complete-component convergence therefore survives that fixed conditioning. The physical kernel on \(H\) uses the same raw colors and old coins with the \(F\) coins omitted. This is the fixed-hole construction already invoked by SP, and gives no stochastic comparison between independently sampled sourced current supports.

Alternatively, once that complete critical law is constructed, the pointwise proof applies to it directly. Absolute bounds \(|b|\le W^2\), \(Y_N\le W^2/V\) and \(\mathscr C_h\le1\) permit summable targets; component-flip comparisons concern only finitely many seeded components. The vacuum identities follow from the same fixed-deletion kernel, and nonnegative sums or bounded fixed-scale limits give RRC10–11. Finite-support spin approximation gives the conditional prediction step by \(L^2\) contraction. There is no assumption that all full infinite current configurations form a countable state space.

For each fixed real \(R\), first take the free outer-volume limit with finite source support and fixed realized finite record, then recover the entire \(w_R\) with its original normalization. CFK F22 supplies the same-background marked-law truncation error \(1-V_{\rm cut}/V\) for one ordered prior; retaining the independent target prior gives the corresponding product error, at most \(2(1-V_{\rm cut}/V)\). Appending the same original current and observation kernels preserves that control. This is not total variation of the entire infinite configuration while the outer volume changes. Arbitrary fixed measurable density and seed rules are interpreted on the constructed limiting original probability; no continuity of an arbitrarily varying finite-volume rule is presumed. The Gaussian support is complete before \(R\) grows.

For histories obtained by actual completed nonnegative decrement sums, the only input used here is their true projected density on that completed \(P\). The original \(k<\nu\) convention, crossing answer, proper stop and retained history therefore stay in that input. RRC15 additionally requires the precise coarse measurability furnished by RPF for its designated IRM densities. RRC21 pays a distinct error when that measurability is unavailable. We have not replaced answered losses by compensators, restarted after a proper-\(Q\) prefix, removed an overshoot or introduced a new stopping identity.

All finite-scale constants in the new inequalities are explicit. Their Gaussian all-real use has only the scales already covered by GM5, PPD's \(\epsilon_R\to0\), and the original model. Any separate attachment-selection theorem keeps its own scale, support and mask conditions. No fixed or growing gate is asserted to retain positive response, and there is no conversion from a statement about the first-current FK law to one about the full original \(K_G\) law.

## 8. Attribution and the unresolved interface

The companion source ledger binds sixteen complete main/review bodies, 3545 distinct LF newly read in this stage. SP owns the original ordinary law, parity geometry, genuine padding, exact deficit budget and fixed-deletion passage. CFK supplies the exact vacuum physical-kernel identification and complete-current/fixed-source construction; its earlier FE/ID and colored-FK dependencies are not counted as new readings or new votes here. RPF owns the root coefficient, two-root fixed-kernel fusion, its special IRM coarse-measurability proof and the genuine-padding transfer \(\mathcal J_L\ge p^2\mathcal R_L\). PPD/MGC own the actual pool normalization, mixed positivity, \(D_N\le ZY_N\), and the original exponential moment. GM5 supplies the original Gaussian row bound; none of its IIC-overlap claims is used. NPF owns the whole-pool fresh-field prediction budget applied in RRC25.

FNC and its complete review were read to test the tempting native-variance route. Their variance decomposition has a signed comparison term; the finite C4 example can make it negative. It is therefore not used as a positive input here. Root-coefficient monotonicity also gives no stochastic ordering of current laws and no sign for a selection covariance. The possible additive multi-fusion shortcut and a proposed capacity gain beyond \(f^2\le c\) were rejected during author analysis, before freezing.

Within the stated directly read scope, the new object is RRC7–15's restoration/collision comparison and its exact original-law averaging, together with the explicit density comparison and the carefully separated diagnoses RRC24–26. This is not a repository-wide priority claim. It proves no uniform original root high moment, no positive native variance excess, no scale-compatible positive \(\mathcal J_R\), and none of the original non-Gaussian full-mesh or conformal conclusions. Zero mathematical programs, enumerations, simulations, imported helpers or remote writes were used; only direct analytic proofs and self-written text/identity metadata work were performed. All earlier frozen own objects and every peer file remain unchanged.
