# Magnetic upper input — designated nonauthor review

Date: 2026-10-12 UTC. Unit Ising 3.3.9, batch 14. Reviewer: `trace_amplitude`; author: `magnetic_upper`. Fixed mathematical intake: `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`; published unit baseline: `58345c9f1b9f4d0b1bf0fc713d33808713947726`.

**Disposition: PASS within the stated hypotheses and source scopes.** The finite-field thermal transfer, pressure companion, inverse-field criterion, original-variance substitution, exact obstruction to a linear susceptibility replacement, and unconditional joint window are supported. The primary-source dimension check is also supported. No positive original fourth-defect amplitude, magnetic upper amplitude, critical exponent, or solution of the complete conformal-limit problem is approved.

## 1. Exact objects and independence

| Object completely read | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [Main proof](magnetic-upper-input.md) | 18,370 / 297 | `d4d7223fe59f378b6d929ea60100c642540a4890167665d2d63377839ae356a7` | `0a1135e79c96f6b0859bdb82bb437781ea438e78` |
| [Author handoff](../msg/magnetic-upper-input.md) | 14,576 / 79 | `44ceba27c8234ad0dcbb7612cf6d86d559c0391463d6dd1cce9abd242fea1dc8` | `f93cb0c1d8c30dc16fd442a815b2af5addfa28e1` |

The complete main was read in nontruncated ranges LF1–165 and LF166–297, and the entire handoff was read in one nontruncated response. Actual bytes and hashes were checked independently. The reviewer wrote neither author object and made no edits to them. This is a reconstruction of the displayed arguments and a targeted primary-source inspection, not a second author vote. Shared GHS, GKS, Lee–Yang and previously reviewed thermal inputs are not independent new physical evidence merely because they are used in two batch branches.

The repository `AGENTS.md` at the fixed intake, `ENTRY.md`, `input/problem.md` and `input/README.md` were read completely in this reviewer's batch task. `AGENTS2.md` was neither read nor used. The original critical infinite free state and the full original target govern the review.

## 2. Original parameter and the strict endpoint condition

The exponent is
\[
 \beta\sum_{e=\{x,y\}}\sigma_x\sigma_y+h\sum_x\sigma_x,
\]
with each unordered nearest-neighbor edge counted once and with dimensionless \(h\) held fixed when \(\beta\) varies. On a cubic torus with side at least three, every vertex has six incident edges and the number of edges per site is three.

For homogeneous magnetization \(m\), the finite identity is
\[
 \partial_\beta m
 =\sum_{e=uv}\{\kappa_3(\sigma_0,\sigma_u,\sigma_v)
             +m\Gamma_{0u}+m\Gamma_{0v}\}.
\]
GKS gives the lower sign and GHS gives the upper sign of the third-cumulant term. The two endpoint terms count each vertex six times. Therefore
\[
 0\le\partial_\beta m\le6m\,\partial_hm\le6m^2/h.
\]
The last inequality is the tangent/chord consequence of GHS concavity and the finite-volume identity \(m(0)=0\). There is no missing factor of \(\beta\), and using three instead of six here would be incorrect.

Integrating \(\partial_\beta(1/m)\ge-6/h\) gives the rational bound on every intermediate temperature. It can be inverted only while its denominator stays positive. The author's hypothesis
\[
 \eta=6(\beta_c-\beta)M_\beta(h)/h<1
\]
is accordingly essential to this explicit estimate. It is imposed at a fixed positive field and at the actual lower endpoint. Convergence of the finite torus magnetization then makes its finite-volume versions strictly less than one for all sufficiently large tori. Integrating first and taking that limit second pays the endpoint passage without differentiating the infinite critical state in temperature.

The lower ratio bounds in MU3 follow from increasing the ferromagnetic coupling at a fixed nonnegative field. The upper bounds compare the critical response with the actual positive-field subcritical response. They do not compare it with the complete subcritical zero-field susceptibility unless a further, separately valid estimate is inserted.

## 3. Pressure direction and the coefficient three

The pressure is an increment from zero field per original site. At finite volume,
\[
 \partial_\beta P_{\beta,L}(h)
 =L^{-3}\sum_e
  [\langle\sigma_e\rangle_{\beta,L,h}
             -\langle\sigma_e\rangle_{\beta,L,0}].
\]
Each difference is nonnegative by GKS. At a homogeneous positive field,
\(\langle\sigma_u\sigma_v\rangle_h=m(h)^2+\Gamma_{uv}(h)\), whereas the zero-field mean is zero. Integrating GHS in the homogeneous field gives \(\Gamma_{uv}(h)\le\Gamma_{uv}(0)\). Consequently the same difference is at most \(m(h)^2\). Counting edges proves
\[
 0\le\partial_\beta P_{\beta,L}(h)\le3m(h)^2.
\]
This direction matters: the proof obtains an upper bound on the critical pressure from lower-temperature finite-field data.

The exact integration needed in MU11 is
\[
 \int_0^\varepsilon\frac{ds}{(1-ks)^2}
   =\frac{\varepsilon}{1-k\varepsilon},\qquad
 k=6M_{\beta,L}(h)/h.
\]
Thus the denominator is to the first power after integration. Concavity also gives \(hM_\beta(h)/2\le P_\beta(h)\le hM_\beta(h)\). Dividing the pressure difference estimate by the lower bound yields the same factor \((1-\eta)^{-1}\) as for magnetization. Finally
\[
 \eta\le\zeta:=12\varepsilon P_\beta(h)/h^2
\]
has the required direction. The pressure-only condition \(\zeta<1\) is sufficient, possibly stronger than \(\eta<1\). Boundary convergence of finite pressures is enough for the limit; no simultaneous volume/field asymptotic or differentiability at the critical endpoint is assumed.

## 4. Inverse-field criterion and what its sign supplies

For \(\beta\le\beta_c\), critical continuity gives the lower endpoint \(M_\beta(0+)=0\). Positive-field continuity, strict increase and the large-field limit one provide \(H_\beta(m)\) for every fixed \(0<m<1\). Strict increase follows, for example, by retaining a positive local variance contribution in the positive susceptibility on any compact field interval. The finite inverses converge by two-field bracketing, so their integrated slope inequality passes to the actual inverse:
\[
 0\le H_\beta(m)-H_c(m)\le6\varepsilon m.
\]
This reconstructs the classical equal-magnetization-line statement without assuming an infinite-volume inverse derivative exists.

For \(0<\beta<\beta_c\), GHS gives \(M_\beta(h)\le h\chi_\beta\), hence \(J_\beta(m)=H_\beta(m)-m/\chi_\beta\ge0\). The author uses this sign only to identify a nonlinear quantity. Indeed the proposed sufficient input implies
\[
 H_c(m_*)\ge H_\beta(m_*)-6\varepsilon m_*
 =J_\beta(m_*)+(\chi_\beta^{-1}-6\varepsilon)m_*
 \ge h,
\]
and therefore \(M_c(h)\le m_*\). By inherited TMI14, \(\chi_\beta^{-1}\le6\varepsilon\), so the coefficient on the required right side of MU15 is nonnegative. Positivity of \(J_\beta\) alone does not imply that stronger requirement. The manuscript keeps this distinction.

## 5. Original source normalization and the exact linear obstruction

The source is fixed \(f\ge0\), \(f\in C_c^\infty\), and \(N\) tends to infinity through all sufficiently large real values. Write \(A=\|f\|_\infty\), \(W_N=\sum_x f(x/N)\), and retain the variance \(V_N\) in the original infinite critical free state. The geometry supplies \(W_N\asymp_f N^3\) and \(V_N\asymp_f N^3\chi^c_{\lceil N\rceil}\).

Direct cancellation gives
\[
 \theta_Nq_N(u)
 =\frac{6\varepsilon_NV_N}{AW_N}
   \frac{W_NM_{\beta_N}(Au/\sqrt{V_N})}{u\sqrt{V_N}}
 =\frac{6\varepsilon_NM_{\beta_N}(h_N)}{h_N}.
\]
Increasing the local field vector to the homogeneous value \(h_N\) in enclosing free boxes bounds each positive-source mean, and then the outer-volume limit gives the actual homogeneous comparator. Multiplying by \(w_N(x)/\sqrt{V_N}\) and summing gives MU19. The normalization remains \(V_N\), without substitution by a periodic or subcritical variance.

The Lee–Yang response certificate has the correct direction and constant: for \(g_N=3-\mathbb E Y_N^4\), the inherited lower bound is
\[
 \frac{R_N(u)}u\ge\frac1{1+g_Nu^2/6}.
\]
An independently proved upper value \(R_N(u)/u\le1-\delta\) therefore forces \(g_N\ge6\delta/[(1-\delta)u^2]\). Likewise \(\alpha_NK_N=12\varepsilon_NP_{\beta_N}(h_N)/h_N^2\) exactly, and the original-state FKG/DLR pressure comparison has the upper direction needed in MU22. A log-mgf gap from \(u^2/2\) is converted by the old inequality \(u^2/2-\log\mathbb E e^{uY_N}\le g_Nu^4/24\). Neither conversion generates the positive gap.

The obstruction to linearization is stronger than a dimensional estimate. The proved complete-susceptibility bound gives
\[
 6\varepsilon\chi_\beta\ge1,
 \qquad
 \theta_Nq_N^{\rm lin}=6\varepsilon_N\chi_{\beta_N}\ge1.
\]
Consequently substituting \(h\chi_\beta\) or \(h^2\chi_\beta/2\) into the respective endpoint tests never verifies the strict denominator condition. This says nothing adverse about the actual positive-field denominator, which can be positive.

When \(\theta_N\to0\), one has \(q_N^{\rm lin}\ge1/\theta_N\to\infty\). Bounded actual \(q_N\le Q\) then really requires
\[
 \rho_N(u)=q_N(u)/q_N^{\rm lin}\le Q\theta_N.
\]
MU25 is a necessary nonlinear suppression for this comparator route. It is not inferred from a small exponential mass. The quantifiers are correctly restricted to fixed \(u>0\), or to compact intervals separated from zero with a uniform endpoint input. At fixed \(N\), letting \(u\downarrow0\) recovers \(q_N^{\rm lin}\); the claimed bounded comparator cannot extend uniformly to that endpoint in the shrinking thermal window.

## 6. Uniform joint window and the zero-field mass

The homogeneous mesoscopic comparison yields
\[
 M_c(h)\le U(h)
 =\min\{1,\inf_{R\ge1}[b_R+h\chi_R^c]\},\qquad U(h)\to0.
\]
The last limit is paid by fixing an integer \(R\), sending \(h\) to zero, and then using qualitative critical continuity \(b_R\downarrow0\). This inserts no rate for \(b_R\) and no pressure exponent.

Since \(M_{\beta_c-\varepsilon}(h)\le M_c(h)\), the endpoint condition is uniformly valid once \(6\varepsilon U(h)/h\le1/2\). Both ratio errors are then at most \(12\varepsilon U(h)/h\). For every fixed finite \(K\), this is at most \(12K U(h)\to0\) simultaneously for all \(0\le\varepsilon\le Kh\); sufficiently small \(h\) also keeps \(\beta_c-\varepsilon\ge0\). This is a genuine uniform statement, although it controls a ratio of two unknown common amplitudes.

At the original fixed positive \(u\), the variance lower bound gives
\[
 \varepsilon_N\chi^c_{\lceil N\rceil}
 \le KAu\,\frac{\chi^c_{\lceil N\rceil}}{\sqrt{V_N}}
 \le C_{f,u,K}\frac{\sqrt{\chi^c_{\lceil N\rceil}}}{N^{3/2}}
 \le C_{f,u,K}N^{-1/2}.
\]
Thus \(\beta_N\ge\beta_c/2\) eventually and TMI5's strict smallness condition eventually holds. Applied at \(n=\lceil N\rceil\), TMI5 gives \(nm_{\exp}(\beta_N)\le C\sqrt{\varepsilon_N\chi_n^c}\); since \(N/n\le1\), MU29 follows with exponent \(-1/4\). This is the axial **zero-field** mass of the actual homogeneous subcritical model. It does not give a positive-field mass estimate or place the source inside many independent correlation volumes. The old localized thermal stability result is separately credited and is not being counted as new here.

## 7. Primary-source reconstruction and dimension restriction

### Aizenman–Fernández

The primary source is [Aizenman–Fernández, JSP 44 (1986), 393–454](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf). The PDF has **2,542,230 bytes**, SHA-256 `62ca48a17157bb0024d1899f14bf0031f5a83f363b04bb3ab12c8b9801f85dc4`. A fresh web open succeeded; the preexisting PDF was also checked directly.

Actual local reading was LF70–150, LF381–440 and LF2518–2630 of `batch-14-magnetic-upper/af1986.txt`. Actual PDF images of printed pages **445–447** were viewed. This includes the parameter convention, §2.2 statements, Appendix B assumptions, (B.2), the constant-magnetization slope (B.7), and the complete printed proof sketch of Lemma B.1. The authors expressly leave elementary calculations out of that sketch; the finite proof in the reviewed main pays the calculations used here. Lemmas B.2–B.3 and the high-dimensional magnetization theorem were not audited in full.

The paper differentiates in \(\beta\) while holding \(\widehat h=\beta h_{\rm physical}\) fixed. Its \(|J|\) becomes six for the present unit-coupling nearest-neighbor graph. Thus its classical principle and MU6/MU12 use the same field convention. This review does not import the paper's high-dimensional upper amplitude or claim novelty for that principle.

### Panis

The versioned primary source is [Panis, arXiv:2608.24868v1](https://arxiv.org/pdf/2608.24868v1), dated **25 August 2026**, 32 pages. The PDF has **665,628 bytes**, SHA-256 `8e402d8ca600c4a5a75d02151c9bd080a304c8dc4a5a8f77c0534357c247fb4a`. A fresh web-reader open failed; the already acquired versioned PDF was hashed, read and rendered locally. That failure did not prevent actual source inspection.

Actual text reading was LF1–155, LF666–1145, LF1350–1560 and LF1642–1840 of `batch-14-magnetic-upper/panis2026v1.txt`. This covers the model, §§2.3–2.4, current/backbone definitions through the full Proposition 3.11 proof, the full Lemma 5.1 and Corollary 5.3 proofs, the random-set statement, and complete §6. Actual PDF images of pages **11, 16, 17, 22, 25 and 26** were viewed. The overbar in Proposition 3.11 and the dimensional powers were checked from images, not inferred from extraction artifacts. Cache paths are under `/workspace/scratch/4c66b6323be0/`.

Proposition 3.11 states \(d\ge2\), with differentiated coupling at least \(\beta_c/2\); its indicator counts \(e\in\bar\gamma\), the explored edge set. Differentiating the partition-function ratio produces a nonpositive GKS term; the remaining local factors give the displayed bound. This is framework information, not the sought magnetic upper estimate.

The following substitutions are this reviewer's dimension check on the displayed budgets, using only the available three-dimensional infrared upper bound:

| Display | Existing budget | Direct \(d=3\) consequence |
|---|---|---|
| (6.10) | \(n^{4-d}\) | \(O(n)\), not a uniform bound |
| (6.12) | \(\sum_{k\le n}kG_c(ke_1)\) | At most \(O(n)\) from \(G_c(ke_1)\le C/k\) |
| (6.14) | \((an)^2n^{2-d}\) | \(O(a^2n)\); fixed small \(a\) does not supply a uniformly small constant |

These are limits of the proposed substitution, not lower bounds on the actual random-surface quantities and not an impossibility theorem for refinements. On page 22, (5.20) also explicitly uses Theorem 2.7; page 11 restricts that magnetic upper estimate to \(d\ge4\). It cannot be used as an independent three-dimensional input to MU25. No Panis high-dimensional mass or surface theorem is a premise of MU3–MU29.

## 8. Inherited inputs and final boundary

The reviewer read [source-audit](source-audit.md) completely, 225 LF, including the original-state FKG/DLR argument and pressure certificate; [real-response](real-response.md) through LF259, including the mesoscopic comparison, Lee–Yang response bound and real-scale source geometry; [thermal-mass-input](thermal-mass-input.md) at LF1–71 and LF164–204, including TMI5 and the complete TMI14 derivation; and its [designated review](thermal-mass-input-review.md) completely, 122 LF. Their respective main blobs are `a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3`, `11da5317724ca6acf22f66e39651bbfabae14733`, and `43cda49fd02e93ae353ba5f5b45117b986613c2b`; the TMI review blob is `0257951bbd9cbdf29a47725d4ad247716914a765`.

The reviewer also read the MA4 context in [magnetic-amplitude](magnetic-amplitude.md), LF1–72, and [thermal-scale](thermal-scale.md), LF1–125, and had read the complete 298-LF [periodic-magnetic-pressure](periodic-magnetic-pressure.md) earlier in this batch. Their later uninspected portions or primary ancestors are not silently claimed as a new full audit. In particular TMI's full spectral proof and its previously reviewed ADC source audit are inherited, rather than reconstructed afresh in this magnetic review. None of the peer units' new thermal chains or the concurrently written thermal-endpoint main is required for this verdict.

Verification used finite-volume algebra, sign and limit-order reconstruction, original-scale cancellation and actual primary text/image inspection. **Zero mathematical programs** were run: no simulation, symbolic experiment, finite-spin enumeration, proof-assistant execution or old-checker replay. Hashing, text extraction and rendering establish identity or reading access only. No correction to either frozen author object was necessary.

The usable new interface is a positive-field endpoint estimate with an explicit transfer cost and a necessary nonlinear suppression. The critical upper amplitude itself remains unpaid. Fixed pure-power normalization, convergence through all real meshes, all real-Schwartz mixed moments, a positive original non-Gaussian witness, full OS including clustering, smooth separated kernels, and full finite-image Möbius covariance remain **OPEN**.
