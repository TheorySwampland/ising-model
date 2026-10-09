# Independent review of the amplitude contact

**Unit:** Ising 3.3.7.  
**Batch:** 006.  
**Reviewer:** cluster_spatial006.  
**Author reviewed:** root.  
**Date:** 2026-10-09 UTC.  
**Verdict:** PASS for the complete manuscript AC1–AC30 within its written model, source, and limiting scopes. No mathematical correction was requested, and no author file was edited.

The reviewer did not develop this manuscript, its amplitude score, compatibility obstruction, or scalar variance proof. The whole manuscript and its handoff were read before independently reconstructing the calculations. This is a separate nonauthor review. The original non-Gaussian conformal-limit target remains open.

## 1. Reviewed files and actual dependencies

The exact complete reviewed [work/amplitude-contact.md](../work/amplitude-contact.md) has 21,664 bytes and SHA256 e151cfe2075502fe04b740fe97feaae489e4424bc174d0e549ffe90b64d9e624. The read [handoff](amplitude-contact.md) has 4,927 bytes and SHA256 65e1b507d93ad25444463898a6848965f5a04d361ef7814fbf36ff665a9b2133.

The actual [lattice-ward.md](../work/lattice-ward.md) dependency was read completely, including LW1–LW35, all proofs, failures, and source scope. Its current publication identity is 23,692 bytes, SHA256 3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8. Its complete previous [nonauthor review](lattice-ward-review.md) was also read: 14,843 bytes, SHA256 00cb9dba721d739f74b8f402fa5e2ad44a084fb8cac7f18a0cf23e8afdf8deec. The current proof, rather than that previous vote, was the basis for checking the new application.

The other actually used inputs were checked in their full manuscript proofs during this batch:

- [cluster-compensation.md](../work/cluster-compensation.md), SHA256 ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3: the exact MMS/sliding scope and pointwise positive-correlation consequence.
- [local-noise.md](../work/local-noise.md), SHA256 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd: the signed-source infrared passage and \(\chi_R\le CR^2\).

The complete Section 5 of [semigroup-stein.md](../work/semigroup-stein.md) was additionally read for the critical uniqueness/tail input explicitly used by LW23. That complete file has 21,567 bytes and SHA256 ae100f70e133d9716f984307814af35b4d681bc24aade83461141074d4cf9c22. Critical uniqueness is its previously audited established nearest-neighbor \(d=3\) input; the needed consequence is tail triviality, not a mixing rate, a Poisson inverse, or an auxiliary-time interpretation.

All listed identities were checked directly from the files. No new external theorem, numerical checker, or old scan was required. No numerical test was run. The finite spin identities below were reconstructed algebraically.

## 2. Exact score and amplitude action

The equality in AC2 holds for either central spin value:
\[
 1-\sigma_xs_x
 =\frac{1-m_x^2-\sigma_x(\sigma_x-m_x)}{1-m_x^2}
 =\frac{m_x(\sigma_x-m_x)}{1-m_x^2}.
\]
The multiplier \(m_x\) is measurable without \(\sigma_x\). Multiplying the one-site score identity therefore gives AC3 exactly, including its zero mean, even spin-flip parity, and central-spin orthogonality. At fixed finite \(\beta\), \(v_x\ge v_*>0\) bounds every score uniformly.

The binary conditional family AC4 is positive on a common neighborhood of zero because \(|m_x|\le\tanh(6\beta)<1\). Its logarithmic derivative is
\[
 \frac{\sigma_xm_x}{1+\sigma_xm_x}
 =\frac{m_x(\sigma_x-m_x)}{1-m_x^2}=\tau_x.
\]
Thus the statistical interpretation has the correct sign and normalization, but remains a statement about a single conditional law.

For AC8, the average distance along the endpoint chord from the realized endpoint is one. The Hessian remainder is therefore at most \(\|D^2F\|_\infty|d_x|^2\), without a missing factor of two. Its sum has size
\[
 a^{6-2\Delta}\sum_x|g(ax)|\sum_i|f_i(ax)|^2
 =O(a^{3-2\Delta}).
\]
Replacing \(m_x\) by \(\sigma_x-\eta_x\) leaves the second exact conditional integration by parts AC10. Its derivative is bounded by the same Hessian norm times \(|d_x|\), so the second error has the same power. The leading term is precisely the one in AC7. Fixed-mesh sums are absolutely convergent and Schwartz estimates are uniform for real meshes.

The quadratic identity AC11 has the correct diagonal correction:
\[
 \delta_xY_b^2=2b_x\sum_{y\ne x}b_y\sigma_y,\qquad
 E[m_x\sigma_y]=G(x-y)\quad(y\ne x).
\]
Hence \(E[\tau_xY_b^2]=2b_x(Gb)_x-2b_x^2\). The repeated pair is constant and contributes nothing. For \(h\equiv1\), the text only interprets the summed contact expectations; it does not define an unweighted random sum of scores.

## 3. Displacement, primary weight, and derivative error

The inherited displacement multiplier is independent of \(\sigma_x\), with absolute value at most one. Its chord estimate and exact neighbor reindexing give AC16, with both the factor \(a^{-1}\) and the summation-by-parts minus sign correct. Adding the amplitude term with coefficient \(\vartheta/3\) changes the source divergence coefficient from one to \(1-\vartheta/3\). This gives AC14–AC15. The chosen contact weight \(\vartheta\) remains distinct from the smearing exponent \(\Delta\).

For AC17, signed tests cause no issue: take absolute values of the source factors against the nonnegative two-point function. The inner convolution split at radius \(a^{-1}\) is \(O(a^{-2})\) in a fixed Schwartz seminorm; the outer absolute source sum is \(O(a^{-3})\). Thus the squared field bound is \(Ca^{1-2\Delta}\), and its \(L^2\) bound is \(Ca^{1/2-\Delta}\). The pointwise input is exactly \(G(z)\le C(1+|z|_\infty)^{-1}\), with no stronger exponent or continuum assumption.

Taylor's integral formula gives \(O(a^2)\) for the central-difference error in that fixed seminorm; all shifts have size at most one. Its contact contribution is \(O(a^{5/2-\Delta})\). Together with the amplitude error \(O(a^{3-2\Delta})\), this is bounded by \(O(a^{2-2\Delta})\) on \(1/2<\Delta<1\). Compact uniformity in \(\vartheta\) follows from its linear coefficient.

## 4. Conformal source operators and polynomial domains

The entries of the source-operator table were differentiated directly. In dimension three, the special conformal field
\[
 v(u)=2(b\cdot u)u-|u|^2b
\]
has divergence \(6b\cdot u\). Its amplitude coefficient is consequently \(2(3-\vartheta)(b\cdot u)\), as written.

For \(q=1-\vartheta/3\), expansion of the two operators \(v\cdot\nabla+q\,\operatorname{div}v\) and \(w\cdot\nabla+q\,\operatorname{div}w\) gives AC19, using
\(\operatorname{div}[v,w]=v\cdot\nabla\operatorname{div}w-w\cdot\nabla\operatorname{div}v\).
On a linear cylinder the induced derivation is \(-\Phi({\cal T}_vf)\), so its commutator is \(-D_{[v,w]}\) with the text's convention. The stated opposite sign is correct.

For polynomial conformal fields, AC20 is a functional of summed expectations. Each score expectation is bounded by a constant times the local absolute test coefficient, because \(|m_x|,|A_j(x)|\le1\). A fixed polynomial times a Schwartz test is summable at each mesh. The error sums have the same property and \(v_jf_i\) remains Schwartz. Thus the contact proof applies without introducing an infinite square-integrable random insertion.

The cutoff equivalence also holds at fixed mesh. Differentiating the cutoff adds a term supported in an escaping annulus; its polynomial growth is dominated by the test's Schwartz decay. There is no simultaneous cutoff/continuum-limit interchange. The resulting contact action is correct for every freely selected weight, but need not have zero expectation and does not establish a symmetry.

## 5. First-order compatibility obstruction and local divergence

For a differentiable strictly positive finite joint density, its logarithmic tangent \(V\) has conditional half-log-odds derivative \(\delta_xV\). Since the conditional mean is the hyperbolic tangent of those half log odds, the desired derivative \(m_x\) forces
\[
 \delta_xV=m_x/(1-m_x^2)=\tfrac12\sinh(2\beta S_x).
\]
A difference at a neighboring site gives
\[
 \delta_y[\tfrac12\sinh(2\beta S_x)]
 =\tfrac12\sinh(2\beta)
  \cosh\!\left(2\beta\sum_{z\sim x,\ z\ne y}\sigma_z\right).
\]
Thus the factor \(1/2\) in AC22 is correct. Distinct coordinate differences commute. The two five-neighbor sets of neighboring cubic sites are disjoint, so sums five and three can occur simultaneously. Strict positivity admits this pattern, while \(\cosh(10\beta)=\cosh(6\beta)\) is impossible for every \(\beta>0\).

Only two complete neighboring stars are needed; the rest of the region and any compatible exterior choice do not affect the contradiction. The same four-configuration odds consistency is necessary for a strictly positive infinite specification. The proof rules out this conditional tangent, while correctly allowing a finite global score tilt or another compatible perturbation. For the temperature tangent both neighbor cross-differences equal one.

For the separate local divergence obstruction, AC23 follows directly from the hyperbolic identities for \(\tau_x\). Its central-spin term has no constant Walsh coefficient. The cosine term has constant coefficient \(-\cosh^6(2\beta)/2\), so the full constant is \((1-\cosh^6(2\beta))/2<0\). A finite spatial difference has zero empty-orbit coefficient. This proves the written pointwise obstruction and says nothing about contact quotients or renormalized currents.

## 6. Scalar covariance and the full six-neighbor lower bound

Finite covariance range follows from central-spin orthogonality, not independence: \(\tau_y\) is measurable without \(\sigma_x\) when \(|x-y|_1>1\). The conditional second moment is \(m_x^2/v_x\). Cauchy–Schwarz on neighbor covariances and \(2|h_xh_y|\le h_x^2+h_y^2\) give the factor seven in AC25.

Write \(S=\sinh(2\beta)\). The coefficient on all six open neighbors in AC23 is \(-S^6/2\). After conditioning the odd sublattice, an odd center has six unfixed even neighbors. The other term, containing its fixed central spin, has degree at most five in those variables. Conditional centering preserves the highest-degree coefficient.

No other odd center generates the same six-neighbor product, since different open stars share at most two sites. An even-center score is only linear in the unfixed spins after this conditioning. Conditional Bessel therefore contributes
\[
 \tfrac14S^{12}v_*^6\sum_{x\ {\rm odd}}h_x^2
\]
to the variance. Opposite conditioning gives the same even-site bound. Averaging the two valid bounds yields precisely
\[
 \kappa_\tau=\tfrac18\sinh^{12}(2\beta)v_*^6.
\]
All six-neighbor and parity factors in AC26 are correct. This argument applies to every zero-field nearest-neighbor cubic Gibbs state at finite positive \(\beta\), including non-translation-invariant states. Translation invariance is used later for the summed critical covariance intensity. Large-box indicator weights and finite covariance range then yield \(\kappa_\tau\le\lambda_\tau\le7v_*^{-1}\).

## 7. Four-component limit and slow-source separation

The complete LW23–LW29 proof was checked for the new multiplier \(m_x\). It has every required property: boundedness, fixed local support, and dependence only on the opposite parity. For the four-component combination, \(|K_x^{\rm raw}|\le b_x\) and the single-site variation is at most \(C_\beta\sum_{y\in S_x}b_y\). Thus the Stein chord remainder is
\(C_\beta\|\varphi''\|_\infty\|b\|_\infty\|b\|_2^2\).

The coefficient \(\Gamma_h\) is a finite sum of bounded translated local observations with weights \(h_x^jh_{x+z}^k\). Their absolute sums are bounded by Cauchy–Schwarz and their maxima tend to zero. Critical tail triviality yields covariance decay uniformly over distant translates. The near/far split therefore proves the claimed \(L^2\) averaging without an independence or quantitative mixing assumption.

With \(E\Gamma_h=EX_h^2\), the characteristic-function ODE gives the Gaussian limit whenever the variance converges. The parity exponential estimate also extends exactly: each centered summand has interval length at most \(2b_x/v_*\). Conditional Hoeffding followed by Cauchy–Schwarz gives
\[
 Ee^{tX_h}\le e^{t^2v_*^{-2}\|b\|_2^2}.
\]
This proves uniform integrability of every fixed mixed contact moment.

Finite covariance range reduces the limit to finitely many real-mesh Schwartz Riemann sums. Reflection in axis \(j\) fixes \(\tau\), reverses \(\rho_j\), and permutes the displacement sum, so the integrated scalar-vector covariance vanishes. The inherited vector block is \(\lambda_\rho I\). The joint Gaussian covariance is exactly the claimed diagonal four-component white-noise covariance, with positive intensities. The proof only claims fixed finite Schwartz families.

For slow linear spin sources, the new linear cross term is at most \(\|b\|_2\|d_a\|_2\), and the same LW29 chord bound applies. Characteristic-function separation needs no marginal spin limit. Independence follows only along an existing joint spin-vector limit. Mixed-moment separation additionally needs spin moment uniform integrability to the claimed orders. The deterministic target coefficient norm condition does not assert bounded spin variance or spin convergence.

## 8. Non-tightness and final scope

Multiplication by \(a^{5/2}\) makes the displacement term a nondegenerate vector white-noise combination. The scalar amplitude contribution acquires an additional factor \(a\); its rescaled scalar noise has bounded second moment, so it tends to zero in \(L^2\). For fixed \(\vartheta\) it cannot cancel the leading contact noise.

For nonzero real Schwartz \(v\), the limiting variance is
\(\lambda_\rho\sum_j\|v_j\|_2^2>0\).
Enclosing the shrinking interval \([-Ma^{5/2},Ma^{5/2}]\) in a fixed interval and then shrinking that interval proves
\(P(|{\cal Q}^{(\vartheta)}_a(v)|\le M)\to0\).
This uses the Gaussian limit rather than divergent variance alone.

The approved conclusions are the amplitude contact; the arbitrary-weight primary source action with controlled Boolean errors; the polynomial-vector-field contact functional; the incompatible conditional tangent; the pointwise local-divergence obstruction; scalar covariance coercivity; and the finite-test four-component limit and non-tightness. They construct no compatible geometric or coupling deformation with vanishing conformal Ward expectation and no stress tensor after renormalization.

No exponent selection, original spin limit, non-Gaussian amplitude bound, full OS/clustering theorem, smooth separated kernel, or finite Möbius covariance follows. Those substantive restrictions are correctly retained. Within the written scope every new mathematical claim passes independent review.

