# Review of the spatial parity response budget

Research date: 2026-10-08.

**Verdict: PASS.** The complete actual [parity-spatial-response-budget.md](parity-spatial-response-budget.md), including all thirteen numbered equations, the unnumbered joint budget, and every scope qualification, was read and independently reconstructed. Its reviewed SHA-256 is `795ee12b7cfc7c5b121732774c99c70e0fe6a65d44754cb04094655091f179d2`.

The global \(\ell^3\) response and covariance-product bounds are valid for the original model and source law. The proof uses concentration only for finite test fields and proves global summability by monotone exhaustion. Its collective lower certificate retains the true source entropy and provides no positive macroscopic lower bound without further information about the covariance-product field. No correction is required.

## Actual field and normalization

Equations (2)–(5) retain the four original independent source sums, their common normalization, the actual positive parity source law, and its vacuum-conditional four-replica lift. The entropy of that lift equals the parity entropy because its density depends only on parity and its conditional spin law is unchanged. The bounds \(h_R\le\eta_R\), the critical logarithmic estimate, and the separate cooled fan cap are the established same-parameter statements.

The exact identity

\[
\Delta_e=G_e^3\ell_e+\frac{G_e^2B_{R,e}}{D_R}
\]

agrees with the fully audited [quartic source](parity-quartic-bond-identity.md) and its [combined review](parity-source-transport-review.md#quartic-bond-identity). The product field uses three unordered pairings of covariances of the original smeared observables. Both terms on the right are nonnegative, and the factors of \(D_R\), \(G_e\), and the source masses are correct.

This algebra applies to every physical nearest-neighbor edge. It does not require the edge to lie in the thermal window or to avoid the source supports. The path gives \(J_e\ge\beta_c/2\) on all lattice edges, so isolated-bond GKS comparison yields the common bound \(G_e\ge t_->0\). Each \(\ell_e\) is a derivative defined by changing one finite edge coupling and differentiating a bounded local tilt at the fixed background. Enumerating all these derivatives does not define or assume a simultaneous infinite coupling perturbation.

## Finite score

The actual [spatial score theorem](../work/spatial-score-concentration.md), including its endpoint matrix, support-independent norm estimate (11), and replica-product equations (14a)–(14d), was read directly. It permits arbitrary finite edge supports and repeated physical endpoints. The four vacuum replicas are independent; the source lift need not have that independence.

For a nonnegative finite field \(d\), the four-replica centered product score is exactly

\[
Z_d=\sum_ed_e\bigl(p_{e_-}p_{e_+}-G_e^4\bigr).
\]

Its source-lift mean is \(\sum_ed_e\Delta_e\). The replica-product theorem has coefficient \(\sqrt4=2\) in front of \(H(d)\sqrt{h_R}\), giving (7) exactly. Positivity of each \(\Delta_e\) supplies the lower bound zero.

The two norm estimates use the same critical endpoint kernel and have constants independent of the chosen finite support, the source scale, and the cooled baseline. Thus

\[
2H(d)\sqrt{h_R}+r(d)h_R
\le C_{\rm sc}(2\sqrt{h_R}+h_R)\|d\|_{3/2}
=\Lambda(h_R)\|d\|_{3/2}.
\]

This proves the first part of (8). Summing the exact identity against \(d\) and discarding only the nonnegative response term proves its second part, with the exact kernel norms and true entropy retained. No conditional-kernel contribution to the complete response is omitted.

## Global duality

For finite \(F\), the choice \(d_e=\Delta_e^2\mathbf1_F(e)\) is an admissible deterministic field at the fixed background. It is not a random coefficient field under either probability law. Its test pairing and norm are

\[
\sum_ed_e\Delta_e=S_F:=\sum_{e\in F}\Delta_e^3,
\qquad
\|d\|_{3/2}=S_F^{2/3}.
\]

If \(S_F>0\), division gives \(S_F^{1/3}\le\Lambda(h_R)\); if \(S_F=0\), the same bound is immediate. Exhausting the countable unoriented edge set by finite sets proves (9) by monotone convergence of these nonnegative sums. Summability is a conclusion, not an assumption used to apply concentration or choose an infinite test field.

Pointwise positivity in the exact identity gives

\[
\ell_e\le t_-^{-3}\Delta_e,
\qquad
B_{R,e}\le D_Rt_-^{-2}\Delta_e.
\]

These inequalities prove both parts of (10). Cubing the two nonnegative summands before summing also verifies the joint budget, including the powers \(G_e^9\), \(G_e^6\), and \(D_R^{-3}\). It uses \((x+y)^3\ge x^3+y^3\), not a reverse triangle inequality.

At criticality, \(h_R\le6\log R+C\) gives \(\Lambda(h_R)\le C\log R\) for sufficiently large \(R\). This yields both global bounds in (1). At a cooled parameter, the correct allowance remains \(\Lambda(h_R(u))\le\Lambda(\eta_R(u))\), with \(\eta_R(u)=\eta_R(0)+L_R(u)\) and its separate \(O(R+\log R)\) fan cap. The proof does not replace this allowance by \(O(\log R)\) away from criticality.

## Variational certificate

For \(h_R>0\) and a nonzero finite nonnegative \(d\), the denominator in (11) is positive. Indeed, the diagonal entries of the endpoint matrix include \(d_eG_c(x,x)=d_e\), so \(H(d)>0\). The second part of (8) bounds every displayed ratio by \(D_R\), and hence also bounds their supremum.

To verify the comparison with the cubic norm, write \(b_e=G_e^2B_{R,e}\). If \(b\) is identically zero, that comparison is trivial. Otherwise choose a finite \(F\) with \(\sum_Fb_e^3>0\) and the nonzero test \(d_e=b_e^2\mathbf1_F(e)\). The numerator is \(\sum_Fb_e^3\), while the upper envelope for the denominator is \(\Lambda(h_R)(\sum_Fb_e^3)^{2/3}\). Bounding the denominator above bounds the ratio below, in the direction asserted in (11). Exhaustion after this finite optimization gives \(\|G^2B_R\|_3/\Lambda(h_R)\).

If \(h_R=0\), applying (7) to a single edge gives \(\Delta_e=0\) for each edge. Positivity in (5), together with \(G_e>0\) and \(D_R>0\), then gives \(\ell_e=B_{R,e}=0\). No zero entropy denominator is used.

At criticality, \(\|G^2B_R\|_3\ge t_-^2\|B_R\|_3\) and the logarithmic allowance yield (12); the zero entropy case is trivial as well. The exact variational denominator involves the true source entropy, which is itself a quantity of the original source law. The certificate is a valid relation among those quantities, not an independently evaluated positive lower bound. In particular, no lower estimate for \(\|B_R\|_3\) or for its occupation of the original collar is assumed or derived.

The stated \(N^{1/3}\) gain follows directly when \(N\) products have comparable positive size. It is conditional on such spread being established. The pointwise covariance-product lower inequality remains the older deletion comparison, as credited in the audited quartic source; it is not claimed again as a new lower theorem.

## Spatial count and limit

Equation (13) follows by counting entries of the nonnegative \(\ell^3\) field above \(\lambda\). Cubing the first estimate in (10) gives the factor \(t_-^{-9}\Lambda(h_R)^3/\lambda^3\). At criticality the entropy allowance has cube \(O((\log R)^3)\), independently of any finite observation volume.

For finite \(F\), Hölder with conjugate exponents \(3\) and \(3/2\) gives the factor \(|F|^{2/3}\), as stated. The original window has \(O(R^3)\) edges, giving the \(CR^2\log R\) critical sum bound. Its tangent response differs by the bounded common factor \(a(s)\), so the stated recovery of the earlier full-window order is correct.

The actual Gibbs and source laws, the source scale, and the cooling parameter are fixed before any finite test is chosen. Only finite-support concentration is used; the subsequent passage is monotone convergence of deterministic spatial sums. No infinite score, infinite Gibbs tilt, new field law, or interchange with a growing source scale is required. The original four profiles, normalization, window, and staircase remain unchanged.

The complete manuscript passes without correction. This review edits no proof source, canonical file, or navigation file and uses no script, numerical scan, or commit.

## Canonical backlink

The complete proof is now retained in the [canonical global-budget section](../work/parity-spatial-response.md#global-spatial-budget), with equation tags B1–B13. The [independent integration review](parity-spatial-response-integration-review.md) verifies the full-body correspondence, retained finite-support and entropy scopes, and metadata-only transition to the final source hash. The mathematical snapshot recorded above remains unchanged.
