# Source-star response and four-source deletion lower bound

Date: 2026-10-08. This note proves a uniform local thermal-response lower bound for a finite free zero-field ferromagnetic Ising model. It also independently reconstructs the exact full-component deletion identity needed for a simpler four-source star lower bound. Neither proof assumes monotonicity of a fourth cumulant under coupling changes. No numerical scan was used. An independent non-author audit passed the random-cluster multiplier, exterior marginal score, positive-association step, and constant in (1); its specific check that the exterior law is the actual full-model marginal is explicit below.

## Finite local response

Let \(G_K(x,y)=\langle\sigma_x\sigma_y\rangle_K\) on a finite graph with nonnegative dimensionless pair couplings. Fix distinct vertices \(x,y\). Suppose \(x\) has degree \(d_x\le d\), and every coupling incident to \(x\) equals \(\beta>0\). Then

\[
\boxed{\quad
\sum_{e\ni x}\partial_{K_e}G_K(x,y)
\ge c_d(\beta)G_K(x,y),
\qquad c_d(\beta)=\frac{2d}{\sinh(2d\beta)}.
\quad}
\tag{1}
\]

If \(d_x=0\), both sides vanish. For \(d_x\ge1\), \(d\) may be replaced by \(d_x\). In a nearest-neighbor free box in \(\mathbb Z^3\), the constant \(c_6(\beta)=12/\sinh(12\beta)\) is uniform in the box, including its boundary vertices. When \(0<\beta\le B<\infty\), it can be replaced by the uniform positive constant \(c_6(B)\).

### Exterior random-cluster calculation

Use the \(q=2\) random-cluster expansion with edge weights \(v_e=e^{2K_e}-1\). Its unnormalized weight is

\[
2^{k(\omega)}\prod_{e\in\omega}v_e,
\]

and \(G_K(x,y)=\phi_K(x\leftrightarrow y)\). Condition on the configuration \(\xi\) of every edge not incident to \(x\). The connected components are those of the exterior graph \(V\setminus\{x\}\). Let \(m_1,\ldots,m_r\) count the incident edges from \(x\) to its distinct neighboring exterior components, so \(\sum_jm_j=d_x\). Let \(m_y\) count the incident edges into the exterior component containing \(y\), with \(m_y=0\) if that component has no neighbor of \(x\).

Opening a nonempty subset of the \(m_j\) edges into the \(j\)-th component reduces the cluster count by one. Consequently the star partition multiplier, relative to the exterior random-cluster weight, is exactly

\[
T_\beta(\xi)
=2\prod_{j=1}^r
\left[1+\frac{(1+v)^{m_j}-1}{2}\right]
=2\prod_{j=1}^r\frac{1+e^{2\beta m_j}}2,
\qquad v=e^{2\beta}-1.
\tag{2}
\]

The edge bundles into different exterior components are conditionally independent. A bundle of size \(m\) is nonempty with probability

\[
\frac{e^{2\beta m}-1}{e^{2\beta m}+1}
=\tanh(\beta m).
\]

Writing \(\mu_\beta\) for the exterior marginal of the full random-cluster law therefore gives

\[
G_K(x,y)=\mathbb E_{\mu_\beta}[a_\beta(\xi)],
\qquad a_\beta(\xi)=\tanh(\beta m_y).
\tag{3}
\]

All exterior couplings remain fixed while \(\beta\) varies. The logarithmic score of the unnormalized exterior marginal is, by (2),

\[
s_\beta(\xi)
=\partial_\beta\log T_\beta(\xi)
=d_x+\sum_{j=1}^r m_j\tanh(\beta m_j).
\tag{4}
\]

Both \(a_\beta\) and \(s_\beta\) are increasing functions of the exterior edge configuration. Indeed adding an exterior edge merges two exterior components or leaves the partition unchanged. The number \(m_y\) cannot decrease. For the score, merging bundles of sizes \(a,b\ge0\) cannot decrease the sum because

\[
(a+b)\tanh[\beta(a+b)]
\ge a\tanh(\beta a)+b\tanh(\beta b).
\tag{5}
\]

The full ferromagnetic \(q=2\) random-cluster law has the FKG property, and its exterior marginal inherits positive association. Differentiating the finite sum (3) thus gives

\[
\begin{aligned}
\sum_{e\ni x}\partial_{K_e}G_K(x,y)
&=\mathbb E_{\mu_\beta}
\big[m_y\operatorname{sech}^2(\beta m_y)\big]
+\operatorname{Cov}_{\mu_\beta}(a_\beta,s_\beta)\\
&\ge\mathbb E_{\mu_\beta}
\big[m_y\operatorname{sech}^2(\beta m_y)\big].
\end{aligned}
\tag{6}
\]

For \(1\le m\le d\),

\[
\frac{m\operatorname{sech}^2(\beta m)}{\tanh(\beta m)}
=\frac{2m}{\sinh(2\beta m)}
\ge\frac{2d}{\sinh(2\beta d)}.
\tag{7}
\]

The function \(t/\sinh t\) decreases on \((0,\infty)\). For \(m=0\), both numerator and conditional connection probability vanish. Equations (3), (6), and (7) prove (1). The exterior reweighting term in (6) is essential: it is nonnegative by the explicit FKG argument, rather than being silently discarded.

The constant with \(d=d_x\) is optimal uniformly over exterior ferromagnetic couplings. If increasingly strong exterior couplings force every neighbor of \(x\) and \(y\) into one exterior component, then \(G_K(x,y)\to\tanh(d_x\beta)\), and the logarithmic star derivative tends to \(2d_x/\sinh(2d_x\beta)\).

## Source-window consequence

Let \(M_i=\sum_z w_i(z)\sigma_z\), with finite nonnegative weights and pairwise disjoint supports, and put \(C_{34}=\langle M_3M_4\rangle\). Let a finite edge window \(\mathcal E\) contain every edge incident to every vertex of \(\operatorname{supp}w_3\). Suppose all these window couplings are \(\beta\), and all degrees are at most \(d\). Then

\[
\boxed{\quad
\sum_{e\in\mathcal E}\operatorname{Cov}(M_3M_4,\sigma_{e_-}\sigma_{e_+})
\ge c_d(\beta)C_{34}.
\quad}
\tag{8}
\]

For each ordered source pair \((x,y)\), with \(x\in\operatorname{supp}w_3\), \(y\in\operatorname{supp}w_4\), GKS makes each individual derivative of \(G_K(x,y)\) nonnegative. Thus its full window derivative is at least its derivative over the star at this particular \(x\), which is at least \(c_d(\beta)G_K(x,y)\) by (1). Multiplying by \(w_3(x)w_4(y)\) and summing proves (8). There is no star multiplicity divisor: the comparison is made separately for each source pair before that summation.

In the notation of [smooth-bulk-response.md](../work/smooth-bulk-response.md), let \(F_i(z)=\langle M_i\sigma_z\rangle\),

\[
H_e=F_1(e_-)F_2(e_-)+F_1(e_+)F_2(e_+),
\qquad
A_{\mathcal E}=\frac\beta2\sum_{e\in\mathcal E}H_e
\operatorname{Cov}(M_3M_4,\sigma_{e_-}\sigma_{e_+}).
\]

Equation (8) implies the explicit lower estimate

\[
\boxed{\quad
A_{\mathcal E}\ge
\frac{\beta c_d(\beta)}2
\left(\min_{e\in\mathcal E}H_e\right)C_{34}.
\quad}
\tag{9}
\]

If instead the minimum is defined over endpoint products, \(m=\min_{z\in\partial\mathcal E}F_1(z)F_2(z)\), then \(H_e\ge2m\) and the corresponding bound is \(A_{\mathcal E}\ge\beta c_d(\beta)mC_{34}\). This fixes the factor-of-two convention for the minimum.

## Exact four-source deletion

For four distinct sites, abbreviate \(G_{ij}=G_K(x_i,x_j)\). Let \(\mathbb P^{12,\varnothing}\) denote independent currents with source sets \(\{x_1,x_2\}\) and \(\varnothing\), with normalization \(Z_{12}Z_\varnothing\). Let \(\mathcal C\) be the complete component containing \(x_1\) in their union. It also contains \(x_2\). Write \(G_{34}^{V\setminus\mathcal C}=0\) when either of its marked sites has been removed. Then

\[
\boxed{\quad
-\frac12U_4(x_1,x_2,x_3,x_4)
=G_{12}\,\mathbb E^{12,\varnothing}
\big[G_{34}-G_{34}^{V\setminus\mathcal C}\big].
\quad}
\tag{10}
\]

Here the source component belongs to a sourced current **plus a vacuum current**, and the whole component is deleted.

To check (10), fix its complete internal two-current record and vertex set \(\mathcal C\). Every crossing current occupation vanishes. If \(x_3,x_4\notin\mathcal C\), its exterior factor in the current numerator is \(Z_\varnothing(V\setminus\mathcal C)^2\). Multiplication by \(G_{34}^{V\setminus\mathcal C}\) changes this factor into \(Z_\varnothing(V\setminus\mathcal C)Z_{34}(V\setminus\mathcal C)\). After multiplication by \(G_{12}=Z_{12}/Z_\varnothing\), the global denominator is \(Z_\varnothing^2\). Summing records therefore gives exactly

\[
G_{12}\,\mathbb E^{12,\varnothing}
G_{34}^{V\setminus\mathcal C}
=G_{12}G_{34}\,
\mathbb P^{12,34}(x_1\not\leftrightarrow x_3).
\tag{11}
\]

Under \(\mathbb P^{12,34}\), each source pair is internally connected; hence the disconnection event puts both \(x_3,x_4\) outside the complete \(x_1\)-component. The standard four-source switching identity is

\[
-\frac12U_4=G_{12}G_{34}\,
\mathbb P^{12,34}(x_1\leftrightarrow x_3),
\tag{12}
\]

which, with (11), proves (10). If a source normalization vanishes, prove the finite-spin inequality first with strictly positive graph couplings and pass by continuity.

Deleting vertices decreases the two-point function by GKS, so the integrand in (10) is nonnegative. On \(\{x_3\in\mathcal C\}\), it equals \(G_{34}\). Singleton switching gives

\[
G_{12}\,\mathbb P^{12,\varnothing}(x_3\in\mathcal C)
=G_{13}G_{23}.
\tag{13}
\]

It follows that

\[
\boxed{\quad
-U_4(x_1,x_2,x_3,x_4)
\ge2G_{13}G_{23}G_{34}.
\quad}
\tag{14}
\]

Multiplying (14) by the four original source weights and summing gives

\[
\boxed{\quad
-\kappa(M_1,M_2,M_3,M_4)
\ge2\sum_z w_3(z)F_1(z)F_2(z)F_4(z).
\quad}
\tag{15}
\]

Each source tuple uses its own third source site exactly once. Equation (15) does not sum a pointwise bound over arbitrary possible star centers and incurs no overcount. It retains four independent, disjointly supported smooth source weights. Any of the four source labels can be chosen as the center, yielding four individually valid lower bounds; their sum without a divisor is not asserted.

## Passage and scope

For a fixed lattice mesh, the finite source weights and edge window fit inside sufficiently large free boxes. The constants in (1), (8), and (9) are independent of the outer box. The derivative on the left of (1) is a finite spin covariance, so all displayed final inequalities pass directly through convergence of finite-spin moments to the prescribed critical free state. Equations (14) and (15) likewise pass through spin moments. No convergence of complete random-current components, and no assertion that such components are finite in the infinite state, is required for this passage.

These statements supply an actual positive finite-mesh response lower bound and a simpler direct four-source witness. They do not by themselves give a scale-uniform positive normalized fourth cumulant or the requested non-Gaussian conformal limit. Any further critical power estimate for the source profiles must be supplied separately with its own hypotheses.
