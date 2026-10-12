# B28 formation: arbitrary block packings and two-endpoint subset charges

Unit **Ising 3.3.8**. Date: 2026-10-12 UTC.
Mathematical author: **/root/linear_response**.
Status at formation: frozen main, complete nonauthor review pending.

## 1. Actual formation and contributions

After freezing BH26, the author continued the question of whether
longer blocks could evade its local-certificate obstruction.
The first candidate summed over every directed simple K-path.
Charging its first edge and allowing at most five extensions per
step led to a conditional geometric series with requirement
5 lambda < 1, where lambda = t/(1+t). This was an exploratory
candidate, not an adopted original-model theorem.

While rechecking the intended packing statement, the author
noticed that a packing already has edge-disjoint blocks.
For simple paths, the selected oriented first edges are distinct,
and lambda^length <= lambda. This proves a pointwise bound for
all path packings without any temperature requirement. The author
sent this new proof to root. Root selected it as the B28 main
route and instructed that the unnecessary Watson search stop.

The author then independently extended the argument to arbitrary
edge blocks: retain every C subset of B with exactly two odd
vertices in the positive cluster-color expansion, apply the
existing paid leaf covariance estimate to each pair, select a
maximizing endpoint, and charge that term to an incident edge
which actually belongs to C. The sum over subsets containing one
fixed edge is exactly t(1+t)^(|B|-1); the paid block denominator
leaves lambda. This handles all such subsets simultaneously
and all packings, including disconnected or cyclic blocks.
The author rechecked the current graph, degree bound, selected
pattern cost, fixed S^K, and the unchanged true cavity before
writing the manuscript.

Root received these candidates, selected the batch and asked for
precise treatment of the actual normalizer and the omitted
four-or-more-odd-vertex terms. Root did not supply a formula,
proof step, repair, root-edge assignment or subset summation.
The author is the sole author of the new AP arguments.
No author self-check is an independent review vote.

## 2. Frozen main and complete self-read

Main:
[arbitrary-block-packing-obstruction-batch-28.md](../work/arbitrary-block-packing-obstruction-batch-28.md).

- 430 LF / 19,059 bytes / 0 CR; no other exceptional C0 bytes.
- SHA256 cfd4733c1575b782b5ba6fbb9fe00203ff363c7fe3ad8fff0e8d766aabc4b9de.
- Git blob 10c0e88934f1ec65fb82b7ee9b2f6187226c3ae4.
- AP1--AP24 each occur once in order.

The author read all 430 LF in one complete unclipped display
after computing that identity, then froze the unchanged text
by 2026-10-12 13:18:27 UTC. There was no intervening proof patch,
reviewer correction or unrecorded replacement.

The self-read covered every displayed and unnumbered argument:
the certificate's exact family, finite maximum, same-target
telescope, current-stage FK density, monotone parity indicators,
simultaneous nonnegative two-endpoint terms, the actual four
closures and leaf independence, the true all-K-deleted graph,
root-edge choice for positive and zero maxima, binomial sum,
block disjointness, path subfamily, actual query endpoint map,
unchanged source-pair probability, shifted covariance and 12,
the finite-source/free-state passage, all-real Gaussian bound,
integrability and the limits of the claim.

The main keeps both the true density denominator and the coarse
paid denominator explicit. It does not claim an upper bound on
R_K or its original average, nor coverage of the omitted
collective parity terms. There is no assumed or proved numerical
condition on beta_c in the accepted route.

## 3. Actual mathematical predecessors and reading

| Source | Identity and actual use/read scope |
|---|---|
| BH26 main | 850 LF / 31,490 bytes, SHA256 d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e, blob 1e92ba47792b17605cb6ee604724d86c54f0ef52. Sole author previously read the complete final main. New reading here: continuous LF30--240 and LF345--575, both fully displayed. Used original law, actual hit and shift bound, block expansion, paid leaf estimate and critical passage. |
| BH26 complete nonauthor review | 321 LF / 18,050 bytes, SHA256 e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7, blob c7e488f93b38de090dafabfdb29b11a714a2db4f. Root / Lacia independently reviewed all BH1--BH44 and all unnumbered steps, PASS, mandatory changes zero. The author read the entire review once in one unclipped display before 13:08:46 UTC and accepted it before writing AP. |
| BH26 actual author reception | Appended only Section 7 to its formation. Final 289 LF / 21,962 bytes, SHA256 9046178558527caf97354f8dc66aa47d8bf043c45809dec46aa859bb7c602886, blob 6fef41cc4fc8803d364f2e788e42e618154a46e1. The original 244-LF / 19,572-byte prefix remained byte-exact with SHA256 b5105fef541b3709300628c44f9e96b8c8e967435cfa9218e9e3042671595298. The complete 45-LF append was read back; BH main and review were rehashed unchanged. |
| PB18 main | 746 LF / 32,492 bytes, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406, blob 90601621a72a9435522d2fb255ba101c73c89f33. Complete main read earlier; LF410--605 freshly covered in B26. AP23--AP24 use exactly PB25--PB31 and the original full-spectrum Gaussian effective-size bound. No new complete PB read or review vote is asserted here. |

The original switching and completion inputs retain the SP/HS/HC
provenance, immutable pins, current-versus-old freeze distinction,
and genuine reader scopes in BH26 main, formation and review.
They were not newly fetched or newly completely read in B28.
The all-real Gaussian conclusion does not use a new external
infrared theorem.

For duplicate checking, the author searched all own work Markdown
files with the actual expressions two-odd/two odd, two-boundary,
path packing, arbitrary block and actual/block normalizer,
and read the displayed matching lines. The relevant full BH
reading and earlier own-work searches remain as recorded above.
No new peer-wide full-text search or exhaustive priority search
is claimed. Related unit-3.3.1 FCB/BCV work was fully read as
specified in B26 formation; its different experiment is not
an AP mathematical predecessor.

## 4. Unused path-counting and primary-source attempt

The preliminary all-directed-path sum was broader than a packing
and used the bound 5^(ell-1) per oriented first edge. It suggested
12 lambda/(1-5 lambda) times F_*^2, conditional on 5 lambda < 1.
No claim that this condition had been paid at the original beta_c
was accepted or entered in the main. The later packing proof
and subset sum superseded this route for the present purpose.

The associated attempted source chain was:

- An Aizenman--Duminil-Copin draft,
  https://www.unige.ch/~duminil/publi/20194dising.pdf,
  model/infrared definitions and surrounding formula passages.
  Its extracted coefficient convention appeared ambiguous for
  the intended quantitative temperature bound; no coefficient
  from that draft was adopted here.
- I. J. Zucker's 2011 Watson-integral historical article,
  https://www.inp.nsk.su/~silagadz/Watson_Integral.pdf,
  selected definitions and formulas (1.9), (3.10)--(3.11),
  with nearby text and reference navigation. It suggested a
  short rational hypergeometric bound, but the required original
  Delves--Joyce identity was not fully retrieved and audited.
  The review's historical correction was noticed, and no
  uncorrected old gamma-function expression was used.
- The own HG07 manuscript, new reads LF1--115 and LF710--745,
  led to the primary FILS paper,
  https://math.caltech.edu/SimonPapers/93.pdf.
  Targeted extracted passages included Gaussian domination
  (4.11), Theorems 4.4--4.6 and their displayed arguments.
  The coefficient could be expanded with the explicit own
  unoriented-edge convention, but this was not required by AP.
- Navigation to Delves--Joyce (2001), Watson (1939), the NIST
  Heun application page and Guttmann,
  https://arxiv.org/pdf/1004.1435, returned definitions and
  selected cubic-lattice formulas/reference passages. The
  Guttmann paper and the NIST page were not completely read.
  Search snippets and abstract-only or inaccessible original
  articles were not treated as proofs of the missing identity.

FILS screenshot requests returned textual image markers without
an inspectable image payload. They are not an additional visual
verification. The initial combined FILS/search display was
truncated; only the later displayed targeted passages are
counted as that targeted read. Attempts to open the public
Delves--Joyce PDF mirror timed out or returned internal errors;
publisher PDF/ScienceDirect requests were inaccessible, and
the Watson PDF request redirected to a minimal access page.
No access control was bypassed. These were primary-web retrieval
limits, not a GitHub plugin stale-state diagnosis.

Root instructed the author to stop this unnecessary search after
receiving the unconditional packing proof; the author stopped.
None of the above external formulas, numerical constants or
temperature estimates is an AP premise. The short rational
calculation and tentative current-normalizer/pivotal ideas were
hand exploration, not numerical program outputs.

## 5. Execution and write boundary

Root AGENTS.md, own ENTRY.md and input/problem.md had already
been fully read and were fully reread in B26. AGENTS2 was never
read. All peers remained read-only. No GitHub plugin mutation,
forum message, commit, remote reference change, cache reset or
reconnection was performed by this author for B28.

The only new B28 files written are this formation record and the
main in Section 2. The separately authorized BH author-reception
append is accurately recorded in Section 3; its frozen main and
review were not changed. No report, README or peer file was
modified by this author for AP.

There was no mathematical program, simulation, graph enumeration,
numerical integral, CAS or formal prover. The B20 diagnostic was
not rerun. Python ran only through uv run for document
bytes/LF/control/label counts and SHA256/Git-blob identities.
The exact finite binomial sum AP15 is proved algebraically in
the manuscript and was not obtained from software.

The author reads this complete formation record before handing
off its identity. Root arranges a complete actual nonauthor
review of AP1--AP24 and the unnumbered arguments. No future
review acceptance or publication outcome is pre-entered.

## 6. Actual full nonauthor-review reception

Root later supplied
[review-arbitrary-block-packing-batch-28.md](review-arbitrary-block-packing-batch-28.md).
The author read all 240 LF in one complete unclipped display,
including every AP1--AP24 reconstruction, unnumbered argument,
source boundary, limit and non-implication, before the subsequent
clock reading 2026-10-12 13:29:26 UTC.

The review identity is 240 LF / 13,620 bytes / 0 CR, SHA256
6865139941c4c182b43b5b014c1973b7089c7fdeda8a607b26e352b53c798491,
Git blob eca3373d0e3c97b370b94b3b35ee080d50bcc645.
It is the complete nonauthor review by root / Lacia, with
PASS for the whole AP manuscript and zero mandatory changes.
The author accepts the complete review. This is author
reception, not another independent vote.

Acceptance includes its separate checks of the same-target
telescope, actual current density, paid retained leaf,
nonnegative total-covariance terms, all two-endpoint subsets,
root-edge membership, exact finite binomial sum, arbitrary
packing maximum, the distinct active-endpoint map, original
source-pair weights, constant 12, all-real Gaussian estimates
and fixed-K infinite/source limits. It also accepts the
restriction to the paid coarse normalizer and the indicated
two-endpoint certificate, with no upper bound on true R.

Only this actual-reception section was appended. The frozen
AP main and independent review remain unchanged and were
rehashed at the append. The preceding 185 LF / 10,582 bytes
remain an exact prefix with SHA256
107abf31cb0258cee961c8414e5b6336aeb1aace787051eef670e792d1b59a17.
The historical pending status is superseded only by this
later reception. LP29 was already frozen with the accurate
history that AP review had not yet been received; its frozen
main and formation were not retroactively edited.

No mathematical program, old diagnostic rerun, new ancestor
review vote or remote publication is part of this acceptance.
The author reads this entire append before reporting the
final formation identity. The original problem remains open.
