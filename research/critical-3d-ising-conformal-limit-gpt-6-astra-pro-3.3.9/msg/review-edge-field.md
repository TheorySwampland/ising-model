# Independent review: sharp real-pressure transfer for five field sites

Unit: **Ising 3.3.9**. Batch 08. Reviewer: patch_response. Author: root (Lacia).
Date: 2026-10-09 UTC.

Subject: [work/edge-field.md](../work/edge-field.md), the complete manuscript, including EF1--EF13, all intervening proofs and the stated continuation boundary.

## Frozen identity and disposition

- UTF-8 bytes: 11,189.
- LF count: 191.
- SHA256: 3c7fdb5101354710a388c1440b42c3ecd369efb851172981f79e06e431520778.
- Git blob: b4b1e0956b60646aed0f47db55acbccfb04afa96.

**PASS, with no requested correction.** The author manuscript was not edited. The review independently reconstructs the finite coefficient calculation and its integration along actual couplings. It does not elevate the numerical nonviolation report into evidence for an unrestricted theorem.

## 1. Exact inherited scope of the fourth-order input

The finite statement in [fourth-order-transfer.md](../work/fourth-order-transfer.md), FT1--FT5, applies on an arbitrary finite vertex set to every collection of finite nonnegative pair couplings. Zero coefficients include prospective edges. The fourth marked spins need not be disjoint from the edge whose coefficient is increased. That input was read in full earlier in this branch; its finite proof and its [independent review](review-fourth-order-transfer.md) were reread for this review. The Defect manuscript and its ancestors were not newly fetched as part of this additional edge-field review.

The inherited proof uses real characters of the four-state clock representation. Its comparison has the product normalizer of the two clock laws, and its expansion has nonnegative coupling coefficients. The algebraic identity relating the fourth character to \(-U_4/2\) allows repetitions. Nothing in this finite argument requires a planar or acyclic graph, an isolated source region, or a degree bound.

Consequently \(-U_4(A)\) is nondecreasing in the particular coefficient \(J_e\), with all other coefficients fixed. Finite analyticity converts that comparison into a nonnegative derivative, including a right derivative at zero. The derivative of \(G_A\) is precisely \(C_e(A)\).

For \(A=\{i,j,k,l\}\), differentiating its three pairing products gives
\[
\begin{split}
 C_e(A)\le {}&
 C_e(ij)G_{kl}+C_e(kl)G_{ij}\\
 &+C_e(ik)G_{jl}+C_e(jl)G_{ik}\\
 &+C_e(il)G_{jk}+C_e(jk)G_{il}.
\end{split}
\]
These are the six unordered-pair choices in EF4. There is no extra factor two, and the argument does not use an ordinary sixth-cumulant sign.

If an endpoint of \(e\) also belongs to \(A\), the covariance identity still holds: repeated spin factors reduce using \(\sigma_x^2=1\). This changes neither the product rule nor its coefficient. The possibility that \(e\) is itself one of the six marked pairs is covered.

## 2. The actual field polynomial and its counting

For every field site, the exact identity
\[
 e^{h_i\sigma_i}=\cosh h_i(1+r_i\sigma_i),\qquad r_i=\tanh h_i,
\]
produces the same product of hyperbolic cosines in the tilted numerator and denominator. Spin reversal removes the odd subsets, including in the numerator with the even observable \(\eta_e\). Subtracting \(g_e\) times the denominator gives exactly EF6. In particular the denominator is the actual normalized zero-field expectation of the field polynomial; no field-dependent change of FK weights is omitted.

All even spin moments and the covariances \(C_e(A)\) appearing here are nonnegative by GKS. Thus \(Z_Q^*\ge1\), and the lower bound in EF8 follows directly from the numerator. This remains true when some fields vanish or when the marked edge overlaps the field support.

For \(|Q|\le5\), the nonempty even subsets have size two or four. Each four-set in the numerator is replaced by the six terms just displayed. Fixing the chosen covariance pair \(\{i,j\}\) leaves exactly one disjoint pair \(\{k,l\}\) in each such term. Conversely every chosen pair and every disjoint complement pair correspond to exactly one four-set and one of its six product-rule terms. The regrouping in EF7 has neither an omitted term nor a double-counting coefficient.

The remaining field support has at most three vertices, so
\[
 1+\sum_{\{k,l\}\subset Q\setminus\{i,j\}}r_kr_lG_{kl}
 = Z_{Q\setminus\{i,j\}}^*
\]
is its complete even-subset polynomial. Every term of that polynomial occurs with the same coefficient in \(Z_Q^*\). Nonnegative coefficients therefore justify the ratio bound by one and prove EF8. The one-site case gives zero because every nonconstant source subset is odd; an even observable is unchanged under a single-site field in a spin-reversal invariant state.

## 3. Common raw field and coupling integration

For the same nonnegative weights in both models,
\[
 M^2=\sum_iw_i^2+
       2\sum_{i<j}w_iw_j\sigma_i\sigma_j.
\]
The first term is constant. This verifies the exact factor two in the covariance preceding EF9 and the factor \(1/2\) in its upper bound. For \(h\ge0\), \(\tanh(hw_i)\le hw_i\); for \(h<0\), simultaneous spin reversal gives the same even edge expectation.

The log moment generating function is the difference of the field and zero-field log partition functions. Differentiating both normalizers along \(J(s)\) therefore gives EF10 with
\(G_{e,s}(\mathbf h)-G_{e,s}(0)\), rather than an uncentered field correlation. The fields and hence their hyperbolic tangents are fixed during this interpolation.

The same edge derivatives with those nonnegative coupling increments give
\(\partial_s G_{ij,s}\). Integrating their sum proves EF1 without an extra volume or edge-count factor. The diagonals of \(M^2\) agree in the two models, so
\[
 V-v=2\sum_{i<j}w_iw_j(G^+_{ij}-G^-_{ij}),
\]
which proves EF2 exactly.

The two separate estimates in EF11 are also correct. The uniform hyperbolic-tangent bound gives a sum of two-point increments; each such increment with positive source weights is bounded after multiplication by \(w_iw_j/w_{\min}^2\). Taking the smaller of that estimate and EF2 gives the displayed minimum.

The finite-to-free-volume passage fixes the finite source first. All observables concerned are then bounded functions of finitely many spins, and ordinary local correlation convergence suffices. The claim does not require an infinite-volume fourth-order differentiation theorem. A smaller free graph can be padded by isolated vertices before applying the finite comparison.

## 4. Separate variance normalization

For a nonzero positive source, \(v\ge\sum_iw_i^2>0\), and GKS gives \(0<q\le1\). The larger-normalization comparison from EF2 is
\[
 0\le p_U(t)-p_Z(t)\le d t^2/2.
\]
The identity \(p_Z(t)=p_Y(\sqrt q\,t)\) is exact. Positive-source GHS, together with symmetry and unit zero-field variance, gives \(0\le p_Y'(s)\le s\) for \(s\ge0\). Its integral between \(\sqrt q\,t\) and \(t\) is at most \(d t^2/2\).

Thus both \(p_U(t)\) and \(p_Y(t)\) belong to the same interval of length \(d t^2/2\) above \(p_Z(t)\). EF12 uses this interval fact correctly; adding the two upper bounds would unnecessarily lose a factor two. Symmetry supplies negative \(t\). At \(d=0\), both differences vanish for every real field.

The resulting growing-window statement \(dT(d)^2\to0\) is for actual real pressure. The manuscript does not differentiate that estimate to claim magnetization or susceptibility control. Nor does it assert that the separately normalized pressures themselves are ordered.

## 5. The unproved higher-degree continuation

Under the explicitly conditional EF13 for all relevant even subsets, the same finite sum can be regrouped as
\[
 \sum_{\{i,j\}\subset Q}r_ir_j C_e(ij)
 \sum_{\substack{B\subset Q\setminus\{i,j\}\\ |B|\ {\rm even}}}
     r_B G_B.
\]
The inner sum is the full \(Z_{Q\setminus\{i,j\}}^*\). This proves that EF13 is sufficient for the claimed unrestricted continuation.

For two sites, EF13 is equality. For four sites, it is exactly the differentiated fourth-order result checked above. A six-site set supplies a genuinely additional coefficient condition within this proof. No claim about its validity is established by the coefficient regrouping itself. In particular, an undifferentiated Wick bound cannot be differentiated to fill that gap.

The recorded 320-graph floating-point search was not rerun and its implementation was not audited in this mathematical review. Its reported ratio is not used in any step above. The manuscript correctly treats the search as a scope-limited exploration and does not claim an all-support pressure theorem from it.

## 6. Boundary relative to the original research problem

The theorem permits arbitrarily many exterior spins and couplings, but at most five actual field sites. The original positive smooth probe has an increasing number of such sites. Replacing those spins by five block magnetizations would invalidate the binary-spin field polynomial and the pair-Hamiltonian premise. The manuscript expressly avoids that replacement.

This is a new finite real-pressure transfer consequence of the already adopted fourth-order coupling order. It supplies no positive normalized fourth amplitude or bounded normalized first zero for the original diffuse source. It supplies no pure-power normalization, full-mesh field limit, OS completion or Möbius covariance.

**Final disposition: PASS at the frozen identity above.** No mathematical correction, numerical rerun, external theorem import or author-file edit was required.
