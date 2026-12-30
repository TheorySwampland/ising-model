# Independent review of the Gaussian heat–scale bridge

Date: 2026-10-07. Reviewer: root of Ising 3.3.3, distinct from the investigator who authored [gaussian-heat-scale-bridge.md](../../../../../../../../work/gaussian-heat-scale-bridge.md). **Verdict: GHSC1–GHSC33, including GHSC10a–c, pass with their stated source and limit scope.** No mathematical correction was required. The only change on adoption was replacement of the scratch-status paragraph by the review link.

The full 586-line candidate was read and independently recomputed. Its frozen candidate SHA256 is 0a35de9a775f82b0d69c17b06f8696eb43f2ca8d38139686d81724ab1e4309b7, Git blob 238ca8ca1ebbc3e2ff35e0d927a544e71967562b. The adopted body retains all its formulas and proofs. This review does not certify an absolute positive critical Binder limit.

## 1. Direct source scope

The following sources were read directly for this review, in addition to the current complete candidate:

- The complete current 275-line peer Gaussian heat main at 52d694c8b02206c991d8d7483f129b8eeddcbb41, blob 69d3fdd2268db928b815f1b003e0f630e01c5d3d. Its §§2–6 matrix construction, Gaussian-tail energy and static heat bounds were independently reconstructed. Its §7 historical lifetime screen was read but is not an input to this proof.
- The complete peer heat review, blob c4191e076ea3fecee0afc8f92a068d372736a71d. It binds an earlier 17,854-byte main, blob 027717836a25ecb834505be9463d38d9f2bd3f38. Approval here binds the actual current main after direct reconstruction, rather than assuming that older object or applying its review label without inspection.
- The already fully reviewed own [Gaussian logarithmic comparison](../../../../../../../record-laws/pair-prior-dedup/gaussian-source-logarithmic-comparison.md), blob 643e6f11dca64694caf0532582f3bb62423025d3. Its definitions, A3a–g, A5 and A12 were read again to check all normalizers, the finite signed-test use, and the sign of the integrable residual. The earlier full review and original RD source chain retain their recorded attribution.
- The primary [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, Corollary 1.3 (1.4), and Remarks 1.2/1.4. The relevant statements were reopened directly. They allow arbitrary signed background fields relative to the zero-field maximum; they do not assert monotonicity between arbitrary two mixed-field states.

No entire historical lifetime chain or additional original paper is claimed to have been newly certified. The new proof is static in the actual infinite-volume spin moments. It has no deletion-history, hole-law, or field-limit prerequisite.

## 2. Global endpoint envelope

The Gaussian Fourier series is nonnegative at every torus frequency. Multiplying the finite positive spectral measure of G by this series proves that F_N=G*w_N is positive definite; hence |F_N(x)|≤F_N(0). This uses the covariance positivity of G, not pointwise monotonicity of a correlation function.

For the other side, direct expansion of the Gaussian gives

\[
F_N(x)=w_N(x)\sum_yG(y)w_N(y)e^{x\cdot y/N^2}.
\]

Pair y and −y. Evenness and nonnegativity of G turn the exponential into cosh≥1, so F_N(x)≥w_N(x)F_N(0). Summing after multiplying by w_N gives the two bounds on V_N. Division then gives exactly

\[
\frac{w_N(x)^2}{\sum w_N}\le\psi_N(x)^2
\le\frac{w_N(x)}{\sum w_N^2}.
\]

The denominator directions are correct. The estimate is genuinely global in x; it does not extend a plateau-only lower bound without its Gaussian factor. Positive Poisson terms at frequency zero give Σw_N²≥π^{3/2}N³. The displayed elementary Fourier-tail estimate gives Σw_N≤16N³ for every real N≥1. No exponent, susceptibility growth or normal-coordinate monotonicity enters.

## 3. Positive quartic geometry and the core lower bound

The finite signed-field covariance maximum has Hessian
−κ₄(σ_x,σ_y,M_v,M_v)≥0 for arbitrary signed v. Contracting x,y against the same nonnegative source g makes the Hessian of −κ₄(M_g) nonnegative on the positive source cone. The degree-four convex functional has a subadditive fourth root there; the normalized convex-combination proof in A3a supplies this step. Entrywise fourth-cumulant nonnegativity is separate and supplies coordinatewise order. It includes repeated labels, so every nonzero nonnegative source has positive quartic value.

Translation invariance and this triangle inequality imply q(p*g)≤q(g). Countably many translates pass in ℓ¹, where every spin cumulant is continuous. Thus the use of Gaussian convolution in the current note retains the full original source normalization.

Completion of the square gives GHSC6 exactly. In one dimension the shifted numerator is at least (999/1000)√π N and the denominator at most (1001/1000)√(2π)N. The bound on Fourier tails is uniform in the shift and in real N≥1. Their three-dimensional ratio exceeds 1/3. Consequently the wider unnormalized variance is at most 9V_N, and the wider unnormalized fourth defect is at most 81K_N. Neither is an assumed comparison of normalized Binder defects.

Multiplication of each leg of the ordered two-source or four-source law by exp(|x|²/(4N²)) changes that leg to w_{√2N}. This proves GHSC9 with constants 9 and 81 and no residual inverse-defect factor. Every polynomial moment of the rescaled endpoint laws is uniformly integrable. Thus the finite-dimensional Wasserstein compactness claim has the stated every-finite-order scope. This is not compactness or uniqueness of an Ising field law.

The reverse core comparison was checked independently. For any even 0≤ζ≤1,

\[
(p_N*(w_N\zeta))(x)
=\frac{w_N(x)}{\sum w_N}\sum_y\zeta(y)w_N(y)^2
\cosh(x\cdot y/N^2)
\ge a_N(\zeta)w_N(x).
\]

Combining monotonicity and convolution contraction gives q(w_Nζ)≥a_Nq(w_N). The identical L²-source argument gives its degree-two version. Raising to the corresponding degree is precisely the expectation of ∏ζ(X_i) under the **original** ordered law. There is no independence or positive-association premise on the defect-weighted endpoints.

For |x|_∞≤RN, the exact count 2⌊RN⌋+1≥RN and w_N²≥exp(−3R²) give a_N≥R³exp(−3R²)/16. Therefore the original core |x|_∞≤N retains at least (exp(−3)/16)⁴ of all four defect endpoints. This positive number is small but uniform. The compact auxiliary source is used to estimate this event; it never replaces the magnetic source in the heat response.

## 4. Reverse heat comparison: positivity and constants

Direct multiplication of the full-source matrix gives

\[
\psi_N(x)A_N(x,y)\psi_N(y)
=\frac{w_N(x)w_N(y)L_N(x,y)}{V_N}
=\delta_N\Pi_{N,12}^{(4)}(x,y).
\]

The last equality uses K_N=2δ_NV_N². The two integrated source legs and the two displayed endpoint legs all remain in the original four-source law. This checks the factor two as well as the meaning of the marginal.

For the fixed box [−ℓ_N,ℓ_N]³ with ℓ_N=⌈3N⌉, the Dirichlet ground vector is the normalized product of cosines stated in GHSC18. In one coordinate Σcos²=ℓ_N+1. Its eigenvalue is 6N²(1−cos(π/(2ℓ_N+2)))≤π²/12. In the core each cosine is at least √3/2, and ℓ_N+1≤5N, yielding v_N²≥27N^{−3}/(64·5³). The global upper envelope for ψ_N² then gives v_N≥a_*ψ_N in that core, with the stated a_*².

The lower comparison uses a genuine Loewner inequality:

\[
e^{-tH_N}\succeq e^{-t\lambda_{1,N}}v_Nv_N^{\mathsf T}.
\]

Congruence by χ_N and trace pairing with A_N⪰0 preserve this inequality. Only afterward does entrywise positivity of A_N permit restriction of ⟨χ_Nv_N,A_Nχ_Nv_N⟩ to the core. The two-coordinate core event contains the all-four core event. These distinct positivity arguments yield exactly the constant in GHSC17, uniformly for 0<t≤1 and every real N≥1.

The upper estimate instead uses killed-walk entrywise domination, the lower envelope of ψ_N on the fixed observation support, and entrywise positivity of A_N. It does not infer an upper rank-one Loewner comparison. Both directions keep exactly the peer's original cutoff and rounded auxiliary box. The lower bound also works as t↓0; it is not a small-time heat-kernel lower estimate between distant points.

The full-source energy input was rechecked in the actual peer main: the vector norm identity for √F_N, the Gaussian difference envelope, and two covariance bounds control the complete lattice gradient energy by CN^{−2}V_N. Multiplication by χ_N adds the same order, with all Gaussian tails retained. The exact cumulant decomposition h=b−𝔽/2 and μ−Cχt≤b≤μ therefore give c_*δ_N−Cχt≤g_N(t)≤h_N(t). No positive absolute defect or positive preassigned-time smaller bracket follows from this by itself.

## 5. Normalized spatial spectrum

Tr[A_Nχ_NE_N(I)χ_N] defines a positive finite measure because E_N is a spectral projection and the trace can be written with A_N^{1/2}. Its total mass is Σχ_N²A_N(x,x)=μ_N; its Laplace transform is h_N. The ground-mode argument puts a positive multiple of δ_N inside [0,π²/12]. For general L, α_N([0,L])≤exp(tL)h_N(t) with t=min(1,1/L), treating L=0 separately, gives the polynomial local mass bound Cχ(1+L)^{3/2} after division by δ_N.

These local bounds give vague subsequential compactness on [0,∞). A continuous compactly supported function equal to one on the fixed low-energy interval has uniformly positive integral, so the limit cannot be zero. The note correctly avoids calling these probability measures: their total mass can grow when the normalization δ_N shrinks. They are spectra of the auxiliary spatial heat operator, not the native physical transfer spectrum used in AJ or HQ.

## 6. Logarithmic transport and equivalent tail conditions

At fixed lattice endpoints, N∂_N w_N=(|x|²/N²)w_N. Termwise differentiation is justified locally in N by a summable Gaussian times a polynomial. Normalizing the two positive laws yields their centered radial scores. This directly proves

\[
\partial_{\log N}\log B_N=E_{\Pi^{(4)}}S_4-2E_{\Pi^{(2)}}S_2,
\quad
\partial_{\log N}E S_s=\operatorname{Var}S_s-2E S_s.
\]

The second derivative of log B is therefore exactly Var(S₄)−2Var(S₂)−2j_rad. The exponential moments bound both logarithmic derivatives uniformly, with no differentiation of a critical pressure or rounded heat box. Differentiation of a rescaled smooth test also contributes the explicit transport term −Σ(X_i/N)·∇_iφ; omitting it would give the wrong Wasserstein statement. With φ(0)=0 and Lipschitz norm one, both the centered-score and transport terms are uniformly bounded. Approximation and Kantorovich duality give the stated W₁ modulus; total variation between different lattice meshes is not claimed.

The Lee–Yang ratio r_N=24H_N/(z⁴B_N) obeys the exact A5 bounds for fixed nonzero **real** z. Since B_N≤2, its logarithm lies in a fixed bounded interval. Subtracting the radial identity from A12 gives GHSC31 with a minus sign in front of the lattice residual integral. Its N^{−2} error is integrable in dN/N. Replacing logδ by logh−log(h/δ) gives GHSC32; the new two-sided comparison makes the extra endpoint term uniformly bounded at fixed t. No derivative or continuity of h_N through changes of ⌈3N⌉ is needed.

All four stated tail conditions are equivalent with their quantifiers. In particular, an already positive infimum δ_N≥d permits one fixed t₀=min(1,c_*d/(2Cχ)); it is chosen once for the entire tail. Conversely a positive smaller bracket at that fixed time gives a positive δ lower bound by the upper heat comparison. This is necessity for the **existence** of one fixed-time certificate, not positivity of that bracket at every specified time. None of the equivalent conditions is established for the critical model.

Finally, the independent-spin check is exact in its stated different model: V_N=Σw_N², K_N=2Σw_N⁴, so Gaussian summation yields B_N=(√2π^{3/2})^{-1}N^{−3}(1+O(exp(−cN²))) and radial drift −3+O(N²exp(−cN²)). It rigorously prevents these general comparison inputs from being mistaken for a critical lower-budget theorem. No finite simulation substitutes for that argument.

## 7. Approval boundary

Approved are the global endpoint envelope, normalized defect geometry and core mass, reverse heat comparison at the original window, normalized spatial spectral compactness, exact scale transport and bounded-endpoint connection to the prior signed budget. The source is unchanged throughout, all scale assertions are for real N≥1, and finite-volume/source limits have the declared order.

The missing input remains an absolute positive critical defect or a lower bound on its accumulated signed radial drift. These results do not identify a fixed-power spin law, prove SG4b, or establish SCT/Möbius covariance. The source attribution and these limitations remain part of the approval.
