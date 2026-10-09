# Independent review of the full-strain and conformal response

Date: 2026-10-09. Reviewer: root / Lacia, not the author of the reviewed manuscript. Reviewed: [trace-conformal-response.md](trace-conformal-response.md), complete CW1–CW33 and all scope/provenance paragraphs.

**Verdict: approved in the displayed scope.** The arbitrary-vector NN commutator, corrected full-strain estimate, actual trace's small auxiliary leg, dilation-to-Weyl conversion and complete conformal-response bridges are valid. They close source and contact comparisons, not the physical vanishing or common nonzero normalization.

The author and reviewer exchanged the stencil and the convention K=M−κD while developing separate infinitesimal and finite-time manuscripts. This is a nonblind nonauthor review; it is not a claim of an independent rediscovery of the shared stencil. The review below reconstructs the new coefficient and response estimates. The root's separate finite-time theorem is being reviewed by the trace author, with these roles recorded.

## 1. Inputs and exact original state

The reviewer read the full current manuscript, the previous Gaussian-loop bridge in full, the previous diagonal-variance manuscript D1–D12 in full, the original Weyl definition and finite-flip identity in its source, and the full auxiliary-flow independent review including the conditional-action proof. The finite conditional action AC20 and the retained source estimates used in CW30 were also checked at their actual displayed formulas. The older full audits remain the provenance for the exact HS lift and the original signed-source bound; this review does not relabel a new full read of every historical source.

All expectations use the original critical free NN state, its exact auxiliary joint law, or its unchanged odd-spin marginal. No deformed state has been assigned RP. No critical moment, stress limit or non-Gaussian scaling law is used to justify an unconditional characteristic estimate.

## 2. Matrix coefficients and actual source centers

The commutator H=MB−BM is symmetric because M is skew and B is symmetric. Its diagonal is 2βΣ_y M_xy, not zero at each site. The λ terms cancel.

For the pair x,x+2e_i the coefficient H_xy is β[m_i(x)−m_i(x+e_i)]. The CW5 diagonal strain at the midpoint x+e_i, multiplied by the pair coefficient −β/2 in Q^0_ii, gives precisely this number. For the plaquette with corners x,x+e_i,x+e_j,x+e_i+e_j, the first diagonal coefficient is
β[m_i(x)+m_j(x)−m_j(x+e_i)−m_i(x+e_j)].
The opposite diagonal has its negative. The factor two in the full symmetric tensor contraction therefore reproduces both coefficients.

The constant diagonal spin-square sum is βΣ_x(M1)_x. It equals the constant part of T^0(e^a), and the finite antisymmetric edge sum makes its total zero. Keeping the local matrix diagonal is nevertheless essential for the subsequent slow-source commutator cancellation. This independently verifies CW4–CW7 with the actual staggered centers.

For a smooth source, direct expansion of
[w(z+a/2)f(z+a)−w(z−a/2)f(z−a)]/(2a)
gives w∂f+(∂w)f/2+O(a²), summed over axes. The multiplication term is therefore exactly half the divergence. It is consistent with M1=(3/2)ω_a and cannot be removed for compressible v.

## 3. Full strain and trace error

For the diagonal coefficient,
[w(z+a/2)−w(z−a/2)]/a
=∂w+a²∂³w/24+O(a⁴).
With w=v_i−a²∂_i²v_i/24, the second-order error cancels. In the off-diagonal coefficient, the two edge centers are symmetric about the true plaquette center, giving an O(a²) error. The corrected trace error is thus O(a⁴), uniformly with all fixed derivatives and in one compact collar.

The tracefree part has coefficient ℓ² norm O(a^(1/2)), since a⁴ times O(a^(−3)) is O(a). D11 applies at each vertex, rather than merely to an integrated zero trace. The remaining scalar piece has deterministic absolute size bounded by a constant times O(a^(−3))·O(a⁴)=O(a), because every Q^0_ii is bounded. Therefore CW10 and CW11 follow. No scalar susceptibility or centered energy covariance is required.

The uncorrected full scalar error would only have an O(a^(−1)) deterministic budget. The manuscript correctly treats that as a failed estimate, not as an actual divergence lower bound.

## 4. The scalar trace matrix retains its spin-square term

For ±1 spins,
(σ_(x+e_i)−σ_(x−e_i))²=2(1−σ_(x−e_i)σ_(x+e_i)).
Thus β/4 times the squared difference is exactly Q^0_ii, and
H_w=(β/2)Σ_i(D_i^ell)^T diag(w)D_i^ell
gives half its quadratic spin form equal to Θ. The factors in CW13–CW14 are correct.

On smooth coefficients and sources the first unnormalized central difference is O(a). After multiplication by smooth w, the adjoint central difference gives another O(a). Hence H_w C f=a²g. The commutator H has the same property from B_a=αI+βa²Δ_a:
H C f=βa²[M,Δ_a]C f.
The source operator M remains uniformly first order even without a zero row sum.

This small leg is a statement about smooth deterministic functions. It does not require the microscopic auxiliary field or tanh φ to be smooth, and does not prove boundedness of the raw scalar response.

The general conditional Gaussian identity CW16 was recomputed by expanding ψ=σ+η. Its linear contact is +i b σ^T L C f and its centered quadratic contact is −b² f^T CLCf/2. With L C f=a²g these give exactly the two rates in CW17. The deterministic Gaussian factor must remain on the left, as it does.

## 5. Dilation score, thermal insertion and Weyl sign

Let L_D=DB+BD. Then
S_(L_D)=σ^T DBσ and Tr(C L_D)=2TrD. Consequently the definition of Q_D in CW18 is the correctly Gaussian-centered quadratic.

The potential identity can legitimately replace tanh φ by σ only while the rest of the observable is φ-measurable. Performing that step and then integrating the original independent Gaussian gives
e^(q/2)E[V_D e^(iY)]
=μ[(E_D+iΦ(Df))e^(iΦ)].
It does not identify V_D and E_D as random variables.

For Q_D the linear Gaussian term is iΦ((D+BDC)f). Subtracting the preceding potential term leaves +iΦ(BDCf). The quadratic term is
−b² f^T(CD+DC)f/2=−b² f^TDCf,
which confirms the coefficient one in CW20.

The commutator [B,D]Cf=βa²[Δ_a,D]Cf has a uniformly smooth source leg. The apparent first-order terms cancel between the opposite NN directions. This proves CW21 and its original-state Lp cost O(|b|a^(−1/2)); the remaining deterministic contraction has cost O(b²a^(−3)).

Independently, the original finite flip gives
μ[W_x F]=μ[(F−F^x)/2].
For a characteristic source,
(1−e^(−2ib f_x σ_x))/2=ib f_x σ_x+O(b² f_x²).
Thus CW22 has the positive Weyl sign. The scalar functions E_D (NN thermal), Θ (distance-two trace), and W (flip contact) are genuinely distinct. CW23 compares complete score responses and never identifies those operators.

## 6. Actual density score and complete response

The conditional action uses C_II from the infinite kernel and the exact outside linear coefficient. Its gradient is (Cφ−tanhφ)_I. The vector field Kφ has divergence TrK=0 for the chosen ω_a, so the derivative of the actual pushforward density is (Cφ−tanhφ)^T Kφ. For general D the −TrD in Q_D is exactly the divergence correction. The identity A_K=Q_M−V_M−κA_D follows with κ=3/2−Δ.

Recompute the deconvolved sum in CW27:

- V_M contributes S_a+iΦ(Mf).
- (Z−1)Q_M contributes (Z−1)S_a plus its small Gaussian contacts.
- −ZQ_Θ contributes −ZΘ_a plus its small contacts.
- κA_D contributes +κ iΦ(Df), up to the already quantified error.

The spin tensor is therefore Z(S_a−Θ_a)=Z T^0(E^a), and the source is M+κD. Its continuum limit is v·∇+(3−Δ)ω. This verifies CW26–CW28, including the sign of the thermal/Weyl compensation and the same Z in both tensor sectors.

The error is O(√a+|b|a^(−1/2)+b²a^(−3)). It vanishes throughout the target interval, with no M because the characteristic multiplier has modulus one. It does not show the resulting response tends to zero or that any common finite nonzero Z exists.

## 7. Polynomial and retained-field quantifiers

The real-source version of the dilation calculation has a positive quadratic source contraction. Differentiating its specified Gaussian normal product yields, for each unordered pair r<s, exactly
b² f_r^T(CD+DC)f_s.
The first-leg term is BDC, not D alone until the paid a² comparison. This checks CW29. Under M, all untouched field factors have the needed actual moment norms. No Gaussian contraction multiplying an unknown raw tensor response has been suppressed.

CW30 uses the existing tensor-innovation and centered conditional-phase bridges only on the pointwise tracefree C(v). The source leg g=L_v^Δf needs no incompressibility: its conditional source defect is bounded by b²Σ_E|gf|, and its phase error is multiplied by ||Ψ(g)||₂≤C|b|a^(−5/2). This gives precisely
γ_a=b²a^(−3)+|b|³a^(−9/2)+b⁴a^(−11/2).
The tensor cost is |Z|(ε_a+δ_a). Each is vanishing at the stated target powers.

The original Gaussian q^G and the conditional Bernoulli average bar q are different deterministic quantities. Both retained factors are required to avoid multiplying their small difference by an unknown raw response. No arbitrary retained multiplier is allowed in the score identity; the manuscript respects that boundary.

## 8. SCT support, actual trace contact and remaining gap

For the SCT polynomial v_i=2(b·z)z_i−|z|²b_i one has ∂_i²v_i=2b_i. The correction is the constant vector −a²b/12 and has zero strain. All centered differences of this quadratic polynomial give the exact derivative at the prescribed centers. Thus E^a[v]=0 whenever the complete stencil lies in the region where v equals that polynomial. This is the actual CW31 identity, not an appeal to a continuum limit.

The representative in CW32 has trace −ΔW by definition. If its divergence were canonical, its full strain pairing would be
−ΣΦ(div(vf)), and subtracting the trace term moves Δωf to give precisely the CW28 source. The divergence condition is still open. The definition alone does not create it.

The tensor response then lives in the cutoff region, but its expectation need not be small. The previous signed SCT dipole condition and the order of limits remain necessary within the stated conditional route. Component centers are kept in CW33; no unproved relocation of raw insertions to one common grid occurs. The new OS bounds cannot simply turn a surrounding shell into a vanishing response.

The review therefore accepts CW1–CW33 with the exact source, moment, support and limit restrictions of the author manuscript. No mathematical correction is required. Finite checks, when recorded by the author, address the new coefficient risks only and are supplementary to these proofs.

