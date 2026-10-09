# Batch 005 synthesis and identity review

Unit: Ising 3.3.7. Batch: 005. Date: 2026-10-09 UTC.  
Reviewer: batch005_audit, a nonauthor of every batch-005 mathematical manuscript and of the report, source ledger and index.

**Decision: PASS for the final report, source ledger, current index and reviewed-byte transport at the exact identities below.** The report accurately separates the proved auxiliary results from the still open original Ising conformal-limit problem. Two scope-wording corrections requested during this review were made by root and checked. No mathematical manuscript required a change in this synthesis audit.

## 1. Objects read and final identities

The reviewer read all of ENTRY.md, input/problem.md and input/README.md, the exploration instructions in the repository AGENTS.md, and the complete four assigned documents. AGENTS2.md was not read. The first full readings of the report, ledger and index preceded two limited scope clarifications. The changed passages were then read; exact in-memory reverse substitutions recovered each first-read SHA256. The unchanged transport document was read in full.

| Final reviewed object | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [output/batch-005.md](../output/batch-005.md) | 30,421 | 6d157e83e6d45543c3bf228f96f7a20c4d861826cb01a2885962462a50cb4a4d | af1171ad2374ee382eb04c3c000be4582148ecef |
| [input/source-005.json](../input/source-005.json) | 28,573 | 52bf8ff1756b915caf9a7ea999cbbd46e7db9d3c37470a9c57e87193769f2f9a | 9dd3fddc65c7085e53a578e08e895d058caba9cd |
| [README.md](../README.md) | 22,049 | f01d95b98cc247f62127c37a3dfd96409965fd0f932105610e9996038eebfedd | 7154c62b73e45022a6cb9cbb3232d8d1c7a1b4cf |
| [msg/status-005.md](status-005.md) | 7,646 | 9fa7f594566dc1208b1f417bbd8c8cfb608a8bb1b76946f703d08a6ae566f1f5 | 7777997388ee205552c71afc5f126375f314480e |

The corresponding first-read hashes, before the accepted wording changes, were:

- Report: 1ecf33f43a949cdb7ba0cc7f26d8f64d48e8ccb687274ec6da42dd3437f3826e.
- Source ledger: 5a87e1de13153773198df2de442d7968c70c6980c2cf663e9d129750c0ae0544.
- Index: 4a56757ccab55a5db977a2beb715232b7bf577043acc4a703e184f87bbadb4f0.

The reversals involved exactly two text substitutions in the report, one in the ledger and one in the index, each with exactly one occurrence. No unexamined intervening edit is hidden by these identities.

### Independence and method discussion

This agent did not formulate any of LN, CC, EM, LW or CH, write any of their manuscripts, or participate in their mathematical development. The inherited context and existing review records disclosed root's parity/Hoeffding contribution to the force and Ward arguments, the generic conditional-centering discussions between their authors, and root's requests concerning the Hodge continuation. Those exchanges are acknowledged here; this review makes no claim that the earlier mathematical reviews were blind.

The present task is a nonauthor synthesis, scope and provenance audit. It does not repeat all five proofs or certify a new independent discovery. The already completed nonauthor mathematical reviews remain the proof-level authorities. Relevant statements and targeted source/review passages were inspected where the summary could otherwise overstate them, particularly EM39–EM46, the complete EM-review Section 11 addendum, the Ward review's source and domain clarifications, and the Hodge construction, source extension and finite-test boundary.

## 2. Original target is preserved

The report retains the exact critical free-boundary infinite-volume state on the unit-coupling, zero-field, nearest-neighbor cubic lattice. It retains one fixed \(c>0\), one fixed \(\Delta_\sigma\in(1/2,1)\), all real meshes, law convergence in tempered distributions, all real Schwartz mixed moments, non-Gaussianity, complete OS requirements including clustering, smooth separated-point functions, normalized two-point power law and the full Möbius domain including special conformal transformations.

The variance-normalized Gaussian diagnostic source \(Y_N\) is explicitly distinguished from the required fixed-power field. Neither a subsequence statement nor the older positive-logarithmic-density scale set is promoted to the full mesh. The auxiliary white noises and nonlocal contact current are not identified with the requested non-Gaussian spin field.

The report and index explicitly leave the fixed normalization, exponent, positive fourth-deficit gap and full conformal-limit assertion unresolved. They do not claim a strict negation of the original joint problem.

## 3. Accepted mathematical scope in the synthesis

### Ordinary FK compensation

B5.1–B5.3 use the ordinary one-replica Edwards–Sokal law and source-weighted cluster ranks. The displayed constants and powers agree with the approved CC statements: a fixed triangle dichotomy, the strict absolute bounds \(ES_4\le3-\delta\) and \(\operatorname{Var}S_2\le2-\delta\), and a constant \(c_m>0\) for each fixed rank \(m\). The source scale remains an arbitrary sufficiently large real number.

The report preserves the crucial limits of these results:

- Neither absolute ceiling is a positive lower bound for \(D_N\).
- The constants are not asserted uniform as \(m\to\infty\).
- Positive collective variance outside each fixed rank neither gives \(ES_4\to0\) nor proves that an individual ranked cluster has a nonvanishing asymptotic mass.
- The Curie–Weiss example is an earlier graph-sequence benchmark. Excluding its one-cluster extremal compensation pattern in the original spatial model does not exclude compensation involving many clusters.

The initial next-step sentence described “infinitely many non-negligible conditional sign directions.” That wording could be read as an individual-weight statement. At this reviewer's request root replaced it by the precise fixed-rank collective-tail formulation and expressly allowed all individual cluster weights to tend to zero. The rest of the report had already stated the correct theorem.

### Quantitative local averages and cylinder noise

B5.6 keeps the bounded-local-observable hypothesis, the signed decaying weight envelope, \(M>3\), and the \(L^2\) error \(O(N^{-1/2})\). It does not give this rate to every arbitrarily placed diffuse coefficient family.

The report distinguishes the genuine pointwise carré coefficient \(1-\sigma_xm_x\) from its conditional average. The common cylinder normalization \(\theta_N=V_N/(\nu N^3)\), the \(O(N^{-2})\) jump Taylor error and the retained raw drift agree with the approved local-noise review. The result is not promoted to a closed limiting form, Mosco convergence, a generator limit or a process limit.

The signed infrared passage is described using equality of subcritical infinite states followed by finite-entry critical limits. No signed quadratic comparison is inferred from entrywise finite-volume domination, and no unsupported zero-mode deletion is claimed.

### Conditional force and slow spin sources

Only the original heat-bath force \(\sigma_x-m_x\) is given the full real-mesh strong-\(\mathcal S'\) white-noise convergence and all Schwartz mixed moments. The source ledger and report identify the separate generalized-field Lévy continuity input that supplies the distribution-space passage; finite-test convergence alone is not offered as that proof.

The general slow-spin statement now explicitly keeps real \(\ell^1\) coefficients at every fixed scale, in addition to the coefficient \(\ell^2\) norm tending to zero. This was the second scope clarification requested here and applied by root to the report, index and EM ledger scope. The clarification matters because an arbitrary critical spin series is not defined solely by square-summable coefficients. The target Schwartz coefficients automatically satisfy the retained fixed-mesh \(\ell^1\) condition.

Characteristic-function factorization is separated from mixed-moment factorization: the latter retains its own uniform moment/UI hypothesis on the slow spin sources. The approved positive-source moment bound supplies that hypothesis for \(Y_N\). Factorization with an eventual target spin limit is conditional on the existence of that limit; no spin convergence or variance bound is inferred from the coefficient norm alone.

### Memory, bare clock and the residual cubic amplitude

The report uses the closed quadratic-form compression of the original nonnegative self-adjoint heat-bath operator. It does not treat the orthogonal semigroup as Markov, assume an \(L^2\) Poisson inverse, or replace form moments by an unjustified \(H^3Y\) vector.

B5.11 has the positive convolution sign of the approved dissipative convention. B5.12–B5.14 retain the screening constants and the uniform-in-\(s\) bound needed at the moving argument \(s=zd_N\). The Jacobian \(d_N\), positive comparison denominator and \(p_*\le1/4\) are consistent with EM4a and its focused review.

The exclusion is exactly covariance \(e^{-\tau}\), and hence the specified stationary unit-variance, unit-rate scalar OU finite-dimensional limit, at time \(\tau/d_N\). The report expressly leaves other rates, clocks, observables and Gaussian processes with memory possible. The two-time moment UI required for the OU inference is stated. This is not reported as a static non-Gaussianity certificate.

B5.15 agrees with the inherited EM46 cubic identity and the newly approved local-average error: dividing by \(\alpha_N=d_N/\|r_N\|_2\asymp\sqrt{d_N}\) leaves \(D_N+O(N^{-1/2})\). Leading Gaussian independence only makes the unscaled numerator small and does not determine this residual sign or amplitude.

### Ward contact and Hodge current

The report uses the corrected score \((\sigma_x-m_x)/(1-m_x^2)\). B5.17 has the central difference, the minus sign from spatial summation by parts, the fixed \(C_b^2\) cylinder hypothesis and the target-power remainder \(O(a^{2-2\Delta_\sigma})\). No prior scaling limit is assumed. Scalar pullback contact is not extended to the anomalous dimension, trace/improvement, dilation or special conformal Ward identity.

The no-go is for nonzero finite affine score multipliers being pointwise divergences of arbitrary finite-range local currents. It is not a ban on continuum stress tensors or a statement in the separated-correlation null-field quotient. The finite orbit-rank computation is presented as calibration of an all-finite-support proof. The periodic witness, positive variance constant and CLT-based non-tightness are stated within their approved scopes.

Ward and Hodge convergence are limited to finite Schwartz test families and all their mixed moments. Neither is labelled strong-\(\mathcal S'\) convergence. The same slow-spin existence and moment conditions remain in force.

The Hodge object is a nonlocal minimum-\(L^2\) spatial current on the original probability space. Its spatial Laplacian is distinguished from the heat-bath operator. The report retains the regularized-gradient construction, the divergent scalar inverse, the spectral minimum on each momentum set and the need to center candidate currents when using summable autocovariance. It does not identify this current or its leading Gaussian longitudinal spectrum with a local Ising stress tensor. The \(\ell^2\) extension is for the score/current source, not an extension of arbitrary spin sums.

## 4. Provenance and read-scope audit

The ledger's adopted and nonadopted source categories agree with the manuscript handoffs and completed review records inspected here:

- The ADCS infrared/free-state input has the specified relevant sections and boundary discussion; a new full-paper or full historical reflection-positivity proof is not claimed.
- The ADC dimension-independent MMS and sliding-scale estimate is separated from the four-dimensional Gaussianity theorem. The Gaussian normalization-factor reconstruction is recorded; a screenshot returning only a text marker is not counted as visual inspection.
- Lebowitz 1972 is the comparison-method provenance, while the actual four-covariance proof is included in LN. The stronger even-local \(G^2\) candidate remains unproved and unused.
- Comets–Janžura is limited to publisher abstract and metadata. The distinct Deb reading scopes of the two authors are specified, and no unreviewed conditional-CLT black box is adopted.
- The generalized-field Lévy theorem is an actual adopted result. The author and nonauthor review identify the strong topology, common Borel structure, theorem statements and Section 5 proof needed for the force field.
- Mori is a publisher-record/abstract antecedent; the dissipative signs and operator domains are derived in the local manuscript.
- HKV Definition 3.1, Remark 3.2 and Definition 3.3 are labelled correctly. The planar Virasoro construction is not imported. The Casimir article remains a delimited physical comparison.
- The incompletely extracted Lebowitz 1974 formulas, wrong initial arXiv identifier and failed older host are not treated as proof inputs.

This synthesis audit checked the compatibility of the recorded read scopes; it did not replay all primary-paper retrievals or claim another full reading of those papers. The five mathematical reviews retain responsibility for their proof-level source audits.

The three peer-report paths and blob identities match the saved complete initial remote tree. The ledger states that root read the reports for coordination and did not adopt their new underlying theorems. No peer proof review or mathematical adoption is manufactured from report-only reading. The exact task-input blobs also match the present local files.

### Remote AGENTS identity and local newline

The ledger's root-instruction blob a25aef365903faa0f4faed1f8b6255385620b25d is the **remote** initial-tree identity, with 997 bytes. The current local AGENTS.md contains 998 bytes and has Git blob 7420ad91d0284bae8b03d6ade14b414c04de92a6. The only difference is one additional terminal LF: removing exactly that byte in memory recovers the remote 997-byte blob exactly. Thus this is a local retrieval/cache newline difference, not a different instruction body or an incorrect remote provenance entry. The shared file was not edited.

## 5. Final-byte transport and limited verification

Using the managed Python through uv, the reviewer independently checked:

1. The final byte count, SHA256 and Git blob of all five new mathematical manuscripts against the source ledger.
2. The byte count, SHA256 and Git blob of all eight retained own-unit dependency files named by the ledger.
3. All five review SHA256 values, their bound mathematical SHA256 values and explicit PASS dispositions.
4. Every reverse substitution in status-005, each at exactly one occurrence; all five reconstructed byte counts and SHA256 values equal the independently approved mathematical freezes.
5. The six files in the three new checker/result pairs against their recorded SHA256 values, and valid parsing of the source ledger and saved JSON results.
6. The saved result coverage against the report's numerical descriptions.
7. The three peer blobs against the saved initial remote tree and the exact problem/entry/input-readme identities.
8. UTF-8/control-character hygiene and the relative links in the four assigned documents.

In particular, the effective-memory final freeze includes the substantively added EM4a and closure of the local-noise rate dependency. Its complete review Section 11 expressly approves that freeze. These additions are not transported as though they were mere status edits. The Ward source-label and Hodge centering/source-domain clarifications likewise precede their approved mathematical freezes. Historical handoffs remain historical records; they need not be rewritten to carry later hashes.

All three saved finite results were read for their scope and count agreement. The checker scripts were hashed, not executed by this reviewer; their completed mathematical reviews record the earlier full static program audits. No old or new mathematical checker, enumeration, Monte Carlo run or asymptotic experiment was repeated here.

The link audit found 140 relative links in the report, index and transport record. Existing targets and the retained heading fragment were valid. The two assembly-forward references were this review and the subsequently generated manifest-005. Writing this review closes its reference; creation and inclusion of the manifest belongs to the separate publication assembly and final tree audit. This review does not certify an as-yet-unpublished remote commit or forum action.

## 6. Disposition

The final synthesis now faithfully states the approved scopes, errors, constants, model and quantifiers. The two requested scope clarifications have been verified without altering any main proof. No further substantive synthesis correction is required for PASS.

The positive fourth-deficit gap, specified fixed spin normalization, full spin-field limit, OS/conformal requirements and suitable local continuum stress remain open. Publication still requires the separate exact-tree and concurrent-parent verification; this review makes no claim that those external actions have already occurred.

