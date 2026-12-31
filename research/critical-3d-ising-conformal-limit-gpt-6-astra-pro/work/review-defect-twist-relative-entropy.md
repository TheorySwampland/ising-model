# Independent review: full-spin entropy of the finite planar twist

Ising 3.3.1, 2026-10-07 UTC. This is a non-author mathematical review of the full-spin relative-entropy consequence K1–K2 in Section 3 of [defect-047b-scope-audit.md](defect-047b-scope-audit.md), together with the prism estimate needed there. It is not a new independent audit of the entire scope memo, its smooth-source allocation/response claims, or its translated-step theorem. No repository or peer file was modified by this review.

## Bound objects and actual inspection

The bound memo has 18,392 bytes and 197 lines, with:

- SHA256 `e35747a239a2698478204ff98d4d30a5300a1fe12fb807b51142ffc360f84e99`;
- Git blob `31c04176b34a68a3e777b110000984473ded7e16`.

The full prism proof and companion report were read in their exact materialized forms. Their source snapshot is `TheorySwampland/ising-model` commit `047b2744f581ba861fe41424c559588792a20d72`, under `research/critical-3d-ising-conformal-limit-defect/`:

| Source | Exact identity |
|---|---|
| [work/planar-prism-bound.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-defect/work/planar-prism-bound.md) | 9,891 bytes, 262 lines; Git blob `61fd10a1eeda166376cb027dc6b5f377ce35e992`; SHA256 `97ef7a8ae1c2c34effa47cac278105e86b9e38339ba07bd38eec7d06ae12ff8c` |
| [msg/planar-prism-bound.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-defect/msg/planar-prism-bound.md) | 3,686 bytes, 60 lines; Git blob `548d1f50303c8ad39c60cdd8177d3cb6d8c1eba4`; SHA256 `760125ae3085d269b575b711746e6b8f9a1d6b7d149d33b84c565f5b48628b84` |

These byte, line, SHA256 and Git-blob identities were recomputed. The materialized repository copies also agree exactly with the fixed-ref intake copies. The companion is an author/report record of prior reviews, not a separately inspected collection of those reviewers' drafts.

**Verdict:** K1–K2 are correct with their stated direction, limiting order, and full-spin scope. No mathematical correction is requested.

## 1. Fixed-patch reweighting and the entropy direction

Let `mu+` mean the original homogeneous *critical free state*, not a change to plus boundary conditions. Fix a finite patch `S`, and let `E_S` be its `A=|S|` crossing bonds. Set

\[
T_S(\sigma)=\sum_{e=\{x,y\}\in E_S}\sigma_x\sigma_y,
\qquad I_S(\sigma)=e^{-2\beta_c T_S(\sigma)}.
\]

The factor two is exact: changing a coupling from `+beta_c` to `-beta_c` changes the Gibbs exponent by `-2 beta_c sigma_x sigma_y`. In a finite containing free box,

\[
q_{S,\Lambda}=\frac{Z^S_\Lambda}{Z^+_\Lambda}
=E_{\mu^+_\Lambda}I_S,
\qquad
\frac{d\mu^S_\Lambda}{d\mu^+_\Lambda}
=\frac{I_S}{q_{S,\Lambda}}.
\]

For this fixed patch, `exp(-2 beta_c A)<=I_S<=exp(2 beta_c A)`. Ordinary local convergence of the homogeneous free states therefore gives `q_{S,Lambda}->q_S=E_mu+ I_S>0`. For every cylinder observable `f`, its numerator `E_mu+Lambda[f I_S]` is another bounded cylinder expectation and converges. Thus the limit of the finite twisted laws exists on cylinders and equals the single well-defined probability measure

\[
d\mu^S=\frac{I_S}{q_S}\,d\mu^+,
\qquad
\frac{d\mu^S}{d\mu^+}
=e^{-2\beta_c T_S+F(S)},\qquad F(S)=-\log q_S.
\]

This argument does not assume uniqueness of every signed Gibbs state. It defines precisely the state selected by this finite-patch free exhaustion. The measures live on the same full-spin configuration space and are mutually absolutely continuous. At fixed `S`, their densities and logarithms are bounded. Consequently their full-space relative entropy is computed directly from the Radon–Nikodym derivative; an entropy continuity theorem or a growing-patch uniform-integrability assumption is unnecessary.

In the requested direction,

\[
\begin{aligned}
D(\mu^+\Vert\mu^S)
&=E_{\mu^+}\log\frac{d\mu^+}{d\mu^S}\\
&=2\beta_c E_{\mu^+}T_S-F(S)
=2\beta_c g_{\rm nn}A-F(S).
\end{aligned}
\tag{R1}
\]

This verifies K1, including the minus sign on `F`. Translation and cubic symmetry of the ordinary critical free state make `g_nn` the common nearest-neighbor correlation. The reverse entropy would instead be `F(S)-2 beta_c E_muS T_S`; interchanging the two directions is not justified and is not done in the memo.

## 2. The required free-energy bound and its finite-volume scope

The nonnegativity `F(S)>=0` can be checked independently. In each finite zero-field box, the high-temperature expansion of a signed-coupling partition function has the same positive product of coshes as its all-positive counterpart. Its even-subgraph sum has the same term magnitudes and possibly negative signs, so the signed sum is at most the positive one. The signed partition function is itself strictly positive. Therefore `0<q_{S,Lambda}<=1`, and passage of the fixed local insertion gives `0<q_S<=1` and `F(S)>=0`.

The prism proof's needed upper bound was checked throughout, while retaining its already established allocation FKG theorem and the spatial infrared bound as inputs. Those two input theorems were not newly re-proved from their original sources in this review.

The relevant steps are sound:

1. For the two identical folded layers, allocation monotonicity with `-h+<=h<=h+` gives `S_h>=T_+` and `T_h>=T_+`. The mixed-color two-point terms vanish by the conditional color spin-flip symmetries. Thus the **normalized** comparison is `L_+-L_h<=M_+`, with the cross-layer propagator of the coupled positive reference.
2. Cut both copies of the boundary of the finite prism of depth `R`, with `S` as its trace. At zero cut coupling, flipping one color inside the prism gauges away exactly the negative rungs. This proves `F_R(0)=0` without any infinite gauge operation.
3. Restoring a paired intralayer edge differentiates both layers, producing `2 beta_c(L_+-L_h)`. GKS bounds the positive reference's cross-layer correlation by the original full critical correlation at mirrored separation. A lateral edge at depth `r` has separation `(2r+1,1,0)`; a cap edge has separation `(2R+2,0,0)`.
4. There are `P` lateral edges per depth and `A` cap edges, with no lower intralayer cap. For fixed finite `S,R`, integrating in each finite symmetric free box and then passing only the endpoint bounded insertion yields

\[
F(S)\le2\beta_c\left[
P\sum_{r=0}^{R}G_c(2r+1,1,0)
+A G_c(2R+2,0,0)\right].
\]

The interpolation does not differentiate an infinite-volume partition function. No signed-state uniqueness, half-space propagator replacement, or cap-free infinite-prism limit is used.

With `G_c(x)<=K_IR/(1 vee ||x||_infinity)`, take `R=floor(A/P)`. The two estimates

\[
\sum_{r=0}^{R}\frac1{2r+1}\le1+\tfrac12\log(2R+1),
\qquad \frac{A}{2R+2}\le\frac P2
\]

give precisely

\[
0\le F(S)\le\beta_c K_{\rm IR}P
\left[3+\log\left(1+\frac{2A}{P}\right)\right].
\tag{R2}
\]

The constant three and the factors two are correct. The optional axial summability premise for a strict perimeter bound is not needed here.

## 3. Square asymptotic, positivity, and limiting order

For the defined `N by N` patch, there are exactly `A=N^2` flipped crossing bonds and `P=4N` planar boundary edges. Hence R2 gives

\[
0\le\frac{F(S_N)}{N^2}
\le \frac{4\beta_c K_{\rm IR}}N
[3+\log(1+N/2)]\longrightarrow0.
\]

In the ordinary ferromagnet, deleting every edge except a specified nearest-neighbor bond gives correlation `tanh(beta_c)`. GKS and free-state passage imply

\[
g_{\rm nn}\ge\tanh\beta_c>0.
\]

Applying the fixed-patch identity R1 separately for each integer `N`, and only then increasing `N`, proves exactly

\[
\frac{D(\mu^+\Vert\mu^{S_N})}{N^2}
\longrightarrow2\beta_c g_{\rm nn}>0.
\tag{R3}
\]

This verifies K2. Boundedness constants for the insertion are allowed to grow with `N`; no uniform-in-`N` bound is claimed or required, because the infinite-volume law for each fixed patch is defined first. The result is an actual area-order full-spin relative entropy despite a near-perimeter twist free energy.

## 4. What this does and does not rule out

R1–R3 exclude identifying the twist free-energy upper bound with a small upper bound on `D(mu+ || muS)`. The two quantities differ by the order-area original energy expectation.

They do not give a lower bound on a coarse-grained entropy by data processing. For any common measurable observation `T`, the applicable inequality is

\[
D(T_\#\mu^+\Vert T_\#\mu^S)
\le D(\mu^+\Vert\mu^S),
\]

so an area-order right side supplies no positive lower bound on the left side. In particular, there is no asserted map or density comparison here relating these full-spin twist laws to the bulk-source and plane-source current-component count laws. Those are separately defined experiments. The required count-entropy estimate, actual source-scale physical gain, non-Gaussian amplitude, and original conformal-limit obligations remain unaffected.

This review establishes the bounded scope just described, not the other new claims in the memo. No numerical test, current enumeration, or checker run was needed for these exact finite reweighting, comparison, and entropy arguments.
