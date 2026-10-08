# Root's independent review of the four-site source theorem

Reviewer: root, Ising 3.3.8. Date: 2026-10-08 UTC.

Reviewed in full: [source-hessian-batch-02.md](../work/source-hessian-batch-02.md), frozen SHA-256 480a5532eea41b4201d866937c6f82fe2cc82fdb531f066bc90038f5c74b7aef.

**Result: mathematical review passed within its explicitly restricted support and symmetry assumptions.** This is an independent algebraic reconstruction, not a rerun of the author's sampled cases or optimizer. The reviewer read the finite-check outputs to assess scope but did not treat their finite coverage as a proof of the parameter inequalities.

## Native marginal and covariance decomposition

The 24 transformations given by a coordinate permutation and an even number of coordinate sign reversals preserve the four displayed vertices and act faithfully. Their order equals that of the full permutation group on four objects, so the original cubic-symmetric free state gives precisely the needed exchangeable marginal. They need not preserve a particular choice of asymmetric finite approximating boxes; the stated symmetric-box prescription and its limiting state do preserve them. No new effective four-spin pair Hamiltonian is assumed.

GKS gives \(q\ge g^2\), and the zero-field fourth truncated inequality gives \(q\le3g^2\). Root reopened the cited Aizenman--Duminil-Copin v4 source and checked that these are the dimension-independent finite-graph current identities used before the four-dimensional asymptotic part of the paper. The fourth PSD input for exterior sources is the separately reviewed batch-01 DSS consequence; it is not deduced from the entrywise four-point inequality.

Writing \(Z=aH+U\), permutation symmetry makes the mixed longitudinal-transverse sixth term zero, and
\[
\mathbb E[U^2\mid H]=\|u\|^2(16-H^2)/12
\]
follows by summing the conditional two-spin correlations. This recovers the moment reduction in the manuscript directly.

## Raw sixth polynomial and lower bound

Using \(H^2,H^4\) or the three possible values of \(|H|\) gives independently
\[
V=4+12g,\quad m_4=40+192g+24q,\quad m_6=544+3072g+480q.
\]
The six-label partition formula with two \(U\) labels and four \(H\) labels, and \(\mathbb E UH=0\), reduces to
\[
\kappa_6(U,U,H,H,H,H)=
\frac{\|u\|^2}{12}(-m_6+7Vm_4-6V^3).
\]
Expanding its bracket gives
\[
96[2+23g+60g^2-108g^3+(2+21g)q].
\]
Both decompositions of \(P\) in the manuscript equal this polynomial divided by 96. The scalar sixth formula gives the displayed \(C_6\). Using the upper bound on \(q\) in \(C_6\) has the correct direction because its coefficient is negative. Using \(q-g^2\ge0\) in \(P\) gives \(P\ge2(1-g)\). Together with \(C_6\ge16V\), this proves the metric lower bound \(16\operatorname{Var}Z\).

At \(g=q=0\), the value is exactly \(16\sum_i z_i^2\), checking the claimed sharp constant under these hypotheses. At \(g=q=1\), the transverse variance and transverse expression vanish, while \(C_6=16\cdot4^6\), as required for four identical spins. These are algebraic boundary checks, not critical-model parameter fits.

## Normalized derivatives: independent numerators

Root differentiated the quotients along a transverse direction, retaining the second variance derivative \(2(1-g)\|u\|^2\). After multiplication by \(V^3/\|u\|^2\), the fourth quotient's second derivative has numerator
\[
64[1+5g-12g^2+3(1+g)q].
\]
This agrees with 64 times the nonnegative bracket in equation (21).

For the sixth quotient, the corresponding numerator after multiplication by \(V^4/\|u\|^2\) is
\[
192[8+96g+156g^2-720g^3+(40+240g+180g^2)q].
\]
This equals 192 times the bracket in equation (22): expanding its two terms cancels the fourth power of \(g\). Thus the positivity is a statement about the normalized quantity with the normalization terms included.

Permutation symmetry and degree-zero homogeneity prove stationarity and the vanishing radial Hessian. For \(g<1\), the explicit brackets are positive, which gives a strict local minimum on the fixed-sum source slice. It gives no monotonicity in the lattice separation \(R\).

## Arbitrary centered exterior direction

Root rederived equations (27)--(29) without symmetry assumptions on \(Z\). If
\(\bar B=\frac16\sum_{i<j}\mathbb E[Z^2\sigma_i\sigma_j]\) and \(\mathbb EZH=0\), direct expansion gives
\[
\kappa_6(Z,Z,H,H,H,H)
=24\operatorname{Cov}(Z^2,Q)+96(1+9g)(gA-\bar B).
\]
Since \(\sum_i s_i=0\), the fourth cumulant identity gives
\[
gA-\bar B=\bar D+\frac16\sum_i s_i^2.
\]
The pointwise parity/vacancy identity then changes the last display into
\[
64\operatorname{Cov}(Z^2,I_0)
+48(1+18g)\bar D+8(1+18g)\sum_i s_i^2.
\]
All coefficients match. The possibly negative vacancy covariance remains uncontrolled. Removing the covariance projection onto the quartet does not remove all mixed sixth terms of an arbitrary uncentered source, and the manuscript correctly keeps this limitation.

## Counterexample scope and a useful exclusion

For the six-body parity law, every proper subset is independent. In the direction \(Z=\eta_1-\eta_2\),
\(\operatorname{Cov}(Z^2,Q)=-2\varepsilon\) and \(\bar D=s_i=0\). Root therefore obtains \(-48\varepsilon\) independently. The asserted fourth matrices and all GKS subset comparisons follow directly from the empty/proper/full subset moment table.

The example is not a ferromagnetic pair model, even after adding hidden ferromagnetic spins and taking a visible marginal. One elementary reason, supplied in the investigator's follow-up and checked by root, is conditional FKG: fix the four marked spins with product \(-1\). The parity law then gives \(\operatorname{Cov}(\eta_1,\eta_2\mid\text{marks})=-\varepsilon\). In any ferromagnetic pair model the corresponding conditioning leaves a ferromagnetic system, possibly with signed external fields, whose covariance of these two visible spins is nonnegative. The original six-point pairing inequality also excludes the witness because every visible pair correlation is zero while the six-point function is positive.

These exclusions identify inputs absent from the example. They do not establish the desired vacancy-response domination. A subsequent separate targeted experiment, if recorded, must be assessed on its own hypotheses; it does not alter this reviewed theorem.

## Disposition

The frozen source theorem is accepted for the batch-02 report. Its numerical non-findings, Lee--Yang/Cayley exploration, and six-body example are preserved with their stated failure or obstruction roles. The original macroscopic signed-source Hessian and every physical-scale convergence obligation remain open.
