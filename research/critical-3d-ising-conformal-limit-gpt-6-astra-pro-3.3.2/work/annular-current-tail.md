# A two-point boundary bound for the annular current tail

Research date: 2026-10-06. Ising 3.3.2. This supplement is an actual-model consequence of finite switching and the newly inspected [quadratic annular comparison](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md). It preserves both powers of the short-source normalizer. The first bound is unconditional. A specified regular-variation hypothesis from the twelfth batch then makes the growing-window exterior tail small and yields an inverse-logarithmic exterior comparison. It does not establish that hypothesis or logarithmic-scale integrability.

## 1. Finite first exit with the exact denominator

For a finite nearest-neighbor free box \(\Gamma\subset\mathbb Z^3\) containing \(\Lambda_{N+1}\), let \(a,b\in\Lambda_M\), \(a\ne b\), \(M<N\). Write \(C_a(n)\) for the support component of \(a\) in a single current \(n\sim\mu_{ab,\Gamma}^{\rm cur}\). If \(C_a(n)\) leaves \(\Lambda_N\), some first-exit path from \(a\) hits its inner vertex boundary. Adjoin an independent vacuum current solely to upper-bound each connection probability. Ordinary finite switching gives

\[
\begin{aligned}
\mu_{ab,\Gamma}^{\rm cur}(C_a\not\subset\Lambda_N)
&\le
\sum_{y\in\partial_{\rm in}\Lambda_N}
(\mu_{ab,\Gamma}^{\rm cur}\otimes\mu_{\varnothing,\Gamma}^{\rm cur})
 (a\leftrightarrow y)\\
&=
\frac1{G_\Gamma(a,b)}
\sum_{y\in\partial_{\rm in}\Lambda_N}
G_\Gamma(a,y)G_\Gamma(b,y).
\end{aligned}
\tag{AT1}
\]

This equality is the one-hit identity in [ADC v4, Proposition A.3, (A.10)](https://arxiv.org/html/1912.07973v4#A1.SS2); it follows directly by switching the pair \(a,y\) between the sourced and vacuum currents. The added vacuum is absent from the original event in the first line. There is no equality of single-current and double-current exit probabilities.

**Subsequent source comparison.** After the four-file e9 inspection, the parent supplied the fixed late checkpoint \(\mathtt{c882646881acb955432c44993722077877b489c8}\). The complete peer [source-normalized-return-flux.md](https://github.com/TheorySwampland/ising-model/blob/c882646881acb955432c44993722077877b489c8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-normalized-return-flux.md), blob \(\mathtt{9b34dd1fa00137e1210e3dd0ef1dc438a76767c7}\), and its complete [review](https://github.com/TheorySwampland/ising-model/blob/c882646881acb955432c44993722077877b489c8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-source-normalized-return-flux.md), blob \(\mathtt{ef4fb5daf008301c04c9655e4d35780c35d85119}\), were independently read and checked. Its Section 7, (18), explicitly gives this same one-hit boundary majorant, using the outer shell instead of the inner boundary. Equation (AT1) is retained as a standard switching input, not presented as an independent new discovery. The additional connection recorded here is its susceptibility majorant (AT3) and the conditional combination of the twelfth-batch Gaussian regular-variation theorem with the quadratic comparison in (AT5)–(AT10). The broader finite-domain source-flux theorem and its proof are inspected separately; they are not needed to establish (AT1).

At fixed \(M,N,a,b\), the event on the left is determined by counts on \(E(\Lambda_{N+1})\): a first exit is witnessed before leaving that finite box. It therefore passes through free-box exhaustion as a cylinder event. Every correlation on the right also converges. Consequently (AT1) holds for the specified infinite critical free state. No convergence of a nonlocal two-current connectivity event is required for this passage.

Define exactly as in the peer quadratic theorem

\[
g_*(M)=\min_{\substack{a,b\in\Lambda_M\\a\ne b}}G(a-b)>0,\qquad
\rho_M(N)=\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\mu_{ab}^{\rm cur}(C_a\not\subset\Lambda_N).
\tag{AT2}
\]

Thus \(\rho_M(N)\) is a probability; its definition contains no extra division by \(g_*(M)\).

For \(N\ge 2M+4\), MMS and the shell cardinality bound give

\[
\boxed{
\rho_M(N)
\le\frac{C N^2 q(\lfloor N/2\rfloor)^2}{g_*(M)}
\le \frac{C}{g_*(M)}
       \left(\frac{\chi_{\lfloor N\rfloor}}{N^2}\right)^2 ,
}
\qquad q(r)=G(re_1).
\tag{AT3}
\]

To check the last comparison, take a cube of radius \(r=\lfloor N/7\rfloor\). For sufficiently large \(N\), every point there has \(G(x)\ge q(3r)\ge q(\lfloor N/2\rfloor)\). Hence \(\chi_{\lfloor N\rfloor}\ge cN^3q(\lfloor N/2\rfloor)\). Integer adjustments only alter constants. Both points \(a,b\) stay at distance at least \(N/2\) from the exit boundary, up to the harmless integer buffer.

The quantity used by the exterior comparison is therefore

\[
\boxed{
\frac{\rho_M(N)}{g_*(M)}
\le\frac{C}{g_*(M)^2}
       \left(\frac{\chi_{\lfloor N\rfloor}}{N^2}\right)^2 .
}
\tag{AT4}
\]

It has two powers of \(g_*(M)^{-1}\). One comes from the source-current hit probability, and the other comes from the quadratic comparison's first ordered-insertion remainder. Neither is absorbed into a constant uniform in a growing \(M\).

The infrared estimate alone gives only \(\chi_N/N^2\le C\), so (AT4) asserts no unconditional decay in \(N\). Its unconditional content is a two-point-controlled majorant in place of an unspecified FK crossing rate.

## 2. Conditional growing-scale consequence

Assume the same all-real Gaussian regular variation used in the twelfth batch:

\[
V_{\lambda N}/V_N\longrightarrow\lambda^{3+\alpha}
\quad\text{for every fixed }\lambda>0,\qquad
3/2\le\alpha<2.
\tag{AT5}
\]

Write \(p=3-\alpha\in(1,3/2]\) and \(L(N)=H_N/N^{3-p}\), with the Gaussian displacement mass \(H_N\) from that batch. The complete proof in [gaussian-radial-square-convolution.md](gaussian-radial-square-convolution.md) gives

\[
G(x)\asymp (1+|x|)^{-p}L(1+|x|),\qquad
\chi_N\asymp N^{3-p}L(N),\qquad
g_*(M)\asymp M^{-p}L(M).
\tag{AT6}
\]

For the middle relation one may use the retained \(H_N\asymp\chi_N\). For the last, all displacements between points of \(\Lambda_M\) have size at most \(2M\); the pointwise comparison and fixed-factor slow variation give its lower bound, with the finitely many small displacements absorbed. Alternatively MMS gives \(g_*(M)\ge q(\lceil6M\rceil)\). The opposite bound follows by taking two axial endpoints a distance \(2\lfloor M\rfloor\) apart. These are comparability statements, not pointwise amplitude limits.

Insert (AT6) in (AT4):

\[
\boxed{
\frac{\rho_M(N)}{g_*(M)}
\le C M^{2p}N^{2-2p}\frac{L(N)^2}{L(M)^2}.
}
\tag{AT7}
\]

Fix \(\gamma>2\) and choose

\[
0<\varepsilon<\frac{p-1}{p},\qquad
M_N=\lfloor N^\varepsilon\rfloor,\qquad
m_N=\left\lfloor(M_N/4)^{1/\gamma}\right\rfloor.
\tag{AT8}
\]

For every fixed near-root observation bound \(n\), the hypotheses
\(m_N\ge2dn\), \(M_N\ge2m_N\), and \(N\ge2dM_N\) hold eventually. Also \(M_N/2\ge m_N^\gamma\). Panis v1, Theorem 5.3, therefore supplies at least \(c_{\gamma,\varepsilon}\log N\) regular dyadic radii between \(m_N\) and \(M_N/2\), after retaining the required fixed multiplicative separation. A fixed ratio of the two radii would not supply this count.

Since \(L\) is positive and slowly varying,

\[
M_N^{2p}N^{2-2p}\frac{L(N)^2}{L(M_N)^2}
=N^{-2[p-1-\varepsilon p]+o(1)}.
\tag{AT9}
\]

For example \(L(N)\), \(1/L(N)\), \(L(N^\varepsilon)\) and \(1/L(N^\varepsilon)\) are all subpower in \(N\), which suffices for this statement. Its exponent has a strictly positive margin by (AT8).

Applying the inspected quadratic theorem, including its normalized chain mixture, now proves

\[
\boxed{
\sup_{\substack{x,x'\in\Lambda_n\\p_{\rm far}\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{x p_{\rm far}}^{\rm cur}|_{\mathbb E\setminus E(\Lambda_N)},
\mu_{x' p_{\rm far}}^{\rm cur}|_{\mathbb E\setminus E(\Lambda_N)}
\right)
\le \frac{C_{n,\gamma,\varepsilon}}{\log N}
}
\tag{AT10}
\]

for all sufficiently large \(N\). The geometric root term is \(O(N^{-\varepsilon/\gamma})\), the tail is \(N^{-2[p-1-\varepsilon p]+o(1)}\), and the surviving term is the inverse count of regular scales. The far endpoint is unrestricted beyond the stated box and is common to the two current laws.

## 3. Exact scope

Equation (AT10) is conditional on the actual-model Gaussian regular variation (AT5). It closes, in that conditional regime, the growing-\(M\) outer-tail estimate left qualitative in the peer proof. It leaves the inverse-logarithmic annular term.

The majorant \(1/\log N\) is not in \(L^1(dN/N)\). It also does not vanish after division by a mesh \(1/N\). This is a limitation of the bound, not a proof that the actual signed response is nonintegrable.

The theorem compares exteriors when the near source moves. The functions \(\mathfrak c_n\) and \(\eta_n\) in the colored local-IIC theorem concern simultaneous inner/outer mixing and local stability when the far source changes. They cannot simply be replaced by the right side of (AT10). Establishing quantitative versions of those separate inputs needs an additional argument.

No native scaling exponent, fixed nonzero variance amplitude, full-sequence field law or macroscopic radial cancellation follows here. No checker or simulation was run. All primary and peer versions are pinned in the accompanying source review.
