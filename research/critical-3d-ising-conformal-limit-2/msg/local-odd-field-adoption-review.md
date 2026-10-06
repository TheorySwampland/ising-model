# Adoption review of the fixed local odd-field theorem

Date: 2026-10-06. **Verdict: pass at the stated scope, with corrected provenance.** The peer unit gives an independently checked factorial-current proof of an actual-model amplitude and fixed local odd-field projection theorem already established in the older plain unit. The core theorem is not a new repository result.

## Provenance and review scope

The audited commit is 53153e2ff94a5f4ea3934a2b2b0688ca8a462ae4, inspected after its inclusion at c2ac6b8be3c21d6d324c92cc9851171dafe1b192. Both the complete 533-line [proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md) and 262-line [peer review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-local-odd-field-projection.md) were read independently. Their Git blobs at the audited commit and inspected checkout agree:

| Artifact | Git blob |
|---|---|
| Main proof | 0e91acef50f3d9a674d963145db12340417c1adf |
| Peer review | f8232acadd99049a61f2992dd63fe67509b766ba |

The cited repository dependencies were checked at their used scope: [compactness](../../critical-3d-ising-conformal-limit/work/compactness-route.md), equations (1)–(6); the full additive-gradient derivation in [two-point regularity](../../critical-3d-ising-conformal-limit/work/two-point-regularity.md); and the complete [axial logarithmic-growth proof](axial-logarithmic-growth.md). All three files agree with their cited baseline f0b3f4bdf6165b10c6b543626709258e0f2dc13d. Primary-source theorem scopes were checked directly. Additional independent audits covered the complete field proof and the current-mixing extraction. The other unit remained read-only.

The complete older [local odd projection](../../critical-3d-ising-conformal-limit/work/local-odd-projection.md), [quantitative current mixing](../../critical-3d-ising-conformal-limit/work/quantitative-current-mixing.md), and [composite response](../../critical-3d-ising-conformal-limit/work/composite-response.md) were subsequently read for the provenance comparison. These files were written on 2026-09-29 and precede the audited peer commit. The comparison is:

| Conclusion | Existing proof and scope | Peer proof's contribution |
|---|---|---|
| Direction-independent odd amplitude, translation invariance, and two-group factorization | The older local odd note proves all three with bounded parity insertions under the current IIC and mixing theorem. | An alternative factorial-current derivation with explicit exponential integrability and sharper even-correlation bounds. |
| Bulk residual vanishing in every finite \(L^p\), all meshes, and joint mixed moments | Equations (13)–(14) of the older local odd note already prove these conclusions under the same spin variance normalization. | A separate proof using the susceptibility divergence directly, plus explicit strong-\(\mathcal S'\) and own-variance statements. These last statements follow from the same covariance and moment control; they do not change the core projection theorem. |
| Plane and growing-support approximation | The older local odd note proves the fixed plane conclusion under \(G(x)\le C(1+|x|)^{-p}\), \(0<p<2\). The quantitative current note proves a restricted growing-support bound under the two-sided power hypothesis, \(1<p\le3/2\). | The peer fixed-observable theorem does not supersede these broader conditional statements. |
| Finite local bond perturbation | Equations (9)–(12) of the older composite response note already give exact far-field amplitude formulas, normalized coefficients, derivatives, and the deletion caveat. | A current-IIC representation and an explicit positive finite amplitude for every fixed strictly positive set of modified couplings. |

The source-edge Poisson law with its exact error and the logarithmic translation-window formulation are additional checked statements in this peer proof. This review makes no repository-wide first-occurrence claim for these ancillary consequences.

## Native amplitude

For the actual critical free nearest-neighbor state, the proof establishes the linear functional
\[
 L(F)=\lim_{|x|\to\infty}\frac{\langle F\sigma_x\rangle}{G(x)}
\]
for every fixed local odd \(F\). For an odd monomial \(\sigma_A\), the coefficient is finite and strictly positive, with
\[
 g(A\triangle\{0\})\le L(\sigma_A)
 \le g(A\triangle\{0\})^{-1}.
\]
It is independent of the direction of escape and invariant under fixed lattice translations of \(F\). In particular \(L(\sigma_v)=1\). The additional conclusion
\[
 \frac{\langle F\,\tau_xH\rangle}{G(x)}
 \longrightarrow L(F)L(H)
\]
holds for every pair of fixed local odd observables.

The source input is correctly specified: Panis's Theorem 3.1 applies to the free current at criticality in \(d\ge3\), with \(s=t=1\) and unrestricted distant-endpoint sequences. Its Theorem 2.4, equation (2.8), additionally controls arbitrary exterior events. This permits the second fixed window to move to the remote endpoint. Local IIC convergence alone would not prove the two-window factorization. Neither the higher-dimensional nonlocal assertion in Proposition 3.2 nor a growing inner window is used. [Panis, v1](https://arxiv.org/html/2406.15243v1#S2.SS1)

The finite-current algebra is exact:
\[
 \mathbf E^{0x}\prod_e(n_e)_{k_e}
 =\beta_c^{|k|}
   \frac{g(\{0,x\}\triangle B(k))}{G(x)}.
\]
Subtracting the integer edge vector changes the source parity by \(B(k)\), with no additional combinatorial factor. GKS gives both directions of the correlation-ratio comparison. Positivity of finitely many even correlations then controls every fixed factorial moment.

The finite-volume clarification identified by the peer reviewer has been incorporated correctly. Before taking the free exhaustion, use positive path lower bounds in boxes containing those fixed paths. The sharper infinite-state minimum need not be a lower bound for finite-box correlations. This distinction removes a potential circular uniform-integrability argument.

The exponential bound at every positive exponent justifies the polynomial and exponential passages through the local current limit. For two separated windows, parity splits into an even boundary in each window, and GKS bounds the joint correlation below by the product of their fixed positive correlations. The resulting joint exponential bound is uniform in their separation. Thus both polynomial truncations, including their product tail, can be removed.

The translation argument is also valid: the full endpoint limits form a positive character \(r_{v+w}=r_vr_w\); inversion gives \(r_{-v}=r_v\), while the character identity gives \(r_{-v}r_v=1\). Hence each \(r_v=1\). No disputed relative-gradient formula is needed.

## Residual field

Let \(b_N\) be the reciprocal square root of the variance of the spin sum against the fixed nonnegative plateau test \(\psi\). For
\[
 R_x=\tau_xF-L(F)\sigma_x,\qquad
 \mathcal R_N(f)=b_N\sum_xR_xf(x/N),
\]
the adopted conclusion is \(\mathcal R_N(f)\to0\) in every finite \(L^p\), for every real Schwartz test, along all positive real \(N\to\infty\), together with mixed residual-moment convergence and convergence in law to zero in strong \(\mathcal S'\). The two-group factorization gives \(\langle R_0R_z\rangle=o(G(z))\) uniformly in direction, which starts the proof.

For fixed displacement cutoff \(K\), the short-distance contribution to the residual variance is at most \(C_{K,f}b_N^2N^3\). The plateau gives
\[
 V_\psi(N)\ge cN^3\chi_{\lfloor N/4\rfloor},
\]
so critical susceptibility divergence sends this term to zero. This counting argument works for real \(N\), not only an integer subsequence.

Outside the cutoff, the residual covariance is bounded by \(\varepsilon_KG\), where \(\varepsilon_K\to0\). The inspected block comparison bounds
\[
 b_N^2\sum_{x,y}|f(x/N)||f(y/N)|G(x-y)
 \le C_s p_s(f)^2.
\]
It uses lattice translations and absolutely convergent sums, so it does not require the nonsmooth function \(|f|\) to belong to \(\mathcal S\). Taking \(N\to\infty\) before \(K\to\infty\) proves \(L^2\) convergence.

The all-moment improvement is separately proved. Successive GKS toggles compare any even product of translated odd monomials with the product of their anchor spins. The constants are the inverse even correlations \(g(A_i\triangle\{0\})^{-1}\). Every intermediate parity set is even; repeated sites and overlapping local supports remain valid. Expanding a fixed local odd function with absolute coefficients and applying ordinary labelled Ising pairing domination only to the anchors yields
\[
 \mathbb E\left|\sum_xw_x\tau_xH\right|^{2m}
 \le D_H^{2m}(2m-1)!!
      \left(\sum_{x,y}|w_x||w_y|G(x-y)\right)^m.
\]
This avoids assuming a Gaussian comparison for arbitrary composite observables. Uniform higher moments and interpolation prove every finite \(L^p\) limit; Hölder proves the mixed residual-moment conclusion.

The covariance seminorm supplies equicontinuous characteristic functionals, and their pointwise limit is one. The invoked strong-dual conclusion agrees with the precise statement of the Schwartz-space Lévy theorem. [Biermé–Durieu–Wang, Theorem 5.1](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf) Thus \(\mathcal R_N\) converges in law to zero in strong \(\mathcal S'\), with no assumed spin-field limit.

For \(L(F)\ne0\), the own-variance normalizer is \(b_N/|L(F)|(1+o(1))\), and the normalized representative agrees asymptotically with \(\operatorname{sgn}(L(F))X_N\). The sign is necessary and correct. For \(L(F)=0\), only disappearance at the spin normalization is proved.

## Additional conclusion

The other positive statements in the proof also pass:

* The source-incident edge has generating function \(\cosh(\beta_c(z-1))+r_x(v)\sinh(\beta_c(z-1))\). Its limiting law is \(\operatorname{Poisson}(\beta_c)\), and its total-variation error is exactly \(\sinh\beta_c\cosh\beta_c\,|r_x(v)-1|\). This concerns one edge; independence of incident edges is not asserted.
* The finite positive bond-perturbation ratio retains the sourceless partition denominator. Fixed exponential current bounds pass its numerator to the IIC expectation, and strictly positive modified couplings make both expectations finite and positive. Zero couplings require separate treatment.
* The additive gradient and the inspected bound \(N^2q(N)/\log N\to\infty\) imply the stated uniform translation window of every fixed multiple of \(\log|x|\). This does not compare scales separated by a fixed multiplicative factor.

The gradient dependency uses the positive spectral measure for the appropriate sum of axial and transverse correlations and the explicit diagonal MMS brackets. It does not assign positivity to a general off-axis matrix element. Its input scopes match [Aizenman–Duminil-Copin, Propositions 5.1 and 5.3 and Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5). The logarithmic-growth dependency uses the all-scale critical applicability of [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1), including \(L(\beta_c)=\infty\), and its scalar spectral-cutoff proof passes.

The Section 8 estimate also has the correct scope. Admissibility bounds the distant-endpoint ratio in the backbone entrance sum; infrared decay and boundary counting give \(Cr^2/m\). Sourceless loops give \(A(n,r)\), and conditioned outer crossing gives \(A(M,N)/G(u_i-x_i)\le A(M,N)/q(6M)\). The use of current-to-FK domination is correct. Endpoint weights and the additional scale-concentration cost remain explicit. [Panis, Section 5](https://arxiv.org/html/2406.15243v1#S5) Failure of this upper estimate at proportional radii proves no failure of actual mixing. A susceptibility denominator would need a lower comparison after backbone deletions, which is absent.

## Use in this unit

The reverified theorem removes the choice of a fixed microscopic odd representative as an ambiguity in the variance-normalized spin family. It supplies a native coefficient and coupled \(L^p\) equivalence, without a Gaussian premise, an exponent assumption, or existence of a limiting law. This was already an available theorem of the older plain unit. The peer proof supplies an alternative current construction, explicit convergence bookkeeping, and the ancillary estimates checked above.

It does not identify the even bare-energy field, a Wick square, or any continuum composite product. Multiplication by a microscopic spin cannot be passed to multiplication by a continuum random distribution on the strength of this theorem. In particular, the fixed-support odd-field result does not make the thermal-grid likelihood measurable in a limiting spin field.

The support and coefficients of \(F\) remain fixed before the large-scale limit in the peer theorem. Its current moment constants, amplitude convergence, and residual argument have no claimed uniformity for mesoscopic or macroscopic \(F_N\). This limitation must not be attributed to all existing repository results: the older quantitative current proof does control growing bulk or plane observables when their parity-insertion norm satisfies \(K_a=o((\log(1/a))^{1/4})\) and their support radius satisfies \(n_a^{A_p}\le a^{-\zeta}/2\), where \(A_p=1728p^2/(p-1)^7\), \(0<\zeta<1\), under its two-sided power hypothesis.

Neither the fixed-observable theorem nor that restricted growing-support result supplies unrestricted boundary regression, the growing-block approximation needed for the energy route, or a non-Gaussianity criterion. Pure-power normalization, uniqueness, and special-conformal covariance remain unresolved. Adoption here records an alternative proof and its checked ancillary consequences, while crediting the older core theorem and retaining the precise scope of its conditional extension.
