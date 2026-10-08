# Review of critical response localization

Research date: 2026-10-08. Independent non-author review of [critical-response-localization.md](../work/critical-response-localization.md): **pass**.

The complete actual manuscript was read, including every equation (1)–(27), the added residue-clearing identities (24a)–(24b), the original four-source application, the free-box limit, and the explicit induced cubic calibration. The reviewed SHA-256 is 8f9cb96ce7571fd71e8694672dd1abf3e958753bd5ebb0b21bb4aa4545c50339.

This final hash was verified after removal of the unused symbol declaration \(m=|W|\). The coordinating author verified that restoring that phrase reproduces the fully audited hash 81c0eb830cfa1c860d92d3a36d604ea449dd01d3453b5bd55f060faf6f8ad77f exactly; the mathematical content is unchanged.

Two notation clarifications requested during review are included in this final version: the spin partition function is explicitly normalized by \(2^{-|V|}\), and the critical full-flow entropy symbols denote scalar free-box limits rather than relative entropies of unconstructed infinite exterior laws. No mathematical correction remains required.

The established four-charge representation, critical internal-record lift, normalized energy comparison, positive clock monotonicity, and thermal-shell theorem are treated as reviewed inputs. Their current canonical statements were read to check this manuscript's interface and scope; their earlier proofs or numerical checks were not rerun.

## Skeleton factorization and contact

The original ordered source tuple remains part of the charged law. Its weights are exactly the product of the four prescribed weights, independent of the flow parameter. Disjoint supports make the four marked sites distinct. Summing the mod-four divergence over a nonzero-residue component shows that it contains either zero or all four marks.

Once the complete source component and its internal residues are recorded, every crossing residue is zero. Its exterior law is precisely the unrestricted vacuum residue law on the induced vertex complement. There is no unrecorded endpoint weight in that conditional law. Cooling multiplies the internal record by \(e^{-\tau T_W}\), and its exterior normalizer by \(\Phi_{G\setminus K}(\tau)\). This proves the ratio in (4), including the full-graph vacuum denominator.

For the normalized spin partition function used in the final manuscript,

\[
t_e\partial_{t_e}\log\Psi_0(H)
=2\frac{t_e}{1-t_e^2}\,[G_H(e)-t_e].
\]

Thus (5) has the correct factor two and coefficient \(a_e\). For retained edges, induced-domain GKS makes the full-graph contribution at least the complement contribution. For deleted edges the complement degree is zero. The full edge degree is nonnegative, equivalently \(G_H(e)\ge t_e\). Consequently \(\mathcal M_W\ge0\).

The logarithmic derivative of the exterior quotient is \(M_G-M_{G\setminus K}\), with the sign written in the manuscript. It starts at zero logarithm, so the quotient is at least one. This yields the direction of (7). On a cubic graph, every contributing window edge has two endpoints in \(K\cap V(W)\), and degree six gives at most \(3|K\cap V(W)|\) such edges. Since \(h\le2\), the coefficient six in (8) is correct.

The record throughout is the nonzero-residue skeleton, not its larger current component after decoration.

## Entropy and score

For an exponential tilt by \(e^{-uD}\), reverse relative entropy has the form

\[
B(u)=u\,\mathbb E_0D+\log(Z_u/Z_0),
\qquad B''(u)=\operatorname{Var}_uD.
\]

Applying this separately to the joint charged mixture and the vacuum gives
\(L=\tau\delta_0+B_0^G-B_p\), with the stated signs.

The ordinary entropy chain rule, retaining the complete source record, gives exactly

\[
B_p=\mathcal K+\mathbb E_{\eta_0}B_0^{G\setminus K}.
\]

The expectation is under the original record law, not the cooled law. For each deterministic record, subtraction of the two vacuum entropy formulas gives

\[
\mathcal E_W=\tau\mathcal M_W(0,K)
-\int_0^\tau\mathcal M_W(u,K)\,du.
\]

This proves its stated upper bound without asserting that \(\mathcal E_W\) itself is nonnegative. The nonnegative endpoint response and nonnegative skeleton entropy then justify both positive parts in (12).

The variance subtraction in (13) also checks directly. Conditional on the source record,
\(D_W=T_W+D_W^{\rm ext}\), so the conditional mean is
\(T_W+M_{G\setminus K}(u)\). Subtracting the deterministic \(M_G(u)\) gives \(F_u\). Therefore

\[
\operatorname{Var}_{\rho_u}D_W
=\mathbb E_{\eta_u}
\operatorname{Var}_{\nu_{G\setminus K,u}}D_W
+\operatorname{Var}_{\eta_u}F_u.
\]

Subtracting this from the vacuum variance yields (13). Equivalently, the centered skeleton score is
\(-[F_u-\mathbb E_{\eta_u}F_u]\). The manuscript does not incorrectly identify the skeleton entropy's second derivative with that variance alone; its effective score depends on \(u\) through the exterior mean.

## Deletion bound

The quadratic refinement does not presume domain monotonicity of energy covariance. When both energy probes survive, the difference of the two clock characters is the covariance and their sum is the crossing-product expression. Each individual character increases as the deleted nonnegative couplings are restored. Therefore

\[
|\Delta c_- -\Delta c_+|
\le\Delta c_-+\Delta c_+,
\]

which is exactly (15). If a probe edge meets the deleted set, its complement contribution is absent, and the established energy product bound supplies the required one-sided estimate.

The zero extension of complement correlations is used consistently in that latter case. It does not assert a spin-correlation identity for a removed vertex.

The vacuum degree generating polynomial is the square of the Ising parity polynomial, so its degree variance is twice the parity-count variance. For distinct edges the parity covariance is \(a_ea_f\operatorname{Cov}(E_e,E_f)\). For a diagonal edge its variance is \(p_e(1-p_e)\), where

\[
0\le p_e^D\le p_e
\le\frac{t_e}{1+t_e}<\frac12.
\]

Thus the diagonal loss is at most \(p_e-p_e^D\); doubling and summing gives \(\mathcal M_W\). The ordered off-diagonal sum has exactly the coefficient two in (16). Integrating its upper bound twice, with zero initial value and derivative, proves (17). Combining that bound with the entropy identity gives (18). The variance difference itself need not be nonnegative.

For the spatial envelope, weakening all bonds incident to \(K\) gives the stated correlation loss by the normalized energy product comparison. Assigning each such bond to an endpoint in \(K\) costs at most six bonds per vertex. The neighboring-point GKS comparison costs \(1/\tanh\beta_c\), and the two crossing products give the factor \(12\beta_c/\tanh\beta_c\). If an observed vertex is itself deleted, its term in the sum supplies the required bound because the full critical diagonal correlation is one. Multiplication by \(2a_c\) and the two infrared propagators proves the constant in (19). The alternative bound by \(M_G(0)\) follows directly from the nonnegative complement mean.

## Original critical source and limit

The thermal application retains all four \(w_{i,R}(x)=b_Rf_i(x/R)\). It uses the same fixed source-excluding shell and the same mass-controlled staircase already proved for those weights. The common normalization cancels in the charged record law and in the ratio of deficits. No source is fused, replaced, or retuned.

The parameter in (20) is the logarithmic ratio of tangents, as required by \(t_e(u)=t_e(0)e^{-u}\). It differs from the current-magnitude parameter. The thermal upper bound and (7)–(8) give (21) with this parameter.

On the event \(N_R^{\rm sk}\le\log R/(3\tau_R)\), the exponential in (21) is at least \(R^{-2}\). The \(CR^{-4}\) transform bound therefore gives the stated \(CR^{-2}\) probability. Jensen gives the mean lower bound in (22). Applying concavity with exponent \(t/\log R\), eventually in \((0,1)\), gives the upper limit \(e^{-4t}\) in (23). The factor \(a_c\) in (24) is also correct because \(J'_e(0)=-a_c\).

The order of limits is justified as written. At fixed source scale and finite window, the pre-existing internal-flow lift constructs the countable finite skeleton record and gives total-variation convergence through free boxes. The bounded contact observables therefore converge directly.

For each fixed finite record, the complement is a finite deletion from the critical lattice. Its finite-window normalizer ratio is the bounded local-spin expression (25), so uniqueness gives its canonical limit. The degree means and finite-window derivatives converge for the same reason.

The skeleton density (26) is obtained by conditioning the full finite-flow density. Internal and exterior window degrees together are at most \(2|W|\), so its numerator and denominator both lie in \([e^{-2|W|u},1]\). The density lies in \([e^{-2|W|u},e^{2|W|u}]\); its logarithm is uniformly bounded. Pointwise convergence on finite records combined with total variation therefore passes the cooled law, its actual skeleton relative entropy, and all averaged deletion costs to the limit.

The final text correctly distinguishes this actual record entropy from \(B_p\) and \(B_0^H\), which at criticality denote scalar limits of finite-volume flow entropies. It introduces no infinite exterior-flow law. The source scale tends to infinity only after these fixed-scale limits.

## Residue clearing

The added finite clearing identity (24a) has an exact component-record proof. Including isolated marked vertices ensures that the removed union contains every deterministic mark. Once its complete vacuum residue record is fixed, all crossing residues are zero and its probability is

\[
b(C,r)\,\Psi_0(G\setminus C)/\Psi_0(G).
\]

Multiplication by a source-skeleton summand of the remaining deficit cancels the intermediate vacuum normalizer and leaves

\[
\frac{2b(C,r)\alpha(K)\Psi_0(G\setminus(C\cup K))}
{\Psi_0(G)}.
\]

Reversing the order of the charged skeleton and marked vacuum record yields the same weight. Such a complement record is available precisely when the charged skeleton avoids the marks. This proves (24a), including its factor two and all four original ordered source sums.

Deleting a source site restricts its existing coefficient to the surviving graph; it does not introduce a replacement test profile. Conditional independence of exponential mark clocks gives the avoidance factor
\(\exp[-t\sum_z\lambda_z\mathbf1_{\{z\in K_{\rm sk}\}}]\), proving (24b).

Rates \(6\tau_R\) and \(6\tau_R/\log R\) consequently have exactly the stated consequences of (21) and (23). Both tend to zero. The critical deletion statement is explicitly a limit of finite free-box averaged deficits at each fixed source scale. Its existence follows from the bounded right side of (24b) and the internal-record convergence; no global infinite-volume vacuum clearing construction is claimed.

This is a residue protocol. It is correctly distinguished from the earlier protocol using a larger filled double-current component.

## Spectator calibration and scope

A bridge separating a source-free graph from all four sources must have residue zero: the total charge on either side is zero modulo four. The vacuum and charged residue normalizers therefore contain the same spectator factor. The source skeleton remains in the core, and its induced complement retains that factor, whether or not the attachment vertex lies in the skeleton. Spectator cooling contributes zero to both deletion quantities in (11) and (6), although it may contribute to the unlocalized vacuum entropy.

The explicit listed lattice vertices form the claimed induced graph. The two source hubs, four fixed leaves, and separated squares introduce no additional nearest-neighbor edges. The central charged bridge has residue two; the four source-leaf residues are fixed; every spectator bridge has residue zero. A plaquette contributes
\(1+2t_0^4z^4+t_0^8z^8=(1+t_0^4z^4)^2\) to the vacuum normalizer. Hence (27), \(\delta_0=2\), and the deterministic source-record law follow exactly.

Each plaquette contributes twice the strictly positive reverse entropy of its parity variable taking values zero and four. Thus \(B_0^G=2mb(\tau)\), while the skeleton complement retains the same factors and has the same vacuum entropy. The old global certificate can vanish as \(m\) grows; the localized certificate remains exactly two. The four point weights are fixed throughout this separate finite calibration. They do not replace the smooth profiles in the critical application.

The manuscript's scope is accurate. It proves compact critical skeleton contact, its exact residue-clearing interpretation, and an endpoint bound through the original-law deletion cost. It does not prove a sufficiently small deletion cost to make that endpoint bound macroscopically positive, a mass or occupation power law, or a nonzero continuum fourth amplitude.

No new research branch, numerical scan, old-proof rerun, navigation edit, or commit was performed for this review.
