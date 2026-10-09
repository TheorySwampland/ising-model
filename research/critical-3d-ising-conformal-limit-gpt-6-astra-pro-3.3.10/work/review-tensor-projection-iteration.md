# Independent review of growing conditional tensor projection

Date: 2026-10-09. Reviewer: /root/auxiliary_transport, not the author.
Subject: [tensor-projection-iteration.md](tensor-projection-iteration.md).
Verdict: **approved in the stated range** after full readback of PI1–PI26 and all source and limitation sections. The reviewer independently reconstructed the mechanism before reading the author manuscript, then checked the complete proof. Two wording/source corrections were requested and read back as fixed; no mathematical estimate required revision. This review is frozen.

The reviewer independently derived the support-dependent contact estimate, checkerboard reflection geometry, finite conditional Taylor remainder and exact separated pairing mechanism before reading the author manuscript. No author file, index, other unit or old finite checker was changed by this review.

## 1. The essential distinction in the staggered tensor geometry

After a checkerboard projection, an off-diagonal component centered at a half-grid plaquette center need not remain odd under reflection through that very center: such a coordinate bond plane can exchange the two colors. Requiring that individual-center symmetry would be incorrect.

The usable property is covariance of the full actual-position family under native reflections through an integer updated site u. Those coordinate site planes preserve checkerboard color, and the two diagonal site planes with normals e_i+e_j and e_i−e_j also preserve color. The original Q^0 family has the required off-diagonal or diagonal-difference character under these reflections. A conditional projection Π_c commutes with a color-preserving lattice symmetry, so any finite alternating sequence preserves the family covariance under these particular planes.

Suppose q_z is the selected tensor component or diagonal difference, bounded by K with support of radius at most ρ≥1 around its true center z. Define for an updated-color site u

\[
g_{z,u}=E[q_z(\sigma_u-m_u)\mid\text{retained color}],
\qquad
g_u=\sum_zg_{z,u}.
\]

Terms vanish unless u lies in the spin support of q_z. The conditional expectation is an exact original-NN product kernel; it is not a new coarse-lattice Gibbs state.

The full family transforms as Rq_z=χq_(Rz), where χ=−1 for either of the two selected native reflections. Those reflections fix u, preserve the updated color and transform σ_u−m_u into itself. Relabeling the complete true-center sum therefore gives Rg_u=−g_u. It is this flattened first contact, not each individual g_(z,u), that has the two usable reflection characters. Global spin reversal makes g_(z,u) and g_u odd because q_z is spin-even.

Translation covariance survives on the color-preserving translation lattice. Periodic templates introduced by the projection therefore cause no growing number of template types and no loss of the controlled exponent.

## 2. FKG oscillation covariance gives a polynomial support cost

For bounded local real spin functions F,G, define

\[
L_F=\frac12\sum_x \operatorname{osc}_x(F)\sigma_x,
\qquad
L_G=\frac12\sum_y \operatorname{osc}_y(G)\sigma_y,
\]

where osc_x is the supremum of the absolute change upon flipping x. Both L_F+F and L_F−F are increasing, as are L_G±G. Applying FKG to the four increasing pairs and adding the two appropriate inequalities yields

\[
|\operatorname{Cov}(F,G)|
\le \operatorname{Cov}(L_F,L_G)
=\frac14\sum_{x,y}\operatorname{osc}_x(F)
\operatorname{osc}_y(G)G(x-y).
\]

The factor one-half in each L is forced by the spin increment from −1 to +1 being two. This argument avoids a Walsh expansion and thus avoids an exponential-in-volume sum of coefficients.

For the flat first contact, there are O(ρ³) eligible centers z. Hence

\[
\|g_u\|_\infty\le CK\rho^3,
\qquad
|\operatorname{supp}g_u|\le C\rho^3,
\]

and its support is within distance Cρ of u. The conditional averaging only adds one original NN collar. Each single-site oscillation is at most CKρ³. For distant u,v the covariance inequality therefore gives a bound CK²ρ^12/(1+|u−v|). A uniform version including the overlapping-support region is

\[
|\operatorname{Cov}(g_u,g_v)|
\le\frac{CK^2\rho^{13}}{1+|u-v|}.
\]

One way to see the extra harmless ρ is to bound every underlying inverse-distance kernel by Cρ/(1+|u−v|). When the supports overlap, the right side is much larger than the direct sup-norm covariance bound, so it remains valid. The exponent 13 is a deliberately conservative support count, not an asserted optimal exponent.

For a fixed offset d=z−u, the corresponding function g_(u+d,u) has sup norm CK, without the flat sum's ρ³ factor. The same reasoning instead gives

\[
|\operatorname{Cov}(g_{u+d,u},g_{v+d,v})|
\le\frac{CK^2\rho^7}{1+|u-v|}.
\]

This separate bound is needed to pay actual-position coefficient relocation.

## 3. The two reflection slices and the retained-color coset

A valid implementation works directly on stationary cosets of the fixed updated color.

For an off-diagonal component, a fixed checkerboard color is the union of four cosets of 2Z³. On each coset, the three coordinate translations 2e_i,2e_j,2e_k form an orthogonal basis. The normal midpoint planes are integer coordinate site planes, hence are genuine color-preserving Ising RP planes.

For a diagonal difference q_ii−q_jj, use the orthogonal basis

\[
e_i+e_j,\qquad e_i-e_j,\qquad 2e_k.
\]

Its lattice has index four in Z³ and index two in the color-preserving lattice. Thus a fixed color is the union of two such cosets. Both normal midpoint planes are the native diagonal site-reflection planes. The remaining coordinate step is two, which changes only a fixed constant in the one-dimensional inverse-distance bound.

Within each coset, the tangential vector process is stationary under the normal translation. The reflection character gives C_n=C_(−n)=C_n^T. Once the lag exceeds Cρ, the complete spin support on the positive side lies in the appropriate closed half-space; RP then gives C_n≼0. No sign is asserted for the finitely many shorter lags.

The previously proved finite-short-lag lemma applies with N_0≤Cρ. Its operator bound costs at most Cρ for one slice and is dimension-free in the tangential vector size. A second ordinary covariance slice in the other perpendicular direction costs another Cρ. Afterward, the remaining line covariance is bounded by the support-dependent inverse-distance estimate from §2.

A line of coefficient diameter D has Schur norm O(log(2+D)). Hence

\[
\operatorname{Var}\sum_uc_ug_u
\le CK^2\rho^{15}\log(2+D)\sum_u|c_u|^2.
\]

Combining the four or two cosets by ordinary L² triangle/Cauchy–Schwarz changes only a fixed constant. No product of OS forms, unproved full translation invariance of the retained law, or extra reflection derivative is used.

## 4. Actual-center relocation is paid separately

For a smooth compact profile k, the exact weighted first-contact coefficient is

\[
\sum_z k(az)g_{z,u}
=k(au)g_u+
\sum_d[k(a(u+d))-k(au)]g_{u+d,u}.
\]

The possible offsets d include the actual half-grid positions where appropriate. Their number is O(ρ³), and |d|≤Cρ. The retained-color template is fixed on each coset; no moving or relabeling of a random spin variable is needed.

Assume aρ≤1. The union of all affected centers then lies in a fixed physical collar of the profile support, so its lattice diameter is O(a^(-1)). Smoothness gives

\[
|k(a(u+d))-k(au)|\le C_k a\rho.
\]

With an additional fixed Schwartz source f(au), the coefficient ℓ² norm for each offset is at most Cρ a^(-1/2). The symmetry-free three-dimensional Schur sum of the fixed-offset covariance CK²ρ^7/(1+r) costs C K²ρ^7 a^(-2). Taking a square root gives, for one offset,

\[
\left\|
\sum_u f(au)[k(a(u+d))-k(au)]g_{u+d,u}
\right\|_2
\le CK\rho^{9/2}a^{-3/2}.
\]

Summing O(ρ³) offsets gives CKρ^(15/2)a^(-3/2). The flat term costs the same power times √log(2/a) by §3. After multiplication by b_a, the complete first-contact budget is therefore

\[
CK\rho^{15/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}.
\]

Setting every coefficient at the site u without this remainder would omit a growing-support cost. The displayed estimate pays that cost at the same polynomial order as the reflected main term.

## 5. Conditional Taylor expansion with a growing support

Let A_z be the updated-color spins actually occurring in q_z; its cardinality is at most Cρ³. Conditional on the retained color and on all updated spins outside A_z, the variables in A_z are still independent with means m_u. The conditional expectation of q_z is exactly Π_cq_z.

For each source write

\[
\Phi_a(f_r)=\bar\Phi_{z,r}+\delta\Phi_{z,r},
\qquad
\delta\Phi_{z,r}
=b_a\sum_{u\in A_z}f_r(au)(\sigma_u-m_u).
\]

The barred field is measurable outside these updated variables, and

\[
|\delta\Phi_{z,r}|\le C_{\mathbf f}|b_a|\rho^3.
\]

The zero-order term in the product expansion vanishes against q_z−Π_cq_z. The one-source term is exactly

\[
b_a\sum_{u\in A_z}f_r(au)g_{z,u}
\prod_{\ell\ne r}\bar\Phi_{z,\ell}.
\]

If |b_a|ρ³≤1, every term with at least two source increments is bounded by CK b_a²ρ^6 times unchanged exterior-field moment factors. Replacing the remaining barred fields in the one-source term by the actual Φ fields has the same cost: the coefficient sum is at most CK|b_a|ρ³ and the replacement supplies another |b_a|ρ³.

Thus all higher contacts and the first-term replacement cost at most CK b_a²ρ^6 per center under (M). Summing the O(a^(-3)) actual profile centers gives

\[
CK\rho^6b_a^2a^{-3}.
\]

For a real characteristic phase, use the same conditional centered source. The pointwise inequalities |e^(it)−1−it|≤t²/2 and |e^(it)−1|≤|t| give exactly the same quadratic budget, now with modulus-one outside factors and without (M). A bounded multiplier measurable in the retained color for that single projection is allowed. Such a multiplier must not silently be carried through an alternating sequence if it ceases to be retained-measurable at an earlier step.

This derivation does not use a Walsh expansion, and its polynomial dependence on ρ remains valid while the local support grows. Polynomial mixed observables use (M) precisely for the untouched fields; arbitrary overlaps between the original Schwartz tests cause no additional issue.

## 6. Iteration exponent and its quantifier

Let q^(j)=Π_(c_j)⋯Π_(c_1)q^0, with the alternating colors specified by the author. Conditional expectation preserves spin-evenness, contracts the sup norm, and enlarges original-spin support by at most one NN collar per step. Color-preserving lattice symmetries commute with each projection. Hence all the single-step assumptions above hold with

\[
K_j\le K_0,\qquad \rho_j\le\rho_0+j.
\]

Telescoping the mixed response against the same original external probe gives

\[
C\left[
n^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+n^7b_a^2a^{-3}
\right],
\]

with harmless modifications of n by 1 or by the fixed initial radius. The powers come from summing ρ_j^(15/2) and ρ_j^6 respectively, not from multiplying projection constants.

For b_a=c a^(3−Δ) and n=O(a^(−κ)), the first power vanishes when

\[
\kappa<\frac{3-2\Delta}{17}.
\]

This condition also implies positivity of the second exponent 3−2Δ−7κ. It automatically ensures aρ_n≤1 and |b_a|ρ_n³≤1 at all sufficiently small meshes. A fixed κ<1/17 works throughout the target range 1/2<Δ<1. Constants may still depend on the fixed normalization and exponent; this is not a bound uniform at the excluded endpoint Δ=1.

The iteration does not assert convergence of q^(n) as n→∞ at fixed mesh. Its statement is a joint mesh/depth window for preservation of the specified macroscopic mixed response.

## 7. Exact separated pairing, including reflected color changes

For bounded local observables A,B whose updated-color spin supports are disjoint, conditional independence of the updated spins gives

\[
\Pi_c(AB)=(\Pi_cA)(\Pi_cB).
\]

Consequently

\[
E[AB]=E[(\Pi_cA)B]=E[A(\Pi_cB)]
=E[(\Pi_cA)(\Pi_cB)].
\]

The single-side equalities follow because Π_cA is retained-measurable; they do not require B itself to be retained-measurable. Retained spins may be shared without spoiling this factorization, although the author's stronger full-support separation is sufficient and easier to preserve during iteration.

Project the left and right observables one side at a time. If every intermediate support remains disjoint, each operation preserves their ordinary pairing exactly. Starting with support separation exceeding the sum of the two allowed support-growth radii is sufficient.

For an OS pairing, a reflection θ may exchange checkerboard colors. The exact covariance relation is

\[
\theta\Pi_c=\Pi_{\theta c}\theta,
\]

not necessarily θΠ_c=Π_cθ. Therefore the reflected projected observable carries the reflected color sequence. The preceding one-side factorization argument allows different color sequences on the two sides, so exact OS norm preservation still follows whenever the initial support gap is large enough that both complete evolving supports remain separated.

A fixed positive physical gap is sufficient in the stated n=o(a^(-1)) depth regime. The claim concerns local compactly supported observables or tensor smearings at each fixed mesh; noncompact Schwartz tails would require their own separation approximation before using the exact identity.

No improvement of an OS norm follows. On the admissible separated support range the norm is equal, including its raw divergence if present. Sending n to infinity at fixed mesh eventually destroys that support condition, so no conclusion is obtained by interchanging the two limits.

## 8. Final scope

The critical analytic inputs are the original Ising FKG property, the already audited original-state inverse-distance two-point upper bound, and the native coordinate/diagonal RP plus the finite-short-lag lemma. The response proof uses the stronger moment condition (M) only in its polynomial branch; the characteristic branch is unconditional.

The independent derivation found no obstruction in the proposed powers or in the growing-support mechanism. Full readback confirmed that the author manuscript keeps the true-center geometry, the retained-color cosets, the finite Taylor support, and the reflected color sequence. It also excludes an arbitrary fixed retained-record multiplier from the whole alternating iteration and preserves all polynomial moment premises. PI1–PI26 are approved with those stated ranges.

## 9. Full-manuscript comparison and source correction

The complete author manuscript was read after the independent derivation above. Its PI8 uses an uncentered local field sum and an outside field, whereas §5 of this review uses the conditionally centered local sum. Both give exactly the same first contact: E[(q_z−Π_cq_z)σ_u|retained]=g_(z,u). In the author's expansion, the zero local term vanishes by conditional centering of q_z−Π_cq_z, and every replacement of an outside field by a full field costs one additional local sum. The quadratic K b_a²ρ^6 remainder therefore matches the independent proof. No unexplained conditional independence or uniform Walsh coefficient bound enters.

The author also permits any deterministic color sequence, not only a strictly alternating one. This extension is valid: sup-norm contraction, support growth by at most one, commutation with color-preserving symmetries and the telescoping estimate hold at each step separately. Repeated identical projections cause no difficulty and can only make the actual support growth smaller than the bound used.

Two precise corrections were requested and confirmed on readback:

1. PI25 now specifies nearest-neighbor graph distance. This makes the n+m support-growth criterion literal, including the diagonal reflection application.
2. The separated local-score attribution in §7 now correctly names peer 3.3.5 slow-spectrum-response.md, SS47–SS49, rather than a nonexistent smooth-shear.md path. The reviewer fetched the actual source at commit 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde, verified blob 4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854, and read §6 containing SS47–SS49 with its surrounding support explanation. Only that separated-response/OS attribution is used; no dynamic spectral or central-limit theorem from the rest of the peer manuscript is adopted by this review. PI24–PI26 were independently proved here.

The source filename correction changes attribution, not the mathematical dependence of the new estimate. No additional finite test was run: the residual risks were growing-support constants, actual reflection cosets, conditional Taylor quantifiers and exact support separation, all addressed by the analytic reconstruction above. The finite-depth estimate does not prove that the predicted tensor vanishes, that any stress normalization is nonzero, or that the original conformal scaling limit exists.

