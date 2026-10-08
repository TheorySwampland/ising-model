# Review of parity support and response transport

Research date: 2026-10-08. **Verdict: PASS.** The four complete source manuscripts and the complete canonical consolidation were read and their equations, geometric constructions, source normalizations, concentration interfaces, and critical passages were reconstructed. The exact three scoped pointer additions were also inspected. The actual response floor, positive normalized covariance floor on every original collar cut, complete-response upper bound, and initial-cooling stability statement follow as stated. No mathematical correction remains.

## Reviewed source

These hashes identify the complete mathematical snapshots read for this review.

| Source | SHA-256 |
| --- | --- |
| [parity-fan-support.md](parity-fan-support.md) | `7d4fd339f65fff808cb812aeddabd121c1b7f825b8aa8e46358804f9450466c3` |
| [parity-tree-response-floor.md](parity-tree-response-floor.md) | `ae56589d6d95e0732f31bfced117efe1460041714e446d7b0af6bcaa955d1200` |
| [parity-moment-response.md](parity-moment-response.md) | `36032b640b30c45e2ec7d8816ddb30b5bb29195d7e88126087bceb627eaeba92` |
| [parity-response-stability.md](parity-response-stability.md) | `e1faefca8836474b5a1d53d1ee590f2b810f08033a6379589cc9abe6df8b4e78` |

The scope is the full fan source, equations (1)–(18) and all intervening statements; the full response-tree source, equations (1)–(17), including its original-window construction; the full moment source, equations (1)–(21), including its uniform routing argument and every-cut conclusion; and the full stability source, equations (1)–(17), including its product-score derivation and staircase qualification. The final wording clarifications in the moment source identify the edge-tilt expansion and the ratio \(Q_e/C_e\) without changing a formula. The stability audit also read the actual spatial-score input and its independent replica-product addendum review at the interfaces used below.

## Review input

Before these manuscripts were complete, the compact-contact lane independently checked the proposed fan Fourier overlap, local isolation and original-mixture geometry. It also checked the proposed two-hub shifted-character overlaps, the four initial lattice arms at a selected probe, and the parity probability. Those checks were communicated as input during development. The present review additionally reads and reconstructs the complete written arguments; it is not a blind review uninformed by that development.

A separate four-source square calculation concerning conditional-kernel monotonicity was communicated during the same exploration. It is not an input to any of these three proofs, and no conclusion from that calculation is used in this verdict. This review writes only the present audit file. No source, canonical, navigation or profile file was edited, and no script, scan or commit was used.

## Local fan insertion

The finite Gram coefficients in the fan source's (3)–(5) agree with the established parity kernel. Their constant coefficient is at least one and their linear coefficient is at least \(2\sinh(2J_e)\), for either endpoint-parity class.

For a three-arm fan rooted at the physical source \(x_1\), the leaf constraints determine every edge orientation in the \(+q\) Fourier mode. The other three physical source charges cancel at the leaves, the interior degree-two charges cancel, and the remaining exponent at the root is four. The \(-q\) mode gives the reversed orientations and exponent minus four at the root. Both phases equal \((-1)^{\epsilon_{x_1}}\). The factor \(1/2\) from the source cosine therefore cancels between the two surviving modes, leaving exactly

\[
\mathbb E\left[C_q\prod_{e\in T}\chi_e\right]
=(-1)^{\epsilon_{x_1}}2^{-L}.
\]

This verifies the phase and power in the fan source's (6). It is not an unsigned estimate that loses the parity dependence before squaring.

Let \(S=V(T)\) and let \(I\) contain every graph edge incident to \(S\). Selecting feature one on the tree and feature zero on \(I\setminus T\) makes the uniform feature average factor between \(S\) and its complement. Squaring the fan overlap and summing all outside feature choices retains the complete outside vacuum Gram amplitude. The pointwise denominator estimate uses \(|\chi_e(a)\chi_e(b)|\le1\) only on \(I\), so that same outside amplitude cancels. This proves the parity-uniform bound

\[
P_q(\epsilon)\ge
4^{-L}\prod_{e\in T}2\sinh(2J_e)
\exp\left(-4\sum_{e\in I}J_e\right).
\]

The bound has no exterior-volume factor. In particular, assigning an edge its constant Gram feature does not delete that physical edge or change its coupling. Ambient chords and cycles are allowed. The cubic estimate \(|I|\le6(L+1)\) and the truncated factor \(\rho_-\) give the weaker bound (10) with the stated direction.

## Original mixture and support

The source selection retains one term from the original mixture. Fixed points \(p_i\) with \(f_i(p_i)>0\) admit rounded lattice sites \(x_i(R)\) where the profile values remain bounded below. The unchanged source sums are at most \(C_iR^3\). Thus the product weight is at least \(cR^{-12}\), and the four factors \(b_R\) cancel. No new point-source observable replaces the mixed source.

The fixed geometric fan can be routed with length \(O(R)\). Three fixed polygonal arms in three dimensions can be chosen disjoint outside their common root, with distinct coordinate directions in a small root neighborhood. Their compact remaining parts have disjoint tubes. Nearest-neighbor approximations of the scaled paths have linear length and stay inside those tubes; bounded endpoint adjustments and distinct initial lattice rays preserve the prescribed incidences. This verifies (13) without requiring a uniform short fan for every tuple in the source sum.

The physical staircase keeps every relevant coupling between \(\beta_c/2\) and \(\beta_c\). Applying the local insertion to the selected tuple gives the displayed common floor \(p_R=cR^{-12}e^{-CR}\) throughout the stated staircase, uniformly in parity and sufficiently large outer boxes.

The passage to the actual full-parity kernel is valid. Testing the finite inequality against a nonnegative finite-parity cylinder function gives an undivided inequality between bounded local spin expectations. At fixed \(R,u\), local convergence passes that inequality. A monotone-class argument then proves \(P_R\ge p_R\) almost surely. No pointwise convergence of finite-volume conditionals given the entire parity field is assumed. The existing bounded local-tilt construction permits a common version on the compact cooling interval.

The density bounds in (16) follow from \(p_R\le P_R,\bar c_R\le1\) and the averaged lower bound \(\bar c_R\ge p_R\). Both entropy directions are at most \(\log(1/p_R)\); the reverse direction has the stated sharper intermediate bound \(\log(\bar c_R/p_R)\). The earlier critical forward bound \(6\log R+C\) remains separate. The fan argument gives no logarithmic cooled entropy bound.

The actual full-lattice singular response term is zero because \(P_R\) is bounded away from zero at each fixed scale and parameter. The quotient formula (17) is therefore justified, with \(R_{R,e}/P_R\le p_R^{-1}\). This does not contradict the earlier finite-path support example, whose graph lacks the required fan. It also does not remove the conditional-kernel term in the thermal identity (18).

## Two-hub response overlap

For the central oriented edge \(e=uv\), the two arms at each hub contribute exponent two. In the \(+q-d_e\) mode the two hub exponents are \(1+s\) and \(3-s\), where the central orientation is \(s=\pm1\). Only \(s=-1\) survives the fixed-parity average, giving phase \((-1)^{\epsilon_v}\). In the \(+q+d_e\) mode only \(s=1\) survives, giving phase \((-1)^{\epsilon_u}\). The reversed modes have the same phases. This verifies the two exact shifted-character overlaps in the response-tree source's (4).

The response feature is half their difference, so its squared overlap is exactly

\[
4^{-L}\mathbf1_{\{\epsilon_u\ne\epsilon_v\}}.
\]

There is no extra factor four missing from the numerator. The same local isolation as for the source fan proves (6), now restricted to the opposite-parity event. The coefficient and incident-edge estimates in (7) are correct. This response argument is distinct from the source fan's all-parity positivity statement.

## Probe geometry and actual response

The selected probe remains inside the already fixed window. Choose a fixed point strictly inside a source-free ball whose closure lies in \(\Omega\), round its scaled position to \(u_R\), and set \(v_R=u_R+\mathbf e_1\). Its midpoint is eventually in \(R\Omega\).

The initial arms from \(u_R\) along \(\pm\mathbf e_2\) and from \(v_R\) along \(\pm\mathbf e_3\) are disjoint and avoid the central edge. Their four separated exits can be joined to the four fixed positive-profile points by disjoint polygonal paths outside the root neighborhood. Fixed separated tubes, lattice approximation and private endpoint adjustments give a two-hub tree of length at most \(CR\). Loop erasure within a tube does not change another arm. Only the central probe must belong to the thermal window; all other edges retain their actual inside or outside couplings.

The four-replica parity probability is exactly

\[
\pi_J(\epsilon_u\ne\epsilon_v)=\frac{1-G_J(e)^4}{2}.
\]

The exponent four comes from four independent Ising replicas. The one-site conditional mean gives \(|G_J(e)|\le\tanh(6\beta_c)\), providing the positive uniform constant in (13), including under the allowed finite-window weakening.

The response kernel is the conditional expectation of the displayed bounded local product of source and bond differences. Its finite lower bound therefore passes to the actual state by cylinder tests before any source normalization is divided out. The identity \(\partial_{J_e}\bar c_R=4\mathbb E_\pi R_{R,e}\) supplies the factor four in (14). The positive source normalization and \(\bar c_R\le1\) make division in (15) strengthen the lower bound.

The physical and tangent conversions in (16)–(17) have the correct signs and factors:

\[
\frac{\mathcal R_R(s)}{Q_R(s)}
=\sum_{e\in W_R}\partial_{J_e}\log D_R(s),
\qquad
\delta_R(u(s);W_R)
=\frac12\sinh(2(\beta_c-s))
\sum_{e\in W_R}\partial_{J_e}\log D_R(s).
\]

The tangent coefficient is uniformly positive for \(0\le s\le\beta_c/2\). Edgewise positivity permits retaining just the selected probe. Thus the actual normalized response, not merely a lower certificate's value, has the claimed floor \(cR^{-12}e^{-CR}\). Absorbing the polynomial factor into a weaker exponential is valid for large \(R\). This remains a vanishing bound.

## Exact parity moment

The moment source uses the same normalized original \(F_R\) and positive law \(\mu_{R,J}\). For every finite vertex set \(S\), its parity character factors as \(h_S(\Theta)h_S(\Phi)\), where the clock mean of \(h_S\) is \(q_S^2\). Independence before conditioning gives

\[
\mathbb E_\mu p_S
=\frac{q_S^2}{\bar c_R}\langle F_Rh_S\rangle,
\qquad \mathbb E_\pi p_S=q_S^4.
\]

This verifies (3), including its source normalization. Ginibre covariance and the original nonnegative source weights give (4). For odd \(|S|\), the Ising moment \(q_S\) vanishes. The resulting domination is on Walsh characters; no sitewise stochastic domination or concentration estimate is inferred.

At fixed source scale, all terms in these moment formulas are finite local spin expectations and the source denominator has a positive limit. Walsh moments determine every finite parity marginal. The compactness and uniqueness argument consequently constructs the same unique exhaustion limit as the actual positive source-parity law, without assuming that its density is local or that full finite-volume parity laws converge in total variation.

## Local response comparison

The doubled-character comparison in (6)–(8) was checked directly. On opposite parity, \(\chi^2=1/2\), and restoring the edge gives

\[
W_pR_1=cA+2sB,\qquad W_pR_2=2sA+4cB,
\]

with \(A,B\ge0\). This yields the stated bounds by \(2\tanh(2J_e)\) and \(2\coth(2J_e)\). On equal parity, \(R_2=0\). Consequently only the upper bound extends directly to the full averages, yielding the lower physical-response comparison (8). The manuscript correctly avoids using the other inequality on parity mass where it does not apply. All divisions here concern positive bonds, as in the original critical and cooled ranges.

For the reverse comparison, restoring a deleted edge multiplies the two-Ising density by \((1+t\sigma_u\sigma_v)(1+t\tau_u\tau_v)/d^2\). The original source mean has numerator \(A_0d^2+2tU+t^2V\). Expanding the corresponding source-bond moments and subtracting their products of means gives precisely both expressions in (10), including \(d^{-3}\) and \(d^{-4}\).

The ratio \(Q_e/C_e\), when defined, is a convex combination of the two displayed coefficient ratios. The inequalities \(r_U\le2\le r_V\), decrease of \(r_U\) in \(\gamma_e^2\), and increase of its fixed-\(\gamma_*\) version in \(t\) all have the stated directions. If \(C_e=0\), positivity of the coefficients at a positive bond forces \(U=V=Q_e=0\), so no excluded zero-response case remains.

After deletion, at most five incident couplings remain at an endpoint. The conditional-spin bound therefore gives \(\gamma_e\le\tanh(5\beta_c)\), independently of correlations among those neighbors. This proves the strictly positive constant \(m_c\) and the two-sided comparison (14). The extension along \(0\le s\le\beta_c/2\) uses the positive lower tangent \(t_-\) and the same finite-degree bound correctly. These identities pass through fixed-scale local spin limits before division by the positive original source mean.

## Uniform collar conclusion

The sums in (15)–(16) are additive actual edge responses. Combining them with the binary orbit error gives (17), with an absolute error of \(CR^6e^{-cR^2}\) on each original cut and \(CR^7e^{-cR^2}\) over the disjoint cut family. The weighted and ordinary parity excesses differ only by fixed factors because \(t_c\le G_e\le1\). The full window remains distinct from the cut union.

The response tree's opposite-parity contribution can be inserted into the lower inequality of (7) on precisely that sector. This gives (20) with the displayed factor \(4G_e^2\tanh(2\beta_c)/\bar c_R\). The lower bond correlation, positive parity probability and \(\bar c_R\le1\) supply a definite excess \(cR^{-12}e^{-CR}\).

The extension from one fixed probe to one probe on every original cut is justified. All rescaled cut endpoints lie in the compact collar
\(K=\{z:\operatorname{dist}_\infty(z,\partial P)\le2\eta\}\)
for large \(R\). This set has positive distance from all source supports. The root ball can therefore have a radius independent of the probe. For a fixed root position and probe orientation, the four separated exits admit a fixed disjoint routing to the selected source points. Small changes of the root position can be absorbed in private exit neighborhoods without losing clearance. Compactness of \(K\), together with finitely many probe orientations, gives finitely many routing templates with a uniform length bound and a positive minimum clearance. Their scaled lattice approximations work uniformly for all sufficiently large \(R\).

This verifies the claimed uniform \(L\le CR\) for a selected \(e_k\in B_k\), without changing the collar, source tuple or physical couplings. The length-exponential lower term dominates the area-exponential error uniformly in \(k\):

\[
R^6e^{-cR^2}=o\!\left(R^{-12}e^{-CR}\right).
\]

Thus (21) gives a strictly positive lower bound for the normalized binary-orbit covariance \(\mathcal T_{R,B_k}\) on every original cut at the actual critical endpoint. Summing \(M\asymp R\) cuts gives the stated \(cR^{-11}e^{-CR}\) floor. The normalization of \(\mathcal T_{R,B}\) is the one in the earlier orbit theorem; no unnormalized covariance is silently assigned the same numerical bound.

## Retained scope

The fan theorem removes the singular source-support term in the original full lattice, using a geometric insertion unavailable in the finite-path example. The response tree proves a stronger, but still vanishing, actual thermal-response floor. The moment theorem gives a two-sided comparison with a positive parity correlation excess and a positive normalized covariance floor on every original critical collar cut.

None of these statements removes the separate conditional-kernel term from the lifted physical-energy identity. Moment domination on parity characters is not a concentration theorem or a replacement of that physical-energy term. The cooled two-sided edge comparison and response floor do not silently extend the critical binary-orbit error estimate to another temperature. No nonzero macroscopic response constant, surviving continuum fourth amplitude, or logarithmic cooled entropy bound is claimed. These limitations are preserved in all three final sources.

All four complete source manuscripts pass without a mathematical correction.

## Full response and stability audit

**Verdict: PASS.** The complete actual [stability source](parity-response-stability.md) was read after the preceding three-source audit. Every one of its seventeen equations and its final limitations was checked; an additional independent reader also checked the complete source and agreed. The concentration input was read in [spatial-score-concentration.md](spatial-score-concentration.md), including the centered bound (2), spatial norm estimate (11), and product extension (14a)–(14d). The separate [replica-product addendum audit](spatial-score-concentration-review.md#replica-product-addendum) was also read. The inherited concentration theorem is used with its explicit real-parameter domain and critically dominated baseline; its older supporting proofs were not rerun.

The entropy bookkeeping in (2)–(4) is correct. The positive source lift has the same entropy as its parity marginal, \(0\le h_R(u)\le\eta_R(u)\), and

\[
\eta_R(u)=\eta_R(0)+L_R(u),\qquad
\eta_R(0)\le6\log R+C.
\]

The fan's local insertion uses only \(\beta_c/2\le J_e\le\beta_c\), so it supplies the stated cap \(\eta_R(u)\le M_R=O(R+\log R)\) throughout the entire physical interval used in this source. No logarithmic entropy bound is assumed at a cooled parameter.

For the product score, (7) is an exact edgewise telescoping identity. Conditional on the first \(j-1\) replicas, its \(j\)-th summand is centered in the next independent vacuum replica, with a real coefficient field bounded in absolute value by \(|d|\). Padding any vanished coefficients on the original endpoint-label space gives an entrywise nonnegative kernel bounded by \(P(d)\). This controls its Hilbert–Schmidt norm and, by the absolute-vector Rayleigh argument, its operator norm. No Loewner comparison is asserted or needed.

Integrating the last replica first and then iterating the conditional moment-generating-function bound gives the fourfold single-replica allowance in (8). The summands themselves need not be independent. The explicit domain \(|\lambda|r(d)<1\) remains in force for both signs. Entropy variation bounds either sign of the tilted mean by

\[
\frac h\lambda+\frac{H^2\lambda}{1-r\lambda}.
\]

The choice \(\lambda=\sqrt h/(H+r\sqrt h)\) gives exactly \(2H\sqrt h+rh\). The cases of zero entropy and zero coefficient field are covered as stated. Four independent centered physical scores have the same bound by direct multiplication of their vacuum Laplace transforms. Independence is required only under the vacuum reference, not under the positive source lift.

The uniform cooled comparison constant in (10) follows from
\(\partial_{J_e}\log D_R\le(2/m_*)\Delta_e/G_{J(u)}(e)^2\)
and \(G_{J(u)}(e)\ge t_-\). With \(d_e=a_e(u)\mathbf1_{W_R}\), the source-lift expectation of the centered product score is exactly \(\sum_ea_e(u)\Delta_e(u)\). This verifies (11), including its nonnegative sign, and proves the full-response bound (12). It uses the complete local response comparison rather than discarding part of the thermal energy identity.

The spatial norm estimate applies to the finite original window with bounded rates \(a_e(u)\le a_c\). Since \(|W_R|=O(R^3)\), its \(\ell^{3/2}\) coefficient norm is \(O(R^2)\), giving \(H_u,r_u\le CR^2\). Replacing the exact entropy by \(\eta_R(u)\) proves (13). At the critical endpoint this is \(O(R^2\log R)\); later parameters retain both the actual cooling loss and the separate fan cap.

The physical-energy transport term satisfies \(|T_R|\le B_R\) by the sum-of-replicas bound. Combining it with the exact identity \(\delta_R=T_R+\mathcal K_R\) and \(0\le\delta_R\le C_{\rm cmp}B_R\) yields precisely

\[
-B_R\le\mathcal K_R\le(1+C_{\rm cmp})B_R.
\]

This is a bound for the mean conditional-kernel response under the actual source law. It neither assigns a sign nor bounds the expectation of its pointwise absolute value. The second critical bound in (1) follows with the stated \(R^2\log R\) order.

At fixed \(R\), the positive source mean is smooth under the bounded finite-window tilt, and \(\eta_R'(u)=\delta_R(u;W_R)\). The estimate \(\sqrt\eta+\eta\le2(\eta+1)\) gives a linear differential inequality for \(\eta_R+1\). Gronwall therefore gives exactly (16), including the factor \(\eta_R(0)+1\), the subtraction of one from the exponential, and the lower rather than upper bound for the deficit ratio. If \(u_RR^2\log R\to0\), then \(R^2u_R\to0\) and the exponent in that ratio tends to zero, proving (17).

The physical conversion is also consistent: \(ds/du=a(s)=\tfrac12\sinh(2(\beta_c-s))\), which is bounded above and away from zero on the stated interval. In particular,

\[
\tau_R=u(s_R)\ge\frac{s_R}{a_c}
\ge\frac{\beta_c}{2a_cR},
\]

using \(n_R\le\lfloor R\rfloor\). The unchanged prescribed staircase is therefore outside the small-cooling stability regime, despite tending to zero. The proof does not replace that staircase or control its accumulated loss beyond the separate fan cap.

All score applications are on finite edge supports in an already constructed actual critically dominated baseline. The source and parity quantities retain their fixed-scale critical definitions, and the replica argument and entropy optimization operate directly on those laws. No new growing-scale/volume interchange or infinite outward Gibbs law is introduced. The full-response upper bound, mean-remainder bound, and initial-cooling stability conclusion pass without correction, with no claim of a nonvanishing macroscopic response or continuum fourth amplitude.

## Final source metadata

After the mathematical audits, the four source files changed only their closing review-status paragraphs to record the completed independent review and the coordinating investigator's or research lead's complete reading. All four exact final paragraphs were read and verified. Their provenance and links agree with the completed work, and no mathematical statement changed. The mathematical-snapshot hashes above remain recorded; the final source hashes are:

| Source | Final SHA-256 |
| --- | --- |
| [parity-fan-support.md](parity-fan-support.md) | `73a50fc5b10eadd310fc4ccdadd69319de9cc095f9d2ccbf4a9c37e4973c318b` |
| [parity-tree-response-floor.md](parity-tree-response-floor.md) | `6ab887a5a42989869768934f96a391dea752bbe9f320e56229fdeb70533c5b4a` |
| [parity-moment-response.md](parity-moment-response.md) | `eb8c9e44b32ba9b70c7b47585236206e07684187764fd0be86eb2515b0abde4b` |
| [parity-response-stability.md](parity-response-stability.md) | `e9ee4d8eec0fbb4ccea0fd5a2b8f229e264111010aaf7dd02c7f050ab8832ddb` |

The source metadata check passes without correction.

## Canonical integration audit

**Verdict: PASS.** The complete actual [parity-response-control.md](../work/parity-response-control.md), including all eighteen numbered equations and every prose qualification, was read in its final mathematical form. The final definition-only clarifications were inspected: the four-replica law and its parity marginal, the parity character \(p_S\), the centered bond mean \(m_e\), and the explicit source/parity averages relating \(C_e,Q_e\) to \(R_1,R_2\). The exact final diffs in all three named pointer files were read as well.

| Reviewed canonical or pointer file | SHA-256 |
| --- | --- |
| [parity-response-control.md](../work/parity-response-control.md) | `a4761024403b4c7f163e2805ae74b072fd658ac3cd6ff1fec25ed2a87fecabb3` |
| [charged-cut-parity-response.md](../work/charged-cut-parity-response.md) | `84bb18319cd4337b907985042b2e369df67d56b8440a78895e8b50c74aa820b4` |
| [fourth-monotone-response.md](../work/fourth-monotone-response.md) | `524db287a39e4defd2230428c02791981f960732d94ba5408464937a4cdb0f82` |
| [cut-prefix-obstruction.md](../work/cut-prefix-obstruction.md) | `4eb18105f28b590fd84b5f5effcb28b2aa3adf3ff4c3032fcc6664ef492aa808` |

Equations (1)–(3) keep the original four weights, normalized source observable, and physical deficit \(D_R=2A_R\bar c_R\). The physical-to-tangent factor \(a(s)\), uniform interval \(0\le s\le\beta_c/2\), and distinction between the critical upper bound and the uniform lower bound remain correct. No source normalization is altered by the condensation.

Equations (4)–(8) retain the two different tree overlaps, their squared powers, the full outside Gram amplitude, and the distinction between selecting constant features and deleting physical edges. The selected original tuple and short embedded trees give the stated common source and response floors. The opposite-parity probability has the required fourth power, and the cylinder-based passage proves actual full-parity support rather than pointwise convergence of finite-box full-parity conditionals. The forward and reverse entropy bounds keep the \(O(R)\) cooled cap separate from the sharper critical logarithmic bound.

Equations (9)–(12) preserve the exact Walsh moments, common-law normalization, both Gram coefficient factors, and the restored-edge covariance identities. The explicit equal/opposite-parity distinction is retained. The constant \(m_*\) applies uniformly on the cooling interval, while \(m_c\) is reserved for the sharper critical comparison. These are complete edge responses; no conditional-kernel term is omitted in reaching them.

Equations (13)–(14) concern the source-normalized binary-orbit covariance at the actual critical endpoint. The uniform compact-collar routing, source-free separation, finite set of orientations, and positive clearance survive the summary. The length-exponential lower term dominates the absolute area-exponential error uniformly over the original cut family. The text neither assumes cut independence nor identifies the full window with the cut union, and it distinguishes this actual response insertion from the older minimum-degree certificate cap.

Equations (15)–(18) preserve the real domain of the conditional moment-generating-function argument, the actual entropy of the source lift, the constant \(C_{\rm cmp}\), and the asymmetric mean-remainder bounds. In particular, \(|\mathcal K_R|\) is the absolute value of a mean, not the mean absolute value of a pointwise score. The cooled allowance retains \(L_R(u)\) and the separate fan cap. The Gronwall ratio bound and \(u_RR^2\log R\to0\) regime remain distinct from the unchanged staircase, whose \(\tau_R\ge\beta_c/(2a_cR)\) excludes that sufficient regime.

The final limiting paragraph retains fixed-scale free exhaustion, undivided local spin identities before normalization, finite-parity cylinder tests, and the common smooth local-tilt version for the kernel derivative. The concentration theorem is applied to actual critically dominated laws with finite edge supports. No infinite outward partition function or growing-scale/volume interchange is introduced.

Each inspected pointer diff contains exactly one new paragraph. The addition to [charged-cut-parity-response.md](../work/charged-cut-parity-response.md) records the later removal of singular response mass, the positive vanishing covariance floor, and the critical full-response and mean-remainder upper bound, without assigning a sign to the remainder or a logarithmic cooled entropy bound. The addition to [fourth-monotone-response.md](../work/fourth-monotone-response.md) preserves the original fixed-loss theorem and source normalization while placing its staircase outside the new sufficient stability regime. The addition to [cut-prefix-obstruction.md](../work/cut-prefix-obstruction.md) distinguishes the new actual response floor from the existing certificate-family cap. All three links and their asserted scopes are correct; no other changes occur in the inspected three diffs.

The complete canonical consolidation and all three scoped pointer additions pass without correction. This audit updates only the existing review and introduces no proof, canonical edit, navigation change, or commit.

## Final canonical metadata

The canonical file subsequently changed only its closing review-status sentence to record the completed [actual-file integration audit](#canonical-integration-audit). The exact final sentence and its link were read and verified. No mathematical statement changed, and the earlier mathematical-snapshot hash remains recorded above. The final SHA-256 of [parity-response-control.md](../work/parity-response-control.md) is `ba431f31bffc41b25eb9b8288ed1a0d2afff0a34746da736445757076d54fc09`.

The final canonical metadata check passes without correction.
