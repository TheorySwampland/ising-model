# HU revision record: author-v1 to author-v2

The independent reviewer requested two precise corrections: an explicit partition-sum convention for the powers of two in HU7, and a full homogeneous-field row passage combining the newly proved HU8 with EFNR component total variation. The author accepted both. The original v1 bytes are preserved unchanged. No HU1–HU16 tagged formula changes; the actual normalizer ratio, inverse-half coefficient and all original-model limitations are unchanged.

The author actually read the complete revised body, all 399 LF, without display truncation and froze author-v2 at 2026-10-12 15:01:06 UTC. The final independent review remains a subsequent task; this record is not an independent verdict or author reception of a final report.

| Version | Path | Bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- | --- |
| v1 | versions/homogeneous-deletion-loss-inverse-half-row-author-v1.md | 14,856 / 365 | 482f52ed8190e9664aeb52bd3113ce4f65f1caf1 | 1a594e789fe36626d93b7ed1b0ac9a9963b2ec5e116db690abe403a14dd8bf30 |
| v2 | homogeneous-deletion-loss-inverse-half-row.md | 16,635 / 399 | 7c3e137358596b54468093c0c64e99cde9b5476e | c16eeb40b9eb109ffea0200dc16bd77144d5a6ea6462f4cfd3fed9a3f4e63b30 |

A direct extraction of all sixteen displayed HU-tagged blocks finds exact string equality in the two raw bodies. The complete text diff below records the normalization insertion, the row-passage proof and its four source/attribution adjustments. It is included verbatim; no unlisted text change occurred.

```diff
--- author-v1
+++ author-v2
@@ -111,6 +111,18 @@
 
 ## 2. The actual homogeneous-field ratio has a local expression
 
+Only in the partition notation of this section, use the unnormalized
+finite partition sum
+\[
+ Z_U(h)=\sum_{\sigma\in\{-1,1\}^U}
+       \exp\!\left(\beta\sum_{ab\in E(U)}\sigma_a\sigma_b
+                         +h\sum_{x\in U}\sigma_x\right).
+\]
+This differs from EFNR's \(2^{-|U|}\)-normalized partition convention
+by a constant factor; every normalized \(L_U(h)=Z_U(h)/Z_U(0)\)
+and the actual ratio below are unchanged. It fixes the powers of two
+in the explicit local calculation.
+
 Let \(h\ge0\) be fixed and finite. On any containing \(H\) which includes
 \(C\) and all its neighbors, write
 \[
@@ -149,8 +161,9 @@
 No quotient of infinite partition functions appears.
 At \(h=0\), this ratio is exactly one. The finite positive-field
 comparison gives \(0<\mathcal R_{\beta,h}(C)\le1\).
-This is the homogeneous full normalizer used by EFNR after its
-fixed-subcritical passage, not an exterior-only likelihood.
+This is the homogeneous full normalizer obtained from EFNR's finite
+ratio, with the fixed-hole passage proved here, not an exterior-only
+likelihood.
 
 ## 3. Passing the finite CP comparison without an infinite source product
 
@@ -204,7 +217,8 @@
 are later chosen with \(\beta=\beta_R(s)\). It is not a profile-pair
 prior, a double-sourced law, or a probability measure.
 
-EFNR's actual full-field identity and fixed-subcritical passage give
+EFNR's finite full-field identity, its complete-component convergence,
+and the fixed-hole ratio limit HU8 together give
 \[
  \Sigma_\beta(h)
  :=\sum_y\operatorname{Cov}_{\beta,h\mathbf1}
@@ -215,6 +229,23 @@
 For clarity, the field source is genuinely homogeneous in HU12.
 The fixed Gaussian-field row from CP is a different response.
 
+Here is the full fixed-field row passage. For each fixed endpoint \(y\),
+EFNR20 gives total variation of the complete finite component law on
+the countable space of finite vertex sets. On each fixed finite set
+\(C\), HU8 passes its actual homogeneous ratio; every squared ratio is
+in \([0,1]\). Restricting first to finitely many component sets and
+then using total variation pays the expectation limit. The finite
+EFNR identity, the zero-field limit of \(G_H(0,y)\), and the local
+positive-field spin limits therefore identify the limit as
+\(\operatorname{Cov}_{\beta,h\mathbf1}(\sigma_0,\sigma_y)\).
+Finally the finite nonnegative covariance is at most \(G_H(0,y)\),
+by that same ratio identity, and
+\(G_H(0,y)\le G_\beta(0,y)\) with \(\sum_yG_\beta(0,y)<\infty\).
+This proves both the convergent full row and HU12, at each fixed
+\(\beta,h\). It uses HU8's new homogeneous ratio passage together
+with EFNR's component theorem, rather than attributing the full
+homogeneous row limit to the prior text alone.
+
 Let \(m_\beta(h)=E_{\beta,h\mathbf1}^{\mathrm f}\sigma_0\).
 On every finite free graph,
 \[
@@ -223,7 +254,7 @@
        \operatorname{Cov}_{\beta,H,t\mathbf1}(\sigma_0,\sigma_y)\,dt
  \qquad(a<\infty).
 \]
-At each fixed \(t\), EFNR gives convergence of the row, with bound
+At each fixed \(t\), the preceding argument gives convergence of the row, with bound
 \(\sum_yG_\beta(0,y)=\chi_\beta\). This constant is also an integrable
 majorant on the fixed interval \(0\le t\le a\). Passing the finite
 identity, using zero-field spin-flip symmetry, yields
@@ -335,11 +366,14 @@
 The complete EFNR body was actually read from
 [the immutable original-field-normalizer source](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md),
 Git blob \(\mathtt{33db3c7b16e49cdc48149081f70bf2f6e1fd7d93}\),
-25,009 bytes / 333 LF. Its finite arbitrary-nonnegative-field identity,
-complete-subcritical-component passage and summable endpoint row
-supply HU11--HU12. It already proves the finite full loss and the
-exact second-field-derivative connection. HU6's nonsummable-source
-difference passage is separately justified above.
+25,009 bytes / 333 LF. Its finite arbitrary-nonnegative-field identity
+and complete-subcritical-component total variation are the adopted
+inputs for HU11--HU12. The actual homogeneous ratio limit is HU8;
+Section 4 explicitly combines it with those inputs and the summable
+zero-field endpoint majorant to prove the whole homogeneous row limit.
+EFNR already proves the finite full loss and the exact
+second-field-derivative connection. HU6's nonsummable-source difference
+passage is separately justified above.
 
 For HU3, only the ordinary finite fourth-order Lebowitz bound and GKS
 are used, including repeated marks. The complete self-contained
```
