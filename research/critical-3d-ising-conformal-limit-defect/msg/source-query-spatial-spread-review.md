# Independent review of source-query spatial spread

Review date: 2026-10-08. Status: PASS within the stated scope, without mathematical correction.

This is a fresh nonparticipant audit of [the complete frozen proof](source-query-spatial-spread.md), equations (1)–(15), with SHA-256 `ce614765042c933475d581a59c3ea0355ec458fd75c1541c90b179d35e97995f`. The reviewer did not develop this new proof. Earlier reviews concern accepted inputs only. Two supporting reviewers, assigned after the freeze, independently checked the stronger primary history comparison and the radial-policy entropy argument. Development contributors are not counted as reviewers. No old proof was re-reviewed and no old verifier was rerun.

The new argument was reconstructed independently. Its accepted inputs are the legal-query finite-energy and information identities, critical nonpercolation and the actual finite-history passage, and the recorded critical two-point bounds. The audit additionally inspected the actual stronger assertion and proof of [Alcalde López–Heeney–Lis, Lemma 3.3](https://arxiv.org/html/2602.05886v1#S3.SS1), rather than inferring history ordering from association.

## Original source and query law

Equations (1)–(3) preserve the four independent mark priors, the original first-pair event, and the actual source law. In particular, the query-time measure is obtained by weighting the same marked source realization and its query times by \(\alpha_t^2\), then dividing by \(\mathcal J_R\). No independent cluster sample or substitute source normalizer is introduced. The partner marks and \(q_{34}\) remain unchanged; their absence from the spatial information inequality is not a cancellation of a deficit normalizer.

The accepted legal-query bound gives \(p_t(1-p_t)\ge\varkappa_c\) for every nondegenerate original query. Therefore

\[
\varkappa_c\,\mathrm{kl}(p_t+\alpha_t\Vert p_t)
\le\alpha_t^2
\le\tfrac12\mathrm{kl}(p_t+\alpha_t\Vert p_t).
\]

The directions and the factor one half used later are correct. Deterministic queries contribute zero. At the stated sufficiently large scales, the accepted information comparison gives \(0<\mathcal J_R<\infty\), so (2) defines a probability law. Once the source is certified, \(a_t=1\) and \(\alpha_t=0\), as required.

## Strong comparison on one fixed record set

The primary Lemma 3.3 states stochastic ordering jointly in the allocation and bond pins, for fixed sets \(S,H\) satisfying \(H\subset E(S)\). Its proof (3.13) identifies the pinned allocation law; (3.14) gives a comparison between the two auxiliary densities, established by (3.15)–(3.16). Conditional FK ordering then gives the joint comparison. At \(U=0\), the multiplicative factors in (3.16) are \(\cosh^2(2\beta)\) off \(H\) and \((1+e^{4\beta})/2\) on \(H\), both at least one. The result applies with empty fixed boundary on a general finite graph. [Primary proof](https://arxiv.org/html/2602.05886v1#S3.SS1)

Taking \(S=K\) and \(H=E(K)\) therefore directly compares any consistent full interior record with the all-plus/all-open record on those same coordinate sets. The latter record is consistent and has positive probability at finite positive coupling. The source connection is increasing in allocation and plus bonds. Thus the comparison before (7) is justified. No chain through inconsistent intermediate records is needed, and conditional association alone is not being used to prove this stronger comparison.

## Maximal history and physical coupling

The maximal record requires all allocation bits in connected \(K\) to be plus and all its internal plus edges to be open. Conditional on the two spin replicas, its likelihood is

\[
(1-e^{-4\beta_c})^{|E(K)|}
\mathbf1_{\{\sigma|_K=\widetilde\sigma|_K=s
\text{ for some }s\in\{+1,-1\}\}}.
\]

Connectedness makes both replicas constant on \(K\) with the same sign. Given that sign, the FK factor above is constant, so the two exterior replicas are independent original-\(\beta_c\) Ising laws with \(K\) pinned to that sign. Global symmetry makes the two signs equally likely.

The record is invariant under cluster-sign flips. Conditional color-sign averaging consequently identifies the wired plus connection to \(y\) with \(s(\sigma_y+\widetilde\sigma_y)/2\). Its conditional expectation is exactly \(m_\Lambda^{+K}(y)\): each replica contributes the same pinned magnetization and the factor two cancels. This proves (7), including the absence of an extra \(1/2\), an extra pinning denominator, or a doubled physical coupling. For singleton \(K=\{x\}\), the identity reduces consistently to \(\mathbb P(A_{xy}^+\mid\eta_x=1)=G_\Lambda(x,y)\).

The maximal record is only an auxiliary upper comparison for the original posterior. It does not replace the actual source-conditioned law in (2).

## Current pairing and pinning

The self-contained current argument for (9) is valid. Write \(S=A\cup\{y\}\), where \(A\) is odd and avoids \(y\). In a current with source set \(S\), the component of \(y\) contains another source, by parity. Adding an independent sourceless current preserves that connection. Hence

\[
Z_S Z_\varnothing
\le\sum_{v\in A}
\sum_{\substack{\partial n_1=S\\\partial n_2=\varnothing}}
w(n_1)w(n_2)
\mathbf1_{\{y\leftrightarrow v\text{ in }n_1+n_2\}}.
\]

For each summand, fix a connecting path as a function of the total labeled current and exchange the two colors along it. The total current is preserved, so the same path gives the reverse operation. The two source sets become \(A\setminus\{v\}\) and \(\{y,v\}\). In the latter ensemble the two-source current itself connects \(y\) and \(v\), making the connection indicator automatic. Thus the inner sum equals \(Z_{A\setminus\{v\}}Z_{\{y,v\}}\). Dividing by \(Z_\varnothing^2\) gives (9), with precisely the stated product of correlations.

Expanding \(\prod_{v\in F}(1+\sigma_v)\) gives the numerator and denominator in (10); zero-field symmetry removes the other parities. Applying (9) and then setting \(B=A\setminus\{v\}\) gives exactly the displayed sum over even subsets of \(F\setminus\{v\}\). Every such correlation is nonnegative, and this is a subcollection of the denominator's terms. The denominator contains the empty-set term one. Consequently the ratio is at most one, proving (8). The common factor \(2^{-|F|}\) cancels, so no small pinning-probability denominator has been lost.

## Shell reduction and posterior bound

For \(r\ge1\), the shell \(F_r=K_r\setminus K_{r-1}\) separates the interior from the complement of \(K_r\). Conditional on all shell spins being plus, the interior and exterior factors in the nearest-neighbor Ising density separate. Fixing the interior spins as well, or summing them, changes only an exterior-independent constant. Thus the magnetization at \(x_2\notin K_r\) obtained by pinning \(K_r\) equals that obtained by pinning only \(F_r\).

The shell count is exactly

\[
|F_r|=(2r+1)^3-(2r-1)^3=24r^2+2.
\]

The first-pair separation gives \(\|x_2-x_1\|_\infty\ge\rho R/3\). For \(r\le\rho R/6\), every shell vertex is at maximum-norm distance at least \(\rho R/6\) from \(x_2\). Applying the pinning bound, the free-volume correlation comparison, and the accepted infrared estimate proves (11). For example, \(24r^2+2\le26r^2\) permits \(C_1=156C_{\rm IR}/\rho\), with enlargement of constants harmless. The power \(r^2/R\) follows from shell size, not full ball volume.

This bound is uniform over the actual full interior histories and over all four original marks. At fixed marks, \(R\), and \(r\), each such record is local. The accepted joint root-cluster convergence with a local cylinder passes its conditional source probability at every positive limiting history atom. Thus (11) passes to the actual critical posterior before \(R\) is increased. No source-conditioned FKG or uniform convergence rate in growing \(R\) is used.

## Radial phase and index

The policy is legal: every shell's allocations are revealed before its new internal bonds. Recording an edge forced closed by a minus endpoint preserves the deterministic query count, even though its drift and information are zero. Phase zero has \(N_0=1\). At the end of phase \(r\), if there has been no stop, exactly the \(|K_r|\) allocation coordinates and \(|E(K_r)|\) bond coordinates have been queried. Hence the stated end index is \(N_r=|K_r|+|E(K_r)|\).

For a finite root cluster, one complete shell beyond its maximum radius contains every physical incident edge. The phase-end test then detects completion. Nonpercolation therefore gives almost-sure termination even though the radial policy may reveal many coordinates outside the cluster. No expected bound on that number is needed. If \(x_2\notin K_r\), source success excludes a stop at or before that phase: a completed root component inside the ball could not contain \(x_2\).

Every coordinate queried during phase \(s\) has support radius exactly \(s\), with bond radius defined by the maximum of its endpoint radii. Thus the last query in phase \(r\) has index \(N_r\), and the next actual query, when present, has time index \(t=N_r\) in \(\xi_{t+1}\). The manuscript's equivalence

\[
\operatorname{rad}(\xi_{t+1})>r
\quad\Longleftrightarrow\quad t\ge N_r
\]

is therefore correct among actual queries. Later returns of the cluster to the ball cannot create an unqueried interior coordinate. Stopping only after finishing each entire phase avoids both a random end index and the incorrect identification of a first exit with the last interior query.

## Residual information and spatial mass

At a finite later horizon, restarting the source likelihood ratio at \(N_r\) gives the expected log ratio \(\mathbb E^A\log(a_{T\wedge n}/a_{N_r})\). The expected one-step terms are precisely the Bernoulli divergences in (12). The remainder tends to zero. Indeed, in the original augmented marked law,

\[
\mathbb E^A[-\log a_{T\wedge n}]
=q_{12}^{-1}\mathbb E[-a_{T\wedge n}\log a_{T\wedge n}]
\longrightarrow0.
\]

Here \(a_{T\wedge n}\to\mathbf1_A\) and \(0\le-x\log x\le1/e\). The source scale is fixed during this bounded-convergence step, so its positive \(q_{12}\) is fixed. Monotone convergence of the nonnegative divergence sums proves (12), without a finite \(\mathbb E^A T\) assumption.

The posterior bound \(a_{N_r}\le C_1r^2/R\), together with \(a_{N_r}\le1\), gives the positive part in (13). Applying the lower squared-bias comparison from (3) and the exact support-index equality gives (14). For the denominator, the union-diameter condition supplies \(a_0\ge cR^{-2}\) on every first-pair choice. The original marked information identity gives exactly (15), including the factor one half. Thus dividing (14) by the upper bound \(\log R+C_2\) proves (4) in the correct direction.

The normalization of this argument is the unchanged \(\mathcal J_R=\mathbb E^A\sum\alpha_t^2\). It does not count records, condition on an auxiliary maximal record, discard first-pair mark weights, or replace either original pair normalizer.

## Simultaneous radius and logarithmic integral

The radial reveal policy does not depend on the cutoff \(r\), so the measure \(\Pi_R\) in every use of (4) is the same. For each fixed \(0<a<1/2\), the radius \(\lfloor R^a\rfloor\) lies in the permitted range for all sufficiently large \(R\), and

\[
\log\frac{R}{C_1\lfloor R^a\rfloor^2}
=(1-2a)\log R-O(1).
\]

Equation (4) therefore gives (5) with the exact constant \(\varkappa_c(1-2a)\).

The event inclusion stated after (15) is correct for the integer-valued query radius. For \(R>1\), layer-cake integration gives

\[
\frac{\mathbb E_{\Pi_R}\min\{\log(1+\operatorname{rad}),\tfrac12\log R\}}
{\log R}
=\int_0^{1/2}
\Pi_R\bigl(\log(1+\operatorname{rad})>a\log R\bigr)\,da.
\]

Using (5) and Fatou on this nonnegative deterministic integrand proves (6), since \(\int_0^{1/2}(1-2a)\,da=1/4\). The varying measures \(\Pi_R\) create no exchange-of-measure issue: Fatou is applied to their numerical probability functions of \(a\). The logarithmic random variable is capped, so no cluster-radius, query-count, or exploration-time moment is assumed.

## Acceptance scope

Every equation (1)–(15) passes. The result is a spatial spread statement for one radial legal policy and its actual \(\alpha_t^2/\mathcal J_R\) query law. Bond location means the maximum endpoint radius, as explicitly defined. The same law works for all the stated cutoff radii, and the positive lower fraction holds on every fixed power scale strictly below \(R^{1/2}\).

The proof does not establish the same statement for arbitrary interleaved exploration policies, place a positive fraction at distance comparable to \(R\), lower-bound the opposite-pair response \(d_t\) or its ratio to \(\alpha_t\), or prove a positive macroscopic deficit. The original four source marks, actual source conditioning, partner response, and both normalizers remain intact. These limitations are correctly stated, and no manuscript correction is required.

## Canonical correspondence and pointer audit

Review date: 2026-10-09. Status: PASS without correction. The original nonparticipant reviewer read the full saved and frozen [canonical spatial proof](../work/source-query-spatial-spread.md), the actual message-source provenance delta, and the spatial pointer in the shared [exploration predecessor](../work/source-cluster-exploration-drift.md). A supporting reviewer independently checked the spatial pointer's scope. This section is appended without changing the original mathematical review above.

The audited snapshots have these SHA-256 hashes:

| File | SHA-256 |
| --- | --- |
| [Current message source](source-query-spatial-spread.md) | `ebcf9b9627e55c8a41aecc368fba0f066b5b6fd31e42d105603b51008eaa1f94` |
| [Canonical spatial proof](../work/source-query-spatial-spread.md) | `c6ca6e9c6543202faa930893dda7fa88b062025ab45d73b04940ac8e11c6164d` |
| [Shared exploration predecessor](../work/source-cluster-exploration-drift.md) | `d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b` |

All 18 displayed mathematical blocks are byte-identical between the message source and canonical copy, and all equation labels (1)–(15) remain in the same order. A fresh read-only correspondence check confirms that the entire proof body is byte-identical after exactly two canonical-input link retargetings. The transfer preserves the complete argument: the original marked law, the actual \(\alpha_t^2/\mathcal J_R\) measure, the single radial policy and deterministic end indices, the stronger joint history comparison on fixed sets, the original-coupling maximal-history identity, the current pairing and pin expansion, the shell reduction, and the residual-information and simultaneous-radius arguments.

In particular, it retains the endpoint-before-edge restriction, the need for stochastic ordering rather than association alone in (7), and the absence of an extra pinning denominator or doubled physical coupling. The policy still completes each entire phase before stopping. Its support-index equivalence remains exact; the proof does not replace the final interior query by a first-exit time. The passage to the actual critical law still fixes the sources and radius before exhausting the volume, and its entropy remainder uses bounded \(-a\log a\), without an expected exploration-time bound. The constants and domains in (3)–(6) and (11)–(15), including \(\varkappa_c(1-2a)\) and \(\varkappa_c/4\), are unchanged.

The message-source delta replaces only the pending-review ending with completed acceptance, reviewer-independence information, and the canonical backlink. Restoring the original ending reproduces exactly the previously accepted hash `ce614765042c933475d581a59c3ea0355ec458fd75c1541c90b179d35e97995f`. Thus no mathematical or scope text changed in the source. The canonical provenance correctly identifies this source and the completed fresh review. All relevant relative links resolve to their intended files.

The actual predecessor git diff contains exactly two inserted paragraphs after the discussion of equation (23). Removing those two paragraphs reproduces the immediately preceding accepted predecessor hash `2008be90e5618d9eac4ecb5e2f864b2993d22b7b38aeffccc3c3db5dc5bf2829` exactly. Consequently its old text, every displayed equation, and all existing links are untouched. This is a structural check of both insertions; the first arm-response paragraph and its theorem belong to a separate review and receive no mathematical acceptance from this audit.

The second, spatial paragraph is accurate. It attributes the conclusion to one radial legal policy and that policy's same query measure. Its positive limiting-fraction claim is precisely the fixed-exponent conclusion for each \(0<a<1/2\), beyond \(\lfloor R^a\rfloor\). It does not replace that statement by a uniform positive fraction for every arbitrary radius below \(R^{1/2}\). The quoted posterior cap \(a_{N_r}\le Cr^2/R\) refers to exposure of a complete ball and is supported by (7)–(11), within their stated radius and source-geometry conditions. Its reference to joint ordering of allocation and bond histories is correct, and its pinning comparison keeps the ordinary original Ising coupling.

The pointer retains the actual source law, all four original marks, and both normalizers. It explicitly excludes a partner-response lower bound and a positive mass fraction at distances comparable to \(R\). Together with the unchanged preceding discussion of the missing query-law average in the exploration proof, it makes no new macroscopic deficit claim. The canonical spatial proof continues to require no spatial moment of the full cluster and no finite mean query count, and to use the same \(\Pi_R\) in the logarithmic-radius integration.

No correspondence, provenance, spatial-pointer, normalization, or scope issue was found. Only this section was appended to the current spatial review. No source, canonical, pointer, other review, navigation, or commit was edited, and no old verifier was rerun.

## Final metadata acceptance

Review date: 2026-10-09. The reviewer read the final added provenance sentence in the message source and canonical copy. Both correctly link to the completed canonical correspondence and pointer audit above and report its acceptance of the transfer and spatial pointer. Removing exactly that sentence from each file reproduces the immediately preceding audited hashes `ebcf9b9627e55c8a41aecc368fba0f066b5b6fd31e42d105603b51008eaa1f94` and `c6ca6e9c6543202faa930893dda7fa88b062025ab45d73b04940ac8e11c6164d`, respectively. The review targets and section anchor exist. Thus the proof and all other source content are unchanged. The predecessor remains at SHA-256 `d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b`.

The metadata delta is accepted. The final [message source](source-query-spatial-spread.md) has SHA-256 `e3253259834a811e47aac4f2badde75145f37aac08665ef46c5758e409f9ee29`; the final [canonical proof](../work/source-query-spatial-spread.md) has SHA-256 `81cf3c73a58065c8c3922987f747cea43a19d9475d4bae79e215ab03a8f3e098`. This acceptance is appended without altering earlier review bytes.
