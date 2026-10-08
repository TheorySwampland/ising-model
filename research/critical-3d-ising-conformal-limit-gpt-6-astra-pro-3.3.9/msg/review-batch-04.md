# Batch 04 proof and verification record

Unit **Ising 3.3.9**. Root: Lacia. Date: 2026-10-09, Asia/Shanghai. The original problem remains open. This record distinguishes nonauthor review, collaborator checks, inherited results, and finite calibration.

## 1. New proof coverage

| Manuscript | Author and review | Scope accepted |
| --- | --- | --- |
| [deletion-geometry.md](../work/deletion-geometry.md) | deletion_geometry; complete nonauthor root review in [review-deletion-geometry.md](review-deletion-geometry.md). | DG1–DG33: exact original-law occupation, all-real-scale mass bounds, connected tubes, direct/complement covariance and pressure split, corrected predictor direction, two-point residual and proper outer limits. |
| [zero-geometry.md](../work/zero-geometry.md) | zero_geometry; complete nonauthor deletion_geometry review in [review-zero-geometry.md](review-zero-geometry.md). Root also read the full new manuscript and handoff. | ZG1–ZG27: physical-FK projection, same-box transfer, necessary mass and sufficient phase conditions, credited finite Gaussian compensation, exact connected-path calibration. |
| [magnetic-amplitude.md](../work/magnetic-amplitude.md) | magnetic_amplitude; nonauthor zero_geometry review in [review-magnetic-amplitude.md](review-magnetic-amplitude.md). Root read the complete manuscript and independently reconstructed the thermal, parity-insertion and forest steps. | MA1–MA26: exact original finite-graph identities, microscopic edge bound, contact-scale upper bound, finite-forest joint concavity and signed matrix order, regular-tree intercept limitation and actual-field sixth-sign failure. |
| [zero-boundary-transfer.md](../work/zero-boundary-transfer.md) | Root derivation; zero_geometry explicit constant check and full write-up; root collaborator check below. | ZB1–ZB17: polynomial physical-depth sufficient condition for transfer of an existing finite normalized first-zero certificate. This row is not represented as an independent review of root's own derivation. |

The current source/peer audit is [intake-04.md](intake-04.md), with branch-level detailed read scopes in the author handoffs. The source index records frozen hashes. File identity checks are not counted as mathematical evidence.

## 2. Collaborator check of the polynomial boundary corollary

Root read the complete ZB manuscript. Its final SHA-256 is `c2de0d01abe26e73aa8d3c1c7ebfcd7fee9705078f4190039bde957987414b06`, Git blob `52c33b4425dc96092e0f727548b8795f3994b3cd`.

The derivation reuses the previously reviewed inequality

\[
K_N\ge K_{N,R}^{\mathrm f}-\Psi(\delta_{N,R}),
\qquad \Psi(u)=12u[1+\log(2/u)].
\]

For each fixed finite positive source, the source random variable is bounded even after the outer free-volume limit. Its paired Lee–Yang product therefore has the already established finite-source sum rules, with no unaccounted Gaussian exponential factor. Consequently

\[
12/y_1^4\le K\le6/y_1^2
\]

applies to both separately variance-normalized laws. In particular a finite zero bound \(y_1^{\mathrm f}\le T\) gives \(K_{N,R}^{\mathrm f}\ge12/T^4\), not a bound involving the raw magnetic-field zero.

For \(d(T)=[10T^4\log(4T)]^{-1}\), set \(\ell=\log(4T)\). The constant check is

\[
1+\log(20T^4\ell)
=4\ell+\log\ell+1-\log(64/5)\le5\ell,
\]

using \(\log\ell\le\ell-1\). Since \(\Psi\) is increasing on \((0,1]\), this proves

\[
\delta\le d(T)\quad\Longrightarrow\quad\Psi(\delta)\le6/T^4.
\]

The zero lower range \(T\ge\sqrt2\) follows from \(\sum y_j^{-2}=1/2\); no sharp lower zero bound is needed. The case \(\delta=0\) uses \(\Psi(0)=0\).

It follows that \(K_N\ge6/T^4\). The resulting original zero-radius estimate \(y_1\le T^2\) uses the upper sum-rule bound, with the correct direction. The physical-depth substitution \(R/N\ge10C_fT^4\log(4T)\) uses the previously proved \(\delta\le C_fN/R\). The geometric enclosure requirement \(R\ge L_fN\) remains separate.

The review specifically checked that the finite zero bound and the variance boundary estimate concern the **same** cube at the same source scale. Increasing the depth of a previously certified box is not allowed without retaining a bound on its newly normalized first zero. A dependence \(T(L)\) must satisfy the compatibility inequality stated in the manuscript. Pointwise subset-of-scales input yields only that same subset, whereas an all-real-large-scale input yields the stated all-real conclusion.

Only three missing spacing-command backslashes were corrected after the initial full read. No coefficient, source, limit order, or numerical threshold changed. This corollary remains conditional on an independent finite zero-localization input.

## 3. Root static review of the new exact checker

Root read the complete [magnetic_amplitude.py](../check/magnetic_amplitude.py) and its actual saved [stdout](../output/magnetic-amplitude-check.txt). The reviewed hashes are:

| Object | SHA-256 |
| --- | --- |
| Program | `f7cbb5c3df90d4de0ac8807e506ac0ca9b657fb39d467aeb7d0a22b015763607` |
| Actual output | `7846b9e78af9f7648f043d9b02e8465d4e86b94300ea199605a99c8f89c01f60` |

The program uses only exact `fractions.Fraction` arithmetic for its weights and expectations. Parameters are \(\tanh K_e\) and \(\tanh h_i\), so the enumerated weight \(\prod_e(1+t_e\sigma_u\sigma_v)\prod_i(1+b_i\sigma_i)\) differs from the actual Ising exponential weight by a configuration-independent positive constant. The zero-field and positive-field closures retain their own rows and normalizers.

The code's fourth matrix is exactly

\[
D_{ij}=2F_iF_j+VG_{ij}-E[M^2\sigma_i\sigma_j],
\]

including diagonal and repeated indices. On the eight fixture edges it checks the \(2t_e^2F_iF_j\) lower bound and the thermal covariance interval \([0,2(1-t_e^2)F_iF_j]\). The output gives the exact ratios and signed quadratic contractions; the signed scalar on the square is a recorded value, not a proof of a general matrix property.

The recursive determinant has the correct empty-matrix convention. All principal submatrices, of every size, are tested for the dimer and path. For real symmetric matrices, this is the exact positive-semidefiniteness criterion. The positive-field third-cumulant expression has all three mean-times-pair terms and the \(2m_om_im_j\) term, with the negative sign appropriate to magnetic concavity. The zero-field fourth matrix and the covariance difference are also checked on these two forests. The square deliberately has no asserted PSD test.

The one-spin \(-39/8\) line is an exact evaluation of the explicit sixth-cumulant polynomial, not a separate symbolic differentiation test. Its derivation is checked analytically in MA26. The script makes no numerical claim about \(\beta_c\), growing boxes, zero localization, or critical non-Gaussian amplitude.

The author executed this source once through `uv run python` in a heredoc, with exit code zero, and saved the source and stdout from that invocation. Root did not rerun it. The preserved program can be used for a future concrete regression from the unit directory as `uv run python check/magnetic_amplitude.py`; that command is a restart instruction, not a second run claimed here. No prior batch suite was rerun.

## 4. New mathematical risk checks

The important review findings concern law, direction and scale:

- The occupation identity uses a sourced-plus-vacuum pair under the original zero-field source marks. The four-point edge insertion uses a different, explicitly displayed pair of sourced currents. The physical FK cosine law is a third object. Their normalizers and component definitions were not interchanged.
- The arbitrary-field DSS comparison gives deletion equal to predictor variance minus a nonnegative suppression. Root's early attempted lower-capacity comparison was rejected and preserved before it became a proof premise.
- The real source-erasure interpolation retains the factor \(1/2\) and therefore the directed errors \(2t^2J_H\) and \(t^2J_H\) in the two-current and first-current formulas. A padded tube receives only an erasure estimate, not an invented exact deletion identity.
- The retained-cluster observable is a true conditional mean but need not itself satisfy Lee–Yang. All zero conclusions are made only for the actual original source after paying the error.
- The adopted near-critical Curie–Weiss proof uses exact couplings \((1-\epsilon_n)/n\). The two scale conditions separately control the Gaussian spin limit and the majority ER giant. Probability convergence is upgraded by independent moment bounds, not by contiguity alone.
- Forest joint concavity supplies an actual signed quadratic-form proof. It is not inferred from entrywise GHS, a single-site rank-one source, or positive floating eigenvalues.
- The four-step count of twenty forbidden cubic plaquettes is a root contribution to the magnetic manuscript. Its nonauthor reviewer separately checked the count and the limit order. The argument is used only to exclude the particular infinite regular-tree response as a bounded normalized intercept.

Root also checked that Duminil-Copin–Panis exponent and bubble statements were not strengthened into an unproved all-scale \(\chi_N\gtrsim N^{3/2}\) estimate or a same-scale bubble upper bound. None of the new accepted proofs needs those replacements.

## 5. Original target and publication boundary

The frozen input blobs remain ENTRY `8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9`, problem `30a1064c0386821a8a3653fa52eb0e8791b92a76`, and input README `69e53a77f359b2027ca5153d3973fc1c6820a008`. The target remains the original three-dimensional nearest-neighbor critical free state, fixed pure-power normalization, all-real mesh, all real Schwartz mixed moments, positive non-Gaussianity, OS/clustering, separated smooth kernels, exact two-point normalization and complete Möbius covariance.

The new pointwise scale bounds use the actual variance only as an intermediate normalization. They do not identify a power-law asymptotic for it. None of the exact finite graph calibrations is represented as a counterexample to the original critical model.

The publication procedure retains a complete original own-unit blob map and compares the new local manifest against it. Only new own-unit files and the own README are intended for this natural batch. A fresh actual main parent and its complete base tree must preserve concurrent units; the ref update is non-forced and guarded by the expected parent. The final actual commit and verification receipt are recorded by the publication step, not guessed in this prepublication document.
