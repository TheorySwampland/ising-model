# Independent review of the finite-graph even-fusion result

Review date: 2026-10-07. Reviewer: the independent scale-transfer research thread. Reviewed artifact: [even-fusion.md](even-fusion.md), including the later nonnegative-field response corollary. This review did not modify that artifact or its author's checker.

## Verdict

The two-edge theorem, its finite sharpness example, the subdivided-rectangle obstruction, the double-current Bernoulli support representation, and the nonnegative-field response bound pass this review. No correction to a mathematical claim is requested. The limitation to microscopic control in the full critical cubic model is accurately retained. The counterexample changes the graph by deleting couplings and does not refute the fixed-model problem.

## 1. Simultaneous insertion and normalization

The insertion measure has a single normalization

\[
Z_*=1+t g+u h+tuf,
\]

where both observables being inserted are even. Both the pair covariance and the products making up the cross Wick denominator consequently carry the same \(Z_*^{-2}\). Re-expanding the covariance gives

\[
C Z_*^2=(1-t^2)(1-u^2)(f-gh),
\]

with no omitted term involving \(g,h\) separately. The cross-correlation transformation in the source note also checks term by term.

A useful independent form of its positive remainder is

\[
\begin{aligned}
Z_*^2W-&\big[(1+t^2)(1+u^2)+4tu\big]W_0\\
={}&2t(1+u^2)(pv+qw)+2u(1+t^2)(pw+qv)\\
&+2tu\big[(p-q)^2+(v-w)^2\big]\ge0.
\end{aligned}
\tag{1.1}
\]

Only nonnegativity of the four cross correlations is used in this remainder. The deleted graph is still zero-field ferromagnetic, so GKS supplies that sign and Lebowitz supplies \(C_0\le W_0\). Therefore

\[
C\le
\frac{(1-t^2)(1-u^2)}{(1+t^2)(1+u^2)+4tu}W
=\operatorname{sech}(2(K+L))W.
\]

This does not divide by \(W_0\), so the \(W_0=0\) case is safe. The actual normalized deficit is restricted to \(W>0\), as required.

## 2. Sharpness and the graph boundary

With two independent cross bonds after deletion, \(p=q=s>0\) and \(v=w=0\), (1.1) vanishes and \(C_0=W_0=s^2\). Thus every inequality is saturated at finite positive couplings; the claim of an optimal universal coefficient is justified.

For the rectangle, each side's internal vertices have degree two in the *retained perimeter graph*. Summing those internal spins gives an effective coupling whose hyperbolic tangent is exactly \(\tau^\ell\). No field or higher-spin interaction is generated because each eliminated component has only two boundary vertices. This is sufficient to identify the four corner law with the sharp four-cycle law. The formulas

\[
D(r,R)=\frac{8\tau^{2r}}{1+6\tau^{2r}+\tau^{4r}},
\qquad
\frac{-u_4}{2G_{ab}G_{cd}}
=\frac{4\tau^{2R}}{(1+\tau^{2R})^2}
\]

have different denominators and are compatible. Their two limiting statements are correct. When \(r=\lfloor\varepsilon R\rfloor\), positive \(r\) is understood for sufficiently large \(R\).

Embedding this graph into \(\mathbb Z^3\) retains only selected nearest-neighbor bonds. It is not an induced full cubic box, even if some nonperimeter vertices or extra ambient adjacencies are drawn nearby. The source note says this explicitly. Neither the counterexample nor its effective coupling calculation applies to a marginal of the full critical lattice without proving further properties of the marginal interaction.

## 3. Current parity and the path bound

Conditional on each current's parity subgraph, edge multiplicities are independent. On a doubly even edge the probability that both counts vanish is \(\operatorname{sech}^2 K_e\). On an edge with at least one odd parity the union edge is forced present. Sampling an independent Bernoulli variable of parameter \(\tanh^2K_e\) on every edge and unioning it with the two parity subgraphs is therefore an exact support construction, not a stochastic comparison between differing source laws.

In the source pairings \(ac|bd\) and \(ad|bc\), either connection \(a\leftrightarrow b\) or \(c\leftrightarrow d\) joins the two source components. The switching formula then gives both lower bounds with prefactors \(2A\) and \(2B\); taking their maximum is valid. If a source partition sum vanishes, the probability notation must be omitted, but the unnormalized identity and continuity remain valid as stated.

This exact independent Bernoulli addition does not contradict the scale-transfer note's obstruction concerning two *separate augmented source clusters*. The latter uses four independent currents and a different intersection event. Interchanging these probability objects would be a substantive error; neither note does so.

## 4. Nonnegative-field response

The source used in the proof was independently inspected: Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, equation (1.4), states

\[
\operatorname{Cov}_{H}(\sigma_a,\sigma_b)\le G_{ab}^{0}
\]

for arbitrary fields on a finite ferromagnetic graph. Its Remark 1.4 also explains that for nonnegative fields the comparison follows by integrating GHS. The use of \(q-uv\le g\) on the deleted-edge graph is therefore justified. The separate facts \(u,v\ge0\) and \(q\ge g\) need nonnegative fields and are supplied by GKS.

The insertion formulas give exactly

\[
\frac{\langle\sigma_a\sigma_b\rangle_H-G_{ab}}{m_am_b}
\le\frac{1-t}{1+t}\frac{1+tq}{1+tg}
\le1-t,
\]

when \(uv>0\); when \(uv=0\), the numerator vanishes and no division is made. The two-spin fully pinned limit attains the coefficient. Allowing positive infinite fields follows by finite-volume continuity.

The proof supplies no bound on the absolute pair response under arbitrary mixed-sign boundary conditions. The source note's final qualification is therefore necessary and correct. In particular, the strict fixed microscopic factor cannot be substituted for a decay rate in an even conditional-projection norm.

## 5. Native critical model and check record

The edge inequalities depend on finitely many spin correlations. Free finite-volume correlations converge under the prescribed infinite-volume construction, so passing to that limit preserves the unnormalized inequalities. For two distinct nearest-neighbor bonds in the actual critical cubic model, this proves the claimed coefficient \(\operatorname{sech}(4\beta_c)\), without requiring a critical exponent. The statement remains microscopic; none of the reviewed steps expands the pair separation to a positive fraction of the observation scale.

For an independent numerical-algebra check, the scale-transfer thread's rational spin enumerator was used with a different graph seed and graph family from the author's checker. The retained function `independent_fusion_review()` in [scale_transfer.py](../check/scale_transfer.py) checks the sharp inequality on 48 graphs with 4--6 vertices, including zero inserted couplings, and independently constructs three subdivided rectangle graphs at \(\tau=1/3\). It checks both the normalized rectangle deficit and the unnormalized four-point formula. The [saved result](../check/scale-transfer-result.json) reports all checks passed. These computations supplement the explicit algebraic review and do not test a critical infinite-volume estimate.

The general-graph switching convention was also checked against the primary author PDF of Aizenman--Duminil-Copin--Tassion--Warzel, [equation (1.5)](https://www.ihes.fr/~duminil/publi/2018universality_pfaffian.pdf). Its planar consequences are not used in this review.
