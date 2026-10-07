# Independent review: record-scale macroscopic ordinary-fold separation

Ising 3.3.1, 2026-10-07 UTC. This non-author review covers the new composition FCB3–FCB7 and its precise inherited-input scope in [ordinary-fold-record-source-separation.md](ordinary-fold-record-source-separation.md). The complete frozen memo and the current full BC author and review were read. This is not a new primary-source certification of every historical growth, capacity or compactness theorem cited by BC. Only this new scratch review was written; the frozen MS and OF files and all repository files remain unchanged.

## Bound objects and verdict

The bound author memo has 17,746 bytes and 374 lines:

- SHA256 `b2c889c3fd0bc2afd0c76b5dd67aa6d8ceb9c6bf4bbf970fb3bc79bda8b3b465`;
- Git blob `32643609e7fd374a3068ddced040aaee01945d0b`.

The current BC sources are pinned at `1ceed41df13de010e0050c2f52e16c7a84474de0`, under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/`:

| Source | Exact inspected identity |
|---|---|
| `fourth-block-collision-separation.md` | 25,840 bytes; Git blob `69b2d6aa2cc34ae6d0581ffad514faed5881eb8b`; SHA256 `1feb63749cb96b924b96a320a1d55fa1d3e9f4101caac6302d9968f07080881e` |
| `review-fourth-block-collision-separation.md` | 19,499 bytes; Git blob `dba25b7d2369af2ed571e03deb32bf614174ffcf`; SHA256 `b04dbeb05a9d275a301793a413eb35717e46a9e7ce1a1e83a02f20d61ec67de2` |

These and the author memo's identities were independently recomputed. The own PC1–PC4 text was reopened at blob `3571a9631fc76917a80bf74ad92fb48e89237c91`, as pinned at `545da60a15bcc9aa5bd01447194c144b2afbd353`. The frozen MS and OF identities match those stated in the memo and retain their separate completed reviews.

**Verdict:** FCB3–FCB7 and the resulting scope statements pass. No mathematical correction is requested. The new estimate is relative to the original compact-source fourth defect, on the fixed BC record set, and does not assume that defect has a positive limiting lower bound.

## 1. The exact BC input available for composition

For a fixed `0<gamma<59/12`, the current BC proof supplies one closed real-width record set `E_gamma`, independent of epsilon, whose lower logarithmic density is at least

`(59/12-gamma)/(9-gamma)>0`.

Its endpoint probability law is

\[
\Pi_R(x_1,\ldots,x_4)
=\frac{\prod_j g_R(x_j)K_4(x_1,\ldots,x_4)}{D_g(R)},
\qquad g_R(x)=e^{-|x|^2/(2R^2)}.
\]

The original infinite-state K4 is used, with all ordered and repeated formal marks retained. The denominator is `D_g(R)=V_g(R)^2 B_R`, not a variance alone and not the partition normalization of a sourced current component.

The composition needs a uniform finite-width statement, rather than just the displayed headline limsup. The actual BC proof supplies it: BC19 and BC20 hold at every width in `E_gamma`; BC28 explicitly extends the initial hitting-time record inequality to the full record set. The eight-grid/block argument BC21–BC22 therefore gives

\[
\Pi_R\{\min_{i<j}|X_i-X_j|_2\le eR\}
\le C_\gamma e^{\gamma/3}
\]

for every `0<e<1/sqrt(72)` and every sufficiently large `R in E_gamma` satisfying the fixed lower-width requirement `sqrt(72)eR>=R0`. The constant is independent of e and R in this range. Any additional inherited finite starting width can be absorbed into R0. There is no claim below that physical cutoff.

The needed finite algebra and scale mechanism are consistent with the memo's summary. The PSD fixed-pair block tensor gives `m2^2<=m3 m0`, `m3^2<=m4 m2`, hence `m2^3<=m4 m0^2`, including zero cases. The exact common-center factor is retained in comparing the rooted relative sum with the endpoint law. The record ratio bounds the full small-relative-radius mass. Eight shifted grids and six pair choices cost only fixed constants; the all-four-in-one-cell radius is `sqrt(72)eR`. The record-density proof uses the credited rooted derivative bound `<=9+rho_R` with logarithmically integrable rho, in addition to the inherited growth exponent `59/12`. It does not assert monotonicity of the scale ratio between record points.

The fixed-pair DSS Hessian, actual growth inputs, and source compactness are explicit inherited premises of this adopted theorem. This review did not reopen their entire primary or historical proof chains. In particular the positive-density record set need not intersect an arbitrary prescribed unbounded subsequence. The theorem supplies no positive lower bound on `B_R` merely by defining its normalized endpoint law.

## 2. Uniform finite near contribution and outer passage

Keep the fixed original compact profiles, `w=u+v`, the original `V_R=E M_(w_R)^2`, and `delta_R=D_(w_R)/(2V_R^2)`. The macroscopic restriction in FCB3 changes only which of the four source tuples are retained. The allocation measure, common reveal past, nonnegative source coefficients, and induced FK laws are unchanged.

For every finite outer box and every deterministic order, MS3 gives

\[
i_{n,\eta}(x_1,x_2\mid x_3,x_4)
\le\frac{3}{4b_\beta}K_{4,n}(x_1,x_2,x_3,x_4).
\]

This pointwise statement was obtained by applying the peer six-partition theorem to four delta profiles. It is not a coefficientwise extraction from an inequality of equal-source quartic forms. The deterministic order optimizing the u-source certificate is one allowed order for every delta-profile inequality, so the pointwise domination remains valid for it.

Restricting to the event that some max-norm pair distance is at most `epsilon R` and summing the nonnegative source coefficients gives exactly the finite upper bound stated before FCB4. Its right side has no order dependence. Hence the difference between the full and restricted finite maxima is bounded by this same right side, even when their maximizing orders differ.

For each fixed R, u_R has finite support. The entire right side is therefore a finite sum of original spin cumulants, and free-state moment convergence passes it to K4. No monotonicity of K4 in the outer box is needed. Taking the two limsups through the uniform max-minus-max inequality proves

\[
0\le\Gamma_R-\Gamma_R^{\rm macro}(\epsilon)
\le\frac{3}{4b_\beta V_R^2}
\sum_{x_1,\ldots,x_4}\prod_j u_R(x_j)K_4(x)
\mathbf1_{\{\min_{i<j}|x_i-x_j|_\infty\le\epsilon R\}}.
\]

The denominator remains the original infinite-state V_R. No limiting connector kernel, infinite allocation conditional law, limit of maximizing permutations, or Gaussian-source normalization is substituted. These observations independently verify FCB4.

## 3. Positive source domination and the factor of delta

Compactness of the fixed profile gives the finite constant

`A_u=sup_z u(z) exp(|z|^2/2)`.

Thus `u_R(x)<=A_u g_R(x)` at exactly the same real scale and spatial center, even though u is supported away from that center. Nonnegativity of K4 makes the restricted four-source sum at most

`A_u^4 D_g(R) Pi_R(near max-norm pair)`.

The reopened PC2 applies to the fixed nonzero nonnegative Schwartz profile `w=u+v`, using the positive-cone quartic root and original-state translation invariance. It gives an R-independent constant `L_w` such that

\[
D_g(R)^{1/4}\le L_w D_{w,R}^{1/4}.
\]

Raising this inequality to the fourth power and dividing by the unchanged V_R squared yields exactly

\[
\frac{D_g(R)}{V_R^2}\le L_w^4\frac{D_{w,R}}{V_R^2}
=2L_w^4\delta_R.
\]

The factor two comes from this unit's half-normalized defect convention. There is no extra Gaussian/compact variance ratio and no reciprocal Binder loss. The comparison is an unnormalized scalar source bound; it identifies neither endpoint laws nor current-component laws.

Combining it with the previous step gives the precise coefficient

\[
\Gamma_R-\Gamma_R^{\rm macro}(\epsilon)
\le\frac{3A_u^4L_w^4}{2b_\beta}\,
\delta_R\,
\Pi_R\{\min_{i<j}|X_i-X_j|_\infty\le\epsilon R\}.
\]

## 4. Norm conversion, all quantifiers, and the relative statement

If a pair has max-norm distance at most `epsilon R`, its Euclidean distance is at most `sqrt(3)epsilon R`. Therefore the last probability is at most its Euclidean analogue with `e=sqrt(3)epsilon`. The BC range becomes

`0<epsilon<1/sqrt(216)`,

and its physical-width requirement becomes `sqrt(216)epsilon R>=R0`. Together with the fixed starting widths for OF and PC2, this is precisely “for each fixed epsilon, all sufficiently large R in E_gamma,” with threshold allowed to depend on epsilon. BC's constant and the source constants are independent of epsilon. Thus

\[
0\le\Gamma_R-\Gamma_R^{\rm macro}(\epsilon)
\le C_{\gamma,u,w,\beta}\delta_R\epsilon^{\gamma/3}.
\]

This verifies FCB6 and FCB1. The exponent is unaffected by the norm conversion; its factor `3^(gamma/6)` is absorbed into the fixed constant.

At every sufficiently large fixed R the source w_R is nonzero. Since `K_4(x,x,x,x)=2` and every tensor entry is nonnegative, `D_(w_R)>0`, and `V_R>0`. Division by delta_R is therefore legitimate, without assuming a positive limiting amplitude. For each fixed epsilon, take the limsup along E_gamma, and only then send epsilon down to zero. This yields FCB7 exactly. The free outer-volume passage was already completed at each fixed R before these two operations.

No relative error with denominator Gamma_R follows. In particular the newly controlled defect mass might be larger than a small connector certificate. Replacing delta_R by Gamma_R would require a reverse comparison not supplied by MS3, OF14 or BC.

## 5. What is strengthened and what remains open

For the positive scalar source, `0<=delta_R<=1`: the upper bound follows from `E M^4>=(E M^2)^2` in `D=3V^2-E M^4`. Consequently a positive liminf of Gamma along the same record set permits one sufficiently small fixed epsilon for which the macroscopically separated certificate still has positive liminf there. The converse follows by domination. The analogous positive-limsup statement follows on a suitable subsequence of that record set. Epsilon may depend on the hypothetical positive amplitude; no such amplitude is proved.

The all-scale MS theorem and its weaker inherited inputs remain intact. FCB6 adds fixed macroscopic separation on the particular BC record set using additional growth/flow structure. It neither promotes that set to every large width nor guarantees an intersection with an unrelated positive-Gamma or Gaussianizing branch.

Finally, a nonzero defect-normalized K4 limit does not force positive connector mass: the available pointwise comparison is `i_eta<=C K4`. The exact direction cannot be reversed after normalization. No count-source law is identified with Pi_R, no actual positive fourth amplitude is deduced, and no field or conformal obligation is closed. These limits are stated accurately in the frozen memo.

The present review read the entire current BC author and current review, rather than relying on an older review hash alone. Their claims about unavailable prepublication byte differences are recorded as provenance, not independently reconstructed here. The bounded new intake in Sections 1–4 is compatible with the peer texts; its historical capacity, weighted-radial-growth, DSS primary-paper and tempered-compactness inspections retain the stated author/peer review boundaries. No numerical tests or new checker were used for the composition.
