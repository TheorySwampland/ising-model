# Markov route to non-Gaussianity

Nearest-neighbor Gibbs locality does not automatically pass through convergence of random distributions. This note gives a concrete estimate that would justify the passage, proves that a Gaussian Riesz field with the target exponent cannot satisfy the resulting boundary-trace screening property, and exhibits a ferromagnetic counterexample to exchanging the required approximation limits using moment and positivity bounds alone. The exact critical \(\mathbb Z^3\) problem is unchanged. Source and derivation review date: 2026-09-29.

## Finite-volume locality

Use a finite free box \(\Lambda_M\), symmetric about the coordinate plane \(B_M=\{x_1=0\}\cap\Lambda_M\), and write \(\mathcal B_M=\sigma(\sigma_x:x\in B_M)\). The nearest-neighbor Hamiltonian splits into a positive-half term, a negative-half term, and a term internal to \(B_M\). Conditional on \(\mathcal B_M\), the positive and negative halves therefore have independent Gibbs laws. This is a direct factorization of the finite sum defining the measure.

Let \(X_a=\Phi_a(f_+)\), where \(f_+\) is real, smooth, compactly supported in the positive open half-space, and let \(X_a^-=\Phi_a(\theta f_+)\) be its reflection. In this paragraph both observables are evaluated in the finite box. Reflection fixes the boundary configuration pointwise, so the two conditional means agree:
\[
m_a:=\mathbb E[X_a\mid\mathcal B_M]
=\mathbb E[X_a^-\mid\mathcal B_M].
\]
Conditional independence consequently gives
\[
\mathbb E[X_aX_a^-]=\mathbb E[m_a^2].
\tag{1}
\]
This identity concerns the full microscopic separating plane, not its average or a limiting trace.

The infinite-volume order must be specified. For each \(a\), choose a finite symmetric box \(\Lambda_{M(a)}\) large enough that the finitely many bulk and boundary polynomial moments used at that stage approximate their infinite-volume free-state values within a tolerance tending to zero. The number of chosen tests and their maximal degree may increase by a diagonal procedure. Finite-support moment convergence as \(M\to\infty\) permits this choice. All subsequent uses of (1) concern these finite boxes. No assertion that an arbitrary infinite-volume Gibbs measure has the corresponding infinite-half-space conditional independence is needed.

## Quantitative boundary approximation

For compactly supported smooth tests \(h\) on the separating plane, define the rescaled boundary statistic
\[
T_a(h)=c\,a^{2-\Delta}\sum_{z\in\mathbb Z^2}\sigma_{(0,z)}h(az),
\tag{2}
\]
with the finite-box restriction understood when applying (1). Choose a linearly independent countable family \((h_j)\) of compactly supported smooth functions whose linear span is dense in \(\mathcal S(\mathbb R^2)\), and put \(Y_{a,j}=T_a(h_j)\). This also gives density in the Gaussian trace covariance norm used below. Let \(\mathcal P_{a,m}\) be the finite-dimensional space of polynomials of total degree at most \(m\) in \(Y_{a,1},\ldots,Y_{a,m}\). Denote the \(L^2\) orthogonal projection onto this space by \(\Pi_{a,m}\).

Since \(\mathcal P_{a,m}\subset L^2(\mathcal B_{M(a)})\), the projections of \(m_a\) and \(X_a\) onto \(\mathcal P_{a,m}\) coincide. Hence the nonnegative defect
\[
D_{a,m}(f_+)
:=\mathbb E[X_aX_a^-]-\|\Pi_{a,m}X_a\|_2^2
=\|m_a-\Pi_{a,m}X_a\|_2^2
\tag{3}
\]
is an exact measure of boundary information missed by those coarse polynomial observables. If \(P_{a,m}\) is a vector basis of the polynomial space, \(G_{a,m}=\mathbb E[P_{a,m}P_{a,m}^{\mathsf T}]\), and \(b_{a,m}=\mathbb E[P_{a,m}X_a]\), then
\[
D_{a,m}
=\mathbb E[X_aX_a^-]-b_{a,m}^{\mathsf T}G_{a,m}^{-1}b_{a,m},
\tag{4}
\]
whenever the chosen Gram matrix is nonsingular. A pseudoinverse gives the same projection at a degenerate cutoff.

For each fixed finite lattice box, \(D_{a,m}\to0\) as \(m\to\infty\). Indeed, sufficiently many smooth boundary tests span all individual boundary spins, and every function on a finite spin space is a polynomial in those spins. The useful estimate would instead be
\[
\boxed{\quad
\lim_{m\to\infty}\limsup_{a\downarrow0}D_{a,m}(f_+)=0.
\quad}
\tag{5}
\]
The two limits have been reversed. Locality supplies the fixed-cutoff density statement, but not this uniform approximation.

The approximation has a further exact decomposition. For \(\mathcal Y_{a,m}=\sigma(Y_{a,1},\ldots,Y_{a,m})\),
\[
D_{a,m}
=\mathbb E\operatorname{Var}(m_a\mid\mathcal Y_{a,m})
+\inf_{P:\deg P\le m}
\|\mathbb E[m_a\mid\mathcal Y_{a,m}]-P(Y_{a,1},\ldots,Y_{a,m})\|_2^2.
\tag{6}
\]
Thus a proof needs control of the two approximation errors. A smooth weighted sum can even encode every spin in a finite boundary when its weights distinguish all configurations; in that case the first term can vanish, while recovery requires increasingly complicated functions and the second term remains the obstruction. The issue is uniform approximation with fixed macroscopic tests and bounded polynomial degree, not merely finite-cutoff measurability. Unconditional bounds on moments do not bound either error.

## Gaussian exclusion criterion

Suppose, toward contradiction, that a subsequential bulk limit is centered Gaussian with covariance \(|x-y|^{-2\Delta}\), \(1/2<\Delta<1\). Suppose also that, for every fixed \(m\), the bulk observables and \((Y_{a,1},\ldots,Y_{a,m})\) converge jointly with all moments to \((X,X^-,T(h_1),\ldots,T(h_m))\), where \(T\) is the surface trace of the Gaussian bulk field. A sufficient two-point hypothesis for this trace passage is proved below.

For fixed \(m\), the limiting Gaussian polynomial Gram matrix is positive definite when distinct monomials are used: the covariance associated with the linearly independent tests is positive definite, so their Gaussian law has a positive density. Moment convergence therefore passes the finite-dimensional regression in (4) to the limit. In a jointly centered Gaussian vector, the conditional mean of \(X\) given the boundary coordinates is linear. Its projection onto their degree-\(m\) polynomial space is consequently the same linear regression.

Write \(\mathcal T=\sigma(T(h):h\in\mathcal S(\mathbb R^2))\). Increasing the dense test family yields
\[
\lim_{m\to\infty}\lim_{a\downarrow0}D_{a,m}
=\mathbb E[XX^-]-\|\mathbb E[X\mid\mathcal T]\|_2^2.
\tag{7}
\]
Reflection gives identical conditional means for the Gaussian pair as well. The right side is therefore their conditional covariance given \(\mathcal T\), which is deterministic for a Gaussian law. If (5) holds for a suitable reflected test pair, this covariance must vanish. The next section proves that it is strictly positive.

**Conditional result.** Joint boundary-trace moment convergence together with (5) for the test pair below excludes every Gaussian bulk limit with \(1/2<\Delta<1\). The estimate (5) is required only under the hypothetical Gaussian limit; it has not been established for the critical Ising model. No claim is made that nonlinear boundary responses vanish for a non-Gaussian limit.

## Riesz field fails trace screening

Write a point as \((t,z)\in\mathbb R\times\mathbb R^2\), set \(\alpha=3/2-\Delta\in(1/2,1)\), and use the Fourier convention \(\widehat f(p)=\int e^{-ipx}f(x)\,dx\). The covariance spectrum is
\[
\widehat C(p)=A_\Delta|p|^{-2\alpha},\qquad
A_\Delta=2^{3-2\Delta}\pi^{3/2}
\frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}>0.
\]
For transverse frequency \(k\), write \(q=|k|>0\). The one-dimensional time covariance after transverse Fourier transformation is
\[
Q_q(t)=A_\Delta\int_{\mathbb R}
\frac{e^{ipt}}{(q^2+p^2)^\alpha}\frac{dp}{2\pi}
=\frac{A_\Delta\sin(\pi\alpha)}{\pi}
\int_q^\infty(r^2-q^2)^{-\alpha}e^{-r|t|}\,dr.
\tag{8}
\]
The second expression follows from the positive resolvent representation of a fractional power and the substitution \(r=\sqrt{q^2+s}\). The integral at \(t=0\) is finite because \(\alpha<1\) at its lower endpoint and \(2\alpha>1\) at infinity. Explicitly,
\[
Q_q(0)=\frac{A_\Delta\Gamma(\alpha-1/2)}{2\sqrt\pi\Gamma(\alpha)}q^{1-2\alpha}.
\]
Normal mollification therefore defines a surface trace in \(L^2\), with
\[
\mathbb E[T(h)T(g)]
=\iint h(z)g(w)|z-w|^{-2\Delta}\,dz\,dw.
\tag{9}
\]
The singularity is integrable on the two-dimensional plane precisely in the range needed here, \(2\Delta<2\). This agrees with the hyperplane restriction theorem proved in [Lodhia-Sheffield-Sun-Watson, Theorem 7.1](https://arxiv.org/pdf/1407.5598v2); (8)-(9) directly verify the present parameters.

Gaussian projection onto all trace variables has transverse multiplier \(Q_q(t)/Q_q(0)\). The residual covariance between heights \(t>0\) and \(-u<0\) thus has transverse spectrum
\[
R_q(t,u)=Q_q(t+u)-\frac{Q_q(t)Q_q(u)}{Q_q(0)}.
\tag{10}
\]
Normalize the positive measure in (8) at \(t=0\) to a probability \(\mu_q\). It has a positive density on \((q,\infty)\). Then
\[
R_q(t,u)
=Q_q(0)\operatorname{Cov}_{\mu_q}(e^{-rt},e^{-ru})>0.
\tag{11}
\]
Strictness follows by taking two independent samples \(r,s\) from \(\mu_q\): twice this covariance is the expectation of
\((e^{-rt}-e^{-st})(e^{-ru}-e^{-su})\), positive whenever \(r\ne s\).

Choose real \(0\ne h\in C_c^\infty(\mathbb R^2)\) and \(0\le\rho\in C_c^\infty((0,\infty))\), \(\rho\ne0\), and set \(f_+(t,z)=\rho(t)h(z)\). These are genuine bulk test functions, supported a positive distance from the plane. Equations (10)-(11) give
\[
\operatorname{Cov}(\Phi(f_+),\Phi(\theta f_+)\mid\mathcal T)
=\int\frac{d^2k}{(2\pi)^2}|\widehat h(k)|^2
\int_0^\infty\!\int_0^\infty\rho(t)\rho(u)R_{|k|}(t,u)\,dt\,du>0.
\tag{12}
\]
The frequency \(k=0\) is negligible; its neighboring singularity is integrable by (9). This contradicts (7) if (5) holds.

At the excluded endpoint \(\Delta=1/2\), the massless GFF instead has \(Q_q(t)\) proportional to \(e^{-q|t|}/q\); (10) vanishes. Thus the calculation distinguishes the ordinary GFF from the Gaussian candidates in the problem's exponent interval. It proves failure of screening by the surface trace only. It does not identify the trace sigma-field with an arbitrarily defined, potentially larger, boundary germ, and no unrestricted Gaussian Markov characterization is being invoked.

## A sufficient trace passage

The lattice plane in (2) is not a bulk Schwartz test, so its convergence needs justification. Here is one sufficient condition, additional to the bulk limit unless independently derived. Put \(p=2\Delta<2\), \(\tau(x)=\langle\sigma_0\sigma_x\rangle\), and assume
\[
\tau(x)\le C(1+|x|)^{-p},\qquad
c^2a^{-p}\tau(x_a)\longrightarrow |v|^{-p}
\quad\text{whenever }ax_a\to v\ne0,
\tag{13}
\]
with convergence locally uniform away from zero. Comparability alone does not assert the second, directional asymptotic.

Let \(\eta\ge0\) be a smooth compactly supported function on \(\mathbb R\), with integral one, and \(\eta_\varepsilon(t)=\varepsilon^{-1}\eta(t/\varepsilon)\). For each plane test \(h\), write
\[
Z_{a,\varepsilon}=\Phi_a(\eta_\varepsilon\otimes h).
\]
Using (13), the second moments of \(T_a(h)\), \(Z_{a,\varepsilon}\), and their mixed product converge, for fixed \(\varepsilon\), to their Riesz-kernel integrals. The cell domination can be made explicit. If \(z\in a(j+[0,1)^2)\) and \(w\in a(l+[0,1)^2)\), then \(|z-w|\le\sqrt2 a(1+|j-l|)\). Uniformly over the normal lattice separation \(k\),
\[
c^2a^{-p}\tau((k,j-l))
\le C'[a(1+|j-l|)]^{-p}
\le C''|z-w|^{-p}.
\]
This controls the plane-plane, plane-slab, and slab-slab terms, including transverse lattice diagonals. The exact plane diagonal contributes \(O(a^{2-p})\), which vanishes. The transverse bound is integrable because \(p<2\), and the sampled normal mollifier weights have bounded total mass for fixed \(\varepsilon\). Thus dominated convergence first in \(a\), and then in \(\varepsilon\), proves
\[
\lim_{\varepsilon\downarrow0}\limsup_{a\downarrow0}
\mathbb E|T_a(h)-Z_{a,\varepsilon}|^2=0.
\tag{14}
\]
The lattice normal weights \(a\sum_k\eta_\varepsilon(ak)\) tend to one for fixed \(\varepsilon\), as required in this comparison.

If the bulk limit is Gaussian, \(Z_{a,\varepsilon}\) converges jointly with every fixed collection of bulk observables; letting \(\varepsilon\downarrow0\) gives the Gaussian trace from (9). Equation (14) transfers this joint convergence to the plane statistics. The same two-point bound controls all higher moments of plane smearings by the Ising pairing inequality, using a nonnegative plane envelope. Applying the pairing bound to bulk envelopes as well gives uniform moments of arbitrarily high order for every coordinate; Hölder's inequality then gives uniform integrability of every mixed monomial. Thus joint law convergence upgrades to the joint moments used in (4)-(7), without needing uniform-in-\(\varepsilon\) higher moments for the mollified approximation. Therefore (13) makes the trace part of the exclusion criterion provable; the uniform conditional approximation (5) remains a separate issue.

The finite free boxes in the locality argument can be selected diagonally to reproduce these infinite-volume bulk and trace moments for each fixed test list and degree. The trace argument does not require passing conditional independence through the infinite-volume limit.

## Positive finite-spin counterexample

Even association, bounded spins, ferromagnetic pairing bounds, and joint Gaussian moment limits do not justify (5) by themselves. The following example isolates the missing uniformity while keeping exact Gibbs conditional independence.

For \(i=1,\ldots,n\), take independent three-spin columns \((b_i,s_i^+,s_i^-)\in\{\pm1\}^3\), each with probability proportional to
\[
\exp[Jb_i(s_i^++s_i^-)],\qquad J>0,
\]
and no edges between columns. The boundary spins \(b_i\) are independent symmetric signs. Given all of them, the two sides are independent, with
\(\mathbb E[s_i^\pm\mid b_i]=t b_i\), \(t=\tanh J\).
Let \(r_n=\lfloor\sqrt n\rfloor\), and define
\[
X_n^\pm=r_n^{-1/2}\sum_{i=1}^{r_n}s_i^\pm,
\qquad
Y_n(h)=n^{-1/2}\sum_{i=1}^n h(i/n)b_i.
\tag{15}
\]
For every fixed finite collection of smooth \(h\), the triangular-array central limit theorem gives a joint centered Gaussian limit, with
\[
\operatorname{Var}(X^+)=\operatorname{Var}(X^-)=1,
\quad\operatorname{Cov}(X^+,X^-)=t^2,
\quad\operatorname{Cov}(X^\pm,Y(h))=0,
\]
and \(\operatorname{Cov}(Y(h),Y(g))=\int_0^1h(u)g(u)\,du\). For the regression family in this example, take \(h_j(u)=u^{j-1}\) on \([0,1]\), extended smoothly outside that interval. Their span is dense in the white-noise covariance norm, and every finite limiting Gram matrix is nonsingular. To check the vanishing mixed covariance directly,
\[
\operatorname{Cov}(X_n^\pm,Y_n(h))
=\frac{t}{\sqrt{r_n n}}\sum_{i\le r_n}h(i/n)
=O(\sqrt{r_n/n})\longrightarrow0.
\]
Every summand is bounded and its coefficient tends to zero; independent-column exponential bounds give uniform integrability of every moment. Hence the joint convergence includes all moments. These are genuine zero-field ferromagnetic Ising measures on finite graphs, so association and the ferromagnetic pairing inequalities also hold. They are reflection positive under exchange of the two sides: for a complex positive-side observable \(F\), conditional independence gives \(\mathbb E[\overline{\theta F}F]=\mathbb E|\mathbb E[F\mid b]|^2\ge0\).

Nevertheless,
\[
\mathbb E[X_n^+\mid b_1,\ldots,b_n]
=\frac{t}{\sqrt{r_n}}\sum_{i\le r_n}b_i,
\qquad
\mathbb E\bigl[\mathbb E[X_n^+\mid b]^2\bigr]=t^2.
\]
The limiting boundary white noise is independent of the limiting pair \((X^+,X^-)\), while the two sides retain covariance \(t^2\). Every fixed-degree polynomial regression on finitely many \(Y_n(h)\)'s therefore converges to zero, and
\[
\lim_{n\to\infty}D_{n,m}=t^2
\quad\text{for each fixed }m,
\qquad
 D_{n,m}=0
\quad\text{for every fixed }n\text{ and }m\ge n.
\]
The last equality follows from Vandermonde inversion: the first \(n\) boundary statistics recover all \(b_i\), and the conditional mean is linear in them. The microscopic boundary information concentrated on \(r_n\) sites is lost in the limit of every fixed smooth macroscopic test but continues to mediate the cross-boundary dependence.

The graph, normalization and geometry differ from the homogeneous critical three-dimensional lattice; this is not a counterexample to the target conjecture. It is a counterexample to deriving stability of Gibbs conditional independence from the available generic moment/association properties. Even here the missing conditional mean is linear in microscopic spins: controlling only its nonlinearity would miss the concentration of its coefficients on unresolved boundary scales.

## Remaining estimate

The useful conditional theorem is explicit: prove (13), or another rigorous joint trace passage, and establish (5) under a hypothetical Gaussian scaling subsequence. Equation (4) expresses the missing estimate through finite-volume bulk/boundary moments; equation (6) separates the two approximation problems. A bound showing that microscopic boundary rearrangements, or boundary modes invisible to fixed smooth tests, have uniformly small influence on a macroscopic interior observable would supply the new information.

Neither the existing second-moment envelope, all-moment convergence for fixed bulk tests, reflection positivity, nor finite-cutoff Gibbs factorization supplies this influence estimate. The fractional inverse covariance's nonlocality is therefore an obstruction only after a suitable Markov transfer has been proved, not a proof of non-Gaussianity on its own.

The subsequent [exact boundary-response calculation](boundary-regression-bound.md) bounds the nonlinear part of this regression by a squared sum of fourth cumulants in half-boxes with random-sign boundary fields. Those conditional quantities have not been controlled by the vanishing of smooth zero-field bulk cumulants. The same calculation proves that microscopically Wick-subtracted boundary cubics retain a two-point-order overlap with the bulk spin. A separate [finite-cell obstruction](boundary-regression-obstruction.md) shows that even homogeneous sampling of every linear boundary species, vanishing macroscopic fourth cumulants, and finite nearest-neighbor cells can leave a positive nonlinear regression error. Both observations preserve the distinction between the unknown approximation (5) and its finite-cutoff analogues.

## Review

Two independent agents checked the finite-box projection argument, the Gaussian trace obstruction, the trace mollification estimate, and the ferromagnetic counterexample. Their requested clarifications were incorporated: transverse cell domination, mixed-moment uniform integrability, linear independence of test functions rather than independence of Gaussian coordinates, and explicit Vandermonde recovery at fixed cutoff. The distinction between the surface trace and a boundary germ is retained throughout.
