# Review of conditional Bernoulli Rényi transfer

Review date: 2026-10-08. **PASS.** The `tilted_slab_gluing` reviewer read the complete actual [source note](conditional-bernoulli-renyi-transfer.md), including equations (1)–(11), and independently reconstructed its scalar, conditional-product, and countable-observation arguments. No mathematical or editorial correction was needed.

## Scalar constant

The log-odds convention in (1) is the ordinary Bernoulli exponential-family coordinate, whose log normalizer has second derivative at most \(1/4\). The exact order-\(\alpha\) logarithmic moment in (6) is correct for either sign of the endpoint logit increment. For \(\alpha>1\), the two positive kernels in (7) integrate to \(\alpha(\alpha-1)/2\). Multiplication by the curvature bound \(\delta^2/4\) gives \(\alpha(\alpha-1)\delta^2/8\), hence the coefficient \(\alpha/8\) in (3).

A bound \(\Gamma_j\) on each of the two conditional log-probability derivatives yields the stated logit bound \(\Lambda_j=2\Gamma_j\). Substitution gives \(D_\alpha\le(\alpha/2)d^2\sum_j\Gamma_j^2\). The scalar evaluation outside the endpoint logit interval is purely the explicit two-state moment identity and assumes no extrapolated physical Ising amplitude.

## Conditional product and infinite record

At each fixed history the scalar estimate bounds the conditional moment of the last likelihood factor. The previous likelihood product is measurable under that history, so (9) follows directly. Iterating keeps the histories under their actual base endpoint law; no conditional susceptibility is transported to a matching-law expectation. Exchanging endpoints proves the reverse bound independently. The finite-alphabet limit \(\alpha\downarrow1\) gives each entropy coefficient \(1/8\), and their sum gives \(1/4\), in the logit convention.

For a square-summable deterministic envelope, the likelihood martingale is uniformly bounded in every fixed \(L^\alpha\), \(\alpha>1\), and hence uniformly integrable. Its mean-one limit identifies the actual countable law on cylinder events. The reversed argument proves the other absolute-continuity direction; Fatou passes each finite moment bound. Reverse likelihood moments under the original endpoint also follow by changing measure. No bounded-density conclusion is made from square summability alone.

## Physical interface

The source correctly treats (10)–(11) as a physical interface requiring its own geometric proof, rather than as a consequence of the scalar theorem. The factor \(2\beta/c_0\), the retained positive-reference magnetization factor, and the distinction between conditional log probabilities and log odds are consistent with that interface. The separate [sparse-observation derivation](sparse-observation-line-transfer.md) supplies the conditional-score estimate and an explicit square-summable ray geometry. The present audit does not stand in for an independent audit of that separately authored geometry note.

Only this review note was written for the audit; no canonical file, navigation file, numerical scan, or commit was changed.
