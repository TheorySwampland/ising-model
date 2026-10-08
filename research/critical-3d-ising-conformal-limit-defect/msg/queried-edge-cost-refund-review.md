# Review of the queried-edge cost floor and refund

Research date: 2026-10-08. **The complete actual-file review passes.** The reviewer read [queried-edge-cost-refund.md](queried-edge-cost-refund.md), equations (Q1)–(Q20), in full against the accepted [charge-stopping fiber](../work/charge-stopping-core.md), [critical stopping entropy](../work/stopping-core-cost.md), [prediction cost](../work/boundary-prediction-deletion.md), and [clipped spatial screen](../work/boundary-prediction-screen.md). The subsequently added equation (Q6a) and its complete proof paragraph were separately read and also pass. No mathematical correction was required.

## Review provenance

Before the manuscript was written, this reviewer independently reconstructed the queried-edge floor, the plaquette constant, the score and entropy signs, and the homogeneous comparison and continuity argument. The reviewer also supplied the existing-cost slack observation recorded below. The present review is a subsequent complete read of the actual written manuscript, including the cap refinement and retained-edge proxy in (Q18)–(Q20), which were not part of that earlier formula exchange. It is an independent verification, not an independent discovery of every formula.

## Queried-edge floor

The complete record includes queried zero residues, so every edge of \(F\cap W\) is deleted from its vacuum remainder. Its baseline full mean is exactly
\(v_c=2a_c[G_c(0,e_1)-t_c]\), regardless of the observed residue. Retained edges contribute \(2a_c[G_c(e)-G_{c,F}(e)]\ge0\). This proves the exact split (Q4), and \(h\le2\) proves \(T\le2N\).

The plaquette identity gives \(G_\square-t=t^3(1-t^2)/(1+t^4)\); multiplication by \(2t/(1-t^2)\) gives the lower bound \(2t^4/(1+t^4)\). Thus (Q5) has the correct power and factor. Every enclosing set contains both endpoints of every queried edge. Each old prediction enclosure therefore pays \(m_*N\), and the old screen pays the same amount because its distance-zero cap is \(m_*\). The infimum and minimum preserve these floors.

## Homogeneous comparison and entropy

At a queried edge in the cooling window, the inhomogeneous and homogeneous comparison models have the same edge tangent \(t(u)\). All other inhomogeneous couplings are at least \(\beta(u)\), so GKS compares their endpoint correlations in the required direction. This proves (Q8) without asserting monotonicity of the deletion difference itself.

For distinct edges, direct differentiation of the vacuum degree identity gives
\[
\partial_{\log t_f}\mathbb E_0h_e
=2a_ea_f\operatorname{Cov}_{\mathrm{Ising}}(\sigma_e,\sigma_f)\ge0.
\]
For the same edge, the derivative is its degree variance. These identities prove homogeneous degree monotonicity. The exchange of the two suprema in the written free-state argument is valid: finite-box correlations are monotone in the domain and continuous in the coupling. Hence the critical left limit is the prescribed free critical correlation. Both the direction and limiting value in (Q9) follow, and the integral in (Q10) has the correct factor \(1/(2\tau)\).

The density score is \(\delta_0-T+\mathcal M_W(0,F)\), giving (Q11). The accepted entropy identity then gives exactly
\[
S=\mathbb ET-\mathbb E\overline{\mathcal M}_\tau.
\]
Consequently \(S\le(2-\bar v_c)\mathbb EN\), with positive denominator. This proves the factors in (Q13). Combining the score with \(\mathcal M_W(0,F)\ge v_cT/2\) proves (Q14). The unchanged thermal staircase and nonnegativity of record KL give (Q15).

Rearranging the same identity gives
\[
\delta_0=S-\mathbb E\mathcal M_W(0,F)
+\mathbb E\overline{\mathcal M}_\tau.
\]
Thus the refund sign in (Q16) is positive. Substituting the exact baseline split gives (Q17), with residual coefficient \(v_c-\bar v_c\). The positive-part notation uses the manuscript's standing accepted premise \(\delta_0\ge0\).

## Refined retained-edge proxy

The new baseline cap \(v_c\) is valid for every response edge: its full vacuum mean is \(v_c\), and its remaining mean is nonnegative. The exterior nonlinear prediction and spatial-screen estimates remain unchanged. Replacing only the interior cap therefore preserves both pointwise upper bounds in (Q18).

Every queried edge contributes exactly \(v_c\) to every admissible prediction enclosure and to the clipped screen; its screen value is \(v_c\) because \(24a_cK_*\ge m_*\ge v_c\). Taking an enclosure containing \(U\cup V(W)\) bounds the optimized prediction cost by \(v_c|W|\). Therefore subtracting the same \(v_cN\) after the infimum and minimum proves all inequalities in (Q19):
\[
0\le\mathcal M_W^{\mathrm{ret}}(F)
\le\mathfrak R_W(F)\le v_c(|W|-N).
\]
This is an exact subtraction, not a comparison between two differently clipped functions. Substitution into (Q17) proves (Q20).

The older costs also have the stronger slack bound, now explicitly recorded in the reviewed addition (Q6a),
\[
\min\{\mathfrak C_W^{\mathrm{pred}}(U),\mathcal I_W(U)\}
-\mathcal M_W(0,F)\ge(m_*-v_c)N.
\]
For each enclosure, queried edges contribute \(m_*-v_c\) to upper-minus-actual loss; every other edge contribution is nonnegative by the accepted edgewise comparison. Taking the infimum preserves the inequality. The screen argument is identical. Moreover \(m_*-v_c=2a_c[1-G_c(0,e_1)]>0\) by finite energy at finite \(\beta_c\). This verifies the stated reason for refining the old cap.

## Passage and scope

All assertions use the original four source profiles and complete stopping-record law. At fixed \(R,W,\tau\), the relevant local tilts and accepted record convergence pass the formulas to that actual law; \(T,N\), window losses, and both refined proxies are bounded in terms of \(|W|\). No moment of the full queried set is needed, and no infinite exterior-current law is introduced.

The manuscript correctly treats \(\epsilon_c(\tau)\to0\) as a small coefficient statement. It does not infer smallness of \(\epsilon_c(\tau_R)\mathbb EN\) for growing windows, does not assert a continuity rate, and does not claim positivity of the refunded bracket. The complete-record requirement is material: a charged prefix has an additional residual response. No numerical experiment, navigation edit, or commit was used in this review.

## Canonical consolidation addendum

On 2026-10-08 a separate canonical reviewer, the joint-source reviewer, read the complete actual [canonical consolidation](../work/queried-edge-cost-refund.md), equations (1)–(9), against the complete source (Q1)–(Q20), including (Q6a), and this preceding source review. This reviewer is distinct from the author of the preceding review and is concurrently authoring the separate stopping-loss occupation note. Verdict: **PASS**, with no correction required.

The reviewed canonical file includes the explicit definition of \(G_{c,F}\), the distinct-edge derivative with respect to \(\log t_f\), and the limit \(\tau\downarrow0\). Its exact split, strict old-cost excess, and plaquette constant agree with the source. The homogeneous comparison uses the same tangent at the response edge and larger couplings elsewhere; it does not assume monotonicity of the deletion difference. The free-state supremum argument gives precisely the needed left continuity, and the modulus remains a coefficient without an asserted rate.

The canonical score and entropy signs give \(S\le(2-\bar v_c)\mathbb EN\), with a positive denominator, and hence both floors in (7). The original thermal window and staircase are unchanged. Equation (8) refunds the queried-edge term with residual coefficient \(v_c-\bar v_c\). Both refined observer costs dominate the actual loss edge by edge; queried edges contribute the same \(v_cN\) for every enclosing set. Its subtraction therefore commutes with the infimum and minimum and proves every bound in (9). All expectations retain the original complete-record law, and the growing-window caveat is correct.

Only this addendum was written during the consolidation review. No source, canonical, navigation, peer file, numerical experiment, or commit was changed.

## Quantitative modulus addendum

On 2026-10-08 the joint-source reviewer read both complete updated actual files: the [source](queried-edge-cost-refund.md), including new (Q9a) and (Q20a), and the [canonical note](../work/queried-edge-cost-refund.md), including new (5a) and (10). The reviewer also read the updated helper footer and the earlier review additions. Verdict: **PASS**, with no correction required. Earlier statements in this review that no continuity rate was asserted describe the preceding versions; this addendum records their quantitative replacement.

The source's \(0\le\epsilon_c(\tau)\le\omega_c(\tau)\le C\sqrt\tau\) follows from (VM8)–(VM9) of the independently reviewed [thermal modulus proof](thermal-vacuum-modulus.md). Its two-point estimate and the proof summaries in both updated files retain the correct finite-shell error \(C/L\), finite-cube derivative \(CL\), and choice \(L=\lceil s^{-1/2}\rceil\). The conversion uses the same homogeneous degree formula and \(\beta_c-\beta(u)\le a_cu\). The constants and sufficiently small parameter range remain independent of the source scale, response window, and record.

Both (Q20a) and canonical (10) replace the exact coefficient by its larger explicit upper bound, so the lower-bound direction is correct. They are explicitly restricted to sufficiently small positive \(\tau\). The exact-coefficient certificates, cost floors, queried-zero convention, and original stopping law are unchanged.

The revised introductions, growing-product paragraph, and scope statements consistently distinguish the proved coefficient rate from control of \(\sqrt{\tau_R}\,\mathbb EN\). Neither version asserts that this growing product is small or that the retained-edge proxy is controlled. The helper's completed-review footer accurately cites its actual-file audit and discloses the earlier formula contribution.

Only this addendum was written. No source, canonical, helper, navigation, peer file, numerical experiment, or commit was changed during this update review.
