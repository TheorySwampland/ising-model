# Additional proof source for the IT coupling-monotonicity input

Unit **Ising 3.3.10**, 2026-10-12 UTC. Source reader: /root in this unit. **The sole complete independent source-adoption review returned scoped PASS; root has personally received its entire 212 LF, Sections 1–14, and accepts all stated proof, source-depth, fixed-source-limit and exclusion boundaries.** The [source-adoption review](it-monotonicity-source-addendum-review.md), by `/root/batch24_integration`, is 24,141 bytes / 212 LF, blob `f0a68af8584263e04b132e10e2598bc383353ea4`, SHA256 `e67854203aee65f3d8ff0bf01c4ddbae9f22ec6d5b715cbf25b6fc49833ea837`. This is one additional source-adoption verdict and zero new IT, IID or MCD mathematical votes; author reception adds no vote. Only this exact status phrase was replaced after review, and reversing the recorded replacement restores the complete 7,590-byte / 72-LF candidate, blob `2a67928200d595e246d2ef0d6d4cf8f18b681238`. This note records an additional proof of an already used theorem. It does not change the published IT mathematical text, its review, its hypotheses, or its conclusions. The original problem remains **OPEN**.

## 1. The precise existing input

The [published IT theorem][IT] uses monotonicity of the **unnormalized** quantity
\[
 D_{\Lambda,\beta}(w)=-\kappa_{4,\Lambda,\beta}(U_w,U_w,U_w,U_w),
 \qquad U_w=\sum_{x\in\Lambda}w_x\sigma_x,
 \qquad w_x\ge0,
 \tag{MS1}
\]
for fixed source coefficients, finite zero-field free ferromagnets and increasing nonnegative couplings. Its original source was the statement of Camia--Jiang--Newman, Theorem 1, at the reading depth already recorded in IT26. This note supplies an additional directly inspected proof source; it does not retrospectively claim that the complete printed CJN proof was read in IT26.

At the fixed remote commit `6b7e5da0cef605f91d518621e50f480cf9ab9e24`, peer unit Ising 3.3.5's [AM59][AM] proves, for every even list of labelled occurrences,
\[
 U_J(A)=(-1)^{|A|/2+1}\kappa_J(\sigma_{a_1},\ldots,\sigma_{a_{|A|}})\ge0,
 \qquad \partial_{J_{uv}}U_J(A)\ge0.
 \tag{MS2}
\]
Physical sites in the list may repeat; the differentiated pair \(u,v\) is distinct, zero couplings are allowed, and all interactions are finite. The known sign and monotonicity statements retain AM's Shlosman/CJN attribution. The alternative proof belongs to peer 3.3.5's recorded authors; this unit claims no priority for it.

## 2. Proof mechanism actually checked

AM3–8 reconstruct the finite component identity from the exponential current series and a labelled-path switching involution. With the normalized partition \(Z_H(h)=2^{-|H|}\sum_{\sigma_H}e^{\mathcal H_H(\sigma,h)}\), the complete source-plus-vacuum root-component weights satisfy
\[
 \operatorname{Cov}_{J,h}(\sigma_u,\sigma_r)
 =\sum_{C\ni u,r}\omega_{ur}(C)
 \left[\frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}{Z_\Lambda(h)/Z_\Lambda(0)}\right]^2,
 \qquad \omega_{ur}(C)\ge0,\quad\sum_C\omega_{ur}(C)=G_J(u,r).
 \tag{MS3}
\]
The measure is not divided by \(G_J(u,r)\). Repeated-root singleton components remain present. Positive-field current expansions prove the numerator identity first; finite analytic continuation then justifies its derivatives at zero. No positive signed-current expansion is required.

For an even derivative block \(B\), define the zero-extended deletion difference \(D_C(B)=U_\Lambda(B)-U_{\Lambda\setminus C}(B)\). Field differentiation of MS3 gives AM12's exact polynomial over even partitions, with a factor \(2^{|\pi|}\). The induction keeps signs through order \(2m\), but coupling monotonicity only through order \(2m-2\), before proving the next monotonicity statement. The highest deletion difference may still be signed and is used only through \(D_C(B)\le U_\Lambda(B)\).

Select the partition block containing one extra labelled occurrence, average over all \(2m\) original root occurrences, and then interchange the two extra occurrences. The two coefficients \((2m-|S|)/m\) and \(|S|/m\) average to one. This yields AM19's upper bound
\[
 U_J(u,v,A)\le \sum_{\substack{S\subset A\\ |S|\ {\rm odd}}}
 U_J(v,S)\,U_J(u,A\setminus S).
 \tag{MS4}
\]
The finite coupling derivative is exactly the right-hand side of MS4 minus its left-hand side. Thus the next coupling monotonicity is obtained before using its deletion sign to prove the next Ursell sign. The induction starts with the nonnegative current-series two-point function. It does not assume the theorem it is proving, differentiate a pointwise comparison, or assert that coincident-pin cumulants vanish at zero coupling.

Only this displayed finite proof mechanism and its fourth-order specialization are adopted here. AM22's eighth-energy application, historical conditional estimates, and separate audits of printed CJN auxiliary steps are not premises of this note and have not been newly adjudicated here.

## 3. Exact application to the IT source and its limit order

Take \(|A|=4\) in MS2. Expanding MS1 over its four **ordered** source labels gives
\[
 D_{\Lambda,J}(w)=\sum_{x_1,x_2,x_3,x_4\in\Lambda}
 w_{x_1}w_{x_2}w_{x_3}w_{x_4}\,U_J(x_1,x_2,x_3,x_4).
 \tag{MS5}
\]
All coefficients are fixed and nonnegative; repeated physical labels occur literally. Consequently MS1 increases with every coupling, including along the uniform path \(J_e=\beta\). This is the exact input used by IT when it replaces \(D_\beta\) by the terminal \(D_{\beta_*}\).

At a fixed nonnegative summable source, in particular each complete Gaussian \(w_R\) with real \(R\ge1\), free-box spin moments converge and \(|U_w|\le\|w\|_1\). Finite-source truncation and bounded moment convergence therefore pass the comparison \(D_{\Lambda,\beta}(w)\le D_{\Lambda,\beta_*}(w)\) to the two corresponding infinite free limits. No derivative is passed through that limit; no assertion about infinite-volume differentiability is needed. Only after this fixed-source passage can IT use its all-real-scale family.

This gives **no** monotonicity of the normalized deficit \(D_\beta/V_\beta^2\). It gives no nonzero limiting deficit, random-field extension, scale-uniform relative budget, correlated-obstacle comparison, or conformal field limit.

## 4. Actual reading and preserved historical objects

The AM main was retrieved through the GitHub plugin at the immutable commit above: **23,307 bytes / 341 LF**, Git blob `46c8717eda97e0b68b39a30870c454fee9cbeb36`, SHA256 `67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e`. Root actually read every line in contiguous ranges 1–130, 131–250 and 251–341, and reconstructed the normalization, marked-block argument and induction at their stated finite scope. The returned UTF-8 bytes reproduce the named Git blob.

Root also actually read the entire **158 LF** of the [peer's first complete review][AMR], Git blob `59fd8cd1be681e6952b6a29482f25beafc605b04`. That review concerns its own exact AM object and remains a peer review; it is not another vote for IT, IID or this note. Root did not read AM's author source JSON, second review, old eighth-energy proof, or the full printed Shlosman/CJN proofs in this continuation. The merge README was read only as scope/context, not as proof of those unexamined ancestors.

The published IT main remains **21,602 bytes / 290 LF**, blob `45a20db26c280f154ae5a694d0a7eafa8b69ae7d`; its sole review remains **25,809 bytes / 298 LF**, blob `21cd1312cfa04866cc505339f80a0f1bbfa26e52`. The earlier [temperature terminology correction](temperature-terminology.md) also remains separate: \(\beta\) decreases under the IT perturbation, meaning physical heating. No historical source-reading claim or mathematical freeze is rewritten by this addendum.

[IT]: https://github.com/TheorySwampland/ising-model/blob/2fd24faa576655fa8f5a339dbb06c2e4ee870736/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-temperature-response.md
[AM]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md
[AMR]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/review-all-order-coupling-monotonicity.md
