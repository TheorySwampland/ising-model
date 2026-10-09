# Independent synthesis review — batch007

**Unit:** Ising 3.3.7.  
**Reviewer:** batch007_audit, a fresh agent with no branch or synthesis authorship.  
**Date:** 2026-10-09 UTC.  
**Verdict:** **PASS** for the four frozen synthesis inputs identified below, against the complete new proof packages and their complete nonauthor reviews. No correction of a frozen input is requested. The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

This is a synthesis, scope, provenance and artifact-identity review. It relies on the actual complete mathematical reviews, checks that the synthesis represents their proved conclusions faithfully, and does not relabel a contributor as an independent reviewer. It does not claim that research publication, a subsequent remote readback, or a forum comment has already occurred.

## 1. Independence and actual reading

The reviewer first read the complete repository AGENTS.md and this unit's complete ENTRY.md, input/problem.md and input/README.md. AGENTS2.md was not read. The exact target remains the prescribed critical free zero-field unit nearest-neighbor Ising state on \(\mathbb Z^3\), with one fixed \(c>0\), one fixed \(\Delta_\sigma\in(1/2,1)\), full real-mesh convergence in \(\mathcal S'\), every real Schwartz mixed moment, non-Gaussianity, full OS including clustering, smooth separated kernels, the normalized power covariance, and all Möbius transformations including special conformal transformations.

Before receiving the synthesis freeze, the reviewer completely read all twenty branch artifacts: the four full mathematical manuscripts, four author handoffs, four complete nonauthor reviews, four checker sources and all four complete saved JSON outputs. An initial combined curvature retrieval was truncated; the complete proof and handoff were then read in smaller complete ranges, followed by the entire review, source and output. No complete-read claim rests on the truncated response.

After root explicitly froze the synthesis, the reviewer read all four files in Section 2 completely. The full current README was read, including its retained historical sections. This does not constitute a fresh review of every older theorem referenced by that index. The older dependency identities were checked, while their mathematical provenance remains the previously established proof and review chain recorded by the new branch reviewers.

The reviewer supplied no derivation, determinant, moment estimate, matching mechanism, critical input, or replacement proof to any branch. Messages to root identified review boundaries and completion status; they did not contribute new mathematics. No new proof is being inserted into an author manuscript under the label of review. This agent performed no external primary-source retrieval and claims no fresh complete reading of the historical papers.

## 2. Exact frozen synthesis inputs

All byte lengths, SHA256 values and Git blob identities in this table were independently recomputed from the complete local bytes and match root's explicit freeze.

| Input | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [Report](../output/batch-007.md) | 36,590 | 997c907881b46cf3154ff9ae492f960d6287531274967067d86ca363ec6c20c0 | b4aa54822f1c21f377e6ecbb4f63bb2860978b2d |
| [Source ledger](../input/source-007.json) | 36,741 | 971f6e098c0daa2953accfe8aab353fbae9f50973cc7d07173a4eef0da426ee5 | 2c05c76140eb2eebe9a076fd571ee0c2caeb7f6f |
| [Manifest](../output/manifest-007.json) | 39,226 | f3c41593c5368c7de37a3698514a8e9b4b3c5bd269c0ff2381af241a8fac7251 | 9df8e1e689699d0915e989e9b530396467a2014c |
| [Current index](../README.md) | 36,029 | 9e45e3b666b23323111c177a6d5db0ef22723f9ca6ed81622f479f0f4f7223bf | b450d537dc028cde5137eeca4951f8e9ccb14c8c |

The manifest binds all twenty already frozen branch artifacts, together with the report, source ledger and index. Every one of those twenty-three payload records was checked against its actual bytes. The source ledger contains thirty-seven identity records counting repeated references, covering twenty-eight distinct local paths; all were likewise checked. Thus the table also binds the complete branch evidence through the checked, nonrecursive manifest. This review deliberately assigns itself no self-referential digest.

## 3. Complete mathematical reviews and contributor roles

The following are the exact mathematical proof and review identities independently matched during this audit.

| Branch | Proof SHA256 | Complete review SHA256 |
| --- | --- | --- |
| [RC1–RC28](../work/radial-curvature.md) | 510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40 | 5cd8bb571aff6572db978362d289c875852e0307cbee0e2b32712419f2e17ccc |
| [RE1–RE33](../work/radial-endpoint.md) | 1775bb9a0adcc1df2e8309756ff02bc84016bf0fae361734c95df0682d517443 | 9bb376460c039277ad8776c48ef2cab0f7435fcab07f23345b0ba9d4483d31d0 |
| [RM1–RM33](../work/radial-matching.md) | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 | 11dbdb9de3a07171d380c1fcf807c30d1216ce3dcbe6182f301eba6ddd03b8b9 |
| [RZ1–RZ26](../work/radial-zero-class.md) | 3245c3fa29b158ccb03fc552f854d827e75024a1890719c5200348856e25521a | e0291ef833e5a9620963e018aba328685caa3a241923ea34072e5214e4aa3263 |

All four complete reviews give PASS within the manuscripts' explicit scopes. The distribution of author and reviewer roles is valid:

- radial_curvature007 authored RC, whose complete nonauthor reviewer is root. Root's earlier PT authorship and GC endpoint contribution are disclosed inherited dependencies; root supplied no new RC derivation.
- radial_endpoint007 authored RE, whose complete nonauthor reviewer is radial_matching007. The reviewer's independent RM work did not supply the new endpoint argument.
- radial_matching007 authored RM, and root co-developed its original-coupling Gaussian-fraction mechanism. radial_endpoint007 supplied the complete nonauthor review. Root is not counted as an independent reviewer of this result.
- Root authored RZ, and radial_matching007 supplied its initial eighth-order determinant diagnostic. radial_curvature007 supplied the complete nonauthor review. Neither contributor is relabeled as the independent RZ reviewer.

The frozen proof and handoff headers recording review-pending author status are historical. The final adoption status is supplied by the exact complete review files. Author readback of a received review supplies no additional independent vote. The report, index, source ledger and manifest consistently preserve those distinctions.

The only post-freeze author repair in the records is one backslash in the RE handoff. Its final identity is 11,526 bytes, SHA256 8703704e4defb2363ad2259d59adf2894a2e6f06309c0df19946b5d8ec7e5cd2. The complete RE review records the original 11,525-byte identity and independently verifies reversal of the single insertion. The proof, checker and saved output retain their original identities. This was a formatting repair, with no mathematical replacement or rerun.

## 4. Cross-branch mathematical and model-boundary audit

### 4.1 The covariance objects and boundary conditions remain distinct

The report correctly separates the original Gaussian covariance \(G_H=Q_H^{-1}\), the actual continuous covariance \(C_H(t)=E_{\nu_{t,H}}\phi\phi^{\mathsf T}\), and the positive-parameter Gaussian reference covariance
\[
 \widehat C_{t,H}
 =[Q_H+\operatorname{diag}\tau_H(t)]^{-1}.
\]
RC differentiates the actual covariance and its inverse. RM uses the reference covariance as matching weights. Substitution of one for the other at positive pinning would change the statements, and the synthesis does not make that substitution.

Every original-coupling specialization retains diagonal \(6\beta_c\) on the principal lattice Laplacian, including boundary vertices. The Gaussian matrix is therefore killed; the hard-radius sign energy nevertheless has precisely the internal free-boundary Ising edges. A graph-degree Gaussian Laplacian and its possible zero mode are not introduced.

The continuous pinned field, its radially averaged sign marginal, the actual original spin state, the copy-matching measure and the previously studied physical FK measure are also kept separate. The report does not assign a continuous-coordinate half-plane property to the sign marginal or identify dense covariance-weighted matchings with physical FK configurations.

### 4.2 RC's second derivative is not a constructed critical path

The report preserves the stationary first-jet assumption \(\tau'_x(0)=g_x^{-1}\), the full matrix formula
\[
 C''(0)=G(M-\operatorname{diag}\eta)G,\qquad
 (C^{-1})''(0)=\operatorname{diag}\eta-M,
\]
and the correct off-diagonal coefficient \(2B(\rho_{xy})/\sqrt{g_xg_y}\), where \(B(r)\) starts with \(2r^3/3\). Its negative precision sign is independent of the local second jets. This is inverse-covariance curvature, without identifying it as the microscopic Gibbs precision of the non-Gaussian positive-time law.

The finite positive realization of arbitrary jets, finite IFT branch for separate variances, and row-sum Laplacian identity are reported within their actual finite scopes. The report does not claim that fixing separate variances fixes the whole covariance, that the finite IFT interval is uniform in volume, or that row-sum subtraction already defines an infinite critical field.

At the actual cubic coefficients, the coefficient limit \(w(z)\asymp |z|^{-3}\) has logarithmic positive row mass, while the diagonal term is summable. For uniformly bounded second jets, the continuous coordinate variance has second derivative of order \(L\log L\). The maximum positive jet required to cancel even the origin's variance curvature is at least \(c\log L-C\). These implications match RC25–RC26 and the full review.

The synthesis explicitly differentiates a finite-volume measure first and estimates its derivative as the volume grows. The remainder is \(o_L(t^2)\). No conclusion of divergence at fixed positive \(t\), exchange with a positive-time thermodynamic limit, or a nonconstant Ising-spin variance is stated. The logarithmic cost obstructs a bounded ordinary second-jet construction; it does not exclude a scale-dependent or nonanalytic continuation.

### 4.3 RE keeps the two endpoint errors and their costs separate

The uniform radial estimates allow signed intermediate edge arrays with bounded absolute row sums and bounded deterministic diagonal shifts. This is exactly the class needed while changing sign patterns. The changed-edge primitive is integrated with the diagonal held fixed, including in PT where that diagonal originally depends on the containing set.

The approximation with error \(O(|\Lambda|t^{-2})\) is a conditional comparison against the explicit effective range-two law. The comparison to the original critical state instead has error
\[
 C_{\beta_c}|\Lambda_R|/t
 +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.
\]
The report and index preserve this distinction. They do not make the effective model critical by its ferromagnetic sign.

The original-state argument fixes \(K,R\), pays the radial error along an exhausting containing set and diverging \(t\), and only then sends \(R\) to infinity. The critical plus-boundary input supplies convergence for fixed targets, without a rate. Growing supports retain the boundary sum, and source moments retain the explicit factor \(2\|b\|_1^m\). A fixed-cylinder sign comparison is not promoted to a growing-source continuous moment estimate or to the full spin-field limit.

The distance-two contrast has coefficient \(2\beta_c^2c_H(x,z)/t\). It survives bounded diagonal tuning and \(O(t^{-1})\) nearest-neighbor retuning. Its lower bound concerns uniformly conditioned local specifications. The synthesis does not infer an unconditional cylinder-marginal lower bound.

The exact lattice-Laplacian-square decomposition retains the boundary diagonal. For the actual finite-support softening of the original state, the constructed inverse-pinning weights are positive, while the algebraic weighted identity itself permits signed weights. The right derivative is \(\operatorname{Cov}_\mu(F,\mathcal A_\lambda)\), and the normalized fourth-deficit derivative includes both its fourth-moment term and the variance-normalization term. The report claims neither a sign for that combination nor uniformity as the softened support grows. No continuum irrelevance assertion is inferred from the lattice derivative notation.

### 4.4 RM isolates an exact missing concentration estimate

At \(t=2n\), the labeled-copy expansion has the correct Gaussian source prefactor and includes edges between distinct copies of the same site. Its nonnegative covariance weights make the deletion-ratio half-plane proof applicable to actual external fields in a common half-plane. Nonzero nonnegative sources have the finite imaginary-zero-pair factorization; arbitrary signed sources do not inherit it.

The synthesis uses the actual source variance in
\[
 Ee^{uX/\sqrt V}
 =e^{\gamma u^2/2}\prod_j(1+\lambda_j u^2),\qquad
 \gamma+2\sum_j\lambda_j=1,\qquad
 D=12\sum_j\lambda_j^2.
\]
The original-coupling estimates on \(\gamma\) have the correct GC and PT denominators and are uniform over finite containing sets and nonnegative sources. The report also preserves their decisive conditioning order: condition on the other signed real fields, then sum the remaining sign to obtain an increasing \(\cosh(hr)\) tilt. Conditioning on all signs would not support that lower moment bound.

The small reference Gaussian fraction is not asserted to be a non-Gaussian amplitude. The independent-site triangular array has \(\gamma\to0\) and a full Gaussian law and moment limit. The report correctly retains
\[
 D=\frac{3(1-\gamma)^2}{\mathcal R},\qquad
 \mathcal R=\frac{a_1^2}{a_1^2-2a_0a_2},
\]
so the remaining estimate concerns concentration of zero-factor variance.

The precise order in RM29 is preserved: first \(n\to\infty\) with finite \(H,N\) fixed, then the original free-volume limit at fixed real \(N\), and finally \(N\to\infty\) through real values. The \(\ell^1\) tail of the Gaussian spatial probe justifies the middle limit. In those first two limits the coefficient ratio is exactly \(D_N^{\rm I}/3\). Consequently the proposed positive lower bound is an equivalent amplitude interface, not an already obtained independent amplitude estimate.

The two-site signed-source example is represented with its exact MGF \(e^{z^2/8}(1+z^4/384)\), variance \(1/4\), fourth cumulant \(1/16\) and deficit \(-1\). Its finite ferromagnetic model and signed-source scope remain explicit. Neither it nor the independent-site family is presented as a counterexample to the original critical cubic problem.

### 4.5 RZ does not extend its scalar classification beyond its hypotheses

The synthesis faithfully records the scalar law for every \(t\ge0,q>0\): all MGF zeros are imaginary exactly at the nonnegative even integers, and all other parameters have infinitely many off-axis zeros. The case \(t=0\) is the zero-free Gaussian. The finite-graph weak-coupling persistence is not an estimate at \(\beta_c\) on growing cubes.

The Hankel formula is an all-order theorem proved by rank, determinant multiplicity, degree exhaustion and a positive Vandermonde evaluation. Its proof does not extrapolate from the five checked polynomial determinants. Negative odd parameters enter only as formal polynomial rank points, without a radial probability law at those parameters.

The physical relation \(p_k=A_k/(2q)^k\) is used only for \(k\ge2\), preserving the additional Gaussian contribution to the physical variance. The physical size-\(m\) determinant has the factor \((2q)^{-m(m+1)}\); on \(2k<t<2k+2\), the first negative determinant in the stated leading hierarchy has size \(k+2\) and uses cumulants through order \(4(k+2)\). Separate alternating cumulant signs do not prevent this failure.

The canonical-product argument is used in its proved direction: a summable positive zero product yields a positive semidefinite higher-cumulant Hankel matrix. No unproved converse representation theorem is inserted. The global zero classification has its separate complete entire-function proof.

The actual one-site GC/PT reductions rule out a general finite-set continuous-parameter preservation principle. The report expressly avoids a claim about every large original-critical box or about radially averaged signs. The pinning parameter \(t\) and the lattice mesh or real source width are different parameters: using even-integer pinning does not replace the original all-real-mesh requirement by an integer-mesh statement.

### 4.6 No branch combination closes the full original target

RC controls derivative coefficients at one endpoint, RE controls local return at the other endpoint, and RM supplies algebraic positivity at a discrete set of pinning parameters. These statements do not jointly provide uniform control through a critical intermediate family. The synthesis preserves that gap.

The report's retained directions are evidence-based: the actual spatial matching coefficient gap; scale-dependent positive-parameter control after the quantified RC obstruction; and the signed normalized original-state insertion from RE. Each remains an unproved research estimate. None supplies the fixed pure-power normalization, all-real-mesh field and mixed-moment convergence, non-Gaussian amplitude, limiting OS/clustering, separated smoothness or full Möbius covariance. The status tables and index correctly leave these parts of the complete target open.

## 5. Sources and historical reading boundaries

The source ledger distinguishes complete local proofs and reviews, adopted sections of older unit proofs, fresh scoped primary reading, awareness-only peer reports, and failed retrievals. Those distinctions agree with the actual new handoffs and complete reviews.

For matching, the adopted classical source is the complete Section 10.1 of Choe–Oxley–Sokal–Wagner, with both polynomial conventions, the deletion recursions and the full half-plane induction. The historical Heilmann–Lieb result is credited through that primary presentation. Failed original-paper retrievals are not counted as complete reading. RM reproduces the proof in its actual monomer convention.

For RZ, the ordinary versus regularized Kummer normalization and the Euler-integral hypotheses are recorded explicitly. The required formulas and zero classification are proved in the manuscript, so neither an unexamined zero asymptotic nor a numerical plot supplies a premise. The failed TeX-endpoint requests are separated from successful HTML reading. The determinant hierarchy is not presented as a newly discovered classical Kummer theorem.

For the original critical boundary passage, the inherited Aizenman–Duminil-Copin–Sidoravicius continuity input is retained at its original nearest-neighbor zero-field scope. The authors' and reviewers' fresh statement/hypothesis checks are distinguished from a new full reading of the older proof. No critical decay rate, shifted-temperature uniqueness or effective-model critical surface is imported.

Root's two current peer-report readings are awareness-only and refer to immutable initial-snapshot blobs. Their underlying new theorems are not adopted. Their equal status and read-only treatment are retained. The older historical statements in the README keep their existing references; this review does not claim to have re-established that entire ancestry.

The present reviewer adds no external-paper complete-read claim. Its source audit is based on the fully read new proofs, handoffs and nonauthor source-review records, together with the exact source ledger. Root's additional primary retrieval scope is recorded as root's reading, not silently attributed to this agent.

## 6. Exact finite checks and artifact audit

All four checker sources and every saved output were read completely. The declared single author execution per checker is consistent with the handoff and output records. The reviewer performed no checker execution, numerical root search, old-test replay or simulation.

The independent static audit matched every embedded script hash to the actual source, parsed the Python and JSON, and verified that the source ledger's count dictionaries equal the saved output:

- RC records 351 rational equalities: 300 marked pairings, 19 logarithmic coefficient identities, 20 arcsine coefficients, four coincident-site cancellations and eight two-site matrix equalities.
- RE records six integration-by-parts identities, 410 distinct spin patterns, 11,760 primitive derivatives, 2,460 weighted Laplacian identities and 3,774 conditional contrasts over thirty distance-two pairs.
- RM records thirty-two positive-source cases, 288 source-moment equalities, 128 actual-variance moment bounds, seventy-four radial lower bounds and thirty-two Gaussian-fraction bounds, together with its exact normalizers, parity, fourth-coefficient, signed-source and independent-site checks.
- RZ records five full polynomial determinant identities, thirty rank-root values, twelve interval negativities, fifteen integer positivities, 144 Gamma/cumulant comparisons, seventy-eight reflection coefficients and sixteen eighth-order identities. The maximum determinant size is five and maximum cumulant order is twenty.

RE's saved output contains no execution timestamp. The source ledger correctly leaves that timestamp null rather than inventing one. The other recorded timestamps and script identities agree with their respective outputs.

These are finite arithmetic calibrations. They do not test general half-plane nonvanishing, the all-order determinant theorem, uniform analytic radial estimates, a thermodynamic asymptotic, \(\beta_c\), a critical exponent, an amplitude gap or conformal invariance. Those analytic claims depend on their full proofs and complete mathematical reviews.

The static artifact audit checked 235 local Markdown targets across fourteen current Markdown inputs. The sole anticipated not-yet-existing target during that pass was this review file, explicitly included in the publication list. New Python files were parsed without execution, JSON was parsed, and the text checks found no missing final newline, unexpected control character or unbalanced paired backslash math delimiter. No frozen author or synthesis input was edited by this reviewer.

## 7. Manifest, preserved work and the publication boundary

The manifest's expected publication list contains exactly twenty-five distinct paths, all inside this unit. It consists of twenty branch artifacts, the report, source ledger, updated index, manifest and this synthesis review. Twenty-four paths are new relative to the initial own-unit inventory; README.md is the sole updated prior file. The expected own-unit count after research publication is therefore \(143+24=167\).

The reviewer independently parsed the complete saved initial and preparation trees and compared every non-tree path/type/mode/blob tuple. The counts are:

| Saved-snapshot comparison | Verified value |
| --- | ---: |
| Initial non-tree entries | 8,268 |
| Preparation non-tree entries | 8,522 |
| Changed non-tree entries | 269 |
| Changed entries inside this unit | 0 |
| Original own-unit entries | 143 |
| Collisions at the twenty-four new publication paths | 0 |

The computed complete change list equals the recorded preparation-concurrency list, and every one of the 269 changes lies outside this unit. A large initial textual listing of that concurrency JSON was truncated; these preservation conclusions instead come from the independently recomputed full structured comparison, not from assuming the omitted listing had been read.

The initial head and tree are 3b9e1c32f0f16780ef15d6362e03fcaba241851e and 1a95d13f176e68b42e29f5660b0551a36da7642e. The frozen preparation head and tree are e7df5b313cedea40b88b5ac5bb30072cbbf20b1d and 3f7a516a1bae28576a07f3274fe455d812d6286d. The saved preparation metadata records eight intervening commits, as stated in the report and manifest.

All 143 prior manifest entries match the initial saved own-unit tree. At the current local freeze, all 142 prior files other than the authorized README update still have their original bytes and blobs. The two previously unsubmitted cache paths remain present and excluded from the publication candidates. The inherited local root-guide extra newline is recorded as a local snapshot boundary and is not a publication candidate.

The digest graph is acyclic. The source ledger binds the branch and dependency evidence. The manifest binds twenty-three existing payload files and excludes itself and this later review. This review binds the exact four synthesis inputs without causing them to change. The later immutable Git tree and publication receipt can then bind the complete twenty-five-file set.

These checks cover the specified frozen preparation snapshot, not a claim that main cannot advance again. Later remote movement, the actual parent used for publication, the expected-parent non-force update, all submitted-content readbacks and any forum activity belong to root's final publication verification and receipt. The frozen report and manifest already state that boundary; subsequent external progress requires no rewrite of these historical preparation identities.

The forum record likewise distinguishes the completed README/thread intake from a possible later result comment. No comment is claimed to have been posted by this review. Any published comment must refer to actual committed results and retain its final body and readback record.

## 8. Final disposition

The frozen batch007 report, source ledger, manifest and current index pass this independent synthesis review. Their conclusions match the complete reviewed mathematics; contribution roles, source scopes, finite checks, failure records, limit orders, model boundaries and publication identities are consistent. No mathematical repair, status-only author edit, input modification or checker rerun is requested.

The reviewer wrote only this new review file. Research publication and its receipt remain a separate authorized step. The complete original non-Gaussian conformal-limit theorem remains open, with the matching concentration estimate and scale-dependent radial continuation identified as concrete unresolved targets.
