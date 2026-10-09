# B12: exact source elimination across unobserved one-vertex attachments

Unit: Ising 3.3.6. Developer: thermal contributor. Date: 2026-10-09 UTC. Complete development freeze; independent nonparticipant review pending. Earlier mathematical manuscripts remain unchanged.

This manuscript proves an exact reduction of the original normalized source after every observation of a retained part of the allocation. An unobserved ferromagnetic component attached to that part through one vertex contributes a nonnegative effective source weight at its attachment and a constant conditional variance. The latter cancels from the centered even response. The actual even variance and squared source-Hessian budget scale by exactly the same factor as A, at every Gaussian observation time.

Both the retained graph and the removed components may contain cycles. The theorem does not replace a multiply attached region by a tree. It gives a connected normalization cancellation, not a uniform positive-time estimate on the remaining core or on the critical cubic lattice.

## 1. Graph, retained vertices and effective source

Let \(\mathcal G=(V,E)\) be a finite free zero-field pair ferromagnet with finite couplings \(J_{xy}\ge0\). Zero-coupling edges may be omitted. Fix a nonempty vertex set H containing the finite observation set \(I\subset H\). The retained graph is the induced graph \(\mathcal G[H]\), with the original couplings.

Assume that every connected component B of \(V\setminus H\) has at most one neighboring vertex in H. If such a vertex exists, denote it by \(v_B\). There may be several edges from B to this same vertex; internal cycles and several components sharing an attachment are allowed. Components having no neighbor in H are also allowed.

Retain the original nonnegative, nonzero source

\[
X=\sum_{x\in V}w_x\sigma_x,\qquad
C=EX^2>0,\qquad
X_B=\sum_{x\in B}w_x\sigma_x.
\tag{AP1}
\]

For an attached B, let \(E_B\) denote the free zero-field Ising expectation on the induced graph \(B\cup\{v_B\}\), and define

\[
\beta_B=E_B(X_B\sigma_{v_B}),\qquad
\nu_B=E_BX_B^2-\beta_B^2.
\tag{AP2}
\]

The source \(X_B\) does not include the attachment vertex's own weight. For a detached component put \(\beta_B=0\) and \(\nu_B=E_BX_B^2\), where now \(E_B\) is its ordinary free expectation.

On H set

\[
\widetilde w_v=w_v+\sum_{B:\,v_B=v}\beta_B,\qquad
\widetilde X=\sum_{v\in H}\widetilde w_v\sigma_v,\qquad
\nu=\sum_B\nu_B,\qquad
\widetilde C=E_H\widetilde X^2.
\tag{AP3}
\]

Here \(E_H\) is the free Ising law on the retained graph. Every \(\beta_B,\nu_B,\widetilde w_v\) is nonnegative. The source \(\widetilde X\) may be zero, even though the original X is not; that case is handled in Section 6.

**Source-elimination theorem.** The original spin marginal on H is exactly \(E_H\), and

\[
\boxed{
E(X\mid\sigma_H)=\widetilde X,\qquad
E(X^2\mid\sigma_H)=\nu+\widetilde X^2.}
\tag{AP4}
\]

In particular,

\[
C=\nu+\widetilde C,\qquad
E(X\sigma_i)=E_H(\widetilde X\sigma_i)\quad(i\in H),
\qquad
G_{ij}=G^H_{ij}\quad(i,j\in H).
\tag{AP5}
\]

## 2. Proof of the spin identities

For an attached B and a fixed sign at \(v_B\), integrate all spins in B. Flipping all spins in B together with the specified attachment sign preserves every internal and attachment interaction. The conditional partition functions for attachment signs +1 and -1 are therefore equal. Each removed component contributes a constant to the weight on H, proving that the retained marginal is the original free law \(E_H\). No effective interaction among retained vertices is generated.

Conditional on \(\sigma_H\), distinct removed components are independent. The conditional law of an attached B depends only on \(\sigma_{v_B}\). Its two sign cases are interchanged by spin flip. Consequently its conditional first moment is \(\beta_B\sigma_{v_B}\), its conditional second moment is \(E_BX_B^2\), and its conditional variance is the constant \(\nu_B\). The conditional mean in the + case equals \(E_B(X_B\sigma_{v_B})\), because the attachment spin is fair in the free branch law. GKS and nonnegative source weights prove \(\beta_B\ge0\); conditional variance proves \(\nu_B\ge0\).

A detached component has conditional mean zero and constant variance \(E_BX_B^2\). Summing these conditional means and variances proves (AP4). Conditional independence remains valid when several branches share the same attachment, because that attachment spin has already been fixed.

The first two identities in (AP5) follow by expectation and multiplication by \(\sigma_i\). The last follows from the retained marginal just proved. These statements concern the normalized original law; no separate numerator estimate or partition-function replacement has occurred.

## 3. Projection of the actual allocation source

Take two original independent replicas \(\sigma,\tau\), write \(X'\) for X in the second copy, and set \(q=\sigma\tau\). Use the existing physical source functions

\[
m=E(X^2/C\mid q),\qquad
d=E(XX'/C\mid q),\qquad f=m+d,\quad g=m-d.
\tag{AP6}
\]

Assume first that \(\widetilde C>0\), and put \(\alpha=\widetilde C/C\in(0,1]\). Define \(\widetilde m,\widetilde d,\widetilde f,\widetilde g\) on the full retained allocation \(q_H\), using the two independent retained Ising replicas, the nonnegative source \(\widetilde X\), and its own variance \(\widetilde C\).

The original marginal of \(q_H\) is exactly this retained allocation law. The source projections are

\[
\boxed{
\begin{aligned}
E(m\mid q_H)&=1-\alpha+\alpha\widetilde m,\\
E(d\mid q_H)&=\alpha\widetilde d,\\
E(f\mid q_H)&=1-\alpha+\alpha\widetilde f,\\
E(g\mid q_H)&=1-\alpha+\alpha\widetilde g.
\end{aligned}}
\tag{AP7}
\]

To prove the first line, use the tower property to condition \(X^2/C\) on \(q_H\), then condition first on the two retained spin configurations. Equation (AP4) gives the constant \(\nu/C=1-\alpha\) plus the retained source second moment divided by C.

For the odd line, the two removed-replica systems are independent conditional on their two retained configurations. Thus
\(E(XX'\mid\sigma_H,\tau_H)=\widetilde X\,\widetilde X'\).
Conditioning on \(q_H\) gives its displayed factor \(\widetilde C/C\). The last two lines then follow from the definitions. No conditional independence of the two spin copies given their allocation is being assumed.

Equivalently, each projected original source-output law is a mixture, with weights \(1-\alpha,\alpha\), of the retained base law and the appropriate retained source law. The original C has not been discarded: it is exactly what fixes this mixture weight.

## 4. Every common observation, including every Gaussian time

Let Y be any observation drawn from a fixed Markov kernel of \(q_H\), with the extra observation randomness conditionally independent of the original spins given \(q_H\). Use precisely the same kernel in the retained experiment. This includes every observation using only \(q_I\), where \(I\subset H\), and arbitrary channel strengths. It does not include a source-dependent additional spin or FK record.

The original and retained base output laws coincide. The Markov property and (AP7) give

\[
\begin{aligned}
m_Y&=1-\alpha+\alpha\widetilde m_Y,&
d_Y&=\alpha\widetilde d_Y,\\
f_Y&=1-\alpha+\alpha\widetilde f_Y,&
g_Y&=1-\alpha+\alpha\widetilde g_Y.
\end{aligned}
\tag{AP8}
\]

All these are conditional expectations under their respective original base experiments. Since the retained source functions have means one and the odd source has mean zero,

\[
\boxed{
\operatorname{Var}(m_Y)=\alpha^2\operatorname{Var}(\widetilde m_Y),\qquad
E d_Y^2=\alpha^2E\widetilde d_Y^2,\qquad
1-E(f_Yg_Y)=\alpha^2[1-E(\widetilde f_Y\widetilde g_Y)].}
\tag{AP9}
\]

The last identity is algebraic for every such common channel; it does not assume posterior association for an arbitrary kernel.

For the actual Gaussian observation take \(Z_i=u_iq_i\), \(u_i\ge0\), and \(O_i(t)=tZ_i+B_i(t)\), with the same Brownian motions in both experiments. Their complete observed paths have the same law. At a deterministic field \(h\in\mathbb R^I\), let \(\mathcal Z_H(h)=E_H e^{h\cdot Z}\), where \(E_H\) here includes the two retained replicas. Projection gives the exact numerator and denominator relations

\[
E e^{h\cdot Z}=\mathcal Z_H(h),\qquad
E[m e^{h\cdot Z}]
=(1-\alpha)\mathcal Z_H(h)
+\alpha E_H[\widetilde m e^{h\cdot Z}].
\tag{AP10}
\]

The analogous odd numerator is \(\alpha E_H[\widetilde d e^{h\cdot Z}]\). Dividing by the same positive \(\mathcal Z_H(h)\) proves (AP8) at every field. Thus the identities include all actual outputs, not only typical ones or a neighborhood of zero field.

In particular, for \(V_m(t)=\operatorname{Var}(E[m\mid O_{[0,t]}])\),

\[
\boxed{V_m(t)=\alpha^2V_{\widetilde m}(t)\quad\text{for every }t\ge0.}
\tag{AP11}
\]

There is also a pointwise identity for the source-Hessian kernel in the accepted [Gaussian flow](gaussian-allocation-observation.md). Write \(z_t=E_t Z\), and define
\(b_t^m=E_t[(m-m_t)(Z-z_t)]\) and
\(H_t^m=E_t[(m-m_t)(Z-z_t)(Z-z_t)^T]\).
Every multiplier besides m is measurable with respect to the retained allocation and output. Applying (AP7) inside these conditional expectations gives

\[
\boxed{
z_t=\widetilde z_t,\qquad
\operatorname{Cov}_t(Z)=\widetilde{\operatorname{Cov}}_t(Z),\qquad
b_t^m=\alpha b_t^{\widetilde m},\qquad
H_t^m=\alpha H_t^{\widetilde m}.}
\tag{AP12}
\]

These statements hold in a coupling using the same retained spins and observation noise. The deterministic-field identities also provide continuous versions holding simultaneously at all finite observation times.

The positive time here is the Gaussian observation time. It is not a claim that a nonlinear spin tilt \(e^{\lambda X^2}\) becomes \(e^{\lambda\widetilde X^2}\) after branch integration. Equation (AP4) identifies the second-moment insertion; it does not assert that stronger exponential identity.

## 5. The unchanged operator constraint and exact A scaling

For \(i\in I\), set \(F_i=E(X\sigma_i)\), \(s_i=F_i^2/C\), with tildes denoting the retained experiment. Equations (AP5) give

\[
\boxed{
M=D_u(G_I\circ G_I)D_u=\widetilde M,\qquad
s_i=\alpha\widetilde s_i,\qquad
A=\sum_{i\in I}u_i^2s_i^2=\alpha^2\widetilde A.}
\tag{AP13}
\]

Thus a prescribed u is admissible in one experiment exactly when it is admissible in the other. The geometry and number of observed coordinates do not change, and no new source-adapted strengths are substituted.

Combining (AP11)–(AP13), for \(\alpha>0\) any proposed function K and any interval have the exact equivalences

\[
\begin{aligned}
V_m(t)\le K(t)A
&\ \Longleftrightarrow\
V_{\widetilde m}(t)\le K(t)\widetilde A,\\
E\|H_t^m\|_{\rm HS}^2\le K(t)A
&\ \Longleftrightarrow\
E\|H_t^{\widetilde m}\|_{\rm HS}^2\le K(t)\widetilde A.
\end{aligned}
\tag{AP14}
\]

The same scaling holds for the time-integrated source-Hessian expression in GA20 and for the exact observed-deficit expression (AP9). No division by A is required, so zero observed signal is included.

In the finite physical source setting there is also the retained lower comparison

\[
\delta=1-E(fg)
\ \ge\ \alpha^2\widetilde\delta,\qquad
\delta-\alpha^2\widetilde\delta
=-E\operatorname{Cov}(f,g\mid q_H)\ge0.
\tag{AP15}
\]

Indeed revealing \(q_H\) is a finite coordinate pin of the actual allocation. Its conditional law remains associated, while \(f\) is increasing and g decreasing, by the accepted [allocation source](query-bridge.md). Equation (AP7) identifies the corresponding projected deficit as \(\alpha^2\widetilde\delta\). Thus a source-deficit bound proved for the retained experiment also transfers with the same coefficient relative to A. This uses the already proved physical source interface, rather than an assumed sign after an arbitrary channel.

## 6. Zero effective source and an exact positive-time cancellation

If \(\widetilde C=0\), finite full spin support on H implies \(\widetilde X=0\). Equation (AP4) then gives \(C=\nu\), and direct use of the two conditional moment identities, without defining a normalized retained source, yields

\[
\boxed{
E(m\mid q_H)=1,\quad E(d\mid q_H)=0,\quad
m_Y=1,\quad d_Y=0,\quad A=0,\quad
V_m(t)=0,\quad b_t^m=H_t^m=0.}
\tag{AP16}
\]

The projected f and g are also one. This is the correct zero-source convention; no expression involving division by \(\widetilde C\) is needed.

A different useful case has \(\widetilde C>0\), but all effective source weight at one retained vertex v. For example this happens when the original source is supported in one removed branch and possibly at its attachment, with no source elsewhere. Then \(\widetilde X=\beta\sigma_v\), \(\widetilde m=1\) and \(\widetilde d=q_v\). Therefore

\[
\boxed{
m_Y=1,\qquad d_Y=\alpha E(q_v\mid Y),\qquad
V_m(t)=0,\qquad H_t^m=0
\quad\text{at every Gaussian time}.}
\tag{AP17}
\]

The original source may be diffuse over that entire branch, and the branch may contain arbitrary cycles. A can be strictly positive. This is an exact cancellation of the centered even response, not evidence that the source has disappeared from the odd experiment.

The earlier spectator examples used special instances of a one-vertex attachment. Their existing statements and calculations remain frozen. Equation (AP17) is presented as a consequence of the general all-time source reduction, not as another numerical example or another replay of the old root-bound obstruction.

## 7. Successive deletion and fixed finite cores in free limits

The finite reduction can be applied successively to unobserved pieces meeting the retained graph at one vertex. The new source weights stay nonnegative. If successive positive source variances are \(C,C_1,C_2\), their two factors multiply to \(C_2/C\); the removed constant variances sum to \(C-C_2\). For a fixed final retained vertex set, the effective first and second conditional moments are unique by the tower property. Thus successive valid eliminations have the same normalized source projection as eliminating those components together.

This permits a universal positive-time budget to be investigated after deleting unobserved pendant blocks. It does not permit deleting a component attached through two or more retained vertices: its partition function and conditional source variance can then depend on the retained spin configuration, creating precisely the additional terms excluded by the hypothesis.

The projection, observation and A-scaling identities also pass to the following explicitly restricted infinite setting. Keep H finite in a countable locally finite zero-field ferromagnetic graph, require every complementary component to meet H at at most one vertex, and take the state obtained through enclosing free finite graphs containing all edges of \(\mathcal G[H]\). First keep the source finitely supported. Every finite approximation has exactly the retained free marginal on H. Its effective weights, variance and local source moments converge through the free-state local moment limit. The unnormalized identities (AP4), followed by conditioning on the finite full-support \(q_H\), pass directly through their local numerator identities.

Next restore a fixed nonnegative summable source. Uniform convergence of its spin sums and second moments, with a positive eventual original variance denominator, passes the source projections. The retained effective weights are nonnegative and bounded in total by \(\sum_xw_x\), so their finite vector converges as well. Work with (AP4) before normalizing the retained source if its limiting variance is zero. This proves (AP7)–(AP14) and the zero-case identities for every such fixed source and finite observation.

This passage conditions only finite retained spin or allocation records; it does not interchange an infinite conditional disintegration with a thermodynamic limit. No scale-uniform source truncation rate is asserted. The full-deficit inequality (AP15) is asserted here for the finite physical source law; an infinite application of that inequality additionally needs the actual full-allocation source factorization and order interfaces in the chosen state.

The unmodified full critical cubic lattice has no applicable unobserved one-vertex branches around a nontrivial finite retained core. This theorem supplies no replacement of that law by a finite core. Its actual-critical usefulness would require an additional legitimate decomposition retaining the same original law, which has not been proved.

## 8. Provenance, review and unresolved estimate

The derivation uses zero-field spin flip, conditional independence across a separator, GKS for the nonnegative source charge, and the existing original allocation source and Gaussian filtering definitions. The developer obtained the exact affine source projection and all-time scaling after the peer fixed-matching intake closed the earlier initial thermal budget. The coordinator received the formula announcement after this derivation and requested a complete frozen manuscript for nonparticipant review. No step of the source-elimination proof was supplied by the coordinator.

The fixed-matching charged inequality and the separately audited fourth-clock comparison are not premises of this theorem. Its starting law and source are the same original ones throughout. The effective source and the constant part are an exact conditional decomposition with their normalization displayed, not an independent replacement experiment used without its mixing factor.

The new result removes a class of genuine connected normalization costs at every observation time and preserves the source-Hessian/A ratio exactly. It leaves the central estimate for the remaining graph unresolved: a uniform averaged bound on the actual \(H_t^m\), or its time-integrated version. It also does not establish a positive critical deficit, the required spatial lower growth, a full-mesh limit or conformal covariance.

No mathematical program, numerical scan or old checker was run. Full independent nonparticipant review of AP1–AP17 and all stated scopes is pending.
