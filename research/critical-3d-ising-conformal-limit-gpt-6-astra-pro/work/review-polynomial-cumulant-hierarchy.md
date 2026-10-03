# Self-review: polynomial cumulant hierarchy

Date: 2026-10-03. This is self-review and exact regression testing, not independent-agent review or formal certification.

* The polynomial identity uses one centered target insertion. The generating ratio is the source derivative of a cumulant generating function, not the unnormalized source moment generating function. Gaussian noise cancels only in this ratio; it is still present in the derivative expectations and the polynomial Gram matrix.
* Ordered tensor indices and multi-index factorials agree: sum_{|alpha|=k} Gamma_alpha^2/alpha! equals ||Gamma_k||_F^2/k!. The checker uses both the moment convolution and exact polynomial Gaussian moments.
* The Gram lower bound follows from conditional Gaussian variance and Jensen, in that order. It controls all degree-at-most-d features together. A lower bound on each feature's variance separately would not suffice for regression.
* Every finite-degree inequality holds at every s>=0. The small-s assertion for the projection remainder is separate and fixed-volume only. Gaussian convolution makes the finite Gram matrix nonsingular, and the relative density lower bound is only used for finite-volume derivatives.
* The two-spin mixed repeated-index cumulant is obtained by one derivative in z_2 at z_2=0, giving d tanh z_1. Its factorial contribution includes all 2m placements of the remaining index. The nearest tanh poles justify the subsequence growth; no numerical extrapolation of coefficients is used.
* Divergence of the sum of cumulant upper bounds is not identified with divergence of the actual information series. Each finite bound remains correct even when the infinite majorant is useless.
* Two-coordinate resummation integrates against the independent fair-input channel reference measures. The actual output density 1+c delta_1 delta_2 is retained before squaring the posterior. Symmetry then changes the denominator to 1-c^2 delta_1^2 delta_2^2. Finite couplings imply c<1 for distinct sites; degeneracies with d=0 are harmless.
* The rejected sixth-cumulant path estimate is not in the theorem dependencies. The predecessor's upper Hessian bound does not resolve its missing fourth-Ursell monotonicity sign.

The exact checker covers 26 regressions on six priors/models (one non-Ising), 318 polynomial identities, 26 Gram PSD certificates, four leading remainder coefficients, 14 tanh identities and 36 BMS resummation/tail checks. The full information Taylor calculation and the finite-feature matrix inverse are separate implementations. No full critical spectral gap, volume-uniform mixed-cumulant bound, or all-order convergence is tested or claimed.
