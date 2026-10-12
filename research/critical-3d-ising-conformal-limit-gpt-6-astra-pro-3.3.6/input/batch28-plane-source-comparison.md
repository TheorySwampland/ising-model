# What the new P3310 plane theorem pays relative to B22

Reader/route analyst: `/root/conformal_os_bridge`, 2026-10-12 UTC. Source-only comparison phase, fixed main `a1652b10811853f33f8edecee321b1136deec823`. The complete adopted reading scopes are in `source-ledger.md`. This reader authored B22 and does not present this comparison as its independent re-review.

## 1. Exact paid content

The new PL theorem removes the restriction to bilinear or homogeneous-degree plane probes from its ordinary-variance-normalized response estimate. It handles the entire squarefree, aggregated polynomial, including arbitrary signed local counterterms and coefficients depending on the mesh. The microscopic diameter of each actual monomial is bounded by a fixed `r`; the physical plane patch is fixed.

The variance proof has two distinct protections. Same-color anchor blocks have no original NN interaction edge between them, and no allowed monomial can meet two such blocks. Conditioning on the full three-dimensional exterior therefore factors the finite block kernels and decomposes the entire polynomial into separate block functions. A monomial that could contaminate an anchored Walsh coefficient would contain its anchor, so the range condition would force it wholly inside that block and make it the same monomial. The explicit finite-energy lower density then controls all mixed coefficients simultaneously. This is stronger scope than adding separate degree-by-degree lower variance estimates, which would not account for their cross terms.

The response proof applies M12 to the exact list `x,y,A`, keeps the term pairing `x` with `y`, subtracts precisely that term, and applies M12 again. The retained moment in the remaining even set is bounded by one only at the end. Reflection gives the same interval for the same-side and cross-plane covariance, so the signed difference costs one common upper bound. Thus the final estimate does not rely on subtracting selected terms from a terminal Wick bound.

These statements are fully proved in PL5 and PL14–24 and are the source facts adopted in this routing phase.

## 2. The two norms and objects are different

| Feature | P3310 PL | Own B22 OS bridge |
|---|---|---|
| Actual observable | Finite sum of fixed-diameter spin functions on a coordinate plane | Spin-even cubic-polar seven-point stars in the strict positive halfspace |
| Test used in the estimate | The literal two-source cylinder `B_UV=(U-theta U)(V-theta V)/2` | Every state of norm at most one in the lattice OS completion |
| Denominator or norm | Ordinary variance of the full plane polynomial | Reflected Hilbert norm of the actual star source |
| Main mechanism | Ordinary variance coercivity plus two M12 source attachments | Exact DLR residual null pairing, followed by bilinear difference/source energy control |
| Input at scaling stage | Same-mesh M0 and source separation; target power only for its displayed rate | Same-mesh bump bound and `a^(5/2)/|b_a| -> 0`, or the explicit transformed source budget |
| Algebraic scope | Arbitrary mixed degree, signs and fixed-range local counterterms on the plane | Exact six-to-two map for the fixed star, including arbitrarily large coefficients in its exact null kernel |
| What is not supplied | Full conditional-predictor variance, cap OS norm, signed stress norm, or actual virial | Construction and Ward identification of the actual candidate, and OS40 approximation |

PL's `q_a=a^3/|b_a|` is also different from the `q_R=C_R/W_R^2` of the unrelated Gaussian-source reveal line. No probability law or source normalizer is exchanged in this comparison.

## 3. Why PL does not imply OS40

OS40 requires, for an independently constructed actual `W_a(h)`, a two-limit approximation by the specified positive-side star sources in the same reflected norm, uniformly over the bounded test family. PL constructs neither that `W_a`, its Ward normalization, nor a star-source map. It supplies no error estimate for their difference.

At the level of inequalities, PL says that a particular linear response functional is small on ordinary-variance-unit plane polynomials. B22 needs a small OS vector, equivalently a bound against every OS-unit state. The basic direction `||F||_OS <= ||F||_2` cannot turn PL's factor `||W||_2` into `||W||_OS`. B22's own interior DLR residual gives an actual strict inequality example: it has zero OS norm and positive ordinary variance. Thus a uniform inverse norm comparison is unavailable in the full positive-side algebra.

For a function supported exactly on a site reflection plane, the reflected product equals its ordinary square because the reflection fixes that function. This elementary fact does not bridge the gap: the strict-positive algebra in B22 excludes that boundary plane; PL's tested functional is still a special two-source response; and moving an actual bulk candidate to a full-plane conditional prediction requires an additional valid conditional-product/transfer theorem. PL carefully leaves its own full-plane interpretation conditional. No such theorem is inferred from the finite anchor-block argument.

There is also a range issue. A finite-block DLR projection of a bulk observable generally depends on the block's full boundary. It is not automatically a sum of plane monomials with a fixed microscopic diameter. Even when an individual local function has a finite Walsh expansion, the number of spins and their mutual separations matter after expansion. A function of a macroscopic plane sum can generate long monomials and lies outside PL's fixed-range class. Ordinary algebraic density at each fixed mesh does not give the uniform order of limits and norm estimate in OS40.

## 4. What has actually narrowed

Under M0 and the target power, a finite fixed-range plane witness of ordinary variance one has vanishing response to every fixed separated smooth pair of sources, even after all fixed-range mixed-degree counterterms are retained. Such counterterms cannot restore an order-one normalized response within that exact class. This removes an ordinary-plane witness loophole left by a bilinear-only result.

It does not prove that the desired virial belongs to that witness class. Nor does it upper-bound the variance of the complete plane conditional response or rule out nonlocal predictions. The independent construction, same-reflection-norm approximation and Ward matching obligations remain exactly identifiable; OS40 itself has not been paid or weakened by an actual-model approximation estimate in this phase.

## 5. Bounded next attempt

The proof displays the dependence on `r` explicitly in its variance constant, monomial pair count and fixed-patch subset count. A useful concrete next calculation is to retain that dependence and test a slowly growing microscopic range for the entire mixed-degree class. The resulting response estimate can then be interpreted as an ordinary Hilbert projection onto that exact polynomial subspace, without assuming PL25. This is a bounded possible extension of the source result, not a claim about an already constructed virial.

The source files and the conclusions in Sections 1–4 are to be frozen before this separate calculation. No new bridge theorem is asserted in this comparison document. Original field construction, non-Gaussian amplitude, OS40 and full conformal covariance remain open.
