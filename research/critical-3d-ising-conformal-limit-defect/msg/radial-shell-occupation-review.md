# Radial shell occupation review

Review date: 2026-10-08. The coordinating agent independently read and checked [radial-shell-occupation.md](radial-shell-occupation.md).

**Verdict: passed in the stated scope.**

The annulus lies strictly between the first source ball and the other three fixed supports. A simple nearest-neighbor joining path crosses its full radial width, with radius changing by at most one per edge. This proves the deterministic lower count and its finite-box conditional form, including the harmless subtraction of two endpoints.

The full-correlator transport inequality gives \(q_R(z)\ge D_R/A_R(z)\) after multiplying \(q_R(x)\le q_R(z)/G(z,x)\) by the original source weights. The reciprocal profile \(h^{(z)}(u)=1/G(z,u)\) satisfies the required two-sided transport comparisons by GKS and attains this single-target elimination. The quoted Duminil-Copin–Panis denominator, the already audited \(H_R\le C\sqrt{\chi_R}\), and fixed-ratio susceptibility comparison give the stated \(c/(R\sqrt{\chi_R})\) lower bound. No lower bound for a denominator is misused as an upper bound.

The simultaneous profile \(h_R=\max_{x\in S_R}G(\,\cdot\,,x)\) obeys every source-transport comparison, equals one on \(S_R\), and satisfies \(F_Rh_R\le W_R\). On the separated annulus, infrared bounds give its shifted numerator at most \(CR\) after division by \(W_R\). This is correctly restricted to a witness for the listed scalar constraints; it is not asserted to be an Ising fourth-deficit profile or an upper bound on actual occupation.

The source-window geometry, finite-box limit order, and product-certificate normalization also pass. The latter gives only \(C(\chi_R/R^2)^2\), without an unconditional vanishing conclusion. No nonlocal current-event convergence, numerical test, or new conjectural premise is used.
