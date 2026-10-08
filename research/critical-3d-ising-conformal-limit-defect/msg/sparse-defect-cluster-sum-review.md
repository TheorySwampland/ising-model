# Independent review of the sparse-defect cluster sum

Review date: 2026-10-08. Status: accepted within the stated scope after the source-normalizer positivity condition and the defect-density scope were made explicit. No displayed equation or numerical constant required correction.

This is a fresh nonparticipant audit of [the frozen proof](sparse-defect-cluster-sum.md), equations (1)–(19). The final reviewed file has SHA-256 `9de5774933f9308ccf75984e6ab9282a0852ab9fe8bdca1b15b0e54ce666183d`. The reviewer did not participate in developing the proof or its constants. A separate supporting reviewer, also assigned after the freeze, independently checked the marked-tree encoding and paired-step count. These reviews are distinct from the author, lead coordinator, and coordinating contributor checks recorded in the source. No old verifier was rerun and no numerical experiment was used.

The audit read the actual borrowed [cluster identity and boundary comparison](colored-cluster-domain-control.md), equations (1)–(7), the [transcript normalization argument](../work/admissible-transcript-budget.md), and the conditional-GHS source-star step in [the accepted localization proof](../work/current-localization.md). The existing all-direction critical two-point lower bound is an accepted input; its external primary source was not re-audited here.

## Normalization and scope condition

The original finite-cluster theorem allows a general finite induced graph, which need not be connected. Nonzero source weights alone consequently do not imply positive pair normalizers. The audit requested the condition \(q_{12,\Lambda}q_{34,\Lambda}>0\) for the source-conditioned formulas. The author added that condition after (15), then refroze the source. The reviewer read the actual corrected paragraph and the final contribution statement. The condition leaves the finite-cluster theorem unrestricted and is automatic in the sufficiently large connected free boxes used for (19).

The audit also requested correction of the scope sentence that excluded positive defect density without qualifying its size. The proved threshold \(\gamma=1/4096\) permits sufficiently small positive density. The final source correctly excludes density above \(\gamma\); the reviewer read this actual sentence after its final refreeze. This is a prose clarification of (2), not a change to the class or proof.

## Cluster weight

The borrowed comparison (4) retains the original two-replica normalization correctly. On the event that the complete plus cluster is \(S\), a cut edge contributes \(e^{-2\beta}\) when its exterior endpoint is in the plus allocation and contributes one otherwise, after its required closed FK state is included. This gives the exact factor \(\Xi\le1\). Expanding the original cut interactions gives \(Z_\Lambda/(Z_SZ_{\Lambda\setminus S})\ge\prod_{\partial_E S}\cosh\beta\) by the first Griffiths inequality. Squaring this ratio supplies precisely the stated \(\operatorname{sech}^2\beta\) penalty for every boundary edge.

For a fixed spanning tree with \(n\) edges, making its edges plus-open forces all \(n+1\) vertices into the plus allocation with one common spin sign in both replicas. The two possible signs contribute

\[
2e^{2\beta(n+c)}(1-e^{-4\beta})^n.
\]

The other \(c\) FK edges are unrestricted and sum to one conditional on these spins. The original denominator is \(Z_S^2\), and the empty term in the high-temperature expansion gives \(Z_S\ge2^{n+1}\cosh^{n+c}\beta\). Dividing and applying the two identities displayed before (6) proves the fixed-tree bound \(\tfrac12t^n(1+t)^{2c}\). Every connected internal FK configuration contains a spanning tree, so a union bound gives (5); overlaps between tree events cause no problem. A spanning tree is an \(n\)-edge subset of \(n+c\) edges, proving \(\tau(S)\le\binom{n+c}{c}\).

Because the graph on \(S\) is ambient induced and its full boundary is present, the boundary count is \(6(n+1)-2(n+c)=4n+6-2c\). Multiplying its penalty by (5) gives exactly

\[
\tfrac12(1-t^2)^6\,[t(1-t^2)^4]^n(1-t)^{-2c}\tau(S),
\]

including the sign and exponent of the cycle correction in (6). This is already a bound on the whole cluster domain, with its internal FK configurations summed.

## Marked tree

Equations (1), (2), and (7) use induced degrees, not degrees in an open or chosen tree. For a connected set with \(n\ge1\), there are no isolated vertices. The identity

\[
\sum_{v\in S}(\deg_S(v)-2)=2c-2
\]

therefore gives \(\ell=d_{\rm br}-2c+2\). Since every induced degree is at most six, \(d_{\rm br}\le4b\). Marking the root, all non-degree-two vertices, and both endpoints of every removed edge gives

\[
|\mathcal M|\le1+b+\ell+2c=b+d_{\rm br}+3\le5b+3.
\]

Every unmarked vertex retains both of its induced edges in the canonical spanning tree, so it has tree degree two. All tree leaves are marked; thus there are at least two marks. Contracting only unmarked degree-two vertices leaves a tree with \(k=|\mathcal M|-1\) edges, where \(1\le k\le5b+2\). Marked vertices of degree two, including the root, remain legitimate skeleton vertices. Segment lengths are positive and sum to \(n\).

The root and pure-cycle cases cause no missing factor. An interior root of an induced path creates two segments, whose lengths already locate that root. For an induced cycle, the removed edge marks its two endpoints, and the root may add a third mark. No separate choice of a root index or cycle chord is needed.

## Segment count and injection

For a segment of length at least four, any three-edge plaquette arc has at least one endpoint strictly internal to the segment. Its ambient chord gives that endpoint a third induced neighbor, contradicting induced degree two. At length three both arc endpoints can be marked, so the exception explicitly retained in the proof is necessary.

Given a preceding direction \(d\), there are \(5^2=25\) nonbacktracking pairs of next steps. The four pairs \((q,-d)\) with \(q\perp d\) form forbidden plaquette arcs. Counting disjoint successive pairs gives at most 21 choices per pair, with six first-step choices and at most five choices for an unmatched last step. For lengths at least four the ratio of the resulting count to \(\mu^{\ell'}\), with \(\mu=\sqrt{21}\), is either \(6/\sqrt{21}\) or \(30/21\), both below two. Lengths one and two have at most six and 30 possibilities, respectively. The exceptional length-three case has at most 150 possibilities, and \(150<2\cdot21^{3/2}\). Thus (8) is valid uniformly.

The encoding in (9) is injective. The rooted plane skeleton, its ordered positive segment lengths, and the directed lattice step sequence of each segment reconstruct the embedded tree starting at the fixed root. That tree determines its entire vertex set. Ambient inducedness then determines every edge of \(S\), including the removed cycle edges. A deterministic tree rule and child order give one code for each support. Invalid codes, collisions between segments, and different codes representing the same set only enlarge the counted collection; none obstructs the injection.

There are at most \(4^k\) plane-tree shapes, \(\binom{n-1}{k-1}\) length compositions, and \(2^k\mu^n\) segment embeddings. This proves (9). For \(K=5\gamma n+2\), the inequality \(\gamma^k\ge\gamma^K\) on retained terms and the identity

\[
\sum_{k=1}^{n}(8\gamma)^k\binom{n-1}{k-1}
=8\gamma(1+8\gamma)^{n-1}
\]

prove (10), including when \(K\ge n\). In particular, the count already includes every possible root position; an extra factor \(n+1\) would be unnecessary.

## Coefficient and scalar gap

The negative-binomial series used in (11) bounds each nonnegative coefficient by the complete sum. Since \(c\le\gamma n\) and \(0<\gamma<1\), replacing \(\gamma^{-c}\) by \(\gamma^{-\gamma n}\) has the correct direction.

Differentiating \(w(t)=t(1-t^2)^4\) gives its maximum at \(t=1/3\), with \(\alpha=4096/19683\). The exact factorization in (12) is

\[
w(t)^n(1-t)^{-2c}
=w(t)^{n-c/2}\,[\sqrt t(1+t)^2]^c.
\]

Here \(n-c/2\ge0\), and \(\sqrt t(1+t)^2\le4\). This proves (12) without a bound on the critical coupling. Multiplication of (6), (9), (10), and (11) gives precisely the prefactor and exponential factor in (13), with \(\gamma^{-6\gamma}\) combining the five-mark entropy cost and the spanning-tree cost. At \(\gamma=1/4096\), the stated \(C_\gamma\le2^{15}\) follows.

The strict gap in (14) is correct by exact arithmetic. Squaring \(\sqrt{21}\alpha<24/25\) gives the displayed comparison \(220200960000<223154201664\). Also \(\alpha>1/5\) gives \(4/\sqrt\alpha<9<e^3\). The logarithmic correction is bounded by \((8+2+72+3)\gamma=85/4096\), and \(85/4096<1/33\le\log(33/32)\). Consequently \(\lambda_\gamma<(24/25)(33/32)=99/100\). Equations (3) and the geometric tail \(F_\gamma(L)\) follow uniformly for all positive finite couplings.

## Four-source identity

All four original mark weights and both physical pair normalizers in (15)–(18) are retained. To reconstruct the underlying identity, put \(s=(\sigma+\widetilde\sigma)/2\) and \(a=(\sigma-\widetilde\sigma)/2\). Conditional cluster-sign averaging and direct replica expansion give, including coincident marks,

\[
\mathbb E(A_{12}^+A_{34}^-)
=\mathbb E(s_1s_2a_3a_4)
=\frac{U_4(x_1,x_2,x_3,x_4)+2G_{12}G_{34}}8.
\]

After independently averaging all four marks, this becomes

\[
\mathbb P(A\cap B)
=q_{12}q_{34}+\frac{\kappa(M_1,M_2,M_3,M_4)}{8\prod_iW_i},
\qquad
1-\frac{\mathbb P(B\mid A)}{q_{34}}
=\frac{-\kappa}{2C_{12}C_{34}}.
\]

Disintegration by the entire first plus cluster gives the exact signed sum restricted in (17). A cluster containing both first marks certifies the conditioning event, so its conditional partner law is unchanged. The root-uniform geometric tail can be averaged with \(\pi_{\mathbf x}\), whose total is one, without a source-tuple count. This proves (16).

For \(0<q_{34}\le1\) and \(0\le y\le1\), \(|1-y/q_{34}|\le1/q_{34}\). Therefore the triangle inequality gives the stated absolute bound on \(D_{\gamma,\Lambda}\), without assigning a sign to individual summands. The identity \(\delta_\Lambda=\bar c_\Lambda/(4q_{12,\Lambda}q_{34,\Lambda})\) then cancels both normalizers exactly and proves (18) when \(\bar c_\Lambda>0\).

## Critical scale and local limit

The diameter condition concerns the union of all four supports, as required. At each fixed \(R\), free-box convergence on this finite union transfers the accepted critical two-point lower bound to all required pairs simultaneously. The resulting \(q_{12,\Lambda},q_{34,\Lambda}\ge cR^{-2}\) holds throughout a sufficiently large box tail. The conditional-GHS identity in the accepted localization proof gives \(-U_4\ge2G_{12}G_{13}G_{14}\), including repeated labels. Independent averaging over the original four source weights consequently gives \(\bar c_\Lambda\ge cR^{-6}>0\).

With \(L=\lceil\rho R\rceil\), the geometric tail is \(O(\theta^{\rho R})\), with no length prefactor. Substitution into (16)–(18) gives exactly the powers \(R^2\), \(R^4\), and \(R^6\) in (19). The box exhaustion precedes increasing \(R\); the argument does not exchange these limits.

For fixed \(S\), the complete finite-cluster event \(E_S\) is local: it specifies plus allocation and internal plus connectivity on \(S\), together with closure of its finite plus boundary. The joint colors can be generated from the replicas and independent edge coins, so its probability passes to the local spin limit. Conditional minus-cluster sign symmetry gives

\[
\mathbb E_\Lambda[\mathbf1_{E_S}A_{zw}^-]
=\mathbb E_\Lambda[\mathbf1_{E_S}a_za_w].
\]

The event \(E_S\) reads allocation and plus FK data, so it is invariant under minus-cluster sign flips. The right side is a local spin-and-coin expectation, even when the connection event on the left can explore the whole box. This proves the required numerator convergence without assuming convergence of an arbitrary nonlocal minus connection event.

For fixed size and root there are finitely many possible sets. The uniform geometric tail, and the positive limiting source normalizers, dominate the remaining probability and signed-contribution tails. Every fixed set eventually has its full boundary in the box. Thus the sums of fixed finite-cluster weights, as well as the restricted signed sums, have the stated limits. Their normalized weights form a subprobability sector by their finite-volume origin. No identification of the limiting spin normalizer with an infinite-volume FK connection probability is needed.

## Companion allocation corollary

The separately frozen companion equation (5b) was also checked in its written form. For a fixed complete cluster \(S\), summing the exterior spin signs gives allocation density proportional to \(Z_{G[A],2J}Z_{G[D\setminus A],2J}\exp(-2\sum_{v\in A}B_v)\). The one-site insertion expansion for \(Z_{G[A],2J}\) has nonnegative coefficients, and GKS makes every old correlation increase when the induced set is enlarged. Its insertion ratio is therefore increasing, giving log-supermodularity. Complementation preserves that property, and the boundary-field factor is modular. Thus the stated fixed-\(S\) exterior allocation FKG claim is valid. It supplies no automatic assertion for a mixture over cluster sets, source-connection-only conditioning, or a larger joint order involving FK edges. The sparse-defect theorem does not use this corollary; any subsequent companion addition lies outside this audit.

## Acceptance scope

The accepted result sums the complete finite plus-cluster domains whose ambient induced branch-plus-cycle defect obeys \(b(S)+c(S)\le(|S|-1)/4096\). It permits arbitrary locations of branches, cycles, and backward steps, and includes all compatible internal FK configurations and histories. The finite-box estimate requires \(S^{+1}\subset\Lambda\).

It does not cover a larger cluster merely containing a qualifying subset, induced defect density above \(\gamma\), boundary-touching sparse-defect clusters, or any defined class of infinite sparse-defect geometry. Positive defect densities at or below the stated threshold are permitted. No boundary-escape estimate for this enlarged class has been proved, and no residual escape or infinite-cluster mass has been shown to vanish. The accepted source-sector bounds do not imply a positive macroscopic fourth-deficit lower bound. Subject to these explicit limitations and the corrected positivity condition, the audit found no remaining mathematical issue.

## Canonical correspondence and pointer audit

Review date: 2026-10-08. Status: accepted. The original nonparticipant reviewer read the complete written and frozen [canonical sparse-defect proof](../work/sparse-defect-cluster-sum.md), compared it with the complete accepted message source, and inspected the later-scope paragraph and the single new transcript-budget paragraph. A separate supporting reviewer independently checked those two scope pointers against the written critical nonpercolation result. This appended audit preserves the historical review above; it does not retrospectively attribute the later scope upgrade to the sparse-counting proof.

The audited snapshots have these SHA-256 hashes:

| File | SHA-256 |
| --- | --- |
| [Current message source](sparse-defect-cluster-sum.md) | `b31abfadfddac671614f755296a90f4d61b4e8202e83b82d1a468bdf5ce9a4d9` |
| [Canonical sparse-defect proof](../work/sparse-defect-cluster-sum.md) | `f3410f8163d47a2636372b580158032f6c99012d96e0e4b5e91fa691816db318` |
| [Canonical critical nonpercolation proof](../work/colored-cluster-nonpercolation.md) | `699260eb2093ab301b99fa48e928613bcf42593223b007e176f816457cf3f843` |
| [Canonical transcript budget](../work/admissible-transcript-budget.md) | `b3068ba0460eee29788cce1fc2681e81f741e51000e7e9bdf49bb0c25eec11cc` |

The complete canonical sparse proof retains all 30 displayed mathematical blocks byte for byte, in the same order, including every equation label (1)–(19). A fresh textual correspondence check also confirms that its entire proof body through the scope statements agrees with the message source after normalizing prose whitespace and retargeting the transcript-budget link. This checks the intervening arguments as well as the formulas. No old mathematical verifier was rerun.

In particular, the transfer preserves the exact fixed-tree FK weight and cut-boundary exponent; the ambient induced degree identity and canonical marked-tree injection; the 21-choice paired-step count with its length-three endpoint-chord exception; the two coefficient sums; the constants \(\gamma=1/4096\), \(C_\gamma\le2^{15}\), and \(\lambda_\gamma<99/100\); and the root-position accounting. It also preserves the explicit \(q_{12,\Lambda}q_{34,\Lambda}>0\) hypothesis, all four independent source weights \(\pi_{\mathbf x}\), both physical pair normalizers, the signed cluster score, and the exact relative-deficit cancellation. The local spin-and-coin numerator, geometric tail argument, finite-cluster subprobability formulation, and fixed-source order of limits remain complete. Thus no argument was replaced by a summary during canonical transfer.

The current message source changes only its former pending-review sentence into the completed-review statement and canonical backlink. Replacing that final update with the original pending-review sentence reproduces exactly the previously accepted source hash `9de5774933f9308ccf75984e6ab9282a0852ab9fe8bdca1b15b0e54ce666183d`. Its mathematical text is therefore unchanged. The canonical contribution paragraph correctly distinguishes contributor work from this nonparticipant review, points back to the original source, and records the completed acceptance. The relevant relative links resolve to the intended existing files.

The canonical **Later critical scope** paragraph accurately records a subsequent result. The independently accepted [critical nonpercolation and source-law proof](../work/colored-cluster-nonpercolation.md), equations (1)–(21a), establishes nonpercolation at the unchanged \(\beta_c\). Its equations (11)–(17) identify the actual finite root-cluster law, the joint law for finitely many typed roots, and the original marked source-conditioned law by total-variation convergence. Its boundary argument removes outer-box escape at each fixed source scale, while (18)–(21a) apply the existing sparse-defect estimate to the whole actual first plus cluster. The paragraph correctly attributes this upgrade to that separate companion proof, rather than to the combinatorial count.

This later independent result supersedes the earlier unresolved infinite-cluster and boundary-escape scope at criticality. The historical finite-cluster acceptance above remains an accurate account of what the sparse proof established on its own. After adding the companion result, the critical source law is an actual probability law, the whole-cluster sparse sector obeys the same \(R^2\), \(R^4\), and \(R^6\) bounds, and no critical infinite-cluster or outer-boundary residual remains after fixed-source exhaustion. This supersession is restricted to the stated critical setting and order of limits. The finite-box sparse theorem (3) still requires \(S^{+1}\subset\Lambda\); no rate uniform in growing \(R\), all-coupling nonpercolation statement, or positive macroscopic deficit lower bound is introduced.

The inspected git diff of [the transcript budget](../work/admissible-transcript-budget.md) contains exactly one added paragraph. Its three links correctly distinguish the boundary-normalized cluster law, the sparse-defect aggregation, and the later critical nonpercolation upgrade. After the coordinator clarified its first clause and refroze the paragraph, the reviewer read the actual final wording: it attributes the implicit aggregation to the sparse-defect sum using the boundary-normalized law. The paragraph retains \(\pi_{\mathbf x},q_{12},q_{34}\) and the signed-score form \(1-y/q_{34}\). It explicitly changes the conditioning defining \(y\) from the complete record in the earlier transcript formula to the complete cluster in this cluster decomposition, which is precisely the disintegration used in sparse equation (17) and nonpercolation equation (17). It does not substitute a record count, a changed source prior, or a different normalization. Its statement that residual escape disappears after fixed-source exhaustion agrees with the companion theorem, and its denial of a positive macroscopic deficit lower bound remains necessary and correct.

No correspondence, normalization, pointer, or scope issue was found. This audit adds only the present section to the review; the source proofs, canonical proofs, navigation, and commit state were not edited by the reviewer.

## Final metadata acceptance

Review date: 2026-10-08. The reviewer read the final added sentence in each sparse-proof provenance paragraph. Both sentences correctly link to the completed canonical correspondence and pointer audit above and report its acceptance of the transfer and scope pointers. Removing exactly that one sentence from each file reproduces its immediately preceding audited hash, respectively `b31abfadfddac671614f755296a90f4d61b4e8202e83b82d1a468bdf5ce9a4d9` and `f3410f8163d47a2636372b580158032f6c99012d96e0e4b5e91fa691816db318`. Thus the proof body, equations, existing source-review link, later critical-scope paragraph, and all other content are unchanged. Both relative links resolve to this review and its existing section. The metadata update is accepted.

The final [message source](sparse-defect-cluster-sum.md) has SHA-256 `ad654eb75102bd9eaebdc56a8ef24860bf5512e9860c40b57aec8ea8b6a35178`; the final [canonical proof](../work/sparse-defect-cluster-sum.md) has SHA-256 `ff03453b69ac96a8a222195ba737d6814ad76d68bb13029f6b9bbeae4c29e95f`. This final acceptance is appended without altering any earlier review text.
