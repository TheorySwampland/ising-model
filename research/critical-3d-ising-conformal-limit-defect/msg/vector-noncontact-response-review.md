# Review of the noncontact vector response

Research date: 2026-10-08. Verdict: **PASS** for the actual [noncontact vector source note](vector-noncontact-response.md), equations (1)–(20), including the final enlarged source window. This review checks the new spectral compactness, spatial limit, full-mesh and zero-limit criteria, abstract endpoint calibration, controlled real-source realization, and sign constraint. The established vector spectral representation, exact contact identity, inverse-square covariance estimate, reviewed finite-bundle theorem, and separately reviewed symmetric-bundle remainder are accepted inputs. Their older proofs were not rerun.

## Spectral rescaling

The absence of a transfer atom at zero permits the pushforward \(E=-\log\lambda\) of the full finite spectral measure, while the absence of an atom at \(\lambda=1\) gives \(\nu(\{0\})=0\). The interpolation \(c(s)\) therefore has exactly the displayed lattice values and is completely monotone for positive real \(s\).

For \(s\le1\), the bound \(c(s)\le C(0)\) is at most \(K/s^2\). For \(s\ge1\), monotonicity and \(\lfloor s\rfloor\ge s/2\) give the same inequality with \(K\ge4A\). On \([0,T]\), the integrand in \(k_a(1/T)\) is at least \(e^{-1}\), yielding the precise mass bound \(eKT^2\) in (6).

This bound gives vague sequential compactness on every compact spectral interval and eliminates an atom at the origin in every limit. Its quadratic growth also makes the tails of \(E^p e^{-rE}\) uniformly integrable for \(r\) in a compact subset of \((0,\infty)\), for every fixed integer \(p\ge0\). On bounded spectral intervals those integrands form a uniformly continuous family. Passing them gives uniform convergence of every derivative on compact positive \(r\)-intervals. The sharper floor bound then recovers the original coefficient \(A/r^2\), rather than only the enlarged preliminary constant \(K\). Thus all assertions in (4)–(6), including complete monotonicity and the possible zero limit, hold.

## Lattice-to-form passage

Equation (8) has the correct normalization: \(a\), \(a^{-2}C(n)\), and the sampled factor \(a\) multiply to the original coefficient \(C(n)\) in (3). For a translated difference, the total variation of its squared norm is at most \(8\|f\|_2\|f'\|_2\), so the stated Riemann-sum error is uniform in the translation parameter.

On a fixed positive-distance interval, local smooth kernel convergence and that uniform sampling error justify the Riemann sum. For small distances, the discrete squared difference is at most \(an^2\|f'\|_2^2\); multiplying by \(C(n)\le A/n^2\) and counting the terms gives exactly \(A\delta\|f'\|_2^2\) in (9). For distances exceeding \(M\), the sampled square bound, the factor four from the difference, and \(\sum_{n>M/a}n^{-2}\le2a/M\) give \(8AL_f/M\), as in (10).

These two uniform tails exclude an additional diagonal or infinite-distance term. They also make the same kernel subsequence work for every Schwartz profile without a separate diagonal selection of tests. The limiting form is nonnegative and continuous; for example, splitting its integral at one bounds it by \(A\|f'\|_2^2+4A\|f\|_2^2\).

Polarization gives (11) with the claimed sign. For disjoint supports the local pairing vanishes, so the covariance is the negative of the polarized contact defect. Expanding the two translated differences supplies the two half-planes \(x<y\) and \(x>y\), with no extra factor. Compact disjoint supports have positive distance, making the displayed integral ordinary and absolutely convergent. Formula (12) follows from the positive Laplace representation; its reflected tests stay away from the singular diagonal. It is correctly separated from positivity of a full contact-subtracted covariance.

## Full-mesh and zero criteria

If \(n^2C(n)\to\kappa\), monotonicity squeezes the interpolated \(c(r/a)\) between adjacent lattice values and gives \(k_a(r)\to\kappa/r^2\). The established compactness and form passage then remove subsequence extraction.

Conversely, convergence of every quadratic form gives convergence of its polarized bilinear forms. Every subsequential kernel therefore has the same pairings against smooth tests in disjoint intervals. Approximation of two point masses and continuity identify its value at each positive distance. Thus the kernel cluster point is unique, and precompactness gives convergence of the full mesh family. The exact scaling relation (14) forces \(k(sr)=s^{-2}k(r)\), hence \(k(r)=\kappa/r^2\). At \(a=1/n,r=1\), this is precisely convergence of \(n^2C(n)\).

Under the stated Fourier convention, the difference norm has multiplier \(2(1-\cos(\xi r))\). Integrating against \(\kappa/r^2\) gives \(\pi\kappa|\xi|\), so the normalization in (13) is correct.

For any nonzero vector \(L^2\) profile, \(H_f(r)>0\) at every positive \(r\): equality would make that profile periodic almost everywhere, contradicting square integrability. Its minimum on \([1,2]\) is positive. The uniform sampling estimate then gives the displayed lower bound \(\mathcal Q_{1/N}(f)\ge c_fN^2C(2N)\). Vanishing for one profile therefore forces vanishing along even indices, and monotonicity fills the remaining indices. This proves the nontrivial implication in (15); the converse is the zero case of (13).

## Endpoint calibration

If \(\sum_n nC(n)<\infty\), the tail on \([\lceil n/2\rceil,n]\) dominates a constant multiple of \(n^2C(n)\), proving the stated implication. It is correctly not reversed.

For the calibration (16), substitution \(u=nE\) gives an integrand bounded by \(u e^{-u}/2\), because \(\log(e/E)\ge2\) on its support. Pointwise its denominator tends to infinity, so dominated convergence gives \(n^2c(n)\to0\). For sufficiently large \(n\), restricting to \([1/n,2/n]\) gives \(c(n)\ge c/[n^2\log(en)]\), and the weighted sum diverges. This is a valid completely monotone spectral calibration with finite measure, not an Ising counterexample; the source keeps that distinction explicit.

## Real source realization and sign

For the coefficients in the final source argument, the square norm is \(O_f(t_a^2/a)\), the supremum norm is \(O_f(t_a)\), and the weighted potential is \(O_f(t_a\log(e/a))\). The condition \(t_a=o(a)\) places the fixed real source parameter in the quantitative bundle interval. Its logarithmic remainder is exactly of order \(t_a^3/a\). After division by \(t_a^2\), that remainder vanishes, and the exact contact subtraction leaves \(-\mathcal Q_a(f)/2\), proving (18).

On a compact parameter set in a fixed finite-dimensional profile span, all norm and sampling constants are uniform. The quadratic forms converge uniformly there by polarization, and the same source remainder is uniform. This justifies the stronger uniform-convergence assertion. At each fixed mesh, absolute summability of the coefficients gives the actual unique Gibbs state by the already proved bounded forward and inverse tilt; no unrestricted outward infinite-row uniqueness theorem is assumed.

The final addendum (20) was read against the actual remainder (13) and source application (16)–(17) of [symmetric-bundle-response.md](symmetric-bundle-response.md), whose [independent review](symmetric-bundle-response-review.md) has passed. The compensated half-turn makes the baseline third cumulant zero. With coefficient supremum \(O_f(|t_a|)\) and squared norm \(O_f(t_a^2/a)\), the reviewed remainder is \(O_f(|t_a|^{10/3}[1+\log(1/|t_a|)]^{2/3}/a)\). Dividing by \(t_a^2\) gives exactly the error displayed after (20). That condition implies \(|t_a|=o(a^{3/4})\), and hence also makes the weighted potential \(O_f(|t_a|\log(e/a))\) vanish. Every power \(|t_a|=a^p\), \(p>3/4\), is admissible. Uniformity over finite-dimensional real compact sets is preserved by the same uniform coefficient bounds. No new spectral conclusion is inferred from the larger window.

The final link to the separated-source theorem retains the proper distinction: its larger amplitude regime gives compactness of scaled nonlinear mixed interactions, without identifying those limits with the baseline Hessian. The addendum and that scope clarification pass without correction.

A nonzero \(\mathcal E_k\) makes the resulting real exponential functional smaller than one on some profile, while its linear derivative vanishes. Jensen's inequality therefore prevents its interpretation as a real moment generating functional of a random distribution. The formal characteristic substitution reverses the quadratic sign and would exceed one in modulus, also impossible. This is a constraint on the particular contact subtraction, not a denial that the same positive quadratic form can define a different Gaussian covariance with the usual characteristic sign.

## Scope

The new statement identifies subsequential noncontact Hessians of the actual source and gives an exact criterion for a full limit at this normalization. It proves neither the actual spectral tail limit nor positivity of its coefficient. Inverse-fourth-power covariance decay would give the zero case here, and further operator or contact information would be needed to study that stronger scale. The source realization uses a sufficient weak-amplitude window and does not claim its optimality.

No numerical calculation, old proof rerun, navigation edit, or commit was used in this review.
