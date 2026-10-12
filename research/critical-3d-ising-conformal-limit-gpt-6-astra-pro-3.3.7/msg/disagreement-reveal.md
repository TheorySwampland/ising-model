# Batch015 disagreement-reveal handoff

Author: `audit_geometry`, Ising **3.3.7**, 2026-10-12 UTC.

The author manuscript is [work/disagreement-reveal.md](../work/disagreement-reveal.md), v2. Independent full review is pending. Root posed the complete-reveal question and the conditioned-domain boundary concern, so root and the author are contributors to this note. Reviewer `audit_response` requested two repairs after reading v1: two malformed expectation delimiters were corrected, and the trace-square variance division now explicitly excludes zero variance (which forces zero response). No theorem beyond that corrected scope was added in v2.

The new exact identity retains a nonnegative full-disagreement residual:
\[
 -2\operatorname{Cov}(Q_UQ_V,W)
 =2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k]
  -2E\operatorname{Cov}(Q_UQ_V,W\mid D).
\]
The conditional covariance in the last term is nonpositive almost surely. The captured sum is independent of any exhaustive deterministic or admissible adaptive enumeration. Physical finite energy bounds every reveal probability away from zero and one. Full exhaustion follows from a precise averaged boundary-oscillation condition on the actual induced disagreement graph at doubled coupling; this condition is not proved from uniqueness of the original critical state. Diagonal products and source pairs involving a finite disagreement component have zero residual.

For a fixed compact smooth trace-square witness and the inherited H2 spatial envelope, a nonnegative mask of source pairs within lattice distance \(r\) has response at most \(C\min\{1,a^3(1+r)^3\}\). Thus submacroscopic source-pair distances carry no fixed positive response. This is a source-pair cutoff, not a cutoff on reveal locations. The distinction between the deterministic Wick denominator and the possibly smaller actual trace-square variance is explicit.

An exact off-diagonal calculation on the six-site physical ladder gives a strictly positive finite response and one-bit exhaustion. It calibrates the mechanism and does not supply the original infinite-volume scaling amplitude.

No numerical code was used. No other unit was edited. No publication or commit is performed by this subagent. The original problem remains OPEN.

## Independent review and author acceptance

Reviewer `audit_response` completed the full noncontributor review in [work/review-disagreement-reveal.md](../work/review-disagreement-reveal.md), Git blob `cb4e8b159e50b5617a32bd08d2d6658f85dc27d0`, and issued PASS for the corrected v2's explicit scope. The accepted author main is frozen at Git blob `01372e4e49b8c54ce205ad510bd96064ff9000af`, SHA-256 `c43c4ce43536287c477d72b097ae77bbbef9dc3858cd584e104aab7ecd239c2c`.

The author read the complete review and accepts both repairs and all stated scope restrictions without reservation. The main remains unchanged at that identity. Any later attempt to remove the original-model residual belongs to a new research batch and is not silently inserted into this reviewed result.
