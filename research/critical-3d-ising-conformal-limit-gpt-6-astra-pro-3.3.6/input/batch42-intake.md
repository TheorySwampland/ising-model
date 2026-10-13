# B42 source and author audit

Unit: Ising 3.3.6. Date: 2026-10-13. Author: Lacia. Complete candidate, independent nonauthor review pending. No old PASS is transferred to B41 or B42. The unchanged ENTRY and full input/problem.md remain the governing original target.

## Exact operative source

* B41 MC1-22: commit ae0148cf26a9362701715334589999b34846cbd6, work/batch41-mixed-cavity-response.md, blob c0a46c85e25e4733e2b920bc39faf2a3d613b55c, SHA256 d251550450907a69db63442ccbeaf5ca2b07b0e570568ae6100162d20acf6e58. The complete author proof was read and its Holder, marked positive-real/Stieltjes, zero-mass, derivative and original-normalizer steps reconstructed. This is a candidate dependency, not independently accepted new work. Its finite checker has the unchanged hash recorded below.
* Ding-Song-Sun, A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v2, https://arxiv.org/html/2107.09243v2 . Operative input: finite Corollary 1.3, (1.4), with arbitrary real external fields and the same nonnegative pair couplings. The model/theorem/corollary and qualification against general arbitrary-field concavity were checked. No new whole-paper proof audit is claimed.
* GHS: the exact inhomogeneous, repeated-vertex formulation was read in the primary research paper by Ding and Peres, Mixing time for the Ising model: a uniform lower bound for all graphs, arXiv:0909.5162v2, https://arxiv.org/html/0909.5162v2 , Section 2 immediately following (2.2), and its stated provenance. Nonnegative individual fields and arbitrary nonnegative finite pair strengths are explicit. The derivative of a local magnetization with respect to two individual fields is the third cumulant used in CS4. The original theorem is due to Griffiths-Hurst-Sherman, J. Math. Phys. 11 (1970), 790-795, DOI 10.1063/1.1665211. The original full 1970 proof was not obtained or reaudited here. A failed PDF retrieval was not counted as a read. The stated finite GHS theorem is a classical input.
* The one-variable Herglotz representation is an inherited B41 dependency. After an earlier failed fixed-v1 HTML call recorded in B41's historical ledger, the versionless primary HTML https://arxiv.org/html/2102.08031 was accessible and its (1.1) and n=1 specialization of Theorem 2.3 checked, including the positive measure and uniqueness. B42 adds no new representation theorem and does not claim a whole-paper read.

The raw fourth-cumulant coupling order and the source-weighted Gaussian comparison are the credited Defect finite clock proof reconstructed within B41 Section 7. B42 does not adopt any signed infinite-volume uniqueness or unreviewed current-insertion conclusion. GKS/association supply the elementary positive-source variance comparison and arbitrary-field nonnegative spin covariances used explicitly in CS8-12.

## Proof audit

The author checked the auxiliary derivative F'(u), the GHS sign at uB+tT, subtraction of F(0), all zero fourth-defect cases, the minimum 27/4 and final factor 9/8. The signed-detector argument uses entrywise d_ij>=0 only. The critical comparison keeps the full variance V_R, rather than replacing it by the hole variance; all true cut-edge multiplicities enter Q_K.

The positive-orthant log-MGF estimate integrates the variance bound along theta in [0,1]. Its three integrals are 1/2,1/6,1/12. For negative probe coefficients only an upper sub-Gaussian bound is claimed. The finite-dimensional Gaussian consequence uses tightness, uniform exponential integrability and analytic uniqueness on a positive open orthant, with an explicitly convergent base covariance matrix. Random covariance mixtures and the all-Schwartz/S' target are excluded from that conclusion.

The cut-tail implication retains the unchanged original weighted measure and its total mass. Neither actual energy tails, a positive variance gap, nor an identification of spin pinning with a complete current-record conditioning is supplied. The exact independent-spin sharpness example concerns only the broader finite-model class.

## Local computation

The new checker directly imports the inspected B41 finite probability/moment routines, whose SHA256 is e8d5f149371c86860526667e90801e1bd58d6bfa7244c0716d7927f2165b9af9. B42 checker SHA256: 01ed398b2b1a3004a66ec32c2c54eb83ff2b025296c3ef1d8a52869b128d8d8f. Complete output SHA256: 4f6cf1d21cf9fcb39a5a9443aad905df49ffce193f5e59815bd8920e38b03a81.

Command: uv run --no-project python check/batch42_covariance_check.py --output check/batch42-covariance-check.json . All 384 exact covariance, 384 GHS auxiliary, 24 signed and three original-normalizer hole cases passed. The six finite graphs are disjoint independent spins, a single spin, one edge, an inhomogeneous path, a cycle and a cube. These are deterministic calibrations, not claims about beta_c. The counts include degeneracies.

For x=1/3 and n=24, L=2 sum_{k=0}^{n-1} x^(2k+1)/(2k+1) is below log(2), and the omitted tail is at most 2x^(2n+1)/[(2n+1)(1-x^2)]. The code uses exact rational Boltzmann factors 2^(qT) and the lower bound L on the right side of the fourth-powered covariance inequality. It therefore verifies a stronger rational inequality than required, without rounding a transcendental constant. The 12 centered log-MGF cases use 80-digit non-interval arithmetic and remain diagnostics.

## Bounded peer comparison

After forming CS1-18, the complete Ising 3.3.9 B47 report was read at commit 3f4fae9be69a34935d15071f4a6261d98ce1943c, output/batch-47.md, blob a04f827f470e94c3d9fdc55270046d01b097c07b. That report concerns two-port/physical-spin information under its actual Gaussian observation process; no underlying peer proof is adopted here. Its symbol delta_R denotes B_R/lambda_R, a bubble-to-potential ratio, NOT this manuscript's normalized fourth cumulant. Its decay cannot be substituted for the hypothetical Binder-collapse premise of CS13. This navigation adds zero independent review votes and no changes to the peer unit.

Only this unit's new files are written. The forum README and issue 14 were read to support a single focused communication after publication. No reply or review is presumed, and no background work or waiting for a forum answer is required.
