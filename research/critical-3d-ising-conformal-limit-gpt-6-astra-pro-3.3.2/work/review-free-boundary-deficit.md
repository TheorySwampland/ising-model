# Independent review of the boundary deficit

Date: 2026-10-06. The source branch read the complete root-authored file batch12-root-boundary-deficit.md, Sections 1–6 and equations BD1–BD21. The frozen reviewed object has 11708 bytes and SHA256 17fd33eee60cbce13e39153c1c71487c90a411b95b2e04e9e127198cfab8a866. The reviewed file was not edited.

Verdict: accepted within its stated conditional scope. The common-domain marked-visit switch, boundary first-exit bound, actual susceptibility estimate \(b_R\le Ca_R^2\), square-root-window response bound, and conditional logarithmic integrability all check. Neither exponent existence nor unconditional summability follows from the result.

The complete-Taylor input BD16 is authored by this source branch and is receiving a separate independent review. This review independently checks the root's boundary theorem and its composition with that input; it does not count as a second independent audit of the source branch's own theorem.

## 1. Common-domain switching and all source factors

Under the stated finite law, the first current has boundary {u,v} on G and the second has empty boundary on the induced subgraph B. The event \(I_B(u,x)\) concerns the total restriction to E(B), not unrestricted connection through G.

Condition on the complete first-current exterior and the uncolored total on E(B). Decompose the inside factorial weights into labeled quanta and their two color assignments. On \(I_B(u,x)\), choose a path by a rule depending only on the fixed uncolored inside total. Flipping its colors is an involution between assignments with boundaries

\[
(\{u,v\},\varnothing)
\quad\text{and}\quad
(\{v\}\triangle\{x\},\{u\}\triangle\{x\}),
\]

with the two domains unchanged. Each edge's binomial multiplicities are preserved. In the second sector the small B-current supplies an inside path from u to x, so the event is certain there. Consequently the exact weight identity is

\[
Z_{\{u,v\}}^G Z_0^B\,
E I_B(u,x)
=
Z_{\{v\}\triangle\{x\}}^G
Z_{\{u\}\triangle\{x\}}^B.
\]

All partition factors agree with BD3. In particular,

\[
E I_B(u,x)
=\frac{G_G(v,x)G_B(u,x)}{G_G(u,v)}.
\]

At x=v this gives \(G_B(u,v)/G_G(u,v)\); at x=u the small source set is empty, the large source set is unchanged, and the ratio is one, matching the length-zero connection. No exterior edge is recolored. No division by a probability of a particular exterior record occurs. Positivity of the normalization is ensured by the assumed positive-coupling u-v connection in B.

This direct proof supplies the mixed-domain extension actually needed. The usual switching definitions were also checked at Panis 2406.15243v1, Section 2.1, Lemma 2.3 and its supported-subcurrent event; accepting the new identity does not require a separate infinite-volume mixed-current theorem.

## 2. The first exit is a valid pointwise implication

A finite current with only u and v as odd vertices connects them in its own positive support. Otherwise the component containing u would have an odd number of boundary vertices. Fix any such first-current path. If the two-color support in B has no u-v path, this first-current path cannot stay in B.

On that event, let x be the last vertex before the path's first exit. Then x belongs to the inner boundary \(\partial_GB\), and the part of the path from u to x lies in B and uses positive first-current counts. Therefore \(I_B(u,x)=1\). This proves BD6 pointwise and proves BD7 after taking expectations.

The argument only takes a union over possible first-exit vertices. It does not assume that the source current visits a particular boundary point, and it does not condition on which source path was chosen. The union estimate is allowed to exceed one. The second current is not deleted from an event where doing so would reverse an inequality.

The claimed sign \(G_B(u,v)\le G_G(u,v)\) is already a consequence of the first identity and a probability bounded by one. It also agrees with finite spin GKS. The boundary sum is therefore a genuine upper bound for the specified positive deficit.

## 3. Fixed-window critical passage

Keep the neighboring roots and R fixed before exhausting the outer graph through free boxes. The bound involves only

\[
G_G(u,v),\quad G_G(v,x),\quad G_{B_R(u)}(u,x),
\]

with finitely many boundary x. The first two quantities converge to the prescribed infinite free-state correlations; the last remains a fixed finite-volume free-window correlation. The denominator is bounded below by the surviving single-bond value \(\tanh\beta_c>0\).

This passage proves BD9 without an infinite-current limit, without whole-component convergence, and without a growing-source statement. The later use of the complete Taylor current law has its own fixed-source passage, which does not alter this simpler spin-correlation proof.

The zero-field free-box prescription is retained. Replacing the finite-window correlation by a plus-boundary correlation would change the identity; the author does not do that. No plus-boundary magnetization or one-arm rate enters the proof.

## 4. MMS turns the boundary sum into \(a_R^2\)

Write \(r=\lfloor R\rfloor\) and let the box be centered at u. A boundary point has \(|x-u|_\infty=r\), while its distance from the neighboring v is at least r-1 in the sup norm. The retained MMS comparison states

\[
q(|y|_1)\le G(y)\le q(|y|_\infty)
\]

at integer radii, with q nonincreasing. It follows that

\[
G(v-x)\le q(r-1),\qquad
G_{B_R(u)}(u,x)\le G(x-u)\le q(r).
\]

For the third estimate in BD12, take an inner cube of side proportional to r whose points satisfy \(|y|_1\le r-1\). Each of its at least \(cr^3\) sites has \(G(y)\ge q(r-1)\). Thus

\[
q(r-1)\le C\chi_R/R^3.
\]

The finitely many small rounding cases, including r=2, are absorbed into the constant. There are at most \(CR^2\) boundary sites. Substitution yields

\[
b_R\le
C R^2\left(\frac{\chi_R}{R^3}\right)^2
=C\left(\frac{\chi_R}{R^2}\right)^2.
\]

This checks BD13 and its translation/orientation uniformity. The native infrared bound gives only boundedness of \(a_R=\chi_R/R^2\). The free-state definition separately gives \(b_R\to0\); the quantitative bound alone need not tend to zero without additional information about a_R.

A fixed-factor susceptibility comparison would also justify harmless changes in the box-radius convention. No regular variation or radial-density asymptotic is required at this stage.

## 5. Composition with the full Taylor source response

The author defines \(\bar\delta_u=\operatorname{Cov}(K_u,I_{uv})\). The source theorem uses \(\operatorname{Cov}(K_u-1,I_{uv})\), which is identical. Both refer to the covariance of the entire ordered-list/current law. Their connection normalizer is exactly

\[
\bar q_u=gH_v/H_u=g\,m_v/m_u\ge g^2.
\]

In particular BD15 does not replace the rare marked source normalizer by an unweighted current probability.

The complete Taylor source theorem TA35 supplies

\[
\frac{|\bar\delta_u|}{\bar q_u z^2}
\le C_{A,Z}
\left[
N^{-1}+R^2\chi_N/N^3+R^3/N^3+b_R
\right]
\]

for the same prescribed state, large real N, adjacent roots in a fixed macroscopic window, and \(0<z\le Z\). The root-v augmentation can use a translated cube containing both roots. Reflection and translation identify its fixed-neighbor free deficit with the box convention of BD8. Thus the normalizers and geometry in BD16 match the source input.

Take \(R=\max\{2,\lfloor\sqrt N\rfloor\}\). Then

\[
R^2\chi_N/N^3\le a_N,\qquad
R^3/N^3\le CN^{-3/2}.
\]

The integer part in \(a_R\) agrees with that of \(a_{\sqrt N}\), while their denominator ratio is uniformly bounded at large N. Therefore \(b_R\le Ca_{\sqrt N}^2\). The term \(N^{-3/2}\) is absorbed by \(N^{-1}\), proving BD17 with its actual native susceptibility on the right.

The original source theorem used a radius exponent strictly below 1/2 to obtain unconditional decay from the infrared bound. The current square-root choice is legitimate in its finite-R estimate. Its resulting \(a_N\) term is explicitly retained instead of being incorrectly declared small.

## 6. Slowly varying factors and logarithmic integration

The comparison \(V_N\asymp N^3\chi_N\) gives the upper implication

\[
\chi_N\le CV_N/N^3.
\]

If \(V_N=N^{3+\alpha}L(N)\) with \(\alpha<2\), it follows that

\[
a_N\le CN^{\alpha-2}L(N),\qquad
a_{\sqrt N}^2\le CN^{\alpha-2}L(\sqrt N)^2.
\]

These estimates are sufficient for BD20. They do not assert that \(\chi_N\) itself is regularly varying merely because it is comparable to \(V_N/N^3\).

For completeness, the needed subpower bound can be proved from the ratio at two and ordinary compact boundedness. Fix \(\varepsilon>0\). For every sufficiently large real r, slow variation gives

\[
L(2r)\le2^{\varepsilon/2}L(r).
\]

Repeatedly halve an arbitrary large argument until it belongs to a fixed compact interval [r_0,2r_0]. The exact native V is continuous in real N, so \(L=V_N/N^{3+\alpha}\) is bounded there. Iterating the inequality gives \(L(N)\le C_\varepsilon N^{\varepsilon/2}\). Applying it at \(\sqrt N\) and squaring gives \(L(\sqrt N)^2\le C_\varepsilon N^{\varepsilon/2}\), which is stronger than the required \(N^\varepsilon\) budget.

This clarifies the short dyadic proof in the author text: no new uniform-convergence theorem for slowly varying functions is needed. The final compact factor is at a fixed interval, not a hypothesized uniform asymptotic in a second parameter.

If \(0<\varepsilon<2-\alpha\), both \(N^{-1}\) and \(N^{-(2-\alpha)+\varepsilon}\) are integrable against dN/N. This proves the conditional logarithmic integrability uniformly over the displayed roots and \(0<z\le Z\).

A fixed finite positive Gaussian variance amplitude makes L bounded, giving the exponent

\[
2-\alpha=2\Delta_\sigma-1>0.
\]

That is exactly BD21. A limit for the amplitude is not required for the weaker regular-variation conclusion. Conversely, the argument does not establish either regular variation or that amplitude.

The more general sufficient criterion also checks:

\[
\int^\infty a_{\sqrt N}^2\frac{dN}{N}
=2\int^\infty a_r^2\frac{dr}{r}
\le C\int^\infty a_r\frac{dr}{r},
\]

using the infrared boundedness of \(a_r\ge0\). No reverse implication is asserted.

## 7. Scope and review conclusion

The three levels of the result are properly separated:

* Unconditional finite identity and actual critical estimate: BD3, BD7, BD13, and BD17.
* Conditional summability under the stated variance growth or \(\int a_N\,dN/N<\infty\): BD20–BD21.
* The remaining original obligation: existence of that growth law, a non-Gaussian anchor, and convergence of the signed macroscopic radial flow.

In the requested range \(1/2<\Delta_\sigma<1\), the response exponent \(2\Delta_\sigma-1\) is positive and less than one. An absolute sum over order N local moves is therefore not controlled by this estimate. Logarithmic summability of the local rooted response is a valid consequence, with a weaker scale requirement than the macroscopic conformal or law-uniqueness condition.

The root-authored boundary argument is accepted as written. The dyadic elaboration above makes its regular-variation step explicit without altering any conclusion. No new checker or finite numerical experiment was required for this review.

