# Independent review: uniform escape of a remote sourced bridge

Reviewed 2026-10-06. This addendum checks the completed §§4b–4c in [annealed-domain-mixing.md](annealed-domain-mixing.md), including the extension from comparable geometry to
\[
q(z;s,t):=\frac{G(z-s)G(z-t)}{G(s-t)}
\le C\,\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-1/191}.
\tag{R1}
\]
The bound is sound for the prescribed homogeneous nearest-neighbor critical free Ising state on \(\mathbb Z^3\), for distinct sources \(s,t\) and \(z\notin\{s,t\}\). The constant is independent of all three sites. There is no comparability restriction on the distances or the source separation.

This is an independent analytic check, not an inference from finite numerical examples. The result is an actual critical-lattice estimate; it assumes neither the target exponent nor a scaling limit. It remains too weak by itself for a macroscopic Ward response.

## 1. Source audit and the additive gradient input

The read-only predecessor is [two-point-regularity.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md), Git blob feeed3f71dea7f89689c7b3020a0ed07681ef4dd. I fetched and read its full proof, rather than relying on the appended review statement.

I checked the needed primary hypotheses in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): Proposition 5.1 and Eq. (5.3), Proposition 5.3 and Eqs. (5.16)–(5.17), Eqs. (5.37), (5.39), and the proof around (5.47)–(5.50). These nearest-neighbor statements include dimension three. The spectral formula applies to finite transverse tests and every integer axial separation. Appendix A.3 derives positive transfer spectrum from mid-edge reflection positivity. Passing finite inequalities from \(\beta<\beta_c\) to critical free correlations avoids any new assertion about a limiting spectral measure.

Write \(f(j)=G(je_1)\). The inputs are
\[
f(\|x\|_1)\le G(x)\le f(\|x\|_\infty),\qquad
c j^{-2}\le f(j)\le Cj^{-1}\quad(j\ge1),
\tag{R2}
\]
and log convexity of \(f\). The predecessor proves
\[
|G(x\pm e_i)-G(x)|\le
\frac{16}{n}f(\lfloor n/4\rfloor),\qquad n=\|x\|_\infty\ge2.
\tag{R3}
\]

For clarity, I reconstructed the part of (R3) that is needed to exclude a hidden relative-regularity assumption. After moving a maximal positive coordinate to the first position, let
\[
v_j=G((j,x_\perp)),\qquad w_j=f(j)+v_j.
\]
The finite transverse test \((\delta_0+\delta_{x_\perp})/\sqrt2\) gives a positive Laplace representation of \(w_j\). For \(h=\lfloor j/2\rfloor\),
\[
e^{-jr}(1-e^{-r})\le \frac2j e^{-hr}.
\]
Together with coordinate monotonicity and \(v_h\le f(h)\), this gives
\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}
\le \frac4j f(\lfloor j/2\rfloor).
\tag{R4}
\]
Thus no logarithmic ratio has to be bounded, and no bound on \(f(n/4)/f(n)\) is assumed.

The all-direction step is also valid. If \(x_1=n\) and \(x_i=k\), the diagonal reflections in the planes \(y_1+y_i=n+k\) and \(y_1-y_i=n-k\) give
\[
G(x-e_1)\ge G(x+e_i)\ge G(x+e_1).
\]
Their offsets are nonnegative integers. If an offset is zero, the origin belongs to the plane and reflection symmetry gives equality; otherwise the origin and the reflected point are on the same side. This covers ties between maximal coordinates. Reflection in coordinate \(i\) covers the negative step. Combining the two adjacent differences from (R4) yields (R3), including its conservative constant 16.

The argument does not use the apparently reciprocal relative ratio displayed in the source's Eq. (5.45). It also does not require the general transverse \(\ell^2\)-mass bound displayed in Appendix Eq. (A.21); for the finite tests here the mass identity (5.16) and positive spectral representation suffice.

## 2. Disparate distances: the path and denominator

By translation and exchanging the sources, take
\[
z=0,\qquad m=\|s\|_\infty\le M=\|t\|_\infty.
\]
Suppose first \(M\ge2m\) and \(M\ge32\). Choose a coordinate-monotone lattice path from \(t\) to \(t-s\). It has exactly \(\|s\|_1\le3m\) edges. Every partial displacement \(h\) along it satisfies \(\|h\|_\infty\le m\), so every vertex \(x=t-h\) satisfies
\[
\|x\|_\infty\ge M-m\ge M/2.
\]
A shortest path without this coordinate-monotone choice would need its geometry justified; the specified path has the required bound directly.

For each starting vertex of an edge, (R3) and monotonicity of \(f\) give
\[
|\delta G(x)|\le\frac{32}{M}f(\lfloor M/8\rfloor).
\]
Summing over the path proves the stated constant:
\[
|G(t)-G(t-s)|\le
96\,\frac mM f(\lfloor M/8\rfloor).
\tag{R5}
\]
Here \(\lfloor n/4\rfloor\ge\lfloor M/8\rfloor\), so replacing the former argument by the latter enlarges the upper bound.

Using \(G(s)\le C/m\) first cancels the path length \(m\):
\[
\begin{aligned}
q(0;s,t)
&=\frac{G(s)G(t)}{G(t-s)}\\
&\le G(s)+
 \frac{96m\,G(s)}{M}
 \frac{f(\lfloor M/8\rfloor)}{G(t-s)}\\
&\le \frac Cm+
 \frac CM\frac{f(\lfloor M/8\rfloor)}{f(6M)}.
\end{aligned}
\tag{R6}
\]
The last denominator comparison follows from
\[
\|t-s\|_1\le3(M+m)\le6M,\qquad
G(t-s)\ge f(\|t-s\|_1)\ge f(6M).
\]
Its direction is correct. No relative Harnack bound has been inserted.

## 3. Integer interpolation and the exponent \(1/191\)

Let \(\ell=\lfloor M/16\rfloor\). For integer \(M\ge32\),
\[
M/32\le\ell\le M/16,\qquad
2\ell\le\lfloor M/8\rfloor,\qquad
6M\le192\ell.
\]
Monotonicity consequently gives
\[
\frac{f(\lfloor M/8\rfloor)}{f(6M)}
\le \frac{f(2\ell)}{f(192\ell)}.
\tag{R7}
\]
All interpolation arguments are integers. Put \(\theta=1/191\), so that
\[
2\ell=(1-\theta)\ell+\theta(192\ell).
\]
Hölder for the positive axial spectral representation, followed by the critical bounds in (R2), gives
\[
\begin{aligned}
\frac{f(2\ell)}{f(192\ell)}
&\le f(\ell)^{1-\theta}f(192\ell)^{\theta-1}\\
&=\left[\frac{f(\ell)}{f(192\ell)}\right]^{1-\theta}\\
&\le (C\ell)^{1-\theta}.
\end{aligned}
\tag{R8}
\]
The lower bound is used on the factor with a negative exponent, and the fixed factor \(192^2\) is absorbed in the model-dependent constant. Since \(\ell\le M/16\), (R6)–(R8) prove
\[
q(0;s,t)\le C/m+CM^{-\theta}\le C'm^{-\theta}.
\tag{R9}
\]
The loss to \(1/191\) is a conservative rounding choice, not a claimed critical exponent.

## 4. Comparable distances and bounded scales

If \(M<2m\) and \(m\ge2\), set \(R=2\lfloor m/2\rfloor\). Then \(R\) is even and
\[
m/2\le R\le m,\qquad
\|s-t\|_1\le3(m+M)<9m\le18R.
\]
The comparable-geometry proof can be reconstructed directly:
\[
\frac{G(s)G(t)}{G(s-t)}
\le \frac{f(R)^2}{f(18R)}.
\]
Writing \(R=(1-\eta)R/2+\eta(18R)\), with \(\eta=1/35\), and applying the same upper/lower powers gives
\[
q(0;s,t)\le C R^{-2/35}\le C'm^{-2/35}.
\]
This is stronger than (R1).

For \(m=1\), or for the disparate case \(M<32\), there are only bounded values of \(m\) to absorb. The uniform inequality \(q\le1\) follows directly from GKS,
\(G(s-t)\ge G(s)G(t)\), or from rooted switching. It gives (R1) after enlarging one constant. The proof therefore has no unstated large-distance exception.

## 5. Model scope, limiting order, and actual consequence

All estimates above concern the fixed homogeneous critical free state. They do not claim the same bound on every finite graph, in an arbitrary perforated domain, uniformly up to a free-box boundary, or at an arbitrary subcritical temperature. In particular the critical lower bound without exponential decay is essential.

For each fixed triple the finite-volume rooted identity passes to the prescribed critical free limit. The estimate (R1) is then an infinite-volume two-point statement. When applied to a finite observation set \(W\), summing (R1) on its deterministic inner boundary gives
\[
\mathbb P^{\varnothing,st}(C_s\cap W\ne\varnothing)
\le C|\partial_{\rm in}W|\,
 \operatorname{dist}_\infty(W,\{s,t\})^{-1/191},
\tag{R10}
\]
whenever the sources are outside \(W\). No comparability of the source pair is needed.

Combined with the already proved annealed estimate and Panis's exterior source-change theorem, (R10) permits the following order: fix the moving-source window and an error tolerance; choose the mixing buffer; then let the other three sources leave that fixed buffer; finally send the tolerance to zero. Thus the previous comparable-source restriction in local source continuity can be removed entirely. The same observation applies to the fixed-window erasure coupling.

This does not give a rate for the mixing-buffer size, an estimate \(o(1/L)\) for a one-step source change at remote distance \(L\), or control of a motion of order \(L\). The boundary factor also remains for growing windows. Summing the bound over a macroscopic path or differentiating the qualitative source continuity is still unjustified. The conformal Ward obstruction therefore remains, with a stronger actual-lattice local input.

## 6. Review conclusion

The additive estimate, telescoping geometry, critical interpolation, every inequality direction, integer rounding, and small-scale cases support the uniform bound (R1). No repair to the proposed proof was required. The result's useful content is uniform escape of a remote bridge from a fixed local region, even for highly unequal endpoint distances; it does not settle the original scaling or conformal-limit problem.

## 7. Added check of the global one-edge occupation response

I also reread the completed §4c. Its finite factorial identity is the already audited one-edge specialization of the endpoint-response proof. For adjacent \(u,v\), writing \(\rho=G(v-r)/G(u-r)\), the normalized occupation is \(L_e=n_{1,e}/(J\rho)\), not \(n_{1,e}/J\). Its mean is one.

The infinite-volume justification is sufficient. Given all other edge counts in a finite current, the edge count has weights \(J^k/k!\) restricted to the one parity fixed by the sources. Its exponential moment is therefore one of the two ratios in Eq. (O4). GKS gives
\[
G(u,v)\le\rho\le G(u,v)^{-1},\qquad G(u,v)\ge\tanh J,
\]
so the normalization is uniformly bounded above and below, independent of the partner position and the finite box. This supplies uniform integrability for passing the factorial identity for bounded cylinder functions. Both resulting sides have total mass one. Equality of measures on cylinders extends to the full edge-count sigma algebra and therefore includes the nonlocal connectivity event \(E\).

Under the moved-source law, adding the single edge creates \(E\) on \(E^c\) exactly if \(u\in C_s\); the other endpoint \(v\) is in the \(r\)-source component. Cluster factorization bounds this gain by the common-law rooted ratio at \(u\). Consequently (O2)–(O6) have the correct signs, normalization and source laws.

The new uniform escape bound makes the extra gain vanish for distant reference sources, and the annealed source-continuity estimate makes the channel difference vanish. Thus the covariance with this particular global event tends to zero at zeroth order. Equation (O7) retains the separate qualitative mixing tolerance and its dependent buffer size. It does not establish the signed rate \(o(1/L)\) needed for a derivative or a sum of order \(L\) moves. This additional conclusion is valid with precisely that limitation.
