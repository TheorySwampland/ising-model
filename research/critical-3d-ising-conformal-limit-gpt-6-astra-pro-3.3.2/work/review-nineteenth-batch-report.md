# Final independent review of the nineteenth-batch reports

Date: 2026-10-07. Reviewer: peer-unit audit branch. This is a report-to-proof consistency check, following the separately recorded complete proof reviews. It does not repeat the main proofs, rerun numerical checks, or revisit old status history. The reviewer changed no main manuscript, README, status or other unit.

## 1. Exact scope and final identities

The README was read only through its new nineteenth-batch material; reading stopped before the eighteenth-batch heading. In `output/status.md`, the nineteenth-batch block was read through its closing original-target boundary, including the subsequently added Section 4.1; reading stopped before the eighteenth-batch heading. In the root reconstruction, the reviewed scope is Section 6.1 and complete Sections 7–9. The earlier root proof sections are not newly certified by this report review.

The following hashes identify the exact UTF-8 sections actually reviewed, preserving their original newlines and excluding the next eighteenth-batch heading:

| Reviewed section | Bytes | SHA-256 |
|---|---:|---|
| README.md — opening and latest nineteenth-batch block | 6176 | `777d96ba7b3aa0eff0520b188274a31fd6eb7655de2334f43fcea5e46e91fede` |
| output/status.md — nineteenth-batch block only | 11356 | `5deabbf55e718150097eeafdb66a3ab8c3b484f4e34a7091f9c1e4ac3b5d764a` |
| work/review-nineteenth-batch-root.md — Sections 6.1 and 7–9 | 10165 | `3eac759ca1c1e227bda4e84c58acc2a716707bfebd806adecd2a4bf01959526b` |

For identification of the containing root document, `work/review-nineteenth-batch-root.md` is 26261 bytes, SHA-256 `f8a50b1af917747fd3787f1fc403006847cc75987756a298f3d9914921f42ce2`, Git blob `f555b0722dd541691ed00ce419be2eacd26ecc05`. This whole-file hash is an identity record; it does not enlarge the reading scope above.

## 2. Requested clarifications and final resolution

Four short clarifications were requested, and the final text was reread after all were incorporated:

1. The README now defines \(\Gamma_N\) as **any fixed-\(N\) subsequential scalar response** obtained from the finite-source/free-volume experiments. It says explicitly that every such limit obeys the displayed bound. This no longer suggests an already constructed unique infinite Gaussian deletion law.
2. The status and root Section 6.1 qualify relative integrability by measurable scalar selections or their common integrable majorant, exactly as H34 requires. An arbitrary potentially nonmeasurable selection is not integrated.
3. The README gives the domain \(0<|z|\le Z\) for the \(\log H_N\) error estimate. The logarithm is not asserted to be defined at zero tilt.
4. The status says that the occupancy **lower bound guarantees** order-one loss at \(m\asymp N^3/\chi_N\). It does not assert that this is the true earliest loss horizon or a two-sided estimate of that horizon.

No correction remains pending in the final reviewed sections.

## 3. Deletion response and old-result attribution

The reports retain the exact distinction between the direct deleted-source contribution, the surviving-row response, and the covariance decrease whose two endpoints both survive. They use the actual pair-current experiment and current remainder variance, and the root reconstruction displays the correct \(V_A^2Z_A^2\) activity denominator. The interval \(s_A\le\delta_A-\Gamma_A\le2s_A\), the original-Gaussian \(C/N\) error, the fixed finite-history statistic passage and the stopped-remainder estimate agree with the independently reviewed H28–H35.

The reports do not promote the response into a scale-uniform lower bound. The sparse critical-source example remains a source-uniform sharpness statement and is explicitly distinguished from one fixed smooth Gaussian probe. The unproved ratio contraction remains unproved; its negative activity summand is described only as an obstruction to a termwise proof.

The single-pin cubic algebra, old AP5–AP6 relative projection estimate, PR20–PR22 and continuous-center complete Gaussian balance are credited as inherited results. The new claims are the indicated interfaces and lattice/source derivations, not a reannouncement of the previous scalar evolution.

## 4. GS10 and GS12 keep different quantifiers

The reports state the exact lattice balance with its signed residual and preserve the error bound. They do not give the residual an unproved sign. The principal difference remains the original Gaussian radial cross response modulo that controlled error. Reflection evenness and positive semidefiniteness are correctly described as insufficient to determine the centered mixed sign. The lower bound on gradient variance gives an upper bound on covariance loss, as stated.

The fourth-order test \(d_N\ge c_NB_N/3\), with its retained error, is restricted to pointwise domination for all sufficiently small tilts or an error uniform at the common \(z^4\) scale. It is not inferred from arbitrary separately integrable errors for each fixed nonzero tilt. The sufficient positive-variation premise GS12 is explicitly unproved. If it held at a countable set of nonzero tilts accumulating at zero, nonnegativity of \(H_N\) and the retained entire-MGF compactness would give one Gaussian-source scalar law's full-sequence convergence. The reports correctly retain non-Gaussianity, a determining field family, fixed pure-power amplitude and the conformal hierarchy as separate obligations.

## 5. CT7 is a valid complete-source use with a limited range

The reports preserve the true original ordered list, repeated labels, odd normalization, exterior total counts and indexed marked partition. The exact repeated-label expectation and the near-label estimate match CT2–CT5. They fix the Taylor cutoff first, take the scale limit second and remove the cutoff last. Consequently the qualitative complete-source transport over every \(0<\zeta<1/54\) root window is legitimate, while no unspecified growing-order constant or all-order inverse-logarithmic rate is asserted.

Root Section 8 also correctly states the two additional uses checked in the transfer review: uniform integrability of the occurrence count passes the marked-root expectation \(\Omega=EK\), and the specific inner-edge parity-score RN operation preserves labels and exterior total counts. The latter controls its particular covariance with a function of that preserved record. It neither preserves the full original marked partition under edge resampling nor creates arbitrary local/exterior independence.

The reports keep this small-window, single-source-scale transport separate from the macroscopic radial pairing. Its errors cannot be summed over order \(N/h\) windows using the proved bounds. The improvement from \(CM^9/N\) to \(CM^8/N\) affects the HI outer tail only. The retained-color multi-hole signed measure and required \(L^{-2}\) estimate HI43 remain unproved.

## 6. Later 3.3.5 intake: consistency of the bounded summaries

The newly added README paragraph, status Section 4.1 and root Section 9 were compared with the complete two **audit notes**, whose exact final identities are:

- `input/batch19-peer-3.3.5-audit.md`: 13966 bytes; SHA-256 `d94bec9ced303de8deb33c8de61d0b12ad78271c35f294711faba255438bfaf7`.
- `work/review-peer-3.3.5-native-transfer.md`: 8840 bytes; SHA-256 `96a0f656f44d03c2ad40e910cfc7bc6e42f232feca53a32c2a825d25ba389f8b`.

This report review did not reread their original peer proofs, reconstruct the middle continuous-rotation chain, or independently validate the missing HQ source. It checks that the summaries accurately report the scopes already recorded by those independent auditors.

They do: the homogeneous critical-state anisotropic fusion conclusions are upper bounds with powers \(-3\) and \(-5/2\); the faster Dirichlet transfer retains HQ as an unadopted premise; the native full-cylinder positive transfer is kept separate from the given-law symmetry transfer conditional on the prior rotation theorem. The thermal comparison concerns sufficiently small fixed-Schwartz \(N^{-2}\) coupling changes. It supplies neither an estimate for cutting the order-one incident couplings of an actual random component nor a lower bound on the surviving-pair response. The given-law fusion and normalization upgrades are not used to manufacture law existence. No new verdict on the entire rotation ancestry is attributed to this bounded intake.

## 7. Final report verdict

After the four stated clarifications, the final reviewed report sections agree with the already reviewed main manuscripts and the explicitly bounded new source intake. No remaining formula error, stronger unsupported limit quantifier, concealed change of source law or unsupported claim of original-target completion was found. This verdict concerns the exact sections and identities listed above, not unseen future edits or older retained history. No numerical test was performed or needed for this report-level check.
