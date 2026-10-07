# Independent review of the weighted dilution local budget

Publication note: this complete frozen review is retained with its original chronology. Its mathematical verdict is unchanged. The later direct CA1 source check in RDC6 of [the dimension review](review-dilution-window-dimension-budget.md) supersedes any suggestion below that nonuniform dilution itself is newly introduced: WD3 is a specialization of the defect unit’s existing CA1. The adopted [WD proof](weighted-dilution-local-budget.md) corrects that credit and the source-unit label. Frozen review: 11,739 bytes / 96 lines, SHA-256 0f768f248c0aa8b3dac62e0ef6cea15042c0026bff1351a0972ffeab0d69f215, Git blob 09c8ce4d93a4fc8a90e7c2e60e3884bc7a54d3cc. No review mathematics is edited.

2026-10-07, Ising 3.3.3. Non-author review by `audit_old_unit`; scratch only. The complete 227-line author manuscript `audit-mixing/entropy-probe/weighted-dilution-local-budget.md` was read and every WD1–WD11 formula independently reconstructed. It remains frozen at 10,513 bytes, SHA-256 `506c7f46099cc6b20e0426a1472b385dc735b7638ffd875cc845601425675f88`, Git blob `c34a0443a643569176a2f25ee40d757c8db63fb9`.

**Verdict:** no mathematical repair is needed in WD1–WD11 or their stated finite-source thermodynamic consequence. There is one source-name correction required at adoption: the opening calls the direct source “unit 3.3.4's” file, whereas the fixed source path is the separate **defect unit** `research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-response.md`. Its cited hash is correct. This review does not edit the frozen author file.

## RWD1. Actual sources read and retained limits

The exact peer source was read completely: `root-peer-545/2-smooth-bulk-response.md`, 18,743 bytes / 311 lines, SHA-256 `da474c22abd23964c105b8b4dabc876a40de8a7b6fd15e759f5497f76a53090c`, blob `4572aada6509f7402ae488ee53060e42696040f6`. The local `root-peer-545/manifest.json` binds it to commit **545da60a15bcc9aa5bd01447194c144b2afbd353** and the defect-unit path above. The relevant direct proof is its equations (10)–(14), not its acceptance paragraph.

I directly reopened Liu–Panis–Slade, *The torus plateau for the high-dimensional Ising model*, [arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2), and read Appendix B.7–B.39, including the interpolation, diagonal sign and the exact constants in B.34–B.35. Retrieval references for reproducibility are `turn170view0`, `turn171view0`–`turn171view2`, and `turn172view0`–`turn172view1`. The latter two, together with the first find result, display the entire needed range. The primary pointwise inequalities B.34 and B.35 are accepted as stated primary inputs; this review does not independently reprove the earlier papers' propositions they cite. Their translation-invariant torus summation is not imported.

The extension from uniform edge selection to deterministic nonuniform selection needs no change to the current measure or pointwise spin inequalities. Everything is first finite, with positive couplings and positive two-source normalizers; the final spin-only formulas extend to zero couplings by continuity. Four pairwise-disjoint nonnegative source supports retain four distinct magnetic source marks in the deletion proof. Microscopic edge endpoints may coincide with these marks, as in the source formula.

## RWD2. Independent reconstruction of the finite inequality

For fixed distinct magnetic marks x₁,x₂,x₃,x₄, use the original two-current law with sources {x₁,x₂} and ∅, and denote the component of x₁ by C. For a deterministic edge subset A⊂E₀, weaken exactly those edges in A with at least one endpoint in C. Let h_A(θ) be the x₃,x₄ two-point function when their couplings are θ times the original value, leaving all other couplings unchanged. The credited deletion comparison is
\[
\frac{-U_4(x_1,x_2,x_3,x_4)}2
\ge G(x_1,x_2)E^{x_1x_2,\varnothing}[h_A(1)-h_A(0)].
\]
For this finite differentiable function,
\[
h_A(1)-h_A(0)=h_A'(1)-\int_0^1\theta h_A''(\theta)\,d\theta.
\]
The original current law and its component are held fixed in these derivatives. It is the auxiliary spin couplings, not the current normalizers or source coefficients, that vary.

The derivative at one is a sum over selected incident edges of K_e Cov(σ_x₃σ_x₄,E_e). The one-visit switching identity gives
\[
G(x_1,x_2)P(z\in C)=G(x_1,z)G(z,x_2).
\]
The union of the two endpoint visits has probability at least half their sum. Contracting against the four source arrays therefore gives the first coefficient exactly
\[
a_e=\frac{K_e}{2}
[F_1(u_1)F_2(u_1)+F_1(u_2)F_2(u_2)]R_{34}(e).
\]
This explains both the endpoint 1/2 and the final overall factor 2 in WD3.

For the repeated edge in h_A'', binary E_e²=1 gives, in every weakened ferromagnetic law,
\[
\kappa(M_3M_4,E_e,E_e)
=-2\langle E_e\rangle\operatorname{Cov}(M_3M_4,E_e)\le0.
\]
GKS supplies both signs. Dropping this nonpositive summand is valid for an **upper** bound on the subtracted remainder. It is essential: it removes a potential term with only one Bernoulli factor.

For distinct e,f the primary triple-energy covariance bound has a factor 2; the integral ∫₀¹θdθ=1/2 cancels it. Original propagators majorize weakened ones by GKS. The original two-edge component-visit bound has no extra factor 2. Contracting its source legs gives exactly P₁₂(e,f); contracting the derivative bound gives Q₃₄(e,f), with the complementary endpoint indices shown in WD1. The independent sums in P and Q multiply, rather than sharing endpoint indices. Thus the ordered distinct-edge remainder is bounded by
\(\sum_{e\ne f}\mathbf1_{e\in A}\mathbf1_{f\in A}K_eK_fP_{12}(e,f)Q_{34}(e,f)\).

Now independently choose each edge of E₀ with its own deterministic probability p_e. The first indicator averages to p_e and each distinct-edge product to p_ep_f. No identical-distribution condition enters. Multiplying the deletion inequality by two yields exactly
\[
D\ge2\sum_ep_ea_e-2\sum_{e,f}p_ep_fb_{ef}.
\]
The p_e may depend on original finite expectations because these are deterministic coefficients fixed before sampling. They cannot depend on a sampled component or the diluted graph. The use of the original propagator in every coefficient prevents hidden changes of current normalization.

## RWD3. Symmetrization, row optimization and boundary cases

The matrix s=(b+bᵀ)/2 is symmetric and entrywise nonnegative, with zero diagonal. It need not be PSD. Writing r_e=Σ_fs_ef gives the exact Laplacian identity
\[
\sum_er_ep_e^2-p^{\mathsf T}sp
=\frac12\sum_{e,f}s_{ef}(p_e-p_f)^2\ge0.
\]
This identity holds for every real vector and in particular every admissible probability vector. Since pᵀbp=pᵀsp, a valid separable lower bound is Σ_e(2a_ep_e−2r_ep_e²).

For r>0 its maximum on [0,1] is at p=min{1,a/(2r)}. The values are a²/(2r) when a≤2r and 2a−2r when a≥2r. For r=0 the maximum is 2a, with the zero case interpreted as zero. This proves WD4 and WD6 exactly. The source's chosen probability at a=r=0 does not affect the value.

At the joining line a=2r both formulas equal 2r. Near (0,0), 0≤Ψ(a,r)≤2a; near (a,0) with a>0 the affine branch applies. This proves continuity on the whole nonnegative quadrant. Direct differentiation on the two branches proves monotonic increase in a and decrease in r, including the boundary by continuity. Consequently deterministic lower a estimates and upper r estimates give valid weaker certificates. No matrix inverse, PSD assumption, or division by an uncontrolled vanishing row has been introduced.

WD7 follows because the interior branch equals min{a,a²/(2r)}, while the clipped branch satisfies 2a−2r≥a. For a common constant p, summing the individual maxima dominates Σ_e(2a_ep−2r_ep²). The identity Σ_er_e=Σ_{e≠f}b_ef proves WD8 and domination of the entire optimized uniform-p bound. It is a larger admissible optimization certificate; no strict improvement for a particular critical window follows merely from this domination.

## RWD4. Original Binder coefficient and thermodynamic order

Write w=w₀+w₁+w₂+w₃+w₄, where w₀≥0. Expand the nonnegative four-point defect tensor against these five positive arrays. The terms containing each of w₁,w₂,w₃,w₄ once have 4!=24 permutations, each equal to D. Every other term is nonnegative, including repeated site labels. Hence −κ₄(M_w)≥24D. Dividing by 2V_w² and then using WD6 gives exactly the factor 12 in WD9.

If all four source arrays are multiplied by t, then a_e and r_e both multiply by t⁴. Since Ψ(λa,λr)=λΨ(a,r), the numerator has the correct fourth degree. There is no extra variance or current-normalization factor in this calculation. A nonzero V_w is explicitly required.

At each fixed mesh or bulk scale the sources and E₀ are finite. Take genuine free boxes to infinity first. Every D, F_i, R₃₄ and b coefficient is a finite-spin moment combination or finite sum thereof, so it converges in the prescribed free state. Continuity of Ψ passes the finite sum even when r_e tends to zero. V_w>0 permits the subsequent division. Only after this passage may the edge window or source scale vary. No derivative of infinite susceptibility or growing-volume exchange is used. The result is valid for every fixed finite choice; it does not assert that a chosen sequence has a positive normalized lower limit.

## RWD5. Native avoidance identity and its collision conventions

For four distinct x,y,u,v, put the unnormalized double-current partition sum over total source parity {x,y,u,v} in the representation with currents sourced {x,y,u,v} and ∅. Switching identifies the product Z_{xy}Z_{uv} with the subsum on u↔v. Subtraction from Z_{xyuv}Z_∅ leaves u↮v. Parity of total sources in every component forces precisely the two disjoint partitions (xu|yv) or (xv|yu). Switching within those components preserves the union and leaves all external vacuum components intact. Division by Z_∅² gives
\[
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
=G_{xu}G_{yv}\,\mu^{xu,yv}(x\not\leftrightarrow y)
+G_{xv}G_{yu}\,\mu^{xv,yu}(x\not\leftrightarrow y).
\]
Each partition contributes with coefficient **one**. No extra independent vacuum current has been appended to either normalized law. This verifies WD10 directly.

Repeated-label conventions also check. If x=y, the event is impossible by reflexivity. If u=v, each sourced current connects its corresponding marked endpoint to that common site, so the displayed disconnection is impossible. If x=u with y,v distinct, the second term vanishes and the first becomes the complement of a one-visit event in μ^{∅,yv}, equal to G_yv−G_xyG_xv after its normalizing factor. If x=u and y=v, it becomes the double-vacuum complement 1−G_xy². Symmetry and these cases cover the remaining coincidences; no zero-denominator source law is needed in the strictly positive connected initial graph.

Contracting with w₃,w₄ gives WD11. For positive F₃(u)F₄(v), the displayed endpoint weights separately sum to one, so A₃₄(u,v) is an actual [0,1]-valued mixed-law avoidance probability. If the normalizer vanishes, the unnormalized positive sum vanishes and is the correct interpretation. This is a two-separately-sourced-current event with nearby terminal vertices, not an augmented source-plus-vacuum contact event. Replacing A by one gives an upper energy-response bound, not the needed positive lower response.

## RWD6. What is proved and what is not

WD adds a valid finite nonuniform dilution certificate, its explicit local row optimization, the correct original Binder normalization, and an exact interpretation of the unknown response. The classical deletion and propagator ingredients retain the peer and primary attribution above. Its sufficient condition for positive macroscopic defect is an explicit positive lower limit of the WD9 right side; that lower limit remains unproved. Known contact lower moments or posterior deletion estimates do not supply the fused-terminal avoidance lower bound by an identity in this proof. No assertion about actual vanishing of that probability is made.

All mathematical claims in the frozen WD manuscript pass this review. The only adoption correction is the source-unit label described at the opening. The author file and the peer source remained unchanged throughout the review.
