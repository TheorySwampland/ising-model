# First-zero order: a conditional transfer and the unresolved source dependency

Unit: **Ising 3.3.9**. Batch 05. Author: root. Status: the implication below is proved **conditional on raw first-zero coupling order**. That order is not adopted as an established input in this unit. No new critical zero bound or positive fourth amplitude is proved here.

## Why this source check was reopened

The [batch 04 polynomial transfer](zero-boundary-transfer.md) transfers an existing normalized first-zero certificate from a sufficiently deep free box, with an explicit boundary budget. Its finite certificate and its depth must concern the same box. A possible improvement would be to move the *raw* first zero monotonically when additional ferromagnetic bonds are turned on, and then pay only the variance normalization. This would also permit comparison with a nearby genuine subcritical temperature. The promising new locator was Hou--Jiang--Newman, *Motion of Lee--Yang zeros*, [arXiv:2208.00917v1](https://arxiv.org/pdf/2208.00917v1).

The source inspection did not provide an independent proof of that order. The paper's introduction, Theorem 1, Remark 2 and reference [6] were read. Its general connected-graph result describes simplicity, noncrossing and individual motion of zeros under one varying bond; it does not itself establish the direction of the first zero. The first zero's decreasing direction is explicitly credited to Camia--Jiang--Newman. Its separate theorem that all principal zeros decrease concerns the Curie--Weiss interaction and is not a theorem for the cubic graph. This note does not claim to have audited all of the motion paper's proofs.

## The exact missing input

For a finite zero-field Ising graph with coupling vector \(J\ge0\) and a fixed, nonzero source \(w\ge0\), define

\[
L_{J,w}(z)=\left\langle e^{z\sum_x w_x\sigma_x}\right\rangle_J,
\qquad
\rho_1(J;w)=\inf\{t>0:L_{J,w}(it)=0\}.
\tag{ZO1}
\]

The raw order hypothesis is

\[
J\le J'\quad\Longrightarrow\quad
\rho_1(J';w)\le\rho_1(J;w),
\qquad w\ge0\text{ fixed}.
\tag{RO}
\]

This is precisely the weighted assertion of Theorem 2 in Camia--Jiang--Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), revised 7 March 2023, [DOI](https://doi.org/10.1007/s00220-023-04693-x). Its model, Theorems 1--2, Corollary 1 and complete proof of Theorem 2, equations (13)--(18), were read. In particular, there is no need for a new rational-weight or strong-clone extension: the source already asserts arbitrary nonnegative weights, including zeros. The proof obtains the logarithmic Taylor radius from all even cumulants and invokes its Theorem 1 for their coupling monotonicity.

The dependency is unresolved for the reason already documented in [unit 3.3.6's complete derivative attempt](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fourth-ursell-derivative-attempt.md), read here at commit `205d2deda8d003773817f2ba3f8a9941df5731fd`, blob `24e0489e885a14856d69f0f2dc5839e1ecd1703b`. Repeated marked sites in the fourth derivative are handled there by exact identities and GKS; the four-distinct-site comparison remains open. That peer conclusion is not treated as authority for the source error: the relevant primary combinatorial definitions, Proposition 2, equations (39)--(56), and the disputed contraction step were also read directly in CJN.

The primary public record is Borgnia--Chung--Shapiro, *Comparing the Lee--Yang gap with the mass gap in the sub-critical planar Ising model*, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), Appendix A, read in full. Its example disproves CJN's **auxiliary arbitrary-constraint assertion**, not the unrestricted sign assertion and not (RO). With marked vertices \(u,j_2,j_3,j_4\), distinguished pair \(u,v\), and occupied current edges

\[
\{uj_2,uj_3,vj_4,ua,av,ub,bv\},
\]

impose different-class restrictions \(\{ua,uj_2\}\) and \(\{ub,uj_3\}\). They satisfy CJN (43). At \(k=2\), the sole constrained admissible partition has one nonempty marked block and contributes \(+1\), whereas (43) requires a nonpositive sum. The unconstrained sum is \(1-3=-2\), with the correct sign. Contracting \(ua,av\) transports the first restriction to \(\{uv,uj_2\}\), outside the proposed induction's admissible class. These exact steps were checked from the displayed definitions; no new graph enumeration was run. The prior counterexample is attributed to BCS, not to this unit.

Thus the citation chain is

\[
\text{general first-zero direction in HJN}
\longleftarrow\text{CJN Theorem 2}
\longleftarrow\text{CJN Theorem 1}
\longleftarrow\text{the unresolved combinatorial induction}.
\tag{ZO2}
\]

The new locator is not an independent repair. A sign statement for all even Ursell functions, GKS monotonicity of ordinary moments, finite zero simplicity, and motion without crossing are not substituted for (RO).

## What a valid proof of raw order would buy

The following consequence retains the exact useful target while keeping its missing premise visible. Fix a finite nonnegative source \(w\) and two finite free graphs on nested vertex sets, with the larger graph retaining all smaller couplings and adding only nonnegative couplings. Pad \(w\) by zero on the additional vertices. Write \(v,V\) for the respective variances, with \(q=v/V\in(0,1]\). Define normalized first-zero radii \(y_{1,-}=\sqrt v\,\rho_{1,-}\) and \(y_{1,+}=\sqrt V\,\rho_{1,+}\).

**Conditional proposition.** If (RO) holds for this comparison, then

\[
y_{1,+}\le q^{-1/2}y_{1,-}.
\tag{ZO3}
\]

If the smaller law has \(y_{1,-}\le T\), the larger law's normalized fourth deficit \(K_+=3-\mathbb E(X_+^4)\) satisfies

\[
K_+\ge\frac{12q^2}{T^4}.
\tag{ZO4}
\]

To prove this, first realize the smaller marginal on the enlarged vertex set by giving every bond incident to the extra vertices coupling zero. Its source mgf is unchanged. Turn on the added couplings and apply (RO), giving \(\rho_{1,+}\le\rho_{1,-}\); variance normalization gives (ZO3). For a variance-one positive Ising source, the paired Lee--Yang product gives

\[
K_+=12\sum_{j\ge1}y_{j,+}^{-4}\ge12y_{1,+}^{-4},
\]

with multiplicities. This is the already proved zero-sum identity in [ZB5--ZB7](zero-boundary-transfer.md); (ZO4) follows. No simplicity or negative characteristic-function margin is used.

### Fixed-source free exhaustion

Assume (RO) along every finite comparison in a free exhaustion, with the source held fixed. Its raw source \(M\) is uniformly bounded by \(W=\sum w_x\), independently of the outer volume. Local free-state convergence therefore gives locally uniform convergence of the entire mgfs and convergence of their variances. The latter remain positive. The sequence of raw first zeros is bounded above by the initial first zero and bounded away from zero by the uniform convergence near \(L(0)=1\). Any subsequential limit is a zero of the limiting mgf. Conversely, uniform convergence on zero-free compact disks and Rouché's theorem about a limiting first zero show convergence to the limiting first radius, including if that zero has multiplicity greater than one. The ordinary positive-source Lee--Yang property passes to the limit by Hurwitz. Consequently (ZO3)--(ZO4) pass to the specified infinite free state **under the stated order premise**.

The exhaustion here is at each fixed source scale. No uniform convergence in a moving outer volume is asserted or needed. Taking a subsequent sequence of arbitrary real source scales uses only the uniform finite estimates at those scales.

### Constant physical depth, conditional on raw order

For the actual critical source \(w_N(x)=f(x/N)\), \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), \(f\not\equiv0\), the accepted [boundary estimate BS2](boundary-scale.md) gives

\[
q_{N,R}=v_{N,R}/V_N\ge1-C_fN/R,
\quad R\ge L_fN,
\tag{ZO5}
\]

for all sufficiently large real \(N\) and integer enclosing radii \(R\). If a finite normalized first-zero bound \(y_{1,N,R}\le T\) holds for such a box and (RO) is valid for its free exhaustion, then

\[
y_{1,N,\infty}\le\frac{T}{\sqrt{1-C_fN/R}},
\qquad
K_{N,\infty}\ge\frac{12(1-C_fN/R)^2}{T^4},
\tag{ZO6}
\]

whenever \(C_fN/R<1\). A fixed depth with \(C_fN/R\le1/2\) gives \(y_{1,N,\infty}\le\sqrt2T\) and \(K_{N,\infty}\ge3/T^4\). A depth with \(C_fN/R\le1-1/\sqrt2\) gives \(K_{N,\infty}\ge6/T^4\). These depths would be independent of \(T\). They are **not presently justified replacements** for batch 04's unconditional boundary-transfer implication.

More generally, any genuine subcritical finite box whose variance captures a fraction \(q\) of the critical infinite variance would have the same conditional transfer (ZO3)--(ZO4), by first increasing its physical bonds to criticality and then exhausting. The [thermal-scale branch](thermal-scale.md) estimates such variance capture without using (RO). It does not estimate a subcritical normalized first zero and does not validate (RO).

## Continuation and failure record

The source search was bounded to the new motion-paper locator, its exact CJN dependency, and the existing primary counterexample. No fourth-Ursell finite scan, higher-zero scan, or repeated test of the established auxiliary counterexample was performed. No assertion that all published versions of these results are false is made.

A useful continuation is an independent proof of (RO) for the actual free-box enlargement or genuine bulk-temperature interpolation, even if the full all-graph Ursell theorem remains unavailable. A further smooth-source normalized zero bound would still be needed for positive amplitude. Until then, the accepted unconditional route remains the variance/moment transfer in [zero-boundary-transfer.md](zero-boundary-transfer.md) and the new genuine thermal variance window. The conditional improvement is retained to prevent a future source repair from requiring this normalization and exhaustion argument to be reconstructed.
