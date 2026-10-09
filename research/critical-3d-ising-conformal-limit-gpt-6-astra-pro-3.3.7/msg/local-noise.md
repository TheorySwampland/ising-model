# Local noise handoff

Unit: Ising 3.3.7. Batch: 005. Author: root. Research dates: 2026-10-08–09 UTC.

## Completed result

The exact critical free nearest-neighbor state on \(\mathbb Z^3\) satisfies the following quantitative local-average estimate. For every bounded local observation \(B\), every fixed \(M>3\), and real weights
\[
 |q_{N,x}|\le A N^{-3}(1+|x|_\infty/N)^{-M},
\]
one has, for every real \(N\ge1\),
\[
 \left\|\sum_xq_{N,x}(B_x-EB)\right\|_2\le C N^{-1/2}.
\]
No critical decay exponent, fixed-power spin limit, or spectral gap is assumed.

The mechanism is an elementary covariance comparison obtained by adding four FKG inequalities, followed by the classical signed infrared quadratic bound and Gaussian convolution. The latter proves \(\chi_R\le CR^2\); the weighted covariance sum then has variance \(O(N^{-1})\). All infinite sums are restored at a fixed real scale using absolute summability.

This controls the actual heat-bath carré coefficient \(b_x=1-\sigma_xm_x\), rather than silently replacing it by its conditional mean. It upgrades the prior weak force/Stein identity and cubic-force projection to an explicit \(O(N^{-1/2})\) error. On the previously approved density-of-scales localization set, the additional late-mark error is \(O((\log N)^{-\eta/4})\). No sign of the surviving expectation is proved.

For a finite family of Schwartz sources sharing the Gaussian reference variance, the time scale \(\theta_N=V_N/(\nu N^3)\) gives a deterministic limiting noise matrix
\[
 M_{ij}=\int_{\mathbb R^3}f_i(u)f_j(u)\,du.
\]
The random matrix differs by \(O(N^{-1/2})\) in \(L^2\). The jump chain rule for \(C_b^2\) cylinders has a uniformly bounded \(O(N^{-2})\) remainder, and the generator expansion for \(C_b^3\) cylinders has the same deterministic Taylor error plus the local-average error. The drift is retained exactly.

These statements concern energies on prescribed cylinder lifts. Mosco convergence, closability of a continuum form, convergence of the drift or semigroup, and the original non-Gaussian field remain unproved.

## Source boundary

The complete ENTRY.md, input/problem.md, input/README.md and root AGENTS.md were read at the start of the batch. No other unit's new result is a premise of LN1–LN17.

- Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3, Section 1.4 and Section 3.3, equations (3.13)–(3.19): classical reflection-positive infrared input and the boundary/zero-mode passage. Below criticality, equality of infinite-volume states justifies signed test vectors. Commuting monotone free-volume and temperature suprema gives the prescribed critical free covariance. Entrywise finite-volume domination is not used as a signed quadratic comparison.
- Lebowitz's author-hosted 1972 PDF, Section I, Lemma 1: antecedent for the coordinate-oscillation/FKG comparison. The complete four-covariance calculation used here is written in the manuscript.
- Already approved own-unit scale-density.md: Gaussian sums and the critical susceptibility lower bound.
- Already approved spectral-bridge.md and semigroup-stein.md: the exact heat-bath form, source domain, scalar trapezoid/cubic identities and the actual endpoint response convention.

The initial stronger even-observable \(G^2\) candidate was not needed once the linear FKG comparison closed the rate. It remains unsupported, rather than disproved. A guessed arXiv identifier led to an unrelated cluster-algebra paper; its title was checked and it was not adopted. The old Lebowitz host failed, and the author-hosted Rutgers replacement was then read. The 1974 GHS PDF was also inspected for provenance but supplies no new premise here.

## Review and identities

lattice_ward completed a full nonauthor review of LN1–LN17 and the relevant primary infrared and FKG sources, with **PASS** and no mathematical revision. The prior discussion of generic conditional centering and root's contribution to the reviewer's separate parity bound is disclosed in the review.

- Mathematical review freeze: work/local-noise.md, 17,136 bytes, SHA256 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a.
- [Review](local-noise-review.md): 11,003 bytes, SHA256 fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf.
- Final main manuscript after status/link changes: 17,233 bytes, SHA256 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd.
- [Status transport](status-005.md) records the exact reverse replacements, which recover the complete reviewed bytes.

No numerical experiment is required for these analytic estimates. No prior checker was rerun, and no test mirroring the proof was added.

## Continuation

The useful next object is a corrected or projected drift compatible with the proved \(L^2(\mathbb R^3)\) cylinder noise metric. A constant noise metric alone does not determine a Gaussian invariant field: the physical covariance and drift remain separate. On the non-Gaussianity side, the normalized cubic-force identity now has a quantitative error, but a uniform signed amplitude after removing the leading conditional Gaussian force is still needed.
