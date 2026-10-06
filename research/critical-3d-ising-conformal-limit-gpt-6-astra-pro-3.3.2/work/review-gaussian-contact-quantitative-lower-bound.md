# Independent review: quantitative Gaussian DLR contact bound

Date: 2026-10-06. Reviewer: full-sequence branch. The complete file `/workspace/scratch/721cd34a7607/gaussian-contact-quantitative-lower-bound.md` was read. Reviewed SHA256: `7dfc01bc25a28d527105956dc8e7bb2740a35c58bc02f9fb8f879bfd99a9d47e`.

## Verdict

The complete proof passes without correction. The result is an actual all-real-scale bound for the contact response, obtained from a positive spatial mass constraint. The constants, normalization, Euclidean/maximum-norm comparison and large-scale threshold are correct. No new tests were needed or added.

## Main calculation

The predecessor's exact identity is retained with \(h_N(z)=G(z)e^{-|z|^2/(4N^2)}r_N^{o(z)}\), \(\overline H_N=\sum_zh_N(z)=V_N/\mathcal A_N\). Since \(t=\log N\), differentiation gives

\[
\dot h_N(z)=h_N(z)\left[\frac{|z|^2}{2N^2}+o(z)\frac{\dot r_N}{r_N}\right].
\]

Thus

\[
k_N-j_N=\frac{M_{2,N}}{4N^2\overline H_N}
+\frac{\dot r_N}{2r_N}\frac{P_N}{\overline H_N}.
\]

Both terms are nonnegative because the actual theta ratio lies in \((0,1)\) and has positive derivative. The factors of two are correct. Compact positive scale intervals give a uniform positive lower bound on \(r_N\) and Gaussian domination of every differentiated sum, so the derivative exchange is justified.

The maximum-norm shell count is exactly \(24m^2+2\) for integer \(m\ge1\). Since \(h_N\le G\le C/(1+|z|_\infty)\), summing these shells and including the origin gives one constant \(C_0\ge1\) with inner mass at most \(C_0(1+R)^2\) for every real \(R\ge0\). The native infrared statement and norm convention were also checked directly in [Duminil-Copin--Panis, arXiv:2404.05700v2, (1.6) and footnote 1](https://arxiv.org/html/2404.05700v2).

For \(\overline H_N\ge8C_0\), the chosen cutoff \(R_N^2=\overline H_N/(8C_0)\) is at least one. Therefore

\[
\sum_{|z|_\infty\le R_N}h_N(z)
\le4C_0R_N^2=\frac{\overline H_N}{2}.
\]

On the complementary set, the Euclidean squared norm is at least \(R_N^2\). Consequently

\[
M_{2,N}\ge\frac{\overline H_N^2}{16C_0},\qquad
k_N-j_N\ge\frac{\overline H_N}{64C_0N^2}.
\]

The proof does not require \(R_N\le N\), an integer cutoff, or a uniform macroscopic-separation probability. It uses a cutoff selected from the total positive mass itself.

## Critical passage and scope

* The preceding Gaussian-source proof supplies \(\overline H_N\asymp\chi_{\lfloor N\rfloor}\) with constants uniform for all real \(N\ge2\). The cited strict susceptibility result \(\chi_n/n^{4/3}\to\infty\) is correctly attributed to the original equal-standing unit. Its proof and adoption audit remain separate from the new contact deduction. The already independently reviewed general radial-moment argument also reproduces that growth at \(r=2\), with MMS comparing \(A_2\) and \(\chi\).

* Those inputs ensure the threshold \(\overline H_N\ge8C_0\) eventually holds on the full real sequence and give \(N^{2/3}(k_N-j_N)\to\infty\). Integer rounding causes no loss because \(\lfloor N\rfloor/N\to1\). The exact DLR formula \(\mathbb E[T_N\dot Y_N]=j_N-k_N\) has the correct sign and contact normalization. The equivalent statement centered at \(3/2\) follows because \(N^{2/3}(j_N-3/2)\to0\) exponentially fast.

* The comparison with the alternative \(A_4\) route is correct: a fixed inner Gaussian window and MMS shell grouping give \(M_{2,N}\ge cA_4(c'N)\); using only \(\overline H_N\le CN^2\) then loses the power stated in §5. The half-mass proof avoids that loss and does not depend on the new weighted-moment theorem.

* The final distinction is precise. The lower bound does not provide a uniform positive contact gap, while convergence of the contact response to zero along the full sequence would contradict \(\overline H_N\gg N^{4/3}\) after integration of \(\partial_t\log\overline H_N=2(k_N-j_N)\). Small responses along selected scales remain unexcluded. Nothing identifies the volume center \(j_N\to3/2\) with the unknown critical normalization exponent, or controls the drift after subtracting that unknown exponent.

The frozen Gaussian variance main proof was not modified by this review.
