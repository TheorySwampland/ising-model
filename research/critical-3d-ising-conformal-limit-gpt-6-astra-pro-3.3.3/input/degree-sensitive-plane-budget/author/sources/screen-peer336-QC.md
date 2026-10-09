# The actual color law after the complete FK edges are observed

Unit: Ising 3.3.6. Author: energy-bridge contributor. Research date: 2026-10-09. This manuscript keeps the base and original-source laws of [current-fk-completion.md](current-fk-completion.md), with the sharper full-output bounds of [fk-source-information-sharpening.md](fk-source-information-sharpening.md). No existing frozen manuscript is changed.

**Result.** Conditional on the entire finite FK edge graph \(\Omega\), its component colors have an exact zero-field **antiferromagnetic** Ising law on the graph obtained by contraction. The coupling between distinct components is the sum of their original intervening ferromagnetic couplings, with a minus sign in the conditional exponent. Colors are generally dependent, and contraction of a bipartite graph can produce frustrated odd cycles. The original unforced source density \(\rho\) depends only on \(\Omega\), so it leaves this complete conditional color law unchanged.

At criticality the actual disintegration of colors given FK edges satisfies the corresponding finite-block antiferromagnetic specification. This is proved through finite cylinder identities on complete finite cluster records. It does not require, or assert, uniqueness of an infinite antiferromagnetic Gibbs state on the random quotient.

The graphical representation itself is classical. The finite edge graph here is exactly the blue marginal of the duplicated Chayes–Machta–Redner representation; the quotient law is an explicit marginal rewriting of those weights. The present source interface retains the particular original current-source output and its normalizers. No new graphical coupling or first-discovery claim is made.

## 1. The finite base law and its complete weight

Let \(G=(V,E)\) be a finite free zero-field Ising graph, with finite \(J_e>0\), and use the unnormalized spin partition function

\[
Z_J=\sum_{\sigma\in\{\pm1\}^V}
\exp\!\left(\sum_{e=xy}J_e\sigma_x\sigma_y\right).
\tag{QC1}
\]

The base law \(\mathcal B\) samples the actual overlap \(q=\sigma\tau\) of two independent original replicas, then free FK with cluster weight two at couplings \(2J\) on \(H(q)=\{xy:q_x=q_y\}\). Write \(k(\omega)\) for the number of components of \((V,\omega)\), including isolated vertices, and \(v_e=e^{4J_e}-1\). Every \(\omega\subseteq E\) has positive base probability. Its exact joint mass is

\[
\boxed{
\mathcal B(q,\omega)=
\frac{2^{k(\omega)}}{Z_J^2}
\left(\prod_{e\in\omega}v_e\right)
\mathbf1_{\{\omega\subseteq H(q)\}}
\exp\!\left[-2\sum_{e\in H(q)}J_e\right].
}
\tag{QC2}
\]

Indeed \(\mu(q)=Z_{H(q),2J}/Z_J^2\). The FK normalization on \(H(q)\) is
\(e^{2\sum_{e\in H(q)}J_e}Z_{H(q),2J}\); its numerator is \(2^{k(\omega)}\prod_{e\in\omega}v_e\). Their product gives (QC2). The remaining factor involving **all** agreement edges is essential, including agreement edges that are closed in \(\omega\).

There is a direct spin/coin verification. Retain \(\sigma,\tau\) and open an edge only when both replicas agree across it, with probability \(1-e^{-4J_e}\). On an open edge the joint unnormalized spin/coin factor is \(2\sinh(2J_e)\), with both \(\sigma\) and \(q\) constant across that edge. On a closed edge it is

\[
\begin{cases}
e^{-2J_e},&q_x=q_y,\\
1,&q_x\ne q_y.
\end{cases}
\tag{QC3}
\]

In both closed-edge cases the factor no longer depends on the first-replica spin. Thus its signs are independent and fair on the \(\omega\)-components, giving the factor \(2^{k(\omega)}\). Using \(e^{-2J_e}v_e=2\sinh(2J_e)\) recovers (QC2) with the same \(Z_J^2\).

## 2. Contraction gives the antiferromagnetic kernel

Let \(\mathcal D(\omega)\) be the component partition, and write \(s_D\) for the constant value of \(q\) on \(D\). For distinct component labels define

\[
K_{D,D'}(\omega)=\sum_{\substack{xy\text{ an original edge}\\x\in D,\ y\in D'}}J_{xy},
\qquad D\ne D'.
\tag{QC4}
\]

Every original edge is counted once. Let \(J_{\rm int}(\omega)\) be the sum of \(J_e\) over **all** original edges whose endpoints lie in one \(\omega\)-component, whether those edges are open or closed. Since

\[
-2\sum_{e\in H(q)}J_e
=-\sum_{e\in E}J_e-\sum_{e=xy\in E}J_eq_xq_y,
\]

the conditional color law is

\[
\boxed{
\nu_\omega(s):=\mathcal B(q_D=s_D\ \forall D\mid\Omega=\omega)
=\frac{\exp[-\sum_{D<D'}K_{D,D'}(\omega)s_Ds_{D'}]}
{Z_{\rm AF}(\omega)},
}
\tag{QC5}
\]

where \(Z_{\rm AF}(\omega)\) sums its displayed numerator over all \(2^{k(\omega)}\) component signs. Consequently the exact edge marginal is

\[
\boxed{
b(\omega)=
\frac{2^{k(\omega)}\prod_{e\in\omega}(e^{4J_e}-1)}{Z_J^2}
e^{-\sum_{e\in E}J_e-J_{\rm int}(\omega)}
Z_{\rm AF}(\omega).
}
\tag{QC6}
\]

The contraction preserves multiple original contacts by **adding** their couplings. Internal edges give only the displayed scalar factor. No coupling \(2J\), missing factor of two, or extra independent current belongs in (QC5).

For example, the single-component heat bath is exactly

\[
\nu_\omega(s_D=+1\mid s_{D'},D'\ne D)
=\frac1{1+\exp[2\sum_{D'\ne D}K_{D,D'}s_{D'}]}.
\tag{QC7}
\]

Each component is marginally fair by global sign symmetry, while its conditional probability decreases when a neighboring color changes from minus to plus. This marginal fairness is not independence.

## 3. The original source changes the edge law, not this color kernel

Use the unchanged nonzero nonnegative source \(w\), original \(C=\langle(\sum_xw_x\sigma_x)^2\rangle\), and original ordered pair prior \(w_xw_yG_J(x,y)/C\), including repeated labels. Put

\[
W_D=\sum_{x\in D}w_x,\qquad
a_D=\frac{W_D^2}{C},\qquad
\rho(\omega)=\sum_Da_D,\qquad
\eta(q,\omega)=\sum_Da_Dq_D.
\tag{QC8}
\]

The already proved hidden-mark source formula is

\[
\mathcal B^\rho(dq,d\omega)=\rho(\omega)\mathcal B(dq,d\omega),
\qquad \rho_\pm=\rho\pm\eta.
\]

It follows at once, with all normalizers retained, that

\[
\boxed{
\mathcal B^\rho(d\omega)=\rho(\omega)b(d\omega),\qquad
\mathcal B^\rho(dq\mid\omega)=\nu_\omega(dq).
}
\tag{QC9}
\]

This is an identity for the complete actual source output, not a comparison between surrogate measures. The source does not remove, weaken or independently resample the antiferromagnetic interactions.

The marked version makes the same point more explicitly. Conditional on \(\omega\), the original ordered marks have law

\[
\mathbb P(x,y\mid\omega)
=\frac{w_xw_y\mathbf1_{\{x,y\text{ in one }D\}}}
{\sum_DW_D^2},
\tag{QC10}
\]

independently of the color sample \(q\sim\nu_\omega\). Thus the blue component containing the original marks is selected with probability \(a_D/\rho\), after which the two labels inside it have their product weight. The original marked current component \(K\) is contained in this blue component \(D\) and can be strictly smaller. Repeated marks remain included. This follows directly from (F7), without an endpoint-conditioned inverse correlation.

If \(S\) is the marked component's sign, then global color reversal gives

\[
\boxed{
S\text{ is fair and independent of }\Omega,\qquad
\mathbb P(dq\mid\omega,S=\pm)
=\left(1\pm\frac{\eta(q,\omega)}{\rho(\omega)}\right)\nu_\omega(dq).
}
\tag{QC11}
\]

For fixed \(w\), \(0<\sum_xw_x^2/C\le\rho\le(\sum_xw_x)^2/C\), so every denominator is legitimate. Conditioning on \(S\) changes the color law through this bounded source mixture; it does not force every source-bearing FK component to the same sign.

Since \(\rho\) is edge-measurable, hiding \(q\) loses no information about the **unforced** source-versus-base experiment:

\[
D(\mathcal B^\rho\Vert\mathcal B)
=D(\rho b\Vert b),\qquad
\chi^2(\mathcal B^\rho\Vert\mathcal B)=\operatorname{Var}_b\rho.
\tag{QC12}
\]

The inherited \(\log(2-\delta)\) and \(k!\) ceilings therefore apply already to this edge marginal. In the other projection direction, \(m(q)=\mathbb E_{\mathcal B}(\rho\mid q)\); the allocation common mode is the image of the edge-density fluctuation through the actual antiferromagnetic color channel. This supplies \(\operatorname{Var}m\le\operatorname{Var}\rho\), but no bound proportional to \(\delta\).

## 4. Explicit boundaries of sign and monotonicity arguments

Three small analytic examples check the parameter and delimit possible uses. No enumeration or parameter search is needed.

* **One original edge.** If it is closed, its two component colors have correlation \(-\tanh J=-t\). If open, their vertex colors agree. Formula (QC6) gives \(b(\Omega=\{e\})=t\), so the unconditional overlap correlation is \(t-(1-t)t=t^2\), exactly its two-replica value.
* **A three-vertex path, both FK edges closed.** The quotient is the free antiferromagnetic path, whose endpoint correlation is \(t^2>0\). With weight one on each endpoint and zero at the center, (QC8) gives \(\operatorname{Var}_{\nu_\omega}\eta=2C^{-2}(1+t^2)>\sum_Da_D^2=2C^{-2}\). Thus even a positive-weight actual FK record does not satisfy a blanket nonpositive off-diagonal correlation or a diagonal-only variance upper bound.
* **An induced cubic square, exactly one FK edge open.** Use vertices \((0,0,0),(1,0,0),(1,1,0),(0,1,0)\), and open only the first square edge. The quotient has three vertices and three couplings \(J\): it is a frustrated antiferromagnetic triangle. Its partition function is \(2e^{-3J}+6e^J\), and every pair correlation is \((e^{-4J}-1)/(e^{-4J}+3)\). No gauge of component signs makes all three couplings ferromagnetic.

All these records have positive probability at every fixed finite \(J>0\). Original cubic bipartiteness therefore does not supply an unfrustrated quotient. Moreover original degree at most six gives no uniform bound on quotient degree or on \(\sum_{D'}K_{D,D'}\): a finite component can have a large boundary and multiple contacts. A deterministic high-temperature row-sum criterion cannot be assumed at \(J=\beta_c\) on this basis.

These are failures of specific sign replacements, not counterexamples to a universal \(K\delta\) inequality or to the actual full critical scaling-limit target.

## 5. A signed covariance identity for the common edge fluctuation

Let

\[
c_{D,D'}(\omega)=\mathbb E_{\nu_\omega}(q_Dq_{D'}).
\]

This is the actual quotient correlation, not a product of marginal means. Under the extended physical spin/coin law, conditional on \((q,\omega)\), the first-replica signs \(\varepsilon_D\) are independent fair signs, and
\(X=\sum_DW_D\varepsilon_D\),
\(Y=\sum_Dq_DW_D\varepsilon_D\).
Expansion of their conditional product gives

\[
\frac{\mathbb E(X^2Y^2\mid\Omega=\omega)}{C^2}
=\rho(\omega)^2
+4\sum_{D<D'}a_Da_{D'}c_{D,D'}(\omega).
\tag{QC13}
\]

Both conditional second moments are \(C\rho(\omega)\). The original replicas are independent before observing edges, so \(\mathbb EX^2Y^2=C^2\) and \(\mathbb E\rho=1\). Therefore

\[
\boxed{
\operatorname{Var}_{\mathcal B}\rho
=-4\,\mathbb E_b\sum_{D<D'}a_Da_{D'}c_{D,D'}(\Omega).
}
\tag{QC14}
\]

Equivalently, the squared fields acquire a negative **averaged** conditional covariance when the FK geometry is observed; this cancels the variance of their common conditional mean. The weighted sum on the right is nonpositive only after averaging over the actual edge law. The path example above makes it positive on an individual record, so (QC14) cannot be used by discarding a presumed fixed sign term by term.

The fuller fourth-moment geometry, including \(\delta=\mathbb E\eta^2-\operatorname{Var}\rho\) and the equal odd/even conditional increment, is developed in [fk-fourth-geometry.md](fk-fourth-geometry.md). Both contributors independently derived the overlapping identities before exchanging formulas; this is development overlap, not an independent review. Only the quotient-correlation form (QC14) is used here.

## 6. The actual critical conditional kernel

Now work in the prescribed nearest-neighbor critical free state on \(\mathbb Z^3\). The audited current–FK input supplies the actual local spin/coin law \(\mathcal B_c\), and its complete FK components are finite almost surely. No infinite antiferromagnetic partition function will be defined.

Here is a finite cylinder proof of the conditional specification. Fix a deterministic finite vertex set \(U\) and a configuration \(\omega_U\) of its internal FK edges. Let \(E_{U,\omega_U}\) specify those internal edges and that **every** FK edge crossing from \(U\) to its complement is closed. This is a finite-edge event. On it, the components \(D_1,\ldots,D_r\) of \((U,\omega_U)\) are complete FK components of the whole graph.

In every sufficiently large finite free outer box, (QC2) gives the conditional law of their colors, given all FK edges and the colors outside \(U\):

\[
\boxed{
\kappa_{U,\omega_U}(s\mid q_{U^c})
=\frac1{Z_{U,\omega_U}(q_{U^c})}
\exp\!\left[
-\sum_{i<j}K_{D_i,D_j}s_is_j
-\sum_{i=1}^r\sum_{\substack{xy\text{ original edge}\\x\in D_i,\ y\notin U}}
J_{xy}s_iq_y\right].
}
\tag{QC15}
\]

The denominator is the finite sum over \(s\in\{\pm1\}^r\). Edges internal to a single \(D_i\) are constants and cancel. The kernel depends only on \(\omega_U\), the specified closed boundary, and finitely many neighboring exterior colors.

For a bounded function \(F(q_U)\) and a bounded cylinder \(\Phi\) measurable with respect to \((q_{U^c},\Omega)\), the finite conditional identity is

\[
\mathbb E_{\mathcal B_\Lambda}
[\mathbf1_{E_{U,\omega_U}}F\Phi]
=\mathbb E_{\mathcal B_\Lambda}
[\mathbf1_{E_{U,\omega_U}}(\kappa_{U,\omega_U}F)\Phi].
\tag{QC16}
\]

Every factor is a bounded local observable. Actual local spin/coin convergence therefore passes (QC16) to \(\mathcal B_c\). A monotone-class argument extends \(\Phi\) to the entire conditioning sigma-field. There are only countably many finite \(U,\omega_U\), so the resulting identities hold simultaneously outside one null set.

Disintegrate the actual law as
\(\mathcal B_c(dq,d\omega)=\nu_\omega^c(dq)b_c(d\omega)\).
Almost surely each \(\omega\)-component is finite and consequently has finite degree in its quotient graph. Any finite collection of quotient components is one of the complete finite records just considered, with \(U\) equal to its union. Thus \(\nu_\omega^c\) satisfies precisely the finite-block antiferromagnetic specification (QC15) on that random locally finite quotient. Global color symmetry permits a symmetric version of this actual kernel and gives \(\mathbb E(q_D\mid\Omega)=0\).

This conclusion does not select an independently defined free antiferromagnetic state, prove quotient-state uniqueness, or replace the actual conditional measure by a product law. Possible choices at infinity are resolved by the original critical spin/coin construction, not by a new uniqueness assumption.

## 7. Critical fixed-source identities and scope

For a fixed finite-support source, the established original critical current output is \(\mathcal B_c^\rho=\rho(\Omega)\mathcal B_c\). Ordinary disintegration immediately gives

\[
\boxed{
\mathcal B_c^\rho(dq\mid\Omega)=\nu_\Omega^c(dq).
}
\tag{QC17}
\]

The marked conditional law (QC10), sign law (QC11), and information equality (QC12) hold by the same actual source identity and symmetry. They do not need an additional outer-limit exchange for a conditional probability.

Formula (QC14) also has this actual critical meaning. For finite source support, \(\rho\), \(\eta\), and the relevant finite cluster-mass polynomials are bounded functions of the complete FK components carrying that support and their colors. The inherited complete-record convergence passes their finite identities. The original spin moments pass at fixed support. Finally conditional expectation under \(\nu_\Omega^c\) identifies the integrated correlation in (QC14). This last step is an identity of disintegrations, not convergence of pointwise finite-volume antiferromagnetic kernels.

For any fixed nonzero nonnegative \(w\in\ell^1\), let \(W=\sum_xw_x\) and truncate \(w\) to \(w^A\). Uniformly in the component configuration,

\[
0\le\sum_DW_D^2-\sum_D(W_D^A)^2\le W^2-W_A^2,
\tag{QC18}
\]

and the corresponding signed numerator has absolute difference bounded by the same right side. Once a fixed positive source site is retained, all normalizers stay bounded below, while \(C_A\to C\). Thus \(\rho_A\to\rho\) and \(\eta_A\to\eta\) uniformly. The analogous fourth-power bound is \(W^4-W_A^4\). All identities above involving these bounded observables pass, and \(\sum_{D<D'}a_Da_{D'}|c_{D,D'}|\le\rho^2/2\) justifies the infinite weighted sum in (QC14). Source-kernel invariance itself follows directly from \(\rho\)'s edge measurability.

The order remains finite-support outer-volume passage, restoration of the chosen fixed summable source, and only afterward change of its physical scale. The quotient law gives no uniform spatial correlation estimate at increasing source scale. In particular its sign, frustration, and unbounded contracted contacts obstruct an automatic ferromagnetic or uniform high-temperature argument.

## Provenance and remaining geometric requirement

Chayes, Machta and Redner, [Graphical Representations for Ising Systems in External Fields, arXiv:cond-mat/9806312v1](https://arxiv.org/html/cond-mat/9806312v1), zero-field section, equations (5)–(11) and its following bond rule, was directly read for this identification. Its blue edge rule is the present \(1-e^{-4J_e}\) rule; summing the red edges leaves the same blue marginal. The finite normalized derivation (QC2)–(QC6) is given above, rather than treating the classical source as a new coupling theorem. No external-field or percolation conclusion from that paper is imported.

The new work here is the explicit retained quotient kernel, its invariance under this unit's original hidden-mark source, the source/mark/sign conditional laws, and the actual critical finite-block disintegration with its scope stated. The classical marginal structure and the companion's independent fourth-moment development retain their separate attribution.

A useful further bound must use the **actual** spatially distributed FK components and their weighted quotient correlations. Equation (QC14) identifies a signed averaged quantity; neither its sign nor the \(\log2\) ceiling estimates it by \(\delta\). Control of the extra-vacuum part \(C_{12}\setminus T_1\), a positive original-current information floor, and the full non-Gaussian conformal scaling-limit goal remain open. No generic constant search, numerical scan, or new critical hypothesis is substituted for that geometric evidence.

## Review status

The [complete nonparticipant review by root](../msg/fk-quotient-color-review.md) passed QC1–QC18, including every finite normalization, the source kernels, analytic sign examples, signed covariance identity, actual critical finite-block disintegration, and fixed summable-source passage. No mathematical correction was required. The sole requested terminology clarification after QC10 specifies that \(a_D/\rho\) selects the blue component containing the original marks, while the original current component \(K\subseteq D\) may be smaller. The clarified mathematical freeze is SHA256 `9d94caf4b1cf91d568401480dd1c899226429aca8a0f1683efc03bed6adb5197`; only this closing review-status paragraph changed subsequently.

Query-bridge's independent discovery and subsequent coordination concerning the quotient and fourth-moment identities are disclosed development contributions, not a review of this manuscript. Root's classical CMR source pointer and separate red-refinement development are also disclosed in the review. Neither is counted as a second independent invention of the classical representation. No numerical verification was needed.
