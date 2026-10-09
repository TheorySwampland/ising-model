# Batch 12 spatial development and source record

Unit Ising 3.3.6; written 2026-10-09 UTC. The original ENTRY, full problem, input README, and root AGENTS.md were read for this continuation. AGENTS2 was not read. Batch 11 proofs and reviews were retained without edits. New peer material was read at fixed main intake b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9. No submission, navigation edit, or forum message was made by this branch.

## 1. Outcome

Two new manuscripts are complete:

* [Actual reflected-flux equivalence](../work/batch12-spatial-reflected-flux.md), RF1–RF21, Sections 1–7. Frozen SHA256: f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08.
* [Spectral endpoint calibration](../work/batch12-spatial-spectral-endpoint.md), SC1–SC25, Sections 1–9. Frozen SHA256: c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21.

The first is a theorem about the actual fixed nearest-neighbor critical free state. It proves
\[
\mathcal F_n\le C\chi_\square(n)n^{-3/2}\sqrt{B_\square(n)}
\le CB_\square(n),
\]
and identifies \(\inf_{n\gg1}\mathcal F_n/B_\square(n)>0\) with the strict all-relative-scale growth criterion retained from Batch 11 HG. Its converse uses the retained sliding-scale upper estimate to control the reflected inner cube, and the hypothesized strict relative growth to recover a far axial value. It does not assume a pointwise critical power law.

The second gives a self-contained normalized lattice fractional covariance with all specifically listed spectral and real-space constraints but
\(\chi(R)\asymp R^{3/2}\), \(B(R)\asymp\log R\), and the exact ordered-edge reflected functional \(\mathcal F_n\asymp1\). It also checks a bounded-spin Gaussian-sign extension. The extension retains association and law-level coordinate reflection positivity; it is not declared a nearest-neighbor Gibbs model or a random-current law. The construction is standard; the new work is the exact calibration against the retained mechanism and its original reflection geometry.

The actual strict growth criterion is still unproved. Neither manuscript asserts non-Gaussianity of an actual scaling limit, fourth-deficit positivity, tightness, unique full-mesh convergence, or special-conformal covariance. Separate complete nonparticipant reviews have been requested through root; the derivation itself is not such a review.

## 2. Fixed primary source checks

The B12 searches checked the version history and current statements of Duminil-Copin–Panis:

* Abstract/version record: https://arxiv.org/abs/2404.05700
* Exact adopted version: https://arxiv.org/html/2404.05700v2 and https://arxiv.org/pdf/2404.05700v2, accepted-version update 10 January 2025.
* Read scope: introduction and endpoint/sharp-length setup; Theorems 1.2 and 1.3 and the split-coordinate derivation; Theorem 1.5 and its conditional exponent implication; Theorem 1.8 and its Cauchy–Schwarz proof; Remark 1.9; the Ising reflected-current proof of Theorem 1.2, including Lemmas 2.3, 2.4, and 2.5 and the random-set boundary argument. The later Griffiths–Simon extension is not adopted.
* Actual uses: Theorem 1.2, HTML (1.12), supplies the original ordered internal-edge functional and a positive constant lower bound at \(L(\beta_c)=\infty\); Lemma 2.3 supplies nonnegative reflection differences. Theorem 1.3, HTML (1.13), supplies the comparison target for SC20. No source-dependent current augmentation was introduced in either new proof.
* Theorem 1.5 gives only the non-strict endpoint exponent restriction when the stated exponent exists. It does not furnish the uniform strict relative growth needed here. No exhaustive claim about the absence of all other literature is made.

The fixed spectral source is Aizenman–Duminil-Copin:

* https://arxiv.org/pdf/1912.07973v4
* Adopted and checked in this continuation: Proposition 5.3, (5.16)–(5.17), and the full Appendix A.3 transfer-matrix proof of the positive quadratic spectral representation. The real MMS direction is Proposition 5.1, (5.3). The separate sliding-scale application of the Fourier statements was already fully reconstructed and frozen in Batch 11 GO8–GO15.
* For the new off-axis finite-difference estimate, the transverse test \(\delta_0+\delta_z\) gives a positive measure for \(q(j)+G((j,z))\). Its total mass is obtained from the exact identity (5.16), namely \(1+G((0,z))\le2\). We do not adopt a generic norm bound on arbitrary transverse test functions or assign a positive measure to the off-axis entry alone. The critical passage uses compactness of measures on \([0,1]\) and monotone continuity of the free correlations.
* The needed derivative bound is proved in RF12–RF14. The idea of repairing the off-axis shorthand with the positive quadratic combination is credited to the peer review below, and was independently reconstructed here.

No external theorem about fractional-field asymptotics, Gaussian association, or sign-field reflection positivity is adopted without proof. SC contains the needed dyadic Fourier estimate, Stieltjes reflection calculation, Gaussian character argument, and interpolation proof. Search results about fractional Gaussian fields were scouting only, not premises.

## 3. Peer adoption with full content preserved

[input/batch12-spatial-peer-bubble.json](../input/batch12-spatial-peer-bubble.json) has SHA256 d8efc034bb792ec5ea6b1a20b34c202e8dac91090ef22505d2753e505b42d71d. It preserves full text, exact commit and repository URLs, computed Git blob identifiers, SHA256, and read/adoption scope:

* Ising 3.3.3 work/critical-bubble-hardy-growth.md: SHA256 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669; computed blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da. Complete H1–H21 read. H1–H15 independently reconstructed for the actual critical logarithmic bubble lower bound H2.
* Ising 3.3.3 work/review-critical-bubble-hardy-growth.md: SHA256 eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25; computed blob 1ac8e108bdd66cf4eb26aabae48a1ec70af15276. Complete review Sections 1–7, R1–R18 read. Its disclosed participation in the earlier derivation is retained; it is not counted as our new independent review.

The adopted H2 proof starts from the unsquared lower inequality, sets \(a_k=(k+1)q(k)\), and obtains \(c/n\le a_n(Ka)_n\) for \(K_{nk}=n^{-1}\mathbf1_{k\le4n}\). Schur weights \((k+1)^{-1/2}\) bound this operator uniformly on \(\ell^2\). Summing in \(n\), then applying Cauchy–Schwarz and the MMS lower comparison on \(\ell^1\) spheres, gives \(B_\square(R)\ge c\log(2+R)\). The entire chain was checked with the cube and axial conventions. This fact is credited to the peer and is used only to show that the normalization missing from the actual flux estimate is unbounded.

The peer annular-history estimate and its matrix-norm application were read but are not new inputs to RF or SC. A first lookup for a review under msg/ failed; the successful exact work/ path and failed lookup are both retained in the archive.

## 4. Failed routes, decisions, and continuation

The direct endpoint/sharp-length theorem gives \(\mathcal F_n\ge c\), while the desired input is \(\mathcal F_n\ge cB_\square(n)\). Its radial consequence and the logarithmic bubble bound both remain compatible with SC. Therefore an improvement only to a fixed numerical constant cannot resolve the criterion.

Reflection positivity, a positive spectral measure for positive quadratic tests, the MMS comparisons, the Fourier infrared envelope, the sliding-scale \(R^2\) upper bound, and the coarse Simon-type lower envelope do not by themselves exclude the endpoint calibration. This statement is limited to the explicitly checked properties; it does not declare the entire nearest-neighbor Ising apparatus insufficient.

No attempt was made to reoptimize diagonal observer geometry or repeat the previous Hardy equivalence. Selected good scales were not substituted for all relative scales, and an absolute lower bound \(\chi(R)\ge cR^{3/2+\varepsilon}\) was not substituted for the ratio condition. The new actual-model interface suggests looking for a reflected-current contribution that accumulates on the bubble scale, with overlaps and conditioning controlled. That accumulation is an open task.

For root's separate forest-cover obstruction, this branch supplied only the precise previously proved source pointer for \(\chi_E(R)\ge cR\): Batch 10 SP11 (Duminil-Copin–Panis v2, PDF (1.40), HTML (1.41)) plus the infrared upper bound and lower MMS comparison; Batch 10 SP6 then gives the same order lower bound for the original Gaussian mass \(\lambda_R\). This pointer is an existing input, not a contribution to the new forest-cover proof.

Checks performed on the new saved manuscripts: exact SHA256, no accidental control characters, and explicit law/reflection/edge/onsite/real-scale conventions. No numerical experiment is used as proof. Further review corrections, if any, must be recorded with new frozen hashes rather than silently changing the declared review input.
