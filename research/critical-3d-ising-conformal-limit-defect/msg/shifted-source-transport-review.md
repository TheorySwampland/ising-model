# Shifted-source transport review

Date: 2026-10-08. Independent review of [full-correlator source transport and its seed budget](shifted-source-transport.md). The finite proof, normalization, positive-transport closure, and stated coarse critical powers pass. No correction is required in that scope. This review introduces no numerical test, cumulant-monotonicity assumption, or new transport method.

## Finite comparison

The fixed-pivot theorem gives \(2T_z\ge G_{az}Q(z,b,c,d)\). Event inclusion gives \(2T_z\le Q(a,b,c,d)\), including repeated labels with physical marks retained after source cancellation. Thus equation (1) follows with coefficient \(G_{az}\), rather than a product along a chosen path. Its reversal uses the same inequality with \(a,z\) exchanged. The unnormalized formulation covers zero source partition sums.

For positive denominators, dividing this inequality by \(2G_{ab}G_{cd}\) gives precisely

\[
p_{ab\mid cd}\ge G_{az}\frac{G_{zb}}{G_{ab}}p_{zb\mid cd}.
\]

GKS applied to \(\sigma_z\sigma_a\) and \(\sigma_a\sigma_b\) gives \(G_{zb}\ge G_{za}G_{ab}\), proving the normalized coefficient \(G_{az}^2\). On the stated two-vertex example, \(Q(a,a,z,z)=2g^2\) and \(Q(z,a,z,z)=2g\), so the normalized probabilities are indeed \(g^2\) and \(1\). The leaf example likewise proves sharpness of the unnormalized coefficient by conditional expectation.

## Transport normalization

Successive coordinate moves give the product kernel in (3); symmetry allows its maximum over matchings in (4). GKS implies \(G_{uv}G_{vw}\le G_{uw}\). Following marked occurrences through moves and permutations therefore bounds every intermediate trajectory by one direct matching, including temporary coincidences.

Equation (6) correctly restricts positive averaging to total mass at most \(W(\mathbf x)\) for each original target tuple. Under that explicit restriction, its supremum formula is exact: each admissible average is bounded by the best seed, and a maximizing or approximate seed attains the supremum. Positive branching preserves this mass constraint; it does not justify an unnormalized sum over intermediate sites.

For equation (7), the averaging weights are \(\prod_i v_i(y_i)/A_i\). Summing the target coordinates independently produces \(\prod_iF_i(y_i)\), leaving exactly \(Q(v_1F_1,\ldots,v_4F_4)/\prod_iA_i\). The second inequality follows from coefficientwise nonnegativity of \(Q\). No source mass or denominator is missing.

## Repeated-label closure

The spin identity \(\sigma_u^2=1\) gives \(Q(u,u,v,w)=2G_{uv}G_{uw}\), covering every repeated-label pattern after permutation. Each transported copy is bounded by the hub product at \(u\), because

\[
G(x_3,v)G(v,u)\le G(x_3,u),
\qquad G(x_4,w)G(w,u)\le G(x_4,u).
\]

Conversely, the seed \((h,h,x_3,x_4)\) attains the product \(2\prod_iG(x_i,h)\). The envelope is consequently exactly \(B(\mathbf x)=2\sup_h\prod_iG(x_i,h)\). Its one-coordinate inequality (11) follows from the same GKS comparison and is preserved by every allowed positive average. Thus arbitrary finite hierarchies, and countable leaf sums under the stated mass constraint, stay below \(B\). Source stars are included by choosing the hub at a source. Smearing gives exactly the already defined arbitrary-hub envelope \(\mathcal H^*\). This conclusion concerns the specified seeds and operations, as the note explicitly states; it places no ceiling on a separately supplied stronger separated-source seed or on the true cumulant.

## Critical power and limit

The passage through free boxes is valid at fixed lattice spacing, fixed vertices, and finite source supports because (1), (3), and (7) involve only finite spin moments. No infinite-current connectivity convergence is used. The all-direction critical lower bound quoted in (12) was checked directly in [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2): in dimension three its denominator has power two. Equation (1.6) on the same page gives the ordinary infrared upper bound with power one.

For displacement \(O(R)\), these facts give the stated \(R^{-2}\) unnormalized and \(R^{-4}\) normalized coefficients, and \(R^{-2k}\) for \(k\) moved coordinates. In the smooth two-scale estimate, \(A_i(r)\asymp b_rr^3\) and \(F_{R,i}\ge cb_RR\) follow from source counting and the uniform lower correlation \(cR^{-2}\). Substitution into (7) yields exactly equation (14).

The source-star seed supplies three correlation factors, hence \(Q(\mathbf x)\ge cR^{-6}\). Four source sums contribute \(b_R^4R^{12}\), giving \(D_R\ge cb_R^4R^6\). At \(b_R=c_0R^{\Delta-3}\), this is \(ca^{6-4\Delta}\), as in (15). The normalization in (16) agrees with the previously audited [hub-envelope budget](hub-current-bound.md): \(V_{*,R}=\sqrt{\prod_iV_{R,i}}\) has the same degree as a fourth cumulant, and \(\chi_R\le CR^2\) gives \(\mathcal H_R^*/V_{*,R}\le C/R\). That imported estimate bounds the certificate, not the actual normalized cumulant.

Finally, equation (17) has the correct telescoping denominator ratio \(A_0/A_n\). Neither geometric recursion nor replacement by coarser powers enlarges the exact direct transport coefficient. The claimed failure of this repeated-label transport class to supply a nonvanishing normalized certificate is therefore supported; no conclusion about vanishing of the actual fourth cumulant follows.
