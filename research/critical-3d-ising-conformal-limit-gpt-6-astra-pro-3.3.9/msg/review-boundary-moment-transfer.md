# Independent review of the boundary moment transfer

Ising 3.3.9, batch 2, 2026-10-09 Asia/Shanghai. Reviewer: symmetric-boundary branch; author of the reviewed continuation: root. The complete [boundary-moment-transfer.md](../work/boundary-moment-transfer.md), MT1–MT20 and its prose, was read. The initial read had SHA256 9e7470fc693423f392de48cad64097a0be5d21ebda450669b21a0180055e4a6b. This reviewer authored the preceding [wired response](../work/wired-response.md), so this is a non-author review of the moment-transfer continuation, not a claim of independently reviewing the reviewer's own wired proof.

**Verdict: the mathematical transfer, constants and normalization are valid.** The one suggested clarification concerns the exact cube-inclusion hypothesis before MT19. It is recorded below. There is no missing critical-scale amplitude hidden in the proof: that amplitude is explicitly left open.

## 1. Coefficient positivity is separate from the real-field bound

The essential point in MT9–MT12 is valid and cannot be omitted. An inequality \(L(h)\le L_{\mathrm f}(h)\cosh(hB)\) on real \(h\) would not, by itself, bound the individual coefficients of the two analytic functions. The manuscript instead obtains a different positivity statement:

\[
\Delta\mu_{2j}=E_{\mu_c}M^{2j}-E_A^{\mathrm f}M^{2j}\ge0.
\]

For completeness, expand
\[
M^{2j}=\sum_{x_1,\ldots,x_{2j}}
w_{x_1}\cdots w_{x_{2j}}\,
\sigma_{x_1}\cdots\sigma_{x_{2j}}.
\]
Each weight product is nonnegative. After cancelling repeated spin labels in pairs, every monomial has an even number of distinct spins, including the constant monomial. Adding the actual exterior vertices first as isolated zero-field spins changes none of these expectations. Increasing the exterior and crossing pair couplings from zero to their original values then increases every such monomial expectation by the second GKS inequality. The constant terms remain fixed. This proves the inequality in each finite enclosing free graph, and boundedness of the fixed source passes it to the prescribed free-volume limit.

Both source laws are symmetric and supported in a fixed compact interval. Therefore their entire moment generating functions have the expansion
\[
L(h)-L_{\mathrm f}(h)
=\sum_{j\ge1}\frac{\Delta\mu_{2j}}{(2j)!}h^{2j}.
\]
Every term is nonnegative for real \(h\). Thus
\[
\frac{\Delta\mu_{2k}}{(2k)!}h^{2k}
\le L(h)-L_{\mathrm f}(h),\qquad h>0.
\]
This is the justified coefficient isolation used in MT12. It is not a claim that the coefficient of the upper envelope dominates the corresponding coefficient term by term.

The argument requires \(w\ge0\) and the entire source in \(A\). It cannot be silently applied to a signed source or to a local source truncation with nonzero field in the contracted exterior.

## 2. The optimized moment constant

The free finite positive source satisfies \(\log L_{\mathrm f}(h)\le vh^2/2\). This follows from GHS applied to the nonnegative source ray, zero-field spin flip, and two integrations. There is no assumption that the finite free law is Gaussian.

Using the wired generating-function estimate gives
\[
\Delta\mu_{2k}
\le (2k)!\,h^{-2k} e^{vh^2/2}
       \{\cosh(hB)-1\}.
\]
For real \(x\), the elementary inequalities
\[
\cosh x\le e^{x^2/2},\qquad
e^u-1\le ue^u\quad(u\ge0)
\]
imply
\[
\cosh x-1\le \tfrac12x^2e^{x^2/2}.
\]
Consequently
\[
\Delta\mu_{2k}
\le\frac{(2k)!}{2}B^2\,h^{-2(k-1)}
\exp\!\left(\frac{v+B^2}{2}h^2\right).
\]

Set \(z=h^2>0\) and \(C=v+B^2>0\). Differentiating the logarithm of the last \(z\)-dependent factor gives
\[
-\frac{k-1}{z}+\frac C2.
\]
Its unique minimum for \(k\ge2\) is \(z=2(k-1)/C\), yielding exactly
\[
\Delta\mu_{2k}\le
\frac{(2k)!}{2}B^2
\left[\frac{e(v+B^2)}{2(k-1)}\right]^{k-1}.
\]
For \(k=2\), the coefficient is \(24/(2\cdot2)\,e=6e\), so MT3 and MT4 have the correct constants. The proof does not require \(h\) to lie in an unknown complex zero-free disk: the original real-field estimate holds for every real \(h\). The \(B=0\) case is covered separately by the exact generating-function equality, and \(k=1\) is covered by the prior variance bracket rather than by the optimizer formula.

## 3. Fourth-deficit normalization and the rational relaxation

With the manuscript's definitions,
\[
r=V/v\in[1,1+\varepsilon],\quad
a=\mu_4^{\mathrm f}/v^2\in[1,3],\quad
X=(\mu_4-\mu_4^{\mathrm f})/v^2
\in[0,6e\varepsilon(1+\varepsilon)].
\]
The exact normalized subtraction is
\[
K-K_{\mathrm f}=a(1-r^{-2})-Xr^{-2}.
\]
The first term is nonnegative. The second is nonpositive. Their separate signs are sufficient:
\[
K-K_{\mathrm f}\ge-X\ge-6e\varepsilon(1+\varepsilon),
\]
\[
K-K_{\mathrm f}
\le a(1-r^{-2})
\le3\{1-(1+\varepsilon)^{-2}\}.
\]
This verifies both directions in MT5.

The upper expression is at most \(6\varepsilon\), and hence at most \(6e\varepsilon(1+\varepsilon)\). Both deficits lie in \([0,2]\), because the fourth Lebowitz inequality gives the lower endpoint and Cauchy–Schwarz gives the upper endpoint. Thus the absolute error can be capped at two, as in MT6.

Finally \(e<3\), so replacing \(6e\) by \(18\) weakens the lower certificate in a valid direction. Taking a positive part is justified by \(K\ge0\). No step requires \(K\), \(D=-\kappa_4(M)\), or a centered plus variance to be monotone in coupling.

## 4. The normalized real-field comparison

MT16 correctly accounts for the fact that the two sources use different variances in their normalization. Let \(t\ge0\), put
\[
s=\frac{t}{\sqrt V},\qquad
s_{\mathrm f}=\frac{t}{\sqrt v},\qquad
V=v(1+\delta).
\]
Then
\[
\widehat F(t)-\widehat F_{\mathrm f}(t)
=\{\log L(s)-\log L_{\mathrm f}(s)\}
 -\int_s^{s_{\mathrm f}}m_{\mathrm f}(u)\,du.
\]
The first braces lie in
\[
\left[0,\frac{B^2t^2}{2V}\right]
=\left[0,\frac{\varepsilon t^2}{2(1+\delta)}\right].
\]
The integral is nonnegative. The free sub-Gaussian response bound gives
\[
0\le\int_s^{s_{\mathrm f}}m_{\mathrm f}(u)\,du
\le\frac v2(s_{\mathrm f}^2-s^2)
=\frac{\delta t^2}{2(1+\delta)}.
\]
This proves exactly the two sides of MT16. For negative \(t\), evenness of both log generating functions supplies the same statement. Since \(0\le\delta\le\varepsilon\), the stated absolute bound \(\varepsilon t^2/2\) is also valid.

The sign of the normalized difference is not fixed. The text properly avoids claiming an ordering after individual variance normalization, and does not extend this real-field estimate to a complex zero-free region.

## 5. The critical-coupling interval certificate

At the same finite source-enclosing graph, assume
\[
0\le\beta_-\le\beta_c\le\beta_+.
\]
Let \(v_-\), \(u_+\), \(B_+\) be the raw second moment at \(\beta_-\), raw fourth moment at \(\beta_+\), and positive-boundary source mean at \(\beta_+\), respectively. The file's MT17 uses the symbol \(u_+\); an initial concern caused by a line-break escape in the displayed tool output was withdrawn after checking the original text.

GKS gives
\[
v_-\le v,\qquad
\mu_4^{\mathrm f}\le u_+,\qquad
B\le B_+.
\]
For the last comparison, increasing \(\beta\) increases both the internal pair couplings and the nonnegative boundary fields. Each change has the required direction under GKS. The finite lower variance is strictly positive: \(v_-\ge\sum_xw_x^2>0\).

The ratio direction in the manuscript is therefore correct:
\[
\frac{\mu_4^{\mathrm f}}{v^2}\le\frac{u_+}{v_-^2},
\qquad
K_{\mathrm f}\ge
\left[3-\frac{u_+}{v_-^2}\right]_+=k_-.
\]
Also
\[
\varepsilon=\frac{B^2}{v}
\le\frac{B_+^2}{v_-}=\varepsilon_+.
\]
The function \(x\mapsto18x(1+x)\) is increasing on \([0,\infty)\). Substitution into the already proved lower transfer, followed by positive part, gives MT18. No coupling monotonicity of the normalized Binder quantity is assumed.

Rigorous numerical intervals can be propagated in the same direction: lower-bound \(v_-\), upper-bound \(u_+\) and \(B_+\). The manuscript properly treats the coupling enclosure and these finite computations as required inputs rather than as outputs already obtained for growing critical sources.

## 6. Geometry, real-scale diagonalization and the outstanding input

For MT19 without a radius ambiguity, the exact geometric hypothesis should be
\[
x+\Lambda_{R_N}\subset A_N
\quad\text{for every }x\in\operatorname{supp}w_N,
\qquad
\Lambda_R=\{z:\|z\|_\infty\le R\}.
\]
This gives \(E_{A_N}^+\sigma_x\le b_{R_N}\) by ordinary positive-boundary domain monotonicity, and summing yields MT19. The phrase about the distance of \(A_N\) itself to a source it contains is ambiguous. The reviewer recommends the displayed containment and removal of the one-site disclaimer. This is a local statement clarification, not a change to the preceding transfer.

For fixed \(w\), the critical continuity input indeed permits \(B_A^2/v_A\to0\) under an exhaustion: the numerator tends to zero and the denominator stays at least \(\sum_xw_x^2>0\).

The proposed diagonal construction for all real \(N\) is valid. For a fixed nonzero smooth positive compact probe, its positive plateau gives
\(\sum_xw_N(x)^2\ge c_fN^3\), while compact support and boundedness give \(W_N\le C_fN^3\), uniformly for all large real \(N\). On an interval \(N\in[j,j+1]\), choosing a common integer depth with
\[
b_{\mathrm{depth}}^2
\le \epsilon_j\,\frac{c_fj^3}{C_f^2(j+1)^6}
\]
and then choosing each enclosing domain with that depth ensures \(\varepsilon_N\le\epsilon_j\). Qualitative \(b_R\to0\) permits the choice. No bound on depth divided by \(N\) follows, exactly as the manuscript states.

MT20 is a correct transfer criterion: a separately proved positive \(\liminf K_{\mathrm f,N}\), together with \(\varepsilon_N\to0\), gives a positive original-state \(\liminf K_N\). An arbitrarily deep diagonal approximation alone gives no information about \(K_{\mathrm f,N}\). The manuscript preserves this distinction and does not replace \(B_A^2\) with the actual explained boundary variance.

The source class and the original full problem remain distinct. The result concerns a positive compact probe and its non-Gaussian amplitude. It does not establish fixed pure-power normalization, full-mesh field convergence, all Schwartz mixed moments, OS/clustering, or full conformal covariance.

## 7. Verification scope

This review is an analytic check of every displayed statement MT1–MT20 and the intervening limit and interval arguments. The communicated MT3–MT6 derivation was also checked before the completed root text was read. No additional numerical suite was run: the remaining risks were proof directions, normalization and quantified scope, all of which are resolved explicitly above. Existing wired calibration is an input check for the finite comparator and is not claimed to verify the moment theorem by enumeration.

After this review, the root replaced the MT19 geometric wording by exactly the source-point cube-containment condition recommended in §6. That corrected section was reread at SHA256 a7cb1eee583d8db0a61323b8977208a0516b289f44df34055f35b3f7f0fa9437. The clarification is resolved; the mathematical verdict remains PASS.
