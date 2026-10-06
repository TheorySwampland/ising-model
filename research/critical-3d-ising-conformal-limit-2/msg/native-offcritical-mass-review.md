# Independent review of offcritical susceptibility and native mass

Date: 2026-10-06. Reviewer: Lacia, independent algebra and limit audit. The complete argument in [native-offcritical-mass.md](native-offcritical-mass.md) passes under its stated critical envelope and source hypotheses. The review includes the finite-response input as formulated in [native-response-scope-review.md](native-response-scope-review.md), the proof of the [finite Laplace comparison](native-component-laplace.md#finite-laplace-comparison), and the finite-source weak-limit input cited in [native-pairing.md](native-pairing.md#passage-to-actual-infinite-currents).

The conclusion is a positive lower quantile of total native component mass. It does not assert spatial localization, a meeting estimate, or Gaussian exclusion. No enumeration, simulation, fit, or proof assistant was used in this audit.

## Finite contraction

The repeated-label specialization of the finite local response inequality is

\[
2F_z^2\le 2\sum_a w_aF_aG_{za}^2
+\beta\sum_{\{x,y\}}J_{xy}(G_{zx}^2+G_{zy}^2)
\operatorname{Cov}(M_w^2,\sigma_x\sigma_y).
\]

The endpoint contribution acquires a factor two when the two source labels are summed. The symmetric unordered-edge contribution retains coefficient one. Thus, on defining

\[
T_x=\sum_yJ_{xy}\operatorname{Cov}(M_w^2,\sigma_x\sigma_y),
\]

division by two gives a bridge contribution \((\beta/2)\sum_xG_{zx}^2T_x\). There is no additional factor from repeated spatial marks.

For a translation-invariant finite torus and uniform source, \(V=|\Lambda|\chi\). Translation invariance makes \(T_x\) independent of \(x\), while counting both endpoints of every unordered edge gives

\[
\sum_xT_x=2V'=2|\Lambda|\chi'.
\]

Therefore \(T_x=2\chi'\), and the finite inequality becomes

\[
2\chi^2\le2\chi B+2\beta B\chi',
\qquad
\beta B\chi'\ge\chi(\chi-B).
\]

The normalization in equation (6) of the main note is correct. The comparison with [Kamijima–Sakai, Proposition 2.3 and equation (2.5)](https://arxiv.org/pdf/2501.06592v2) is also accurately scoped: their Section 2 bubble is the critical limsup defined in (2.2). The main argument derives its same-temperature bubble directly from the finite local inequality; it does not replace that limsup in an external theorem.

## Subcritical infinite passage

The linked sharpness reference supplies subcritical susceptibility finiteness and finite-range exponential decay in [Duminil-Copin–Tassion, Theorem 2.1(2)–(3)](https://arxiv.org/pdf/1502.03050). The theorem locator was corrected during this review.

For \(\beta<\beta'<\beta_c\), Lebowitz and GKS give the summable derivative majorant

\[
\begin{aligned}
0&\le\operatorname{Cov}_{H,\widetilde\beta}
(\sigma_0\sigma_b,\sigma_x\sigma_y)\\
&\le G_{\beta'}(x)G_{\beta'}(b-y)
+G_{\beta'}(y)G_{\beta'}(b-x)
\end{aligned}
\]

throughout a neighborhood of \(\beta\). Its sum over \(b\) and unordered edges with weights \(J_{xy}\) is \(L\chi_{\beta'}^2\). This justifies passing finite-volume differentiation through the sums, as specified in the added paragraph after equation (8). In particular, the derivative identity and the integration below do not rely on an unsupported formal differentiation of an infinite series.

For a fixed finite source, the edge term of the local inequality also has a summable majorant. Indeed, \(F_x\le\|w\|_\infty\chi_\beta\), so Lebowitz bounds the covariance by \(2\|w\|_\infty^2\chi_\beta^2\), while the remaining weighted edge sum is \(L B_\beta\). This passes the local inequality from free boxes to the subcritical infinite state without assuming volume monotonicity of a truncated covariance.

For \(w_R=\mathbf1_{\Lambda_R}\), GKS makes every summand of

\[
C_{xy}=\sum_{a,b}\operatorname{Cov}_\beta
(\sigma_a\sigma_b,\sigma_x\sigma_y)
\]

nonnegative. Consequently the finite-source covariances increase to \(C_{xy}\), and Lebowitz gives \(C_{xy}\le2\chi_\beta^2\). Also \(\mathbf1_{\Lambda_R}(a)F_a^{(R)}\uparrow\chi_\beta\), so the endpoint sum tends to \(\chi_\beta B_\beta\).

Writing \(y=x+v\), translation of the first source to zero yields explicitly

\[
\begin{aligned}
\sum_yJ_{xy}C_{xy}
&=\sum_vJ_{0v}\sum_{r,b}
\operatorname{Cov}_\beta
(\sigma_0\sigma_b,\sigma_r\sigma_{r+v})\\
&=2\sum_b\sum_{\{r,s\}}J_{rs}
\operatorname{Cov}_\beta
(\sigma_0\sigma_b,\sigma_r\sigma_s)
=2\chi_\beta'.
\end{aligned}
\]

The factor two comes from directed versus unordered edges. Nonnegativity justifies rearrangement, and the previous bounds establish finiteness. This proves the claimed infinite-volume inequality. No infinite uniform-source random variable is introduced.

## Bubble and differential integration

The split at radius \(R\) is valid because on the exterior \(G_\beta^2\le G_\beta G_{\beta_c}\). For \(1<p<3/2\), it gives

\[
B_\beta\le C R^{3-2p}+C R^{-p}\chi_\beta
\le C\chi_\beta^{(3-2p)/(3-p)}
\]

at \(R=\chi_\beta^{1/(3-p)}\). The diagonal is included in the interior sum. At \(p=3/2\), the interior sum grows logarithmically, and \(R=\chi_\beta^{2/3}\) yields \(B_\beta\le C(1+\log\chi_\beta)\).

The interchange of the two suprema in equation (14) is valid for the critical free two-point function: finite-volume continuity and GKS identify each supremum, and the finite free exhaustion is cofinal. The assumed infinite critical susceptibility then gives \(\chi_\beta\uparrow\infty\). Hence \(B_\beta/\chi_\beta\to0\), making the right side of equation (6) positive near criticality.

With \(q=(3-2p)/(3-p)\), the differential lower bound is \(\chi'\ge c\chi^{2-q}\). Integration toward the divergence point gives

\[
\chi_\beta^{-(1-q)}\ge c(1-q)(\beta_c-\beta),
\qquad
\frac1{1-q}=\frac{3-p}{p}.
\]

The resulting bound is an upper bound on susceptibility, with the sign stated in the main note. At the endpoint, integrating \((1+\log t)/t^2\) gives \((\log\chi+2)/\chi\). Its decreasing inverse gives exactly \(C\delta^{-1}\log(1/\delta)\), with no additional logarithmic power. These conclusions establish equation (2) under assumption (1).

## Source and attenuation

The source assumptions (3) are sufficient and are not silently deduced from the upper envelope alone. For the stated smooth-source example under a two-sided power, boundedness and compact support give \(\|w_N\|_2^2\le C N^3\). Nonzero nonnegative smooth \(f\) is bounded below on an open ball. Restricting the variance sum to two smaller separated balls inside it gives order \(N^6\) pairs at separation of order \(N\), proving \(V_c(w_N)\ge cN^{6-p}\).

Attenuation is correctly applied to \(t_c=\tanh\beta_c\). In fact,

\[
\beta_c-\operatorname{arctanh}((1-\varepsilon)t_c)
=\int_{(1-\varepsilon)t_c}^{t_c}\frac{dt}{1-t^2},
\]

which lies between \(t_c\varepsilon\) and \(t_c\varepsilon/(1-t_c^2)\). Thus no coupling-versus-high-temperature-parameter factor is omitted.

The covariance row-sum bound gives \(V_{\beta_s}(w_N)\le\chi_{\beta_s}\|w_N\|_2^2\) for the unchanged source. With \(\gamma=(3-p)/p\), the power case therefore yields

\[
\frac{V_{\beta_s}(w_N)}{V_c(w_N)}
\le C N^{p-3}\varepsilon^{-\gamma}
=C A^{-\gamma}
\]

when \(\varepsilon=A N^{-p}\). At \(p=3/2\), choosing \(\varepsilon=A N^{-3/2}\log N\) gives \(C/A\). This constant can be chosen independently of \(A\ge1\): for sufficiently large \(N\), \(\log(1/\delta_N)\le(3/2)\log N+C\). Thus choosing \(A\) first and then taking \(N\) large is legitimate in both cases.

## Quantile and cylinder passage

At fixed \(N\), the source support is finite and its critical variance is positive. Free-box convergence supplies \(V_{H,\beta_c}\ge V_c/2\), while GKS gives \(V_{H,\beta_s}\le V_{\beta_s}\). The infinite variance ratio at most \(1/8\) therefore gives the finite ratio at most \(1/4\). Applying the all-edge Laplace comparison preserves the original critical endpoint weights and native parity component, including the coincident-endpoint convention.

For \(k=\lfloor1/(4\varepsilon)\rfloor\) and sufficiently small \(\varepsilon\),

\[
\mathbb E s^{|E(C)|}\ge s^{k-1}\mathbb P(|E(C)|<k),
\qquad s^{k-1}\ge e^{-1/2}>\frac12.
\]

Thus the probability of \(|E(C)|\ge k\) is at least \(1/2\). Also \(k\ge1/(8\varepsilon)\) eventually, giving the two mass scales and a constant \(c=1/(8A)\) if desired.

The threshold event is genuinely a cylinder event. Starting at the marked root, repeatedly add an occupied edge incident to the already selected connected graph. If the full component has at least \(k\) edges, this procedure can continue until exactly \(k\) edges have been selected. The selected graph is connected, contains the root, and lies in its ambient graph-distance \(k\) ball. Conversely, such a subgraph certifies at least \(k\) component edges. Cycles and an infinite component do not invalidate the equivalence.

At fixed \(N\), the union of these balls over the finite source support is finite. Current cylinder convergence, parity projection, and convergence of the finite endpoint mixture therefore pass the probability bound to the specified infinite critical law. An escape estimate and an absence-of-infinite-component assertion are unnecessary for this event. The order is fixed source and threshold, outer volume tending to infinity, then source scale tending to infinity.

Finally, the cubic degree bound gives \(|E(C)|\le3|V(C)|\), including the extended-value interpretation for an infinite component. The stated vertex-mass conversion follows.

## Assessment

Equations (1)–(24) support the claimed conditional global native mass quantile. The source weights, finite-graph normalization, repeated marks, same-temperature bubble, endpoint logarithm, and limit order are consistent. The only correction identified in this review was the sharpness theorem locator, which is now Theorem 2.1 in the main note. No mathematical correction remains outstanding within the stated scope. The argument supplies no lower bound on mass inside a prescribed macroscopic region and no positive native-intersection probability.
