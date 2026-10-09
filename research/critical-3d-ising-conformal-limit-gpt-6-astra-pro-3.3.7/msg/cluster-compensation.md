# Cluster compensation handoff

Unit: Ising 3.3.7. Batch: 005. Author: cluster-compensation contributor.
Checkpoint date: 2026-10-09 UTC.

## Result

The complete original problem and resource boundaries were read. The new result is spatial sign-entropy control of ordinary one-replica FK compensation in the exact infinite critical free nearest-neighbor model on \(\mathbb Z^3\).

For the existing variance-normalized Gaussian source, with \(D_N=3-EY_N^4\), ordinary FK \(S_2=\sum_CW_C^2\), \(S_4=\sum_CW_C^4\), and \(r_{m,N}=E[S_2-\sum_{j\le m}W_{(j)}^2]\), the proposed theorems are:

- There are fixed \(K,N_0<\infty\), independent of real \(N\ge N_0\), such that
  \[
  6K D_N^{1/4}+2\sqrt2K\sqrt{r_{1,N}}
  \ge\sqrt{2/\pi}(2-\sqrt3).
  \]
- Hence \(E S_4\le3-\delta\) and \(\operatorname{Var}S_2\le2-\delta\) for one fixed \(\delta>0\), at every such real scale.
- For each fixed \(m\), some \(N_m<\infty,c_m>0\) satisfy \(D_N+r_{m,N}\ge c_m\) for all \(N\ge N_m\).
- For each fixed \(k\ge2\), both \(E S_2^k\) and \(E\sum_CW_C^{2k}\) have a uniform strict gap below \((2k-1)!!\).

The last two constants need not be uniform in \(m\) or \(k\). No \(D_N\ge c>0\) is proved. The result excludes the earlier Curie–Weiss single-cluster Gaussian cancellation mechanism from the prescribed spatial model. It still allows a countable family of positive cluster signs with nontrivial compensation.

## Proof mechanism

MMS plus the sliding-scale infrared bound give the all-scale correlation estimate
\[
E X_{n,0}X_{n,z}\le C\{L^{-1}+e^{-L^2/32}\},
\qquad |z|_\infty\ge Ln,
\]
for two actual unit-variance Gaussian translates. A fixed number of well-separated narrow probes lie beneath a fixed multiple of the broad \(a_N\) source, using Gaussian square completion and \(V_{Mn}/V_n\le C M^6\).

A direct Lee–Yang product argument proves
\[
|E|X|-\sqrt{2/\pi}\sqrt{EX^2}|
\le2[-\kappa_4(X)]^{1/4}.
\]
Raw fourth-deficit domination under a positive envelope follows from the entrywise Lebowitz sign. Two weakly correlated probes then have a positive absolute-value triangle gap if \(D_N\) is small. The selected largest FK cluster always contributes to both probes with the same sign; the remaining triangle gap costs at most \(2\sqrt2K\sqrt{r_{1,N}}\).

Pointwise cluster algebra gives
\[
r_{1,N}^2\le E R_{1,N}^2
\le E(S_2^2-S_4)=1-(E S_4+D_N)/3.
\]
This upgrades the dichotomy to the strict absolute ceilings.

For \(m\) selected clusters, choose \(p=m+2\) weakly correlated positive probes. A small \(D_N\) gives Gaussian limits for every positive linear combination. The marginal exponential envelope and a polynomial identity on the positive cone determine all mixed Gaussian moments, so the joint limit is Gaussian. Its positive-orthant probability is less than \(2^{-m}/2\) when the fixed correlations are sufficiently small. If the first \(m\) clusters exhausted the variance, their all-plus sign event would force orthant mass at least \(2^{-m}\). The discarded contribution is controlled in the actual unconditioned joint coloring law by \(L^2\) Markov; conditioning on the sign event does not reuse an unweighted variance.

## File identity

Current manuscript, after the limited source and notation amendments and the final PASS status/link:

| File | SHA-256 |
| --- | --- |
| work/cluster-compensation.md | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 |
| check/cluster_compensation.py | 81573e9ed6ea933b7082ff2e6c1d708aea6bea8764ddbf9368d45e77492a3776 |
| check/cluster_compensation.json | 08a489639e68f93b28ce96ffbdd1fa0da8885545f74be122716f0db84e56c6f1 |

The original mathematical freeze was 8b9a72f45ee44697109a354c013c5faa2378f73870ab52e80ee33235686f95f0. The change to the current hash is restricted to:

1. Defining the triangle random integrand \(\Delta\), so conditional expectation in CC21 is unambiguous.
2. Retaining the Gaussian-integrated additive factor in the source review of (5.34), in addition to the scale conversion in (5.35).
3. Linking and recording the completed exact checker.

No core inequality or theorem statement changed. The independently reviewed mathematical manuscript hash is 2c29a434912c8c001cf16782bb6e6c0a017f24568f4786f816daf52fce1fec2d; its only change to the final hash above is the first status line and the link to the review.

## Exact check

One run under uv passed. No old checker was invoked or repeated.

- 276 spin atoms.
- 972 distinct ordinary FK partitions.
- 20,478 conditional sign configurations.
- 18 positive-envelope fourth-deficit checks.
- 3,888 ranked-tail deterministic checks.
- 1,944 conditional triangle checks.
- 2,916 conditional higher-moment checks.
- Positive-cone union bounds for three masks and three selected-cluster counts on an edge, square and cube.

All numerical assertions use fractions.Fraction. Graph couplings are explicitly rational in \(\tanh J\); no value of \(\beta_c\) is simulated. The checker verifies finite dictionaries and inequality placement, while the infinite-volume spatial theorem is analytic.

## Source intake

Aizenman–Duminil-Copin, arXiv:1912.07973v4, primary PDF:
https://arxiv.org/pdf/1912.07973

Read sections:

- Section 5.1, Proposition 5.1: MMS including comparison (5.4).
- Section 5.2 critical-state passage, noting Fourier summability is only asserted below criticality.
- Section 5.3, Proposition 5.3 as the imported spectral-representation statement.
- Proposition 5.4 and its displayed proof; Corollary 5.5.
- Theorem 5.6, its complete displayed proof (5.24)–(5.35), and the critical continuity passage.
- Nearby x-space infrared formulas were inspected but are not copied as a pointwise outer-annulus inequality. CC9 is proved independently by averaging over the inner box allowed by MMS.

The exact imported statement is the sliding-scale susceptibility bound for \(d>2\) and \(\beta\le\beta_c\). The theorem's deeper reflection-positivity and transfer-matrix premises are imported rather than re-proved. No \(d\ge4\) triviality or random-current mixing theorem is used.

A source normalization issue was retained openly: integrating the additive \(C/\beta\) in (5.33) against the scale-\(\ell\) Gaussian yields \(C/(\beta\ell^d)\), and conversion of Fourier integrals to smeared susceptibilities contributes \(L^d/\ell^d\). Together they yield \(C(L/\ell)^2(\widetilde\chi_\ell+C/\beta)\), as required by the stated Theorem 5.6. The source's printed (5.34)–(5.35) drops these factors in the displayed transition. Root independently read the source and requested the precise two-factor audit now present in the manuscript.

Web retrieval refs available to root after its own open:
turn145view0, turn145view1; turn149view0, turn149view1, turn149view2;
turn150view0, turn150view1, turn150view2.
The screenshot endpoint returned only a text image marker; no visual verification of the printed page is claimed on the author's behalf.

## Own-unit dependencies

| File | SHA-256 | Scope used |
| --- | --- | --- |
| work/cluster-flow.md | 770364f508f81cadcc279067adcc7be0f45586884cf8a224fea912089c0c363b | Section 2 Lebowitz source domination; Section 3 Gaussian operator/convolution estimates; old counterexample only as a stopped route |
| work/cluster-stein.md | 740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a | Ordinary conditional coloring, variance debit, fixed-source infinite-state passage |
| work/zero-spectrum.md | 03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f | Equations (2)–(4), product and exact positive-source passage |
| work/scale-density.md | 09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1 | Shifted Gaussian bounds and \(\Xi(2N)\le8\Xi(N)\), no selected-scale theorem needed |
| work/mean-field-cancellation.md | f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4 | Failure benchmark, no asymptotic re-test |

No other unit was adopted as a premise. No shared file, old research file or README was edited.

## Candidate disposition

The initial operator-projection and merger candidates did not supply a strict original-model estimate. A critical Swendsen–Wang gap was not assumed, and the conditional variance identity alone was not mistaken for a new bound. The graph-uniform fourth-mass lower-comparison candidate remains rejected by the already reviewed Curie–Weiss example; the old degree-three tree test was not rerun.

The surviving mechanism is spatial sign entropy, with two explicit meanings: the triangle-gap proof excludes complete concentration in one conditional sign, and the positive-cone proof excludes exhaustion by any fixed number of signs on a Gaussian branch.

A stronger claim that this forces \(E S_4\to0\) is unsupported. Positive residual mass beyond every fixed rank does not preclude a random infinite mass sequence with a positive leading fourth mass. This is a recorded stopping boundary, not a counterexample to the original Ising claim.

## Review status

Root has read the full mathematical freeze and independently inspected the primary spatial input. Root gave formal PASS for CC5–CC7 and the higher-moment corollary in [cluster-compensation-review.md](cluster-compensation-review.md), SHA-256 b101045af1517bd892996ab17e9c09f35d7ad0f06ca139487f66ce3cd0db5c17, binding the reviewed mathematical hash 2c29a434912c8c001cf16782bb6e6c0a017f24568f4786f816daf52fce1fec2d. The author read the full review, then changed only the main manuscript's first status line and added its review link. The author does not certify an independent review of the author's own proof.

