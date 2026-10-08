# Independent review of the critical free passage for shared currents

Ising 3.3.3. Reviewed 2026-10-08 UTC by `transport_review`.
The CP author is `new_unit_intake`, following the coordinating root's
proposal to use positive local probabilities for fixed holes. Neither
contributor is an independent reviewer of CP. This reviewer did not
develop the CP proof and did not modify any frozen object. The earlier
independent SC and VS reviews were also written by this reviewer; that
does not make this reviewer an author of those inputs or of CP.

**Verdict: PASS for CP1–CP29 and the complete stated limiting argument,
under the explicitly adopted FE and finite SC/VS inputs.** CP27–CP29
correctly pass the credited finite prediction inequalities. The final
use of the critical SPC8 interface remains conditional on that adopted
interface and its actual set containment. No mathematical correction is
required. This establishes the specified fixed-source and fixed-real-scale
critical free laws and identities, not the remaining uniform obstruction
budget or the original non-Gaussian conformal scaling-limit theorem.

## 1. Exact review subject and work performed

I read the complete 357-raw-LF CP manuscript, including all 29 displayed
equations and every limiting and scope paragraph. I also read the full
source-scope manifest, full verifier code, full identity report, freeze
manifest, and review request. I independently recomputed all six frozen
object identities and all twelve decoded source-string identities. The
archived originals used for SC, VS, FE, its review, and SPC were also
compared with their available original local files; all were equal.

The main subject is `shared-current-critical-passage.md`: **24483 bytes,
357 LF, 0 CR**, SHA256
`7cc1c0daf0d10ae92f1d7f7c81aa919d5b725d2aa190b06f25f115f61c0f1dc6`,
Git blob `9fa22f21e2fecd78e2dbb312597f8c32aefb50ee`.
Its source directory is
`/workspace/scratch/028fc82c1e64/averaged-transport-application/critical-passage/`.

This review is an argument audit. The supplied Python program checks
text identities and equation labels only. I read it as data and performed
my own identity recomputation; I did not execute its write to the frozen
report. There is no mathematical numerical test or formal proof-assistant
run for CP. The earlier SC and VS exact finite-current replays retain
their earlier, separately documented scope.

## 2. FE really covers the required two sourced colors

I read the complete adopted FE proof and its existing independent review.
FE1–FE18 explicitly allow arbitrary fixed finite even source sets A and B,
including both nonempty. The statement is for the original ordered
product of the two current laws. It is not restricted to one sourced
current plus one vacuum, and its comparison construction does not replace
the limiting law by the comparison coupling.

The source reduction in FE is valid: toggle fixed finite paths in each
vacuum parity graph, include the corresponding bounded Radon–Nikodym
density, and use the same independent positive-even support decoration.
The sourced union is contained in the vacuum union with finitely many
fixed path edges added. A root can then reach the exterior only through
one of finitely many vacuum components meeting the paths or marks. The
density factors may grow exponentially in those path lengths. CP fixes
the paths and marks before using the resulting tail, as required.

I checked the specifically used reflected/free-graph ancestor ranges.
The reflected comparison retains the diagonal root x=y, where the two
currents are both vacuum. Its averaged partition-polynomial inequality
and Cauchy–Schwarz give the reflected screen. Exterior-edge addition
decreases the avoidance partition ratios, giving the correct direction
for comparison with a common torus. The adopted critical-state and
pointwise infrared inputs then give the fixed-root tail used in FE.
These source arguments are not a theorem about three independent currents.

FE15 gives the full integer-count mass on any fixed finite edge set by
a finite-spin observable with a uniformly positive source denominator.
FE16 controls its first moments. Thus no integer mass is lost, and the
finite-dimensional convergence is total variation on a countable space,
not merely convergence of binary support. This is exactly the stronger
local input CP uses.

In CP1 the first marginal therefore uses FE with (A, empty), and the
second uses FE with (A, B). The two marginals share n_1. The sum of their
escape probabilities in CP2 is valid without independence. No component
of the sum of all three currents is used in this estimate.

## 3. Complete joint records and the original source average

CP's shared record contains the physical marks, both component sets, the
n_1 and n_2 integer counts inside the first set, and the n_1 and n_3
counts inside the second. The shared counts agree on overlapping edges.
At a component boundary only the two participating colors must vanish.
The definition correctly leaves the unused third color unrestricted.

At fixed localization radius, the first-exit events are determined by
the finite set of edges touching the cube. On their complement, the same
finite counts determine the full colored record. Finite products of the
local current laws and data processing therefore give total variation of
the cemetery-truncated record. Passing the escape bound at fixed radius,
then increasing the radius, proves almost-sure finiteness and CP3. The
argument also covers the two-root native experiment and the two independent
augmented records used for the four-current comparison. It does not claim
total variation of an entire infinite current configuration.

For fixed finite source support, the ordered pair mixture has finitely
many atoms. The denominator V_N is bounded below by the positive diagonal
sum of the squared source weights. Finite-spin convergence passes every
pair weight. Taking the corresponding mixtures preserves record total
variation, including repeated physical marks when their parity sources
cancel. The current kernel is the original one in each experiment.

Consequently q_N and all three avoidance submeasures converge separately
in the countable record space. Restriction to disjoint component records
is restriction of a measure, not normalization by the probability of
avoidance. Its lost mass is the appropriate meeting probability. Finite
spin moments and the actual two-sourced record limit identify the physical
defect in CP5. CP6 follows in the same three-current law because a belongs
to S, so a in T implies S meets T. Subtracting this contained event gives
the actual extra-intersection event, with its original source average.

The native and shared first component coordinates remain distinct. CP
does not interpret their common set-label density as the natural extra
event's conditional probability given an unchanged native record.

## 4. Fixed-hole probabilities and the direction of the ratio

For a fixed finite K, closing all edges touching K leaves the punctured
graph and isolated vertices in K. Each isolated vertex contributes one
to the vacuum current partition function. With spin partition functions
divided by the power of two for their vertex counts, this gives exactly

\[
 p_N(K)=\frac{Z^0_{H_N\setminus K}}{Z^0_{H_N}}
       =\mu_N\left(\exp[-J\sum_{e\in F_K}\sigma_e]\right).
\]

In particular there is no additional factor depending on |K|. The
exponential is bounded below pointwise by exp(-J|F_K|), uniformly over
the containing outer boxes. Its expectation is at most one because it
equals a current probability. The observable involves finitely many
spins, and the current event involves finitely many full counts, so both
constructions have the same strictly positive limit p(K).

The ratio orientation in CP10 is correct:

\[
 r_N(S,T)=\frac{p_N(S\cup T)}{p_N(S)p_N(T)}.
\]

The finite SC/VS inequality gives r_N at least one. The local lower
bounds for the two denominator probabilities keep its fixed-set limit
finite, and p(S union T) is positive as well. Thus the pointwise bounded
cost h=1-1/r lies in [0,1). The displayed bound depends on the actual
fixed sets and is not claimed uniform under the source average.

## 5. All three avoidance measures, cost moments, and affinity

The internal B_w(S) involves only a finite induced graph. At fixed
nonempty finite disjoint S,T, the finite SC factorizations, source
variance convergence, and the local p_N limits give all four formulas
in CP12 with the stated powers and denominators. Because their laws
were first constructed by record convergence, their sums have the full
asserted masses. There is no omitted mass on infinite components.

Their atomwise ratios consequently give CP13. Summing r squared against
nu_4 is valid because its atomwise product is the already constructed
finite measure nu_2. The first-power product is similarly nu_3. The proof
does not apply dominated convergence to a varying unbounded density.

CP14 instead uses a uniformly bounded integrand and dominated convergence
against the fixed limiting finite measure. This applies to h_N, its
square, and 2h_N minus its square, proving the three cost identities in
CP15. For a fixed atom not yet contained in an early outer box, assigning
the integrand value zero supplies a harmless bounded extension; every
such atom is eventually contained in the exhaustion. This makes the
common countable-space formulation precise without any extra hypothesis.

The square-root inequality and Cauchy–Schwarz give CP16 with the stated
constants for subprobabilities. Hence the unnormalized affinity passes.
If delta is below one, some finite-set atom of nu_2 has positive mass.
The finite positive value of r at that atom forces positive nu_4 mass,
so A is also below one. Both normalizing denominators are then bounded
away from zero along the sufficiently late sequence. The normalized
affinity and Cauchy–Schwarz bounds in CP17 follow.

If delta equals one, nu_2 has zero mass and is zero at every atom.
The common atomwise support forces nu_3 and nu_4 to vanish as well.
Thus A=rho=1 and both cost moments are zero. The manuscript treats this
case separately and does not divide by a vanishing avoidance mass.

## 6. The literal punctured-vacuum obstruction event

At finite volume the punctured vacuum is exactly the original vacuum
conditioned to vanish on F_K. For a fixed finite edge observation, adding
F_K to the observation and using the positive uniform lower bound for
the conditioning event passes this conditional distribution in total
variation. CP19 therefore defines the actual punctured free limit by
positive-probability conditioning. It concerns this declared vacuum law;
it does not replace an arbitrary residual sourced-current denominator.

The mixed pair is two independent full vacua conditioned on E_K in the
second color. Under that conditioning, its probability of an escape is
at most the unconditioned two-vacuum escape probability divided by p_N(K).
FE for the finite marked set W gives CP20. Restricted components in U
are contained in the full components, so the same bound suffices for
the components needed by the obstruction test.

The event-bearing record is adequate and complete for that test. It
contains all counts touching the hole and the full restricted two-colored
components meeting its exterior neighbors. The direct S–T edge test is
determined by the former. Every q_S vertex belongs to the finite neighbor
set, so only the recorded restricted components can have odd q_S parity.
An isolated neighbor must be retained, as it is in the manuscript.
Every other component has zero q_S charge and cannot affect admissibility.

Conditioned finite-count convergence and the escape bound give total
variation of this record. All relevant limiting components are finite,
so the finite parity feasibility criterion applies directly. This proves
CP21–CP22 for the actual VS obstruction. It is not an identification with
ordinary positive connection, nor an assertion about a parity construction
on an infinite component.

For Xi, the native two-sourced avoidance record is retained without
renormalization. Conditional on its actual finite sets, two independent
mixed vacuum pairs are sampled. The index set is countable, every
conditioning probability is positive, and this is a measurable probability
kernel. Xi has total mass 1-delta.

CP23 correctly passes such kernels by dominated convergence against
the fixed base measure, using the universal bound two on the L1 distance
between probability kernels. It only needs pointwise fixed-record
convergence; no bound uniform in a growing random hole is used. Taking
two conditionally independent copies preserves kernel convergence.
Thus the augmented finite records and both indicators pass, and the
first, intersection, and union masses in CP24 are exactly epsilon_C,
the square remainder, and A-delta. No global total variation or finiteness
of the union of all four added currents is needed.

## 7. Full summable sources and every fixed real Gaussian scale

The source cutoff is removed only after construction of the infinite
fixed-mark kernels. Nonnegative summable weights give a finite positive
variance, and their cutoffs increase that variance to its full value.
The cutoff ordered-pair law is exactly the full law conditioned on both
marks lying in the source box. If alpha=V_M/V, its total variation error
is 1-alpha. For two independently selected pairs the conditioned event
has probability alpha squared, giving precisely 1-alpha squared in
CP25. This is not an assertion that the shared components are independent.

The conditional three-current kernel retains the same n_1 in both
component maps and is independent of the source cutoff. Data processing
therefore supplies the stated record convergence. Every fixed-mark
component is finite almost surely, and a countable mixture preserves
that fact without a source-uniform escape constant. The auxiliary Xi
kernels likewise do not depend on the cutoff once the base record is
specified, so their passage follows under the same source law.

The deterministic target error is bounded by the L1 source tail. Factoring
the differences of squares and fourth powers gives CP26 with coefficients
2 and 4 and the displayed powers of the total source mass. Thus the
probabilistic defect equals the full physical moment defect in the limit.
For each finite S, its internal B weight stabilizes when the cutoff
contains S, which also verifies the full-source version of CP12. The
affinity argument and the zero-mass branch remain unchanged.

The Gaussian profile is summable for every fixed real R>0. None of the
argument requires integer R, a bound uniform in R, or an exchange of
the source cutoff, outer volume, and later scale limits. The conclusion
is genuinely for the complete fixed-scale source under the prescribed
critical free state.

## 8. Independent-spin prediction and the conditional SPC use

The spin sample for prediction is independent of the current geometry.
For fixed finite source and observed set, CP27 is exactly the finite
atom formula for the second moment of the conditional expectation.
At degree at most six, the single-site finite-energy bound is at least
(1+exp(12J)) inverse, regardless of the other spins. Successive
conditioning therefore bounds every pin atom below by its stated power.
The same strictly positive lower bound survives the spin limit.

Thus every numerator and denominator in CP27 converges and no pin
probability is divided through zero. Conditional expectation is an L2
contraction, so the normalized quantity is between zero and one. The
already established component-law total variation and CP14 pass its
average. For the full-source limit, contraction gives CP28 uniformly
over all finite observed sets. Combining this bound with the single-pair
part of CP25 and the positive limiting variance passes the normalized
average prediction.

The credited finite hard-pin upper bound and deletion/DSS lower bound
therefore give CP29 in the actual critical source law. This paragraph
does not purport to prove those finite inequalities anew. I had checked
their required scope in the earlier SC review and reread SC's application
section for the present passage.

The final SPC statement is correctly conditional on the adopted critical
SPC8 theorem and the original-law containment of the actual stopping core
in the complete component. Projection monotonicity then gives the bound
on the actual core's original-spin prediction, and substitution yields
SC29. CP does not re-prove the stopping algorithm or replace its active
pool by a complete component to assert a positive capacity floor.

## 9. Direct source reading and attribution

The following are my actual semantic reading scopes. A complete decoded
source string was retained and hashed for all twelve entries; this does
not enlarge the scopes in this table. Source identities are independently
recorded in `critical-passage-identity-comparison.json`.

| Source | Actual reading scope for this audit |
| --- | --- |
| FE | Complete adopted proof, raw LF 1–215, including FE1–FE18 and adoption record |
| FE review | Complete existing review, raw LF 1–139; evidence of its historical audit, not a new vote |
| Reflected-current screen (RCS) | Raw LF 1–247, complete finite reflection, diagonal case, common torus, and critical-state passage through (18) |
| White-source occupation (WS) | Raw LF 88–143, complete free-graph screen section (7)–(11) |
| Unit 2 native pairing (U2NP) | Raw LF 226–286, complete critical passage and its scope/provenance conclusion |
| Single-stop prediction budget (SP) | Raw LF 1–64 and 249–278, setup and complete fixed-source/full-Gaussian passage section |
| Native prediction kernel (NP) | Raw LF 1–80 and 458–532, setup and complete finite-to-full-source passage, including the explicit two-sourced-current statement |
| Selected-vacuum swap (SV) | Raw LF 377–398 and 440–448, fixed-local parity construction SV34 and declared source boundaries |
| SPC | Newly read raw LF 1–50 and 206–244; its finite interface and containment had already been read for the SC review |
| SPC source audit | Complete raw LF 1–98 as a provenance record; unrelated peer-intake summaries are not CP premises |
| SC | Complete frozen v2 previously independently reviewed; application and scope section reread for CP27–CP29 |
| VS | Complete frozen proof previously independently reviewed, including the event and auxiliary law used here |

The original HP text was also fully read during the SC review; its
finite identity and comparison were not inferred merely from the FE
review's account. This CP audit does not claim a fresh complete reading
of the stopping algorithm, NP's finite kernel derivation, or all papers
behind critical continuity and infrared bounds.

I directly opened [ADC, arXiv:1912.07973v4, Section 3.2](https://arxiv.org/html/1912.07973v4#S3.SS2)
and read its current conventions, footnote 3, and the passage around
(3.8)–(3.14), especially renderer lines 331–353. The footnote explicitly
covers two finite-source currents at and below criticality. This verifies
the prior-result attribution; the four-dimensional Gaussian limit is
not an input in dimension three. I did not perform a complete audit of
that primary paper or of the critical-continuity proof it cites.

SP already describes positive-probability fixed-edge vacuum conditioning.
NP explicitly applies the finite parity transformation to two independent
fixed-source currents. SPC already uses the sum of two pair-component
escape probabilities. CP credits these antecedents and supplies the
specific shared colored record, fixed-hole ratios, countable measure
passage, and VS event construction for the present finite formulas.
I found no literature-wide priority claim or inflation of source-reading
scope in the manuscript.

The SC and VS source strings in this packet preserve their original
frozen bytes, including the documented one and three CR bytes. The
separate `review-shared-current-canonical-typography.md` verifies their
exact four-token mapping to canonical typography. CP remains bound to
the raw originals and does not backfill a new identity into the old
reviews. Those typographic tokens do not change the inputs used here.

## 10. Remaining research boundary

The reviewed result resolves the stated passage for the actual critical
free component laws, their three avoidance submeasures, affinity and
bounded cost moments, and the declared vacuum obstruction experiment at
each fixed summable source. It preserves the required order of limits
and the physical ordered source average. It does not introduce an
infinite-volume unnormalized partition determinant or Taylor series.

It gives no estimate making the averaged obstruction cost of order the
fourth defect uniformly as the source scale grows. A bounded integrand
under an avoidance measure with mass approaching one does not provide
that estimate. The actual stopped-pool capacity, a positive critical
fourth-defect floor, pure-power normalization, a unique full scaling
sequence, non-Gaussian field convergence, and complete conformal
covariance remain unproved. CP's final scope statements accurately
retain these obligations of the original problem.

The PASS above is for this new complete limiting argument under its
declared premises. It is not a new independent-review vote for each
ancestor and does not promote metadata checks into mathematical evidence.

## 11. Frozen packet and source identities

All six entries in the author freeze were independently rehashed.

| Frozen file | Bytes | Raw LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `shared-current-critical-passage.md` | 24483 | 357 | `7cc1c0daf0d10ae92f1d7f7c81aa919d5b725d2aa190b06f25f115f61c0f1dc6` | `9fa22f21e2fecd78e2dbb312597f8c32aefb50ee` |
| `source-read-scope.json` | 19874 | 421 | `96c3aa6b3bb1dff6a3f1ca714bd769d4f8125bf3c35c66348e587eb874062f8b` | `15df73139325b4082ae0a52c663a84f4c3c2ff8e` |
| `source-strings.json` | 271874 | 363 | `70fec925ead4de0f663d8ddadd1b7db08df8df8d71145b720f1b4810d786d116` | `418bedabcda4c7f285962c93a14f82a19e173cc3` |
| `verify-source-identities.py` | 2643 | 68 | `a6094cc1869d0cb1cba4b9f85f21f493249a0f3a16900551659d1b90a6e27729` | `586bdf9608999f6d3002080e70a0adf2bc8ee531` |
| `identity-verification.json` | 5124 | 181 | `a1a925c827da9f6bc5b89f1419a7fc37c962c6ef8433b4cca8c881c6b9e9f1ff` | `d83313c6c8e060b7b384eb77cf88d5074c24b105` |
| `review-request.md` | 4684 | 24 | `7018b359b77eb9cbb5857a31628c72bc95c35b65b2ba03a92621b441b2c8e91c` | `9a90ab0ee4e8f27022209588bb780c4065a47b0b` |

The exact source-string identities below bind the reading-scope table in
Section 9. Complete string verification is distinguished there from
full or partial semantic reading.

| Source ID | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| RCS | 17037 | `89dcf6283611897d9788d750b5710130e7e4091899977825312f60a5c4e7bd34` | `0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706` |
| WS | 18206 | `546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f` | `61fdeddfa35fc7f014c18f5e737ce4c904ee103a` |
| U2NP | 19542 | `c99a9924d1aeb9c9e9424b434acab813efd6a114e5fb960937471340482251e1` | `9686faa3fef15cace6315cd5a62e7932700eb72d` |
| SP | 19713 | `b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9` | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` |
| NP | 33729 | `3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70` | `fe778f350455c9d04d3357d7e81571d00ab7e121` |
| SV | 32563 | `32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f` | `a7b873611d51d627c1dc21c48bd053c1ac6be80e` |
| SPC-source-audit | 12768 | `9c107365cdeccb1bc51172f3da996e43e5c9eb13ec29c3fa65d33c9509c8e3bc` | `f721bedd8cbab644cbde40f2c31cb6e2d64d392c` |
| SC | 21613 | `8b85a05b6cff24a4d761ff90407b378e1bcc5ad4ce1d3c40348785e6073fa5cd` | `bed1340885b5354cbc9d352d0eafa12940c9d95c` |
| VS | 13555 | `4de5bda7931aa4f943e8812e5f7aaaad5ede873d1ea26444127e3cc7673d3ce8` | `c50b35e41943bee8d4f2a2dc6175dc308b01bc3b` |
| FE | 17033 | `58dd809a96a399b0f42c1581ae5a33bbbb29ddf428dbc32ada47bc0e35c550c3` | `ad7106aa37f4f4c93936551281544bfd02c55d45` |
| FE-review | 16874 | `c578f6ea7ba6eb49937ee5b1c35568532aa22ca370e9cfe1dd2ca9a7d45c4cd8` | `785fc45babbcec0e1648d93e2621050436a40b68` |
| SPC | 21956 | `c92ccbd9edc7c24f586d41582ecdd974b4e8f93ab73ea963f7c42f3ba01bb9e2` | `a637eb6992cb0c380ac1edc4a5c1e38517e2d18a` |

The independent identity recomputation record was made at
`2026-10-08T19:49:25.017917+00:00`. Its file
`critical-passage-identity-comparison.json` has 5895 bytes,
SHA256 `2338ee983e7324319062ad68ddf42d2cb95168ed92e5694ee4859ff3c4ce64de`,
and Git blob `0af106117f8c84de2ebd6ffac044a77530d860a8`. It verifies the six
packet objects, twelve source strings, original SC/VS local equality,
and local FE/SPC equality. The checker code and author JSON were read
in full. These identity checks are not mathematical numerical tests.
