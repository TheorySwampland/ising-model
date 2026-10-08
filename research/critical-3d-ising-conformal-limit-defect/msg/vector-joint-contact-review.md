# Review of the joint vector contact field

Research date: 2026-10-08. Independent actual-file review of [vector-joint-contact.md](../work/vector-joint-contact.md), equations (1)–(18), including the actual source-tilted Gibbs states and the complete-law information limits. The [separately passed finite-bundle theorem](finite-bundle-response-review.md) is an accepted input. This review checks its application and the new source arguments, without rerunning its proof or the earlier vector and scalar-contact proofs.

## Verdict

**PASS.** The complete actual-file argument and all claims (1)–(18) are valid with the separately reviewed finite-bundle theorem as input. The requested explicit real-profile declarations and real-\(\lambda\) domain in (9) have been incorporated and checked in the final source. No unresolved correction remains.

## Vector application

The fixed four-energy representation, compensation signs, and baseline centering agree with the actual [vector definition](../work/vector-response.md). The common insertion normalization \(q_0\) remains fixed after applying a source. The four physical bond orbits are distinct, while their endpoint copies overlap at each plaquette; this is exactly the case covered by the separately reviewed bundle theorem. Its chosen longitudinal coordinate has endpoint span zero, so its declared convention \(K_{\rm IR}\ge1\) gives \(B=2K_{\rm IR}\).

The coefficient array (6) and both norms in (7) are exact. Its square norm is bounded through every mesh sequence, and its supremum norm tends to zero. The all-separation covariance identity includes contact and kills every cross-component covariance. Sampling and translation continuity identify each fixed-displacement term in (8); Cauchy–Schwarz bounds it by the unshifted sampled square norm, uniformly in displacement. The summable covariance kernel therefore gives the stated variance limit.

Applying the bundle theorem to every mixed real test combination proves the joint Gaussian law. The diagonal covariance then implies independence of the two components. The existing product Hilbert tightness and all-order stronger-norm bounds identify the full mesh-family limit and pass all Wick and finite positive Hilbert-norm moments. The bundle exponential bounds, combined by Hölder, justify locally uniform joint complex moment generating functions and exponentially weighted mixed polynomial moments. The source does not infer any of these mixed Gaussian assertions from scalar marginal limits alone.

## Quantitative source functional

The two-component variance error (10) is the sum of the two established scalar errors; no cross term is present. The coefficients satisfy \(\varepsilon_a=O_f(\sqrt a)\) and \(R_a^2=O_f(1)\). Their weighted potential tends to zero, so every fixed real parameter interval eventually lies in the quantitative bundle interval. Its remainder with constant \(C_3(4,2B)\) is therefore \(O_{f,\Lambda}(\sqrt a)\). The variance error is \(O_f(a)\), proving (9) with the claimed larger rate.

This is the real logarithmic source functional. The separately asserted entire functions are moment generating functions; no globally zero-free entire logarithm is needed.

## Actual Schwartz-source Gibbs state

At fixed \(a>0\), every sampled Schwartz profile is absolutely summable. The raw energy sum (11) consequently converges uniformly on configuration space, is bounded and continuous, and changes only the four listed coupling orbits. Its equality with \(S_a(f)\) is exact: the vector formula is a raw energy identity, and its baseline mean vanishes. There is no omitted random or deterministic source term.

For real profiles the weight in (12) is bounded, strictly positive, and bounded away from zero. Conditioning on the exterior of any finite spin region cancels every term of (11) whose edge lies wholly outside that region. The remaining terms are exactly the changed local and crossing-boundary interactions. Bayes' formula therefore gives the DLR specification of (13), including when some couplings lie beyond the critically dominated interval.

Conversely, start with any Gibbs measure for (13). Multiplication by the bounded positive inverse Hamiltonian weight cancels the changed interactions in each finite conditional specification and gives a Gibbs state for the original signed field. Original canonical uniqueness identifies that state with \(\mu_\eta\); applying the forward weight again proves uniqueness of (12). This argument depends on global absolute summability of the perturbation at each fixed mesh. It does not establish an analogous statement for an arbitrary square-summable or constant outward perturbation.

For finite free boxes, use the raw perturbation sum over the included bonds. These sums converge uniformly to (11), since the missing coefficient tail tends to zero at fixed mesh. A fixed local truncation of the limiting Hamiltonian can be passed through baseline local convergence; its uniform tail then passes the full exponential weight and its normalizer. This verifies the free-box convergence claimed in the source even though the limiting weight is not a local function. No critical-domination theorem is applied to the enhanced source field.

## Tilted field limit

Equation (15) follows directly from the common baseline density, and its quadratic limit has mean pairing \(\chi\langle f,g\rangle\) and covariance \(\chi\|g\|_2^2\). Applying it to a finite family identifies the shifted joint Gaussian evaluations. The deterministic Schwartz shift belongs to the stated Hilbert space as a regular distribution.

The likelihood second moment is exactly

\[
\mu_\eta\!\left[\left(\frac{d\mu_{a,f}}{d\mu_\eta}\right)^2\right]
=\exp[\Psi_a(2f)-2\Psi_a(f)],
\]

which is uniformly bounded for small meshes by (9). Cauchy–Schwarz therefore transfers baseline compact containment to the tilted laws. Their finite Hermite-coordinate limits identify the same full Hilbert-space limit as (14). Higher likelihood moments and higher baseline norm moments give uniform integrability of all claimed norm and mixed Schwartz moments. The joint exponential bounds with the source included as an additional test similarly pass the complex transforms and their weighted polynomial derivatives.

## Information between two profiles

The likelihood identity (16) uses the same fixed observables and is exact for the complete Gibbs laws. Under \(\mu_{a,g}\), the limiting mean of its random part is \(\chi\langle g,f-g\rangle\). Combining the two limiting normalizers gives \(-\chi\|f-g\|_2^2/2\), while its limiting variance is \(\chi\|f-g\|_2^2\). Thus the stated Gaussian log-likelihood limit and its polynomial and real exponential moment convergence have the correct orientation.

For \(\alpha\ne1\), the exact Rényi numerator is (18). Its quadratic limit is \(\alpha(\alpha-1)v_{f,g}/2\); division by \(\alpha-1\) gives \(\alpha v_{f,g}/2\), including orders below one. Swapping the profiles gives the same limit. At order one, differentiated exponential convergence controls the expectation of the log likelihood under the appropriate endpoint law, giving \(v_{f,g}/2\) in both directions.

Under the reference endpoint law, affinity is the expectation of the half-power likelihood, giving \(e^{-v_{f,g}/8}\). Total variation is one half of the expectation of the absolute likelihood minus one. A higher likelihood moment supplies its uniform integrability, and the Gaussian log-likelihood limit evaluates it as \(2\Phi(\sqrt{v_{f,g}}/2)-1\). The degenerate convention is valid when \(v_{f,g}=0\). None of these identities refers to a projected slab law or a transfer-state overlap.

## Scope

The new results concern the fixed elementary vector at contact normalization, its absolutely summable Schwartz sources at fixed mesh, and the resulting complete-law Gaussian shift experiment. They require no infinite-slice Markov premise. They neither identify a displacement operator nor alter the contact obstruction at pure displacement normalization, and they do not imply a bulk-spin Gaussian or conformal theorem.

No numerical test, old proof rerun, navigation edit, or commit was performed in this review.
