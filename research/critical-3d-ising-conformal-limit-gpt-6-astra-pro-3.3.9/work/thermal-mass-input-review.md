# Thermal mass input — designated independent review

Date: 2026-10-11 UTC. Unit Ising 3.3.9, batch 13. Reviewer: root (Lacia), nonauthor of the two reviewed files. Author: mass_amplitude.

**Disposition: PASS within the stated domains.** The unconditional comparison (TMI3) is supported by the finite-transfer, subcritical Fourier, positive Gaussian-window and thermal derivative proof. The strict small-mass and pure-power consequences retain their explicit critical covariance premises. No positive critical fourth-defect amplitude, no full peer Coulomb chain, and no complete solution of the original problem is approved.

## Exact objects read

| Object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [Main proof](thermal-mass-input.md) | 20,472 / 391 | 7b18a7bc0d833fa7d6d769319d37d14c75dab9c4d02cc29f5fbe0a1585bb6bef | 43cda49fd02e93ae353ba5f5b45117b986613c2b |
| [Author handoff](../msg/thermal-mass-input.md) | 17,633 / 141 | fa82b10f28a2a9afdc5e30a3544123d363a4629d09fe3c7912873cb42c567587 | 7d2aa51e54d95e47026af1b8c003568b152e338a |

Root read **all 391 LF** of the frozen main in ranges 1–210 and 210–405, and **all 141 LF** of the handoff in one nontruncated read. An earlier 1–95 preliminary overview was not counted as a final-version read. Byte identities were verified separately against the actual disk files.

Root coordinated the research and asked the author to retain the true model, explicit premises and correct normalization. The author supplied the shorter theorem and wrote its proof. Root did not edit the author's main or handoff. This review is a distinct reconstruction of the mathematical steps and a targeted primary-source read, not a second author-status report. Shared classical inputs are not counted as independent new physical evidence.

## 1. Model, limit and coefficient

The Hamiltonian uses one copy of each unordered nearest-neighbor bond with coefficient \(\beta\). The mass is the original **homogeneous subcritical** axial inverse correlation length, while \(\chi_N^c\) is the **critical free-state** spatially truncated susceptibility. The two temperatures are never silently identified.

For all real \(N\ge1\),
\[
\lambda_N=2(1-\cos(1/N))\le N^{-2},\qquad
\tau_\beta=2(\cosh m_\beta-1)\ge m_\beta^2.
\]
The floor is inside the spatial cutoff only. The theorem's constant is uniform on \([\beta_c/2,\beta_c)\); it need not be uniform as \(\beta\downarrow0\).

These conventions are sufficient to avoid either a reversed mass inequality or an extra factor of \(\beta\) in the temperature derivative.

## 2. Positive spectral measure with the correct mass

For finite transverse support, the finite-cylinder matrix \(T=DBD\) is positive definite because the two eigenvalues of each Ising cross-layer factor are \(2\cosh\beta\) and \(2\sinh\beta\). Perron positivity identifies the normal-cylinder limit, and its observable spectral weights are squared matrix elements. The equal-layer total mass is exactly
\[
c_v(0)=\sum_{y,z}v_yv_zG_\beta(0,y-z),
\]
bounded by \(\|v\|_1^2\). Compactness on \([0,1]\), the zeroth moment and all integer moments then pay the transverse exhaustion at fixed subcritical temperature.

The signed-\(v\) support proof is valid: positivity comes from the transfer representation, and the absolute coefficient sum gives
\[
0\le c_v(n)\le\|v\|_1^2G_\beta(ne_1)
\]
for all sufficiently large \(n\), by MMS. Any spectral mass strictly above \(e^{-m_\beta}\) would decay more slowly than the defining axial rate, an immediate contradiction. No pole atom or OZ asymptotic is necessary.

For normalized transverse-box tests the crude \(\|v\|_1^2\) bound grows. The proof correctly changes to the actual bound \(c_{v_L}(0)\le P_\beta\le\chi_\beta<\infty\) at each fixed \(\beta\). This supplies a measure with the plane-summed correlations as moments without assuming a critical-uniform layer mass.

The possible \(r=0\) mass becomes a constant \(b_\beta\ge0\). Retaining it is necessary for a complete elementary representation. The transformed unweighted measure need not have finite total mass; the integrals actually used do converge.

## 3. The spectral and thermal inequalities have compatible directions

For \(t\ge\tau_\beta>0\),
\[
\frac1t\le\frac{1+\lambda/\tau_\beta}{t+\lambda}.
\]
After integration, including the constant term,
\[
\chi_\beta\le(1+\lambda/\tau_\beta)S_\beta(\lambda).
\]
Only the support inclusion is used, not equality of the support edge or differentiability of a moving spectral residue.

The GKS/Lebowitz upper bound for each bond derivative is the sum of two Wick cross-pairings. On a compact subcritical temperature interval, the full-lattice correlations at its upper endpoint give an absolutely summable majorant for the finite free-box integrands. Its total is exactly \(6\chi^2\): the two pairings orient each unordered bond, giving six possible neighbors in \(\mathbb Z^3\). Thus one may integrate first and pass to genuine infinite-volume limits. The resulting locally absolutely continuous susceptibility obeys
\[
0\le\chi_\beta'\le6\chi_\beta^2.
\]
Critical susceptibility divergence gives \(1/\chi_\beta\le6(\beta_c-\beta)\). In particular both sides of
\[
\frac{\tau_\beta}{\lambda+\tau_\beta}
\le\frac{S_\beta(\lambda)}{\chi_\beta}
\le6(\beta_c-\beta)S_\beta(\lambda)
\]
have the correct direction. No derivative at the critical point is taken.

## 4. The positive Gaussian window closes the spatial comparison

The MMS tail bound uses a small interior cube and the axial comparison, so it supplies
\[
\chi_R^c\le C(R/N)^3\chi_N^c,\qquad R\ge N\ge1,
\]
with all floor ranges included. This coarse degree-three estimate is sufficient because the Gaussian dyadic weights decay as \(e^{-4^j/2}\). No stronger sliding-scale theorem or critical power law enters the upper bound for \(\mathcal H_N(\beta)\).

Poisson summation gives a nonnegative Fourier weight with **total mass one**. The small cube \(|k_j|\le1/(3N)\) has uniformly positive weight \(a_0\); throughout it, \(\|k\|_1\le1/N<\pi\). Hence the ADC axis comparison is invoked only within both its small-momentum domain and the physical axis interval.

The integrated inequality is
\[
\mathcal H_N(\beta)\ge a_0S_\beta(\lambda_N)-C_{\rm ADC}/\beta.
\]
This remains correct even if the pointwise lower bound on the cube is negative: the positive \(S_\beta\) term uses the lower cube mass, while the negative constant uses the upper total mass one. This sign issue was explicitly handled by the author and independently checked here.

Since \(\beta\ge\beta_c/2\) and \(\chi_N^c\ge1\), the additive constant is absorbed, yielding \(S_\beta(\lambda_N)\le C_*\chi_N^c\). This completes (TMI3). The algebraic rearrangement in (TMI4)–(TMI5) is then valid precisely when \(a_{\beta,N}<1\).

## 5. Conditional conclusions and the fourth-response boundary

For \(\chi_N^c=o(N^2)\), setting \(N=(\beta_c-\beta)^{-1/2}\) makes both the window smallness and the normalized mass upper bound tend to zero. The hypothesis is not supplied by the theorem.

For \(\chi_N^c\le BN^p\), the chosen \(N=(24C_*B(\beta_c-\beta))^{-1/p}\) gives \(a_{\beta,N}\le1/4\) and hence \(\xi_{\exp}(\beta)\ge c(\beta_c-\beta)^{-1/p}\). The positive-probe plateau argument separately proves \(V_f(N)\ge b_fN^3\chi_N^c\) through all real scales. Thus boundedness of that one probe's original pure-power second moment really implies the stated necessary condition with \(p=3-2\Delta\). It does not establish that boundedness.

For (TMI25)–(TMI26), GKS and Lebowitz give both signs and absolute summability of the fixed-bond fourth cumulants. Translation and cubic symmetry turn the derivative into three bond directions, each with the same summed cumulant. The coefficient
\[
\chi_b'=6\chi_b^2(1-R_b)
\]
and its reciprocal integral are correct. This is a **temperature-averaged, microscopic-bond** insertion. It does not yield a pointwise temperature limit, nor a four-macroscopic-insertion lower bound for the original critical smooth probe.

## 6. Independent primary read and the source normalization caveat

Root opened [ADC arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) directly through the web source tool. Actual adopted reading in this review:

- Model and axial correlation-length definitions (1.16)–(1.19), web lines 178–195.
- Complete Section 5.1, Section 5.2 context including Proposition 5.2, and Section 5.3 through complete Proposition 5.4 proof and Corollary 5.5 proof, web lines 621–820.
- Complete Appendix A.3, web lines 1487–1560.
- Actual PDF images of printed pages **26, 27 and 52**, read from the acquired original cache.

The PDF is 1,205,895 bytes, SHA-256 **8e50a8e584fad06ec6ea6b2e7a6fb896833620b8d4f70f9ceae0e3ce4cbc73ee**. The article's larger four-dimensional Gaussian theorem, complete sliding-scale proof, references behind MMS, and other ancestors were not newly audited in full. They are not silently adopted as three-dimensional scaling conclusions.

Both the HTML and the actual page 52 print (A.21) with an \(\ell^2\)-norm total-mass upper bound. At \(n=0\), the neighboring two-site transverse test of norm one instead has actual mass \(1+G_\beta(e)>1\). The main statement (5.16) gives the correct equal-layer covariance. Root confirms that the caveat is confined to the printed mass estimate and that the proof under review avoids it using the explicit finite-cylinder construction and the correct \(\ell^1\) bound. This is **not** a rejection of the positive spectral representation or of the whole paper.

Root did not independently reread the peer's long Coulomb/Gaussian/attenuation ancestry or CIV Section 5 in this review. Their author-reading ledger is preserved as such. Neither is a premise of the new accepted theorem. No unconditional strict thermal-amplitude claim is imported through that ledger.

## 7. Verification scope and disposition

This review used analytic reconstruction and actual text/source-image inspection. **Zero mathematical programs** were run; no simulation, finite-Ising enumeration, symbolic check, proof-assistant run, or old-checker replay was needed. File hashing and text inspection are identity checks, not mathematical evidence.

No post-freeze correction was required by this review. The original magnetic amplitude problem remains open. The usable deliverable is a quantitative constraint connecting critical spatial susceptibility to actual subcritical exponential mass, with every extra strictness hypothesis displayed.
