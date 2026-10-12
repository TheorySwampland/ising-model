# Batch 033: fixed local even observables at the original spin scales

Ising **3.3.7**, 2026-10-12 UTC. Mathematical contributors: **root + audit_response**. This scientific report records the completed **LES033** manuscript, its one complete new noncontributor review by **audit033**, and the author's actual acceptance. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Result, original law and the exact conditional premise

Under the two-point envelope below, the batch proves that any **fixed local, globally spin-flip even observable, after exact centering**, disappears at the original spin normalization when translated either along a coordinate plane or throughout the three-dimensional bulk. The conclusion includes an explicit mean-square rate for every real Schwartz test, a limited and fully stated range of higher moments, and convergence in probability in the **strong** tempered-distribution topology. It concerns the original critical spin law.

Write
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \quad c>0,\quad \tfrac12<\Delta<1.
\]
The model has zero field and unit nearest-neighbor couplings on the full cubic lattice; every unordered physical edge is counted once. The constants c and Delta are fixed. The sufficient hypothesis **H2** is
\[
 \mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
 \iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
 \qquad(f,g\in C_c^\infty(\mathbb R^3;\mathbb R)),
\]
along **all positive real meshes** a tending to zero. H2 is not proved in this batch. The already established [BS7–8/16](../work/boundary-screening.md) supplies from H2 the all-direction bound
\[
 0\le G(x)\le C_E(1+|x|_2)^{-2\Delta},\qquad x\in\mathbb Z^3.
\]
In fact this bound alone suffices for the entire LES conclusion. No Gaussian branch, infrared estimate, bubble theorem, independent envelope premise under H2, or neighboring odd-observable result is used. The full proof and all quantifiers are in [LES1–30](../work/local-even-spin-scale.md).

Fix a finite physical spin set K and a real function F of those spins with \(F(-\sigma)=F(\sigma)\). Its support, coefficients and norm do not vary with a. Let
\[
 \iota_2z=(0,z_1,z_2),\quad \iota_3z=z,\qquad
 F_{z,k}=F((\sigma_{x+\iota_kz})_{x\in K}),\quad
 \overline F_{z,k}=F_{z,k}-\mu F,
 \qquad k=2,3.
\]
The plane case allows a fixed finite normal thickness. The distribution tested against real h in Schwartz space is
\[
 Y_{a,k}=c a^{k-\Delta}\sum_{z\in\mathbb Z^k}\overline F_{z,k}\delta_{az},
 \qquad Y_{a,k}(h)=c a^{k-\Delta}\sum_z h(az)\overline F_{z,k}.
\]
Every fixed-mesh test sum converges absolutely, uniformly in the spin configuration. Constant F, including empty K, has identically zero centered fields. The centering is essential: its omitted deterministic term generally has order \(a^{-\Delta}\).

## 2. The finite two-cross-correlation estimate

The key estimate is proved first in a connected finite free nearest-neighbor box, at a positive finite inverse temperature. The current exponent coupling is the physical \(J_e=\beta\), with no ghost vertices or fields. With
\[
 w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 Z_A=\sum_{\partial n=A}w(n),
\]
the free-spin expansion gives exactly
\[
 Z_{\rm spin}=2^{|V|}Z_\varnothing,\qquad
 G_A:=\mu_V\sigma_A=Z_A/Z_\varnothing.
\]
Every even source set has a positive partition function in this connected positive-edge graph, by joining paired sources along paths. Empty-source moments equal one.

The manuscript supplies the complete finite switching proof: label the copies of a fixed total current, encode its split by a red subset, and compare the nonempty fibers of the mod-two boundary map. Such fibers are affine translates of the zero-boundary fiber and have equal size. Boundary feasibility for a set A is equivalent to every total-current component meeting A an even number of times. This proves the required identity without an extra factor of two or an additional empty-source normalizer. The classical source is the [ADC finite switching lemma](https://arxiv.org/html/1912.07973v4#S3.SS1); LES reproduces the finite argument in its own physical convention.

For disjoint, nonempty even sets A,B and S=A union B, switching gives
\[
 \operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 =G_S\mathbf P^{S,\varnothing}(\mathcal F_A^c)\ge0.
\]
A failed component has odd A parity and therefore odd B parity, so it contains a cross pair i in A, j in B. A union bound and the same switching identity yield
\[
 \operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 \le\sum_{i\in A,j\in B}G_{ij}G_{S\setminus\{i,j\}}.
\]
The remaining source groups A without i and B without j are both nonempty and odd. Every current with their union as boundary must already connect at least one further cross pair k,l. Adding an empty-source current preserves that connection. A second union bound and switching, followed by the bound of one on the remaining spin moment, therefore prove
\[
 \boxed{
 0\le\operatorname{Cov}_{\mu_V}(\sigma_A,\sigma_B)
 \le\sum_{\substack{i\in A,j\in B\\k\in A\setminus\{i\},\,l\in B\setminus\{j\}}}
 G_{ij}G_{kl}
 \le\left(\sum_{i\in A,j\in B}G_{ij}\right)^2.}
\]
All sources here are genuine distinct labels; if the final residual set is empty, its moment is one. The coefficient is not claimed optimal even for two-site sets, where the classical pair Lebowitz bound is sharper. [LES9–16](../work/local-even-spin-scale.md)

Only after the graphical inequality is completely expressed in finite spin moments are the critical free boxes exhausted. The fixed-label spin moments converge to the prescribed original free state. No infinite-current law, infinite connectivity event, interchange with a growing source support, or hidden conditional graph law is needed for this passage.

## 3. Arbitrary fixed even functions and the plane covariance sum

The exact finite Walsh expansion of F contains only even subsets, by global flip symmetry. Its constant coefficient makes no contribution to centered covariance. Repeated physical labels in an initial polynomial are reduced using sigma squared equal to one before applying the separated-source argument.

When two translates of K are sufficiently far apart, all cross distances are at least half the translation distance. Apply the preceding bound to every pair of nonempty even Walsh subsets and sum the absolute values of their fixed, possibly signed, coefficients. The two-point envelope then gives
\[
 C_{F,k}(y)=\operatorname{Cov}_\mu(F_{0,k},F_{y,k}),\qquad
 |C_{F,k}(y)|\le C_F^*(1+|y|_2)^{-4\Delta},\qquad k=2,3.
\]
The finitely many overlapping translations, including y=0, are paid by boundedness of F. This does not extend the separated-current event formula to coincident sources, and the covariance of a signed Walsh combination is not asserted nonnegative. [LES17–19](../work/local-even-spin-scale.md)

Since a two-dimensional unit radial shell contains O(1+n) sites and 4 Delta is greater than two,
\[
 A_{F,2}:=\sum_{y\in\mathbb Z^2}|C_{F,2}(y)|<\infty.
\]
The corresponding three-dimensional sum is only guaranteed by this comparison when 4 Delta is greater than three. The bulk estimates below retain the actual nonsummable cases instead of inserting an extra summability assumption.

## 4. Both mean-square rates, including the bulk logarithm

Sampling-cube comparison gives, uniformly over every real \(0<a\le1\), Schwartz coefficient budgets of order \(a^{-k}\) for both the l1 sum and the squared l2 sum. For arbitrary complex l1 coefficients b and \(R\ge1\), the actual centered covariance form satisfies
\[
 \mu\left|\sum_zb_z\overline F_{z,k}\right|^2
 \le C_F^*\left[
 S_k(R)\|b\|_2^2+R^{-4\Delta}\|b\|_1^2\right],\qquad
 S_k(R)=\sum_{|y|_2\le R}(1+|y|_2)^{-4\Delta}.
\]
The first term uses translated Cauchy–Schwarz; the second uses the complete coefficient double sum. Absolute fixed-mesh convergence justifies the covariance expansion. This is an estimate on that scalar quadratic form, with absolute coefficients, and not a Loewner order inferred from an entrywise comparison.

Taking \(b_z=h(az)\), \(R=a^{-1}\) and the prefactor \(c^2a^{2k-2\Delta}\) gives
\[
 \mu|Y_{a,k}(h)|^2\le C_{F,h,k}\mathfrak r_k(a),\qquad
 \mathfrak r_k(a)=
 \begin{cases}
 a^{k-2\Delta},&4\Delta>k,\\
 a^{2\Delta}\log(e/a),&4\Delta=k,\\
 a^{2\Delta},&4\Delta<k.
 \end{cases}
\]
The near cost is \(a^{k-2\Delta}S_k(a^{-1})\); the far cost is \(a^{2\Delta}\). Unit-shell counting pays all three cases. In the plane one also has the precise whole-sum coefficient bound
\[
 \mu|Y_{a,2}(h)|^2
 \le c^2 A_{F,2}a^{4-2\Delta}\sum_z|h(az)|^2.
\]

| Geometry | Exponent range | Mean-square upper rate |
|---|---|---|
| Plane | \(1/2<\Delta<1\) | \(a^{2-2\Delta}\) |
| Bulk | \(1/2<\Delta<3/4\) | \(a^{2\Delta}\) |
| Bulk | \(\Delta=3/4\) | \(a^{3/2}\log(e/a)\) |
| Bulk | \(3/4<\Delta<1\) | \(a^{3-2\Delta}\) |

Every row tends to zero. These are upper estimates, with constants for the fixed F and exponent; they are not sharp asymptotics or an energy scaling exponent. The proof does not use the separate HBW exponent restriction, and the rows are not claimed uniform as Delta crosses 3/4. [LES20–23](../work/local-even-spin-scale.md)

## 5. The exact finite-Lp scope

The deterministic bound is \(\|Y_{a,k}(h)\|_\infty\le C a^{-\Delta}\). Together with the variance estimate it gives
\[
 \|Y_{a,k}(h)\|_{L^p}\le C\mathfrak r_k(a)^{1/2}\quad(1\le p\le2),
 \qquad
 \mu|Y_{a,k}(h)|^p\le C a^{-\Delta(p-2)}\mathfrak r_k(a)\quad(p\ge2).
\]
No higher correlation inequality is used in this interpolation. The resulting scope is exactly:

| Geometry and exponent | Proved Lp convergence to zero | Endpoint estimate only |
|---|---|---|
| Plane, \(1/2<\Delta<1\) | \(1\le p<2/\Delta\) | \(p=2/\Delta\): bounded moment |
| Bulk, \(1/2<\Delta<3/4\) | \(1\le p<4\) | \(p=4\): bounded moment |
| Bulk, \(\Delta=3/4\) | \(1\le p<4\) | \(p=4\): \(O(\log(e/a))\) |
| Bulk, \(3/4<\Delta<1\) | \(1\le p<3/\Delta\) | \(p=3/\Delta\): bounded moment |

A bounded endpoint moment proves neither its convergence nor uniform integrability of those endpoint powers. A logarithmically growing upper bound proves no divergence. In particular the batch does not establish all finite moments or an energy CLT. [LES24–25](../work/local-even-spin-scale.md)

## 6. A measurable whole field in the strong distribution topology

Let \(\rho_k(u)=(1+|u|_2^2)^{-2}\) and \(s>k/2\). Its lattice l1 and squared l2 sums obey the same sampling budgets in dimensions two and three. With Fourier convention \(\widehat{\delta_u}(\xi)=e^{-i\xi\cdot u}\),
\[
 \|T\|_{H^{-s}}^2=(2\pi)^{-k}
 \int(1+|\xi|_2^2)^{-s}|\widehat T(\xi)|^2\,d\xi.
\]
The norm of a point mass is finite and independent of its location. For each fixed mesh, the atomic series for rho_k Y_{a,k} converges absolutely in the separable Hilbert space H^{-s}, with a deterministic tail bound. Its finite partial sums have cylinder-measurable coefficients, so this gives a strongly measurable Hilbert random element before a mesh limit is taken.

The Fourier series is absolutely convergent and jointly measurable. In the preceding covariance-form estimate take \(b_z=\rho_k(az)e^{-i\xi\cdot az}\). Its l1 and l2 budgets do not depend on frequency. Consequently the same near/far bound controls the expected Fourier square uniformly in xi. Tonelli and the integrable frequency weight yield
\[
 \mu\|\rho_kY_{a,k}\|_{H^{-s}}^2
 \le C_{F,k,s}\mathfrak r_k(a)\longrightarrow0.
\]
No three-dimensional absolute covariance sum is needed for this Fourier step. Signed covariances and complex phases are paid by the earlier absolute-value bound. [LES26–28](../work/local-even-spin-scale.md)

Multiplication by the polynomial \(\rho_k^{-1}=(1+|u|_2^2)^2\) is continuous from H^{-s} to the **strong** Schwartz dual. For each bounded Schwartz set B its strong seminorm is bounded by
\[
 \|T\|_{H^{-s}}\sup_{h\in B}\|\rho_k^{-1}h\|_{H^s},
\]
and the second factor is finite by continuity of polynomial multiplication and a sufficiently high integer Sobolev bound. Markov's inequality and this continuous map give
\[
 Y_{a,2}\longrightarrow0\text{ in strong }\mathcal S'(\mathbb R^2),
 \qquad
 Y_{a,3}\longrightarrow0\text{ in strong }\mathcal S'(\mathbb R^3)
 \quad\text{in probability.}
\]
The underlying law is the same original mu at all meshes. This is not an almost-sure all-mesh assertion, nor a conclusion obtained merely from finitely many scalar tests. [LES29–30](../work/local-even-spin-scale.md)

## 7. Sources and the precise added scope

The actual necessary BS proof and its existing complete review were read; the [author handoff](../msg/local-even-spin-scale.md) records the exact ranges and source identities. BS carries the H2-to-envelope credit. The primary [ADC v4](https://arxiv.org/html/1912.07973v4) finite definitions and switching passage were read in extracted lines 286–335, and LES gives its own complete finite proof. The earlier FV wired expansion and FSC finite ES checks are recorded only in their actual scope; the final current-only proof does not use an infinite FK coloring claim from those passages.

The bounded overlap check read the relevant existing [LPR](../work/local-plane-response.md), [TSc](../work/thermal-score.md) and [SR](../work/surface-resolvent-window.md) sections. Their pair bounds, likelihood costs, finite weakening, standardized-response invisibility, composite-score control, squared plane propagator and weighted-field methods retain their original credit. The added complete object is the arbitrary fixed even-Walsh estimate and its two original-law field conclusions with all stated costs. Neither the classical switching identity nor repository-wide or historical priority is claimed. The precise actual source-read domains of the independent reviewer are separately stated in its review, without inheriting author source reads.

The separate batch 032 odd-observable manuscript was not used or read for LES formation. This report does not adopt a combined even/odd statement or rely on a future review or publication of another object.

## 8. Complete new review and actual author acceptance

The frozen scientific objects and the actually completed acceptance are:

| Object | Bytes / LF | Git blob | SHA-256 |
|---|---|---|---|
| [LES v1 main](../work/local-even-spin-scale.md) | 24814 / 331 | eec59c26803bfac753bd80a2234a8b045ae8d83c | 8c6ea7cc097b5da5db526e1fa3ec7c669ea95a513371bce98dab2a44add9432d |
| [Complete new review](../work/review-local-even-spin-scale.md) | 16485 / 149 | c6b551deb1d705888820e6862cc5e10843547935 | 5807a512dbced33c867edd7a186561c1c5ead33b3bf560e06dba38be7f20d81c |
| [Accepted handoff](../msg/local-even-spin-scale.md) | 19763 / 99 | 838b3a05eab294a81dfa8956996079b38612ef3b | 553e9c186f73c96c95c78de1ba3fe8fe2676eec3620f990444bfc1ce4300cbf1 |

The one new noncontributor reviewer, **audit033**, completed the whole main and prehandoff, every LES1–30 argument, every unnumbered proof, the rate and endpoint tables, and the necessary source checks. Its saved 149-LF review was actually read back in full, followed by metadata and a separate reported clock **22:43:09 UTC**. Its conclusion is **PASS, no modification request and no mathematical reservation**. There was no review-driven revision cycle.

Audit_response then actually read all eight review sections in full ranges 1–80 and 81–149, recomputed the main/pre/review identities, and obtained a separate clock **22:43:48 UTC** before recording **ACCEPT without reservation**. Only the handoff was appended. Its new lines 90–99 were actually read back, all identities and the original prefix were recomputed, and a separate clock returned **22:44:20 UTC**. The preceding 89 LF /17324 B remain exactly the original prehandoff, blob **320376e7cb1833e41c8d7274749904b118ccbe4e**, SHA-256 **26060affa382f9431f12c2e91cb0c00f24fe48131bd798084329118ef2ed73a9**. The main and review were not changed.

The main's historical pre-review header is part of its preserved v1 identity; the completed review and actual acceptance are recorded in the linked review and appended handoff. Authors root and audit_response remain contributors, and their reception does not supply additional independent votes. This report records no future root acceptance, commit, path count, receipt or Forum action.

## 9. What is still missing from the original problem

The estimates apply to a fixed observable, fixed coefficients, a fixed support and exact centering. They do not control a growing microscopic neighborhood, a mesh-dependent observable, the full nonlinear information of the plane, or the true macroscopic response floor required by the earlier source-law route. Decay of a particular class of centered even fields at the spin scale is compatible with both Gaussian and non-Gaussian candidate spin limits.

H2 itself remains unproved. The original request still requires the original three-dimensional critical model, one fixed positive pure-power normalization constant, convergence along every positive real mesh to a nontrivial tempered random field, all Schwartz mixed moments, non-Gaussianity, the full required OS and clustering properties, and complete conformal covariance including Möbius special conformal transformations. None of those remaining requirements is declared solved by LES033. All new proof work here was hand analysis; no mathematical program, simulation, CAS or old checker was used.
