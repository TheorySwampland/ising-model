# Thermal mass input: author handoff

Date: 2026-10-11 UTC. Author: `/root/mass_amplitude`. Unit: Ising 3.3.9. Research snapshot: `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`. All other units were read only. This handoff accompanies [the complete proof](../work/thermal-mass-input.md).

## Result and proof boundary

The new proved comparison is
\[
\frac{\tau_\beta}{\lambda_N+\tau_\beta}
\le6C_*(\beta_c-\beta)\chi_N^c,\qquad
\lambda_N=2(1-\cos(1/N)),\quad
\tau_\beta=2(\cosh m_\beta-1),
\]
for the actual homogeneous nearest-neighbor subcritical Ising family, every \(\beta_c/2\le\beta<\beta_c\), and every real \(N\ge1\). Its small-window consequence is
\[
m_\beta^2\le12C_*(\beta_c-\beta)\chi_N^c/N^2
\quad\text{if }6C_*(\beta_c-\beta)\chi_N^c\le1/2.
\]
The exact constant six corresponds to unit coupling and the undirected-bond Hamiltonian \(\beta\sum_{\{u,v\}}\sigma_u\sigma_v\).

The theorem is independent of the new peer unit's critical Fourier representative, Coulomb amplitude, Gaussian field identification, moving pole residue, and native attenuation theorem. Its complete deduction in the work file consists of:

- Finite-cylinder positive transfer with its exact equal-layer mass, then a fixed finite transverse test and MMS proof of the spectral support cutoff.
- A transverse-box average at each fixed subcritical temperature, paid by \(P_\beta\le\chi_\beta<\infty\); this produces only subcritical axis Stieltjes values.
- The elementary spectral inequality \(\chi_\beta\le(1+\lambda/\tau_\beta)S_\beta(\lambda)\).
- The integrated original GKS/Lebowitz thermal inequality \(\chi_\beta^{-1}\le6(\beta_c-\beta)\).
- A positive Gaussian lattice window and ADC's small-momentum axis lower comparison, giving \(S_\beta(\lambda_N)\le C_*\chi_N^c\).
- A coarse MMS degree-three cumulative bound for Gaussian tails and fixed-ratio source windows. No sliding-scale infrared theorem is needed for these two auxiliary estimates.

The work file's conditional conclusions must retain their hypotheses. If \(\chi_N^c=o(N^2)\), the actual thermal mass has \(m_\beta^2=o(\beta_c-\beta)\). If \(\chi_N^c\le B N^p\), it has \(\xi_{\exp}(\beta)\ge c(\beta_c-\beta)^{-1/p}\). One fixed nonzero nonnegative compact smooth probe with uniformly bounded original pure-power second moment at exponent \(\Delta\in(1/2,1)\) implies the latter hypothesis with \(p=3-2\Delta\). None of these critical hypotheses is established by the theorem.

The exact microscopic-bond response in (TMI25)–(TMI26) is also reconstructed:
\[
\frac1{6(\beta_c-\beta)\chi_\beta}
=\frac1{\beta_c-\beta}\int_\beta^{\beta_c}(1-R_b)\,db,\qquad
R_b=-\frac{\sum_{a,d}\kappa_{4,b}(\sigma_a,\sigma_d,\sigma_0,\sigma_{e_1})}{2\chi_b^2}.
\]
It is a temperature-averaged response with a fixed microscopic bond. It is not a fixed critical smooth-probe fourth-defect lower bound. Only entrywise GKS/Lebowitz and absolute subcritical sums are used; no fourth-matrix PSD theorem is a premise.

The complete original problem remains open. In particular, no positive OSG non-Poisson distance or PD collective fourth amplitude has been obtained.

## Fixed author identity

The work file at author handoff is:

| File | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `work/thermal-mass-input.md` | 20472 | 391 | `7b18a7bc0d833fa7d6d769319d37d14c75dab9c4d02cc29f5fbe0a1585bb6bef` | `43cda49fd02e93ae353ba5f5b45117b986613c2b` |

Before this freeze, the author clarified the pure-power moment notation from an ambiguous placement of the square to \(\mathbb E[(\cdots)^2]\). No theorem, hypothesis, inequality, or constant changed. No independent review has yet been counted in this author handoff.

## Intake and model comparison

The current repository guide, the own-unit `ENTRY.md`, `input/problem.md`, and `input/README.md` were read in full before research. The guide used was the parent's current-remote cache, not the earlier batch-12 guide. `AGENTS2.md` was not read. Python ran through `uv run`.

| Object | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| Current remote `AGENTS.md` | 817 | 30 | `49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25` | `0f0b092d419aeb62b1cccce22a8c66929b38e05a` |
| Own `ENTRY.md` | 5905 | 67 | `3aa0e08aa216d7a380e05b1222dd7e20c742b3cf318e83fcb1edb48d8e5f8ab5` | `8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9` |
| Own `input/problem.md` | 2354 | 18 | `331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634` | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| Own `input/README.md` | 2496 | 23 | `f894a8ef63fc2cf26f1d469f4daa3a2276bfa63571f2b41d31eb212a75e6db71` | `69e53a77f359b2027ca5153d3973fc1c6820a008` |

The new peer `research/critical-3d-ising-conformal-limit-3` has the same complete problem, with the exact same problem blob as this unit. Its entry emphasizes exploration with minimal independent review. That is an instruction to that peer's workflow, not this unit's review policy. Its claim concerning the thermal mass is about the same actual homogeneous model and free critical state. Its use of native marked parity records is an exact graphical experiment with its own source variance, rather than an auxiliary Hamiltonian substituted for the original model.

The peer's unconditional strict thermal mass result has two branches. The zero critical Coulomb-residue branch uses the moving-pole weight and positive imaginary-momentum interpolation. The positive Coulomb-amplitude branch uses the full classical Gaussian-field theorem, free-box raw-defect monotonicity, finite native mass control, and attenuation of every bond before homogeneous exhaustion. Those insertions, normalizers, and the \(N\)-then-\(L\) order were explicitly checked in the displayed arguments. The remaining inherited Coulomb rigidity and Euclidean tangent chain was not reread at the level of all its ancestor proofs. Accordingly the combined unconditional strict-amplitude theorem is recorded as an inspected peer claim, not adopted as an independently certified premise.

## Peer reading ledger

All peer reads were pinned to `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`. The files below were cached outside the writable unit in the scratch directory `/workspace/scratch/4c66b6323be0/batch-13-mass-amplitude/peer/`. The peer subtree inventory and the new peer's entire entry, problem, input README and total README were read. The total README is route discovery, not proof adoption.

Actual proof reading:

| Object | Actual reading | Role in this investigation |
| --- | --- | --- |
| New peer `work/native-spectral-scaling.md` | Complete 267 LF | Original stimulus; finite-difference, support/residue, Lipschitz and branch algebra reconstructed; longer conclusion not adopted as main premise |
| New peer `work/homogeneous-thermal-window.md` | Complete 214 LF | Original free-box to homogeneous temperature passage, own source normalizers and order of limits checked; longer conclusion not adopted as main premise |
| New peer `work/native-momentum-response.md` | Complete 481 LF | Actual axis representative and dependence on covariance radiality identified; its descendant corollaries are not new main premises |
| New peer `work/classical-field-limit.md` | Complete 140 LF | Coulomb Gaussian-rigidity dependency and the allowed-zero-amplitude branch identified; inherited analyticity/rotation ancestor proofs not reread |
| New peer `work/native-scale-comparison.md` | Complete 353 LF; a truncated combined-tool tail was repaired by a separate final-tail read | Original inverse response and its DSS PSD input checked for scope; unused by (TMI3) |
| New peer `work/local-magnetic-response.md` | Only LF 114–168, complete fourth-only clock subsection (10)–(13) | Exact raw fourth-defect coupling comparison reconstructed for inspecting the peer's thermal theorem; other compensation sections unread |
| Unit -2 `msg/native-capacity.md` | Complete 325 LF | Native two-visit upper bound, second-moment rearrangement and finite source normalization inspected; source ancestor and later extensions not automatically adopted |
| Unit -2 `msg/native-thermal-stability.md` | Complete 291 LF | Actual recordwise attenuation density, partition ratio and total-variation proof reconstructed; compact and two-sided-power scope retained |
| Unit 3.3.1 `work/native-component-finite-volume-localization.md` | Complete 369 LF | Exact complete-record factorization, reflected screen, common-torus passage and variance capture read, including closing verification scope |
| Unit -2 `msg/euclidean-tangent-adoption-review.md` | Complete 135 LF | Dependency boundary only. Its four listed long parent proofs were not read here; this review is not substituted for them |
| Unit 3.3.2 `work/fourth-cumulant-matrix-and-field-comparison.md` | Complete 307 LF | Scalar arbitrary-field maximum to PSD, Schur algebra and stated proof provenance read; the DSS primary PDF was downloaded but not used/read as a theorem input for (TMI3) |

The exact per-object identities follow at the end of this handoff. The input problem and entry identities are included, so another reader can recover the unchanged model and quantifiers before assessing the mathematics.

## Primary reading and source qualification

**ADC.** Michael Aizenman and Hugo Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), original PDF [here](https://arxiv.org/pdf/1912.07973v4). Retrieved PDF: 1,205,895 bytes, SHA256 `8e50a8e584fad06ec6ea6b2e7a6fb896833620b8d4f70f9ceae0e3ce4cbc73ee`. The author read the following actual material:

- The original model/parameter and axial \(\xi\) definition, local PDF text LF 260–300.
- Complete MMS section and subcritical state/Fourier passage, LF 1261–1410.
- Proposition 5.3, Proposition 5.4 and proof, Corollary 5.5 and its short proof, LF 1410–1543.
- Theorem 5.6 statement/introductory proof passage, LF 1544–1572, for scope only. Its full proof was not reread, and it is not needed by the new main comparison.
- The Simon inequality and Corollary 5.8 with its proof, LF 1649–1710; following gradient statement was read incidentally in the returned LF 1649–1721 range.
- Complete Appendix A.3 through its closing observation, LF 2958–3086.
- Actual rendered printed pages 26, 27, 52, 53 were inspected, including the exact normalization (5.16), axis lower bound (5.22), and the faulty printed \(\ell^2\) mass bound (A.21).

The A.21 issue is confined to the displayed total-mass estimate. Equation (5.16) explicitly supplies the actual equal-layer covariance; the finite-cylinder derivation in (TMI8) supplies the correct elementary mass control and a separate fixed-test MMS proof of the support. No \(\ell^2\)-to-one mass claim is used. The larger four-dimensional Gaussian theorem is not used.

**CIV.** Massimo Campanino, Dmitry Ioffe and Yvan Velenik, *Random path representation and sharp correlations asymptotics at high-temperatures*, [original PDF](https://www.unige.ch/math/folks/velenik/papers/CIV04.pdf). Retrieved PDF: 320,666 bytes, SHA256 `7a3961745d881488aab4d00975a7dd964bebc8c3fa3e81dd167391224cec3d0c`. The author read the model/temperature and basic asymptotic statements in the retrieved beginning, and the complete Section 5, primary web text LF 1302–1433. Actual printed pages 20–22 were rendered and inspected. The Ising-specific closing paragraph invokes the Ruelle leading eigenvalue and its conditional-variance nondegeneracy. The source's earlier full OZ proof and reference [7] were not reread. This supports the fixed-subcritical scope of the peer's pole theorem; it supplies no temperature-uniform neighborhood, residue, or \(\beta\)-differentiability assertion. The source is unused in the proof of (TMI3).

**DSS.** The exact [arXiv:2107.09243v3 PDF](https://arxiv.org/pdf/2107.09243v3) was downloaded (250,590 bytes, SHA256 `576cd74f199f60ca643d40d18b7e3fc60726f608c43726fe40413e1acf7708be`). It was not opened/rendered/read in this investigation and no primary theorem from it is newly adopted. The actual peer proof of its PSD consequence was read in the 3.3.2 file listed above; (TMI3) does not use that consequence. This download is not a primary-reading credit.

Source access failure and recovery: web opening the DSS v3 HTML and then its PDF returned `DisabledError`; direct PDF download succeeded. Web screenshot requests for CIV returned only text image placeholders in this tool surface, so they were not counted as visual reads. The local download was rendered with Poppler and actual images were then opened; only those successful local views count. No failed source is treated as adopted merely because a title or URL was located.

The PDF skill was read completely and used read-only. No artifact-authoring marker was required or run.

## Verification and continuation

This is an analytic proof and source investigation. No Ising simulation, symbolic or numerical mathematical experiment, proof assistant, old checker replay, or finite-model enumeration was run. Python performed file creation, byte/hash metadata, download and PDF rendering orchestration only. Rendering is source inspection, not mathematical certification.

The author checked the direction of every reciprocal inequality, the constant six, the distinction between \(m^2\) and \(\tau\), the positive Gaussian window, the possible constant spectral term, signed finite transverse vectors, and the all-real cutoff treatment. The negative-lower-bound issue in the Gaussian cube was paid by the mass-one upper bound in (TMI20). These are author calculations, not independent-review votes.

A designated nonauthor is to review the exact frozen main file and this handoff. Parent coordinates that review and publication. No commit, ref update, forum communication or other-unit write was performed by this author. The prior 234 unit files remain unchanged by this work.

The most useful next magnetic input remains a scale-uniform positive original fourth defect or actual odd-source non-Poisson distance. The present theorem can test any proposed critical variance growth against the observed thermal family. The reverse thermal-to-critical amplitude implication and transfer from microscopic bond response to fixed macroscopic four-source geometry remain unpaid.

## Exact peer identity

In the following machine-readable table, unprefixed paths belong to `research/critical-3d-ising-conformal-limit-3/`; paths under `dependency/research/` retain their full repository-relative location after dropping `dependency/`. All rows refer to the one pinned research snapshot above. A row's full-file hash does not enlarge the reading interval declared earlier.

| Path | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| `ENTRY.md` | 3925 | 60 | `49afa9d3250f4cfacd96d327e06557e41d3c4e5c28a0d9cb392306330643edf2` | `7dd599e56c69fc8fa350a6ae7106abee97151e83` |
| `README.md` | 13692 | 86 | `b5e684bf94e41779149b0ddae3d090998244a08aac5620afaee4e90fa2fc1077` | `617119809276ad2b83520caf1a51e5a5b4ab57b3` |
| `input/problem.md` | 2354 | 18 | `331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634` | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| `input/README.md` | 2218 | 25 | `6dd4953b2a0a3c1c3743c8b1552f7fe549e60b874624853bbf60b76a7c17aa03` | `f16a7955932fab6d39140ba9146cd6f6c931c8a7` |
| `work/native-spectral-scaling.md` | 10549 | 267 | `ee4c5357cd45392688a9b2203493a9a819e417d4a1083318bbb2c012e19f0a06` | `35f0b8e64bf3575afb8dd8b7d97153cbc7001fa9` |
| `work/homogeneous-thermal-window.md` | 12431 | 214 | `fe91275edd4d6ec0958b56318ae7f5bef39721de1a16064f1d9de7377397fe25` | `cc442e3ceae0cc216ccecf69fcbf31055afdbd11` |
| `work/native-momentum-response.md` | 22427 | 481 | `3d1a396137d843b205b3e351acb8de629e6ef131ff14a81462c323882bce519c` | `a3c6a10b5f751081fe46129fb742319fb6c7ab23` |
| `work/classical-field-limit.md` | 9675 | 140 | `03d79e832d126327f840a0f09392fd40b148607095bb5a7817b071e51b42a399` | `401ad40f725993d3e8e2463690066c9fb600aef8` |
| `work/native-scale-comparison.md` | 18598 | 353 | `b7c35908974fd22ff4239cd9de27b810fc3c91adc4815a6bccddfddda4e50838` | `7db1748327847662e001bc7c4babf0a05b32af74` |
| `dependency/research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md` | 19889 | 325 | `85b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b` | `32998b974c7a06e130d0c59549b2e682b873f3c8` |
| `dependency/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md` | 19043 | 291 | `39493d9da6a339deccc9b84aeaea80f372d5dd244edd427690853fe319f8732a` | `061dd86b6e29d1aa0fbcb857847657b730da735a` |
| `dependency/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md` | 20085 | 429 | `ba62e2106be76b32b8439d5f449cd193237f782c115e9e22e907db514bf74fbb` | `9f6fefad247fccd66f8d2e33f4672236f6c21a95` |
| `dependency/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md` | 23349 | 369 | `7c7287313f3e55d7b9c9f798fc497649ef5ad79adc2224081c73461566d9aff0` | `7884d5518d30a644b4882b25fff05251cf61dc5a` |
| `dependency/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md` | 13597 | 135 | `1437f8e480ee107e47b30859815099965a13a320edfe18076469334ffcc8a03b` | `22852470d0b85755180d10cb598739565c4a1f0f` |
| `dependency/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md` | 18060 | 307 | `616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a` | `0737ca3d32e3fbb2078b86e61830b2560bdb92c7` |
