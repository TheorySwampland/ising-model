# Complete non-author review of the Lipschitz-target channel comparison

Adopted in Ising 3.3.3, batch 48. Root read all 204 LF of the author and all 163 LF of this review. The reviewer independently proposed an early common half-jump idea and contributed upstream EG10a, but did not participate in LG authoring; this disclosure is retained. The subsequently inspected [prior peer PI/NPR intersection](../../../../finite-strength-general-targets/peer-pi-overlap.md) is an adoption attribution, not a claim of an unrecorded source read by this historical reviewer.

2026-10-08. Reviewer: Ising 3.3.3 audit_current_mixing.

**Verdict: accepted as stated; no mandatory correction.** The entire 204-LF author file was read and LG1–LG14 were independently reconstructed, including the arbitrary-field normalized envelope, both channel directions, the exact hybrid background, the vector norm, finite outer/source limits and complete-record passage.

## 1. Identity and precise participation

Reviewed author: audit-old/lipschitz-channel-comparison/lipschitz-target-complete-channel-comparison.md, 15,570 bytes / 204 LF, SHA256 7ee049a6dea344dad116782a6a3cde5c5a22c94a2a0b3c11375a21f1a2dbe897, Git blob 117dbeb1d9a3fbfda9e0494fce79b6b6849b2d76. Its frozen metadata and source manifest were read; its bytes were independently hashed. The author remains unchanged.

This is a non-author review with a disclosed preliminary overlap. Before reading LG, I independently suggested to root the same broad ordered-coupling half-jump route for Lipschitz functions of signed target vectors. I did not participate in the LG author's derivation, read or comment on a draft before its freeze, or provide author feedback used in forming it. I now independently checked the actual written constants, hypotheses, affine gains, telescope and limits. I do not describe the common half-jump idea as one in which I had no earlier involvement.

I previously contributed the negative-side sharpening in the upstream EG review, and authored some older Gaussian-source/SQ inputs. Those roles are retained. My new Gaussian latent-posterior manuscript was frozen before the first reading of LG, and is not an input here. Conversely LG was not an input to that manuscript. This review does not assert either theorem from the other.

## 2. Sources actually read

Besides all of LG, I freshly read the complete necessary EG finite mechanism from its normalized field input through EG11, including EG10a's credited sharpening. EG's prior complete original-file review and source/limit audit remain part of the retained record.

I freshly read published BL1–BL14, including its full ordered finite-spin coupling and nonlinear half-jump proof. Its plane-pruning theorem is not applied to the present bulk channel. The source attribution is proper: ordered coupling is an already published ingredient; LG supplies its weighted spin-envelope and general channel application.

I freshly read GLM9–GLM13 with the preceding entire same-SQ square-kernel calculation, its all-center/diagonal scope and channel error interpretation. My earlier full MG review had independently reread the complete 248-LF GLM source. The original SQ, infrared and Gaussian-normalization sources retain their earlier complete audit scopes; no new all-scale replacement of their selected sequence is made.

I also directly reopened https://arxiv.org/html/2107.09243v3, the original Ding–Song–Sun setup, Theorem 1.1/(1.3) and its single-pin applicability. The stated background permits signed infinite pins, with the finite-background requirement at the site where the perturbation is infinite. This is a fresh theorem-scope check, not another entire primary Section 2 proof audit. The original theorem is used, not the withdrawn alternate appendix argument. The exact retrieved scope is in the adjacent source manifest.

## 3. The ordered coupling gives the normalized envelope, including signed fields

In a finite ferromagnet, condition on common arbitrary real fields and common signed pins away from i. Under the two additional pins sigma_i=+1 and -1, run the unpinned heat-bath chains with common site choices and common uniforms. Ferromagnetism makes the update probability monotone in each neighboring spin; the common background can have either sign. Starting from ordered states preserves order. Taking a stationary joint subsequential limit gives an ordered coupling with the required Gibbs marginals. Finite couplings ensure each marginal's finite unpinned chain is irreducible; completely fixed coordinates cause no problem.

Apply DSS with perturbation infinite only at i. Its right-hand half-jump is the original zero-field two-point function G_xi: the unperturbed sigma_i has equal signs by spin flip, and E[sigma_x|sigma_i=+1]=G_xi. This also gives the exact value one at x=i. Therefore
\[
0\le E(\sigma_x^+-\sigma_x^-)/2\le G_{xi}.
\tag{RL1}
\]
The reference covariance is on the same original graph; common pins are not accidentally removed from the comparison's left side or left on its zero-field right side.

LG1 applied inside the coupling implies
\[
|E_{\nu_+}\Phi-E_{\nu_-}\Phi|/2
\le\sum_x b_x E(\sigma_x^+-\sigma_x^-)/2
\le A_i.
\tag{RL2}
\]
No monotonicity of Phi is needed. The order is used before taking the weighted absolute spin differences.

For a binary variable of mean m, direct expansion over its two values gives the identity
\[
\frac{\operatorname{Cov}(\Phi,\sigma_i)}{1-m^2}
=\frac{E[\Phi\mid\sigma_i=+1]-E[\Phi\mid\sigma_i=-1]}2.
\tag{RL3}
\]
Thus LG6 is exactly the bound required on the regression slope. An unnormalized covariance bound alone would not suffice. Finite fields at the unpinned current site give positive 1-m²; a genuinely fixed site has zero added-channel gain and is treated separately. No uniform finite-energy lower bound is inserted.

## 4. The one-site calculation is affine in any target

Condition on the common hybrid background O excluding i. Given sigma_i, the new channel noise is independent of the rest of the target. Therefore
\[
E[\Phi\mid O,\hbox{new channel}]
=E[\Phi\mid O]+a\{E[\sigma_i\mid O,\hbox{new channel}]-m\}.
\tag{RL4}
\]
The centered increment has conditional mean zero, so its contribution to squared posterior energy is a² times the spin contribution. This remains true when Phi or its background mean is nonzero. Centering globally subtracts the same prior mean squared from both experiments.

The erasure contribution is pi a²v, v=1-m². In the Gaussian channel of precision s, the binary filter satisfies dm_t=(1-m_t²)dW_t and starts at m. The terminal sufficient observation is equivalent to sqrt(s)sigma+N. Its energy M(s,m) satisfies
\[
M'(s)=E(1-m_s^2)^2,\qquad E(1-m_s^2)=v-M(s).
\]
Hence M'<=v-M and M<=v(1-e^-s)<=sv. The conditional scalar linear predictor independently gives M>=sv²/(1+sv). All filter coefficients are bounded and the Itô expectation step is justified.

At the exact calibration s=pi/(1-pi), the two differences are
\[
M-\pi v\le(s-\pi)v\le\pi s,
\]
\[
\pi v-M
\le\pi v-\frac{sv^2}{1+sv}
=\frac{\pi v m^2}{1+sv}\le\pi m^2.
\tag{RL5}
\]
The cancellation in the second display uses s(1-pi)=pi. It would not be correct with a silently linearized mask probability. Multiplying by a²<=A_i² proves the advertised conditional replacement directions.

## 5. Hybrid backgrounds, telescope, and rank-one budget

Each remaining site has one channel: an erasure or its matched Gaussian. A realized erasure contributes a signed pin or a spin-independent absence flag. A realized Gaussian contributes only the field sqrt(s_j)y_j, because its quadratic likelihood term is spin independent. Consequently RL2 applies under every remaining background realization without changing the reference G or the graph's pair couplings.

To estimate the background information about sigma_i, reveal the other channels successively. Its own channel is excluded. At a site j the normalized spin slope is at most G_ij, so the erasure contributes at most pi_j G_ij² and the Gaussian at most s_j G_ij². Martingale orthogonality and zero original spin mean give
\[
E|E[\sigma_i\mid O]|^2
\le\sum_{j:\,E}\pi_jG_{ij}^2+\sum_{j:\,G}s_jG_{ij}^2
\le2\beta_i.
\tag{RL6}
\]
This is not a sum of both channels at every j. It does not require independence of the target slope a and the conditional magnetization m.

Adjacent hybrids share the distribution of O. Apply the pointwise envelope A_i² first, average RL5 with RL6, then sum the adjacent energy differences. This gives the exact coordinate-dependent bounds
\[
-\sum_i\pi_i s_iA_i^2
\le P_E(\Phi)-P_G(\Phi)
\le2\sum_i\pi_iA_i^2\beta_i.
\tag{RL7}
\]
Since s_i<=2pi_i, this also gives the first inequality of LG4. No prior variance or sign of Phi was used.

For the second inequality, Cauchy–Schwarz between the original positive source Z_b and each signed spin-linear combination gives AA^top<=V_bG_I. Congruence by sqrt(Pi) leaves a rank-one left side whose operator norm is exactly S_b. Thus S_b<=kappa V_b. This is a genuine covariance Loewner statement, not an entrywise covariance comparison or an unwanted trace bound. It explains why the bound uses the positive envelope variance rather than Var(Phi).

## 6. Vector normalization and the exact common source

For T_j=N^-1 sum_x v_(j,x)sigma_x and a Euclidean L-Lipschitz F, the triangle inequality yields
\[
|F(T(\sigma))-F(T(\tau))|
\le\frac L N\sum_x
\left(\sum_jv_{j,x}^2\right)^{1/2}|\sigma_x-\tau_x|.
\tag{RL8}
\]
This proves LG10 without an extra factor from summing m individual Lipschitz bounds.

If |v_(j,x)|<=C_jw_x and N=sqrt(V_w), then
b_x<=B w_x/sqrt(V_w), B=L(summed C_j²)^(1/2). Since all original G_xy are nonnegative, V_b<=B². The same bound holds in each finite free outer box by entrywise covariance domination and the prescribed infinite-state normalization. Neither the signed target variance nor the possibly tiny nonlinear variance replaces V_w.

The function F may be unbounded and may have a nonzero constant term. On a finite spin support it is bounded, and at any fixed Gaussian width its absolutely summable source arguments also range over a bounded set. Its Lipschitz constant, rather than its value at zero, controls every inequality above.

## 7. The actual SQ rates and their quantifiers

The exact mask uses pi_i=s_i/(1+s_i), with s_i=alpha w_i/lambda. Since lambda>=1 and alpha<=1, pi_i<=1/2. The Gaussian Schur budget for the same source gives kappa<=alpha.

I checked the complete GLM row bound including its self term:
\[
\sup_i\sum_j\pi_jG_{ij}^2
\le C\alpha\min\{R/\lambda,\lambda(1+\log R)/W\}.
\tag{RL9}
\]
The off-diagonal sum is beta_i, while the j=i term is pi_i. Thus the same full-row estimate controls both quantities in LG4. It is uniform in centers in the Gaussian source tails, not only near the origin.

The second bound is the SQ 3/2-kernel annulus sum: every annulus costs a constant, the innermost atom also does, and the remaining Gaussian mass contributes at most one. The first is the separate infrared square bound. The elementary geometric mean of the two expressions is at most C sqrt(1+log R)/R because W is comparable to R³. This verifies LG11 and, with V_b<=B², LG12.

For the negative direction one may retain s_i<=alpha/lambda directly in RL7; together with S_b<=alpha B² this gives at least -alpha²B²/lambda, consistent with LG13's displayed constant.

These are same-SQ statements; the finite theorem has no spatial restriction, but the stated improved calibration is not relabeled as all-real-scale. No Binder-vanishing hypothesis is used. For any positive strength schedule bounded by alpha_0, the unnormalized error tends to zero. Dividing it by alpha_R³ gives a sufficient vanishing condition alpha_R R/sqrt(1+log R) tending to infinity; its necessity is not claimed.

## 8. Outer boxes, nonlinear source truncation, and the full record

At fixed R and finite observation/source supports, the target has finitely many fixed values independent of the larger free box. Free outer exhaustion makes every relevant spin atom probability converge. Erasure posterior energies are finite sums with positive limiting atom denominators. For Gaussian observations, the means of the finite Gaussian mixtures are a fixed finite collection, and n_H²/p_H<=C p_H. Pointwise convergence and domination by the sum of those Gaussian densities prove the energy limit. Centering by the target's prior mean also converges.

The common source calibration w,lambda,V_w is the prescribed infinite-state one throughout. Positive-envelope covariance domination supplies V_(b,H)<=B², kappa_H<=alpha, and the required full infinite-state row bounds uniformly in the finite outer box.

After that limit, removing the target support cutoff has the deterministic error
\[
|\Phi_J-\Phi|
\le\frac L{\sqrt{V_w}}\sum_{x\notin J}
\left(\sum_jv_{j,x}^2\right)^{1/2}
\le\frac B{\sqrt{V_w}}\sum_{x\notin J}w_x.
\tag{RL10}
\]
It tends to zero at each fixed R. Conditional-expectation contraction then passes both centered posterior energies, with no extra target-moment assumption or unproved nonlinear continuum convergence.

Finally increase finite observation windows under one coupled countable Bernoulli family or Gaussian-noise family. The increasing-sigma-field theorem gives L² convergence of the target posterior. The erasure mask is almost surely finite at this fixed R because its total intensity is finite, but all flags remain part of its definition. The Gaussian record need not be ell²-valued. The finite inequalities pass using uniform deterministic budgets, and only then is the SQ scale varied.

## 9. Accepted scope

LG is a comparison of the complete optimal quadratic prediction energies for each declared Lipschitz target. Its uniformity in a class does not itself couple two posterior random measures or identify their joint laws. It proves no TV or Le Cam equivalence, no fixed finite continuum-record approximation, and no separating-boundary CP17. Its targets and coefficient arrays are deterministic, even when scale dependent; adaptation to the observed data is outside the theorem.

The original EG positive-target restriction was not silently ignored: LG supplies the needed normalized nonlinear envelope before using the already proved binary mechanism. The proof uses original Ising laws and retains all background fields, pins, target overlaps and source tails. No Gaussian latent-deconvolution result is used.

I accept LG1–LG14 and the stated full-record SQ consequence within those limits. All source and preliminary-participation distinctions above remain part of this verdict.
