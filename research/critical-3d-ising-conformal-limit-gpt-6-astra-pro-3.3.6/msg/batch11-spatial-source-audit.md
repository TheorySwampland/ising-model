# Batch 11 spatial source audit

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Reader: spatial contributor. This record identifies the exact external inputs used in the two new spatial manuscripts. It is a provenance record and a description of the bounded source check, not an additional independent review of those manuscripts.

## 1. Fixed primary source adopted

Michael Aizenman and Hugo Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4).

* The arXiv submission history identifies v4 as 17 June 2021. The PDF's title page is dated 25 January 2021. These are distinct dates and are not interchanged.
* The [publisher's record](https://annals.math.princeton.edu/2021/194-1/p03) identifies Annals of Mathematics 194 (2021), pp. 163–235, DOI 10.4007/annals.2021.194.1.3. The mathematical text inspected here is the fixed arXiv v4; byte identity with the publisher PDF is not asserted.
* The dimension range of the inputs below includes \(d=3\). The four-dimensional title does not restrict those propositions to dimension four.

### Exact inputs and extent of reading

| Input | Location in v4 | Adopted scope and reading |
| --- | --- | --- |
| Real-space MMS comparison | Proposition 5.1, (5.3), PDF p. 23 | Full statement and surrounding reflection argument read. The axial sequence decreases and \(G(\|x\|_1e_1)\le G(x)\le G(\|x\|_\infty e_1)\). Used to prove GO16 and HG9 by an explicit inner-ball count. |
| Subcritical state and Fourier setting | Proposition 5.2, (5.11)–(5.15), PDF pp. 24–25 | Full stated uniqueness/finite-volume convergence scope and the explicit restriction of Fourier convergence to \(\beta<\beta_c\) read. No critical Fourier convergence is assumed in the new proof. |
| Spectral representation | Proposition 5.3, (5.16)–(5.18), PDF p. 26 | Full statement and its explanation of normalized finite transverse Fourier waves read. It remains an external transfer-matrix input; no new complete audit of its Appendix construction is claimed. |
| Fourier monotonicities | Proposition 5.4, PDF pp. 26–27 | Full statement and proof read, including the positive diagonal transfer matrix and the shifted Fourier correction. The new application uses coordinate monotonicity and monotonicity of \(t^2\widehat G(te_1)\). |
| Small-momentum axis comparison | Corollary 5.5, (5.22), PDF pp. 27–28 | Full statement, proof, and correction-term scope read. The new proof restricts \(\|q\|_1\le\pi/4\), so no axial argument leaves the torus domain. |
| Sliding-scale infrared estimate | Theorem 5.6, (5.24), PDF pp. 28–29 | Full proof read. Its required Gaussian form is independently reconstructed in GO9–GO15 from the preceding spectral inequalities, the ordinary infrared bound, and explicit Fourier normalization. |

The proof of GO15 retains the whole Gaussian Fourier factor \(L^3\), splits low and high momentum regions, keeps the additive \(1/\beta\) contribution, and absorbs it only after restricting \(\beta\ge\beta_c/2\) and using \(\lambda_r(\beta)\ge1\). The critical passage is by the supremum of finite free-box correlations and dominated convergence of each fixed Gaussian sum. It needs no critical spectral density.

## 2. Why the Gaussian-scale conversion was reconstructed

The first retrieved text was the [author-hosted 18 June 2020 PDF](https://www.unige.ch/~duminil/publi/20194dising.pdf). Its real-space MMS and sliding-scale statements are numbered Proposition 4.2 and Theorem 4.9. Reading its full sliding-scale proof revealed the need to keep the Gaussian Fourier normalization explicit. The current fixed v4 was then retrieved before adopting the extra input.

In v4, (5.30) uses a comparison based on the Jacobi theta function, rather than the earlier exact nonperiodized Gaussian equality. The final displayed conversion (5.35) still shows a factor \((r/L)^{d-2}\) in a place where the normalized susceptibility calculation requires the volume factors to be restored. This was confirmed in the rendered PDF, not inferred solely from extracted text.

The new manuscript does not use (5.35) as a premise. GO9 gives the exact Poisson-summed transform for the actual source profile \(e^{-|x|^2/(2L^2)}\); GO10 retains its \(L^3\); GO11–GO13 perform the scale change and high-momentum bound explicitly. They give \(\lambda_L\le C(L/r)^2\lambda_r\), the direction of the published theorem. This is a normalization reconstruction of that application, not a refutation of Theorem 5.6 or a claim of a new sliding-scale theorem.

## 3. Previously credited input checked again for scope

Hugo Duminil-Copin and Romain Panis, [arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2), introduction (1.6) and footnote 1, were opened. They explicitly give the ordinary infrared upper envelope for the homogeneous free model and the two MMS directions. These are already retained unit inputs. The new spatial proof does not import a critical power law or obtain a strict improved exponent from that paper.

The older endpoint calculation and the Batch 10 application of the sharp lower bound were not rerun. The new proofs do not depend on a fresh audit of Duminil-Copin–Panis Theorem 1.2. No theorem from a peer unit is used.

## 4. Retrieval and source boundary

The exact primary reads above are sufficient for the new source-relative tail and the Hardy criterion. Search results were used to locate the fixed v4 and publication metadata; no search snippet is a mathematical premise. No full text was requested from authors, no forum message was sent by this contributor, and no private correspondence is used.

The remaining externally unproved estimate would be a new uniform strict lower relative growth of the actual truncated susceptibility as in HG4. None of the cited sources is claimed to provide it. The ordinary sliding-scale infrared bound is an upper relative growth estimate with exponent two; that direction is retained throughout.
