# Batch 20: finite recovery of the connected four-point signal

Unit **Ising 3.3.6**, 2026-10-12 UTC. This continues B19 at the same unit path. The initial remote main was `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`; the saved own-unit predecessor was `3df166c47f986fbdf7bb29fec75be152fd57a14a`. The [read-only all-unit intake](../input/batch20-intake.md) records the original target, fourteen-unit survey and adopted proof scopes.

The complete original non-Gaussian conformal-limit problem remains **open**. This batch improves a finite nonlinear-response certificate, proves its universal accuracy boundary on actual finite Ising laws, and identifies quantitative restrictions on the original current-loss route. None of these supplies the missing positive limiting connected four-point amplitude.

## 1. A stronger finite response certificate

For the same nonnegative source before an ordered bond comparison, write

\[
 C=E X^2,\qquad
 \delta=\frac{3C^2-E X^4}{2C^2},\qquad
 \widehat C=(1+\epsilon)C,
\]

and let \(\widehat M(h)\) be the upper comparison's actual source response. The [FC manuscript](../work/batch20-finite-magnetic-certificate.md) proves

\[
 \left[
 \frac{\delta}{(1+\epsilon)^2(1+u^2\sqrt{\delta/6})}
 -\frac{3\epsilon}{(1+\epsilon)u^2}
 \right]_+
 \le
 3\left[\frac{1}{h\widehat M(h)}-\frac1{Ch^2}\right]_+
 \le\delta,
 \qquad h=\frac u{\sqrt C}.
\]

The new lower bound uses the raw fourth remainder's ordered-coupling monotonicity and the weighted Lee–Yang zeros. It does not estimate the response difference by an exponentially growing remainder. Exact optimization shows that

\[
 \epsilon=o(\sqrt\delta)
 \quad\Longrightarrow\quad
 \frac{\sup_{h>0}\mathcal F_C(\widehat M;h)}{\delta}\to1.
\]

Thus a sufficiently accurate variance comparison detects essentially all of the actual connected fourth-order signal. The earlier B19 fixed-field estimate used the more restrictive error scale \(o(\delta)\) for its relative-recovery conclusion. The argument concerns detectability; it does not lower-bound the unknown physical deficit by a fixed constant.

For the original full Gaussian source, put \(q_R=C_R/W_R^2\). B15 MR already proves \(\delta_R/q_R\to\infty\) on all real scales, uniformly on ordinary domains retaining a fixed variance fraction. FC therefore permits the relaxed relative covariance budget \(\epsilon\le\sqrt{q_R}\). B19's exact finite exterior-sign construction achieves this when its boundary bracket is at most \(q_R^{3/4}\), in place of the former \(q_R\).

A known finite grid,

\[
 u_j^2=2^j q_R^{1/4},\qquad
 0\le j\le\left\lceil\tfrac34\log_2(1/q_R)\right\rceil,
\]

recovers relative fraction tending to one. It uses no value of \(\delta_R\). All original site fields in that grid tend to zero, with \(\max_j h_j=O(R^{-3/4})\). The finite outer radius exists at each scale, but no growth modulus or efficient computation bound is proved.

The exact same grid works for every finite ordinary free domain \(S\) with \(r=C_{S,R}/C_R\ge\eta>0\). Its certificate and deficit are multiplied by \(r^2\), keeping the raw fourth quantity in original \(C_R^2\) units. FC19 gives the exact variance penalty \(3re_S/[(r+e_S)u^2]\). The domain infimum of its relative recovery tends to one. The result is pathwise and does not replace a current-selected domain law by a mixture identity.

## 2. The order boundary is attained by finite Ising laws

The [CB companion](../work/batch20-certificate-sharpness.md) constructs actual ordered finite ferromagnets with unchanged strictly positive source coefficients. The original system has one weighted independent spin carrying nearly all of the fourth deficit and a large independent bath. The comparison adds disjoint bath edges at the fixed coupling \(J=\operatorname{arctanh}(1/2)\).

For \(n\ge4\), its exact parameters satisfy

\[
 C=1,\qquad \delta\sim n^{-2},\qquad
 \epsilon\sim n^{-1},\qquad
 \frac\epsilon{\sqrt\delta}\to1,
\]

while two analytic field ranges together prove

\[
 \sup_{h>0}\mathcal F_1(\widehat M;h)
 \le\frac{15}{2n^4},\qquad
 \frac{\sup_h\mathcal F_1(\widehat M;h)}{\delta}
 \le\frac{15}{2n^2}\to0.
\]

This shows that the square-root error scale has the correct order for a guarantee over the general finite ordered class. The example addresses all positive fields, including adaptively selected fields. Its law is not the original critical cubic law, and its comparator is not the special B19 exterior compression. No optimal finite constant or original-model counterexample is claimed.

## 3. What the original source-current loss route must pay

The [IW manuscript](../work/batch20-inverse-loss-window.md) uses the same critical \(C_R\) and \(\lambda_R=C_R/W_R\), but its magnetic field is homogeneous. It adopts 3.3.2 LNR's exact finite field-normalizer identity and complete subcritical source-current passage. With

\[
 \beta=\beta_c-\frac{s}{6\lambda_R},\qquad
 J_R(s)=\lambda_R^{-1}\sum_yG_\beta(0,y)
 E^{\varnothing,\{0\}\triangle\{y\}}_\beta[r^{-1/2}],
\]

\(r\) is the full Gaussian-source variance loss after deleting the complete positive union component of the physical root, divided by the original \(C_R\). Positive even current counts and the actual source normalizers are retained.

Raw fourth-remainder ordering gives the new thermal comparison
\(\epsilon_R(s)=(-\kappa_{4,\beta}(X_R))/(2C_R^2)\le\delta_R\).
Combining it with LNR yields

\[
 \delta_R J_R(s)^4
 \ge\frac{24}{e\pi^2}
       (1+s+\sqrt{\delta_R/6})^{-4}.
\]

This is a necessary inverse-loss growth when the deficit is small. It becomes a positive deficit bound only if a sufficient actual row upper bound is supplied.

A stronger route uses the low-loss sublevel row
\(F_R(s,\rho)=D_R(s)\mathbb P^\chi_{\beta,R}(r<\rho)\), with
\(D_R=\chi(\beta)/\lambda_R\). The larger field \(u^2=3\rho/\delta_R\) gives

\[
 \frac1{1+s+\rho}
 \le F_R(s,\rho)
 +\sqrt{\frac{\pi\delta_R}{6\rho}}J_R^{\ge\rho}(s).
\]

Here the required probability of small loss must account for the full factor \(D_R\ge1/s\). A fixed positive probability of large loss is insufficient. If the stated tail and high-loss row bounds were proved, IW gives their full quantitative Binder lower bound, including the required bounds on \(s\) and \(\rho\). Those new upper inputs remain open.

Two actual-model restrictions make this task more precise. First, a deterministic deletion of \(n\) sites satisfies

\[
 r(P)\le(96\beta_c+8)n\lambda_R/W_R.
\]

On the explicit branch \(\lambda_R/R^2\to0\), increasingly long thin paths can have vanishing loss. They occur with positive probability at each fixed subcritical parameter, so radius escape alone cannot imply a pointwise positive loss. Their probabilities are not uniform, and this does not refute an averaged tail estimate.

Second, 3.3.9 MUI's automatic response-transfer window \(\tau_R\le Kh_R\) and a critical fourth-error budget \(\delta_Ru_R^4\le A\), for fixed positive \(K,A\), force

\[
 \frac{J_R(s_R)}{u_R}
 \ge\frac{1}{6K\sqrt A}
       \sqrt{\frac{\delta_R}{q_R}}\to\infty.
\]

Even the full clipped logarithmic upper certificate diverges in that regime. This concerns the certificate, not the physical magnetic response. A successful argument must leave at least one of these restrictions, or prove additional suppression of the actual subcritical raw fourth deficit to order \(q_R\).

## 4. Review, computation and formation

The [FC/CB review](../msg/batch20-review-finite-certificate.md) is by a nonauthor of those proofs; its prior mathematical discussion is disclosed. The [IW review](../msg/batch20-review-inverse-loss.md) is by a nonauthor of IW who helped develop FC and therefore supplies no independent FC vote. Root read the three complete manuscripts and both full reviews, checked the directly used source interfaces, and incorporated the required terminology and parameter-range clarifications.

The final review bindings identify the exact three mathematical files. FC15's integer radius and the fixed-parameter exterior-volume passage were also made explicit. WICK's historical and current source pins were directly verified to have identical Git blob content; they were not two different theorems.

The [exact calibration](../check/batch20-certificate-check.py) and [result](../check/batch20-certificate-check.json) contain 48 exact rational checks of the physical dimer law, independent-block fourth moments, and selected constants at \(n=4,10\). The precursor also checked two scratch-file identity assertions; the integrated checker records the actual manuscript hash directly. The general parameter and all-field conclusions are analytic proofs, not extrapolations from those examples.

An early finite-graph search did not find a violation of the stronger response-difference conjecture \(\widehat M-M\le h(\widehat C-C)\). That search proves no universal inequality. The conjecture is neither adopted nor needed here, and the search was not broadened after the analytic route became available.

## 5. Next research batch

The next useful work concerns an actual original-model estimate. Three concrete questions follow from this batch: joint membership and thickness of the complete susceptibility-weighted source-current component; a homogeneous-field deletion cost retaining the field outside the observation source; and a finite variance-deletion lower bound in terms of the true spin-correlation capacity. Their validity and usefulness must be investigated before adoption. The exact low-loss tail remains the primary quantitative obstacle in IW.

Even a positive Binder floor would still leave the original fixed power and amplitude, uniqueness of the all-real-mesh field law, the full stated OS/clustering conditions, and complete Möbius covariance. These obligations remain separate in the [status](status.md) and [continuation](continuation.md).
