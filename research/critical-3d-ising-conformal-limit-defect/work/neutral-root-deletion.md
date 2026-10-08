# Neutral root law and annealed deletion bound

Research date: 2026-10-08. The full vacuum root-component law and the original-law average of the stopping remainder's vacuum root-component law share the same neutral submeasure. Its missing mass is the original collision component's occupation probability. The finite-volume comparison passes to actual critical vacuum root laws by a finite hard-zero deletion tilt and complete-root-record convergence. It also bounds the loss of a squared two-point function at arbitrary separation. The result concerns the original four-profile source law; it does not bound the clipped compensation by a useful fraction of the actual entropy term.

## Original source law

First work on a finite free zero-field ferromagnetic graph \(G\), containing the four original nonnegative source weights. Their supports are pairwise disjoint, and all coefficients and their common normalization remain fixed. Write
\[
D_G=-\kappa_G(M_1,M_2,M_3,M_4)>0,
\qquad
Z_G=\sum_{\partial n=\varnothing}w_G(n).
\]
Thus \(Z_G\) is the normalized Ising partition function, equal to the sourceless current sum. The original two pair currents, with independently summed endpoint weights and conditioned on joining, have total unnormalized mass
\[
\mathcal N_G=\frac12D_GZ_G^2.
\tag{NR1}
\]
Let \(\rho_G\) denote this normalized endpoint-and-pair-current law, also using the same symbol for its total-support marginal, and let \(K\) be its component containing all four physical marks. The accepted [four-charge coupling](four-charge-flow.md#flow-and-component) identifies its entire undirected total-current support with the positive charged-flow support, jointly with the original endpoint tuple.

Run the unchanged complete nonanticipating charge-stopping policy, with its independent seed if used. Its complete record has law \(\zeta_G\), queried set \(F\), and exposed active vertex set \(A\). Queried zero residues remain in \(F\). The accepted [vacuum remainder](charge-stopping-core.md#exact-vacuum-remainder) is the ordinary vacuum law on \(H=G\setminus F\), retaining all vertices, and every queried edge has an endpoint in \(A\subseteq K\).

For a fixed finite nonempty root set \(B\subseteq V(G)\), let \(C_B\) be the union of all components of a full two-vacuum-current support meeting \(B\). Isolated roots are included. Let \(\mu_{G,B}\) be its law as a vertex set, or as an undirected edge support together with its root vertices. These two versions will both be valid. No comparison of current-color labels is claimed.

For a sampled stopping record, let \(\mu_{H,B}\) be the corresponding vacuum root-union law on \(H\), and define the mixture
\[
\overline\mu_{G,B}=\mathbb E_{\zeta_G}\mu_{G\setminus F,B},
\qquad
p_G(B)=\rho_G(K\cap B\ne\varnothing).
\tag{NR2}
\]
All laws in (NR2) use the same original couplings. The source record is not sampled independently from its own conditional remainder.

## Exact neutral submeasure

Take a complete internal two-current record \(r\) of a vacuum root union, with vertex set \(C\supseteq B\). All current multiplicities crossing from \(C\) to its complement are zero. Let \(b(r)\) be its intrinsic product current weight. Its vacuum probability is
\[
\mathbb P_G^{00}(r)
=b(r)\frac{Z_{G\setminus C}^2}{Z_G^2}.
\tag{NR3}
\]
This includes an unordered union of several root components; the fixed roots specify which components must be present.

In the original charged experiment, require every component meeting \(B\) to be neutral, equivalently \(K\cap B=\varnothing\), and prescribe the same internal record. All sampled physical marks must then lie outside \(C\). Summing the remaining pair currents and the original source coefficients gives \(\mathcal N_{G\setminus C}\), with the coefficients restricted to the remaining vertices and not renormalized. Therefore
\[
\rho_G(r,\ K\cap B=\varnothing)
=b(r)\frac{\mathcal N_{G\setminus C}}{\mathcal N_G}
=\mathbb P_G^{00}(r)\frac{D_{G\setminus C}}{D_G}.
\tag{NR4}
\]
When the restricted deficit is zero, this charged record has zero mass.

The deficit ratio lies in \([0,1]\). To see this, first restrict the nonnegative source coefficients, using nonnegativity of every four-point deficit coefficient. Then set every coupling incident to \(C\) to zero, using the accepted [positive clock monotonicity](signed-energy-product.md#fourth-cumulant-and-current-phase). With the restricted sources, the isolated vertices make no contribution, leaving exactly \(D_{G\setminus C}\). Both steps decrease the deficit. This argument includes the original independent source sums.

Forget current colors and any multiplicities not retained by the chosen component observable. Since the density in (NR4) depends only on \(C\), the formula survives this projection. It defines a common neutral submeasure
\[
\varrho_{G,B}(dC)
=\frac{D_{G\setminus C}}{D_G}\,\mu_{G,B}(dC),
\qquad
0\le\varrho_{G,B}\le\mu_{G,B},
\qquad
\varrho_{G,B}(\text{all})=1-p_G(B).
\tag{NR5}
\]
For the support version, \(C\) in the density denotes its vertex union. The last equality also agrees with the accepted [vacuum-clearing identity](current-separator-clearing.md#exact-clearing-identity).

## The same submeasure in the stopping remainder

Use the finite conditional support construction of the complete record. On \(H\), sample the two-vacuum-current support. Add the nonzero exposed edges and the independent decorations of queried zero edges. The accepted four-charge coupling makes this the full original undirected charged support.

On \(K\cap B=\varnothing\), no component meeting a root can use a queried edge. A nonzero queried edge is in the exposed active component. An open decoration on a queried zero edge also touches \(A\subseteq K\), so a component using it joins \(K\). Removing these queried edges therefore leaves every neutral root component unchanged. Consequently the root union of the residual support and the full charged root union coincide on this event.

Thus \(\varrho_{G,B}\) is also a submeasure of the mixture in (NR2). There are positive submeasures \(\lambda_{G,B}\) and \(\overline\lambda_{G,B}\), each of mass \(p_G(B)\), such that
\[
\mu_{G,B}=\varrho_{G,B}+\lambda_{G,B},
\qquad
\overline\mu_{G,B}=\varrho_{G,B}+\overline\lambda_{G,B}.
\tag{NR6}
\]
It follows, with total variation defined as the supremum over events, that
\[
\boxed{
\|\mu_{G,B}-\overline\mu_{G,B}\|_{\mathrm{TV}}
\le p_G(B).}
\tag{NR7}
\]
More generally, for a bounded real component observable \(f\),
\[
\left|\int f\,d\mu_{G,B}-\int f\,d\overline\mu_{G,B}\right|
\le p_G(B)\,[\sup f-\inf f].
\]
There is no monotonicity requirement on the event or observable. The argument concerns uncolored component data and does not infer association of arbitrary current events.

## Squared correlation and critical passage

For a singleton root \(B=\{x\}\), switching gives
\[
\mu_{G,\{x\}}(y\in C_x)=G_G(x,y)^2,
\qquad
\overline\mu_{G,\{x\}}(y\in C_x)
=\mathbb E_{\zeta_G}G_{G\setminus F}(x,y)^2.
\]
The difference is nonnegative by GKS at each fixed deletion. Applying (NR7) with root \(x\) and then root \(y\) proves
\[
\boxed{
0\le G_G(x,y)^2-
\mathbb E_{\zeta_G}G_{G\setminus F}(x,y)^2
\le\min\{\rho_G(x\in K),\rho_G(y\in K)\}.}
\tag{NR8}
\]

Now fix the original source scale \(R\), the original profiles and normalization, and the two lattice sites before free-box exhaustion. The accepted component and complete-record laws converge in total variation. At each fixed finite record \(F\), the finite deletion tilt gives
\(G_{\Lambda\setminus F}(x,y)\to G_{c,F}(x,y)\), and the squares are bounded by one. A bounded pointwise limit on record atoms combined with total-variation convergence passes the expectation. Put
\[
p_R(x)=\nu_{R,\mathrm{crit}}(x\in K).
\]
The actual original critical conclusion is
\[
\boxed{
0\le G_c(x,y)^2-
\mathbb E_{\zeta_0}G_{c,F}(x,y)^2
\le\min\{p_R(x),p_R(y)\}.}
\tag{NR9}
\]
This scalar passage needs no infinite exterior-current construction. At this stage the general root-law result (NR7) also has the limiting form
\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\|\mu_{\Lambda,B}-\overline\mu_{\Lambda,B}\|_{\mathrm{TV}}
\le\nu_{R,\mathrm{crit}}(K\cap B\ne\varnothing)
\]
for fixed finite \(B\). The actual vacuum-law construction below upgrades this limsup statement to a comparison of actual critical root-component measures.

Since the full critical two-point function is positive,
\[
(G_c-G_{c,F})G_c\le G_c^2-G_{c,F}^2.
\]
Equation (NR9) therefore yields the long-pair bound
\[
\boxed{
\mathbb E_{\zeta_0}[G_c(x,y)-G_{c,F}(x,y)]
\le\min\left\{G_c(x,y),
\frac{\min\{p_R(x),p_R(y)\}}{G_c(x,y)}\right\}.}
\tag{NR10}
\]
Coincident sites give zero loss and cause no difficulty. These estimates retain the original collision-conditioned occupation probabilities, not an occupation law for independent auxiliary clusters.

## Rejected mass and the two-root distinction

The precise rejected vacuum submeasure at a singleton root is
\[
\lambda_{G,\{x\}}(dC)
=\left(1-\frac{D_{G\setminus C}}{D_G}\right)\mu_{G,\{x\}}(dC).
\]
In particular, define
\[
r_G(x,y)=\mathbb E_G^{00}\left[
\mathbf1_{\{y\in C_x\}}
\left(1-\frac{D_{G\setminus C_x}}{D_G}\right)\right].
\tag{NR11}
\]
This is a deficit-weighted rejection, not the event that an independently sampled vacuum root component intersects an independently sampled original collision component. Such a replacement is not justified by the clearing identity.

In the conditional support construction, let \(c_G(x,y)\) be the probability that \(x,y\) are connected in the residual \(H\)-support and \(x\in K\). This is a nonnegative correction. Residual connection then also puts \(y\) in \(K\), so \(c_G(x,y)\le\rho_G(x,y\in K)\). The common-submeasure decomposition gives the exact identity
\[
\boxed{
G_G(x,y)^2-
\mathbb E_{\zeta_G}G_{G\setminus F}(x,y)^2
=r_G(x,y)-c_G(x,y).}
\tag{NR12}
\]
The left side is nonnegative, and \(r_G(x,y)\le\min\{\rho_G(x\in K),\rho_G(y\in K)\}\). Neither (NR11) nor (NR12) supplies an upper bound by \(\rho_G(x,y\in K)\). That stronger two-root estimate is not claimed.

## The auxiliary split sector

One tempting connection argument has an exact additional term. This is a finite-volume diagnostic, not an alteration of the original source experiment. Take distinct test sites \(x,y\). For each original endpoint tuple \(\boldsymbol x\), let \(q=\sum_{i=1}^4\mathbf1_{x_i}\) be its four-state charge, and let \(\mathscr Z_q\) be the positive directed-current normalizer. The original weighted normalizer is
\[
\mathscr A=\sum_{\boldsymbol x}\left(\prod_iw_i(x_i)\right)\mathscr Z_q
=\frac12D_GZ_G^2.
\]
Define \(\mathscr A^{xy}\) by replacing \(q\) with \(q+2\mathbf1_x+2\mathbf1_y\) in this same sum. No original source weight is changed.

At a fixed undirected total-current multigraph, these two charges have the same vertex parity. The labeled-orientation count from the four-charge coupling is the same whenever both charges are feasible. For the original charge, every component contains zero or four physical marks. The shifted charge is also feasible on such a multigraph exactly when \(x\) and \(y\) belong to the same component. Its additional feasible multigraphs have two components containing two physical marks each, with one test site in each component. Let \(\mathscr S_{2+2}(x,y)\ge0\) be their total weighted directed-current contribution. Then
\[
\boxed{
\frac{\mathscr A^{xy}}{\mathscr A}
=\rho_G(x\leftrightarrow y)
+\frac{\mathscr S_{2+2}(x,y)}{\mathscr A}.}
\tag{NR13}
\]
The connectivity in (NR13) is in the full charged support and may occur in a neutral component.

The order-two clock character at \(x,y\) has vacuum expectation \(G_G(x,y)^2\). Positive clock covariance gives \(\mathscr A^{xy}/\mathscr A\ge G_G(x,y)^2\), including after the original nonnegative source summation. Because the split contribution in (NR13) is positive, this inequality does not imply \(\rho_G(x\leftrightarrow y)\ge G_G(x,y)^2\). Controlling or cancelling that additional sector would be needed for this proposed route to a two-root improvement of (NR9).

## Actual critical root law

Keep the original source scale \(R\) and a finite nonempty root set \(B\) fixed throughout this section, and write \(D_c>0\) for the original fixed-scale critical deficit. The accepted read-only [fixed-source current reconstruction, (IHR6)–(IHR8)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md#2-no-infinite-component-in-the-actual-fixed-source-law) supplies the actual homogeneous critical vacuum-current law \(\mathbb P_c^0\), total-variation convergence of its restrictions to every finite edge set from free boxes, and almost-sure finiteness of every component of two independent such currents. These are credited inputs. The finite-tilt and countable-root-record passage used in the reviewed [current bridge proof, (15a)–(15c)](../msg/pair-current-bridge-response.md#actual-current-record-at-fixed-scale) supplies the same convergence interface. Here the tilt sets finitely many current counts to zero, so its normalizer needs a separate check.

Fix a finite edge set \(F\), retaining every lattice vertex after its deletion. On the critical spin state define
\[
a_F=\mathbb E_c\exp\left(-\beta_c\sum_{e\in F}\sigma_{e^-}\sigma_{e^+}\right).
\]
In every sufficiently large finite free box, cancellation of the interactions on \(F\) gives
\[
\mathbb P_\Lambda^0(n|_F=0)
=\frac{Z_{\Lambda\setminus F}}{Z_\Lambda}
=\mathbb E_\Lambda\exp\left(-\beta_c\sum_{e\in F}\sigma_{e^-}\sigma_{e^+}\right).
\]
There is no isolated-spin factor under the normalized partition convention. Both finite-edge current convergence and local spin convergence pass this equality to the critical limit. Hence
\[
\boxed{
\mathbb P_c^0(n|_F=0)=a_F,
\qquad e^{-\beta_c|F|}\le a_F\le1.}
\tag{NR14}
\]
The lower bound is pointwise in the displayed spin exponential; the upper bound follows from its equality with a probability.

For the independent critical pair \(\mathbb P_c^{00}=\mathbb P_c^0\otimes\mathbb P_c^0\), put
\[
L_F(n_1,n_2)=\mathbf1_{\{n_1|_F=n_2|_F=0\}},
\qquad z_F=\mathbb E_c^{00}L_F=a_F^2\ge e^{-2\beta_c|F|}>0.
\]
Define the actual deleted vacuum pair by the bounded density
\[
\boxed{
d\mathbb P_{c,F}^{00}=\frac{L_F}{z_F}\,d\mathbb P_c^{00}.}
\tag{NR15}
\]
The indicator and its normalizer factor by current color, so the two deleted currents remain independent. Every count on \(F\) is zero, and all local source parities remain empty. Absolute continuity preserves almost-sure finiteness of every union component. The density can vanish; strict positivity of its normalizer in (NR14), rather than positivity on every configuration, is what is required.

For each finite edge set \(E\), apply critical finite-edge total-variation convergence on \(E\cup F\), multiply by \(L_F\), and divide by the converging positive normalizers. The identical finite-box density is the ordinary two-vacuum-current law with \(F\) deleted. Therefore
\[
\boxed{
\mathbb P_{\Lambda\setminus F}^{00}\big|_E
\longrightarrow\mathbb P_{c,F}^{00}\big|_E
\quad\text{in total variation}.}
\tag{NR16}
\]
This identifies (NR15) with the actual free-exhaustion deleted vacuum law. All quantities in (NR14)–(NR16) keep \(F\) fixed before exhaustion; no infinite partition ratio or bound uniform in \(|F|\) is used.

Let \(\mathscr R_B\) be the complete record of the union of the components meeting \(B\): it specifies their finite vertex union \(C\), both exact current arrays on all internal edges, and zero counts in both colors on every edge crossing from \(C\) to its complement. The internal support must have every component meeting \(B\); isolated roots are included. Each fixed valid record is a finite cylinder event, since the lattice has finite degree. These records form a countable set, and their actual probabilities sum to one by the finite-component property. Equation (NR16) gives convergence at each record atom. The countable-space identity
\[
\sum_r|p_\Lambda(r)-p(r)|
=2-2\sum_r\min\{p_\Lambda(r),p(r)\}
\]
and domination of the minimum by \(p(r)\) then give
\[
\boxed{
\operatorname{Law}_{\mathbb P_{\Lambda\setminus F}^{00}}(\mathscr R_B)
\longrightarrow
\operatorname{Law}_{\mathbb P_{c,F}^{00}}(\mathscr R_B)
\quad\text{in total variation}.}
\tag{NR17}
\]
Projecting this record to its uncolored vertex union or undirected support gives the corresponding convergence of \(\mu_{\Lambda\setminus F,B}\) to an actual probability law \(\mu_{c,F,B}\). Exact current colors in (NR17) establish convergence of vacuum kernels; the neutral-submeasure comparison itself remains a statement about the uncolored data in (NR2).

Now let \(\Pi_\Lambda\) and \(\Pi_0\) be the marginals of the original complete-record laws on their finite queried set \(F\). These marginals live on a countable set and converge in total variation. This remains true with an arbitrary independent policy seed; the kernel here depends only on \(F\). Define
\[
\overline\mu_{c,B}=\sum_F\Pi_0(F)\mu_{c,F,B}
=\mathbb E_{\zeta_0}\mu_{c,F,B}.
\]
Extend finite-box kernels arbitrarily when the fixed roots or a named deletion set have not yet entered the box. For every fixed \(F,B\), sufficiently large boxes use the required kernel. The Markov-kernel contraction of total variation and (NR17) give
\[
\begin{aligned}
\|\overline\mu_{\Lambda,B}-\overline\mu_{c,B}\|_{\rm TV}
\le{}&\|\Pi_\Lambda-\Pi_0\|_{\rm TV}\\
&+\sum_F\Pi_0(F)
\|\mu_{\Lambda\setminus F,B}-\mu_{c,F,B}\|_{\rm TV}
\longrightarrow0.
\end{aligned}
\tag{NR18}
\]
Each kernel distance is at most one, so bounded convergence suffices. No moment of \(|F|\) or uniform lower bound on \(z_F\) is required. Taking \(F=\varnothing\) in (NR17) also gives \(\mu_{\Lambda,B}\to\mu_{c,B}:=\mu_{c,\varnothing,B}\) in total variation. Passing (NR7), with the original collision-component law on its right, proves the actual critical comparison
\[
\boxed{
\left\|\mu_{c,B}-\mathbb E_{\zeta_0}\mu_{c,F,B}\right\|_{\rm TV}
\le\nu_{R,\mathrm{crit}}(K\cap B\ne\varnothing).}
\tag{NR19}
\]

The common submeasure also passes. For a fixed finite root union \(C\), let \(D_{c,\setminus C}\) be the original four-profile deficit with the original coefficients restricted outside \(C\) and every interaction incident to \(C\) deleted, evaluated by its finite local spin tilt. Local spin convergence gives \(D_{\Lambda\setminus C}/D_\Lambda\to D_{c,\setminus C}/D_c\), and all these ratios lie in \([0,1]\). Combine this bounded pointwise density convergence with the root-law total-variation convergence. The limiting submeasure is
\[
\boxed{
\varrho_{c,B}(dC)=\frac{D_{c,\setminus C}}{D_c}\,\mu_{c,B}(dC)
\le\mu_{c,B},\ \overline\mu_{c,B},
\qquad
\varrho_{c,B}(\mathrm{all})
=1-\nu_{R,\mathrm{crit}}(K\cap B\ne\varnothing).}
\tag{NR20}
\]
For the support version, the density again uses its vertex union. Domination and the mass identity follow from the finite common submeasures and (NR18). Thus (NR19) holds for all bounded uncolored root-component observables with the same oscillation bound as (NR7), now under actual critical vacuum laws. This constructs vacuum kernels and their original-record mixture, without identifying any new colored infinite charged-current exploration. It gives no estimate uniform in growing \(R\) or \(B\).

## Scope and provenance

The new estimate is an annealed comparison under the original source and complete-record law, with finite-volume and actual critical total-variation statements for arbitrary uncolored root-component events. It introduces no source reweighting, response-window change, staircase change, or removal of queried zeros. The long-pair result is (NR9)–(NR10), and the actual critical root-law comparison is (NR19)–(NR20).

The comparison holds at the homogeneous baseline \(\zeta_0,G_c\). The same finite argument can be run at another coupling vector with its matching charged record law and matching vacuum background. It does not automatically bound \(\mathbb E_{\zeta_0}G_{u,F}^2\) or \(\mathbb E_{\zeta_0}\mu_{H,u}\) at positive cooling time: the thermal compensation retains \(\zeta_0\), so using a positive-time version requires an additional transport estimate. No useful upper fraction of the actual entropy term, bound on the clipped aggregate, or sign for its certificate follows here. The two-root occupation replacement remains unproved.

The [AS source-law and relative-strength boundary](as-source-law-transfer-boundary.md) rules out scale-uniform domination of the original collision component by the peer pair-plus-vacuum law at any fixed multiple of its explicit conditioning cost. It also identifies the exact fixed-scale relative resolvent supremum \(1/r_R\). Neither result pays the positive-time transport estimate above; a comparison for the specific original cost remains open.

The joint-source contributor developed the neutral-component factorization and squared-correlation deletion consequence. The thermodynamic-limit contributor supplied the common-submeasure total-variation formulation and emphasized the matching-law limitation. Both contributors checked the extra split sector in (NR13) during development. These are development contributions, distinct from the [complete nonparticipating actual-file review](../msg/neutral-root-deletion-review.md), which passes (NR1)–(NR13), including the exact source normalization, uncolored common submeasure, critical passage, and auxiliary split sector. No mathematical correction was required.

The research lead proposed the actual critical root-law upgrade using the accepted current-law and bridge interfaces credited above. The thermodynamic-limit contributor wrote (NR14)–(NR20), with a separate development check by the joint-source contributor of the hard-zero normalization, support, and mixture passage. The [nonparticipating critical-upgrade audit](../msg/neutral-root-deletion-review.md#critical-upgrade-audit) passes (NR14)–(NR20), the complete new proof, and every associated scope and provenance change. No mathematical correction was required. No numerical experiment, canonical edit, navigation edit, or commit was used in the source development and review. The [complete source](../msg/neutral-root-deletion.md) retains that history. This canonical promotion preserves (NR1)–(NR20) and their complete proof. The [nonparticipating canonical integration audit](../msg/neutral-root-deletion-review.md#canonical-integration-audit) passes the complete proof correspondence, source provenance, and exact single-pointer edit without correction.
