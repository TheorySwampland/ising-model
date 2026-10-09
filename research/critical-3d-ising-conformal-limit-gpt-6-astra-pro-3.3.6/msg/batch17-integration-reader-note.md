# B17 integration reader note

Unit: **Ising 3.3.6**. Reader: **/root/b17_even**. Date: **2026-10-09 UTC**. This is the coordinator's requested integration consistency check, not a fourth independent review of the three mathematical manuscripts.

**Disposition at the versions recorded below: the integration is consistent with the frozen EE and CM results and the boundary manuscript's stated BC scope. No substantive mathematical correction is proposed.** The batch report still records formal reviews as in progress. That is the deliberately pending state read here, not a claim that all three final review records have already arrived.

## 1. Actual reading and fixed version

The following three documents were read completely, including their provenance, development, future-work, and publication paragraphs. The hashes identify the initial integration versions reviewed in this note and must remain visible if a later readback is appended.

| Complete integration document | Bytes / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| [Batch report](../output/batch-17.md) | 19,137 / 259 | `299e8ee3e4f4617fd0a257853e684ac395e2655bf752d36db5558f19db03e4f0` | `ea67504736dbf86cefb9b1ba927a6a9be6e6a9db` |
| [Interface audit](batch17-interface-audit.md) | 9,734 / 84 | `0c6e3c9f19f71c696b51150d9f5c7ea789baa68eac2e6a28c37fef1531a10a9b` | `241e8ca60fff2fde9ee358ff18affa242d9246e1` |
| [Direction and intake](batch17-direction-and-intake.md) | 10,195 / 69 | `bfa5c7b4c1015aac830a1abe69659af404a57df521931434d363cf718a5b4aa1` | `d8968071d943dda84189a360348023a1b43b78bd` |

The entire [boundary manuscript](../work/batch17-boundary-certificate-cost.md), BC1–BC35 and Sections 1–9, was also read for this task: 25,308 bytes / 469 LF, SHA-256 `a4d89c40b2f0ba345e7528a24b472c9a66f68573db533a368afb5b0730612983`, Git blob `96fa16cfd724df60d81875ef9f4a7404a11d13d3`. Its notation, exact claims, adopted-input list, and source qualifications were compared with the three integration documents. Its full peer and primary-proof ancestry was not independently re-audited in this task, and its designated complete nonparticipant review was still being completed when this integration reading was assigned. Reading the whole BC text for consistency is not another complete independent theorem review.

The reader is the author of the already frozen [EE manuscript](../work/batch17-even-posterior-certificate.md), SHA-256 `bf9b6b3be7891ae73d424225c43df354ea45920546a667b3ce53a6021ecee84d`, and the designated complete nonauthor reviewer of [CM](../work/batch17-cactus-endpoint-margin.md), SHA-256 `58178ae7a8f115464cc1e6f943dc83c85858ca26ae20a8a3aba89ebd66f9d125`. The full [CM review](batch17-review-cactus-two-source.md) and its [intake](../input/batch17-even-cactus-review-intake.json) already record that separate complete mathematical audit. Neither authorship of EE nor this second use of the CM review is an additional independent review vote.

No mathematical program, old checker, source enumeration, or symbolic calculation was executed. No integration document, author manuscript, or earlier review was edited. Remote intake counts, Forum receipts, and publication mechanics were read as coordinator records; their underlying external actions were not independently repeated in this task.

## 2. Normalization across the three interfaces

The common original-source convention is

\[
 C_R=EX_R^2,\qquad q_R=C_R/W_R^2,\qquad
 \delta_R=(3C_R^2-EX_R^4)/(2C_R^2).
\]

The Gaussian weights retain their full tail and every sufficiently large real source scale. The integration does not replace the prescribed field normalization by a variance normalization. It also distinguishes an ordinary free Ising experiment on a realized current domain from the actual current record that generated the domain.

The similar letters in the branches denote different quantities. The boundary slope fraction is \(\rho_R(L)=B_{R,L}/C_R\); the EE parameter \(\rho\) bounds rows of the off-diagonal spin matrix. The boundary amplitude \(A_R(\eta)\), the EE matrix \(A\), and the channel energy \(A_e\) are not identified. In EE, \(\mathcal J\), \(V_m\), and \(A_e\) are dimensionless because their sources are normalized by \(C\). In CM, \(K,\mathcal E,D_0\) are raw quartics and are divided by the one original \(C^2\) only after the finite block calculation. These conventions agree between the report, interface audit, and the corresponding manuscripts.

In particular, the normalized CM conclusion would be \(\mathcal E_I/C^2\le2\delta-D_0/C^2\). It is not identified with EE's nonlinear deficit \(\delta_Y=\mathcal J-V_m\). The integration keeps the source, channel, and graph hypotheses of those quantities separate.

## 3. Boundary amplitude and the common certificate

The finite free center row sum \(\kappa_L\) is not defined to be the infinite-volume spatial susceptibility. BC14 supplies the new comparison \(\kappa_L\asymp\chi(L)\) from the adopted same-domain variance-retention estimate and the all-ratio sliding input. The report's summary preserves that direction of proof. The interface audit correctly retains the infinite homogeneous kernel and the relative \((L/\ell)^2\) factor in the sliding theorem; it does not apply that theorem directly to the finite free covariance.

The homogeneous response comparison gives a lower cost \(b_L^2\kappa_L\ge c\), hence \(b_L^{-2}\le C\kappa_L\). It supplies no upper bound on \(b_L\). The retained radius is identified as a susceptibility level through \(\chi(L_R(\gamma))\asymp_\gamma\chi(R)\), without a claimed lower geometric comparison \(L_R(\gamma)\ge cR\).

The pending boundary amplitude has the normalization

\[
 A_R(\eta)=\frac{W_Rb_{L_R(\eta/2)}}{\sqrt{C_R}}
 \asymp
 \bigl[b_{L_R(\eta/2)}\sqrt{\chi(R)}\bigr]
 \frac{R^{3/2}}{\chi(R)}.
\]

This factorization confirms the qualification in the report's final section and the direction record. An upper bound on \(b_{L_R(\eta/2)}\sqrt{\chi(R)}\) alone does not establish the desired uniform upper bound on \(A_R(\eta)\). The all-scale estimate \(\chi(R)\ge cR^{3/2}\) is also needed for that implication. BC's already proved lower boundary cost makes the latter a necessary condition if the amplitude itself is bounded. A limsup exponent, a subsequence estimate, or the old strict \(4/3\) growth cannot replace its all-sufficiently-large-real-scale quantifier. No missing susceptibility estimate is asserted in the integration.

Both directions of the certificate comparison are stated correctly:

\[
 \mathcal D_R(L)\le\delta_R,
 \qquad
 \mathcal D_R(L)\le
 C\frac{\chi(R)^2}{R^3}\min\{1,R/L\}.
\]

These inequalities do not upper-bound \(\delta_R\). If an offending susceptibility sequence existed, the explicit certificate would vanish on that sequence; neither its existence nor vanishing of the physical deficit follows. The report and audit say this explicitly.

The optimized family includes all positive integer common radii, all positive source fields, pointwise selection of those scalar affine upper curves, and probability averages of the same curves. It excludes a separate radius at each source site and the actual nonlinear plus-box response. The tail estimate for the unused slope and the cubic endpoint decay are both retained in the summary, so optimizing at very large radii is not credited as an unaccounted escape from BC33.

For a realized ordinary free domain \(S\) with \(C_{S,R}\ge\eta C_R\), the common conservative certificate uses the full \(W_R,B_{R,L}\) and the retention threshold. Its lower target remains the actual \(\delta_{S,R}\) with denominator \(C_{S,R}^2\). BC35 controls that common certificate, not the potentially stronger certificate using both \(W_{S,R}\) and \(B_{R,L}(S)\). The integration preserves this distinction and the old variance-retention event probability. Its suggested next estimate on the paired actual intercept and slope therefore remains outside the proved certificate upper bound.

## 4. EE energy domain and the original deficit

The report and audit preserve distinct physical sites, grouping of same-site records, independent local channel noise, symmetric amplitude laws, signed outputs, and hard records. The zero-diagonal matrix is the spin correlation matrix off the diagonal; the full spin covariance is \(I+A\), and the overlap covariance is \(I+A\circ A\). No Gaussian covariance is assigned to the indefinite off-diagonal matrix itself.

The new bound is the centered even energy estimate \(V_m\le K_eaA_e\). The relative odd-energy estimate \(\mathcal J=A_e[1+O(a)]\) extends to \(0<\rho<1\) under the displayed trace constraint. This does not extend the older full posterior-function approximation to that domain. Both integration documents explicitly make this energy/function distinction. The centered DL input, actual posterior denominator, and all-degree marked-path sum are credited rather than replaced by subtraction of two Wick upper bounds.

The original local deficit certificate has two independently paid signs:

\[
 0\le\delta_Y=\mathcal J-V_m\le\delta.
\]

The integration attributes the upper sign to posterior FKG and the lower sign to sequential one-coordinate monotonicity. It does not try to infer the difference inequality from separate contractions of \(\mathcal J\) and \(V_m\). Signed external fields and hard pins are retained, while arbitrary nonlocal or adaptive cross-site records are excluded. Countable completion occurs at fixed source scale before the critical source scale grows.

The explicit geometry gives the advertised lower certificate \(\delta_Y\ge3A_e/4\), while the separated critical hard grid satisfies \(\delta_{q_{\rm grid}}/\delta_R=O(m_R^2)\to0\). These statements are compatible: a positive certificate on the scale \(A_e\) is not a positive macroscopic deficit floor. The integration states the stronger complete posterior conclusion, including the even subtraction, without overturning the vanishing physical-capture fraction. Its growing-star sharpness family is correctly restricted to varying finite graphs and couplings, not claimed as a fixed-cubic-model obstruction.

The 3.3.3 continuation is described as routing-only for this branch. The old positive-small-strength result is not presented as an unpaid premise or as a new B17 discovery. A source-current observation is still a different experiment; the integration makes no new physical channel identification.

## 5. CM support condition and the B16 counterexample

The report retains the full actual overlap M-matrix hypothesis, the two-sign source expansion, and the endpoint charge remainder. For a connected distinct pair and two positive weights the finite remainder is strict. Zero source, a single position, zero correlation, and a source-omitting observer window retain the already reviewed scopes.

The cactus extension uses at most two positive actual effective source positions on each cycle, including exterior source projected to its attachment vertices. It is not a restriction merely on the original source inside the cycle or on the observation set. The two retained residuals share the same articulation subtraction, so their exact addition has no cycle-count loss. The report and audit both exclude independently prescribed incompatible block responses.

The new theorem and the B16 all-source physical cycle counterexample are consistent. A violating cactus must now have a cycle with at least three positive effective source positions. This is a necessary support condition, not an example with exactly three positions and not a sufficient arbitrary-source coefficient. The old bare-cycle and unicycle inequalities retain their separate statements. The integration also preserves the coefficientwise proof failure and the physical restriction linking circle log lengths to transmissions.

The computation account agrees with the complete CM review: there were three successful mathematical executions and one pre-computation import failure. The upgrade certificate reads unchanged saved rational data and reconstructs its endpoint remainder from the saved mixed energy. It does not perform a second spin enumeration or a new independent endpoint-charge solve. This reader performed no further mathematical execution.

## 6. Attribution, completion state, and proposed change

The three integration documents distinguish newly proved consequences from retained dependencies. BC's same-domain retention, relative sliding input, and response optimizer remain credited; the real-response historical review mismatch remains visible. EE's centered covariance input and old posterior ancestry remain credited. CM's precision sign, exact source compensation, and balanced antecedent retain CQ/CC/CB attribution, and the CF unrestricted failure is preserved.

The direction record explicitly limits the 253-path repository comparison to routing metadata, the three 700-code-unit candidate reads to prefixes, and the Forum-linked VCB/MDS bodies to unread leads. This task did not independently audit those remote counts or linked bodies. No integration claim uses those routing records to pay a missing BC, EE, or CM hypothesis. The proposed publication procedure is described as future work and is not mistaken for a completed publication receipt.

The report's initial state paragraph is still pending by design. The independent review table describes the correct three-person review cycle, and root's formation assistance and coordinating reads are not counted as a fourth review. The original full critical-field problem remains unresolved throughout the report, audit, and direction record.

**Required state action before final adoption:** after all three designated complete reviews arrive and their main hashes are verified, root should replace the deliberately pending report paragraph with the actual verdict and exact review links. No mathematical wording change is required by this reading. The displayed amplitude factorization above may be added for exposition, but the existing text already states its necessary extra susceptibility estimate correctly.

This note certifies only the internal compatibility of the recorded versions. A later final-state readback may be appended with its own hashes and actual reading scope while keeping Section 1 intact. Such a readback does not retroactively change the initial pending state or create a fourth independent theorem review.

## 7. Final state readback

Root subsequently reported that all three designated complete reviews had arrived with PASS and no required author amendment. The integration changes were then checked against the actual files. Sections 1–6 above are preserved without alteration: their complete pre-append body has 14,395 UTF-8 bytes / 108 LF, SHA-256 `02f08d35fdcd19aa11f8fa1e14319613ed9d47adcc990056dc2f4adc89a82670`, Git blob `f82aff443147b4018f85b84b6a7487fe2679ff44`. Their pending-state descriptions refer to the initial reading, not the final state below.

The [revision archive](../input/batch17-integration-revision.json) as inspected has 48,251 bytes / 92 LF, SHA-256 `aaaa58d7d4475006e4b9047cce45f44f82b68391953aa9eb06c7cc92ff14ee00`, Git blob `ccfc29dc0ce30851a3132054e228772a83f98725`. Its earliest preserved report and direction bodies precede this reader's first complete reading. All seven exact replacements were reconstructed in their recorded order; every before and after hash agreed, each old string occurred exactly once, and the reconstructed final bodies were byte-identical to the actual files.

The archive's first four changes had already occurred before the versions in Section 1 were read: they clarified the positive EE row parameter, the extra all-scale susceptibility obligation, and the Forum routing scope. Only replacements five through seven occurred after this reader's initial versions. The complete actual differences were read. They replace the pending report paragraph with the arrived review state, add the three completed review links and roles to the report, and record their completion and this note's limited scope in the direction document. They change no mathematical formula, hypothesis, normalization, consequence, or open boundary. The interface audit is unchanged.

| Final integration document | Bytes / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| Batch report | 19,556 / 259 | `0aba6b1182b37ac185251cc57f047930c99f0d9b1a1bbcdb0682eed985834e9a` | `27d81b2c125e6bae08f7f1387e09738f9a93df96` |
| Direction and intake | 10,501 / 69 | `d9ef5d22c6d7f5a2eec5ac876c434e8a365614b80fa361a87e9b4e8cdccfd508` | `4551b59f1cb3bce2c09f81be6ca1cbba98552ea9` |
| Interface audit | 9,734 / 84 | `0c6e3c9f19f71c696b51150d9f5c7ea789baa68eac2e6a28c37fef1531a10a9b` | `241e8ca60fff2fde9ee358ff18affa242d9246e1` |

The three actual complete review file identities were also checked:

| Designated review | SHA-256 | Reading scope for this final state check |
| --- | --- | --- |
| [BC review](batch17-review-boundary-certificate.md) | `b50d100f4a536c7a80d4f5e90fe75c481edf1e47cf125a5cf819cbfdb611b42e` | Actual LF 1–28, covering the complete-scope PASS statement, author-main binding, reviewer identity, and independence/reading declaration. The rest was not newly read for this limited check. |
| [EE review](batch17-review-even-posterior.md) | `3181c44af4b110739efa2271de53d4b65cdba93191c79f025407daf9459e9852` | Actual LF 1–30, covering the complete-scope PASS statement, author-main binding, reviewer identity, and independence/reading declaration. The rest was not newly read for this limited check. |
| [CM review](batch17-review-cactus-two-source.md) | `6ce7b42b1f645c2569aba754ddf3bfedb7db81af678ed9569133b00899eae37f` | The reader's already completed full designated CM review, whose actual file identity is unchanged. No second CM theorem review is counted. |

The actual BC, EE, and CM main hashes still equal the frozen identities in Section 1 and the review bindings. The linked review roles are CM author for BC, BC author for EE, and EE author for CM. Their actual verdict declarations support the updated reporting state. This check does not relabel the two newly inspected review prefixes as complete semantic reads by this integration reader; root's complete reading of those reports is separately recorded by root.

**Limited final readback disposition: consistent at the three final integration identities above.** The pending-state action identified in Section 6 has been completed. No further integration correction is requested. This append used only exact text reconstruction, identity comparison, and the stated reporting-scope reads; no mathematical program was executed and no author manuscript was changed. It is still a synthesis consistency check, not a fourth independent theorem review or a claim that the original critical-field problem is solved.
