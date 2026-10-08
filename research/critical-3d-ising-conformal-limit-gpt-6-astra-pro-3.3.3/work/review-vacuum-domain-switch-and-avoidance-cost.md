# Independent review of the vacuum domain switch and avoidance cost

Ising 3.3.3. SC continuation, 2026-10-08 UTC. Reviewer: the separate
`transport_review` agent. The coordinating root is the author of the
manuscript and checker reviewed here. This reviewer did not develop
their proof or implementation and has not modified either frozen file.

**Verdict: PASS for the stated finite-graph results VS1–VS15, with
VS10–VS15 using the separately reviewed shared-current identities.**
The mixed-domain obstruction representation, coefficient positivity,
and explicitly declared auxiliary event-mass identities are correct.
There is no unresolved mathematical correction requested. The result
does not establish the comparison in VS15, a critical non-Gaussian
limit, uniqueness of a scaling limit, or conformal covariance.

## 1. Frozen objects and scope of this review

I read the complete manuscript, complete Python checker, complete JSON
report, and freeze manifest. I then executed the frozen checker myself
with a new output destination and compared that output byte for byte
with the frozen report. The argument audit below is distinct from that
finite replay.

The frozen inputs were read from
`/workspace/scratch/028fc82c1e64/averaged-transport-application/`.

| File | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| `vacuum-domain-switch-and-avoidance-cost.md` | 13555 | `4de5bda7931aa4f943e8812e5f7aaaad5ede873d1ea26444127e3cc7673d3ce8` | `c50b35e41943bee8d4f2a2dc6175dc308b01bc3b` |
| `check_vacuum_domain_switch.py` | 8518 | `d2dc7f5614ea39e5a85be939f2a35b6873f6fe66499bf18bef55862ec11c06fa` | `6cf1653eedda5791caaacbf4c3303b15abe98135` |
| `vacuum-domain-switch-checks.json` | 16458 | `f2c0f6144540e8fc2d1f587b2ceddb364dc44a4541bf3b008f1be1835efb63d7` | `0aa3063b384f39735606364e0b452ebbecb33dcb` |

The source-law application depends on the final, citation-corrected
version of `shared-current-avoidance-affinity.md`: 21613 bytes, SHA256
`8b85a05b6cff24a4d761ff90407b378e1bcc5ad4ce1d3c40348785e6073fa5cd`,
Git blob `bed1340885b5354cbc9d352d0eafa12940c9d95c`. I had separately
completed a full independent review and checker replay for that
manuscript before reviewing this companion. That review is
`review-shared-current-avoidance-affinity.md`; it distinguishes the
native and shared component records and gives a concrete counterexample
to their proposed identification as a conditional hazard.

The present review does not claim an independent audit of every earlier
unit or every theorem cited by the shared-current manuscript. VS7 has
a self-contained finite combinatorial proof. The use of its cost
function in VS10–VS15 depends precisely on the shared-current measure
identities, whose hypotheses are preserved here.

## 2. Definition and admissibility audit

The model assumptions are adequate: a finite zero-field ferromagnetic
graph with finite nonnegative edge couplings, free boundary, induced
vertex deletions, and individually labeled parallel edges. The current
partition function assigns value one to an isolated vertex or empty
graph. Its positivity permits every displayed partition ratio.

Fix disjoint sets S and T and put U = V \\ (S union T). In the left
product, the first current is vacuum on G and the second is vacuum on
U, extended by zero outside U. Their total N therefore has empty
boundary. The parity set q_S at U records the total multiplicity of
S–U edges. Because the second current vanishes there, it is also the
corresponding parity set of the first current; no hidden restriction
on an interior source current is being imposed.

The stated criterion for q_S to be realizable by a subset of labeled
copies in N_U is necessary and sufficient. Necessity is the even-degree
sum in each connected support component. For sufficiency, pair the
marked vertices within each component and take the symmetric difference
of connecting paths, selecting fixed representatives of parallel copies
where needed. Isolated vertices must be included: a marked isolated
vertex is an obstruction. This is exactly the criterion used by the
proof and checker.

The obstruction is a union of two well-defined tests depending only on
N and the fixed sets: a positive S–T edge, or failure of this parity
criterion in N_U. It neither refers to a partition ratio nor depends on
how N was split into its two colors. Applying the second test on the
overlap with the first, as the manuscript specifies, has no effect on
the union event.

## 3. Complete fixed-total switch

For every total multigraph N with nonempty boundary, neither partition
product has a valid coloring. Thus it is sufficient to compare totals
with empty boundary. For every such N the left coloring set is nonempty:
color all copies with the full-G color and leave the U color empty.
This also verifies that restricting the proof to totals occurring on
the left loses no total that could occur on the right.

At fixed even-boundary N, the manuscript's two obstruction cases are
exhaustive for the failure of a right coloring:

1. A positive S–T edge is allowed by neither right-hand domain. It
   forces the right coloring count to be zero.
2. If no such edge exists, every S-incident copy is forced to the
   G-with-T-deleted color and every T-incident copy to the other color.
   The restriction of the former color to U must have boundary q_S.
   Failure of the component parity criterion therefore makes the right
   coloring set empty.

If both tests fail, choose a copy subset F_N inside U with boundary
q_S, using a deterministic order depending only on N, S, and T. Let
D_S consist of all copies incident to S. Since there is no S–T edge
and N has empty boundary, D_S has even degree at S, zero incidence
at T, and boundary q_S at U. Consequently D_S symmetric-difference
F_N has empty boundary.

Switching the colors of exactly these copies preserves the parity
boundary of both colors. All S-incident copies move to their required
right-hand color; the T-incident copies remain in their required color;
the only other changes occur inside U, which belongs to both domains.
The operation is its own inverse because F_N is independent of the
starting coloring. It therefore gives a bijection between the two
coloring sets whenever the obstruction is absent. This establishes VS8
for every total, not just those represented in the checker fixtures.

The factorial normalization is correct. At fixed N, each labeled
coloring has the common factor

\[
 \prod_e \frac{J_e^{N_e}}{N_e!}.
\]

Grouping labeled colorings with first-color counts a_e produces
the factors \(\prod_e\binom{N_e}{a_e}\). Multiplying these factors
by the common weight gives exactly \(w_J(a)w_J(N-a)\). A copy on
an edge allowed by only one domain has a forced color and contributes
binomial factor one. No extra partition normalization or missing
factor of two occurs.

It follows that the coefficient of \(\prod_e J_e^{N_e}\) in the
difference VS1 is

\[
 \frac{|\mathcal L_N|\,\mathbf 1_{\mathcal O(N)}}
      {\prod_e N_e!}\ge0
\]

for even-boundary N, and zero otherwise. Finite-graph current sums
converge absolutely, so summing this coefficient identity gives VS7.
The multivariate Taylor-coefficient assertion follows from this direct
count; it does not rely on expanding a ratio or on a finite enumeration.

## 4. Degenerate cases and interpretation of h

Zero couplings cause no difficulty: their positive-count records have
zero weight, and all coloring identities already hold coefficientwise.
No connectedness hypothesis was used. Parallel edges are separate edge
variables and their labeled-copy treatment is unchanged.

If S is empty, q_S is empty and there is no obstruction. If T is
empty, q_S is the parity boundary of N_U and is automatically admissible
in its support. The determinant and event mass vanish in both cases.
This is compatible with the complete-set-pair fixture checks.

The stated self-loop extension is also valid with the usual two
incidences in parity. A loop in D_S contributes no boundary and can be
switched with the remaining copies. Equivalently, a loop at S or T
contributes the same factor to both partition products; a loop at U
contributes its square to both. These factors cancel in h. The proof
supports this extension, while the executable fixtures explicitly remain
loopless; I do not attribute a loop replay to them.

Dividing VS7 by the positive left product gives h as the probability
of the specified obstruction under the declared mixed vacuum law.
The right product is strictly positive for finite couplings, hence
\(0\le h<1\), including at zero coupling. This conclusion supplies
the needed partition inequality without an external ferromagnetic
inequality.

The manuscript correctly keeps the obstruction distinct from ordinary
positive connection. On a two-edge S–u–T path with both multiplicities
positive and even, the sets are connected, but there is no direct
S–T edge and q_S is empty; the obstruction does not occur. The new
probability must retain its parity condition.

## 5. Source-law application and auxiliary sampling

VS10 uses the same nonzero nonnegative weight vector and the same two
independently sampled ordered root pairs as the shared-current
manuscript. Repeated physical marks remain present. The native
avoidance measure nu_2 is the actual two-sourced-current record measure
restricted to disjoint components, with total mass \(1-\delta\).
The earlier identities give

\[
 \varepsilon=\int h\,d\nu_2,\qquad
 Q=\int h^2\,d\nu_2,\qquad
 A-\delta=2\varepsilon-Q.
\]

The scalar Q is explicitly distinguished from the probability law of
a sourced-plus-vacuum component. I found no change of source weight,
root order, diagonal convention, or event law in this substitution.

The construction of Xi is particularly important. It first samples
the original source experiment and retains only its nonmeeting records,
without normalization. Given the resulting actual sets S and T, it
then samples two independent mixed vacuum pairs on G and U. These are
four new currents, independent of the retained microrecord conditional
on its sets, and are auxiliary to the original two sourced currents.
The mass of Xi remains \(1-\delta\), not one.

Under each such conditional law the obstruction has probability h,
and the two obstruction indicators are conditionally independent.
The first event, their intersection, and their union thus have
conditional probabilities h, h squared, and 2h minus h squared.
Integration against the unnormalized retained measure gives all three
identities in VS12, with no missing factor \(1-\delta\).

These are identities of event masses under Xi. They are not a
record-preserving coupling with the original three-current extra event
or four-current meeting event. The manuscript explicitly says this.
In particular it does not reinstate the natural conditional-hazard
interpretation that fails because the native and shared first component
records differ. The triangle counterexample recorded in the separate
SC review is consistent with this auxiliary construction.

VS13 follows from \(0\le h\le1\) and Cauchy–Schwarz on the finite
measure nu_2. When \(\delta<1\), the denominator \(1-\delta\)
is positive. When \(\delta=1\), the measure is zero and the stated
separate branch \(\varepsilon=Q=0\), \(A=\rho=1\) is correct.

For the one-edge example with \(e^J=2\), a vacuum current has even
count and positive-count probability
\(1-1/\cosh J=1/5\). Multiplying by native avoidance mass 1/8
gives \(\varepsilon=1/40\) and \(Q=1/200\), hence
\(\rho=9/10\) and \(A=23/25\). These values agree with the
separately replayed SC experiment. They illustrate a positive
obstruction cost and do not disprove a graph-uniform averaged bound.

Finally, the equivalence in VS15 is algebraically exact for any fixed
K. The auxiliary event representation alone provides no estimate of
that event mass by \((K-1)\delta\). A bounded integrand under a
measure with mass tending to one need not have small mean as delta
tends to zero. The stated remaining quantitative gap is preserved.

## 6. Static checker audit

The complete Python source separates two computations with different
scopes. Its full current calculation groups each edge count into zero,
positive even, and odd classes. If \(e^J=a/b\), their weights after
multiplication by the common denominator \(2ab\) are
\(2ab\), \((a-b)^2\), and \(a^2-b^2\). These sum the respective
infinite count classes exactly. All tested events depend only on
support and parity, so this calculation has no current-count cutoff.

The code retains only vacuum parity records and computes every induced
partition sum using the same full-graph product of edge denominators.
A missing edge is constrained to its zero class. Consequently both
partition products and the direct obstruction mass carry the same
scaling factor. Their comparison is valid; it is not a comparison of
incompatibly normalized induced-graph partition functions.

The support table includes isolated vertices. Vertices outside U are
isolated when the table is applied to N_U and carry no q_S charge,
so retaining them is harmless. Odd parities add by XOR and supports
by union, as required for the nonnegative integer total current.
The code applies the direct S–T test first, then the component parity
test. It enumerates all ternary vertex assignments, thus all ordered
disjoint set pairs, including those with an empty set.

| Full current fixture | Vacuum classes | All disjoint set pairs | Direct mixed-current evaluations |
| --- | ---: | ---: | ---: |
| Single edge | 2 | 9 | 20 |
| Triangle | 9 | 27 | 369 |
| Nonuniform square | 17 | 81 | 2329 |
| Zero-edge disconnection | 2 | 27 | 60 |
| Total | — | 144 | 2778 |

For the separate coefficient calculation, the code restricts total
multiplicities to the reported finite ranges. It discards non-vacuum
totals, for which both counts vanish. It enumerates allowed second-color
counts in each domain and weights them with the product of binomial
coefficients. Because the total has empty boundary, checking the second
color's empty boundary also checks the first's. The direct S–T case
and the forced S- and T-incident colors match the proof. It verifies
the cardinality identity VS8 for each reported record.

| Bounded coloring fixture | Maximum total multiplicity per edge | Even-boundary totals | Total/set-pair records |
| --- | ---: | ---: | ---: |
| Single edge | 5 | 3 | 27 |
| Triangle | 3 | 16 | 432 |
| Square | 2 | 17 | 1377 |
| Total | — | 36 | 1836 |

The bounded checker compares the coloring counts; it does not implement
the particular deterministic path choice F_N. The general bijection was
audited in the proof. Both validation scopes are stated accurately in
the manuscript, code, and report. Neither computation exhausts arbitrary
graphs or proves all coefficients nonnegative by enumeration.

## 7. Independent execution and byte comparison

After checking the frozen input hashes I independently ran:

```text
uv run /workspace/scratch/028fc82c1e64/averaged-transport-application/check_vacuum_domain_switch.py --output /workspace/scratch/028fc82c1e64/shared-avoidance-review/vacuum-domain-switch-replay.json
```

The interpreter was Python 3.12.14. Execution started at
`2026-10-08T19:27:42.678948+00:00` and finished at
`2026-10-08T19:27:42.732069+00:00`, with exit code zero and empty
stderr. The stdout summary reported four full-current fixtures, three
bounded-coloring fixtures, 144 set pairs, 1836 coefficient records,
and all exact checks passed.

The new JSON was **byte-identical** to the frozen 16458-byte report,
with SHA256
`f2c0f6144540e8fc2d1f587b2ceddb364dc44a4541bf3b008f1be1835efb63d7`.
The separate execution record is
`vacuum-domain-switch-replay-record.json` in this review's scratch
directory. This is an actual independent replay, not acceptance of the
author's reported run or static inference that the code should pass.

## 8. Research status and limits of the verdict

This batch adds an explicit, positive mixed-domain vacuum representation
for a finite partition determinant and interprets the two avoidance cost
moments through a declared auxiliary experiment. The coefficientwise
statement is justified by the arbitrary-total coloring bijection. The
source-law consequences retain the hypotheses and record distinctions
of the separately reviewed SC manuscript.

No averaged bound of the obstruction cost by the fourth defect is paid.
The review does not infer an infinite-volume component law, a critical
capture estimate, pure-power normalization, a unique full scaling
sequence, or conformal Ward identities. The original three-dimensional
critical Ising non-Gaussian conformal scaling-limit problem remains
unresolved. This finite-result PASS has exactly that scope.
