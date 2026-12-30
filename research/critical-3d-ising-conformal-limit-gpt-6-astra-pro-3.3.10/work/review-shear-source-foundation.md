# Independent review of the actual shear source and its spectral foundation

Date: 2026-10-09. Unit Ising 3.3.10. Reviewer: /root.
File read in full: [shear-spectral-estimate.md](shear-spectral-estimate.md), S1–S28.
This review complements the separate alias-focused review requested from /root/exchange_stress.

**Disposition: S3–S7 are supported in the exact scope stated.** In particular, the two-direction contact function is allowed to depend on the remaining frequency. No third-normal OS estimate or finite raw stress norm follows.

## 1. Ordinary covariance before any OS subtraction

The anchor formula for a coordinate reflection is \(r_cQ(n,z)=-Q(c-n-1,z)\). Reflecting both factors and using translation invariance makes every finite tangential covariance matrix C_n symmetric. For n≥1, reflection in the plane \((n+1)/2\) sends X_n to −X_0, so −C_n is positive semidefinite for the whole tangential matrix.

At n=1, the site plane is shared by half the spins in each plaquette. Closed-half-space RP is valid, by first conditioning on the plane spins in a finite symmetric free domain. It does not require removing the shared sites. Free-domain exhaustion identifies the given free state via finite spin moments.

The Fejér test on \(L^{-1/2}\sum_{j=1}^LX_j\) yields
\(2\sum_{n\ge1}(-C_n)\preceq C_0\).
For every fixed finite tangential set this gives norm convergence of the matrix series, the multiplier upper bound 2C_0, and hence a profile-uniform inequality with different coefficients on each layer. Its application a second time is to the original ordinary covariance, not to a product of two OS forms. The last one-dimensional kernel is absolutely summable by four applications of the actual quadratic covariance upper bound and \(G(ne_3+O(1))=O((1+|n|)^{-1})\). Thus \(C_V=4M_{\rm line}\) is valid for all real or complex finite profiles.

## 2. Imported lattice input checked at its original scope

The reviewer fetched and read the whole §2, E5–E9, of unit 3.3.5
[normal-extension.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-extension.md),
blob 19ab874c32fdaf2f3d44f39c42838538a217b219.
Only that unconditional lattice section is adopted; its later conditional field-analyticity conclusions are not premises here.

For \(v=e_1-e_2\), the planes \(v\cdot x=h\) at integer h preserve the lattice and the NN graph. The absence of edges between the strict half-sides gives finite-domain RP. Reflection Cauchy–Schwarz and repeated doubling give a contraction on the full half-space quotient. The additional site plane h=1 gives positivity of translation by v, because that translation increases the layer number by two. This is an actual positive self-adjoint contraction with commuting tangential unitaries. An unproved diagonal bond reflection is not invoked.

The reviewer also opened the primary paper
[Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)
and checked (5.4), Theorem 5.6 and (5.24). The latter explicitly applies in every d>2 and at β≤β_c. With ℓ=1 it gives χ_R≤CR²; (5.4), applied to a box of radius at most \(|y|_\infty/3\), gives \(|\Lambda_R|G(y)\le\chi_R\). This proves the three-dimensional \(1/|y|\) bound needed here. The paper's four-dimensional Gaussianity theorem is not being imported into d=3.

The remaining Lebowitz/GKS upper and lower covariance bounds are the same original-model input already audited in the preceding source record. They are used only on the final line kernel, not as a signed-volume Wick domination.

## 3. Scalar tail lemma and boundary representatives

The seed Q(2e_1) reflects to −Q(−3e_1), giving the negative tail at n≥5. The diagonal seed Q(2v) reflects to Q(−2v), giving the positive tail at n≥4. These shifts account for the actual plaquette support. In each case the joint positive spectral measure has tangential marginal equal to the bounded Fourier coefficient at the tail start. Disintegration therefore yields a common full-measure set of tangential fibers with uniformly bounded positive measures.

For the scalar tail lemma, restrict λ≥1/2 and multiply the tail measure by λ⁻ᴺ. Its Poisson mixture has exactly the required high Fourier coefficients on this range. The remaining λ<1/2 coefficients decay geometrically; their s-derivatives are controlled by \(|T_n'|\le n²\), while finitely many low coefficients are bounded. A mass at λ=1 would be an atom at t=0, incompatible with the original bounded density and smooth remainder. The remaining positive Poisson mixture is monotone in s and has a bounded limit at zero. This proves S19 with its sign, including the uniform derivative bound away from s=0.

After fixing a common good k_3, adding \(\gamma(s_1+s_2)\) makes the two-variable representative increasing separately. Its limit at the origin is the joint infimum, as can be seen by squeezing with diagonal points (t,t). At a face with one nonzero coordinate, the derivative in that coordinate is uniform in the other variable; this gives continuity of the face limit and joint continuity. This supplies the boundary representatives required before the alias argument, rather than assigning arbitrary values on exceptional fibers.

## 4. Alias and actual reflection form

On the index-two lattice generated by \(e_1-e_2,e_1+e_2,e_3\), the density is the average of precisely two original densities, whose frequency lifts differ by (π,π,0). The factor 1/2 and the high alias are necessary. The diagonal reflection exchanging coordinates 1 and 2 makes H even in its first frequency, as required by the scalar lemma. Its positive tail gives the upper bound along θ.

The high alias near (π,π) has both s-coordinates bounded below, so its change is O(1−cos t). Combining the diagonal upper bound with the two negative-axis lower bounds gives the diagonal estimate at (t,t). Separate monotonicity then squeezes every small (k_1,k_2) between the origin and this diagonal. Boundedness handles the rest. This yields S4 with an arbitrary measurable \(\kappa(k_3)\), and weighted Cauchy–Schwarz gives S5.

For a normal e_1 or e_2, the profile reflection is real unitary, preserves D_12, and the original and reflected anchor supports are disjoint in that coordinate whenever all spin endpoints lie strictly on one side. The counterterm operator convolves only in coordinate 3 and hence has exactly zero pairing between those profiles. The residual bilinear estimate then bounds the true nonnegative RP form. Subsequent Cauchy–Schwarz is in that same OS space and preserves the actual norm of every external state.

For normal e_3, the counterterm can connect the supports. It cannot be deleted by ordinary covariance positivity, by cubic symmetry of a different polarization, or by applying a second OS form. The manuscript correctly retains this gap.

## 5. Research implication

The result is directly relevant to the off-diagonal component of the actual energy-linearized loop source, \(Q^0_{12}=-\beta_c Q_{12}/2\). It provides a uniform signed coefficient norm for this genuine bilinear candidate and an O(R) reflected squared norm for a smooth raw body source separated in either of its two shear directions. It is still short of an O(1) raw stress budget, a nonzero Ward normalization, a trace identity or vanishing of the nonlinear RN remainder.

No repetition of the already successful finite enumeration was required. That enumeration is appropriately limited to the local reflection characters and the lag-one matrix sign, not the infinite-volume spectral conclusion.
