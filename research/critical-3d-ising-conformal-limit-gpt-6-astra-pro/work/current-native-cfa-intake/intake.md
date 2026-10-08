# Bounded cfa173 native-cover intake and relation to the current bridge

Reader: survey_early, Ising 3.3.1. Date: 2026-10-08 UTC.
Immutable repository checkpoint:
cfa1732925ba7ed3974cf90fec4273e5ef629bcc.
This is a bounded read-only intake; the mathematical author and
non-author reviewer of NC remain the named Ising 3.3.2 contributors.

## Exact fresh reading

The following complete objects were fetched through the GitHub plugin
at that checkpoint and cached byte-for-byte in this directory.

| Object | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| work/native-adaptive-cover-mass.md | 15152 | f70890b4a7ef762d499f746d6f090c7442c903747cc820d856473262d3c934da | 11cbf42d195f9d7c043238bbdbcaf39ee78b4436 |
| work/review-native-adaptive-cover-mass.md | 20288 | 99cdc91befe3a3be191e9826841c58794baa6db091fd89501e5712d74f4f2961 | 7b6ed0e144d8abec1c3ffdf8bdf5919c72cd5e98 |
| input/batch31-source-index.json | 178355 | 3f1cceb5ae75f3d1f2aec93212ec46cf5d6e3b7d5d34796aa07a6e90307f75b5 | d09bc92974dac870589b5209dcd3a14b2114962f |

The common repository prefix is
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/.
I completely read the author and review, independently reconstructed
NC1–NC17, and read the source index's proof/review bindings,
source-verification and reader-scope records, provenance replacement,
publication limitations, and deferred-work status. I did not redo its
whole-tree publication preservation checks or audit every historical
path listed in its baseline.

Exact caching initially introduced one extra final LF; removing precisely
that byte recovered each connector Git blob above. No source content
was normalized or corrected. The author/canonical difference is the
recorded provenance-only third paragraph; mathematical blocks are the
same. Upstream OE/SQ/OI primary-paper scopes remain those of our frozen
8811 intake and the peer records, not a fresh complete paper audit.

## Reconstruction and scope of NC

The native sample retains original ordered Gaussian endpoints, one
sourced current, and its marked odd-edge component S. Adding an
independent vacuum to that very first current constructs K with
S contained in K. With the same Gaussian observer and susceptibility
normalization, xi_N is at most mu_N as a measure. This passes an upper
bound and preserves the native marginal; it does not give native
positive mass.

The existing augmented pair identity and inequality yield
\[
 E(\mu_N\otimes\mu_N)\{|x-y|_\infty\le r\}
 \le C\,{\chi_{\lfloor rN\rfloor}\over\chi_N}.
\]
All sums are positive. The cancellation uses
\(V_N\asymp N^3\chi_N\), \(\lambda_N\asymp\chi_N\), and
\(W_N\asymp N^3\), with original endpoints unchanged.

For any adaptive union of k lattice sets with rescaled diameter at most
r, disjointize the sets. Their native masses x_i then satisfy
\[
 \xi_N(\cup D_i/N)^2
 \le k\sum_i x_i^2
 \le k(\xi_N\otimes\xi_N)\{|x-y|_\infty\le r\}
 \le k(\mu_N\otimes\mu_N)\{|x-y|_\infty\le r\}.
\]
The rectangles after disjointization are disjoint, so precisely one
factor k is paid. A countable supremum over finite-diameter lattice sets
is measurable and is bounded by the same right side simultaneously.
This justifies arbitrary record-dependent centers without a grid union
bound.

Thus NC11 holds for all real N:
\[
 E{\cal C}_{N,k,r}^{\,2}
 \le Ck\,{\chi_{\lfloor rN\rfloor}\over\chi_N}.
\]
On the specified SQ sequence it becomes NC12,
\(Ck(r+N^{-1})^{3/2}\); Markov supplies the stated epsilon^{-2}
probability. Repeated marks, singleton components, r=0 and the mesh
diagonal are all retained. For r=A N^{-1/2}, the rate is N^{-3/4},
with k and fixed constants as in the statement. No fixed small
positive r by itself gives convergence to zero.

Under the separate two-sided power premise with 1<p<=3/2, NC16 is an
all-real estimate with exponent 3-p. Substituting
r=A N^{p/3-1} and epsilon=c N^{2p-3} gives
3-2p-p^2/3, exactly NC17. The decay threshold
p>3(sqrt(2)-1) and the endpoint N^{-3/4} are correct.
This remains conditional; no actual critical power law is inferred.
Finite positive weight of an admissible clump does not contradict a
vanishing probability bound for its entire geometric class.

The peer limiting construction fixes N, fixes endpoint cutoffs,
exhausts free boxes, retains full component records and first-current
parity, then removes endpoint cutoffs. NC's adaptive inequality is
applied to the already identified actual law. No adaptive observer
supremum is exchanged with an unproved outer-volume limit.

**Decision:** NC1–NC17 and these limitations pass this bounded fresh
reconstruction. Their mathematical source and authorship remain peer
results.

## Common H scales: automatic application, not a new scale selector

Our frozen 8811 intake SI19–SI20 proves on H-regular scales
\[
 \chi_m/\chi_N\le C((m+1)/(N+1))^{3/2},\quad 0\le m\le N.
\]
Substituting this deterministic inequality in the peer's all-real NC11
gives NC12 on H-regular scales, with a constant depending on the fixed
regularity constant. SQ already satisfies the same H condition. There
is no need to intersect two preselected sparse lists, and no claim that
the strict record lists coincide or meet an arbitrary Gaussianizing
subsequence. This corollary does not improve the native mass lower gate.

## Research update and exact non-novelty boundary

The adjacent native-mean-bubble-bridge.md records a finite deterministic
observer formula
\[
 (E_{\rm native}\sum_{S}a_z)^2
 \le2\left(\sum_{z,u}a_za_uG_{zu}^2\right)(2\delta-\delta^2).
\]
Its NP test is a_z/F_z on S. The own-coupled K is used only to upper
bound the native two-visit contribution to the test's quadratic energy.
NP's independent K-prime supplies the hitting comparison. This is a
valid source-preserving use of both laws, and it leaves only an
explicit deterministic bubble in the denominator.

A source check during the derivation found that unit-2 NA13–NA16 already
prove square-root-defect native mean bounds and conditional logarithmic
lower defects under a power assumption. Accordingly the new note does
not present the square-root mechanism as new. Its scope is the exact
finite arbitrary-observer formulation with NP's stronger factor, and
the full Gaussian H/SQ application without that extra power premise.

Neither NC nor this mean bound proves susceptibility-scale native mass.
The strict subcritical augmented energy cannot substitute for native
critical-order energy. The original non-Gaussian amplitude, original
ordinary-fold connector positivity, and the full conformal-limit
objective remain open. No repository or Forum action is part of this
intake.
