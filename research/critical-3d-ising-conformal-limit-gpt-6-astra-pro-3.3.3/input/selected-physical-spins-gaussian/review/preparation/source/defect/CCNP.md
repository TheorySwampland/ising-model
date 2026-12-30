# Colored-cluster nonpercolation and source-law convergence

Research date: 2026-10-08. The plus-bond marginal of the original two-replica Ising color model has explicit uniform two-sided finite energy at every positive finite cubic-lattice coupling. At criticality, stationarity, Burton–Keane uniqueness, and the decay of the original Ising two-point function imply that neither color has an infinite cluster.

Consequently, the joint complete-cluster laws for any fixed finite collection of typed roots converge in total variation, including the original four-mark source-conditioned law and its signed fourth-deficit decomposition. The previously proved sparse-defect estimate then applies to the **whole actual source cluster**: there is no remaining outer-boundary or infinite-cluster sector. This identifies the source law and strengthens the scope of the geometric estimate; it does not prove a positive macroscopic fourth-deficit lower bound or restore FKG after source-only conditioning.

## Integrated finite weight

Let \(G=(V,E)\) be a finite induced cubic graph with free boundary, zero field, and uniform coupling \(\beta\in(0,\infty)\). In the original two-replica joint-color model, let \(\eta_v\in\{+,-\}\) specify agreement or disagreement of the replicas. Plus bonds may open only between two plus allocations; minus bonds may open only between two minus allocations.

For a valid state \((\eta,\omega^+,\omega^-)\), put

\[
v_\beta=e^{4\beta}-1,\qquad
m_{\rm same}(\eta)=|\{uv\in E:\eta_u=\eta_v\}|,\qquad
o=|\omega^+|+|\omega^-|.
\]

After summing the spin sign of every color cluster, its unnormalized weight is

\[
\boxed{
W(\eta,\omega^+,\omega^-)
=2^{k(\omega^+\cup\omega^-)}
e^{-2\beta m_{\rm same}(\eta)}v_\beta^{\,o}.
}
\tag{1}
\]

Here \(k\) counts components on **all vertices of \(V\)**, including isolated vertices of either allocation. It equals the sum of the two color-cluster counts. The partition function of (1) is the square of the original Ising partition function.

Indeed an edge with different endpoint allocations contributes one and is closed in both colors. An edge with equal endpoint allocations contributes \(e^{-2\beta}\) if its color bond is closed, and \(e^{-2\beta}(e^{4\beta}-1)\) if open. Each resulting monochromatic component has two spin signs, giving (1).

## Opening one plus bond

Fix \(e=uv\in E\), and fix every other plus-bond value. The following map sends a valid state with \(\omega_e^+=0\) to one with \(\omega_e^+=1\):

* Set \(\eta_u=\eta_v=+\).
* Close every minus bond incident to \(u\) or \(v\).
* Open the plus bond \(e\), preserving every other plus bond and every other variable.

This is valid. An endpoint recolored from minus to plus previously had no incident open plus bond. An endpoint already plus remains so. Every possible invalid minus bond is among those closed by the map.

The set of edges incident to at least one endpoint has size at most \(6+6-1=11\). If \(r\) minus bonds are removed, then \(0\le r\le11\) and the total open-edge count changes by \(1-r\). Removing those edges cannot decrease the component count, while adding \(e\) decreases it by at most one. Recoloring vertices does not otherwise change this count, because all isolated vertices were included in \(k\). Also at most eleven equal-allocation edge indicators change. Therefore the image \(T_+\zeta\) satisfies

\[
\boxed{
W(T_+\zeta)\ge c_\beta W(\zeta),\qquad
c_\beta=\tfrac12 e^{-22\beta}
\min\{v_\beta,v_\beta^{-10}\}>0.
}
\tag{2}
\]

To reconstruct a preimage of a given image, only the original two endpoint allocations and the original incident minus-bond values need be specified. There are at most

\[
M=4\cdot2^{11}=2^{13}
\tag{3}
\]

possibilities. The original plus value of \(e\) was zero, all other plus bonds were preserved, and all other allocations and minus bonds were preserved.

Let \(Z_0,Z_1\) be the sums of (1) over the two fibers \(\omega_e^+=0,1\), respectively, with the fixed values of all other plus bonds. Summing (2) and using (3) gives \(c_\beta Z_0\le MZ_1\). Thus

\[
\boxed{
\mathbb P_G(\omega_e^+=1\mid\omega^+_{E\setminus\{e\}})
\ge\epsilon_\beta^+
:=\frac{c_\beta}{2^{13}+c_\beta}>0.
}
\tag{4}
\]

Every finite plus-bond pattern has positive marginal weight: choose every allocation plus, set all minus bonds closed, and choose that plus pattern. Hence the finite conditional probabilities above are defined for every pattern of the other plus bonds.

## Closing one plus bond

From a state with \(\omega_e^+=1\), close only that plus bond. Its allocations remain plus, all minus bonds remain unchanged, and the map is injective. The equal-allocation edge count does not change, the open-edge count decreases by one, and the component count increases by zero or one. Therefore the new weight is at least \(v_\beta^{-1}\) times the old weight. It follows that \(Z_0\ge v_\beta^{-1}Z_1\), and

\[
\boxed{
\mathbb P_G(\omega_e^+=0\mid\omega^+_{E\setminus\{e\}})
\ge\frac1{1+v_\beta}=e^{-4\beta}.
}
\tag{5}
\]

Equations (4)–(5) concern the **plus-bond marginal**, with allocations and all minus bonds integrated out. The full joint law has hard constraints and is not asserted to have unrestricted finite energy in all its coordinates.

## Infinite marginal and finite modifications

The local joint-color limit can be constructed directly from two independent copies of the free infinite-volume Ising state and independent edge coins. A plus bond opens with probability \(1-e^{-4\beta}\) when its two endpoints have equal nonzero rotated-plus spins; otherwise it is closed. The analogous rule defines the minus bonds. The two eligibility cases are disjoint. This is the finite Edwards–Sokal construction and gives local convergence from the free boxes. The resulting bond marginals are stationary whenever the underlying free Ising state is stationary.

Equations (4)–(5) survive any local weak limit. For each nonnegative cylinder function \(f\) of plus bonds other than \(e\), they imply

\[
\epsilon_\beta^+\mathbb E f
\le\mathbb E(\omega_e^+f)
\le(1-e^{-4\beta})\mathbb E f.
\tag{6}
\]

These are inequalities between local expectations, so they pass to the limit. Conditioning first on any finite collection of other plus bonds gives the same interval. Increasing those finite collections to all other bonds and using martingale convergence yields

\[
\boxed{
\epsilon_\beta^+
\le\mathbb P_\infty(\omega_e^+=1\mid
\sigma(\omega_f^+:f\ne e))
\le1-e^{-4\beta}
\quad\text{almost surely}.
}
\tag{7}
\]

Put \(\epsilon_\beta=\min\{\epsilon_\beta^+,e^{-4\beta}\}>0\). Successive conditional averaging gives, for every finite edge set \(F\) and every prescribed assignment \(a\in\{0,1\}^F\),

\[
\mathbb P_\infty(\omega_F^+=a\mid\omega_{F^c}^+)
\ge\epsilon_\beta^{|F|}
\quad\text{almost surely}.
\tag{8}
\]

In particular, modifying finitely many plus bonds of a positive-probability event to prescribed values still gives a positive-probability event. This is the finite-energy hypothesis needed below. Neither monotonicity nor FKG of the plus-bond marginal is used.

## No infinite critical color cluster

Now specialize to the stationary critical free state on \(\mathbb Z^3\). The primary result used is [Burton–Keane, *Density and Uniqueness in Percolation*, Theorem 2, printed p. 503](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf): stationarity and finite energy imply at most one infinite cluster. Definition 2 on that page uses finite modifications, as verified in (8). The abstract on printed p. 501 explicitly includes the extension to bond percolation. No ergodicity hypothesis is required. The primary theorem and its bond scope were inspected directly.

Thus the plus-bond graph has at most one infinite component. Before identifying any infinite-volume connection probability with a spin correlation, one has the safe upper bound, for \(x\ne y\),

\[
\boxed{
\mathbb P_\infty(x\leftrightarrow y\text{ in }\omega^+)
\le\frac{G_c(x,y)}2.
}
\tag{9}
\]

To prove it, first require the connecting path to lie in a fixed finite box containing \(x,y\). This event is local, and in every larger finite model it is contained in its colored connection event, of probability \(G_\Lambda(x,y)/2\). Pass to the local limit, then increase the fixed path box. Every connection has a finite witnessing path, proving (9). This argument does not assume convergence of the unrestricted connection event.

For \(x=y\), ordinary bond-graph connectivity is automatic, whereas colored connectivity also requires plus allocation. Accordingly the diagonal is treated separately in the following argument.

Let \(I_x\) indicate that \(x\) belongs to an infinite plus-bond component, and let \(\vartheta=\mathbb E I_0\). Stationarity and Jensen give, for a cube \(Q_N\),

\[
\vartheta^2
\le
\mathbb E\left(\frac1{|Q_N|}\sum_{x\in Q_N}I_x\right)^2.
\]

Uniqueness implies \(I_xI_y\le\mathbf1_{\{x\leftrightarrow y\}}\) when \(x\ne y\); the diagonal is bounded by one. Splitting pairs at a fixed distance \(L\) and applying (9) gives

\[
\vartheta^2
\le
\frac{|[-L,L]^3\cap\mathbb Z^3|}{|Q_N|}
+\frac12\sup_{\|z\|_\infty>L}G_c(0,z).
\tag{10}
\]

The accepted critical infrared bound \(G_c(0,z)\le C/(1+\|z\|_\infty)\) tends to zero; it is recorded in [Duminil-Copin–Panis, equation (1.6)](https://arxiv.org/html/2404.05700v2). First let \(N\to\infty\), then \(L\to\infty\). Equation (10) gives \(\vartheta=0\), and a countable union over roots excludes every infinite plus component.

Flipping the entire second replica preserves its free zero-field law and exchanges the two colors. The same conclusion holds for minus. No ergodic theorem or independence between infinite-cluster indicators is needed.

## Full root-cluster total variation

Continue at \(\beta_c\). Define \(C_x^+=\varnothing\) when \(\eta_x=-\), and otherwise let it be the full plus cluster. Define \(C_x^-\) with the opposite convention. The empty state is necessary: an isolated vertex of the ordinary plus-bond graph need not be a plus singleton.

For every fixed finite \(S\ni x\), the event \(C_x^+=S\) is local: it specifies plus allocation on \(S\), connected plus FK edges inside \(S\), and closed plus edges on its full boundary. The empty-cluster event is also local. Thus

\[
\mathbb P_\Lambda(C_x^\pm=S)
\longrightarrow\mathbb P_c(C_x^\pm=S)
\tag{11}
\]

for each finite cluster state, once the relevant boundary is inside \(\Lambda\). Nonpercolation says that the limiting masses sum to one on this countable space. Pointwise convergence of probability masses to a probability distribution then gives

\[
\boxed{
\mathcal L_\Lambda(C_x^\pm)
\longrightarrow\mathcal L_c(C_x^\pm)
\quad\text{in total variation}.
}
\tag{12}
\]

One direct proof retains a finite family carrying all but \(\varepsilon\) of the limiting mass, uses pointwise convergence on that family, and bounds both tails by their total masses.

The same argument applies to any finite collection of typed roots \((x_i,\pm)\). Every fixed tuple of finite root clusters is a finite intersection of local events; all limiting root clusters are finite. Hence their **joint** laws converge in total variation. This statement includes roots or cluster sets that coincide.

It follows in particular that the actual infinite colored connection indicators have their original normalization:

\[
\mathbb E_c A_{xy}^\pm=\frac{G_c(x,y)}2.
\tag{13}
\]

Here \(A_{xy}^\pm=\mathbf1_{\{y\in C_x^\pm\}}\); for repeated marks \(A_{xx}^+=\mathbf1_{\{\eta_x=+\}}\), and similarly for minus. Joint connection expectations also converge by the joint root-cluster statement. Thus (13) is identified only **after** nonpercolation, avoiding a circular use of it in (9)–(10).

## Actual four-mark source law

Fix four nonzero nonnegative finite source weights \(w_i\), all supported in a fixed finite set, and put

\[
W_i=\sum_xw_i(x),\qquad
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i},\qquad
q_{ij,c}=\frac{C_{ij,c}}{2W_iW_j},
\tag{14}
\]

where \(C_{ij,c}=\mathbb E_c(M_iM_j)\) and \(M_i=\sum_xw_i(x)\sigma_x\). Also write \(Q_{ij}^{\pm}=\sum_{x,y}w_i(x)w_j(y)A_{xy}^{\pm}\). The corresponding finite-box quantities carry a subscript \(\Lambda\).

Sample all four marks with the prior \(\pi_{\mathbf x}\), independently of the original joint-color configuration, and condition on
\[
A=\{x_2\in C_{x_1}^+\}.
\]
Its actual infinite-volume probability is \(q_{12,c}>0\), by (13). The unconditioned joint law of \((\mathbf x,C_{x_1}^+,C_{x_3}^-)\) converges in total variation, because the mark set is finite and its root-cluster laws do. Conditioning on the fixed membership event \(A\), whose probability converges to \(q_{12,c}>0\), therefore gives

\[
\boxed{
\mathcal L_\Lambda(\mathbf x,C_{x_1}^+,C_{x_3}^-\mid A)
\longrightarrow
\mathcal L_c(\mathbf x,C_{x_1}^+,C_{x_3}^-\mid A)
\quad\text{in total variation}.
}
\tag{15}
\]

In particular, this is the actual source-conditioned joint-color law on these cluster variables, not a subprobability sector defined only by finite-volume limits. The physical marginal is the original law tilted by \(Q_{12}^+/\mathbb E Q_{12}^+\), and every original source weight is retained.

For each fixed cluster \(S\), the partner numerator has the local form

\[
\mathbb E_\Lambda[
\mathbf1_{\{C_{x_1}^+=S\}}A_{x_3x_4}^-]
=
\mathbb E_\Lambda[
\mathbf1_{\{C_{x_1}^+=S\}}\varphi_{x_3}^-\varphi_{x_4}^-],
\qquad
\varphi_x^-=\frac{\sigma_x-\widetilde\sigma_x}{2}.
\tag{16}
\]

Conditional minus-cluster sign symmetry proves the identity. The cluster event reads allocation and plus FK data and is unchanged by minus-cluster sign flips. Its right side is local. Its limiting left side is the actual infinite-volume numerator by joint cluster total variation.

Consequently, for every fixed \((\mathbf x,S)\) of positive limiting cluster mass, the conditional partner probabilities converge to
\(y_{\mathbf x,S,c}=\mathbb E_c(A_{x_3x_4}^-\mid C_{x_1}^+=S)\).
The complete original deficit has the actual absolutely convergent decomposition

\[
\boxed{
\delta_c:=
\frac{-\kappa_c(M_1,M_2,M_3,M_4)}{2C_{12,c}C_{34,c}}
=
\sum_{\mathbf x,S:\,x_1,x_2\in S}
\frac{\pi_{\mathbf x}\mathbb P_c(C_{x_1}^+=S)}{q_{12,c}}
\left(1-\frac{y_{\mathbf x,S,c}}{q_{34,c}}\right).
}
\tag{17}
\]

The finite formula is the exact cluster decomposition, equation (18). Here its full sum is identified in the actual critical law. The terms may have either sign.

More strongly, the signed measures on \((\mathbf x,S)\) in (17) converge in total variation from their finite-volume counterparts. To see this, use (15) and the partner indicator \(\mathbf1_{\{x_4\in C_{x_3}^-\}}\), then multiply by the bounded score \(1-\mathbf1_{\{x_4\in C_{x_3}^-\}}/q_{34,\Lambda}\) and project onto \((\mathbf x,C_{x_1}^+)\). The constants \(q_{34,\Lambda}\) converge to \(q_{34,c}>0\). This proves convergence uniformly over all cluster-sector selections at this fixed source scale.

## Outer boundary disappears

For every fixed source scale, the source-conditioned probability that \(C_{x_1}^+\) touches the boundary of the expanding free box tends to zero. Indeed choose a finite family of limiting marked cluster states with probability at least \(1-\varepsilon\). Every cluster in this family, together with its ambient one-neighborhood, lies inside every sufficiently large box. Equation (15) bounds the probability of the remaining states by \(\varepsilon+o(1)\).

Since the signed score is uniformly bounded at fixed scale, the signed contribution of the boundary-touching sector tends to zero as well. This applies to arbitrary geometric classes of the complete cluster; no class-specific path-fragment estimate is required for this passage.

## Whole source-cluster complexity

Use the previously proved sparse-defect cluster sum. For a nonempty finite connected ambient induced set \(S\), put

\[
n=|S|-1,\qquad
b(S)=|\{v\in S:\deg_S(v)\ge3\}|,\qquad
c(S)=|E(S)|-n,\qquad
\gamma=\frac1{4096}.
\tag{18}
\]

That theorem sums all domains with \(b(S)+c(S)\le\gamma n\), retaining their complete internal FK configuration sum, and bounds the tail \(n\ge L\) by
\[
F_\gamma(L)=\frac{2^{15}}{1-\theta}\theta^L,\qquad
\theta=\frac{99}{100}.
\]
Its finite-box statement requires \(S^{+1}\subset\Lambda\).

In the actual critical source law, the whole cluster is finite. Define \(\mathcal A_\gamma\) to be the event that this complete first plus cluster satisfies the displayed defect inequality. If the first-pair separation is at least \(L\ge1\), then its \(n\) is at least \(L\). Passing each fixed-domain probability to the local limit and summing the nonnegative terms gives

\[
\mathbb P_c^{12,+}(\mathcal A_\gamma)
\le\frac{F_\gamma(L)}{q_{12,c}}.
\tag{19}
\]

Equivalently, this is the limit of the finite-box **whole-cluster** sector, without the condition \(S^{+1}\subset\Lambda\): equation (15) and the preceding boundary argument remove that restriction.

Let \(D_{\gamma,c}\) be the signed contribution of \(\mathcal A_\gamma\) to the actual decomposition (17), and put
\[
\bar c_c=
\frac{-\kappa_c(M_1,M_2,M_3,M_4)}{2\prod_iW_i}.
\]
The original normalizers give

\[
\boxed{
|D_{\gamma,c}|\le
\frac{F_\gamma(L)}{q_{12,c}q_{34,c}},\qquad
\frac{|D_{\gamma,c}|}{\delta_c}
\le\frac{4F_\gamma(L)}{\bar c_c}
\quad\text{when }\bar c_c>0.
}
\tag{20}
\]

Keep the original scale \(R\), require the union of the four source supports to have maximum-norm diameter at most \(C_0R\), and first-pair separation in the \(\ell^1\) metric at least \(\rho R\), \(\rho>0\). Take \(L=\lceil\rho R\rceil\). The accepted critical two-point and source-star bounds give \(q_{12,c},q_{34,c}\ge cR^{-2}\) and \(\bar c_c\ge cR^{-6}>0\). Hence

\[
\boxed{
\mathbb P_c^{12,+}(\mathcal A_\gamma)\le CR^2\theta^{\rho R},
\qquad
|D_{\gamma,c}|\le CR^4\theta^{\rho R},
\qquad
\frac{|D_{\gamma,c}|}{\delta_c}\le CR^6\theta^{\rho R}.
}
\tag{21}
\]

Equivalently, for the **actual full cluster** \(\mathcal C=C_{x_1}^+\),

\[
\boxed{
\mathbb P_c^{12,+}\left(
\frac{b(\mathcal C)+c(\mathcal C)}{|\mathcal C|-1}>\frac1{4096}
\right)\ge1-CR^2\theta^{\rho R}.
}
\tag{21a}
\]

The denominator is positive because a successful first pair is separated by at least \(\rho R\). This is an extensive induced-defect statement. The low-defect sector contributes a vanishing fraction of the actual positive deficit, and there is no uncounted infinite-cluster or outer-volume-escape mass. Neither (21) nor (21a) supplies a positive macroscopic deficit lower bound.

The source scale and its finite profiles are fixed throughout the total-variation passage. Only afterward is \(R\) taken large. No uniform rate of this total-variation convergence in growing \(R\) is asserted.

## Scope

Finite energy was proved for the plus-bond marginal after integrating the constrained allocation and minus bonds. It was not assumed for the full joint variables, and Burton–Keane was not applied to the union of the two colors. The no-percolation argument used the connection upper bound before deriving the exact infinite connection identity.

The total-variation identification does not restore FKG for source-only conditioning or for mixtures over fixed cluster sets. The existing [source-conditioned obstruction](../../../../../../../critical-3d-ising-conformal-limit-defect/msg/source-conditioned-color-obstruction.md) remains intact. The gain is nonpercolation, tightness, an actual infinite source-conditioned cluster decomposition, and applicability of the sparse estimate to the whole cluster. A positive macroscopic deficit still requires additional control of the deletion-minus-rung compensation in the original cluster interface.

The subsequent positive exploration theorem constructs a bounded \(\mathcal H\) in this actual source law with \(\delta_c/2\le\mathbb E_c^{12,+}\mathcal H/q_{34,c}\le\delta_c\). Its restriction to the whole high induced-defect cluster sector retains one half of the actual deficit up to the stated exponentially small relative error. That positive certificate is distinct from the sector's signed contribution in (17). A positive macroscopic gap still requires the stated lower bound on the average of \(d_t/\alpha_t\) under the query law; the original profiles, normalizers, and fixed-source-first limit remain unchanged.

## Source and review

This full proof was transferred from [the research source](../../../../../../../critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation.md). Its mathematical content, equation labels, and proof scope are preserved.

The research lead proposed the finite-energy/nonpercolation direction and the explicit insertion map. The coordinating contributor independently reconstructed the map constants and supplied the root-cluster total-variation and whole-source-sector argument. The author checked the complete finite-energy map, the component count and preimage bound, and developed the joint-cluster and signed-measure passage. A separate contributor verified the primary Burton–Keane statement and its bond scope and independently checked the no-percolation and total-variation route. These are contributor checks.

The completed [nonparticipant source review](../../../../../../../critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation-review.md) accepts equations (1)–(21), including (21a), after the introductory total-variation scope clarification. The completed [canonical correspondence and pointer audit](../../../../../../../critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation-review.md#canonical-correspondence-and-pointer-addendum) also accepts the canonical transfer and the final transcript-budget pointer.
