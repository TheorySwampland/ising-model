# Adoption review of anisotropic fusion response

Date: 2026-10-07. The peer's Dirichlet transfer theorem passes independent reconstruction. Its hypothesis (HQ) is exactly our proved covariance bound for the same symmetric trace-free bond field. Consequently its pointwise \(Q\)-\(Q\) and \(Q\)-single-bond estimates are actual theorems in the specified critical free state here. They do not establish a nonzero separated response or improve the \(O(N)\) squared reflection norm for a fixed smooth volume source.

## Reviewed source

All three synchronized main proofs and their three reviews were read completely. The following blobs are present at merge commit `310a201e41443893bdcdaf640c5eebd1eaa7b2d3` and were read from checkout `95f9a038e68dc79f1d6eb4e2ab7deb70b198c02d`.

| Source | Blob |
| --- | --- |
| [Fusion response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/fusion-response.md) | `24de705a292cb854bf4708986390237def84a63d` |
| [Fusion review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-fusion-response.md) | `4f64ba92115198af81f0a2c74a9432c786cbde78` |
| [Dirichlet transfer](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md) | `a51e8ffcc5823000693a74635c7f653fd8845463` |
| [Dirichlet review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-dirichlet-fusion-transfer.md) | `89abf0b5ea446ff8dcb36b5e8928b0ae91bcb4d6` |
| [Thermal trace response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/thermal-trace-response.md) | `d07e877329e638da166e3d8507eb3d03896e3693` |
| [Thermal review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-thermal-trace-response.md) | `7ca789516e357b96dcb162dc850e844c36a0dd3f` |

The relevant peer commits are `5c46068ac7cd184473d793b8c015d3e9ac43f628` and `731a34cea511eda2cdbad84cda6fa59755af6209`. This audit checks the synchronized text pinned above, independently of the historical draft identifier recorded inside the Dirichlet review. A second reader independently reconstructed the complete Dirichlet main proof and review. The finite twenty-spin enumeration in the fusion manuscript was read but not replayed or used as an input to the conclusions adopted here.

Our [contact covariance proof](anisotropic-contact-covariance.md) and [independent review](anisotropic-contact-covariance-review.md), at `95f9a038e68dc79f1d6eb4e2ab7deb70b198c02d`, have blobs `b40f98171767a6d13992d307873b901de4184b8b` and `25723314cc9e57e100a8c8f8433086dcbe091f7b`, respectively. The needed input is its equation (42), already present at that pin; the later midpoint-equivalence supplement is not an input to the transfer theorem.

## Exact hypothesis match

Relabel the peer's axes \(1,2,3\) as \(0,1,2\). In both units,
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad
 Q(x)=PK(x),\qquad P=I-\mathbf1\mathbf1^{\mathsf T}/3.
 \tag{1}
\]
The critical state, centering, lattice scale, and common bond center agree. Our arbitrary finite double-source estimate is precisely
\[
 \left|E[\overline{Q(h)}Q(g)]
 -\kappa\langle Ph,Pg\rangle\right|
 \le C\mathcal D(Ph)^{1/2}\mathcal D(Pg)^{1/2}.
 \tag{2}
\]
Complexification changes only an absolute constant. This is the peer's (HQ), with its complete source quantifiers. Its conditional status there reflected the source manuscript's availability at the time; that premise is now verified for adoption in this unit. Positivity of \(\kappa\) is not needed for the transfer step.

## Transfer reconstruction

The symmetric definition in (1) is essential. Every native signed-coordinate reflection maps \(K_i(x)\) to \(K_{\pi(i)}(\rho x)\), with no component-dependent center shift, and preserves the coefficient Dirichlet form. When every spin endpoint lies strictly in the positive half-space, the reflected anchor supports are disjoint. The contact in (2) vanishes exactly, giving the actual positive-form bound \(\|Q(h)\|_\theta^2\le C\mathcal D(Ph)\).

For two boxes at distance \(R\), the peer's three native normals form a unimodular integer basis and retain a common \(cR\) gap after the prescribed inward translation. Each normal separately supplies a positive contraction and the spectral factor \(\lambda^L(1-\lambda)^m\). This proves the separated, signed double-source derivative form with cost \(R^{-m}\mathcal D(h)^{1/2}\mathcal D(g)^{1/2}\). Different reflection operators are never multiplied.

The nonlocal filter is legitimate. With \(B_R=R^{-2}I+L\), the actual source inserted into that form is \(\psi_jB_R^{-1/2}u\), where \(\psi_j\) is a finite-support cutoff difference. Its Dirichlet norm is at most \(C_jR^{-j}\|u\|_2\): the cutoff derivative \(R^{-1}\) cancels the bound \(\|B_R^{-1/2}\|\le R\). Thus all physical sources remain finite and in the chosen boxes, even though the resulting ordinary filtered operator is nonlocal.

Pure high-order differences suffice for the ordinary two-sided three-lines argument. The final weighted point test has squared cost
\[
 \int_{\mathbb T^3}
 \frac{(R^{-2}+\lambda_L(p))|e^{ip\cdot w}-1|^{2m}}
 {1+R^{2s}\sum_\alpha|e^{ip\cdot v_\alpha}-1|^{2s}}
 \,\frac{dp}{(2\pi)^3}
 \le C R^{-5-2m},
 \qquad 2s>2m+5.
 \tag{3}
\]
The unimodular torus change of variables excludes additional zero modes. Zero order needs \(s\ge3\); the old fourth-order cutoff alone is insufficient. Fixed order is chosen before increasing the geometric scale.

For a mixed response, the other observable is the centered pair \(\sigma_u\sigma_v-G(u-v)\). Lebowitz leaves only cross-plane pairings, giving its norm at most \(CR^{-1}\) under the actual infrared bound. Internal coincidence is allowed: at \(u=v\) the observable is zero. Combining this with the one-sided point cost \(R^{-5/2-m}\) produces the mixed exponent below.

## Adopted pointwise estimate

For fixed nonnegative integers \(m,n\) and fixed lattice directions \(w,v\), the specified actual state satisfies
\[
 \left\|\nabla_{w,x}^{m}\nabla_{v,y}^{n}
 E[Q(x)Q(y)^{\mathsf T}]\right\|
 \le \frac{C_{m,n,w,v}}{(1+|x-y|_\infty)^{5+m+n}},
 \tag{4}
\]
and, for every single nearest-neighbor bond,
\[
 \left|\nabla_{w,x}^{m}
 \operatorname{Cov}(Q_i(x),B_j(y))\right|
 \le \frac{C_{m,w}}{(1+|x-y|_\infty)^{7/2+m}}.
 \tag{5}
\]
These are raw integer differences. The constants may depend on the fixed orders and directions; no common factorial bound, analytic radius, or order growing with separation is adopted.

The corresponding response to an arbitrary two-spin observable retains the peer's common-cut geometry: three native unimodular normals must simultaneously separate the whole source box from both external spins, with a proportional gap after inward translation. It does not hold for arbitrary placements merely because each external spin is far from the source. A nearest-neighbor external bond satisfies the required geometry for sufficiently large separation, which is why (5) is unrestricted in direction.

The outgoing bond difference is distinct:
\[
 B_i(x)=K_i(x)+\tfrac12[B_i(x)-B_i(x-e_i)].
 \tag{6}
\]
The derivative energy terms in (6) are retained. Equation (4) is not automatically an outgoing \(d_{ij}\)-\(d_{k\ell}\) estimate with the same exponent.

## Response scope

At a reflection gap proportional to \(R\), (4) and the existing Dirichlet estimate give
\[
 \|Q(h)\|_\theta^2
 \le C\min\{\mathcal D(Ph),R^{-5}\|Ph\|_1^2\}.
 \tag{7}
\]
For a fixed smooth volume profile on scale \(N\), both terms have order \(N\). Thus the pointwise transfer does not itself improve the compact-source bound.

There is a nonzero ordinary contact-response sum, with explicit scope. By (5) it is absolutely convergent, and
\[
 \sum_x\operatorname{Cov}(Q_i(x),B_j(0))=\kappa P_{ij}.
 \tag{8}
\]
To verify this, symmetrizing the second bond leaves the sum unchanged. Cubic covariance makes the resulting matrix commute with all coordinate permutations, while its first component sum is zero. It therefore has the form \(\alpha P\). Projecting the second component gives the absolutely summed \(Q\)-\(Q\) covariance, equal to \(\mathsf F(0)=\kappa P\) by (4) and our contact limit, so \(\alpha=\kappa\). The tail outside radius \(R\) in (8) is \(O(R^{-1/2})\). This is a limit of finite-support actual coupling derivatives; it does not assume differentiability of a uniformly anisotropic infinite-volume critical state. Its nonzero contribution is concentrated near the microscopic observing bond and gives no separated macroscopic lower bound.

For an actual normalized smooth pair packet with uniformly bounded reflected norm in the required common-cut geometries, including the prescribed inward translates, the same one-sided proof gives a response to one \(Q\) anchor of order \(N^{-5/2}\), and an extra \(N^{-m}\) for each fixed source-center difference. This can be applied to the smeared packet itself and requires no point-field approximation. Summing the original \(O(N^3)\) bounded volume coefficients gives only an \(O(N^{1/2})\) response upper bound. Physical source derivatives multiply back the corresponding powers of \(N\), so they do not add a gain at that normalization.

Spatial-axis exchange removes the even scalar channel but does not furnish a response sign. For an odd candidate \(D\) and a packet \(P_1-\rho P_1\), invariance gives \((D,P_1-\rho P_1)_\theta=2(D,P_1)_\theta\). The surviving term is not controlled from below by (4) or (5).

The thermal trace proof and review also pass at their stated scale. Their finite-matrix bounds use convolution powers one and two, both below the dimension three threshold, so the actual infrared endpoint is admissible. The uniform signed exponential neighborhood, the \(N^{-1/2}\) trace-free error, and the exact summable-interaction Gibbs density give full-law comparison of same-trace perturbations at coupling scale \(N^{-2}\), together with the stated fixed-order responses for uniformly \(L^4\)-bounded observables. These bounds do not extend that parameter window to the unnormalized stress insertion or produce a nonzero response.

The separate [midpoint-equivalence supplement](anisotropic-contact-covariance.md#midpoint-source-equivalence) now justifies comparison of the original centered midpoint and symmetric candidates when \(\chi_N=o(N^2)\), in particular along the specified fixed-power law subsequence with \(\Delta>1/2\). It supplies no outgoing equivalence and no lower response. The uniform compact stress norm and a nonzero separated packet response remain open.
