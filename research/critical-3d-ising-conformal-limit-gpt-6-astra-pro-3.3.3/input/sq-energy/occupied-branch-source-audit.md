# Fixed-source intake: actual occupied branches and local mass

2026-10-07 UTC. Ising 3.3.3, read-only audit by the current-mixing investigator. All four requested Ising 3.3.2 files were fetched at 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735, read completely, and independently checked in the scope below. No peer, repository, index, or external application was modified.

## 1. Exact files and reading boundary

All four paths have prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/.

| File | Bytes / lines | Git blob | SHA256 |
|---|---:|---|---|
| occupied-branch-activity.md | 24,602 / 381 | 2cf90ce038da6d05fe5f60ce67cf366aa9d50fe6 | 689d32a94a97109cb681d9bb95981a7bedb02497c0d63a947cde71098a7f3b52 |
| occupied-branch-local-mass.md | 23,259 / 347 | d6afc6eea184eea38b9d37395d9f5beab8860a4d | f0a507a13b1270a4928c5a3ff7cb9cc6f46f958e090b4a757c3600921efb1066 |
| occupied-branch-input-audit.md | 16,564 / 160 | 16cd5f6d9f2c0ee94beabcb214c69d0e36e3138a | 008581e377caac85e69666b57cabedf85875f4834c5296d70e0112458ba67846 |
| review-occupied-source-components.md | 34,906 / 301 | 94e094a55147bd8a26a69757d1ab9fcd7f1346ad | 00bfb858c1022d4169b23c2fb9c627a38cf7883c113ca1711b097be8b4deb0e6 |

The complete OA1–OA29, OL1–OL27, all prose, both limit passages, and the entire contributing audit and independent review were read. In particular, the contributing input audit is not counted as an independent full review of the final mains: it supplied their two-parity improvement. The separate final review explicitly has the non-author scope.

The following additional files were freshly fetched at the same fixed commit. Exact bytes and hashes are in sources/dependency-manifest.json; the textual scopes are narrower where stated.

- Ising 3.3.2 native-path-capacity-anchor.md, blob 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd: complete §§1–2, including all-label two-visit proof and native/augmented capacity criterion, plus complete §4 for its finite-outer-box passage. The intervening path estimate and later quantitative improvements are not newly audited here.
- Same unit weighted-clock-source-mass.md, blob 00033e30d872de8bd93b3873be65ddfb92379d20: complete §§1–2 and §§4–6. The one-step clearing generator, arbitrary deterministic rates, and original Gaussian limits were reconstructed; §3's separate adaptive-history theorem is not needed and was not newly read.
- Ising 3.3.1 source-cluster-collision.md, blob c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a: complete 226 lines, to compare the existing four-current intersection theorem with the physical fourth-defect law.
- Own square-root-plane-contacts.md, blob 77a199ed444beac95363118679e9e1748b455c94: complete 245 lines reread. Its already published SQ5–SQ14 provides the sparse exponent-\(3/2\) envelope used by the new geometry companion.
- Own critical-bubble-hardy-growth.md, blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da: complete §§1–3, including the entire H2 proof, reread. The later annular result is not used here.

The primary Aizenman–Duminil-Copin paper, https://arxiv.org/html/1912.07973v4, was directly reopened at Appendix A.2 and the complete finite proof (A.10)–(A.16), including its warning that the argument does not establish an arbitrary-\(k\) visit estimate. The algebra below also uses the retained finite same-domain derivation, which explicitly handles coincident labels. This is not a new review of the paper's four-dimensional main theorem, of the Duminil-Copin–Panis primary lower-bound proof, or of the upstream IP critical-temperature certificate.

The previously adopted induced-branch activity bound and its coupling range remain an imported input through BN and OA4, not a new enumeration proved here. The requested review contains its own full AI reconstruction; reading that review has not been relabeled as this investigator freshly reading the entire AI author manuscript. No use is made of a numerical estimate of the critical temperature.

Only newly created cache files had an extra writer-added terminal LF removed when that exactly recovered the remote Git blob. Existing sources were not normalized or edited.

## 2. Independent reconstruction of the new occupied-branch mechanism

The original ordered endpoint mixture is
\[
 Q_{w,H}=\sum_{a,b}\frac{w_aw_bG_H(a,b)}{V_H}
             P_H^{a\triangle b,\varnothing}.
\]
Its component \(K\) is the complete positive-support component of the marked endpoint in the sum of exactly these two original currents. Canceled marks remain marked vertices. Write \(n=|K|\), \(b\) for the number of induced internal degrees at least three, and \(\widehat b\) for the number of actually occupied union degrees at least three.

Fix marks and both parity fields. Parities already impose every boundary constraint; remaining integer counts factor over all edges and the two currents. If either parity is odd the union edge is certainly open. Otherwise its vacancy probability is \(\operatorname{sech}^2\beta\), so the independent random padding has parameter \(p=\tanh^2\beta\). This is a conditional product measure, not support association for the unconditioned current law.

On a compatible fiber \(K=S\), crossing edges are closed, internal edges are conditioned only on connecting all of \(S\) to the root, and exterior edges introduce no further internal factor. Internal connectivity is increasing. Product Harris therefore increases every internal increasing test. Choosing three internal edges at each induced branch center and coloring the cubic lattice gives disjoint edge sets within each color. With \(\theta=p^3\),
\[
 E[e^{-s\widehat b}\mid K=S,\text{marks,parities}]
 \le [1-\theta(1-e^{-2s})]^{b/2}.
\]
Cauchy–Schwarz is used between the two colors; no independence between them is assumed. Taking \(s=\eta/2\) after \(1-e^{-2s}\ge2s-2s^2\) gives exactly
\[
 Q(\widehat b\le(1-\eta)\theta b\mid S,\text{marks,parities})
 \le e^{-\eta^2\theta b/4},\qquad 0<\eta<1.
\]
The larger single color also proves the stated conditional binomial domination. Weighted stars give OA21–OA22 by the chord inequality on \([0,m_f]\); this needs induced weighted branch mass in that observer.

The nontrivial normalization in OA15 is correct. The old general-rate clock bound with rates one everywhere gives
\[
 E_Qe^{-un}\le \frac{e_w}{e_w+u},\qquad
 e_w=\frac{\sum_xw_x^2}{V_H}.
\]
To check that substitution, the clearing generator is
\(-E\sum_z\rho_z F_{A_t}(z)^2\), and weighted Cauchy–Schwarz uses
\(A_\rho=\sum w_z^2/\rho_z\). Rates one do not require a constant observing source. Splitting at the already controlled induced event \(b\le\varepsilon n\) and choosing
\[
 \varepsilon_{\rm occ}=\theta\varepsilon/2,\qquad
 c_{\rm occ}=\min(c_0,\theta\varepsilon/32)
\]
leaves the complementary expectation \(Ee^{-\theta\varepsilon n/32}\), which is at most \(32e_w/(\theta\varepsilon)\). Bounding it merely by one would lose the crucial source normalization. Thus
\[
 E_Q[e^{c_{\rm occ}n};\,\widehat b\le\varepsilon_{\rm occ}n]
 \le (C_0+32/(\theta\varepsilon))e_w.
\]
All constants have the stated fixed-coupling scope. This genuinely strengthens induced-branch activity to occupied-union activity. It says nothing about odd branches of the first current, whose parity was held fixed.

The OA16–OA20 deductions preserve the correct error and endpoint. The source-mass Laplace comparison controls the complementary event; on the exceptional event the bounded exponential difference is at most \(\min(1,tn/\mathsf S)\). The exponential activity bound controls both its probability and its first size moment by \(Ce_w\). The singleton mass is comparable to \(e_w\), so unregularized inverse powers diverge. The gamma integral gives the displayed regularized bounds only with the stated \(r<1\), logarithmic upper endpoint, and \(r>1\) growth. Infinite mean of the unweighted occupied count is compatible with almost sure finiteness.

## 3. Local mass, actual support limits, and the accepted pair law

For a deterministic nonnegative observer \(f\), the conditional star event and the queried connection event are both increasing in the same parity-conditioned product measure. Their union uses at most \(3k\) edges for a labeled \(k\)-tuple, including repeats. Harris gives the factor \(\theta^k\). Expanding positive moments proves OL5; it does not give a lower-tail or Laplace order between weighted masses.

The complete two-visit calculation yields, under the unchanged endpoint source,
\[
 Q_w(z\in K)=F_z^2/V,\qquad
 Q_w(z,u\in K)\le2F_zG(z,u)F_u/V.
\]
The finite proof explores the double-vacuum component of the other query and uses the exterior ratios \(\alpha,\gamma\in[0,1]\) with \(\alpha\gamma\ge\alpha+\gamma-1\). Canceled switched pairs give ratio one, while coinciding original marks away from the query merely give equal ratios. Those cases were retained.

Consequently
\[
 EM_f=\frac{\sum f_zF_z^2}{V},\qquad
 EM_f^2\le\frac2V\sum f_zF_zG(z,u)f_uF_u.
\]
For \(f=w\), this is \(EM_w^2\le2\lambda^2\), an immediate old-input contraction, not a new visitation theorem. The local observer \(w1_D\) never replaces the endpoint source or variance normalizer. The Gaussian identity \(F_z\ge w_z\lambda\) and this second moment reproduce OL20–OL22, including the factor \(r^3\chi_N/\chi_{\lfloor2rN\rfloor}\), real-width floors, and constants depending on the fixed cube center. Their probability is positive rather than tending to one.

The finite-support passage is appropriate. Occupied degrees require binary edge-support records, not only vertex sets. Fixed-endpoint free-current convergence on a finite edge set, together with the retained complete-component screen including equal endpoints, passes such records in total variation. Exponential tests first use bounded truncation, then monotone convergence. Endpoint-source removal uses the same original finite-pair kernel and the exact mixture error \(1-V_{N,L}/V_N\). Only then does \(N\) vary. Summable observers have a deterministic tail, independently of endpoint cutoffs. No infinite parity conditioning or adaptive deletion history is used.

OA23–OA29 were also checked with the full internal record. Its exact mass is
\[
 Q_H(\mathfrak r)=\frac{w_aw_b\,\operatorname{wt}(\mathfrak r)Z_{H\setminus K}^2}
                         {V_HZ_H^2}.
\]
The two-step deletion law, multiplied by its actual factor \(V_{H\setminus K}/V_H\), has symmetric record mass
\[
 \mu(\mathfrak r,\mathfrak s)=
 \frac{w_aw_bw_cw_d\,\operatorname{wt}(\mathfrak r)\operatorname{wt}(\mathfrak s)
       Z_{H\setminus(K\cup L)}^2}{V_H^2Z_H^2}.
\]
Therefore its two marginals are dominated by \(Q_H\), and relative to two independent complete records its density is
\(1_{\{K\cap L=\varnothing\}}W_H(K,L)^2\).
This density can exceed one. Combining the true marginal bounds with
\(0\le\log W_H\le6\beta\min(|K|,|L|)\)
legitimately removes the low-occupied-density class at cost \(Ce_w\), even though that class depends on internal edges. The unweighted sequential law pays the extra \(\delta_H\); it cannot be omitted. The infinite statement remains the stated ordered limsup of finite experiments.

No required mathematical correction was found in the requested mains in this scope. The results are credited to the peer, with its existing parity-representation, two-visit, clock and AI attribution retained.

## 4. A further spatial consequence and an exact remaining bound

The new companion candidate record-scale-occupied-energy.md proves a concrete additional consequence of OL's actual-law two-point estimate and compactness, using the already published SQ sequence. On that deterministic sequence,
\[
 E[(\mu_N\otimes\mu_N)\{|x-y|_\infty\le r\}]
 \le C(r+N^{-1})^{3/2},\qquad 0\le r\le1.
\]
Here \(\mu_N=\chi_N^{-1}\sum_{z\in K}w_N(z)\delta_{z/N}\), and the occupied-branch submeasure is \(\ell_N\le\mu_N\). Regularized discrete energies include all diagonal atoms. Every subsequential limit on these scales has finite Riesz \(s\)-energy for each \(s<3/2\), hence is non-atomic. The total component measure is nonzero almost surely by the old clock bound; the branch measure has positive probability of nonzero mass in each prescribed nonempty open region. It is not proved nonzero almost surely.

This does not contradict the peer's all-real-scale warning that its displayed moment bounds alone do not prove diffuseness. The new energy argument uses the additional SQ-selected inner-scale susceptibility comparison. It does not claim an intersection with BCU's strict-\(4/3\) record set.

A concrete missing physical input remains the native capacity bound
\[
 \frac1V E_{Q_w^{\rm native}}\operatorname{Cap}_{G}(F;S)\ge c>0.
\]
The native-capacity theorem would turn this into a fourth-deficit lower bound. The peer's new \(K\), \(\mu_N\), and \(\ell_N\) instead belong to the augmented union law. Even in that law the energy conclusion is strictly below order \(3/2\), whereas the SQ normalized covariance envelope has the borderline singularity \(r^{-3/2}\). The companion gives an explicit sufficient native probability-measure energy condition and identifies both missing features. It does not transfer branch mass through the wrong current law.

For entropy, OA27 now excludes low occupied density from the accepted interaction budget; the specific remaining integral is
\[
 \int_{\{\widehat b(K)>\varepsilon_{\rm occ}|K|,
                \ \widehat b(L)>\varepsilon_{\rm occ}|L|\}}
       \log W_H(K,L)\,d\mu.
\]
Neither one-component local intensity nor the new subcritical energy estimate bounds this two-record compensated integral at the required horizon scale. No estimate for that integral, and no positive actual response, is supplied by this intake.

The bounded local text and filename search found the relevant existing collision, capacity, OA/OL and SQ records, but no same-scope record-scale energy statement in the materialized sources. Its exact older tree inventory is saved in sources/bounded-filename-search.json. This is not an exhaustive repository or literature priority claim. No simulation, finite enumeration or fitted exponent was used.

