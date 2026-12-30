# Binder collapse and complete Gaussian prediction, uniformly over every small strength

2026-10-08 UTC, batch 13. Author: root. **New combination candidate; non-author review pending.** This note combines the separately proved same-source lower bound GB, this batch's quantitative matched cubic bound MF, and 3.3.3's fixed-cutoff complete posterior theorem MP. It keeps the original full Gaussian source, the prescribed critical free Ising state, and the already retained SQ sequence. It does not decide whether the Binder defect vanishes or remains positive in that model.

## 1. Uniform statement

Use the definitions in [BF1–BF2](binder-only-complete-response.md) and put

\[
A_G(R,\alpha)=\frac{P_G(R,\alpha)-q_G(R,\alpha)}{\alpha^3V_R},
\qquad
A_E(R,\alpha)=\frac{P_E(R,\alpha)-Q_{1,E}(R,\alpha)}{\alpha^3V_R}.
\tag{US1}
\]

Both records are complete microscopic records. The Gaussian baseline is the best full linear predictor; the erasure baseline permits arbitrary mask-dependent linear coefficients. Let \(\alpha_0>0\) be a fixed common strength threshold for MF and MP, also smaller than one, and let \(q=2/3\).

**Uniform complete-Gaussian bound.** For every fixed integer \(m\ge2\), there are finite constants \(C_m,C\), with \(C\) independent of \(m,\alpha,R\), such that on the retained SQ tail

\[
\boxed{\quad
c\delta_R^2\le A_G(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+Cq^m,
\qquad 0<\alpha\le\alpha_0.
\quad}
\tag{US2}
\]

The same positive \(c\) works throughout the strength interval. A scale threshold may conservatively depend on fixed m; it never depends on the selected strength or the value of the Binder defect. No growing-degree estimate is assumed.

Consequently, for every sequence \(R_k\to\infty\) drawn from this same SQ list,

\[
\boxed{\quad
\delta_{R_k}\longrightarrow0
\quad\Longleftrightarrow\quad
\sup_{0<\alpha\le\alpha_0}A_G(R_k,\alpha)\longrightarrow0.
\quad}
\tag{US3}
\]

Moreover, for **any** prescribed schedule \(0<\alpha_k\le\alpha_0\), with no restriction on its decay or oscillation,

\[
\boxed{\quad
\delta_{R_k}\longrightarrow0
\quad\Longleftrightarrow\quad
A_G(R_k,\alpha_k)\longrightarrow0.
\quad}
\tag{US4}
\]

This extends the fixed-positive-strength quantifier of the peer MP implication. It neither constructs a Binder-vanishing sequence nor rules one out.

## 2. Removing the apparent small-strength singularity

The [quantitative MF theorem](matched-cubic-complete-response.md) gives, uniformly for \(0<\alpha\le\alpha_0\),

\[
A_G(R,\alpha)\le C_0\delta_R^{2/3}+C_1\alpha^2.
\tag{US5}
\]

The independently reconstructed peer [MP2](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md), at fixed m, gives on the very same original experiment

\[
A_G(R,\alpha)\le K_m\delta_R^{1/(m+1)}
+C_2\alpha^{-2}q^{2m}.
\tag{US6}
\]

All terms are nonnegative. For nonnegative \(a,b,x,y\),
\(\min(a+x,b+y)\le a+b+\min(x,y)\le a+b+\sqrt{xy}\).
Apply this with
\(x=C_1\alpha^2\) and \(y=C_2\alpha^{-2}q^{2m}\). The strength cancels **before** any limit:

\[
A_G(R,\alpha)
\le C_0\delta_R^{2/3}+K_m\delta_R^{1/(m+1)}
+\sqrt{C_1C_2}\,q^m.
\tag{US7}
\]

The actual Binder defect lies in \([0,1]\), by the finite meeting identity and the fixed-source moment passage, or directly by fourth-moment inequalities. For \(m\ge2\), \(\delta^{2/3}\le\delta^{1/(m+1)}\). This proves the upper side of US2, uniformly over all positive small strengths. The lower side is exactly the reviewed [GB20](gaussian-binder-gain-sandwich.md), whose direct finite/countable proof gives \(A_G\ge c\delta^2\) with no lower strength cutoff.

If \(\delta_{R_k}\to0\), take the supremum over strengths in US2. For each fixed m the Binder term vanishes. Then send m to infinity to remove \(Cq^m\). This is the valid order: no unbounded \(K_m\) is evaluated at an unproved degree schedule. The lower bound proves the reverse implication of US3 and US4. For the forward implication of US4, any prescribed strength's value is bounded by the same supremum. This includes arbitrarily fast vanishing strengths, and strengths which alternate between tiny and fixed positive values.

## 3. Erasure range and quantitative subranges

The already reviewed complete energy comparison and the correct benchmark inequality \(Q_{1,E}\ge q_G\) give

\[
0\le A_E(R,\alpha)
\le A_G(R,\alpha)+C\frac{\sqrt{1+\log R}}{\alpha R}.
\tag{US8}
\]

Thus, on a Binder-vanishing SQ subsequence, erasure gain vanishes for any schedule with \(0<\alpha_R\le\alpha_0\) and \(\alpha_R R/\sqrt{1+\log R}\to\infty\), including fixed small strengths. More uniformly, if \(a_RR/\sqrt{1+\log R}\to\infty\) and \(0<a_R\le\alpha_0\), then
\(\sup_{a_R\le\alpha\le\alpha_0}A_E(R,\alpha)\to0\).
No erasure analogue of US3–US4 over every arbitrarily small strength is asserted, and no erasure lower bound is inferred from the Gaussian lower theorem.

For the explicit interval
\(\sqrt{L_R}R^{-2/3}\le\alpha\le R^{-1/6}\), MF and the independently proved same-SQ native floor give the sharper finite-scale bound

\[
c\delta_R^2\le A_G(R,\alpha)\le C\delta_R^{2/3},
\qquad 0\le A_E(R,\alpha)\le C\delta_R^{2/3}.
\tag{US9}
\]

US2 is useful outside that explicit interval, while US9 retains a fixed Binder power inside it. Neither estimate supplies an independent positive limiting gain.

## 4. Contributions and remaining research obligation

The Gaussian lower certificate and its exact complete-linear subtraction are GB's contribution, with its overlap to older cubic witnesses recorded there. The matched Fisher/triangle reference and MP's complete weighted cutoff theorem belong to 3.3.3. The variable-amplification cubic theorem MF was written by root, independently rederived by posterior13 and independently reviewed separately. The new step US7 is the elementary interpolation of those two valid upper bounds, followed by the supremum and the correctly ordered limits. Its non-author review must state that scope explicitly; it must not count a participant's source check as a non-author review of that input.

Unlike the earlier MF quantitative proof, this uniform characterization **does** use the peer MP fixed-degree cumulant theorem and its retained FO inputs. The absence of higher-order sign assumptions in MF is not transferred to the whole proof of US2. No withdrawn actual-spectator expression or CJN coupling-derivative theorem is used by MP's stated proof.

The remaining non-Gaussianity input is still a scale-uniform positive original Binder amplitude, equivalently an independently established positive complete Gaussian normalized gain on this same selected sequence with the corresponding quantifier. US3–US4 are characterizations, not arguments that this positive premise holds. Even such a selected-sequence positive amplitude would leave the full real-mesh transfer, fixed pure-power normalization, uniqueness, and complete conformal field conjunction to be established. Existing variance-normalized subsequential field results retain their original scope.
