# Capacity and adaptive-observation attempt record, batch 08

Unit **Ising 3.3.8**. Branch author: **capacity08**.
Date: 2026-10-09 UTC. Joint mathematical author of the main query result:
**root**. This file is a provenance and failure record, not a nonauthor
review.

## 1. First reviewable object and task boundary

The first main-manuscript freeze is
[capacity-record-batch-08.md](../work/capacity-record-batch-08.md):

- 29,349 bytes / 688 LF;
- SHA256 `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b`;
- Git blob `eac5731fcb202449c40567d92f5c63c61cf6dfb1`.

It contains CR1--CR41. The first author pass corrected only the wording
of translated real centers and made the sufficient finite-query count
quantitative through an arbitrary factor
\(\omega_L\to\infty\), \(\omega_L=o(\chi_{\lfloor L\rfloor})\).
An attempted patch missed its expected line wrapping and made no change;
the targeted replacement then succeeded. These were author edits before
the freeze, not an independent review.

The complete root AGENTS.md and unit ENTRY.md, input/problem.md and
input/README.md were read first. AGENTS2.md was not read. The writable
scope is only this unit. The prescribed model is the infinite critical
free nearest-neighbor Ising state with the fixed reference normalizer;
other units and shared rules remain read-only.

Root assigned the initial HG/SP capacity direction. The main result
shifted to a lower bound for arbitrary adaptive finite observations after
the capacity-only route exposed a logical limitation. No existing file
was modified. No staging or commit was performed by this branch.

## 2. Initial periodic-capacity direction

The initial candidate was a harmonic reconstruction from
\(A_r=r\mathbb Z^3\), replacing HG07's plane grid by an actual periodic
point record. Its deterministic equation would be
\[
 u=0\text{ on }A_r,\qquad
 \mathscr L u=a\text{ off }A_r,\qquad
 R_{A_r}a=a-\mathscr L u,
 \qquad \mathscr L=6I-\mathrm{Adj}.
\]
The intended weights are first-hit probabilities for the auxiliary
lattice walk. A point trap on the discrete torus suggests a mean lifetime
of order \(r^3\), rather than a plane-grid lifetime of order \(r^2\).
For a side-\(r\) torus of \(n=r^3\) vertices and its zero-mean inverse
kernel \(g_r\), the candidate torsion identity is
\[
 q_r(x)=n[g_r(0)-g_r(x)],\qquad
 \mathscr L q_r=1\quad(x\ne0),\qquad q_r(0)=0.
\]
This uses the Laplacian convention above, not a random-walk time
normalization. Extending it periodically would aim to pay
\(\|u\|_2\lesssim r^3\|a\|_2\), an exact nested point-map composition,
and an HG-type covariance error \(O(r^3/\chi_L)\).

No complete periodic-trap manuscript, summability passage, or nonauthor
review was completed. The torsion identity is a concrete continuation
candidate, not an adopted theorem of this batch. The possible capacity
optimization would concern a deterministic Gaussian-domination majorant.
Even if optimal among source flows, it would not supply a necessary cost
for every nonlinear statistic of the same point spins. That is precisely
the limitation already respected by SP07. Continuing only that argument
would not settle the main information question.

A second contemplated geometry used line records, with the two-dimensional
point-hitting logarithm suggesting an \(r^2\log r\) cost. No full estimate
or comparison with the original nonlinear predictor was proved. It was
deprioritized once the adaptive original-model response route became
available.

## 3. The surviving query mechanism and authorship

Capacity08 independently considered sequential information from original
spins: conditioning on previous outcomes gives actual Ising pins; DSS
bounds the next covariance response, and finite energy prevents a
degenerate Bernoulli denominator. Root sent the same independently
developing mechanism, its exact two-source weighted chain budget, and
the requirement to use the actual first-source history law.

The completed result is the following original-state bound:
\[
 D(\nu_h\Vert\nu_k)\le
 \cosh^2(6\beta_c+\max(\|h\|_\infty,\|k\|_\infty))
 E_h\sum_{j\le\tau}
 \left[\sum_xG(x-Y_j)|h_x-k_x|\right]^2.
\]
The transcript includes independent randomization and selected sites,
and the algorithm cannot use the unknown source parameter. The main
proof explicitly pays finite mixed-sign pinning, the infinite free-state
passage, countable transcript likelihood convergence, and the
conditional-score martingale identity for Fisher information.

Root proposed a Gaussian positive-definiteness bound to control the
source response uniformly over query location. Capacity08 instead
completed the finite-block alternative used in CR19--CR23:

1. block decomposition and covariance Cauchy--Schwarz yield
   \(\chi_{kn}\le512 k^3\chi_n\);
2. the autocorrelation of a cube indicator majorizes its central box;
3. its convolution with \(G\) is the covariance of two translated
   original block sums, maximized in absolute value at zero shift;
4. a dyadic Schwartz envelope gives the uniform response
   \(C_s p_s(f)\chi_{\lfloor L\rfloor}\).

The Gaussian alternative remains valid as a candidate route, but it is
not an extra premise. The complete query proof and its original
finite-record consequence are joint work. Root's check is therefore a
coauthor check; response08 is assigned the separate nonauthor review.

At zero source the Fisher identity is the variance of the optimal
conditional predictor. It gives
\[
 E_0\operatorname{Var}(X_L(\psi)\mid T)
 \ge[1-C E_0\tau\,\chi_{\lfloor L\rfloor}/L^3]_+.
\]
The corresponding opposite-sign total-variation obstruction is proved
directly from the original source densities. It is not inferred from a
KL lower bound. The main manuscript also retains the square of the
actual physical source increment on a fixed scale-ratio interval.

## 4. Failed stronger claims and their precise boundary

### 4.1 Infinite record versus finite query count

An entire infinite periodic point record has infinitely many queried
spins. The count bound is then uninformative. The weighted chain formula
could still be useful if its full response-square sum were proved finite,
but no such summability estimate is available here for the relevant
nonnegative critical source. Thus CR28 is not a universal impossibility
theorem for all statistics of an infinite sparse record.

### 4.2 A fixed multiple is not an iff threshold

The lower bound excludes \(N=o(L^3/\chi_L)\). Existing SP07 gives a
construction using \(N=(L^3/\chi_L)\omega_L\), with
\(\omega_L\to\infty\), for compact probes. This brackets an observation
order. It does not prove that \(N/(L^3/\chi_L)\to\infty\) is necessary
for every algorithm, or that all records at a large fixed multiple work.
No step replaces an upper information budget by an equality.

### 4.3 A proposed relative-per-query budget fails at a last site

One tempting upgrade would multiply residual-variance costs by seeking,
uniformly over all histories,
\[
 \frac{\operatorname{Cov}(X_L,\sigma_y\mid\mathcal F)^2}
      {\operatorname{Var}(\sigma_y\mid\mathcal F)}
 \le C\frac{\chi_L}{L^3}\operatorname{Var}(X_L\mid\mathcal F).
\]
Such a statement is false without an additional restriction on the
histories. Take a compact source and reveal every nonzero-source spin
except one site \(y\), where its coefficient is nonzero. The residual
source is then that coefficient times \(\sigma_y\), plus a known
constant. Finite energy makes its conditional variance positive, and
querying \(y\) removes the entire residual variance. The left side
equals the unmultiplied variance on the right. Since the native
\(\chi_L/L^3\to0\) under the already adopted critical upper bound, the
claimed uniform inequality cannot hold with fixed \(C\).

The proved bound is an **absolute** response budget, not this relative
contraction. A version restricted to an initial low-cost range would
need a new original-model argument; it is not obtained by the current
martingale decomposition.

### 4.4 Small observed scale drift can be caused by loss of the mode

CR39--CR40 show that an undersampled record has small magnetic response
along a physical source path. CR30--CR33 simultaneously show that the
genuine opposite-sign critical modes remain distinguishable. Interpreting
the small record response as a physical fixed point would discard that
distinction. No amplitude selection follows from this information loss.

## 5. Local source identities and actual read scope

The following hashes were inspected as file metadata. “Complete” refers
to the mathematical text actually read, not to execution of its historical
checkers.

| Object | Read scope | SHA256 |
| --- | --- | --- |
| HG07 proof, 29,574 bytes / 757 LF | Complete | `59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61` |
| HG07 nonauthor review, 22,007 bytes / 445 LF | Complete | `c7c2903d8e8d23fda06909868b07a65f2adf64c0b125b5da06c056854cc6111f` |
| SP07 proof, 12,997 bytes / 338 LF | Complete | `ac86b491206b0530d899ff1cd9659d9c8f38b9557ac8476be3a8bf64d22a56fe` |
| SP07 nonauthor review, 9,197 bytes / 188 LF | Complete | `5331649b20d3b011363bc9c8773bb32cb58180c3f82b41557c78991469524fb6` |
| RE07 proof, 39,595 bytes / 957 LF | Lines 1--175, 386--506, 686--957 | `37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8` |
| RE07 nonauthor review, 24,297 bytes / 516 LF | Lines 1--107, 239--302, 374--516 | `f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea` |
| FB07 contribution, 6,223 bytes / 162 LF | Complete | `222dc67a68d7a0802f0865399e9284b97180c2bc42793471a85b1c5c18896679` |
| FB07 nonauthor review, 7,588 bytes / 169 LF | Complete | `fab1769edc384e9c1ac1025addcfec52b48a844139b0a392def5f9639e55103e` |
| amplitude-mechanism.md, 28,465 bytes / 589 LF | Search-selected source passages and reference lines 189--211 | `931682c864dfee878abd4d2662dac77ea8ea9c7e9cc772fe7eae9a8b6ae13951` |
| two-point-scale-response-batch-05.md, 27,503 bytes / 741 LF | Lines 1--220, for the unused Gaussian alternative | `fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab` |

HG is background to the initial capacity direction and SP's premise.
Only SP's already reviewed compact-source construction is used in CR41.
The new query bound does not depend on HG Gaussian domination, FK
geometry, or RE's conditional-grid factorization. The fixed original
normalizer comparison in CR24 is inherited; its entire older peer
ancestry was not repeatedly re-audited.

## 6. External primary sources and remote intake

The DSS primary PDF is
[arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3).
The model, field convention, Corollary 1.3 and its complete Section 3
deduction were read, as detailed in the main source paragraph. The full
Theorem 1.1 induction was not newly proved. No high-temperature mixing
input is used.

The relevant reconstruction precedent is
[Galicza--Pete, arXiv:2406.09232v2](https://arxiv.org/pdf/2406.09232v2).
Its actual read passages and limits are recorded in the main file.
The unversioned PDF returned v2; the v3 HTML request failed. Its sparse
sampling threshold is credited, not claimed as a new discovery.
Search results about inverse parameter learning, quantum Ising sampling,
neural reconstruction, Wikipedia, and Reddit were not mathematical
premises.

Root reported a remote intake at
`96ba7624f113684ccb593facf70e3261f019304d`, with this unit and AGENTS
unchanged. Root also supplied a prefix summary of unit 3.3.9
`work/cycle-scale.md`, blob
`c2b96eafc86eca0f32854a6834abc84174f35ee7`: the stated cycle constraint
concerns a graph after deleting edges. Capacity08 did not directly read
that peer file and does not adopt its theorem. Its distinction from
observing the unchanged original law was used only to avoid conflating
the two experiments.

## 7. Execution and next review

**New mathematical programs: zero. Old checker reruns: zero.**
Only source reads, analytic derivations, and `uv run python` file
identity/formatting operations were executed. No numerical critical temperature,
finite-graph enumeration, or simulation supplies an input.

After the CR first freeze is handed to response08, capacity08 is assigned
a complete nonauthor review of root's separate
`work/random-query-reconstruction-batch-08.md`. Capacity08's messages
before that review provided literature discovery and division of labor;
they did not contribute the new randomized reconstruction derivation.
The CR joint authorship and the forthcoming RQ reviewer role must be
kept separate. Any required changes, final hashes, and independent
acceptance will be recorded in their own review files and batch ledger.

## 8. Completed review handoff

At 2026-10-09 06:16 UTC, both review handoffs were complete.

Response08 supplied the complete nonauthor
[CR review](review-capacity-record-batch-08.md), **PASS with no
mathematical revision required**, binding the unchanged 29,349-byte /
688-LF main manuscript and SHA256 in Section 1. The review is 16,298
bytes / 289 LF, SHA256
f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f,
Git blob 7848229f62b5ce264f88ea64b69c49f6167654e7.
Capacity08 then read that review completely. It independently accepts
the original pinning passage, countable-history KL and Fisher identities,
uniform source response, finite-record nonlinear and law-recovery
obstructions, physical-source increment, and CR41's explicitly scoped
SP antecedent. It also checked the last-site failure in Section 4.3.

The review read this attempt record at its 12,638-byte / 246-LF version,
SHA256 737fa2c3d2b8fa5b2d974563d4ea6bd62690da8149cb4b4c00177df88a12cdb6,
Git blob 18b465ce5c7f1adb6670ce4203cf9881b1775e0e. The present addition
records completed reviews only; it changes no main proof, assumption,
failure argument, or previous source-read claim.

Capacity08 independently completed
[the RQ review](review-random-query-reconstruction-batch-08.md), **PASS
for RQ1--RQ31**, including root's later finite-binomial-noise addition.
The review is 16,833 bytes / 349 LF, SHA256
42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885,
Git blob 89774cf51d97af22068811a20d60e6d1f8289930. It binds root's
24,846-byte / 559-LF RQ manuscript, SHA256
9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652,
Git blob 121f51176169b4e4bd2b71b1672325723e89450c.

The RQ review's three requested clarifications define a positive sample
count, zero-probability ratio convention, and the native query-scale
wording. They are review requests, not coauthorship. Its all-parameter
entropy proof, exact risk/Fisher matrix, one-record Hilbert approximation,
physical source path, conditional binomial limit, scalar full-sequence
equivalence, and fourth-moment formula were all reconstructed analytically.
The reviewed RQ theorem is now a separately checked sufficient-observation
companion; it was not used as a premise of the frozen CR1--CR41.
