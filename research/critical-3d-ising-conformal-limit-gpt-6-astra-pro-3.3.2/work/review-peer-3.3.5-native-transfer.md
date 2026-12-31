# Read-only check of the 3.3.5 positive-transfer and rotation interfaces

Date: 2026-10-07. Reviewer: Ising 3.3.2 new-unit/finite-tilt branch. Fixed source ref: `731a34cea511eda2cdbad84cda6fa59755af6209` in `TheorySwampland/ising-model`. This is a limited interface audit requested by the branch already reviewing batch 08 fusion and contact arguments. It does not re-audit those proofs or claim a new full review of the middle rotation chain. The audit branch changed no repository or remote file. This review is now retained inside unit 3.3.2 with its exact source scope.

## 1. Exact source bytes and reading scope

All paths below are within `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`. The three missing files were fetched by the GitHub plugin at the fixed ref above. Their original UTF-8 bytes were materialized under `peer335-latest/` only after independently verifying the Git blob hash.

| Source | Git blob | Bytes | SHA256 | Scope actually read here |
|---|---|---:|---|---|
| `work/rotation-transfer.md` | `81e2c47defa45ce541bbe0784ce76d8aba631a22` | 43293 | `ab038c01b53d92249dfe8c9c6d915a6dc7b6a6d9d559af75fbcad5506dca7822` | Main statements R1–R2; Sections 2.1–2.3; Section 3's full-Hilbert-space setup; complete Section 10 and the stated remaining obligations in Section 11 |
| `work/normal-extension.md` | `19ab874c32fdaf2f3d44f39c42838538a217b219` | 32137 | `5f6ae4af2eed4eb7bd44d3cdcb4261ee4b20e37d24f417f96fc384ed791856ca` | Complete Section 2, E5–E9, and the immediate separated-block usage E10–E14 |
| `work/normal-regularity.md` | `fb1db4536b7a17c4698878e08b095524958397c1` | 18792 | `6f878c0bc1a04f5b2a375eb239fb1695cfb903add0fec8590d2d9790bd0d8d4f` | Complete Section 2, N4–N9, and its stated full-cylinder domain |

The exact F4 hypothesis and its use in F9–F10 were also read in the already fetched `work/fusion-response.md`, blob `24de705a292cb854bf4708986390237def84a63d`. The main fusion proof is being reviewed by the requesting branch and is not certified again here.

## 2. Verdict on native F4: valid on the full cylinder space

The sources supply precisely the operator required by F4, for every lattice normal

\[
v\in\{\pm e_i,\ \pm e_i\pm e_j:i\ne j\}.
\]

Its action is translation of **all support points** of a cylinder function by the vector \(v\). For a diagonal normal, this increases the integer layer \(v\cdot x\) by two. The proof does not identify it with a one-layer diagonal shift.

For \(v=e_i+\varepsilon e_j\), \(|v|^2=2\), the exact vertex-plane reflection is

\[
\theta_hz=z+(h-v\cdot z)v,\qquad h\in\mathbb Z.
\]

It is an integer nearest-neighbor graph automorphism. Each nearest-neighbor edge changes \(v\cdot x\) by at most one, so the strict sides have no edge joining them without a plane vertex. In a symmetric finite free graph, conditioning on the plane spins gives reflection positivity for **every** bounded complex cylinder function on the closed positive half-space. Fixed-cylinder passage to the actual infinite critical free state uses even-spin GKS free-volume monotonicity and zero odd moments; it does not assume uniqueness of all Gibbs states or infinite-half-space conditional independence.

On the reflection quotient, the translation \(U_v\) is symmetric and satisfies

\[
\|U_v^kF\|_\theta^2=(F,U_v^{2k}F)_\theta,
\qquad
\|U_v^kF\|_\theta\le\|F\|_{L^2(\mu_0)}.
\]

Iterated reflection Cauchy–Schwarz gives

\[
\|U_vF\|_\theta
\le\|F\|_\theta^{1-2^{-r}}\|F\|_{L^2}^{2^{-r}}.
\]

The zero-norm case is handled first by one Cauchy–Schwarz step. Letting \(r\to\infty\) therefore proves null-space preservation and a bounded self-adjoint contraction on the completion.

The remaining positivity is exact. For diagonal \(v\),

\[
\theta_1(z+v)=\theta_0z.
\]

The translated cylinder \(U_vF\) has support in layers at least two, so it lies on the positive side of the **vertex plane** at layer one. Thus

\[
(F,U_vF)_{\theta_0}
=E[(\Theta_1U_vF)(U_vF)]\ge0.
\]

This proves \(0\le T_v\le I\) without a diagonal bond-midplane reflection assertion. For coordinate \(v=e_i\), `normal-regularity.md` instead proves the required coordinate bond-midplane RP by the positive expansion of each cross-plane Ising factor. Its midpoint reflection sends \(z+e_i\) to \(\theta_0z\), yielding the same positivity. Both orientations follow by reflection, and any integer plane offset is obtained by a lattice translation since these normals are primitive.

The domain is the full half-space cylinder quotient. It includes the finite signed bond-source observables and their reflected, translated versions in F9–F10 even when their endpoints occupy different layers. The ordinary covariance bound used there need not be re-proved for a newly oriented reflected bond profile: ordinary variance is preserved by the actual spatial reflection, and the reflection norm is bounded by the original ordinary \(L^2\) norm. No law subsequence, scaling exponent, continuous rotation, or non-Gaussian premise enters this construction.

This does not put distinct normals' operators in one Hilbert space or prove that they may be multiplied there. The fusion manuscript explicitly avoids that extra assertion. At the level of F4 and the displayed F9–F10 interface, no gap was found.

## 3. Verdict on R2 and Section 10: fixed-power conditionality is preserved

R1 is stated for the actual block-variance normalization

\[
Z_N(f)=\Gamma_N^{-1}\sum_x\sigma_xf(x/N),\qquad
\Gamma_N^2=\operatorname{Var}\sum_{x\in[-N,N]^3}\sigma_x.
\]

R2 assumes an **already given** strong \(\mathcal S'\) law limit of

\[
\Psi_j(f)=b_j\sum_x\sigma_x f(a_jx),\qquad a_j\downarrow0,\ b_j>0.
\]

It transfers the symmetry of R1 tangents to this law; it does not construct a nonzero fixed-power limit. The transfer in Section 10.1 is complete at that conditional interface.

Set \(N_j=\lfloor1/a_j\rfloor\), \(d_j=a_jN_j\to1\), and \(r_j=b_j\Gamma_{N_j}\). A nonnegative Schwartz plateau equal to at least one on the unit cube gives

\[
r_j^2\le E\Psi_j(h)^2.
\]

Tightness of the actual scalar \(\Psi_j(h)\) does not by itself imply bounded variance. The proof correctly adds the positive-source Wick inequality \(E\Psi_j(h)^4\le3(E\Psi_j(h)^2)^2\) and Paley–Zygmund, which give a probability at least \(1/12\) of exceeding the standard deviation divided by \(\sqrt2\). A subsequence of diverging variances would therefore contradict tightness. Hence \(r_j\) is bounded.

The exact identity is

\[
\Psi_j(f)=r_jZ_{N_j}(f(d_j\,\cdot)).
\]

Along any further subsequence, take \(r_j\to r\ge0\) and an R1 tangent \(Z_{N_j}\Rightarrow Z\). The common Schwartz variance bound R3 controls the replacement \(f(d_j\cdot)\to f\) in \(L^2\). Finite collections of tests, or a single linear combination, identify the characteristic functional of the given law as that of \(rZ\). This uses no unjustified strong-random-norm Slutsky step. The same bounded \(r_j\) and R4 give uniform integrability of all Schwartz mixed moments for the given sequence.

All such representations inherit the R1 tangent symmetry. If \(r=0\), the limit is the zero field; if the given law is nonzero, every such representation has \(r>0\). For the fixed-power choice \(b_j=c a_j^{3-\Delta}\), this does not establish the existence of a nonzero law, identify \(r_j\)'s all-scale limit, fix a pure power amplitude, or prove full-sequence uniqueness. These limitations are explicit in the manuscript.

Section 10.2 transfers coordinate polynomial RP to every affine plane by Euclidean conjugacy in the same limiting law, followed by Schwartz approximation. It does not replace polynomial RP by covariance-only RP. Section 10.3's uniform-in-rotation moment defects use compactness of \(SO(3)\), the common moment seminorms and subsequential symmetry. Its infinitesimal defects are obtained by differentiating the limiting continuous multilinear moment functional, then passing fixed tests; the proof does not differentiate an uncontrolled small error sequence. All these defects are qualitative and supply no fusion-scale or mesh-divided generator rate.

## 4. Scope of this audit

The native positive-transfer construction is independently verified here and can be used unconditionally in the fusion estimates. The normalization/symmetry transfer in R2 and Section 10 is also independently verified **given R1's rotation theorem**. No concrete issue in these interfaces required expanding this task to re-read all of Sections 4–9 of the rotation proof. Their full certification remains the responsibility of the separate rotation-chain audit; this limited note is not a replacement for it.

The claimed automatic rotation of a supplied fixed-power law therefore retains the correct conditionality. It does not settle non-Gaussianity, fixed-power existence, the full scaling law, or special conformal covariance.
