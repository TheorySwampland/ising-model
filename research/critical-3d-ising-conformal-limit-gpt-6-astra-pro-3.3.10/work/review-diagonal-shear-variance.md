# Independent review of diagonal traceless variance and strain consistency

Date: 2026-10-09. Reviewer: /root/weyl_contact, independently of both the geometric proposal by /root and its implementation by /root/reflection_stress.
Read in full: [diagonal-shear-variance.md](diagonal-shear-variance.md), D1–D12. Also reconstructed the ordinary covariance slicing proof in [shear-spectral-estimate.md](shear-spectral-estimate.md), §§2–3, and checked the exact tensor definitions in [loop-action-response.md](loop-action-response.md), L17–L20.

**Disposition: D2 and D11–D12 are valid in the actual critical free Ising state, without a spin-normalization premise.** The proof uses no new OS Dirichlet estimate. Pairing D12 with a family of external variables still costs their actual L² norms, so its use in the field-product version of L25 retains the moment premise M.

No finite enumeration was needed: the risks here concern integer reflection geometry, matrix quantifiers, and arbitrary signed arrays. The following is an independent reconstruction of those points.

## 1. The two-coset geometry and the nearest lag

Set v=e_1−e_2 and w=e_1+e_2. A point in Zv+Zw+Ze_3 has first two coordinates with even sum. Its complement has odd sum and equals e_1 plus this lattice. The representation x=r+nv+mw+ℓe_3 is unique in each of the two cosets.

For the affine v-reflection θ_{v,c}(x)=x+(c−v·x)v, the linear part swaps e_1 and e_2 and fixes w,e_3. Consequently it sends the unordered endpoint pair x±e_1 to θx±e_2, and conversely. The observable Z_{12}=R_1−R_2 is therefore odd with no anchor shift. The w-reflection has linear part e_1↦−e_2, e_2↦−e_1 and fixes v,e_3. The unordered endpoint pairs again exchange, so Z is odd there too.

All these affine reflections with integer c preserve the integer lattice and its NN graph. A NN step changes v·x or w·x by at most one, so no edge joins the strict positive side directly to the strict negative side without meeting the site plane. In a finite reflection-invariant free domain, conditioning on its plane spins makes the two strict sides independent and reflected copies. This proves complete closed-half-space RP even for functions using plane spins. Cofinal such domains give the prescribed free state: every finite spin moment has the same cofinal free-domain limit, using ferromagnetic monotonicity; arbitrary finite functions are finite spin polynomials. No conditioning assertion for an infinite plane is required.

Within one coset, the v-coordinate of the n-th anchor layer is v·r+2n. To reflect the whole n-th layer to layer zero, choose c=v·r+n. A point r+nv+mw+ℓe_3 is then sent exactly to r+mw+ℓe_3. Every endpoint in layer n has projected coordinate at least v·r+2n−1. This is at least c for every n≥1, including equality at n=1. Thus the nearest lag is included without discarding its contact spins.

The base plane c=v·r sends layer n to layer −n without changing its tangential index. Reflection of both factors gives C_n=C_{−n}; translation gives C_{−n}=C_n^T. For every real tangential vector b, midpoint RP yields
−b^TC_nb≥0. Hence the whole finite tangential matrix C_n is symmetric negative semidefinite for n≥1. The w proof is identical with n and m exchanged. Each reflection preserves the coset of the anchors; the reflected spin endpoints need not themselves lie in that anchor coset.

## 2. Why ordinary slicing may be used twice

For a stationary finite vector process with A_n=−C_n positive semidefinite, the variance of L^{-1/2}Σ_{j=1}^LX_j gives

$$
2\sum_{n=1}^{L-1}(1-n/L)A_n\preceq C_0.
$$

Holding any finite partial sum fixed and increasing L gives
Σ_{n≥1}A_n≼C_0/2. In finite matrix dimension the trace controls the sum of matrix norms, so its Fourier series converges absolutely. The covariance multiplier is nonnegative by ordinary Toeplitz positivity, and
C_0−2ΣA_n cos(nt)≼2C_0. Matrix Parseval therefore gives

$$
\operatorname{Var}\sum_n b_n^TX_n
\le2\sum_n b_n^TC_0b_n
$$

for different finite tangential vectors b_n on different layers. The constant is independent of the number of tangential sites. A common finite index set is obtained by union and zero extension.

Applying this once in v leaves a sum of ordinary variances of sources restricted to individual v-layers. The same inequality in direction w is available for every finite source profile, including each such restriction. It therefore leaves the e_3 lines and a total factor four. The proof never applies a second RP form to an already reflected source, and does not require the first restriction to be invariant under the second reflection. This verifies exactly the quantifiers needed in D5.

## 3. The line bound and combination of cosets

The expectations of R_1 and R_2 agree by cubic symmetry. Thus expanding E[Z(0)Z(ne_3)] leaves a signed sum of four centered bilinear covariances. The actual Lebowitz upper bound bounds their absolute sum by finitely many products G(ne_3+u)G(ne_3+u′), with fixed offsets. The critical real-space bound G(y)≤C/(1+|y|) makes this O((1+|n|)^{-2}); bounded spins handle the finitely many short separations. Hence M_Z is finite.

The original source was opened directly in this review:
[Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6, (5.24), and the ensuing real-space estimates (5.36)–(5.37). The stated range is nearest-neighbor ferromagnetic models in d>2 and β≤β_c. At the fixed positive β_c in d=3 the bound is the required inverse-distance upper bound. Its applicability does not come from that paper's four-dimensional Gaussianity theorem. The quadratic covariance input is the same actual-model Lebowitz/GKS inequality already audited in this unit; it is used only for the one-dimensional line.

Schur summation gives M_Z times the squared coefficient norm on each line. Therefore one coset costs 4M_Z||h||². Combining the two random sums by ||U+V||²≤2||U||²+2||V||² gives 8M_Z for the full integer lattice, as in D7. Cross-coset covariances do not need a sign or a new reflection argument. Real covariance forms also give the same bound for complex profiles, with Hermitian pairing.

## 4. The actual traceless tensor and the O(sqrt(a)) error

The exact original-spin identities are

$$
Q^0_{ii}-Q^0_{jj}=-\frac{\beta_c}{2}Z_{ij},
\qquad
Q^0_{ij}=-\frac{\beta_c}{2}Q_{ij}\quad(i<j).
$$

The second formula is at the actual plaquette center. For E_{11}+E_{22}+E_{33}=0 at each vertex, eliminating E_{33} writes the diagonal contraction as
−β_c/2 times E_{11}Z_{13}+E_{22}Z_{23}. The full symmetric contraction includes the off-diagonal component twice, so its coefficient is −β_cE_{ij}Q_{ij}. This reproduces D10 with no unaccounted factor of two or displacement.

D2 controls both diagonal terms, and the independently reconstructible ordinary two-axis slicing proof in shear-spectral-estimate §§2–3 controls each of the three Q_{ij} terms for arbitrary finite signed profiles. Cauchy–Schwarz for these five genuine random sums gives D11 with a uniform constant. The additional E_{33}² term and the factor two on the right are harmless positive contributions. Centering is exact, because every Z and Q shear has mean zero.

For the two strains, trace is zero separately at each vertex: e^a has the exact lattice divergence of J, while e(v_h) has div v_h=0. Their difference therefore meets D9 exactly. The already verified centered differences at their proper component centers give coefficient error O(a²), on O(a^{-3}) sites in a fixed enlarged compact set. Its full squared array norm is O(a). Applying D11 proves D12 with L² error O(sqrt(a)), unconditionally in the original critical law.

For a general family F_a the resulting pairing estimate is only
C_h sqrt(a)||F_a||_2. In particular the fixed normalized spin-product conclusion has a uniform O(sqrt(a)) error when its L² norm is supplied by M. Neither spin normalization nor the missing field-moment bound is proved by D11.

## 5. Final scope

This closes the real-position discrete-to-continuous strain replacement for the explicit energy-linearized tensor. It also gives the stronger arbitrary traceless signed-profile variance bound D11. It does not control a scalar trace profile, identify a continuum stress, remove the nonlinear RN response, or improve a specified diagonal or shear observable in an unproved OS normal direction. No revision to D1–D12 is required.
