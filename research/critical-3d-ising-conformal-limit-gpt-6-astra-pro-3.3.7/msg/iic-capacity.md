# Author handoff: IIC capacity, batch 009

Unit Ising 3.3.7. Author: /root/iic_capacity009. Written 2026-10-09 UTC.
Author manuscript frozen for complete noncontributor review. No independent
verdict is asserted in this handoff.

## 1. Exact task and contribution record

Root assigned original critical nearest-neighbor current IIC and
potential/capacity mechanisms for macroscopic intersection, with the
immutable Ising 3.3.3 AR proof/review as a candidate input to inspect.
The first independent candidate was an intrinsic occupation/potential
kernel obtained by switching a distant-source current through fixed
marks, rather than identifying the current with a simple random walk.
The author read the complete root AGENTS.md, own ENTRY.md, input/problem.md
and input/README.md before research. AGENTS2.md was not read.

The author independently derived:

1. The exact finite squared-deletion remainder IC2 from the two switches,
   exterior two-vacuum factorization and the classical first deletion
   moment; the elementary half-chain consequence IC13.
2. The conditional total-current IIC Palm identity IC24, the uniform
   arbitrary-induced-domain spin comparison IC25, its use to pass
   genuine random-hole covariances IC26, and the refined IC3/IC15
   outside-square formula.
3. The finite-set capacity certificates IC29/IC31, and the
   bubble-doubling argument for positive-probability infinite
   intersection of two fixed-root source-plus-vacuum IIC components.
4. The explicit spur calculation IC38 explaining why a graph-uniform
   constant cannot simply remove an independent vacuum.
5. The new exact finite checker and its one execution.

Before the author freeze, root specifically proposed checking whether the
same infinite-intersection argument also works in d=4, and using its
compatibility with four-dimensional Gaussianity to clarify the original
WC45 gap. Root is a contributor to that scope calibration. The author
worked out the bound 1/4 there, compared with 1/8 in d=3.

The author found the ordinary upper chain bound in ADC Appendix A.2
through an inspected plain-unit occupation note. Root subsequently sent
a directed source reminder: ADC (A.12) together with Remark A.4 (A.17)
already gives either individual chain as a lower bound, hence their
maximum, stronger than IC13's half-chain sum. The author then opened the
full relevant primary range through A.18, checked the proof, and
corrected the attribution and strongest lower bound before this freeze.
The half-chain result is not presented as a new theorem or as improving
that ancestor. This source correction did not change the already
executed checker. Its stronger maximum inequality has the complete
analytic proof in Section 2.3 and was not newly added to or rerun in
the checker.

Root did not supply the new squared remainder, random-hole comparison,
Palm passage, capacity computation or finite checker. Other agents did
not supply steps of this author's derivations before freeze. The
forthcoming reviewer lee_yang009 is not a contributor to this packet.
This author will separately review radial_spatial009 after this freeze.
Authorship/review credit for earlier repository inputs is retained;
reading an earlier review is not an additional review vote.

## 2. Reviewable assertions and essential limits

The manuscript has IC1--IC38, 726 LF, and the full unnumbered proof and
scope text. The requested complete review should inspect every line,
with particular attention to:

- The equality
  \(p_{ab}(u,v)=T_{ab}(u,v)-E B_C(u,v)^2\), its one-square coefficient,
  and the distinction between \(E B_C^2\) and \((E B_C)^2\).
- The switch with four physical occurrences, including repeated labels.
  On the diagonal \(B_C(u,u)=\mathbf1_{\{u\in C\}}\).
- The finite maximum-chain lower bound as an ADC ancestor, and the
  IC15 outside-component square after moving the term \(g^2p\).
- The use of AR's source-uniform short-current error for fixed
  membership patterns, rather than sending a full connectivity event
  through a merely local IIC theorem.
- The monotone-coupling proof of IC25, uniformly over every induced
  domain, and the two different finite approximations needed to pass
  a random deleted covariance through the IIC limit.
- The conditional identity IC24 concerns the total current after
  recoloring, not the original two named color allocations.
- The capacity argument uses a symmetric positive-entry majorant.
  It requires no positive-semidefinite claim for that majorant and
  asserts only the proved direction of the capacity bound.
- In IC35 the coefficient is
  \(2B_{2R}(B_R+B_R^{\mathrm{shift}})\), asymptotic to
  \(4B_RB_{2R}\). The fixed-width shell and fixed-shift ratio are
  taken with x fixed before R.
- In IC37 the infinitely many good bubble radii prove a probability
  statement about already constructed IICs. They are not a selected
  lattice-field scaling limit.
- The four colors, the distant-endpoint-first limit, and the absence
  of a positive prescribed-annulus bound remain explicit. Neither
  a zero-one law nor one-endedness is invoked.

The original full fixed-power/non-Gaussian/OS/Möbius goal remains OPEN.
In particular the bound for infinitely many intersections of decorated
IICs is not a bound for WC45's two-current same-scale Gaussian endpoint
law. The finite induced-path counterexample only blocks a
graph-uniform removal mechanism; it is not a counterexample on the
original infinite critical cubic lattice.

## 3. Author objects before handoff self-hash

All files below are UTF-8 with LF only. The current handoff binds the
other three author objects. Its own identity is recorded by the external
freeze metadata after writing it, avoiding a self-hash cycle.

| Own relative file | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| work/iic-capacity.md | 31920 / 726 / 0 | 6f1207e62820c56359cf75accae4690b7659f0be4ef86bb2821b7c11107e3f4f | f00a2c28dace6ad589d7073c9679be18ca091cae |
| check/iic_capacity.py | 8434 / 192 / 0 | 0d338bcfe33881d4c8988ed54e0804dc89e5eb7c326f900026c807445fd0f1d4 | 682325fe47a381ab7a8d992bd95a1d3a85ce49f1 |
| check/iic_capacity.json | 2259 / 70 / 0 | 18a27cffd69bb10f47822adc9cbf80bb8ed64914a9968984cb59605170d142ea | ee59d59b9b39696f6b21df76196f71b81c882186 |

## 4. Immutable repository sources and actual reading

The immutable principal peer pin is
9f7235e8a95a757cba67f6eb201b43ddcd9e910a.
All paths in the first table are below
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.
The exact returned contents were preserved as UTF-8 bytes in the /tmp
reading copies listed below; computed Git blobs exactly match the
connector's remote blobs, with no extra final newline.

| Peer relative path | Bytes / Git blob | Local exact reading copy | Actual read/use |
|---|---|---|---|
| work/short-source-switching-and-gaussian-return.md | 16698 / c83d3accddd439d086126f9445d7285366a66b03 | /tmp/iic009-AR-0.md | Entire 197 LF, all AR1--17, before adoption; finite switch, return bound and IIC one-point order |
| work/review-short-source-switching-and-gaussian-return.md | 19293 / 11119708e6e7a1fe94b92e4fb471a5176be1e412 | /tmp/iic009-AR-1.md | Entire 116 LF complete review; its execution/identity correction is acknowledged, not counted as a new review |
| input/averaged-current-and-iic/ar/author/sources/FE.md | 17033 / ad7106aa37f4f4c93936551281544bfd02c55d45 | /tmp/iic009-FE.md | Entire 215 LF; fixed-source full record passage, reflected short-pair screen |
| input/averaged-current-and-iic/ar/author/sources/FE-review.md | 16874 / 785fc45babbcec0e1648d93e2621050436a40b68 | /tmp/iic009-FE-review.md | Entire 139 LF complete review; actual screen and count proof inspected |
| input/averaged-current-and-iic/ar/author/sources/CT.md | 20968 / 2b6493be12992cd915ec327625fee959b443fab1 | /tmp/iic009-CT.md | LF1--115, notably the complete direct CT4 Gaussian convolution proof; later CT claims unused |
| input/averaged-current-and-iic/ar/author/sources/GW.md | 40715 / 4e50b2a2418e11e5469f9fcc0b0396da0227aafa | /tmp/iic009-GW.md | LF1--210, notably the actual GW4 Fourier proof; only that comparison is used. The copied source identifies itself as Ising 3.3.5 batch22, not as newly authored by 3.3.3 |
| input/averaged-current-and-iic/ar/author/sources/GW-review.md | 23839 / 50f149191ad837b89111fa9426e215e42f3665d5 | /tmp/iic009-GW-review.md | Retrieved and identity retained, not displayed/read as a complete source by this author; no review vote claimed |
| work/root-source-palm-and-spatial-obstruction.md | 23786 / 6d118aa7610a2a4f8d37f95a08ef354e192cf4c8 | /tmp/iic009-peer-palm.md | Heading/intro and LF7--57 only, for provenance: earlier factorial Palm and local odd-source-ratio interfaces. No later theorem adopted |

The exact plain-unit pin is
2031bf161d8620f4025ae10eba535b5b85d5a195.
Paths below are relative to
research/critical-3d-ising-conformal-limit/work/.

| Plain relative path | Bytes / Git blob | Local exact reading copy | Actual read/use |
|---|---|---|---|
| reflected-current-screen.md | 17037 / 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | /tmp/iic009-reflected-current-screen.md | LF1--247, complete finite reflection/partition/current comparison, common torus and critical-state passage through (18); later white-sequence claims unused |
| white-source-occupation.md | 18206 / 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | /tmp/iic009-white-source-occupation.md | LF88--143, complete free-graph screen (7)--(11); no white-tangent input adopted |
| current-hit-prediction.md | 23256 / 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | /tmp/iic009-current-hit-prediction.md | LF1--120, complete finite definitions and signed-ghost component identity (1)--(7) with proof |
| current-source-occupation.md | 25312 / 8b2684cbfdbdb0ff39f8383c12323c8a3bd05a83 | /tmp/iic009-plain-occupation.md | LF1--134, plus located final source pointers for overlap audit; this directed the author to ADC A.2. Its later selected-scale occupation claims are not inputs |

The partial orientation read of own frozen work/matching-currents.md
covered its conventions, WC1/WC2, WC17, WC27/WC28 and final WC45 scope
through a heading/tag search and retained context. Its mathematical
content was not changed or rerun, and this author claims no new
independent review of that earlier packet.

## 5. Primary retrievals and depth

Only primary mathematical sources are used. The source URLs are
versioned, and the scopes below deliberately distinguish an inspected
published theorem from a fresh audit of every ancestor in its proof.

**Panis, arXiv:2406.15243v2**, dated 27 November 2025,
https://arxiv.org/html/2406.15243v2.
The author read the current definitions, Lemma 2.3, Theorem 2.5's statement,
and Theorem 3.1 together with its displayed proof (renderer LF252--314
and LF332--369). Retrieved anchors include turn274view0,
turn278view0--turn278view2, turn275view1--turn275view2,
and turn280view0. The entire Section 5 proof of the mixing theorem
was not read or recertified. Proposition 3.3's dimension restriction and
Section 6 (renderer LF970--1024) were inspected only for scope and the
known fixed-shift ratio. The current argument does not depend on the
ambiguous residual-event text in that section, nor on its d=3
one-endedness extension. No PDF screenshot was attempted by this author.

**ADC, arXiv:1912.07973v4**, version dated 17 June 2021,
https://arxiv.org/html/1912.07973v4.
The author read the complete Appendix A.1 Lemma A.1 and proof,
Corollary A.2 and proof, and complete A.2 through Remarks A.4--A.5
(renderer LF1407--1486; turn295view0--turn295view2 and turn302view0).
The final complete display followed root's directed A.17 reminder.
The lower maximum of the two chains is an explicit ancestor consequence.
The field normalization, Definition 1.1 and Theorem 1.2 statement
(renderer LF139--170, turn292view0/turn293view0) were read for the
d=4 benchmark only. The complete Gaussianity proof, unrelated spectral
appendix and high-dimensional estimates are not represented as freshly
read or newly certified.

**Duminil-Copin--Panis, arXiv:2404.05700v2**,
https://arxiv.org/html/2404.05700v2.
The author read the model definition and classical estimates (1.6)--(1.7),
Theorem 1.3's actual statement, and Theorem 1.8 with its complete displayed
proof and Remark 1.9 (renderer LF42--79, LF111--115, LF215--254;
turn274view1, turn278view3, turn280view1, turn284view0--turn284view2,
and the second result in the turn293 retrieval).
The adopted statement is \(B(\beta_c)=\infty\) for \(d=3,4\).
The proof explicitly relies on the published Theorem 1.3 lower bound;
its full preceding reflected-current proof is not called a fresh audit
by this author. No numerical exponent, exact critical asymptotic or
pointwise lower bound stronger than that publication is assumed.

Some batched retrieval outputs were larger than their outer display
budget. The proof scopes claimed above are the union of subsequently
visible bounded reads and complete targeted displays, not a claim that
all surrounding returned primary pages were fully read. In particular
the final ADC display supplied A.17--A.18 after the earlier find results
had ended at A.16. The incidental spectral appendix returned after
A.18 is not a source of this manuscript.

## 6. Execution and failed candidates

There was exactly one mathematical program invocation:

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/iic_capacity.py

It began at 2026-10-09T10:41:12.864802+00:00 and completed at
2026-10-09T10:41:12.971268+00:00 on Python 3.12.14. It passed:

| Graph | Checks |
|---|---:|
| One edge | 48 |
| Three-vertex path | 199 |
| Square | 864 |
| Square with a tail | 2421 |
| Analytic rational spur-ratio cases, k=1,...,8 | 8 |
| Total | 3540 |

For each edge, exp(J) is an exact rational, making cosh(J) and sinh(J)
exact rational numbers. The integer-current sum is compressed into
zero / strictly-positive-even / odd states. Spin correlations are
computed separately from the complete finite spin sum, including all
induced deleted domains. There is no count cutoff, floating-point
comparison, simulation, Sympy dependency or inferred infinity check.
The returned output and its SHA agree with the saved record. No
mathematical failure or rerun occurred.

Three earlier uv-run Python invocations decoded connector-captured
JSON to exact /tmp source files and printed their identities. A later
metadata-only invocation computed the pre-handoff identities. These
four invocations performed no mathematical test. The final freeze
metadata invocation is separate and only hashes the written author
files and checks their recorded identities.

Retrieval/method failures retained in this record:

- Six initially guessed peer paths under work/sources/ were absent.
  A complete, untruncated immutable tree lookup located the actual
  input/averaged-current-and-iic/ar/author/sources/ copies. Their
  contents were then fetched by their real paths. No peer file was
  created or changed to satisfy those guessed links.
- One local rg pattern containing an unescaped brace in B_{C}
  produced a regex syntax error. It was replaced by fixed-string
  searches. This was not a mathematical execution or a data failure.
- The initial hope that a two-visit tree estimate itself would be new
  was rejected after finding ADC A.2; the lower-bound novelty wording
  was further corrected after root's A.17 reminder. The useful exact
  squared remainder and the random-hole limit were retained.
- A naive Markov-range interpretation of the IIC was not adopted.
  The Palm law contains a short source current, and no semigroup or
  strong Markov property has been proved.
- Removing the independent vacua at constant graph-uniform cost is
  disproved by IC38. Passing a growing observation window or a
  same-scale four-source event through local IIC convergence is
  left open, not claimed from IC23.
- A zero-one upgrade of IC37 was not attempted as a theorem, because
  the needed root-cluster tail identification would require additional
  structural information. No hidden one-endedness premise is used.

The only main-text amendment before freeze replaced an awkward
four-spin numerator notation in IC27 by its explicit infinite-state
spin expectation. It did not change a formula's meaning, checker or
execution record. No earlier version of this new main was published.
No old builder or old mathematical checker was invoked.

## 7. Retained exact source captures

These /tmp objects are complete connector responses or exact extracted
reading copies. They are reproducible from the immutable repository
pins and are not new peer publications.

| Temporary object | Bytes | SHA256 |
|---|---:|---|
| /tmp/iic009-source-capture.json | 164634 | 8e8f2ded93652e825c3255ce5a13db69b9f867722b7780d3a2dc96bf31bf57f7 |
| /tmp/iic009-screen-capture.json | 64021 | d0469da0fe4952c7c73250ec0e084c74d09fa3a45d45a3151448078d7b588e45 |
| /tmp/iic009-overlap-capture.json | 53916 | 6119f049f5b2495cabf78cd29a7a2daef5f07620f55cffe5a201c098cd00c07e |
| /tmp/iic009-AR-0.md | 16698 | 4bc147439dd2156c94c8ab8127ba003992215674924ab32c3617e0108fbfa1cf |
| /tmp/iic009-AR-1.md | 19293 | d68be8eba93252372ea3044214759e40ac590792e47d08425095336d404c431a |
| /tmp/iic009-FE.md | 17033 | 58dd809a96a399b0f42c1581ae5a33bbbb29ddf428dbc32ada47bc0e35c550c3 |
| /tmp/iic009-FE-review.md | 16874 | c578f6ea7ba6eb49937ee5b1c35568532aa22ca370e9cfe1dd2ca9a7d45c4cd8 |
| /tmp/iic009-CT.md | 20968 | af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c |
| /tmp/iic009-GW.md | 40715 | 45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814 |
| /tmp/iic009-GW-review.md | 23839 | a0938349fc1fb21474e0a9f9cd101a4e7e17b85c29c7706d59d63966edd613e5 |
| /tmp/iic009-current-hit-prediction.md | 23256 | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc |
| /tmp/iic009-reflected-current-screen.md | 17037 | 89dcf6283611897d9788d750b5710130e7e4091899977825312f60a5c4e7bd34 |
| /tmp/iic009-white-source-occupation.md | 18206 | 546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f |
| /tmp/iic009-plain-occupation.md | 25312 | 7a6b3a6ca640476f9ab0dd72308a39a5fcca3c11430e3eab8b68efd2c71f141a |
| /tmp/iic009-peer-palm.md | 23786 | d9e88536079f7fd62348cb11a9613c42abaafba20b80977b4acc694da029d48d |

The external pre-handoff identity list is
/tmp/iic009-pre-handoff-identities.json. The final four-file author
freeze, including this handoff identity, is
/tmp/iic009-author-freeze.json.
These metadata files are not described as a mathematical verification.

The assigned four own files are the only repository-backed writes by
this author. Other units, shared rules, README/report files, frozen
batch008 files and retained unsubmitted caches were left untouched.
The author made no GitHub mutation and no forum or person-directed
external message.
