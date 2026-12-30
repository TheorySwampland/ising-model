# Independent review of the all-scale plane square-root bound

2026-10-07 UTC, batch 11. Reviewer: entropy11. Main author: observation11.

**Verdict: PASS for PL1–PL19.** The actual plane spectral norm satisfies \(\lambda_N\ge c_\rho\sqrt N\) on the full real-scale tail. The resulting sharper observation schedule and close-pair cutoff follow from the previously reviewed estimates. The comparison kernel correctly limits any attempted strict strengthening based only on the listed scalar two-point inputs. No mathematical correction to the frozen manuscript was required.

## 1. Exact object and reading depth

The complete [plane-susceptibility-lower-bound.md](plane-susceptibility-lower-bound.md) was read, including its evidence record and limitations. The final reviewed version has **14,829 bytes / 263 LF**, SHA256 **5cbedb6ae4c62f89fda8be03c879d188e972e21f2e887d3685e92721a3794a42**, Git blob **63955e94e48893c58da008df87c7ceb999bde8c8**. This identity is before any publication-status-only edit. The first complete reading used the 14,725-byte version, SHA256 **96c64adff93f500bc0ee346169ee5f1fe7af47459603b5b3a06da87a9a7aaebc**; the final change only distinguishes this note's all-real scope from a separate selected-scale continuation and was read back. The proof formulas were unchanged.

Before reading the author's finished proof, the reviewer independently reconstructed the \(H_n\) balance, the plane shell comparison, the weighted positive-patch Rayleigh argument, the strength exponents, and the power comparison kernel. That preliminary reconstruction was retained separately. The completed manuscript agrees with it.

The primary source [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2) was reopened directly for this review. The reading covered the free-exhaustion model definition, the MMS footnote, infrared bound (1.6), sharp-length Definition 1.1 and its explicit critical-length statement, Theorem 1.3/(1.13) with every hypothesis, and its displayed proof through (1.19). This is a targeted primary reading, not a full-paper audit. No four-dimensional scaling application is imported.

The original-unit [susceptibility-bound source at the fixed commit](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) was also read completely from its fixed local copy: 9,815 bytes, SHA256 **8d2b8321f90f1905d38bf985f73ece95c7eceff0cd23596d1ff2683139648ecf**, Git blob **4e52753101323f8d104c95965d2e9829aebdff97**. The source identity is the one in commit **047b2744f581ba861fe41424c559588792a20d72**, tree **bc88bef97e666436be5d298f290f406115721d8a**. Its earlier \(4/3\) and strict-refinement deductions are not invalidated by the present plane balance.

The applications use the already independently reviewed [OC](observation-critical-transfer.md) and [MC](mesoscopic-cubic-source.md). Their reviewed identities are respectively 34,718 bytes / SHA256 **d741f5c62b88db8ea26808c3307829f89f7e99184b901fa018196c7f675d6067**, and 16,324 bytes / SHA256 **6e25d89f8baf19463ee78ea96cee84472848fee115e86a92630c46d8034f14ce**. The reviewer completed both [OC's full review](review-observation-critical-transfer.md) and [MC's full review](review-mesoscopic-cubic-source.md), the latter including a direct complete reading of the fixed peer AL main and a check of its source and strength conventions. Those existing finite arguments are not assumed merely from their status labels.

The author's bounded additional intake of other plane/contact manuscripts is not a proof premise for PL1. This review checks that no all-scale component-contact conclusion is asserted by PL; it does not newly certify the other manuscripts' historical chains or make a literature-priority claim.

## 2. The primary inequality has the required critical and dimension scope

The source defines its state by the same free finite-volume exhaustion. Its MMS consequences are axial monotonicity and
\[
q(|x|_1)\le G(x)\le q(|x|_\infty).
\]
Theorem 1.3 applies for \(d\ge3\), \(\beta\le\beta_c\), and integer \(N_1\le n\le L(\beta)\). At \(d=3,\beta=\beta_c\), the printed \(L(\beta_c)=\infty\) statement removes the upper scale restriction. The denominator in (1.13) is precisely
\[
\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k).
\]
The fixed factor \(\beta_c^{-1}\) is absorbed into the positive model constant. These checks justify PL3–PL4 for every sufficiently large integer \(n\) in the one prescribed infinite state.

There is no near-critical limit or finite-box extrapolation in this step. In particular \(n\le L(\beta)\) is not silently replaced by a statement beyond the sharp length, and the \(\chi\) in this inequality is not the susceptibility of the finite observation box.

## 3. Direct balance for the one-dimensional weighted sum

The proof needs only the following elementary estimates in addition to the source inequality.

First, an \(\ell^\infty\) shell in three dimensions has \(O((k+1)^2)\) sites. The MMS upper bound gives
\[
\chi_{4n}\le C\sum_{k=0}^{4n}(k+1)^2q(k)
\le CnH_{4n}.
\]
The second inequality holds also for \(k=0\), since \(n\ge1\), and uses only \(k+1\le4n+1\) and the comparable linear weight \(k+2\).

Second, monotonicity gives
\[
H_n\ge q(n)\sum_{k=0}^n(k+2)\ge c n^2q(n).
\]
Third, the same monotonicity controls the \(4n\) enlargement in the correct upper direction:
\[
H_{4n}-H_n
\le q(n)\sum_{k=n+1}^{4n}(k+2)
\le C n^2q(n)\le C'H_n.
\]
This is a fixed-factor upper doubling estimate with constants independent of \(n\). It supplies no regular variation or strictly positive lower doubling increment.

Substituting the first and third inequalities in the source denominator yields \(q(n)\ge c/(nH_n)\). Combining with \(q(n)\le CH_n/n^2\) gives
\[
\frac{c}{nH_n}\le\frac{CH_n}{n^2},
\qquad H_n^2\ge c'n.
\]
Thus PL7 is valid. The scale is the same \(n\) after the fixed-factor comparison; no implicit selection of a favorable \(4n\) scale remains.

This argument differs from bounding \(H_n\) by a function of \(\chi_n\): the current denominator is balanced directly against the monotonicity bound involving \(H_n\). It requires no strict susceptibility refinement, sliding infrared estimate, critical exponent, or rate of divergence.

## 4. Plane shells, the actual weighted norm, and real radii

The plane \(\ell^1\) shell of radius \(k\ge1\) has exactly \(4k\) sites and lies inside the plane \(\ell^\infty\) square of radius \(n\) when \(k\le n\). The MMS lower bound gives
\[
\chi_n^{\rm pl}\ge1+4\sum_{k=1}^n kq(k).
\]
For \(k\ge1\), \(k+2\le3k\), and the origin has \(q(0)=1\). Hence this quantity bounds a fixed positive multiple of \(H_n\), including its origin term. The reverse comparison follows from the \(8k\) sites in the plane \(\ell^\infty\) shell and the MMS upper bound. Therefore the asserted \(\chi_n^{\rm pl}\asymp H_n\) is valid at the same integer radius, and in particular \(\chi_n^{\rm pl}\ge c\sqrt n\).

For the spectral norm, the reviewer checked the actual test vector rather than appealing only to a row average. Choose a fixed square strictly inside a positive patch of \(\rho\). For all sufficiently large real \(N\), a translated lattice square \(B_N\) of radius \(L_N\asymp_\rho N\) lies inside that patch after rescaling. Rounding the center and the radius changes only the threshold and constants; it does not select a subsequence.

The vector \(u_i=\mathbf1_{B_N}(i)/\sqrt{\rho_i}\) is well defined, because every selected \(\rho_i\ge\rho_0>0\). In the weighted covariance matrix its numerator is exactly \(\operatorname{Var}_\infty Y_N\), while
\[
\|u\|^2=\sum_{i\in B_N}\rho_i^{-1}\le|B_N|/\rho_0.
\]
Thus Rayleigh gives \(\lambda_N\ge\rho_0\operatorname{Var}_\infty Y_N/|B_N|\).

For every \(|r|_\infty\le L_N\), the two-dimensional square overlap is at least \(|B_N|/4\). Positivity and translation invariance in the same infinite state yield
\[
\frac{\operatorname{Var}_\infty Y_N}{|B_N|}
\ge\frac14\sum_{|r|_\infty\le L_N}G((0,r))
\ge c\sqrt{L_N}\ge c_\rho\sqrt N.
\]
This proves the lower bound on every large real scale. The matrix is a genuine covariance matrix and hence positive semidefinite, so its stated operator norm is its maximal eigenvalue.

The upper bound is the existing plane infrared row estimate. Since the support of \(\rho(i/N)\) has diameter \(O_\rho(N)\), bounded weights and \(G((0,r))\le C/(1+|r|)\) give row sums at most \(C_\rho N\), including the diagonal. Symmetric Schur gives the other half of PL1.

All translations and lower bounds in this proof are for the deterministic infinite-state covariance matrix. Nothing establishes a comparable lower eigenvalue for a finite free covariance, or translation invariance on a graph with deleted components. The finite observations continue to use the infinite-state \(\lambda_N\) as a deterministic normalization.

## 5. Sharper error exponents and the original source envelope

The two scale quantities become
\[
\varepsilon_N\le C_\rho N^{-1/2}\log(2+N),
\qquad d_N^{\rm mesh}\le C_\rho N^{-1}.
\]
Substitution in the existing complete linear estimate immediately gives PL13. No new comparison of inverse covariance matrices is necessary here.

For the specific AL cubic trial, take
\[
\alpha_N=N^{-1/4}\sqrt{\log(2+N)}.
\]
It lies in \((0,1]\) and decreases to zero on a sufficiently large tail. The three errors are bounded by
\[
\alpha_N=N^{-1/4}\sqrt{\log(2+N)},\qquad
\frac{\varepsilon_N}{\alpha_N}\le
C_\rho N^{-1/4}\sqrt{\log(2+N)},\qquad
\frac{d_N^{\rm mesh}}{\alpha_N^2}
\le C_\rho\frac{N^{-1/2}}{\log(2+N)}.
\]
Thus PL14 and its logarithmic-scale integrability are correct.

The original target normalization is preserved. The OC/MC convention divides the full Gaussian magnetic source by \(\Gamma_{\lfloor N\rfloor}\), while the peer AL statement uses the original infinite Gaussian standard deviation. Their already established bounded ratio transfers the quadratic predictor estimates, and the same scale-invariant magnetic deficit results. Finite-volume source truncation is only the outer free box; there is no new compact-support substitute.

The old structural comparison
\[
\lambda_N\ge c_\rho\chi_{\lfloor N\rfloor}/N
\]
remains important alongside the new universal lower bound. In particular it supplies the uniform one-leg source envelope \(s_N E[X\sigma_i]\le C_\rho\), together with the Gaussian/block normalization. The proof does not replace it by \(\lambda_N\ge c_\rho\sqrt N\) when checking the original-source assumptions. Both inequalities remain valid, as the manuscript states.

For the close-pair source estimate, the substitution is equally direct:
\[
\|d\,\mathbf1_{D_{N,L}}\|^2
\le C_\rho(L+1)^2\log(2+N)/N.
\]
For \(L=N^\gamma\), \(0<\gamma<1/2\), this tends to zero with the stated order \(N^{2\gamma-1}\log(2+N)\). The already exact compression proof gives PL16. Both this distance error and the common \(\alpha_N\) error are integrable against \(dN/N\), since \(2\gamma-1<0\).

The preserved order of limits is sufficient: exhaust the outer box at fixed real \(N\), then use the deterministic strength and cutoff schedules. Uniform finite-box comparison constants do not assert a simultaneous field-law limit or permit a fixed outer-box-to-\(N\) ratio. These are the same source and quantifier boundaries checked in the OC and MC reviews.

## 6. The comparison kernel checks the claimed failure boundary

For
\[
G_*(x)=(1+|x|_1)^{-3/2},\qquad q_*(k)=(1+k)^{-3/2},
\]
both MMS inequalities hold directly, with equality in the lower one. Axial monotonicity, \(q_*(0)=1\), and the three-dimensional infrared upper bound also hold.

The weighted axial sum has terms of order \(k^{-1/2}\), so \(H_{*,N}\asymp\sqrt N\). A three-dimensional shell has order \(k^2\) sites and \(|x|_1\) comparable to \(k\) on that shell, yielding \(\chi_{*,N}\asymp N^{3/2}\). Squaring the kernel produces shell terms of order \(k^{-1}\), so the bubble diverges logarithmically. These statements include uniform constants at all \(N\ge1\).

It follows that the two terms in the scalar Duminil-Copin–Panis denominator each have order \(n^{3/2}\), and its reciprocal is a constant multiple of \(q_*(n)\). The sliding comparison holds because
\[
\chi_{*,L}/L^2\le C L^{-1/2}
\le C K^{-1/2}\le C'\chi_{*,K}/K^2
\quad(L\ge K\ge1).
\]
The strict earlier bulk refinement also holds: \(\chi_{*,N}/N^{4/3}\asymp N^{1/6}\to\infty\). None of these properties forces \(H_{*,N}/\sqrt N\) to diverge.

The positive-definiteness calculation is valid. The gamma integral is exactly the Laplace formula for \((1+|x|_1)^{-3/2}\). For each \(t>0\), the factor \(e^{-t|m|}\) has the nonnegative one-dimensional Fourier density printed in PL. Tensor products and integration against the nonnegative gamma weight preserve positive semidefiniteness.

For this comparison kernel, a plane row sum on a fixed \(O(N)\) window is \(O(\sqrt N)\), since its plane shell terms are of order \(k^{-1/2}\). The same fixed-patch lower test gives the reverse bound. Thus its weighted plane norm is comparable to \(\sqrt N\), which rules out a strict square-root conclusion from the specifically listed two-point premises alone.

The manuscript correctly labels this a single fixed comparison kernel. It neither constructs its higher spin correlations nor realizes it as the specified nearest-neighbor Ising critical state. Therefore it limits the scalar inference, not what further actual-model information might prove. The statement that the integrated bound does not supply pointwise \(q(n)\ge cn^{-3/2}\), or a new all-scale \(\chi_n\ge cn^{3/2}\), is likewise a boundary of this argument and not a theorem excluding those actual bounds.

## 7. Final assessment

The argument is analytic and fully explicit. No finite numerical check is required to verify the new monotonicity/shell balance or its norm conversion. The earlier OC checker remains a calibration of the imported finite Gram formulas, not evidence for a critical susceptibility inequality.

PL7–PL11 provide a stronger deterministic all-scale observation normalization than the previous \(N^{1/3}\) consequence of the bulk bound. PL12–PL16 correctly use it to improve the existing trial's strength schedule and to exclude close-pair source mass up to every polynomial lattice distance \(N^\gamma\) with \(\gamma<1/2\).

No statement upgrades a selected-radius component-contact theorem to all radii. The proof supplies no strict \(\lambda_N/\sqrt N\) divergence, all-real fixed-physical-separation tensor bound, positive complete cubic norm, positive macroscopic mixed amplitude, original magnetic fourth-deficit lower bound, fixed pure-power field normalization, full-real-mesh uniqueness, or conformal covariance. The final sentence correctly distinguishes a separate selected-scale continuation; that companion is not a premise of PL and is outside this review's certification. Those distinctions are preserved throughout the reviewed manuscript.
