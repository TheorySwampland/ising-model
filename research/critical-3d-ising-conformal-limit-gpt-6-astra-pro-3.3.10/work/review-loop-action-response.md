# Independent review of the actual plaquette action response

Date: 2026-10-09. Reviewer: /root/weyl_contact. Author: /root/exchange_stress.
Reviewed [loop-action-response.md](loop-action-response.md), in particular L4, L7–L14, L16–L19 and L23–L25; then read back the final L21a, revised §4.2 and strengthened L25. No author file was modified, and no finite enumeration was repeated.

**Disposition: the finite action, exterior-marginal, higher-degree counterterm and explicit bilinear-stress identities are correct.** Both the historical bubble version L21 and the final unconditional O(sqrt(a)) strengthening L21a are supported. The exact remaining nonlinear response is specified; neither its vanishing nor its nonvanishing against fixed macroscopic spin sources follows from this review.

The signed-variance strengthening was independently reconstructed by this reviewer in [review-diagonal-shear-variance.md](review-diagonal-shear-variance.md), D1–D12 in full, including the ordinary off-diagonal variance input. The author then incorporated it as L21a and retained L21 as the historical absolute-covariance route. The final text correctly keeps the field-product moment premise M in L25. L22 is an exact identification of observables; its additional OS Dirichlet claims retain the hypotheses and review of their separate spectral source.

## 1. The actual path and its exterior law

In the author's convention, the density of the forward pushforward is
μ(T_π^{-1}σ)/μ(σ). The inverse configuration has σ_{p_{k+1}} at p_k. The square's four internal edges are permuted as a set; only the sixteen external bonds change. This gives the stated Δ^+ and, on reversing the cycle, Δ^−. Each interpolated energy keeps an original external bond with coefficient β(1−s) and adds its reconnected version with coefficient βs. Thus each separate 0≤s≤1 path is a real ferromagnetic pair model, though not a nearest-neighbor cubic one at intermediate s. A signed difference of its two tangents is not itself claimed to be a positive-rate path.

The endpoint likelihoods have total mass one, by the finite spin permutation. Therefore integrating the normalized expectation derivative

$$
\frac{d}{ds}\langle F\rangle_{\mu_{s,\pm}}
=\operatorname{Cov}_{\mu_{s,\pm}}(F,\Delta^\pm)
$$

gives exactly L4; no missing partition factor remains at s=1. The intermediate measures must remain inside the integral.

For a fixed exterior, the conditional spin law has four-cycle interaction and fields A_k. Positive interpolation changes its k-th field to (1−s)A_k+sA_{k−1}. Integrating the four core spins gives z_{s,+}(A)=Z_{s,+}(A)/Z_0(A). Conditional permutation invariance at the two endpoints gives z_0=z_1=1 but says nothing of an intermediate z_s. The full exterior likelihood is exactly z_s/Ez_s. Consequently a purely exterior addition preserving this prescribed conditional path and fixing the original exterior marginal must equal −log z_s up to a constant. This proves the uniqueness claimed in L8 within the fixed-path qualification.

All increments are bounded by 32β. For fixed support they define bounded densities over the prescribed free infinite-volume state. At fixed a the Schwartz spin sums are deterministically absolutely convergent. These two bounds justify first taking the free-box limit, removing source truncation, and differentiating the local interpolation; no estimate uniform in a is extracted from boundedness of an individual microscopic likelihood.

## 2. The conditional nonlinear response is nonzero

Put q=A_0−A_2 and r=A_1−A_3. Then

$$
D=\beta[q(\sigma_1-\sigma_3)-r(\sigma_0-\sigma_2)].
$$

On the fiber σ_0=−σ_2, the internal energy
β(σ_0+σ_2)(σ_1+σ_3) vanishes. Summing the two opposite-spin choices gives
4 sinh(βq), and each remaining independent spin sum gives 2 cosh(βA_j). Thus the numerator of the conditional expectation of σ_0−σ_2 is
16 sinh(βq) cosh(βA_1) cosh(βA_3). Interchanging the two opposite pairs gives the second numerator. This proves the sign and factor 16β in L10.

For A=(4,2,0,0), the bracket in L10 reduces to

$$
4\sinh(2\beta)\cosh(4\beta)
-2\sinh(4\beta)\cosh(2\beta)
=4\sinh^3(2\beta).
$$

Writing u=e^{2β}, the four-spin partition sum is
4u^{-3}+5u^{-1}+3u+3u^3+u^5. Hence L11 has numerator
8β(u−u^{-1})³ and is positive for every β>0, not merely the finite-check parameter.

Conditional RN normalization gives E[S|outside]=0 exactly, so E[N|outside]=−C. A fixed sixteen-spin exterior configuration realizing the witness has probability at least p_β^{16}, by sequential single-spin finite energy, with p_β=(1+e^{12β})^{-1}. Conditional Jensen gives
||N||_2≥κ_βp_β^8. Pairing with the event indicator gives magnitude κ_βP(event)≥κ_βp_β^{16}. These are the L13 constants.

The event indicator's Walsh coefficient absolute sum is one. The free state and N are globally spin-flip even, so all odd-monomial pairings vanish. At least one even exterior monomial must therefore have pairing of magnitude at least the same lower bound. This is a local microscopic witness only.

## 3. Why an exterior pair counterterm cannot do the job

The four exterior groups have disjoint vertex sets. Because C only depends on each group sum A_k, averaging any putative pair representation over permutations inside each group preserves C and leaves only a constant, A_k², and A_kA_l. Global spin-flip symmetry eliminates linear terms. Rotation averaging leaves precisely the four-dimensional span in L14: constant, sum of group squares, adjacent-group products, and opposite-group products.

Every function in that span is reflection even. Directly from L10, or from the orientation reversal of D, C is rotation invariant and reflection odd. The explicit positive witness excludes the zero function. Thus C is not in the exterior degree-zero/two Walsh sector, and some even degree at least four is present.

Reflection maps C_+ to C_−. If either individual derivative of the fixed-marginal counterterm were a pair polynomial, reflection would make the other one a pair polynomial too, contradicting their difference −C. This establishes the stated obstruction for both prescribed interpolation directions. It does not exclude a different core conditional path or an auxiliary graph.

## 4. Independent reconstruction of the commutator and tensor factors

A single plaquette of weight h gives the directed cycle p_0→p_1→p_2→p_3→p_0 in the skew matrix A_h. Hence on its four core sites
(A_hσ)_{p_k}=h(σ_{p_{k+1}}−σ_{p_{k−1}}). The internal-neighbor contribution to
(Nσ)^T A_hσ cancels as
(σ_{p_{k+1}}+σ_{p_{k−1}})(σ_{p_{k+1}}−σ_{p_{k−1}})=0.
The remaining external field contribution is hD/β. Summing plaquettes proves the first equality in L16.

Since N is symmetric and A_h skew,

$$
\sigma^T N A_h\sigma
=\tfrac12\sigma^T(N A_h-A_hN)\sigma .
$$

For the pair (x,x+2e_l), the commutator entry is
J_l(x+e_l)−J_l(x). For the main diagonal of a kl plaquette it is

$$
B_{kl}(x)=J_l(x+e_k)-J_l(x)+J_k(x+e_l)-J_k(x);
$$

the other diagonal has entry −B_{kl}(x). The matrix quadratic form counts each unordered spin pair twice. After the external factor 1/(2a²), the first pair therefore has coefficient
β[J_l(x+e_l)−J_l(x)]/(2a²), while the main plaquette diagonal has coefficient βB_{kl}(x)/(2a²).

The diagonal stress at x+e_l supplies the negative of the first coefficient. The full symmetric tensor contraction counts Q^0_{kl}e^a_{kl} twice, so the off-diagonal definition β/2 times the difference of the two diagonal spin products must be paired with e^a_{kl}=B_{kl}/(2a²). It then supplies exactly the negative of the second coefficient. The diagonal constants disappear because the discrete flow has zero divergence. This fixes all three potential ambiguities: β/2 in Q^0, 1/2 in the off-diagonal strain, and the minus sign

$$
\mathcal D_a(h)=-T_a^0(e^a[h]).
$$

The distinct vertex and plaquette-center locations in L17–L18 are necessary for these exact coefficients and are correctly retained.

## 5. Test replacement and the inherited source estimate

J_i is a central first difference of h in direction j at the midpoint of an i-edge, and J_j is the negative corresponding i-difference. Applying the strain difference about the stated component center yields central second differences. Thus e^a[h]−e(v_h)=O(a²) in every fixed smooth-test seminorm. A quadratic h on the entire relevant stencil has no remainder.

For the original bubble estimate, every coefficient error has magnitude O(a²), on O(a^{-3}) sites. The four-spin covariance bound previously recorded in this unit is

$$
0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_r\sigma_s)
\le G(u-r)G(v-s)+G(u-s)G(v-r).
$$

Each bilinear here has uniformly finite lattice offsets. Taking absolute coefficient bounds and applying Cauchy–Schwarz to the displacement sum gives at most C B(C/a) for each first site. The variance is therefore bounded by C a⁴a^{-3}B(C/a)=C a B(C/a), as claimed in the original L21. The mean is exactly zero: all diagonal means agree by cubic symmetry and both strains are traceless; each off-diagonal mean vanishes by reflection.

The linked one-bump result supplies the claimed vanishing, including the a^{5/4}/sqrt(|b_a|) bound on an arbitrary mesh subset within its normalization window. That statement remains conditional on the one-bump second-moment premise. Pairing the replacement error with a fixed spin-source product is valid by Cauchy–Schwarz and the separately inherited fixed-moment bound M. No small coefficient alone is used to remove an uncontrolled volume sum.

The previously reviewed E26 is
< (A_a(h)+P_a(v_h))F_a > = O(a²+b_a²a^{-3})
for arbitrary fixed overlapping Schwartz probes under M. Combining the exact identity A_a+T_a^0(e^a)=N_a with this gives

$$
\langle[P_a(v_h)-T_a^0(e(v_h))]F_a\rangle
=-\langle N_a(h)F_a\rangle
+O(a^2+b_a^2a^{-3}+\sqrt{aB(C/a)}).
$$

This is the original bubble form of the estimate; its sign is correct. The mathematical residual is precisely the fully specified S−D sum for this candidate; no additional unknown stress has been hidden in its definition.

**Final-version readback.** The new L21a applies the now independently reviewed D11 to δE_a=e^a[h]−e(v_h). Both traces vanish at the same vertices, all off-diagonal components stay at their actual centers, and the squared coefficient norm is O(a). Thus the replacement has unconditional L² cost C_h sqrt(a). The final L25 replaces the last displayed bubble term above by sqrt(a), using M for the uniformly bounded ||F_a||_2. The revised §4.2 correctly distinguishes the newly proved diagonal ordinary variance from an unproved diagonal OS Dirichlet improvement. No remaining scope correction is required for this upgrade.

## 6. Review boundary

The new actual-model statements checked here do not require a critical exponent, a stress tensor limit, or a global conformal assumption. They exhibit both a valid pair-action interpolation and its unavoidable exterior response. The source matching and the indicated continuum budget retain the explicit earlier moment hypotheses.

The local lower bound for N does not establish a lower bound for its singularly weighted macroscopic sum against fixed smooth spin probes. The candidate remains unrenormalized and solves neither the full symmetric Ward divergence nor its compatible Weyl trace. Future work must estimate the specified nonlinear response, or specify and control the additional counterterms. No correctness revision is required for the core identities and scope reviewed above.
