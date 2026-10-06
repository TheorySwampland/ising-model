# Independent review of the Curie–Weiss augmentation bound

Review date: 2026-10-06. Reviewer: Lacia, `source_frontier/recent_exponent`. Outcome: **pass within the stated scope**.

The reviewer read [curie-weiss-augmentation.md](curie-weiss-augmentation.md) in full and checked its proof through equations (1)–(21), including the eventual finite-volume conclusion. The source file had SHA-256 `e0e5abea92e7ac0bacd884a4265169f36bf38da322d932b607f69bdc3bb46397` when this record was prepared; subsequent review-link or status edits may change that digest. The finite avoidance calculation and quartic barrier were also independently checked before the complete draft review. No mathematical objection or missing substantive hypothesis was found.

## Finite avoidance check

For independent exchangeable subsets, conditioning on the two sizes gives independent uniform subsets and the exact avoidance probability

\[
q_n(k,l)=\frac{\binom{n-k}{l}}{\binom nl}.
\]

The second-difference formula in equation (7) is correct throughout its domain. The binomial convention covers \(l=0,1\) and the transition to zero when \(k+l>n\). Symmetry supplies convexity in the other coordinate. Bilinear interpolation is separately convex, and independence permits the two Jensen steps with the unconditional mean. At mean size \(n\), interpolation uses the endpoint without referring to a nonexistent grid value. When the mean divided by \(\sqrt n\) tends to \(v\), all neighboring grid values tend to \(e^{-v^2}\), as established by equation (9). This argument needs no limiting cluster-size distribution.

## Gaussian integral check

The Hubbard–Stratonovich normalization in equation (11) is correct for an induced graph retaining the original coupling \(K_n\). At full volume, \(n-1/K_n=\lambda\sqrt n+O(1)\). The separate bounds for \(|x|\le1\) and \(|x|\ge1\) give a common integrable majorant after rescaling, including every polynomial weight.

The conditional law \(X\mid\sigma\sim N(K_nM_n,K_n)\) has exactly the claimed marginal density. Equation (14) is an exact noise identity; its Gaussian coefficient is \(O(n^{-1/4})\). The normalization \(nK_n\to1\), dominated moment convergence of the auxiliary variable, and this vanishing noise justify the spin moment limits and the limits of \(\chi_n/\sqrt n\) and \(\delta_n\).

## Quartic comparison check

Integration by parts and differentiation give equation (16), with strictly positive derivative. The stated expansion proves the zero limit at \(-\infty\); the differential-equation contradiction proves unboundedness at \(+\infty\). Thus the inverse \(\Lambda\) is defined on all of \((0,\infty)\).

The Gaussian coefficients, Taylor remainder, division, and inversion in equations (18)–(19) are correct. They establish \(L(v)-\Lambda(v)=v^3/3+O(v^5)>0\) near zero. The algebraic equivalence in equation (17) and the contact derivative in equation (20) are correct. The bounds \(2e^{-3/2}<1/2\) and \(\tanh(x/2)/x<1/2\) make that derivative strictly positive at every possible contact. The first-zero argument consequently proves the strict inequality for every fixed real \(\lambda\). Together with the limiting avoidance bound and convergence of \(\delta_n\), it implies \(A_n<2\delta_n\) for all sufficiently large \(n\).

## Provenance and scope

The random-current input is the exact first-visit identity inherited from [collective-loop-compensation.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/collective-loop-compensation.md). This review checked its stated specialization to the homogeneous positive source, yielding \(\mathbb E|C|=\chi_n\); it did not independently re-audit the predecessor's current-switching proof. The full sourced-plus-sourceless component, repeated source labels, and unchanged induced coupling are retained.

The result concerns homogeneous complete graphs with the same uniform positive source and each fixed critical-window parameter. It proves neither the general-graph factor-two conjecture nor a bound for every finite volume, nonuniform sources, nonhomogeneous couplings, or window parameters escaping with volume. It closes no conformal-limit obligation for the nearest-neighbor critical model on \(\mathbb Z^3\). No numerical scan is needed for the proof, and this review is a mathematical audit rather than a formal proof-assistant certification.
