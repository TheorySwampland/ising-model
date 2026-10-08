# Independent review: three-current transport and universal parity corners

Ising 3.3.3, TC continuation, 2026-10-08. Review completed 2026-10-08 UTC.

## 1. Verdict and independence

**PASS for the stated finite-graph results.** No unresolved mathematical
error was found in the frozen proof. The three-current identity (TC16),
the nonnegative Taylor coefficients of its unnormalized numerator
(TC18), and the nonnegative parity Bernstein corners (TC21) follow in
the stated generality. The weak-flow conclusion (TC27) follows under
its expressly stated compatibility condition.

This is a proof audit by a separate investigator who did not develop
the three-current construction or author the checker. The reviewer
first received the completed manuscript, read the proof and code,
and requested an explanatory finite sign-projection sentence at
(TC20). That clarification was included before the final freeze;
it does not change the argument or theorem. The repeated-mark
checker correction had already been requested by the root
investigator. The final version was reviewed and independently
executed after that correction.

This verdict is not a proof-assistant certificate, an external
literature-priority finding, or a solution of the original critical
three-dimensional problem. The finite calculations below check
specified fixtures. The all-graph theorem rests on the analytic
proof, not on those calculations.

## 2. Frozen objects and reading scope

The following complete files were statically read and their bytes
were hashed locally. The final proof includes the finite
sign-projection explanation and the final executable-scope section.
The code and JSON originally read in the author's scratch directory
were also verified byte-for-byte identical to the frozen unit copies.

| Frozen object | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [Proof](three-current-transport-and-universal-corners.md) | 23,793 | 85f514e51972d4ed9a3466c5ca0cb4a64083222e69a16868ba05e78f19d50799 | d28f46e81cadd418704b3916a46686a911a38602 |
| [Checker](../code/check_three_current_transport_corners.py) | 19,292 | 58159fe34020672e7795d2dfe4b6035db8b5606ef29141995c34d91dc1dbf189 | 08d8648a387870ce15841935f3aa6167e717fccb |
| [Author's executable report](../output/three-current-transport-corners-checks.json) | 14,371 | 115585504c99aa22557cd3ab62845265e997b970f4169225cb8ae6195964b1b8 | 22e2a56296dcc994aaa9e6475ea01bf6c52dacbe |

Git blob hashes here use the actual byte sequence prefixed by the
standard blob header, including the byte length and the zero separator.
They are not SHA-1 hashes of the bare file.

For attribution and inherited assumptions, the reviewer additionally
read Sections 1–5 of
[exact-singleton-product-transport.md](exact-singleton-product-transport.md),
and the complete peer
[even-source-six-core-batch18.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-source-six-core-batch18.md).
Those sources are pinned to main
544dd1b0ef02e31d46094f32e09abb2e2819636d:

| Source | SHA-256 of canonical source bytes | Git blob |
| --- | --- | --- |
| Earlier exact singleton-product transport | 68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482 | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 |
| Peer six-core manuscript | 7da1e764d339e51f0cc9cab3ff6738c8e8de97fb1d035dfb68134869a0a3b73c | 7a425908f5f398ee7a691d8102ae9400ac422122 |

The peer audit mirror had one additional final line-feed byte.
Removing exactly that byte in a separate reviewer scratch copy
recovered the pinned source blob. No mathematical text differed,
and the peer file was not edited. This byte-level issue does not
affect the proof's provenance pin.

The older independent review and the peer terminal-response note
were not newly audited in full by this reviewer. No claim is made
to have rechecked all ancestor papers or all existing unit results.
The restricted-domain switching argument needed for this batch is
proved and checked directly in the new manuscript.

## 3. Restricted-domain switching: (TC6)

The domain restriction and the factorial weights are both correct.
Fix a total integer multigraph on the full graph and regard every
copy of every edge as individually labeled. Outside the induced
subgraph \(H\), every copy belongs to the first current. On the
event that \(u\) and \(w\) are connected inside \(H\), select a path
using only the fixed total multigraph and a fixed ordering. Switching
the colors of that path toggles exactly \(u,w\) in both current
boundaries and changes no edge outside \(H\).

The same path is selected after the switch, so this map is an
involution. At fixed total edge count \(N_e\), summing the labeled
colorings supplies the binomial multiplicity
\(\binom{N_e}{a_e}\); with the common factor \(J_e^{N_e}/N_e!\)
this is exactly \(J_e^{a_e}/a_e!\,J_e^{b_e}/b_e!\).
Thus the map preserves the required aggregate current weights.

The target sector has a pair-source current wholly on \(H\);
that current itself connects \(u,w\) inside \(H\). There is no
additional indicator or missing sector in the second partition
product. The complementary event is therefore exactly the
nonnegative remainder displayed in (TC6). This proof also permits
vanishing source partitions because it is unnormalized.

As a separate algebraic check, take a triangle with vertices
\(u,w,v\), let \(H\) retain only \(u,w\), and write the couplings
as \(A=J_{uw}\), \(B=J_{uv}\), \(C=J_{vw}\). Direct expansion gives

\[
\mathcal Z_{uw}(G)\mathcal Z_0(H)
-\mathcal Z_0(G)\mathcal Z_{uw}(H)=\sinh B\,\sinh C.
\]

On the remainder side, disconnection inside \(H\) forces both
counts on its edge to be zero. The first current then uses odd
counts on the two exterior edges, giving the same product.
This checks that connections through deleted vertices must remain
in the remainder. Using full-graph connectivity in its place
would destroy this identity.

## 4. Source overlap, normalization and three-current reconstruction

The earlier physical transport inequality is correctly identified
as an existing result. In the distinct-port geometry the old proof
already gives the exact normalized positive remainder (TC14).
Its extension from physical lists to source sets is not made
silently; the native remainder remains restricted to the geometry
where its source multiplicity is valid.

The normalization in (TC13) is exact:

\[
f_u Q_u(n_1,n_2)=\frac{w(n_1)w(n_2)}{\mathcal Z_0(G)^2},
\qquad
C_{uw}f_w\widetilde Q_w(n_1,n_2)
=\frac{w(n_1)w(n_2)}{\mathcal Z_0(G)^2}
\]

in their respective switched source sectors. Their total source
set is the same because \(A_w\triangle\{u,w\}=A_u\).
The source \(w\) shared by \(A_w\) and the added pair cancels in
the total boundary, not in the individual current laws.

For a recorded component \(S=C_p(n_1+n_2)\) missing both roots,
the first inside source set is \(A_w\cap S\). It can be nonempty.
The component factor \(I_S\) in (TC9) retains this source set and
the complete first-current outside partition. The common factor
therefore cancels correctly when the added-pair/vacuum probabilities
are compared. No monotonicity conditional on a frozen first current
is invoked.

Multiplying the \(\Gamma_p\) term by \(\mathcal Z_0(G)^3\)
cancels precisely to

\[
I_S\,\mathcal Z_{A_w\setminus S}(H)
\bigl[\mathcal Z_{uw}(G)\mathcal Z_0(H)
      -\mathcal Z_0(G)\mathcal Z_{uw}(H)\bigr].
\]

Applying (TC6) to this bracket introduces one pair-source current
on \(G\) and a vacuum current on \(H\). The latter is the outside
part of the already present second current. The first-current
outside partition is the outside part of the first current.
Consequently there are exactly three full currents.

The gluing map is bijective for the record \(S\): both original
currents have zero crossing counts, the inside union remains
connected with component exactly \(S\), and their outside pieces
are independent of that constrained inside sum. The third current
may enter or cross \(S\); only its restriction with the second
current is used by the remaining event. That event is exactly
the \(\mathsf C\) indicator in (TC15), involving colors 2 and 3
on \(G\setminus S\). It is not a connection event in colors 1
and 3 or in the full graph.

The other two terms need respectively one inserted vacuum
partition and one inserted pair-source partition. This proves
the whole of (TC16), including its cube normalization.

## 5. Taylor coefficients and parity corners

In the first source sector, the root component contains an odd
positive number of ports, so \(\mathsf A\ge0\). In the second
sector, \(\mathsf B\) and \(\mathsf C\) count ports with
nonnegative multiplicities. Their contributing port sets are
disjoint: a port counted by \(\mathsf B\) belongs to the component
of \(u\), whereas a port counted by \(\mathsf C\) has a component
missing both roots. Hence \(\mathsf B+\mathsf C\le k\).
The bound used for local uniform absolute convergence is valid.

Every monomial contribution to the right side of (TC16) is a
nonnegative integer observable divided by a product of factorials.
The finite-graph sums converge absolutely on compact sets of
complex couplings. The positive-coupling identity therefore
identifies the entire numerator and proves (TC18) coefficient by
coefficient. This concerns \(\mathcal F\), not derivatives of
the normalized slack.

Each term of the denominator-free high-temperature numerator is
a product of three source partition polynomials. Its degree in
each edge variable is at most three. The parity decomposition
therefore leaves a multi-affine polynomial \(H_p\) in the
squared variables.

The frozen proof's finite sign projection establishes (TC20) at
arbitrary finite real couplings; it avoids extending a local
Taylor expansion of \(\tanh\) past its convergence radius. For
positive couplings the prefactors are strictly positive and
\(\tanh^2 J\) ranges over the whole open unit cube. Thus every
\(H_p\) is nonnegative there. Continuity gives the closed cube,
and its vertex values are precisely the Bernstein corner
coefficients. Multi-affine interpolation then gives (TC22).

This is a valid proof of every corner at arbitrary finite graph
size and for every odd port count. It does not require the peer
strong-edge contraction identity. The manuscript correctly
excludes the stronger and different assertion that the raw
monomial coefficients in the \(t_e\) variables are all
nonnegative.

## 6. Occurrences, zero couplings, disconnected graphs and loops

The pendant argument in (TC23) is exact with one independent
coupling \(L_i\) for each physical occurrence. Summing the
pendant spins leaves the original normalized law, multiplies
each transport term by \(\prod_i\tanh L_i\), and multiplies
the current vacuum partition by \(\prod_i\cosh L_i\).
These factors give exactly
\(\prod_i\sinh L_i\cosh^2L_i\) for \(\mathcal F\).
Its coefficient linear in every \(L_i\) is one times the
original numerator.

For \(\mathcal P\), each pendant edge occurs exactly once
in the full polynomial identity. Its square variable is absent
from the residual parity polynomial. Every original corner
is consequently a clone corner. This covers repeated ports
and ports at either root without assigning (TC15) to a
canceled source set. Coincident roots give zero slack
identically and are treated separately.

Adding finitely many edge variables to a complete connected
graph and setting the added variables to zero preserves the
Taylor coefficients and the surviving parity corners. This
justifies zero couplings and disconnected graphs without
normalizing a zero source partition.

Parallel edges remain individually labeled in all constructions.
A loop changes no physical moment and contributes \(e^{3J_e}\)
to \(\mathcal F\), or \((1+t_e)^3\) to \(\mathcal P\).
The even and odd parity residuals have corner values \(1,4\)
and \(3,4\), respectively. Their multiplication preserves the
claimed signs. For square-free three-color certificates, the
same loop has three color choices and changes no boundary or
connection, giving the corresponding factor three.

## 7. Weak-flow interpretation

For three ports, direct expansion of the new numerator agrees
with the eight terms in peer (S6.2). Extracting the square-free
coefficient assigns every labeled edge to exactly one of three
replicas. After one color is fixed to \(F\), a compatible
boundary on the remaining graph has \(2^{r(E\setminus F)}\)
realizations.

The compatibility condition on the full edge boundary ensures
that each complementary component contains an even number of
the four relevant physical occurrences. They can therefore lie
in one component, or split into two groups of two. In the first
case all three pairings are feasible; in the second precisely
one is feasible. Subtracting the four-source term gives,
respectively, two or zero copies of the common count. This
argument remains true when several occurrences have the same
physical label.

Applying this reasoning with a vacuum first color and with an
\(xy\)-source first color gives (TC26) with the correct minus
sign. The \(\cosh^3\) factors and higher odd terms of \(\tanh\)
cannot affect a square-free coefficient, yielding (TC27).
Repeated ports use pendant coefficient extraction for the
positive certificate; they do not use the native
distinct-port observable formula.

An incompatible graph does not admit this identification of
the standalone coset difference with a coefficient. The
manuscript states this limitation explicitly. The direct
parity-corner proof also does not depend on assuming the
peer contraction formula without its compatibility hypothesis.

## 8. Executable audit and independent replay

The reviewer statically read the full checker and full JSON,
then independently ran the frozen checker with Python 3.12.14
through uv. Execution began at
2026-10-08T18:46:57.500737+00:00 and finished at
2026-10-08T18:46:57.589043+00:00. The command was:

    uv run /workspace/scratch/028fc82c1e64/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/code/check_three_current_transport_corners.py --output /workspace/scratch/028fc82c1e64/transport-review/independent-replay.json

It exited with code zero and empty standard error. The generated
JSON was byte-for-byte identical to the frozen 14,371-byte report,
including SHA-256
115585504c99aa22557cd3ab62845265e997b970f4169225cb8ae6195964b1b8
and Git blob 22e2a56296dcc994aaa9e6475ea01bf6c52dacbe.
This is an independent replay of the author's program, not
an independently written second full implementation.

The infinite current-count sums are compressed exactly.
For \(\exp J=a/b\), the three single-edge weights after
multiplication by \(2ab\) are

\[
2ab,\qquad (a-b)^2,\qquad a^2-b^2
\]

for zero, positive even and odd count. Parity and support are
retained separately for each current color, which is sufficient
for every source condition and both component observables.
Compressing only the total current would not have been enough
for the colors-2-and-3 restriction.

| Check actually replayed | Result |
| --- | --- |
| Nonuniform five-cycle native currents | 243 single-current classes before source filtering; 13,068 first-sector and 7,128 second-sector triples |
| Comparison by total edge parity | All 32 sectors agree with the signed high-temperature calculation |
| Positive remainder terms | All three totals are positive; 396, 216 and 12 contributing compressed triples for \(\mathsf A,\mathsf B,\mathsf C\) |
| Component records with inside sources | Four port/component records; inside first-source sets are nonempty |
| Direct spin enumeration | All source moments and the transport slack agree exactly |
| Independent pendant variables | The full clone polynomial identity holds, with eight surviving original and eight cloned monomials |
| Four weak multigraph fixtures | \(\Delta_W=12,6,0,2\); coset difference, numerator coefficient and positive certificate agree |

The native normalized total slack is

\[
\frac{7045262786390400}{121502879485918757}.
\]

Its three nonnegative summands are

\[
\frac{7810992000}{245315155849},\qquad
\frac{2798731231395840}{121502879485918757},\qquad
\frac{377801894338560}{121502879485918757}.
\]

The weak fixture with root/port repetition uses three additional
pendant vertices. The coincident-root fixture uses the exact
zero identity. The final program enforces distinct roots and
distinct root-avoiding ports before calling the native weak
positive-count routine. Its loop fixture is justified by the
color-independent factor three discussed above.

The checker does not exhaust finite graph sizes, all odd port
counts, or all corner coefficients. Its all-parity comparison is
at one specified nonuniform positive coupling array. The
manuscript accurately separates that computational scope from
the general coefficient proof.

## 9. Research consequence and original-target boundary

The new finite result closes the general sign of the parity
Bernstein corners left beyond the finite scope in the pinned
peer six-core manuscript. The all-graph physical Harnack
inequality itself was already proved in the older same-unit
transport note. These are distinct conclusions with distinct
provenance, as the new manuscript states.

The normalized two-current transport still inherits the
squared two-point factor in (TC28). The three-current positive
representation does not supply a scale-uniform lower bound on
the probability mass of its contributing events. No critical
thermodynamic-limit exchange for the Taylor series is proved.

The original goal still requires a fixed pure-power
normalization, full real-mesh convergence of the random
distribution and all Schwartz mixed moments, a non-Gaussian
limit, and the full conformal/OS conjunction including special
conformal transformations. This review certifies none of
those open conclusions. It accepts the stated finite
three-current and coefficient theorem as a valid new batch
within that continuing research program.

## 10. Publication-label correction after a concurrency check

The mathematical freeze and the original version of this review
used the provisional label "continuation batch 86". During the
subsequent publication check, the root investigator reported
that concurrent work in this same unit had already published
RHC as batch 86 in remote main commit
359d99043bb3ad67532980c6340bf7f456bea352. That continuation also
reported a separate CIC manuscript under review. This reviewer
has not independently audited those concurrent manuscripts or
their running state.

To preserve the existing unit's concurrent work and avoid
allocating a conflicting batch number, the present result is
now labeled "TC continuation, 2026-10-08", still within
Ising 3.3.3. The root investigator retained the complete
provisional files before this relabeling.

The reviewer independently compared the renamed proof with the
archived original freeze and verified that the only byte change
is the following single publication-label line:

> Ising 3.3.3, continuation batch 86. Written 2026-10-08 UTC.

became

> Ising 3.3.3, TC continuation, 2026-10-08. Written 2026-10-08 UTC.

All mathematical text and all other proof bytes are unchanged.
The original 23,787-byte proof had SHA-256
eaf856e1c98c621612db633877e735df14f93deb83e6fe0ef57fa3ae8f26717f
and Git blob 90723d05073e87c54db8f1d4ae3f683ade5c3bd4.
The current 23,793-byte proof is pinned in Section 2.

The code and report were again compared against their archived
frozen counterparts and are byte-for-byte unchanged, with the
hashes listed in Section 2. No additional executable replay was
performed for this publication-label correction. The complete
mathematical review, the original independent replay and its
recorded time remain valid for the unchanged contents. The
verdict and its finite-graph scope are unchanged.
