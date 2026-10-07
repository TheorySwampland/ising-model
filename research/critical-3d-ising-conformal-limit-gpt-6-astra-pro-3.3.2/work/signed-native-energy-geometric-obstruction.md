# Signed native prediction energy: a conditional geometric obstruction

Unit: **Ising 3.3.2**. Batch 29 research contribution by frontier_intake, prepared separately from the frozen batch-28 publication. The separate [complete non-author review](review-signed-native-energy-geometric-obstruction.md) is by branch_energy_audit. The [batch source index](../input/batch29-source-index.json) binds the frozen author text, the canonical correction to the bounded-coupling conditional mean, and the final manuscript.

## 1. Result and its precise scope

The batch-28 prediction interface reduces a possible fourth-defect lower bound to the energy
\[
 \mathcal L_N(S)=F_{N,S}^{\mathsf T}G_S^{-1}F_{N,S},
 \qquad
 F_N(x)=\mathbb E[M_N\sigma_x],
 \qquad M_N=\sum_x e^{-|x|^2/(2N^2)}\sigma_x.
 \tag{SE1}
\]
Every matrix inverse is finite. The coefficients in the optimal linear predictor may have either sign. The source and the native sampling law are unchanged.

This note proves a usable upper bound for (SE1) on a clustered observed set, in the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). For \(S\subseteq\Lambda_r\cup P\), with \(P\) any finite set of at most \(m\) vertices, and \(1\le r\le R/(4\sqrt3)\), \(R\le N\), it gives
\[
 \boxed{
 \frac{\mathcal L_N(S)}{V_N}
 \le C\frac{\chi_N}{N^3}
 \left(m+\frac{R^3}{\chi_R}+\frac{r^7}{R^4}\right).}
 \tag{SE2}
\]
Here \(V_N=\mathbb E M_N^2\) and \(\chi_R=\sum_{|x|_\infty\le R}G(x)\). The constant depends on the fixed critical model, not the set, scales, or inverse-matrix signs. This bound uses the established MMS and sliding susceptibility estimates, but no power exponent.

Under the additional two-sided power envelope
\[
 c(1+|x|_\infty)^{-p}\le G(x)
 \le C(1+|x|_\infty)^{-p},
 \qquad 1<p\le3/2,
 \tag{SE3}
\]
there are admissible native odd-component vertex sets \(S_N\) with
\[
 |S_N|\asymp N^p,\qquad
 |a_N-b_N|_\infty\asymp N,
 \qquad
 \boxed{\frac{\mathcal L_N(S_N)}{V_N}\asymp N^{1-p}\longrightarrow0.}
 \tag{SE4}
\]
They can additionally be chosen so that at least \(cN^p\) vertices have degree four in the actual odd-edge component. This is a statement about explicitly constructed native parity graphs. Positive-support branches from added even counts are not counted as native branches.

The construction extends the previously published mass-and-diameter obstruction for nonnegative capacity to the complete signed linear energy. The old Hamiltonian-cycle clump plus a path is explicitly credited below. The new upper estimate is needed because subadditivity of nonnegative capacity does not establish an upper bound on a signed inverse-matrix quadratic form.

Neither (SE3) nor its exponent is proved here. The constructed records are admissible and have positive weight in every containing finite free graph at the original coupling. No lower bound on their probability at growing \(N\) is asserted. This is not a counterexample to a native energy quantile, to a lower bound on the mean native energy, or to the original non-Gaussian conformal-limit goal. Small energy on these records also gives no upper bound on the physical fourth defect.

## 2. Read inputs and duplication check

The following existing sources were read completely for this direction:

| Source | Exact checkpoint / byte count / Git blob / SHA-256 | Scope used |
|---|---|---|
| own work/native-path-capacity-anchor.md | 140d7bffe8643d9d196b846f1ed2aa037e2b5c74; 27929 bytes, 477 lines; 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd; 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3 | All sections, including the nonnegative capacity definition, shell-path test, fixed-source volume passage, and Section 7's admissible clump-plus-path obstruction. |
| predecessor work/current-hit-prediction.md | Same 140d checkpoint; 23256 bytes, 474 lines; 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da; d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc | Complete read and the already recorded reconstruction of the finite hitting, prediction, and matrix facts. No inverse-covariance M-matrix claim appears among the adopted inputs. |
| unit-2 msg/native-decoration-capacity.md | Same 140d checkpoint; 17333 bytes, 327 lines; 2186d695c361b01366f7b1431bf7e6ab36b7c829; a043541a1d8bd60eb89c6bdedf16379297824788a29531fc8d445ed0dcadda8a | Complete source, including actual conditional decoration, original-coupling mass quantile, and the retained deleted/full mixed kernel. Used to distinguish its claims from the present deterministic spin-energy bound. |
| unit-2 msg/native-capacity.md | Same 140d checkpoint; 19889 bytes, 325 lines; 32998b974c7a06e130d0c59549b2e682b873f3c8; 85b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b | Complete source, including native vacancy, its mixed-deletion sign obstruction, weighted native intersection, and its sparse nonnegative \(G^2\)-capacity criterion. |

The two unit-2 sources were freshly fetched through the GitHub plugin at the stated pin and compared with the complete 140d tree. Their bytes are retained in this scratch directory. The own capacity and predecessor HP bytes were rehashed against the same tree. HP's earlier archive provenance remains exactly that recorded in batch 28.

The own local-DLR amputation note was additionally inspected for its inverse-covariance qualifications and Section 1 residual identities; it was not newly fully audited in this intake. Its prohibition on inferring an inverse-covariance M-matrix property from MTP2 is respected. The finite-energy estimate required here is proved independently in Section 3.

Within this explicit read scope, the previous sources contain the nonnegative path/capacity obstruction, native mass and sparse-site reductions, and hitting/prediction identities. They do not contain (SE2), its Gaussian surrogate proof, or (SE4) for the full signed linear energy. This is a bounded source comparison, not a literature-priority claim or a claim to have read every later remote update.

The batch-28 signed energy and native collision interface has already been independently reviewed. Its canonical local manuscript at the time of this draft is own work/native-prediction-hit-kernel.md, 33729 bytes, 532 lines, Git blob fe778f350455c9d04d3357d7e81571d00ab7e121, SHA-256 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70. It is distinct from the 140d source checkpoint and was published at **7a89aed09edef496e26dbd331c6c40e4c0036704**; the [batch-28 publication receipt](../output/batch28-publication.json) records its complete changed-content readback. The present upper bound itself is self-contained after defining (SE1), subject to the explicit correlation inputs below.

## 3. Uniform finite-energy coercivity and an auxiliary-source bound

Let \(\mu\) first be a finite free cubic-lattice Ising measure with nonnegative nearest-neighbor couplings \(0\le J_{xy}\le\beta_c\), or the prescribed infinite Gibbs state at the common coupling \(\beta_c\). For every finite \(T\) and every real vector \(b\) on \(T\),
\[
 \boxed{
 b^{\mathsf T}G_Tb\ge\eta\sum_{x\in T}b_x^2,
 \qquad \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.}
 \tag{SE5}
\]

To prove this, split \(T\) into its two checkerboard colors \(T_0,T_1\). For either color \(i\), condition on every spin outside the finite set \(T_i\). Its spins are conditionally independent, since there are no edges inside one color. Each conditional mean is
\(\tanh(\sum_{y\sim x}J_{xy}\sigma_y)\), where \(0\le J_{xy}\le\beta_c\) and missing finite-boundary couplings are omitted, so each conditional variance is at least \(\operatorname{sech}^2(6\beta_c)\). The conditional-variance identity gives
\[
 \operatorname{Var}_\mu\!\left(\sum_{x\in T}b_x\sigma_x\right)
 \ge \operatorname{sech}^2(6\beta_c)\sum_{x\in T_i}b_x^2.
\]
Add the two inequalities and divide by two. Zero field makes the variance on the left \(b^{\mathsf T}G_Tb\). The same finite conditional calculation is valid under the infinite-state DLR law. This proves (SE5) without an infinite covariance operator or an inverse sign assumption.

For any real absolutely summable source \(v\), write \(M_v=\sum_xv_x\sigma_x\), \(F_v(x)=\mathbb E[M_v\sigma_x]\), and \(V_v=\operatorname{Var}M_v\). On a finite set \(T\), define
\[
 \mathcal L_v(T)=F_{v,T}^{\mathsf T}G_T^{-1}F_{v,T},
 \qquad \mathcal L_v(\varnothing)=0.
\]
This is the squared norm of the orthogonal projection of \(M_v\) onto the linear span of \(\{\sigma_x:x\in T\}\). In particular \(\mathcal L_v(T)\le V_v\).

For any second absolutely summable source \(u\), the triangle inequality for that projection and (SE5) give
\[
 \boxed{
 \sqrt{\mathcal L_v(T)}
 \le\sqrt{V_u}+
 \eta^{-1/2}
 \left(\sum_{x\in T}|F_v(x)-F_u(x)|^2\right)^{1/2}.}
 \tag{SE6}
\]
Indeed, the projection of \(M_u\) has norm at most \(\sqrt{V_u}\). The other projection has squared norm
\((F_v-F_u)_T^{\mathsf T}G_T^{-1}(F_v-F_u)_T\), at most \(\eta^{-1}\|(F_v-F_u)_T\|_2^2\). Squaring (SE6) and using \((a+b)^2\le2a^2+2b^2\) yields
\[
 \mathcal L_v(T)
 \le2V_u+2\eta^{-1}\sum_{x\in T}|F_v(x)-F_u(x)|^2.
 \tag{SE7}
\]

The auxiliary source is a deterministic comparison in the same spin Hilbert space. No current or endpoint law is resampled with \(u\). It is legitimate to optimize this upper bound over \(u\), but the proof below uses only one explicit nonnegative Gaussian multiple.

## 4. Gaussian potentials at the actual critical coupling

Work now in the prescribed infinite critical free state. Put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 F_R(x)=\sum_yw_R(y)G(x-y),\qquad
 V_R=\sum_xw_R(x)F_R(x).
\]
Here \(|\cdot|\) in the Gaussian is the Euclidean norm, while \(\Lambda_R\) and \(\chi_R\) use \(|\cdot|_\infty\). Constants absorb this fixed norm comparison.

The already adopted MMS and sliding inputs, also explicitly used in the own capacity source, are
\[
 q(|x|_1)\le G(x)\le q(|x|_\infty),\quad
 q(n)=G(ne_1)\text{ nonincreasing},\qquad
 \chi_L\le C(L/R)^2\chi_R\quad(L\ge R\ge1).
 \tag{SE8}
\]
Only these displayed consequences are needed. Their deeper source proofs are retained in the earlier audited work, not claimed newly proved here.

For all real \(R\ge2\),
\[
 \boxed{
 F_R(0)\asymp\chi_R,\qquad
 \sup_{x\in\mathbb Z^3}F_R(x)\le C\chi_R,\qquad
 V_R\asymp R^3\chi_R.}
 \tag{SE9}
\]
All constants are independent of \(R\).

For the first lower bound, keep \(\Lambda_R\), on which \(w_R\ge e^{-3/2}\). For its upper bound, split the sum into \(\Lambda_R\) and dyadic shells. The Gaussian shell factor decays as \(e^{-c4^j}\), while (SE8) bounds \(\chi_{2^{j+1}R}/\chi_R\) by \(C2^{2j}\). The resulting series converges.

For the uniform potential bound, rewrite \(F_R(x)=\sum_yG(y)w_R(y-x)\). The part \(|y|_\infty\le R\) is at most \(\chi_R\). If \(m=\lfloor R\rfloor\), MMS on \(\Lambda_{\lfloor m/3\rfloor}\) gives \(q(m)\le C\chi_R/R^3\); bounded \(R\) is covered by changing the constant. Outside \(\Lambda_R\), therefore, \(G(y)\le C\chi_R/R^3\). The shifted Gaussian mass \(\sum_yw_R(y-x)\le CR^3\) is uniform in \(x\), proving the middle bound of (SE9). The upper bound on \(V_R\) follows by multiplying by \(\sum_xw_R(x)\le CR^3\).

For the variance lower bound, completing the square gives
\[
 (w_R*w_R)(z)
 =e^{-|z|^2/(4R^2)}
   \sum_y e^{-|y-z/2|^2/R^2}.
 \tag{SE10}
\]
The final Gaussian sum is at least \(cR^3\), uniformly in its real center. Retain \(z\in\Lambda_R\) in \(V_R=\sum_zG(z)(w_R*w_R)(z)\) to obtain \(V_R\ge cR^3\chi_R\). This proves (SE9).

We also need the quadratic spatial flatness
\[
 \boxed{
 |F_R(x)-F_R(0)|
 \le C F_R(0)\frac{|x|^2}{R^2}
 \qquad (x\in\mathbb Z^3,\ |x|\le R).}
 \tag{SE11}
\]
To prove it without differentiating the lattice covariance, extend only the source-center variable:
\[
 \widetilde F_R(t)=\sum_{y\in\mathbb Z^3}
      G(y)e^{-|y-t|^2/(2R^2)},\qquad t\in\mathbb R^3.
\]
At integer \(t=x\) this is exactly \(F_R(x)\). Gaussian tails justify differentiating the series. For \(|t|\le R\), each second derivative is bounded in absolute value by
\[
 \frac{C}{R^2}
 \left(1+\frac{|y-t|^2}{R^2}\right)
 e^{-|y-t|^2/(2R^2)}
 \le\frac{C}{R^2}e^{-|y|^2/(8R^2)}.
\]
Summing against \(G(y)\), then using (SE9) at \(2R\) and (SE8), gives
\(\sup_{|t|\le R}\|D^2\widetilde F_R(t)\|\le C\chi_R/R^2\).
The symmetry \(G(y)=G(-y)\) implies \(\nabla\widetilde F_R(0)=0\). Taylor's theorem and \(F_R(0)\asymp\chi_R\) prove (SE11). This is where centering the clump at the same origin as the Gaussian is used.

## 5. A clustered-set upper bound for the full signed energy

Let \(S\subseteq\Lambda_r\cup P\), \(|P|\le m\), with \(1\le r\le R/(4\sqrt3)\) and \(2\le R\le N\). Choose the explicit auxiliary source
\[
 u=c_Rw_R,\qquad c_R=F_N(0)/F_R(0)>0.
 \tag{SE12}
\]
Both source fields are in the same critical state. On \(\Lambda_r\), (SE11) at \(N\) and \(R\) gives
\[
 |F_N(x)-c_RF_R(x)|
 \le C F_N(0)r^2(R^{-2}+N^{-2})
 \le C F_N(0)r^2/R^2.
 \tag{SE13}
\]
At every lattice site, whether or not it lies near the origin, (SE9) gives
\[
 |F_N(x)-c_RF_R(x)|\le C F_N(0).
 \tag{SE14}
\]
There are at most \(Cr^3\) sites in the clump and at most \(m\) further sites. Thus
\[
 \sum_{x\in S}|F_N(x)-c_RF_R(x)|^2
 \le C F_N(0)^2\left(m+\frac{r^7}{R^4}\right).
 \tag{SE15}
\]
Also, by (SE9),
\[
 V_u=c_R^2V_R
 \le C F_N(0)^2\frac{R^3}{\chi_R}.
 \tag{SE16}
\]
Substitution in (SE7) proves
\[
 \boxed{
 \mathcal L_N(S)
 \le C F_N(0)^2
 \left(m+\frac{R^3}{\chi_R}+\frac{r^7}{R^4}\right).}
 \tag{SE17}
\]
Finally \(F_N(0)^2/V_N\asymp\chi_N/N^3\) by (SE9), giving (SE2).

This is an upper bound on the complete optimal signed predictor. It does not discard negative coefficients, bound a signed quadratic form entrywise, or appeal to subadditivity of a signed capacity. The finite-energy comparison controls the approximation error in the correct quadratic norm.

## 6. Native admissible clumps with many odd-edge branches

The earlier own capacity source, Section 7, constructs a Hamiltonian cycle filling an even-sided cube and attaches a path of length comparable to \(N\). Its odd-degree set consists of the attachment vertex and the other path endpoint, so it is a legal native source component. That already suffices for the mass-and-diameter conclusion below, and its construction is not claimed as new.

For completeness, the following variation also makes the number of genuine native degree-four branch vertices proportional to the clump volume. Choose an integer side length \(k\ge8\). In each horizontal layer of the box \(\{0,\ldots,k\}^3\), take the boundaries of every unit plaquette whose lower-left planar coordinates \((i,j)\) satisfy \(i+j\) even. These selected plaquettes share no edges. Diagonally neighboring selected plaquettes meet at a vertex, so their union is connected. Every interior planar vertex belongs to two selected plaquettes and has degree four. Each present boundary vertex has even degree; an absent corner is simply not included.

Join the layers successively using a standard cycle splice. For each consecutive pair of layers, choose a common horizontal edge belonging to one selected plaquette in each layer. Remove those two parallel edges and add the two vertical edges joining their corresponding endpoints. Use two choices from different plaquettes, with disjoint endpoints, alternately for consecutive splices. In an intermediate layer, the two removed edges lie in different edge-disjoint plaquette cycles. Each can be bypassed along the other three edges of its own plaquette, so those removals do not disconnect that layer. The vertical edges then join the consecutive layers.

Every splice preserves the degree at each affected vertex: one horizontal edge is removed and one vertical edge is added. Hence the resulting graph is connected and Eulerian, has \(\asymp k^3\) vertices, and has at least \(ck^3\) vertices of degree four. Translate it to a box contained in \(\Lambda_r\), with \(k\asymp r\). At a vertex \(a_N\) on its left boundary, attach a straight nearest-neighbor path of length \(\lfloor N\rfloor\) in the negative first-coordinate direction, ending at \(b_N\). The path meets the clump only at \(a_N\).

The only odd degrees of this final graph are at \(a_N,b_N\). All its edges can therefore be the odd edges of a sourced current with boundary \(a_N\triangle b_N\). Choosing one current unit on those edges, zero on all other edges incident to the component, and any sourceless exterior current gives positive weight in every containing finite free box. The original full Gaussian source has positive weights at both marks. This verifies native admissibility under the original coupling, without inserting a vacuum or identifying occupied even edges with native edges.

Let \(S_N\) be this component's vertex set. It is contained in a cube of radius \(r\) plus a straight path \(P_N\) of at most \(CN\) vertices, and
\[
 |S_N|\asymp r^3+N,\qquad
 |a_N-b_N|_\infty=\lfloor N\rfloor,\qquad
 \#\{x:\deg_{\rm odd}(x)=4\}\ge cr^3.
 \tag{SE18}
\]
The statements concern individual admissible records. Their probabilities may decay rapidly with \(N\), and no claim about a probability quantile is made.

## 7. Conditional power-envelope evaluation

Assume (SE3), so \(\chi_R\asymp R^{3-p}\) and \(V_N\asymp N^{6-p}\). Choose the clump radius, with the harmless integer rounding needed above, and the auxiliary scale as
\[
 r\asymp N^{p/3},\qquad R=N^{1/p},\qquad m\le CN.
 \tag{SE19}
\]
For \(1<p\le3/2\), \(R\le N\) and
\(R/r\asymp N^{1/p-p/3}\to\infty\).
Thus the hypotheses of (SE17) hold for all sufficiently large real \(N\). Moreover,
\[
 R^3/\chi_R\asymp R^p=N,\qquad
 r^7/R^4\le C N^{7p/3-4/p}\le CN.
 \tag{SE20}
\]
The final exponent inequality is exactly
\(7p^2-3p-12\le0\), valid throughout the stated interval; it is not an estimate for an unknown critical exponent. Equations (SE17)–(SE20) give
\[
 \mathcal L_N(S_N)\le C F_N(0)^2N
 \le C V_N N^{1-p}.
 \tag{SE21}
\]

For a matching lower bound, retain only the straight path. It lies in \(\Lambda_{2N}\) for large \(N\), and
\[
 F_N(x)=\sum_zG(z)w_N(x-z)\ge c\chi_N
 \qquad(x\in\Lambda_{2N}),
\]
by keeping \(z\in\Lambda_N\), on which \(w_N(x-z)\) is bounded below by a fixed positive constant. For its ordered vertices \(x_0,\ldots,x_{\lfloor N\rfloor}\), the upper half of (SE3) and \(p>1\) give
\[
 \sum_{i,j}G(x_i-x_j)
 \le C(N+1)\left(1+\sum_{h\ge1}(1+h)^{-p}\right)
 \le C'N.
\]
The already existing nonnegative path test is available among all signed tests, so
\[
 \mathcal L_N(S_N)\ge
 \frac{(\sum_iF_N(x_i))^2}{\sum_{i,j}G(x_i-x_j)}
 \ge c\chi_N^2N.
 \tag{SE22}
\]
Together with \(F_N(0)\asymp\chi_N\) and \(V_N\asymp N^3\chi_N\), this proves (SE4), including the two-sided order. Since \(p>1\), both the mass and the number of genuine odd degree-four vertices in (SE18) are of order \(N^p\), while the normalized energy tends to zero.

## 8. Consequences for sparse and multiscale proposals

If \(T\subseteq S\), the corresponding linear span is smaller, so
\[
 \mathcal L_N(T)\le\mathcal L_N(S).
 \tag{SE23}
\]
Consequently (SE21) bounds every deterministic or randomized subset selection inside the constructed \(S_N\). It also bounds any finite multiscale scheme whose final predictors are linear combinations of spins at sites of \(S_N\), including signed coefficients and repeated use of selected sites. Averaging an auxiliary selection does not change this pointwise bound.

Thus no deterministic implication using only native admissibility, mass \(\asymp N^p\), macroscopic endpoint distance, and even a positive density of genuine odd degree-four vertices can guarantee \(\mathcal L_N(S)\ge cV_N\) under (SE3). Additional information on how the actual native law distributes the observed sites across space is needed. A lower bound expressed through a suitably spread subset is still possible, but the existence of that subset under \(Q_{w_N}\) must be proved.

The row-sum and separated-grid tests considered while preparing this note are ordinary nonnegative tests already covered by the earlier capacity variational principle. They are not presented as a new signed-energy lower theorem. Likewise, the standard Schur increment identity by itself only rewrites the unknown residual correlations and supplies no quantitative lower bound in the actual native law.

The upper argument here concerns linear prediction. It does not bound
\(\operatorname{Var}(\mathbb E[M_N\mid\sigma_{S_N}])\)
by the same right side: small two-point residuals do not control a nonlinear conditional expectation. The stronger full-posterior interface in batch 28 therefore remains a separate possible route.

## 9. Finite volume, full source, and verification

All matrix arguments in Section 3 are finite-dimensional. They hold directly for the infinite-state Hilbert space because only a finite observed set is used and the source fields are bounded \(\ell^1\) spin sums. Alternatively, fix \(N,r,R,S\), truncate the Gaussian sources, and first take an outer free-box limit. The finite-energy constant in (SE5) is uniform, finite-spin correlations converge, and the inverse of \(G_S\) converges continuously. Deterministic \(\ell^1\) source tails then remove the truncations. The spatial bounds of Sections 4–7 are used in the resulting prescribed infinite state. No translation-invariant finite-box estimate or source-scale/outer-volume interchange is asserted.

The actual-law upper bound (SE2) uses no conditional distribution of a random current record. Native admissibility in Section 6 is separately proved in finite boxes by exhibiting a legal odd graph of positive weight. An infinite-current event probability, a uniform source-pair localization rate, and a growing-record probability lower bound are not needed or inferred.

No numerical search, finite enumeration, or forum interaction was used. The checks are the explicit checkerboard conditional-variance proof, Gaussian derivative and susceptibility estimates, the auxiliary-source projection inequality, parity and connectivity of the clump construction, and the exponent arithmetic in (SE20). The separate [non-author review](review-signed-native-energy-geometric-obstruction.md) records the bounded-coupling correction and the final full-text decision. The contribution belongs to batch 29; no frozen batch-28 proof is modified.
