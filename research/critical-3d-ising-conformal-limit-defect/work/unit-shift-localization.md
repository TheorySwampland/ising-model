# Physical localization of a unit-strength segment

Research date: 2026-10-08. This note controls actual length-\(L\) unit-strength segment flips observed on the complete physical slab at distance \(D\). The input is the general [signed energy product bound](signed-energy-product.md), applied throughout an admissible coupling interpolation to a connected logarithmic partition ratio before using the physical boundary projection. This gives inverse-square separation control and avoids a doubled source and its exponential moment cost.

## Statement

Use the straight critical twist and its folded boundary rung row from [slab-shape-response.md](slab-shape-response.md), with \(\beta=\beta_c\). Let

\[
\mathscr S_h=\sigma(\text{all physical spins with }|z|\le h),
\qquad h\ge0.
\tag{1}
\]

Place one block of \(L\ge1\) consecutive source rungs on each side of the slab. Every rung in the right block lies at longitudinal distance at least \(D\ge1\) from \(z=h\), and every rung in the left block lies at distance at least \(D\) from \(z=-h\). Flip every selected rung coupling from \(-\beta\) to \(+\beta\). Let \(P_h\) be the original complete physical-slab law and \(Q_{h,L,D}\) its law after these two finite unit-strength flips.

Set

\[
\eta_{L,D}=\frac{2K_{\rm IR}^2\beta^2L^2}{D^2},
\qquad
\delta_{L,D}=e^{\eta_{L,D}}-1,
\tag{2}
\]

where \(G_c(x)\le K_{\rm IR}/(1\vee\|x\|_\infty)\) is the established bulk critical propagator bound. Then, uniformly in \(h\) and in the block placements subject to the stated separation,

\[
\boxed{\begin{aligned}
\operatorname{TV}(Q_{h,L,D},P_h)&\le\sqrt{2\delta_{L,D}},\\
1-\mathcal A(Q_{h,L,D},P_h)&\le\delta_{L,D},\\
\operatorname{Ent}(Q_{h,L,D}\mid P_h)
+\operatorname{Ent}(P_h\mid Q_{h,L,D})
&\le16\beta L\coth(2\beta L)\,\delta_{L,D}.
\end{aligned}}
\tag{3}
\]

In particular, whenever \(D^2\ge2K_{\rm IR}^2\beta^2L^2\), one can replace \(\delta_{L,D}\) by \((e-1)\eta_{L,D}\). Therefore

\[
\operatorname{TV}=O(L/D),\qquad
1-\mathcal A=O(L^2/D^2),\qquad
\operatorname{Ent}(Q\mid P)+\operatorname{Ent}(P\mid Q)=O(L^3/D^2).
\tag{4}
\]

Complete-slab total variation and affinity converge to their unperturbed values for \(D/L\to\infty\). Both relative entropies vanish for \(D/L^{3/2}\to\infty\). These are sufficient regimes; no optimality claim is made.

On each finite strip, if there is only one exterior block, its normalized conditional boundary weight is itself the complete slab density. Equation (10), followed by the finite-observation and \(L^2\) martingale limit used below, gives the stronger forward-entropy statement

\[
\boxed{\quad
\chi^2(Q^{\rm one}_{h,L,D}\mid P_h)\le\delta_{L,D},
\qquad
\operatorname{Ent}(Q^{\rm one}_{h,L,D}\mid P_h)
\le\log(1+\delta_{L,D})=\eta_{L,D}.
\quad}
\tag{4a}
\]

Thus one-sided forward entropy already vanishes for \(D/L\to\infty\). This does not assert the same regime for reverse entropy or for the two-sided product density. The independently reviewed [physical transfer note](../msg/unit-transfer-localization.md) also proves an exact intertwiner and the width-uniform unnormalized estimate \(\mathbb E g_{D,L}^2\le H_{2L}\le1\), while retaining the partition normalization needed for the physical likelihood.

## Admissible normalized covariance

Consider first the right block \(A\), and reflect it through its neighboring physical boundary plane by \(\vartheta_h:z\mapsto2h-z\). Put

\[
H_A=2\beta\sum_{a\in A}\alpha_a,
\qquad F_A=e^{H_A},
\qquad m_A=\mathbb E_0F_A.
\tag{5}
\]

The reflected source is \(H_{A^*}=H_A\circ\vartheta_h\). Since \(D\ge1\), the physical edge sets \(A\) and \(A^*\) are disjoint, and their endpoint sets have sup-norm distance at least \(2D\). The reflection preserves the original straight background, so the two source expectations equal \(m_A\).

Define the exact logarithmic connected ratio

\[
\Gamma_A=
\log\frac{\mathbb E_0(F_AF_A\circ\vartheta_h)}{m_A^2}.
\tag{6}
\]

In a finite free physical box invariant under \(\vartheta_h\) and containing the sources, let

\[
f(s,t)=\log\mathbb E_0e^{sH_A+tH_{A^*}},
\qquad 0\le s,t\le1.
\tag{7}
\]

The mixed derivative is

\[
\partial_s\partial_t f(s,t)
=\operatorname{Cov}_{\kappa(s,t)}(H_A,H_{A^*}).
\tag{8}
\]

Every selected rung coupling is \(-\beta+2\beta s\) or \(-\beta+2\beta t\). Since the supports are disjoint, every intermediate physical coupling has magnitude at most \(\beta_c\). The coefficient-one comparison in [signed-energy-product.md, (18)](signed-energy-product.md) therefore applies throughout the square. For each pair of source edges, it gives two products of critical spin propagators. Every factor joins endpoints at distance at least \(2D\), so each product is at most \(K_{\rm IR}^2/(2D)^2\). Consequently

\[
\left|\operatorname{Cov}_{\kappa(s,t)}(H_A,H_{A^*})\right|
\le(2\beta)^2 L^2\frac{2K_{\rm IR}^2}{(2D)^2}
=\eta_{L,D}.
\tag{9}
\]

Integrating (8) over the unit square proves \(|\Gamma_A|\le\eta_{L,D}\). The product comparison holds on every finite free graph; its positive reference propagators are bounded by the full homogeneous critical \(G_c\). Thus the estimate is uniform over the intervening signed and softened coupling fields. No comparison to the signed model's own propagators or to a decoupled halfgraph, and no estimate with prescribed spin boundary data, is required.

Allocation association gives \(\Gamma_A\ge0\). Equivalently, in a stationary physical finite strip, reflection and the Markov property identify the unnormalized covariance with the variance of the conditional block weight. Thus

\[
\boxed{\quad
0\le
\frac{\operatorname{Cov}_0(F_A,F_A\circ\vartheta_h)}{m_A^2}
=e^{\Gamma_A}-1
\le\delta_{L,D}.
\quad}
\tag{10}
\]

The same bound holds for the left block, reflected about \(z=-h\). Centering either source changes neither (6) nor (10). No lower estimate on \(m_A\) is used.

The application is uniform on the transverse strips used in the physical projection theorem. First apply (9) in finite free boxes centered longitudinally on the relevant reflection plane, then send their longitudinal endpoints to infinity at fixed transverse width. The source moments converge, their fixed finite-source denominators stay strictly positive, and (10) passes to the stationary strip. Reflection and allocation association hold there. This ordering uses the product comparison only at zero external field; no bound with prescribed physical spin boundary values is needed.

## Complete physical projection

On a finite transverse strip, condition on the entire slab. The two exterior half-lines are independent, and the conditional density of the tilted slab is

\[
R=\frac{UV}{Z},
\qquad
U=\frac{\mathbb E_0[F_+\mid S_h]}{\mathbb E_0F_+},
\qquad
V=\frac{\mathbb E_0[F_-\mid S_{-h}]}{\mathbb E_0F_-},
\qquad Z=\mathbb E_0(UV).
\tag{11}
\]

Both \(U,V\) have mean one. The reflected covariance identity and (10) give

\[
a:=\operatorname{Var}U\le\delta_{L,D},
\qquad b:=\operatorname{Var}V\le\delta_{L,D}.
\tag{12}
\]

Both sources are increasing functions of the allocation variables, so \(Z\ge1\). The elementary inequality

\[
(\sqrt{UV}-1)^2\le(U-1)^2+(V-1)^2
\tag{13}
\]

implies

\[
\mathcal A(Q,P)=\frac{\mathbb E_0\sqrt{UV}}{\sqrt Z}
\ge\frac{Z+1-a-b}{2\sqrt Z}
\ge1-\frac{a+b}{2}.
\tag{14}
\]

The physical projection theorem also gives \(\operatorname{TV}(Q,P)\le\sqrt{a+b}\); alternatively this follows from its general bound \(1-\mathcal A(Q,P)^2\le a+b\). Equations (12)–(14) prove the first two inequalities in (3) at every width.

For the actual complete infinite slab, first fix the source blocks and a finite observed spin set inside the slab. Canonical local convergence passes its tilted and unperturbed marginal laws to their infinite-volume limits, preserving the bounds by data processing. Then exhaust the complete slab. The conditional likelihood martingale converges in \(L^1\), and its square root in \(L^2\), so total variation and affinity pass to the full physical observation. All physical spin orientations are retained. An infinite-boundary Markov identity is not assumed.

## Entropy from the affinity deficit

The total source \(H_++H_-\) has oscillation at most

\[
B=8\beta L.
\tag{15}
\]

Conditional expectation of its positive exponential preserves the ratio of its maximum and minimum. Thus the complete slab density in the actual infinite state obeys \(\operatorname{osc}\log R\le B\). Since \(\mathbb E_{P_h}R=1\), it follows that \(|\log R|\le B\) almost surely.

For \(r>0\), write \(x=\log r\). The continuous scalar identity is

\[
\frac{(r-1)\log r}{(\sqrt r-1)^2}
=x\coth(x/4),
\tag{16}
\]

with value \(4\) at \(r=1\). The right side is even and increasing in \(|x|\), since for \(y>0\), \(\frac{d}{dy}(y\coth y)=(\sinh y\cosh y-y)/\sinh^2y\ge0\). Hence

\[
\begin{aligned}
\operatorname{Ent}(Q\mid P)+\operatorname{Ent}(P\mid Q)
&=\mathbb E_P[(R-1)\log R]\\
&\le B\coth(B/4)\mathbb E_P(\sqrt R-1)^2\\
&=2B\coth(B/4)(1-\mathcal A(Q,P)).
\end{aligned}
\tag{17}
\]

Combining (14), (15), and (17) proves the third inequality of (3). This uses the squared Hellinger distance rather than multiplying total variation by the entire source oscillation.

## Why this normalization works

The ratio in (6) couples two spatially disjoint unit sources. Its two-parameter interpolation remains inside the critical dominated coupling interval. By contrast, \(\mathbb E F_A^2/(\mathbb E F_A)^2\) doubles the source on the same rungs, producing coupling \(3\beta\) there; the critical signed comparison does not apply to that interpolation.

There is also a direct exponential lower bound on that same-source second moment in the actual model. Select one parity of longitudinal positions in the block, giving \(m=\lceil L/2\rceil\) mutually nonadjacent endpoints \(u_k\), and condition on every other physical spin. The selected spins are conditionally independent. For each selected source edge \((u_k,v_k)\), write the conditional field as \(h_k=h_k^{\rm other}-\beta\sigma_{v_k}\), with \(|h_k^{\rm other}|\le5\beta\). The one-spin conditional second-moment ratio is

\[
\frac{\cosh(h_k+4\beta\sigma_{v_k})\cosh h_k}
{\cosh^2(h_k+2\beta\sigma_{v_k})}
=1+\frac{\sinh^2(2\beta)}{\cosh^2(h_k+2\beta\sigma_{v_k})}
\ge1+\sinh^2(2\beta)\operatorname{sech}^2(6\beta).
\tag{18}
\]

Multiplying the conditional factors, then integrating and using Jensen’s inequality, gives

\[
\frac{\mathbb E F_A^2}{(\mathbb E F_A)^2}
\ge
\left[1+\sinh^2(2\beta)\operatorname{sech}^2(6\beta)\right]^{\lceil L/2\rceil}.
\tag{19}
\]

Thus the polynomial-distance theorem genuinely uses spatial reflection and the connected logarithmic ratio. It does not require a polynomial bound on an impossible same-source second-moment normalization.

## Scope and independent check

These are literal unit-strength finite segment flips with length growing while their distance from the observed slab grows polynomially. The result does not treat a unit-strength segment touching the observed slab, nor the two entire translated straight-line states. It strengthens the exponential-distance sufficient condition in the final section of the slab note without changing that note.

The admissible interpolation, finite-free-to-strip passage, both normalized variances, product-affinity factor, scalar entropy coefficient, and same-source second-moment obstruction were independently checked in the original proof. A separate written audit passed the inverse-square upgrade from the two crossing propagator products, including the factor \(8\beta^2K_{\rm IR}^2\) before dividing by reflected separation squared, the resulting \(D\gg L\) and \(D\gg L^{3/2}\) regimes, and the one-sided addition (4a). Reflection-invariant finite free boxes ensure the two source normalizations agree before the stationary-strip limit. No critical boundary-magnetization rate, endpoint pressure differentiation, width-uniform spectral gap, or doubled-source critical comparison is used.

The derivation record is [unit-normalized-covariance.md](../msg/unit-normalized-covariance.md); its separate [written review](../msg/unit-normalized-covariance-review.md) records the checks of (1)–(19) and the inverse-square upgrade. The one-sided addition (4a) is the physical-transfer corollary linked above.
