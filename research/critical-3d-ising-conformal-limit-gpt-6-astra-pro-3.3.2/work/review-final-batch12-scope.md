# Final batch-12 overview scope review

Date: 2026-10-06. Reviewer: Ising 3.3.2 law branch.

**Verdict: accepted as written. No scope correction is required in the four reviewed overview sections.** This is a final consistency review, not new research or a new proof certification. No checker, mathematical program, external lookup, later repository refresh, or publication action was performed. All author drafts and canonical files remained unchanged.

## Reviewed objects

All four overview fragments were read completely:

| File | Bytes | SHA256 |
| --- | ---: | --- |
| batch12-section-readme.md | 8196 | d93ece7e81e16c7986b5f924557e705b479944e2c8e9304953490e59914478aa |
| batch12-section-status.md | 15915 | 7e481d32266520f15af226e2cfb9a523a1720d8d7013682d2bb2cff72d69beda |
| batch12-section-audit.md | 13672 | 002f86b138e8ab76b3de7f2cb9a4295205291a24408c97767854b1b0eba0fea7 |
| batch12-section-checks.md | 3045 | 2540d8c18645cc14cc307e299e44db32bfaf936cdcf1bec8542e86083bf35eff |

The mathematical comparison read covered GD1–GD6, GD18–GD32 and the final provenance paragraphs of batch12-root-direct-component-response.md, SHA256 1e2e11261a57ed740166620742de3e8c2cc2a36f4aa88e4b9da93eb9753e09f1. In particular, GD22–GD32 were checked in full. The intervening deletion proof was not re-audited in this scope-only pass.

The three fixed-checkpoint late reviews used for comparison were:

| Review | Reading retained for this scope check | SHA256 |
| --- | --- | --- |
| batch12-source-review-late-odd-mixing.md | Complete text, including the exact geometry, primary-proof corrections, and Sections 7–8 scope | df99b9f0cbd0ab544f574006f46ad319e88c1833e71e35e11d4542ea01b373b9 |
| batch12-law-review-late-obstructions.md | Complete frozen law-branch review from this task; unchanged bytes reidentified | 26fb1969bb4ea1647a3d414821603d5f3cabe7455b8aedb81b6e3d98e6284bd7 |
| batch12-amplitude-review-late-folded-measures.md | Complete text, including the full-box subdivision and averaging boundaries | ecda7421da16ed2e11574450d4bbca2bb4ff3b82424132c545ab7a29c8ab6012 |

All three refer to the same mathematical peer checkpoint, 24a0185f8b342206a27ef52c0f932224f965604f. Their underlying peer texts were not fetched again for this final review.

## 1. Unconditional and conditional claims remain separate

The overview consistently retains the following division.

| Conclusion | Status correctly stated in the overview |
| --- | --- |
| Gaussian variance recurrence on a set of positive lower logarithmic density | Unconditional; threshold depends on the chosen density below \(1/4\). No all-tail lower bound is inferred. |
| The exact positive-radius exponential bound under \(\pi_N\) | Unconditional; its exact constant is distinguished from the actual pair-displacement law's all-width bound. |
| \(0\le\bar\alpha_{u\leftarrow v}\le Cz^2(G^2*\ell_N^2)(v)\le Cz^2T_N\), and weighted bounds \(Cz^4T_N\) for the two vacuum response measures | Unconditional actual-model inequalities. The status text explicitly refrains from claiming unconditional decay of \(T_N\). |
| Relative logarithmic integrability of the count-minus-\(J\)-parity response | Unconditional, using VC's \(O(z^4/N)\) remainder and the earlier native Binder lower bound. |
| \(B_N\ge cH_N/N^2\), the SC bounds for \(T_N/B_N\), and relative logarithmic integrability of each vacuum response individually | Conditional on Gaussian regular variation with \(3/2\le\alpha<2\), equivalently \(p=3-\alpha\in(1,3/2]\). |
| Relative logarithmic integrability of the individual complete-mixture rooted total-connection covariance | The same conditional status; the \(1/(NB_N)\) term is unconditional, while \(T_N/B_N\) uses regular variation. No sign for that covariance is inferred. |

The endpoint \(p=3/2\) retains the full sum
\(1+\sum_{j\le\lceil2N\rceil}L(j)^2/j+L(N)^2\). It is not replaced by an unjustified endpoint asymptotic. The SC spatial consequence is explicitly a two-sided comparison, with no claimed pointwise or angular amplitude.

The GP source normalization is described correctly: the actual native and independent augmented experiments use the same variance, and the direct proof of \(B_N\ge cH_N/N^2\) needs only the retained source-distance inequality, summable axial path energy, and positive radial annulus mass. It does not assume the new pointwise lower comparison.

The normalization \(\mathscr D_N(z)\asymp_Z z^4B_N\) is used uniformly for \(0<z\le Z\). The overview does not downgrade this exact same-scale comparison to a small-\(z\) expansion. It also preserves the location-dependent scored edge and the weighted spatial norm.

## 2. The old fixed-odd-source qualitative gap is correctly retired

The new late review accepts qualitative comparison of exterior integer total counts, jointly with the finite root-port partition, for fixed near roots in a fixed inner box and a fixed odd number of distinct remote ports. The ports need no mutual separation or diameter bound. The overview correctly credits this result, its relative multipoint consequence, and qualitative vanishing of the individual normalized rooted covariance.

It no longer lists that qualitative fixed-source conclusion as open. It explicitly treats contrary descriptions in frozen earlier notes as historical. This is the appropriate retirement of the gap.

The retained limits are also correct: there is no logarithmic-integrability rate for the pair-current modulus, no colored-current TV identification, no uniformity over a growing macroscopic root displacement, and no automatic passage to an unbounded Taylor list with repeated and internal labels. The audit accurately notes the missing cross-list covariance term and does not describe the polynomial fixed-source-count dependence as an insurmountable obstacle to future averaging. TA and GD keep their separate complete-source proofs.

## 3. Finite obstructions and folded factors are not overextended

The overview calls the matched-port example a finite obstruction and specifies that its hidden center is unmatched. It does not claim a complete matched two-point matrix. The homogeneous thin cubic realization and the inhomogeneous exact-\(g\) realization retain their different hypotheses.

The folded factor \(\Xi_C\) is retained in the change of measure. Its area-exponential lower bound is correctly attached to the full homogeneous boxes after the specified subdivision and restoration of their edges. Neither the large factor nor the negative three-port record is promoted to a negative complete expectation or failure of source-weighted averaging. The spin-marginal/current-law distinction is preserved.

The CJN example is consistently restricted to the displayed auxiliary restricted-colouring assertion. It is not described as refuting the paper's main theorem or Shlosman's pointwise signs.

## 4. Original obligations are still explicit

The README and status preserve both distinct improper signed primitives:

- the centered variance-amplitude primitive, equivalently convergence of \(V_N/N^{3+\alpha}\) to a finite positive limit;
- the signed macroscopic surplus-radius primitive from
  \(\partial_{\log N}\log M_N(z)=-\nu_{N,z}(q_N-k_N)\).

Neither \(\zeta_N^i\) nor \(\mathfrak c_N^i\) is identified with the latter. The conditional local relative estimate therefore is not announced as a full-sequence scale-flow theorem.

The direct absolute sum over order \(N\) roots is described only as an insufficient upper bound: \(N^{3-2p}\), or \(\log N\) at the endpoint. It is not presented as evidence that the actual signed macroscopic cancellation fails.

A persistent non-Gaussian anchor, full joint-field uniqueness, the final OS conjunction, and Möbius covariance remain expressly unresolved. The Gaussian regular-variation hypothesis itself is not claimed proved.

## 5. Execution and provenance

The checks fragment treats its three source and four colouring fixtures as checks of finite identities only. It explicitly says that the later GD/SC/GP deductions and the final peer audits produced no additional checker runs. Hashes, JSON, local links, and scope checks are not labelled mathematical proof certificates.

This final scope review relies on the named archived replay review for the previously recorded execution facts; it does not claim a fresh replay. The source audit distinguishes full, targeted, inherited, and unavailable primary readings, including the inaccessible full publisher text. No new reading-depth claim or mathematical result needs to be added to the four overview fragments.

The reviewed overview is suitable for integration within these exact hypotheses and boundaries.

