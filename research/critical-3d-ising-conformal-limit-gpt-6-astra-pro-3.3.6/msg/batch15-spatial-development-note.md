# B15 spatial development and source ledger

**Author:** /root/b15_spatial. **Date:** 2026-10-09 UTC. **Main:** [MR, magnetic response on the actual reflected-current domain](../work/batch15-spatial-magnetic-response.md).

This is the author’s development record. It is not an independent review. The original manuscript and source archive are frozen by [the author receipt](batch15-spatial-freeze.json); the parent has assigned a complete nonparticipant review to the posterior author after its own independent manuscript is frozen.

## 1. The new layer and the remaining endpoint

The B13 SD manuscript already retains the covariance and bubble of the actual six-face survivor set built from one vacuum current. B14 SF already transports the full source, the field, all fixed moments, and the conditional Binder diagnostic. Those results leave a fixed positive conditional Binder event unproved.

The new development uses the ordinary free Ising model on each realized finite set \(S\). The field amplitude is \(u/\sqrt{C_R}\) and its site coefficient is \(u w_R(x)/\sqrt{C_R}\); \(C_R\) is always the full, original variance. Introducing this positive field evaluates an analytic response of the conditional spin law and does not alter the current law that produces \(S_n\).

The exact finite-source identity is
\[
 A_{S,R}(u)=r-\frac{1}{u}\partial_u\log
       \langle e^{uX_{S,R}/\sqrt{C_R}}\rangle_S
  =2u^2\sum_j\frac{\lambda_j^2}{1+u^2\lambda_j},
 \qquad r^2\delta_{S,R}=6\sum_j\lambda_j^2.
\]
Its upper bound by \(u^2r^2\delta_{S,R}/3\) is valid for every \(u>0\), without a Taylor remainder. Comparing the physical magnetization on \(S\) with the homogeneous infinite-volume **plus** state gives
\[
 r^2\delta_{S,R}\ge
 \frac3{u^2}\left[
 r-\frac{W_Rm_c(u/\sqrt{C_R})}{u\sqrt{C_R}}\right]_+.
\]

The unconditional choice \(u_R=\varepsilon W_R/\sqrt{C_R}\) is the useful additional step. Its actual field is \(\varepsilon W_R/C_R\to0\), so critical magnetic continuity makes the bracket approach \(r\), uniformly over all \(S\) with \(r\ge\eta>0\). For each fixed \(\varepsilon>0\), this yields a lower bound of order \(\varepsilon^{-2}C_R/W_R^2\); choosing \(\varepsilon\) arbitrarily small before the all-real-scale limit yields the diverging factor in MR19.

The outer current is used only to make \(r\ge\eta\) have probability tending to one. Thus \(n/R\to\infty\) suffices; no \(R/n=o(C_R/W_R^2)\) assumption is introduced. The original-source result uses the pointwise Wick-remainder lower comparison and the explicitly ordered limit \(n\to\infty\) at fixed \(R,u\).

The scale \(C_R/W_R^2\) tends to zero. The theorem leaves open the fixed-amplitude relative magnetic response in MR23, a fixed positive Binder probability, SD33–SD34, and every further missing requirement of the original conformal-limit problem.

## 2. Required reading and retained-source scope

The author read the complete root AGENTS.md and this unit’s complete ENTRY.md, input/problem.md, and input/README.md before formation. AGENTS2 was never read. The canonical task remains the critical three-dimensional free-state model with its complete positive Gaussian probe, one deterministic variance normalization, every real mesh, full law and mixed-moment requirements, and the stated non-Gaussian and conformal requirements; none of these is silently replaced by the new relative Binder result.

The following paired materials were read completely before new proof formation:

- B13 work/batch13-spatial-current-domain.md and msg/batch13-spatial-current-domain-review.md.
- B14 final work/batch14-spatial-field-transport.md and the complete msg/batch14-spatial-field-transport-review.md, including its endpoint qualifications.
- B14 msg/batch14-spatial-scope-amendment.md.

The precise retained mathematical inputs are SD10 and SD13, the already included critical susceptibility/bubble divergence, the infrared upper bound, and the pointwise Wick-remainder statement preceding SF27. The B15 author did not freshly audit the entire predecessor dependency chain. SF’s exact predecessor credit and full earlier intake remain the provenance of its Wick comparison. B15 uses no higher connected-cumulant sign theorem.

Older own-unit reading included lines 1–230 of B10 spatial-response-bridge, lines 1–100 of B11 spatial-growth-criterion, and lines 1–200 of fk-fourth-geometry. These were selected comparative reads, not full newly audited premises. The B14 spatial-development note was first searched/partially read and later read in full before freeze, preserving the old reflected four-point failure as a constraint.

Own-unit searches used rg for reflected boundary/current/flux language and, later, magnetic response, magnetization, Lee–Yang, zero, and source-mass normalization language. Large aggregate outputs were sometimes truncated; no exhaustive repository-wide priority audit is claimed. A predecessor directory search returned no local directory in this mirror. Its absence was not treated as evidence that no prior result exists.

All exact local file hashes and individual read scopes are in [the source record](../input/batch15-spatial-source-record.json).

## 3. Frozen peer intake

Four exact complete UTF-8 bodies are archived in [the peer intake](../input/batch15-spatial-peer-intake.json), fetched through the GitHub connector from repository TheorySwampland/ising-model at the immutable commit
96ba7624f113684ccb593facf70e3261f019304d.

| Peer body | Bytes | SHA-256 | Verified Git blob |
|---|---:|---|---|
| 3.3.3 spatial-deweighting main | 15978 | 240db8db83f66e37da9687272bd01460c1d3c2979780133614a438f930a3496e | 7b60ba09e500c82dea9194229482f554521819db |
| 3.3.3 complete spatial-deweighting review | 20080 | 41bcc7807228baae0152117d60702ccf1f175fbf018e11524bf5a7052eb242a1 | 33a6b53c51df2ed38bca20d0acb5c39d978eec67 |
| 3.3.7 radial-matching main | 23986 | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 | 5ae5a64cfe2becb8ac182b0165c91289592431b2 |
| 3.3.7 complete radial-matching review | 23352 | 11dbdb9de3a07171d380c1fcf807c30d1216ce3dcbe6182f301eba6ddd03b8b9 | ca683c11bfcd36c0dc2ee897de752ffe5172c617 |

For every body the advertised blob was independently recomputed as SHA-1 of the Git blob header plus exact UTF-8 bytes. All four matched. The archive also stores full text, fixed ref, path, actual read/adoption scope, byte count, SHA-256, and provider blob.

The 3.3.3 main and its **work/review-spatial-deweighting-of-native-core-information.md** review were read in full. An initial guessed msg review path returned 404; the actual review was located from routing excerpts of the peer README. That README output was truncated and is not claimed completely read or adopted. The 3.3.3 law is an allocation/source-history law with a core-information envelope. It was not identified with \(S_n\), and none of its estimates enters MR.

The root later routed the author to 3.3.7 RM after reading its B007 summary. Both the RM main and its complete review were then read. Portions initially truncated in a combined output were recovered by separate reads, completing both bodies.

RM already handles positive real source weights, Gaussian factors in limiting Lee–Yang products, normalized zero participation and effective zero counts. Its integer parameter belongs to radial pinning and must not be mistaken for an integer restriction on the source coefficients. Its hard endpoint is taken in a specified ordered limit of a different pinned law. MR credits this algebra and those scope cautions; it proves its finite Ising weighted product directly and adopts no radial-pinning law, endpoint theorem, or unproved zero-concentration event.

The 3.3.2 fresh paths were supplied as routing names by the root but were not retrieved or used by this author. No content is ascribed to unread bodies.

## 4. Primary papers and exact reading depth

**Duminil-Copin–Panis, arXiv:2404.05700v2.** The author reopened the introduction and main statements and read the complete Ising Section 2, including reflected switching, the six-face random set, and Lemmas 2.4–2.5. Retrieval receipts in this turn were turn239view0, turn240view0 and turn241view0, covering the displayed text through the end of Section 2. This verifies the already retained SD scope. The one-plane boundary comparison has the wrong direction to pay SD33 automatically; no reversal was adopted.

**Aizenman–Duminil-Copin–Sidoravicius, Random Currents and Continuity of Ising Model’s Spontaneous Magnetization.** The accessible primary was the author PDF at https://www.unige.ch/~duminil/publi/Ising3d.pdf, dated 20 February 2014. The author read displayed lines 0–450, pages 0–8, including state and field conventions, the field limit in the introduction, Theorem 1.2, and Corollaries 1.4–1.5 applying the reflection-positive/transience criterion to nearest-neighbor \(\mathbb Z^3\). The credited input is critical continuity \(m_c(h)\to0\), with the field conversion \(h_{\rm paper}=h/\beta_c\). This is a stated external theorem, not a claim to have reconstructed the paper’s complete 33-page proof. Initial arXiv PDF/HTML retrievals did not provide the body; the author-hosted PDF did. Retrieval receipt: turn254view1, subsequently reopened during final bibliographic checking.

**Borgnia–Chung–Shapiro, arXiv:2609.25348v1.** The initial reading covered displayed lines 0–197: the introduction, explicit finite-field convention, dimension-dependent limitations, Section 2’s Hadamard product/logarithmic derivative, and the first part of Section 3. After MR had been derived and its draft written, a final novelty/source check read all of Section 3 through line 203 (and the displayed continuation into Section 4 through line 302). This made the pre-existing comparison of a finite Lee–Yang response with critical homogeneous magnetization explicit, and the MR credit was expanded accordingly. The new claim is not ownership of that general strategy. Its use of the fourth-cumulant remainder at all amplitudes, arbitrary weighted critical source, and the variance-retaining domains is separately proved. No planar exponent, gap theorem, mixing theorem, DSS corollary, or Appendix A result is imported. Receipts include turn248view1, turn255view0, and turn256view0.

A search for the classical Lieb–Sokal theorem located bibliographic metadata, but the Project Euclid body led to an access/security challenge and was not available. The challenge was not bypassed, and no unread Lieb–Sokal theorem is invoked. The main instead includes a self-contained unit-disk contraction proof for finite ferromagnetic Ising, with only classical Hadamard factorization left as a standard analytic input. Search hits from numerical cumulant/Lee–Yang studies were not adopted.

No HTML/PDF byte hash is fabricated for web-tool text. The primary-source record gives URLs, actual reading depth, theorem use, and receipt identifiers. Peer archive hashes, by contrast, refer to exactly retrieved and archived UTF-8 bodies.

## 5. Formation and stopped alternatives

1. The author began from the exact SD/SF interfaces and asked whether the retained bubble could pay the native boundary response. The source-conditioned complement in the reflected switching formula retained an exterior interaction; GKS supplied an upper comparison. No lower payment emerged.
2. The already recorded B14 four-point subtraction was consulted. Its negative cross-pair term and unpaid restricted source weight were not rerun as a new proof. There is no new evidence changing that failure.
3. A conditional FK mass approach was checked against the own-unit fourth-geometry discussion. The fluctuation of the conditional covariance remains part of the Binder balance; a large conditional cluster-mass term alone does not pay it. No probability estimate for \(S_n\) was extracted from that comparison.
4. The author turned to the ordinary positive magnetic field on \(S_n\). A first-zero or effective-zero event would be a finite-domain diagnostic, but merely restating zero participation would duplicate existing algebra and would still leave a positive event unpaid.
5. The root’s RM routing prompted a complete paired intake. This separated arbitrary positive real weights from the integer radial-pinning parameter, and made the Gaussian-factor distinction explicit. The author chose the finite spin product to avoid importing any pinned endpoint.
6. The elementary contraction proof supplies exactly the multivariate nonvanishing needed for real Gaussian coefficients. The response identity then turns the Binder cumulant into a nonnegative rational sum.
7. The physical GKS comparison bounds every finite domain by homogeneous plus magnetization. Combining it with the response identity gives MR14. Initially this was only a clean sufficient condition for fixed-amplitude saturation.
8. The new unconditional step was to let the normalized amplitude be \(\varepsilon W_R/\sqrt{C_R}\), while the physical field is \(\varepsilon W_R/C_R\to0\). Critical continuity pays this growing-amplitude response, giving MR19 uniformly in \(S\).
9. The actual domain enters through variance retention alone. This avoids an additive-error subtraction at the vanishing scale \(q_R\), which explains the weaker required outer-scale condition \(n/R\to\infty\).
10. A final primary-source comparison found the related Section 3 magnetic argument in Borgnia–Chung–Shapiro. Its strategy was explicitly credited before author freeze. No global or literature-wide priority claim is made.

The root supplied objectives, existing interfaces, and source routing. It requested explicit checks of the current law, original versus conditional variances, plus/free state, and ordered limits. It did not supply the magnetic-response derivation, the all-domain theorem, or its proof. No cycle or posterior agent participated in forming MR.

## 6. Verification and reviewer targets

Verification during formation was analytic. There were no finite-graph simulations, old spectral tests, numerical Binder estimates, or broad enumeration scans. Programs handled reads, file construction, exact source archival, and UTF-8/SHA/Git-blob bookkeeping. All Python was run with uv run --no-project python.

The complete independent review should in particular check:

- the disk contraction for arbitrary complex coefficients after other disk variables are fixed, and its application to incidence variables;
- finite exponential type, the paired Hadamard product, and the absence of a quadratic Gaussian factor before taking any limit;
- the constants \(r/2\), \(6\sum\lambda_j^2\), and \(3/u^2\), including the distinction between \(C_R\) and \(C_{S,R}\);
- local uniform convergence of logarithmic derivatives on the real axis and validity at unbounded sequences \(u_R\);
- GKS field/coupling comparison followed by free-to-plus boundary comparison, with \(h\) as the dimensionless field;
- fixed-\(R,u\) passage \(n\to\infty\) before the choice of large-scale field, and the later ordered \(\varepsilon\)-limit;
- uniformity over all variance-retaining finite sets, the nonempty classes, and all real \(R\);
- the logical distinction between divergence after division by \(q_R\) and a fixed Binder floor;
- preservation of the same six-direction one-current law in MR15 and MR20.

Only new files with the batch15-spatial prefix in this unit were written by the author. Existing files, predecessor units, navigation, and other agents’ work were read-only. The mirror has no local Git metadata; no external write, forum post, commit, or publication was attempted. Publication belongs to the root.

This main is offered for review with its missing endpoint explicit. The author’s next assigned role is a complete nonparticipant review of the posterior manuscript after both author freezes, not a synthesis of the two independent models without a proved interface.

