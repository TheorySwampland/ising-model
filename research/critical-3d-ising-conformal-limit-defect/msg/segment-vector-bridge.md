# Segment-to-vector comparison report

The detailed derivation is [work/segment-vector-bridge.md](../work/segment-vector-bridge.md). The note separates a new weighted endpoint sum rule from the actual vector estimate now supplied by the independent spatial-folding route. It does not continue to treat first vector susceptibility as unresolved.

## Actual endpoint estimate

For the one-step segment ratio \(H_N\), define

\[
G_N=H_N-2H_{N+1}+H_{N+2}.
\]

This is exactly

\[
\mu_\eta\!\left[
(1-Q(0))\left(\prod_{k=1}^NQ(k)\right)(1-Q(N+1))
\right].
\]

Its measure is \(d\rho_G=(1-\lambda)^2d\nu_{\rm shift}\), so

\[
\sum_{N\ge0}G_N=1-q,
\qquad
\sum_{N\ge0}(N+1)G_N=1-\nu_{\rm shift}(\{1\})\le1,
\qquad N^2G_N\longrightarrow0.
\]

Thus this genuine line-changing endpoint kernel has a finite **second** inverse-gap moment. Its two-sided susceptibility is exactly \(1-H_2\). The factor changing the line on the intervening segment is essential to these statements.

At finite width the source is \((I-P_1)\chi\), equivalently \((I-P_0)U\chi\). In the original ground-state transform this becomes \((I-K_0)r_W\), where \(r_W=(U\chi)/\chi\) is the ratio of translated and original Perron amplitudes. This identifies precisely the dressing that would have to be controlled before calling the kernel an undressed local vector response.

## Actual symmetry decomposition

The scalar, quadrupole, and vector decomposition of the four bulges gives the exact positive-measure identity

\[
\rho_{Q_{+x}-q}=\rho_S+\rho_{B_2}+q^2\rho_V.
\]

Hence \(\rho_V\le(\sinh(2\beta_c)/q)^2\rho_X\), where \(X\) is the original crossing-bond energy. This is a precise local energy-to-vector implication. The softened-seam estimate controls the integral over its coupling parameter, rather than the original endpoint's \(\rho_X\), and therefore does not by itself finish that implication.

One immediate local bound is \(C_V(1)\le q^{-2}-1\), obtained from \(H_2\le1\).

## Method obstruction

An independently checked six-state positive transfer family preserves all of the following:

* Exact isospectrality of the original and shifted endpoint transfers.
* Binary bounded insertions \(Q_\pm\in\{e^{-c},e^c\}\), with the same proportionality between their difference and their logarithmic difference as for the Ising bonds.
* Reflection exchanging the two vector directions and the individual softened-path symmetry \(t\leftrightarrow1-t\).
* Probability segment moments, strict \(q<1\), endpoint sum rules, and uniformly bounded inverse-transfer moments.

Nevertheless its odd vector susceptibility diverges like a positive constant times \(\varepsilon^{-1}\). The full matrices and exact coefficient are in the work note. This rules out transferring the dressed endpoint bound to an undressed vector by those properties alone.

The example omits the original Ising tensor-product kernel and uniform critical propagator estimates. It therefore does not dispute the spatial-folding proof of actual vector summability. Its role is to identify why that extra model-specific input matters, and why the stronger second inverse-gap transfer remains a distinct problem.

## Review and scope

The counterfamily received two independent algebraic checks. The final combined-note reviewer approved the endpoint identities, weighted sum, asymptotic, positive spectral decomposition, and transfer-factorization distinction; its clarification of the centered energy measure and the toy top-eigenvector overlap was incorporated. No continuum translation generator, identification of the two spectral measures, or bulk non-Gaussianity conclusion is assumed. No Git commit was made by this worker.
