# The deterministic FK boundary majorant has no bounded positive quantile

Ising 3.3.2 continuation; candidate by boundary_frontier and root; frozen source snapshot 2b63a3ed6ada2947a7ee7d42574695effad34a52. This is version 3 of a new analytic candidate for independent review. No repository file or remote object has been changed. The exact target remains the original non-Gaussian conformal scaling limit, which this result does not solve.

## Result

The source FBR identifies an actual boundary completion cost L_T(K) under the actual finite-free root-mass FK law. A uniform positive bounded-cost quantile of L_T would suffice for moving-scale root confinement. The present calculation shows that the deterministic full-space Lebowitz majorant displayed in FBR17 cannot pay this quantile: on the original SQ scales, that majorant tends to infinity in probability under the same finite-free root-mass law. Every positive fractional moment of the majorant diverges. The conclusion remains true after restriction to any event of probability bounded below, including a putative separated-cluster sector.

This is an obstruction to a particular upper-bound method. It is not divergence of the actual L_T, failure of root confinement, or a negative result for the full Ising problem. The needed distinction is material: replacing a nonnegative quantity by a much larger deterministic majorant can lose every positive bounded-cost quantile.

## Original law and inherited input

Use the prescribed critical zero-field nearest-neighbor free Ising state on the full cubic lattice, with beta=beta_c>0 and two-point function G. For real R>=1 retain the full Gaussian source and its response,

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
\lambda_R=\sum_x w_R(x)G(x).
\tag{BMQ1}
\]

Let R vary on precisely the existing SQ list used in NKO1–2, after its fixed finite initial segment. The following are established inputs on that list:

\[
\lambda_R\ge a_0R^{3/2},\qquad
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R,
\end{cases}
\tag{BMQ2}
\]

with fixed positive a_0,A. No deficit-collapse assumption is required. P25's IM13 applies to exactly this envelope and gives

\[
G(z)\ge a_1\lambda_RR^{-3}e^{-a_2|z|_1/R}
\quad(z\in\mathbb Z^3)
\tag{BMQ3}
\]

with fixed a_1,a_2>0. This is an original-full-lattice inequality. It is never imposed on a free box or deleted graph. Its proof uses the actual axial positive spectral sequence and MMS: the BMQ2 inner envelope and Gaussian outer tail place a fixed fraction of lambda_R in a macroscopic annulus; this calibrates g(n) from below and g(n/2) from above at n comparable to R; convexity of log g then gives the exponential lower envelope. The full adopted derivation is P25 Section 4, IM13–18.

Set B_s={x:|x|_infinity<=floor(s)}. For T>=R, write

\[
\chi_R=\sum_{x\in B_R}G(x),\qquad
\chi_{R,T}^{\rm f}=\sum_{x\in B_R}G_{B_T}^{\rm f}(0,x),\qquad
\delta_{R,T}=1-\frac{\chi_{R,T}^{\rm f}}{\chi_R}.
\tag{BMQ4}
\]

FBR24, a consequence of its explicitly retained BS proof, gives a fixed C_B such that delta_{R,T}<=C_B R/T for R>=1 and T>=16R. This bound is valid on all real radii before restriction to SQ.

Choose a fixed c>=max(16,2C_B), increasing it if necessary to be positive, and put T=cR. No constant in the following theorem is uniform as c increases. Let phi_T^f be the actual free physical FK law on the complete induced cube B_T, with q=2 and p=1-exp(-2beta_c). Denote its root cluster by K_T, set W_R=|K_T intersect B_R|, and retain exactly FBR25's finite-free bias:

\[
 d\nu_{R,T}^{\rm f}=\frac{W_R}{\chi_{R,T}^{\rm f}}\,d\phi_T^{\rm f}.
\tag{BMQ5}
\]

The root lies in B_R, so W_R>=1 and the denominator is positive. By BMQ3, summing only x in B_R yields chi_R>=b_0 lambda_R with b_0>0 independent of R. FBR24 then gives

\[
\chi_{R,cR}^{\rm f}\ge\tfrac12\chi_R\ge b_1\lambda_R.
\tag{BMQ6}
\]

The equality E_{phi_T^f}W_R=chi_{R,T}^f is the unchanged Edwards–Sokal identity. Neither the source nor the bias is changed to a current law.

## The exact deterministic majorant

For a nonempty finite K subset B_T containing 0, let E_K be every full cubic nearest-neighbor edge with at least one endpoint in K, and let partial_E B_T be every edge from B_T to its complement. These edge sets contain no multiplicities beyond their actual edges. Define, with any fixed orientation of each edge,

\[
\begin{split}
\mathcal J_T(K)=\beta_c^2
\sum_{e\in\partial_E B_T}\sum_{f\in E_K}
\{G(e_--f_-)G(e_+-f_+)
+G(e_--f_+)G(e_+-f_-)\},\\
\mathcal B_T(K)=\beta_c\,|\{e\in\partial_E B_T:e\cap K\ne\varnothing\}|+\mathcal J_T(K).
\end{split}
\tag{BMQ7}
\]

Both expressions are finite and nonnegative. The first is precisely the original-lattice deterministic majorant in FBR17, now simply evaluated on every such finite set. The actual FBR probability-ratio cost L_T is defined on the positive root-set support

\[
\mathscr K_T=\{K\subset B_T:0\in K,\ \phi_T^{\rm f}(K_T=K)>0\}.
\]

For the present finite nearest-neighbor cube with 0<p<1, these are precisely the connected vertex sets containing 0. The deterministic J_T and B_T remain defined on every nonempty finite K subset B_T containing 0, including disconnected sets. When K belongs to this support and is separated from the outer boundary, the direct term is zero and FBR17 already proves L_T(K)<=J_T(K).

There is a valid global extension,

\[
0\le L_T(K)\le\mathcal B_T(K),
\tag{BMQ8}
\]

for every K in the positive root-set support \(\mathscr K_T\). Here L_T is the actual FBR21 infinite-exterior completion cost, not its majorant. Every probabilistic assertion below evaluates it only at K_T, which lies in this support almost surely under both phi_T^f and nu_{R,T}^f; no cost is assigned to a zero-probability disconnected root set.

To prove BMQ8, first work in a genuine finite outer free box H containing B_T and all its neighbors. In FBR14 let boundary edges have coupling t beta_c, with t in [0,1]. For a second parameter u in [0,1], multiply every current coupling of an edge in E_K by u. An edge in both edge sets therefore has coupling ut beta_c; its derivative with respect to u is t beta_c. An edge in E_K off the outer boundary has derivative beta_c. At u=0 all K spins are isolated, so the two-point function on an outer edge equals the genuine deleted-graph function, or zero when an endpoint is in K. Thus the actual edge difference in FBR14 equals the u integral of

\[
\sum_{f\in E_K} J_f(t)\,
\operatorname{Cov}_{H,t,u}(\sigma_{e_-}\sigma_{e_+},
                              \sigma_{f_-}\sigma_{f_+}),
\quad 0\le J_f(t)\le\beta_c.
\tag{BMQ9}
\]

This formula retains the t factor on common edges; it does not treat the two coupling directions as disjoint. GKS makes each covariance nonnegative. The ordinary all-label Lebowitz edge-covariance bound, followed by GKS domination of every weakened graph by the original full critical covariance, bounds BMQ9 by the inner sum in BMQ7 after multiplication by the outer coefficient beta_c. Coincident edge or vertex labels are legitimate in this bound. Integrating over t,u proves BMQ8 in H, with the direct boundary term from FBR14 retained. Finally fix T,K and pass H to infinity exactly as in FBR19–21: the edge lists are finite, every correlation is bounded by one, and dominated convergence applies. No original-lattice lower bound was used in a weakened graph, and no simultaneous R/outer-volume passage is introduced.

## Pointwise lower bound on the majorant

Fix the chosen c. Every endpoint of e in partial_E B_T and every endpoint of f in E_K belongs to B_{T+1}. Therefore each of the four endpoint differences in BMQ7 has one-norm at most 6(T+1)<=6(c+1)R for R>=1. BMQ3 implies that every associated G is at least

\[
g_c\lambda_RR^{-3},\qquad g_c=a_1e^{-6a_2(c+1)}>0.
\tag{BMQ10}
\]

The complete cube has exactly 6(2 floor(T)+1)^2 outer edges. For T>=1, 2 floor(T)+1>=T, so this count is at least 6c^2R^2. The full lattice has six incidences at each vertex of K; each distinct edge of E_K accounts for at most two such incidences. Consequently |E_K|>=3|K|. Retaining both nonnegative products in BMQ7 gives

\[
\boxed{\quad
\mathcal B_T(K)\ge\mathcal J_T(K)
 \ge d_c\frac{\lambda_R^2}{R^4}|K|
 \ge d_c\frac{\lambda_R^2}{R^4}W_R(K),
\qquad d_c=36\beta_c^2c^2g_c^2>0.
\quad}
\tag{BMQ11}
\]

This lower bound is on the explicitly defined deterministic majorant, whose kernel is G from the original full lattice. It does not lower-bound the actual edge-covariance integrand or the true L_T.

## Quantile and moment obstruction in the unchanged free bias

Let a_R=d_c lambda_R^2/R^4. On the event J_T(K_T)<=M, BMQ11 gives W_R<=M/a_R. Therefore, for every real M>=0,

\[
\begin{split}
\nu_{R,cR}^{\rm f}(\mathcal J_T\le M)
&=\frac{E_{\phi_T^{\rm f}}[W_R\mathbf1_{\{\mathcal J_T\le M\}}]}{\chi_{R,cR}^{\rm f}}\\
&\le\min\!\left(1,\frac{M}{a_R\chi_{R,cR}^{\rm f}}\right)
\le\min\!\left(1,C_cM\frac{R^4}{\lambda_R^3}\right).
\end{split}
\tag{BMQ12}
\]

The same bound holds with B_T replacing J_T, since B_T>=J_T. On the original SQ list, BMQ2 gives

\[
\boxed{\quad
\nu_{R,cR}^{\rm f}(\mathcal J_T\le M)
\le\min(1,C'_cMR^{-1/2}),\qquad
\mathcal J_T\longrightarrow+\infty
\text{ in }\nu_{R,cR}^{\rm f}\text{-probability}.
\quad}
\tag{BMQ13}
\]

More generally M_R=o(lambda_R^3/R^4) has vanishing small-cost probability. If S_R is any event with nu_{R,cR}^f(S_R)>=p_0>0, then

\[
\nu_{R,cR}^{\rm f}(\mathcal J_T\le M\mid S_R)
\le (C_c/p_0)M R^4/\lambda_R^3\longrightarrow0
\tag{BMQ14}
\]

for fixed M. This explicitly includes an arbitrary separated-cluster event if its positive mass has independently been established. Thus conditioning on a positive sector cannot repair this particular deterministic majorant. No existence or probability lower bound for such a separated sector is asserted.

For each fixed theta>0, finite-source Jensen gives a complementary fractional-moment statement:

\[
\begin{split}
E_{\nu_{R,cR}^{\rm f}}\mathcal J_T^{\theta}
&\ge a_R^\theta\,
 \frac{E_{\phi_T^{\rm f}}W_R^{1+\theta}}{E_{\phi_T^{\rm f}}W_R}
\ge(a_R\chi_{R,cR}^{\rm f})^\theta\\
&\ge d_{c,\theta}(\lambda_R^3/R^4)^\theta
\ge d'_{c,\theta}R^{\theta/2}\longrightarrow\infty.
\end{split}
\tag{BMQ15}
\]

This uses convexity of W^(1+theta), so it remains valid for 0<theta<1. It does not invoke the wrong direction of Jensen for W^theta. All variables are bounded at a fixed R, and there is no moment limit to justify in the free box.

Finally the upper-bound substitution's own Laplace estimate becomes vacuous at a quantitative rate. For every alpha>0, BMQ11 and the unchanged mass bias give

\[
\begin{split}
E_{\nu_{R,cR}^{\rm f}}e^{-\alpha\mathcal J_T}
&=\frac{E_{\phi_T^{\rm f}}[W_Re^{-\alpha\mathcal J_T}]}{\chi_{R,cR}^{\rm f}}\le
\frac{E_{\phi_T^{\rm f}}[W_Re^{-\alpha a_RW_R}]}{\chi_{R,cR}^{\rm f}}\\
&\le\min\!\left(1,\frac{1}{e\alpha a_R\chi_{R,cR}^{\rm f}}\right)
\le\min\!\left(1,C_c\alpha^{-1}\frac{R^4}{\lambda_R^3}\right).
\end{split}
\tag{BMQ16}
\]

The scalar bound used here is x exp(-alpha a_R x)<=1/(e alpha a_R) for every x>=0; the additional cap by one follows from J_T>=0. On SQ this gives O_c(alpha^(-1)R^(-1/2)) for each fixed alpha>0, and in particular O_c(R^(-1/2)) at alpha=1, without a logarithmic loss. The same is true for B_T. As e^(-L_T)>=e^(-B_T) on the actual root-set support, this is only decay of the lower certificate supplied by the majorant. It supplies no upper bound on E e^(-L_T).

## Scope and useful next change

The gain over FBR's prior diagnostic is explicit: FBR18 observes that a crude C|K| upper envelope has a divergent mean. BMQ11–16 prove that the exact FBR17 original-G Lebowitz sum itself has no bounded positive quantile, including after restriction to every sector whose probability stays positive. The extension BMQ8 handles nonseparated sets in the actual positive root-set support using the correct joint interpolation. These conclusions give a definite stopping rule for the proposed fractional-moment or bounded-quantile estimate through this deterministic sum.

The actual FBR target remains (1-delta_{R,T}) E_{nu_free} exp(-L_T). Its covariance factor is already paid; no estimate for the actual Laplace factor is proved here. Further progress must retain cancellation in the exact edge-covariance response or exploit the conditional exterior-cluster structure before replacing that response by products of the full-space two-point function. The positivity of each response term does not supply a reverse comparison to the Lebowitz bound.

The theorem uses no new numerical calculation, no finite-graph search, no claimed new critical exponent, and no Gaussian-spin replacement. All remote reads were at the single snapshot stated at the start; other units remain read-only.

## Source

All paths are relative to TheorySwampland/ising-model at commit 2b63a3ed6ada2947a7ee7d42574695effad34a52.

| Source | Git blob | Actual reading and adopted scope |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | Full manuscript read. FBR14–24 and FBR25–29 supply the actual cost, interpolation, critical passage, covariance loss and unchanged free bias. No fresh full BS ancestor review is claimed. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md | d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a | Opening and Sections 1–3 fully read through the start of Section 4 (first 11,000 characters). NKO1–2 supply the exact existing SQ list, lower lambda bound and IM-H envelope. Its remaining operator/source proof is not adopted here. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | First 15,500 characters read, covering all Sections 1–5 and initial Section 6. Full IM13–18 derivation read and used; only IM-H-to-IM13 is an additional mathematical input. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p25-source-localization.md | d3f1919d789ad76d3a226295dcee45b41470dcda | First 15,500 characters read, covering the source identity and the complete IM reconstruction. The FL/BI portions are not adopted; this is not a fresh whole-review assertion. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-pair-reweighting-on-h-scales.md | b3467f8c0cd1e6358ab90ff813c07cbc6deb561c | Full manuscript read as navigation to P25 and as a scope check. Its endpoint reweighting theorem is not a premise of BMQ. |

## Authorship and revision record

Boundary_frontier proposed the fractional-moment route, derived the small-cost probability and all-positive-moment bounds, and supplied the joint-interpolation extension. Root proposed the FBR continuation, supplied source navigation and the common-edge interpolation caution, and is a mathematical coauthor through the strengthened all-alpha BMQ16 proof with no logarithmic loss. Root's own reading is author-side checking and is not an independent review vote.

The original candidate is retained verbatim as fk-boundary-majorant-v1.md. Current_frontier completed a nonauthor review of that body and required one domain clarification: its BMQ8 said "for every finite K subset B_T", although the actual FBR probability-ratio cost is undefined on disconnected zero-mass root sets. Version 2, retained as fk-boundary-majorant-v2.md, applies that correction explicitly by defining the positive support and restricting all actual-cost assertions to it; J_T and B_T retain their broader deterministic domains. No probabilistic bound is weakened by the correction, since K_T lies in the positive support almost surely. This is an actual before/after correction, not a no-correction pass.

Version 3 retains the version-2 domain correction and replaces version 1–2's threshold-split BMQ16, which gave O_c(R^(-1/2) log R), by root's all-alpha mass-biased Laplace estimate giving O_c(R^(-1/2)) at alpha=1. At this version's freeze, complete independent binding to the revised body is pending; it must be recorded separately before adoption. The scratch revision ledger records the exact immutable version identities and this correction history.
