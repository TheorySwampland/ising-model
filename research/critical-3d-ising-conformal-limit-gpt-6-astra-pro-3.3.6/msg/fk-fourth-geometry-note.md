# Development note: complete FK fourth geometry

Unit: Ising 3.3.6. Date: 2026-10-09. Developer: query-bridge contributor.

The complete proof is [fk-fourth-geometry.md](../work/fk-fourth-geometry.md), equations (FG1)–(FG25). This is new development after the B6 information sharpening. It is not an independent review of that development.

## What closed

Write \(V=\operatorname{Var}_{\mathcal B}\rho\), \(R=\mathbb E_{\mathcal B}\widehat r^2\), and \(h=\mathbb E_{\mathcal B}H\), with the original source normalizer \(C=\mathbb EX^2\). Conditional independent FK component spin signs give the two fourth-moment equations

\[
3(1+V)-2h=3-2\delta,
\qquad 1+V+2R-2h=1.
\]

Therefore

\[
\delta=R-V=h-\frac32V,
\qquad h=R+\frac12V.
\]

The positive geometric statistic has an exact original-source meaning: \(h\) is the expected squared source mass of the marked **containing FK component**, divided by \(C\), under the original source's augmented output. It is not the marked integer-current component's statistic.

Given the full allocation, the added conditional variances of \(\rho\) and \(\widehat r\) agree. Consequently the FK-edge refinement adds the same amount to the odd and even parts, leaving \(\delta\) unchanged. The sector fourth-deficit decomposition is

\[
D_{\rm sect}(q)=2\mathbb E(H\mid q)
 -3\operatorname{Var}(\rho\mid q)\ge0,
\qquad
\mathbb E D_{\rm sect}=2\delta+3\operatorname{Var}m.
\]

This identifies both payments rather than assigning the entire positive fourth cluster mass to the physical deficit.

## Concrete failed routes

If only FK edges are observed, color reversal makes the two source posterior densities identical. For every edge-only sub-observation \(\mathscr A\),

\[
1-\mathbb E(a_{\mathscr A}b_{\mathscr A})
=-\operatorname{Var}\bigl(\mathbb E(\rho\mid\mathscr A)\bigr)\le0.
\]

The one-edge graph at \(\tanh J=1/2\), with weight one on each endpoint, gives exactly \(-1/9\), while the original \(\delta=5/6\). This is an actual finite induced cubic graph and an unchanged positive source, not an abstract soft-source example.

If the complete allocation is revealed first, a subsequently revealed edge has a known color. It changes at most that color's source posterior. Hence every nondegenerate single-edge same-query response product is zero, and the expected source-deficit expression stays at \(\delta\). Adaptive complete disclosure of finite edge blocks has the same property. Lossy mixed-color Boolean queries are not covered by this product-history argument; no sign theorem for their remaining covariance is available here.

The exact new payment required by a full-FK variance bridge is

\[
\operatorname{Var}\rho\le K\delta
\quad\Longleftrightarrow\quad
h\le(1+3K/2)\delta.
\]

Neither a lower bound on \(h\) nor the nonnegativity of sector fourth deficits proves it. No such upper comparison was obtained. A possible interlaced allocation/edge mechanism remains open and would need its own sign or compensation estimate.

## Actual critical scope

The main proof does not transfer finite conditional independence through a weak limit. It applies the already reviewed FK boundary-disagreement coupling to arbitrary bounded functions of finitely many edges. The error is bounded by the probability that one of their endpoints reaches an inner boundary. First the outer box tends to the full lattice, then the inner box grows. Actual colored-FK nonpercolation removes the error. Allocation-cylinder tests and monotone class identify the full actual conditional FK kernel with the free kernel on the agreement graph, for almost every actual allocation.

This yields the product of the two color kernels required for the adaptive edge-history statement. It does not assert uniqueness on every deterministic allocation graph. The conditional fourth spin moments separately pass using complete typed root-cluster convergence and local physical spin tests.

Every statement first fixes a finite-support source. A fixed nonnegative \(\ell^1\) source is restored by the inherited uniform marked-mixture truncation and the deterministic bounds
\(\sum_D[W_D^k-(W_D^A)^k]\le W^k-W_A^k\), for \(k=2,4\). Varying the physical source scale comes only afterward. No uniform tail rate or macroscopic deficit is claimed.

## Parallel work and contribution boundaries

The energy-bridge contributor independently found the fourth-moment/equal-variance identities and the fixed-\(\Omega\) antiferromagnetic quotient law. The query-bridge contributor had independently reached that quotient law before learning of the parallel result. The quotient Hamiltonian and its signed covariance proof are developed in [fk-quotient-color-law.md](../work/fk-quotient-color-law.md), not duplicated as a theorem here.

The endpoint-bridge contributor independently proved the same full-allocation kernel completion and observation-order boundaries in [fk-edge-response.md](../work/fk-edge-response.md). The overlap is explicit: (FG16)–(FG19) with (ER19)–(ER21), and (FG20)–(FG24) with (ER13)–(ER17). Each common conclusion counts once. The endpoint manuscript's additional result is the legal-prefix GKS covariance formula for an actual edge bias and its information budget. The present manuscript's principal result is the complete fourth cluster-mass decomposition, sector payment and common conditional variance.

The root coordinator did not participate in developing this route and has now completed the [full nonparticipant review](fk-fourth-geometry-review.md), with result PASS for (FG1)–(FG25). Prior authorship of the finite boundary-coupling input is disclosed by the source links and does not substitute for auditing the new kernel completion. Neither companion manuscript was used as a new proof premise before its review.

No numerical scan or current cutoff was used, and the earlier tree-threshold experiments were not repeated. The complete source conventions, calculations and failure boundary are retained in the main manuscript for continuation.

## Final freeze

The reviewed mathematical freeze of the main manuscript is `ba51db997a3e01aac685328df4f37085cabd308bfe070385fee7317f9d56178f`. The only post-review changes were the requested “At this value” clarification for the one-edge specialization and the final review-status metadata. Its final canonical SHA256 is `baa67a46550faca34a948eddfaf6a7bb62f767fd0f41de4e92cdafc579005080`. This note and the main manuscript are frozen; subsequent research uses separate files.
