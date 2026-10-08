# A logarithmic improvement of collision-component escape

Research date: 2026-10-08. The four original profiles remain fixed, nonzero, nonnegative functions in \(C_c^\infty(\mathbb R^3)\), with pairwise disjoint compact supports. The state remains the homogeneous three-dimensional nearest-neighbor critical Ising free state. A credited all-scale two-point refinement improves the explicit component cutoff from the previous polynomial bound to \(R^4/(\log R)^2\), with a vanishing normalized radius. No smaller power of \(R\) or source-scale tightness is proved.

## Result

Use the original weights \(w_{i,R}(x)=b_Rf_i(x/R)\), \(b_R>0\), and the critical collision-component set law \(\nu_{R,\mathrm{crit}}\) constructed in [collision-component-escape.md](collision-component-escape.md). Choose fixed \(C_0\ge1\) containing all physical source supports in \(\{|x|_\infty<C_0\}\), and set
\[
m_R=\min_{|v|_\infty\le2C_0R}G(v),\qquad
A_R=\frac{R^4}{(\log R)^2},\qquad
\lambda_R=\frac{R^2m_R}{\log R}.
\tag{1}
\]
Integer cutoffs are understood, and all statements concern sufficiently large \(R\). Then \(\lambda_R\to\infty\), and the actual component law satisfies, uniformly for \(L\ge2C_0R+1\),
\[
\boxed{
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\left\{1,\frac{24K_{\rm IR}}{\lambda_R^2}\frac{A_R}{L}\right\}.
}
\tag{2}
\]
Here \(\Lambda_L=\{x:|x|_\infty<L\}\), and \(K_{\rm IR}\) is the fixed ordinary infrared constant. Equivalently, the previous \(CR^4/L\) estimate improves to \(o(R^4/[L(\log R)^2])\), with the little-o factor independent of \(L\) throughout this range.

For the component radius \(\mathcal R(K)=\max_{z\in K}|z|_\infty\), every fixed \(0<p<1\) obeys
\[
\boxed{
\mathbb E_{\nu_{R,\mathrm{crit}}}
\left(\frac{\mathcal R(K)}{A_R}\right)^p\longrightarrow0.
}
\tag{3}
\]
In particular, \(\mathcal R(K)/A_R\to0\) in probability. The explicit choice \(L_R=R^4/(\log R)^2\) therefore has vanishing escape probability, without choosing a cutoff through an unknown fourth-cumulant amplitude.

## Credited two-point input

The independently reviewed peer result [axial-logarithmic-growth.md](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) proves
\[
\boxed{
\frac{n^2q(n)}{\log n}\longrightarrow\infty,
\qquad q(n)=G(ne_1),
}
\tag{4}
\]
through every integer scale in this same critical free state. Its [original written review](../../critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-review.md) covers the positive axial transfer spectrum, the possible zero-transfer atom, the logarithmic spectral cutoff, and the all-scale critical quantifiers. This is an adopted result, not a new two-point theorem of the present note.

For clarity, its primary inputs are [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2), with \(L(\beta_c)=\infty\), and [Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), together with the positive axial spectral representation. They apply in dimension three. The spectral representation at criticality is obtained through the free-state limit; no positive spectral measure for a general off-axis matrix element is assumed. The input audit and exact dependency record are in [critical-component-tightness.md](../msg/critical-component-tightness.md).

The MMS comparison gives, for every \(|v|_\infty\le2C_0R\),
\[
G(v)\ge q(|v|_1)\ge q(\lceil6C_0R\rceil).
\]
Applying (4) at this fixed multiple of \(R\) proves \(\lambda_R\to\infty\), uniformly over the entire source-diameter ball, including its small-distance sites.

## Escape, moment, and slab

The previously proved [escape theorem](collision-component-escape.md#critical-escape-estimate) is already the sharper estimate
\[
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\{1,24K_{\rm IR}/(Lm_R^2)\}.
\tag{5}
\]
Substitution of (1) proves (2). Thus the new gain enters solely through the critical two-point input; the original source mixture, conditional normalization, and screen argument stay fixed.

The same theorem gives \(\mathbb E\mathcal R(K)^p\le C_p(C_0R+m_R^{-2})^p\) for \(0<p<1\). Since \(m_R^{-2}=A_R\lambda_R^{-2}\),
\[
\mathbb E\left(\frac{\mathcal R(K)}{A_R}\right)^p
\le C_p\left(\frac{C_0(\log R)^2}{R^3}+\lambda_R^{-2}\right)^p
\longrightarrow0,
\]
proving (3). The corresponding finite-free-box limsup statement follows from the already established moment bound, always taking outer exhaustion at fixed \(R\) first.

Under the source-separation geometry of the [compact slab experiment](collision-component-escape.md#a-compact-slab-experiment), its exact normalized clearing transform consequently obeys
\[
\mathbb E_{\nu_{R,\mathrm{crit}}}
\exp\!\left[-\frac{t}{\ell}|K\cap\Omega_{R,L}|\right]
\le e^{-t}
+\min\left\{1,\frac{24K_{\rm IR}A_R}{\lambda_R^2L}\right\},
\tag{6}
\]
where \(\Omega_{R,L}\) is the source-excluding slab truncated to \(\Lambda_L\). In particular, \(L=A_R\) yields \(e^{-t}+o(1)\). This cutoff still grows faster than the source scale; it is not a fixed compact macroscopic window.

## Scope and verification

The gain is logarithmic and retains the original four positive profiles and the original deficit in every normalization. Source-scale tightness, a smaller fixed radius exponent, and useful normalized occupation control in a general compact source-excluding window remain open. Summing (4) gives \(\chi_R\gg R\log R\), which is weaker than the already proved \(\chi_R\gg R^{4/3}\); no additional occupation exponent follows immediately.

The complete peer proof and original review were read, and the spectral cutoff and critical-state interface were independently reconstructed. The research lead separately passed the full peer argument and reopened its two primary theorem statements. The [fresh written review](../msg/critical-component-tightness-review.md) passed the complete present manuscript, including the imported input, exact tail coefficient, uniformity in \(L\), fractional moments, and slab consequence. No numerical test, new source choice, or commit enters the proof.
