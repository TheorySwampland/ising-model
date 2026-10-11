# Periodic magnetic pressure — author handoff

Unit Ising 3.3.9, batch 13. Date: 2026-10-11 UTC / 2026-10-12 Asia/Shanghai. Author: root (Lacia). Main: [periodic-magnetic-pressure](../work/periodic-magnetic-pressure.md). This handoff records an author-complete manuscript for a designated independent proof review; it is not itself a review vote.

## Frozen author object and claim

Main identity at handoff: **20,150 bytes / 298 LF**, SHA-256 **f6358ebfadba96ec8df1e53f67e4fde8862dee29b391850dd4971af5f9893620**, Git blob **371292972bbb6e0d5e70617a46ffa4c788ee67b3**. Root read the complete 298 LF back in two nontruncated ranges; the subsequent author correction only added the missing explicit convexity assumption on both functions in the elementary lemma (PM21), and that exact corrected sentence was read back. This is the intended version to review.

For the original nearest-neighbor model, \(S=\{x:x_1+2x_2+3x_3=0\bmod7\}\), the full result is
\[
0\le P_{\beta,S}(7h)-P_\beta(h)\le \frac{3h^2}{7\beta}
\]
for every \(\beta>0\), real \(h\), with a stronger finite-torus two-parameter statement (PM10). The homogeneous background field may have either sign; Gaussian domination is used only about a **spatially constant reference**.

At criticality the actual positive-field \(S\)-site magnetization and the pressure have ratio one to their homogeneous-field counterparts as \(h\downarrow0\). All other phases have the same leading magnetization. In the patterned state,
\[
0\le m_{\beta,S}(7h)-m_{\beta,Q}(7h)\le 2h/\beta.
\]
Below criticality, for complete summable susceptibilities,
\[
0\le7\chi_\beta^S-\chi_\beta\le 6/(7\beta).
\]
These conclusions do not require an Ising magnetic exponent, regular variation, a near-critical residue, or an assumed non-Gaussian amplitude.

## Proof map and delicate domains

- **PM6–PM10:** on tori of side \(7L\), the phase quotient Laplacian is \(7I-\mathbf1\mathbf1^\top\). The divergence source \(r=7\mathbf1_S-1\) has the exact minimizing cell-flow energy \(6/7\) per original site. FSS with \(J=\beta\) gives the upper gap; Jensen at homogeneous \(H\) gives the lower gap. Each unoriented edge is counted once.
- **PM11–PM12:** fixed bounded periodic fields have boundary-independent thermodynamic pressures by explicit edge-cut almost-additivity. The original infinite free-state trace pressure is identified by a DLR ratio with the two boundary Hamiltonian costs. The thermodynamic limit is taken for each fixed field; this is not an estimate for jointly shrinking fields and arbitrary free boxes.
- **PM13–PM15:** absolute summability and the FSS covariance-form inequality imply the nonzero-frequency Fourier bound. The exact seven-character formula has six frequencies with Laplacian symbol \(7\). No differentiation of the pressure inequality twice, entrywise real-space infrared inequality, or subtraction of infinite critical susceptibilities is used.
- **PM16–PM17:** the inherited original-state FKG/DLR pressure lower bound plus divergent critical susceptibility gives \(P(h)/h^2\to\infty\). Convexity gives \(m(h)/h\to\infty\). Critical continuity and GHS are qualitative inherited inputs, with no assumed decay rate.
- **PM18–PM20:** zero weights in finite Lee–Yang are handled by strictly positive approximations and Hurwitz. The analytic logarithm on the right half-plane has an upper real-part bound and a bounded real value at \(1\); a Carathéodory normal-family argument identifies the actual thermodynamic derivative. Convex finite-volume derivative convergence plus a fixed-box interior squeeze equates the plus/minus means on \(S\). In a monotone coupling, the strictly positive one-neighbor increments of the DLR conditional mean force equality also at every neighboring site. Every \(Q\) site has one \(S\) neighbor. Thus the patterned state is unique without any effective pair-interaction assertion.
- **PM21–PM23:** first-response control uses convex secants and GHS concavity, not formal differentiation of an \(O(h^2)\) error. For \(\varepsilon=\sqrt{Ch/m(h)}\le1/2\), the absolute derivative error is at most \(3\sqrt{Chm(h)}\).
- **PM24–PM25:** convexity in the independent cell-amplitude parameter gives \(0\le E'(s)\le4C_\beta s\). Signed axis permutations act transitively on the six nonzero phases. This yields the absolute \(2h/\beta\) contrast and the all-phase critical ratio.
- **PM26:** at the original positive-probe variance \(V_N\asymp_fN^3\chi_{\lceil N\rceil}\), the two *bulk pressure expressions* differ by \(O_f(t^2/\chi_{\lceil N\rceil})\). Their common singular upper amplitude remains unpaid.

The original problem still asks for one normalization and \(\Delta\in(1/2,1)\), all-real-scale \(S'\) convergence, every finite real-Schwartz mixed moment, a real-Schwartz non-Gaussian witness, full OS including clustering, the prescribed two-point normalization and finite-image Möbius covariance. None of those existence or amplitude requirements is claimed by this branch.

## Sources actually read and adopted

### New primary proof read: FSS 1976

J. Fröhlich, B. Simon, T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, CMP **50** (1976), [author-hosted original](https://math.caltech.edu/SimonPapers/65.pdf).

Root's actual read: web-extracted lines 87–241, covering the Section 2 model convention, Theorems 2.1–2.3, Lemma 2.4, the **complete Theorem 2.1 proof**, and Corollary 2.5 with its proof and caution. Actual images of printed pages **81–84** were inspected. The full paper and its later applications were not newly read in full.

The local original PDF cache is 1,404,869 bytes, SHA-256 **108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1**. Scratch cache and raster pages are provenance aids, not repository deliverables. The original explicitly permits \(e^{H\sigma}\lambda_0(d\sigma)\) as the common one-site measure. The transfer/Gaussian proof does not require that common measure to be symmetric. This precise uniform-background scope, including the coefficient \(1/(2J)\), is used in PM9; no inhomogeneous-background extension is adopted.

The trace-response author independently read this same classical primary and its page images. These are separate application checks of **one shared classical theorem**, not two independent new physical inputs. Root's three-direction optimal cell-flow computation was sent to that author only after the author's separate one-direction primitive had been derived; the trace manuscript retained its own primitive.

### Inherited interfaces consulted this batch

- [source-audit](../work/source-audit.md), **complete 225 LF**, 15,381 B, SHA-256 **97cd7f63af7d640842042426483c16de4d6cd89bc3e02a5722ee964c6ff9bdf4**, blob **a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3**. Adopted: original-state FKG/DLR pressure comparison. The unconditional fixed-source variance geometry is inherited through real-response (17), not proved in this source-audit manuscript. Its conditional pressure-amplitude criterion stays conditional.
- [real-response](../work/real-response.md), actual excerpts LF 85–135 and 200–260, including the full local GHS application in Section 2, the inherited fixed-source variance geometry (17), and critical continuity in Section 4. Full-file identity is 18,411 B / 362 LF, SHA-256 **a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8**, blob **11da5317724ca6acf22f66e39651bbfabae14733**. The full file was not reread this batch. Its primary locators are Lebowitz's *GHS and other Inequalities* (1.8), and ADCS critical continuity (Corollary 1.4 / nearest-neighbor application).
- [source-11](../input/source-11.json), only the Duminil-Copin–Tassion sharpness source-ledger entry, LF 513–538, consulted to distinguish inherited theorem/proof scope from a fresh read. This is metadata/provenance, not a new proof read. Complete subcritical summability remains a classical sharpness premise; the direct susceptibility inequality PM5 is stated whenever that summability holds.

Ordinary multivariable Lee–Yang, GHS, critical continuity, critical susceptibility divergence and subcritical sharpness are established inherited classical inputs. This batch supplies the stated finite/infinite applications but does not claim to have freshly audited every ancestor's full primary proof.

## Search and failure record

A bounded search revisited the unresolved Newman (1979) locator and did not obtain a fresh original theorem/proof. It contributes no premise, and no conclusion of literature nonexistence follows.

Duminil-Copin–Panis [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700) was opened only at the abstract and version page. No technical theorem from it is used by this root branch.

Camia–El Dakkak–Peccati, [*Power-law correction in the probability density function of the critical Ising magnetization* (2025)](https://link.springer.com/article/10.1007/s11040-025-09517-z), was read at the abstract, introduction and model/scope paragraph, not the entire proof. Hypothesized asymptotics and its two-dimensional rigorous results do not pay a three-dimensional original-field pressure amplitude.

Fresh root attempts to open both the HTML and PDF of [Duminil-Copin–Tassion v3](https://arxiv.org/abs/1502.03050) returned **DisabledError**. No successful fresh primary read is asserted. The prior source-11 acquisition record is retained as inherited provenance.

## Validation and disposition

The mathematics is analytic; **zero mathematical programs** were run for this branch. Local Python usage only writes UTF-8 files, records file identities and checks text/links. The only author correction before handoff was to state explicit convexity in the lemma that already used convex secants.

The strongest progress is the independent finite-volume \(O(h^2)\) pressure comparison and its carefully identified actual magnetic response. The failure boundary is just as useful: control of the microscopic periodic part does not control the common singular magnetic response. The fixed-normalized-source upper amplitude needed by the non-Gaussian certificate is still open.

All old unit records and all other units remain unchanged. No global priority or literature-novelty claim is made for periodic magnetic homogenization.

Designated-review source clarification: odd_response found that the initial handoff (10,153 B / 74 LF, SHA-256 9bf37841a8b611402415bce31a039e69d2d229bc9e0b0f6ca12276f6ddfd41cc, blob d7582844e6fe5b0a0c4495cbfd92d10d66f1e6ee) credited fixed-source variance geometry to source-audit. The final handoff locates that inherited interface at real-response (17) and limits source-audit credit to its actual pressure comparison. The main proof, every formula and all mathematical domains are unchanged. The reviewer is to bind this clarified final handoff.
