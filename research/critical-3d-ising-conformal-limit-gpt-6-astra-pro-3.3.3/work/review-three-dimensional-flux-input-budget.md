# Root review of the three-dimensional flux input budget

Review completed 2026-10-06. **Verdict: accepted within the stated scope.** The root read the complete frozen [three-dimensional-flux-input-budget.md](three-dimensional-flux-input-budget.md), Sections 1–7 and equations (1)–(23): 20,578 bytes, 404 lines, SHA-256 `8f00c9fefd4a12eb659f5bd42bf782ca7ea85d23b4e868913739be11daa9d651`, Git blob `08d00f899783503b3b47649dd83276124418fe71`. The squared tail bound, finite-size lower direction, cube and general-domain root ranges, native temperature budget, and stated limitations check. No edit to the frozen author was required.

The root suggested the squared susceptibility estimate and retention of the native bubble in the temperature comparison before the author's derivation; this collaboration is disclosed. The source-multiplicity agent separately checked those two calculations, including the primary sharp-length convention, without editing this manuscript. Those targeted checks are distinguished from the whole-file review recorded here.

All calculations below concern the specified zero-field, nearest-neighbor, critical free state on \(\mathbb Z^3\). The already proved [source-normalized flux theorem](source-normalized-return-flux.md), [its complete review](review-source-normalized-return-flux.md), and [the running bilinear bubble bound](running-bilinear-vector-bound.md) are dependencies. No numerical experiment or finite-graph enumeration is used.

## 1. The near-pair tail pays one source factor before the old outer prefactor

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c},\quad
q(n)=G(ne_1),\quad
\chi_N=\sum_{x\in\Lambda_N}G(x),\quad
B_N=\sum_{x\in\Lambda_N}G(x)^2.
\]

For distinct \(a,b\in\Lambda_M\), set \(g_*(M)=\min_{a\ne b}G(a-b)>0\), and let \(\rho_M(N)\) be the maximum single-current probability that the component of \(a\) in \(\mu^{ab}\) leaves \(\Lambda_N\). On a finite graph \(\Gamma\) containing the marks, the pair-switching identity is

\[
Q_\Gamma^{ab,0}(a\leftrightarrow z)=\frac{G^\Gamma(a,z)G^\Gamma(z,b)}{G^\Gamma(a,b)}.
\tag{R1}
\]

On finite graphs it follows by moving the pair \(az\) from the vacuum color, with raw normalizers \(Z_{ab}Z_0\) and \(Z_{az}Z_{bz}\). The resulting first current forces its two sources to connect. For the present bound one may instead apply the finite union inequality first and then pass only the sphere-hit cylinder event to the infinite law. This avoids treating unrestricted infinite-graph point connectivity as a cylinder.

Adding an independent vacuum can only preserve a single-current escaping path. If \(N\ge4M+8\), every \(z\in\partial\Lambda_{N+1}\) lies at distance at least a fixed multiple of \(N\) from both roots. MMS gives both legs of (R1) at most \(q(\lfloor N/2\rfloor)\). Since the sphere has \(O(N^2)\) vertices,

\[
\rho_M(N)\le
\frac{C N^2q(\lfloor N/2\rfloor)^2}{g_*(M)}.
\tag{R2}
\]

MMS also gives \(G(y)\ge q(\lfloor N/2\rfloor)\) whenever \(|y|_1\le\lfloor N/2\rfloor\). A cube of radius \(\lfloor\lfloor N/2\rfloor/3\rfloor\) contains at least \(cN^3\) points after harmless adjustment of the finitely many small \(N\). Thus

\[
q(\lfloor N/2\rfloor)\le C\chi_N/N^3.
\]

Insert this in (R2), and retain the additional \(g_*(M)^{-1}\) from the quadratic annular theorem:

\[
\boxed{
\frac{\rho_M(N)}{g_*(M)}
\le\frac C{g_*(M)^2}\left(\frac{\chi_N}{N^2}\right)^2
\le C(1+M)^4\left(\frac{\chi_N}{N^2}\right)^2.
}
\tag{R3}
\]

The last inequality uses the verified critical lower bound \(G(x)\ge c(1+|x|)^{-2}\). There is no root-count factor: the estimates hold separately for each pair, and the definition takes their maximum. The only union used is over the exit sphere, whose \(N^2\) cost is explicit.

Cauchy--Schwarz gives \(\chi_N^2\le|\Lambda_N|B_N\), so (R3) also yields \(C(1+M)^4B_N/N\). Neither native quantity has been shown here to vanish. Under an additional envelope \(G(x)\le C(1+|x|)^{-1-\eta}\), \(0<\eta<2\), the squared form gives \(C(1+M)^4N^{-2\eta}\); such an envelope is not an unconditional input of this review.

The more general author equation (5) retains the two independent gains correctly. If \(\Lambda_{N/2}\subset S_a\subset\Lambda_{3N/4}\) and \(a,b\in\Lambda_M\), \(N\ge8M+16\), every outside endpoint in its cut is at distance at least \(cN\) from \(b\). The outside two-point leg is at most \(C\chi_N/N^3=Ch_N/N\). The sum of the remaining factors is exactly \(\varphi_a(S_a)\). Thus the older source-normalized flux inequality gives \(Ch_N\Phi_N/g_*(M)^2\), with \(\Phi_N=\max_a\varphi_a(S_a)/N\). There is no hidden count of roots in this maximum.

## 2. What the finite-size criterion says at criticality

Use the actual Ising coefficient

\[
\varphi_a(S)=\tanh\beta_c
\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}G^S(a,x).
\]

If a finite \(S\ni0\) had \(\varphi_0(S)<1\), the pure-spin Simon--Lieb consequence of the flux theorem could be iterated through translates of \(S\). Each step moves the root by at most a fixed distance depending on \(S\), and the sum of its nonnegative weights is \(\varphi_0(S)\). Before a target at distance \(r\) can be reached, at least \(cr\) such steps are needed. The residual two-point function is at most one, giving \(G(x)\le\varphi_0(S)^{c|x|}\) at sufficiently large distance. This contradicts the critical polynomial lower bound. Hence \(\varphi_0(S)\ge1\).

The conclusion is a lower bound. It does not construct a macroscopic enclosing domain with small boundary flux. On an ordinary cube \(S=\Lambda_R\), however, MMS gives for every \(a\in\Lambda_{\theta R}\), with fixed \(\theta<1\),

\[
\frac{\varphi_a(\Lambda_R)}R
\le C_\theta Rq(\lfloor(1-\theta)R\rfloor)
\le C_\theta\frac{\chi_R}{R^2}.
\tag{R4}
\]

The small inner-cube argument used in Section 1 proves the second inequality. This estimate is uniform over all those roots on the same cube; it introduces no additional \(M^2\) root-transfer cost.

The already proved native equivalence \(\chi_R=o(R^2)\Longleftrightarrow B_R=o(R)\Longleftrightarrow Rq(R)\to0\) is recorded in the running bilinear note. It therefore supplies a common sufficient condition for a sublinear cube flux and for the vanishing of the right side of (R3) at fixed \(M\). It is still an additional condition, not a conclusion of the ordinary infrared bound.

## 3. Keeping the bubble in the temperature-continuity estimate

Let \(\beta<\beta_c\), \(\delta=\beta_c-\beta\), and write \(G^R_\beta(a,u)\) for the finite free-box correlation. Differentiation of the finite spin partition gives a sum of bond covariances. GKS and the Lebowitz upper bound yield

\[
0\le\partial_\beta G^R_\beta(a,u)
\le\sum_{\{x,y\}\in E(\Lambda_R)}
\bigl[G^R_\beta(a,x)G^R_\beta(u,y)
+G^R_\beta(a,y)G^R_\beta(u,x)\bigr].
\tag{R5}
\]

Repeated labels obey the same upper bound, by direct reduction with \(\sigma_x^2=1\). Every finite-box factor is bounded by the infinite critical covariance, by ferromagnetic monotonicity. The two terms per unordered edge combine into the six oriented directions. For each direction \(h\), apply Cauchy--Schwarz to \(\sum_{x,x+h\in\Lambda_R}G(a-x)G(u-x-h)\). Both square sums are bounded by \(B_{2R}\), because their relative vertices lie in \(\Lambda_{2R}\). Thus, with an explicit degree factor,

\[
\partial_\beta G^R_\beta(a,u)\le6 B_{2R}.
\tag{R6}
\]

There are \(O(R^2)\) cut edges. The derivative of the \(\tanh\beta\) coefficient is at most one, and the infrared bound controls their correlation sum by \(CR\) when the root is at the center. Integrating (R6) therefore gives

\[
\frac{\varphi_{0,\beta_c}(\Lambda_R)}R
\le\frac{\varphi_{0,\beta}(\Lambda_R)}R
+C\delta+C\delta R B_{2R}
\le\frac{\varphi_{0,\beta}(\Lambda_R)}R+C\delta R B_{2R}.
\tag{R7}
\]

The final absorption uses \(R\ge1\), \(B_{2R}\ge1\). Replacing \(B_{2R}\) by the Coulomb upper bound \(CR\) gives the coarser error \(C\delta R^2\). Keeping (R7) is necessary when assessing a hypothetical improved bubble estimate; failure of the coarser budget does not disprove every temperature-comparison argument. A root in \(\Lambda_{\theta R}\), for fixed \(\theta<1\), has the same bound with a constant depending on \(\theta\).

## 4. Why the ordinary Coulomb temperature budget does not enter the exponential regime

The relevant primary input is [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, (1.9)--(1.11), including the complete iteration proof in footnote 3. Its sharp length \(L(\beta)\) uses **\(\beta\)** times the boundary sum and threshold \(1/2\); it is not being redefined using the \(\tanh\beta\) coefficient above. In dimension three its bound reads

\[
G_\beta(x)\le\frac{C}{|x|\wedge L(\beta)}
e^{-c|x|/L(\beta)},\qquad x\ne0.
\tag{R8}
\]

The finite free correlation is at most (R8). For \(R\ge L(\beta)\), summing a cube boundary gives \(\varphi_{0,\beta}(\Lambda_R)/R\le C(R/L(\beta))e^{-cR/L(\beta)}\). Over all regimes a valid version has \(C\max(1,R/L(\beta))\) in front. Summing (R8) over the full lattice gives \(\chi(\beta)\le CL(\beta)^2\).

For completeness, the standard susceptibility differential upper bound is \(\chi'(\beta)\le6\chi(\beta)^2\). Its two-point covariance proof is the infinite-volume version of (R5): summing over the target and then over undirected bonds gives one susceptibility from each factor and degree six. The subcritical exponential bound justifies these sums; alternatively integrate finite-volume inequalities and pass on compact subcritical temperature intervals. Since \(\chi(\beta)\uparrow\infty\) as \(\beta\uparrow\beta_c\), integration of \((1/\chi)'\ge-6\) gives

\[
\chi(\beta)\ge\frac1{6\delta},\qquad
L(\beta)\ge c\delta^{-1/2}.
\tag{R9}
\]

Consequently a choice that makes the ordinary continuity upper bound \(\delta R^2\to0\) also satisfies

\[
\frac{R}{L(\beta)}\le C R\sqrt\delta\longrightarrow0.
\tag{R10}
\]

It cannot at the same time make \(R/L(\beta)\to\infty\), the regime in which the first term of (R7) is made small by this subcritical exponential estimate. This is a limitation of these particular sufficient estimates. No lower bound on the actual temperature error is inferred, and no three-dimensional value \(\nu=1/2\) has been assumed or proved.

## 5. General-domain root transfer and geometric limitations

For an induced \(S_N\) containing \(\Lambda_{N/2}\), GKS in that very domain gives

\[
G^{S_N}(0,u)\ge G^{S_N}(0,a)G^{S_N}(a,u).
\]

The cut coefficient and cut edges are the same for both roots. Summing proves the author's (21), with the denominator retained. For fixed \(a\), domain monotonicity squeezes \(G^{S_N}(0,a)\) between \(G^{\Lambda_{N/2}}(0,a)\) and \(G(a)\), so the denominator converges to a positive number.

For growing roots, first take a finite outer graph \(\Gamma\). The common-domain switch gives

\[
1-\frac{G^{S_N}(0,a)}{G^\Gamma(0,a)}
=Q_{\Gamma,S_N}^{0a,0}
\bigl(0\not\leftrightarrow a\text{ using }E(S_N)\bigr).
\tag{R11}
\]

When that event occurs, a path between the two sources in the first current must leave \(S_N\). Its source component therefore leaves as well. Apply the old flux bound to this single-current escape probability, and multiply by \(G^\Gamma(0,a)\). The source denominator cancels exactly. Taking the free outer limit, then using \(G(v-a)\le C/N\) on the cut for \(|a|\le N/8\), proves

\[
0\le G(a)-G^{S_N}(0,a)
\le\sum_{u\in S_N,\ v\notin S_N:\,u\sim v}
t_cG^{S_N}(0,u)G(v-a)
\le\frac C N\varphi_0(S_N).
\tag{R12}
\]

This derivation uses finite source connectivity and passes only fixed local events or finite spin sums; it does not need an unproved unrestricted infinite-source connection identity. The case \(a=0\) is immediate. If \(\varphi_0(S_N)\le N\varepsilon_N\), then \((1+M)^2\varepsilon_N\) sufficiently small and the critical lower bound give \(G^{S_N}(0,a)\ge c'(1+M)^{-2}\), uniformly over \(|a|\le M\). The resulting \(M^2\) root-transfer loss is correct.

The translated-domain alternative has a different admissibility requirement. For \(|a|,|b|\le N/8\), the translate \(a+S_N\) lies inside \(\Lambda_N\) and its cut remains at distance at least \(cN\) from \(b\). Translation invariance preserves its root flux exactly. Such translates are therefore usable in the variational tail problem. They need not contain the original \(\Lambda_{N/2}\), which the author explicitly records. The direct common-cube estimate (R4) already avoids this transfer loss without translating its domain.

The root also reopened the primary reflected-current construction: Duminil-Copin--Panis, v2, the definitions (2.8)--(2.9) and complete Lemmas 2.3--2.5; and van Engelenburg--Garban--Panis--Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Section 5.5. For \(x\in\Lambda_M\) the distance to each reflection plane is at least \(n-M\). Its vacuum folded-hit probability is bounded by \(G(x-\mathcal R_nx)\le C/(n-M)\). Union over six planes and \(O((1+M)^3)\) vertices gives the author's containment bound. It is useful for \(M=o(n^{1/3})\) and is not a macroscopic containment estimate.

The displayed positive first-moment budget retains its dimension-dependent sum. In dimension three, \(q(n/4)\le C/n\), \(\chi_n\le Cn^2\), and \(\sum_{k\le n}(k+2)q(k)\le Cn\); its value is therefore bounded by \(Cn\). None of these substitutions yields an \(o(n)\) bound. The good-domain proof in arXiv:2510.23423v2 explicitly fixes \(d\ge4\). The three-dimensional bound above does not adopt that theorem outside its hypotheses.

## 6. Read-only peer scope and remaining original obligations

The root fetched and read all three peer files named in the author at the fixed commit `e9edc94d1622c33f8b807ad1bb9c20044298184e`: [free-boundary-source-response.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/free-boundary-source-response.md), [direct-component-vacuum-response.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/direct-component-vacuum-response.md), and [review-free-boundary-deficit.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-free-boundary-deficit.md). Independently reconstructing the finite two-color switch proves BD3, its failed common-domain connection forces a first boundary visit and proves BD7, and the same two-leg MMS calculation proves BD13. In the other peer file, applying GKS twice and charging each boundary vertex to a deleted neighbor gives GD7--GD9 with the stated factor \(6/(g^2t^2)\). These finite kernels are accepted within their hypotheses.

The complete Taylor averaging, Gaussian regular-variation, and Gaussian-projection dependency manuscripts were not independently read in this review. The conclusions in the peer files that depend on them are not new inputs here. Their independent boundary review also discloses that its author wrote the complete-Taylor input, so it is not being counted as a second independent verification of that input.

The finite-tree diagnostic checks directly. On the tree with edges \(ab,av\), retaining only \(ab\) preserves \(G(a,b)=\tanh J_{ab}\). In the \(ab\)-source current, the leaf edge has even counts with partition \(\cosh J_{av}\), hence positive support with probability \(1-1/\cosh J_{av}>0\). A zero near-pair domain deficit can therefore coexist with a positive source-component escape probability on that finite graph. This validates the event distinction without making a claim about asymptotic critical lattice behavior.

The squared susceptibility tail bound, the finite-size lower bound, and the native temperature-continuity budget are compatible. They identify concrete quantities whose improvement would be useful; they do not supply that improvement. In particular, neither a window correlation deficit nor the finiteness of a source component is automatically a quantitative escape estimate.

The original requirements of a fixed pure-power normalization, a unique non-Gaussian full scaling limit, the full Osterwalder--Schrader properties, and admissible conformal covariance remain unresolved.
