# Source-resolved response evidence note

## Mathematical result

The input is the exact positive coordinate gain of the scalar odd-minus-even source information. The [new four-label kernel](source-resolved-contrast.md) retains that positivity separately at source labels, and polarization transfers the channel-integrated comparison to different signed smearings. This does not assume positivity of the signed contrast or PSD of a pair-index kernel.

The [cubic-response note](cubic-defect-response.md) gives an actual mixed source tensor bound and positive third coefficients for complete binary and Gaussian contrast functions at the origin. Their constants use the original overlap covariance norm and source profile. This improves finite-order information without pretending that finite-order control settles the positive-area problem.

The predecessor's false multipin comparison is not an input. A proposed diminishing-returns approach was tested and rejected by a smaller source-local example on a homogeneous induced square with a leaf. A global quadratic minorant Delta(q)>=qA-q^2S_b was explored but remains unproved; positivity of the cubic origin term does not prove it. Exploratory floating-point searches are not certificates and are not dependencies of the results.

## Verification scope

The new standalone script `checks/check_source_resolved_response.py` was rerun with `uv run --offline python`; the resulting report exactly matches `output/source-resolved-response-checks.json`. It uses only integer and Fraction arithmetic for acceptance. The independent organizations are original replica enumeration, Fourier target-mass calculation, binary series division, and multivariate Hermite integration. This is not an independent-agent review.

The unproved sufficient input is a positive contrast-area lower bound or a volume-uniform response remainder, alternatively the existing common-posterior gradient estimate. Pure-power normalization, unique full scaling convergence and special conformal covariance are separate obligations. No completed critical CFT construction is claimed.
