# Batch 13 spatial development and source note

Unit: Ising 3.3.6. Developer: Batch 13 spatial contributor. Date: 2026-10-09 UTC. The new manuscript is [bubble and original-source retention in the reflected current domain](../work/batch13-spatial-current-domain.md), SD1–SD35, Sections 1–8.

The mathematical manuscript is frozen at SHA256
\[
\texttt{3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1}.
\]
It contains 24,407 bytes. This development note is not an independent review and confers no PASS status.

## 1. Task, read scope, and repository boundary

The repository root AGENTS.md and this unit's ENTRY.md, input/problem.md, and input/README.md were read completely before development. AGENTS2.md was not read. The original task is unchanged: the specified critical nearest-neighbor zero-field free state, one fixed pure-power spin normalization, all meshes, all real Schwartz mixed moments, non-Gaussianity, the complete OS requirements, smooth normalized separated kernels, and the stated full Möbius covariance.

The preceding published checkpoint is commit [009526ef8b64a2f777a3fdf6db9b485290c2c8dd](https://github.com/TheorySwampland/ising-model/commit/009526ef8b64a2f777a3fdf6db9b485290c2c8dd). The coordinator supplied fresh peer-intake main [ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0](https://github.com/TheorySwampland/ising-model/commit/ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0).

The frozen predecessor remains 11f4cb071a9f4fc96087f31676fd34b64c152979. Its ENTRY and the relevant status/routing portions were inspected through the saved read-only frozen cache. The initial aggregate command returned a truncated very large status/routing output; it is not recorded as a complete read of those two large files. No theorem was adopted from those partially read files in this batch. The active mathematical dependencies are the precisely listed unit manuscripts and primary current statements below. No other unit or older manuscript was modified.

The following local files were fully read, not inferred from their summaries:

| File | SHA256 | Use |
| --- | --- | --- |
| B12 reflected-flux manuscript | f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08 | Exact original flux, kernel tail scope, and existing flux/growth equivalence |
| Its complete nonparticipant review | 885d4ccc0cda34e47e73dfb6bdbb5f226acf798d835706b715d33471a201a4db | Quantifiers, original plane boundary convention, and spectral repair scope |
| B12 spectral endpoint manuscript | c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21 | Limits of already used positivity and two-point inputs; no rerun |
| Its complete nonparticipant review | 9ec23b336d2222d0d353d146329417af116a64b57c24cb0321422589c7b9e374 | Entire auxiliary-law scope and omissions |
| B11 global-observer manuscript | ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081 | GO6, GO7, GO15–GO18 in their original-source scope |
| B11 growth-criterion manuscript | edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0 | Exact meaning of the still-open uniform relative growth |

B10 spatial-response manuscript SHA256 2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3 was additionally read through its Gaussian normalization, complete positive-definite mass lemma SP4–SP6, and surrounding boundary-row derivation. Only its fixed-dilation mass estimate is an additional direct dependency here. Reading retained proofs for their use is not counted as a new independent review of those old results.

## 2. Primary source and actual new mechanism

The fixed primary source [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), dated 10 January 2025, was opened anew. The read scope includes the model definition and sharp length, Theorems 1.2–1.3 and the displayed gradient reduction, and the **complete Ising proof in Section 2**, including current normalization, reflected switching Lemma 2.3, the six-direction random set, Lemma 2.4, and every factorization/switching step of Lemma 2.5. The later Griffiths–Simon extension was not used.

The primary finite-source current existence statement remains credited in exactly the canonical finite-source weak-limit form given in Section 2.1 and retained in earlier unit work. It is not re-proved from a separate existence paper here. The finite switching involution was checked directly, including the mixed half-current multiplicities and the forced plane hit after a source crosses the reflection. Those finite normalizations are the only graph representation imported into the new random-domain argument.

The original primary proof takes a lower constant from the sharpness functional of a random set and then bounds that response by the reflected two-point functional. The present work instead inserts a pair of sources into the **same six-direction set**, retaining the full random-domain partition function, and quantifies the susceptibility, bubble, and original Gaussian source variance that survive. Its new element is not the single-direction switching identity: it is the common-domain insertion stability, its controlled infinite-volume passage, and the quantitative consequences SD7–SD10, SD23–SD24 and SD35.

The surviving-domain bubble may also be interpreted by the standard finite double-current connection identity. That identity is derived in SD25 in the exact finite conditional graph; it is not used to replace conditional domain correlations by full-lattice ones.

## 3. Important proof decisions

The critical random set is not cylindrical: a plane connection can travel arbitrarily far in transverse directions. Passing a varying connection event directly through weak convergence would be unjustified. The proof therefore fixes a finite connectivity search first, takes the outer free-volume limit second, and only then enlarges the search. Because every domain is a subset of one fixed finite cube, the decreasing survivor sets eventually stabilize pointwise.

Likewise, the two-source reflected probability estimate is passed only as an upper bound. For each finite search event, use an exhaustion symmetric under its one plane and then enlarge the search. This avoids relying on an infinite-volume source-connection equality or on nonpercolation. Different directions use different finite symmetric exhaustions but the same canonical infinite current law. A finite graph invariant under all six offset reflections is neither available nor needed.

The common-domain factorization is proved by two deterministic graph facts. Every physical cross-edge of the survivor set has count zero. Changing any internal current counts, including their parity, changes only edges between vertices that avoid every reflected plane and therefore does not change the set. These facts retain the genuine exterior probability weight in SD15. Independence of the six removal events is not assumed.

For the squared correlation estimate, the valid direction is
\[
G^2-g^2\le2G(G-g),\qquad 0\le g\le G.
\]
The final step uses ordinary Cauchy–Schwarz \(\chi(r)^2\le Cr^3B(r)\). It never assumes the reverse inequality that remains to be proved.

The Gaussian calculation uses all original source weights in \(C_R\). The small outer Gaussian tail is paid with the already proved \(F_R(a)\le\lambda_R\); the inner image terms are paid with the same \(\lambda_R\). This yields relative error \(CR/n\) and leaves the original normalization explicit. The random-domain variance is an ordinary finite-graph variance, not a conditional spin variance under the current and not an observation posterior.

## 4. Failed extension and remaining physical target

The initial idea was to add a double-current cluster occupation count to the sharpness argument, since its mean is a bubble. Multiplying the existing argument by an independently sampled full-lattice bubble changes the joint law and supplies no valid inequality. The completed result keeps the currents on the actual surviving domain and proves that this domain does retain the bubble. It does not yet find a valid way to pay one boundary response per unit of retained cluster mass.

In particular, all of the following remain unproved:

* A uniform lower comparison of the expected sharpness boundary response with the expected retained bubble, SD33.
* Its stronger positive-probability finite-domain expansion form, SD34.
* Any reverse comparison between the expected random-domain boundary response and the full reflected functional in SD32.
* The actual-model positive normalized flux \(\inf_{n\ge n_0}\mathcal F_n/B(n)>0\).

The theorem does rule out a specific explanation of failure: the ordinary susceptibility, bubble hierarchy, or original positive Gaussian variance are not lost wholesale under the particular vacuum-current erasure when the source region is a small fixed fraction of the plane distance. If the normalized flux tends to zero along a sequence, the same physical finite domains have an unbounded retained bubble but a boundary response divided by that bubble tending to zero in probability, as precisely stated in SD35.

No new abstract auxiliary covariance or bounded-spin counterexample was constructed. The B12 calibration was read only to prevent attempts based solely on already exhausted two-point inputs.

## 5. Collaboration and review boundary

The coordinator assigned the physical reflected-current route and later received progress messages describing the discovered pair insertion, bubble retention, and original-source extension. No proof step, constant, or domain factorization was supplied by the coordinator.

The coordinator reported that the full fresh peer-tree difference contained no new manuscript routed by reflection, random domain, bubble, susceptibility, growth, or occupation keywords. A later routing pointer identified the different FK pivotal-mass interface in peer Ising 3.3.8 at ed22ecde. Only its path and a scope summary were received; its underlying proof was not read and no conclusion from it is adopted.

No numerical graph scan or old checker was run. The only code execution in this development was reading files and computing byte hashes for source binding. No test result is used as a mathematical premise. The new manuscript is to receive a complete nonparticipant review before canonical integration.

