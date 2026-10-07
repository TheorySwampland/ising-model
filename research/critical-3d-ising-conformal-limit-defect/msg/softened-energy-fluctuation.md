# Uniform energy fluctuation along the softened seam

Research date: 2026-10-08. This note proves a central limit theorem, convergence of every moment, and convergence of real Laplace transforms uniformly along the entire homogeneous softened-seam interval. The ingredients are the established allocation FKG theorem, the signed energy product bound, and the endpoint determinant bound. The endpoint argument uses stochastic order to cover a thin parameter interval where a direct outward coupling tilt would exceed the critical comparison range. No pressure derivative or interchange of infinite-volume pressure limits is used.

## Statement

Use the physical seam of [line-shift.md](../work/line-shift.md). The original negative bonds are \(\{(x,0,k),(x,1,k)\}\), \(x\ge1\), and the distinguished bond is

\[
e(k)=\{(1,0,k),(1,1,k)\},\qquad
X_k=\omega_{(1,0,k)}\omega_{(1,1,k)}.
\tag{1}
\]

For \(t\in[0,1]\), replace the coupling on every \(e(k)\) by \(\beta(2t-1)\), with \(\beta=\beta_c\), and leave every other coupling unchanged. Let \(\mu_t\) be the unique canonical state, and define

\[
m_t=\mu_t(X_0),\qquad
c_t(n)=\operatorname{Cov}_{\mu_t}(X_0,X_n),\qquad
\chi(t)=\sum_{n\in\mathbb Z}c_t(n),
\qquad
Z_{N,t}=\frac1{\sqrt N}\sum_{k=1}^N(X_k-m_t).
\tag{2}
\]

Put

\[
A=1+\frac{2\pi^2}{3}K_{\rm IR}^2,\qquad
\kappa=\frac{\pi^2}{3}-1,\qquad
b_E=8K_{\rm IR}\sqrt\kappa,
\]

\[
H_N=\sum_{j=1}^N\frac1j,\qquad
r_N=\frac{8K_{\rm IR}(2H_N-1)}{\sqrt N}.
\tag{3}
\]

Here \(H_N\) denotes a harmonic sum only within this note, not the segment partition ratio used in the source note.

**Theorem.** The function \(\chi\) is continuous on \([0,1]\), and

\[
\operatorname{sech}^2(6\beta)\le\chi(t)\le A.
\tag{4}
\]

Writing \(\Phi\) for the standard normal distribution function,

\[
\boxed{\quad
\sup_{t\in[0,1]}\sup_{x\in\mathbb R}
\left|\mu_t(Z_{N,t}\le x)-\Phi\!\left(\frac{x}{\sqrt{\chi(t)}}\right)\right|
\longrightarrow0.
\quad}
\tag{5}
\]

In particular, for every deterministic sequence \(t_N\in[0,1]\), the normalized variables \(Z_{N,t_N}/\sqrt{\chi(t_N)}\) converge in law to a standard normal. If \(t_N\to t\), then \(Z_{N,t_N}\) converges to \(\mathcal N(0,\chi(t))\).

For every real \(\lambda\) satisfying \(|\lambda|r_N<1\), there is the uniform finite-length estimate

\[
\boxed{\quad
\log\mu_t(e^{\lambda Z_{N,t}})
\le A\lambda^2+
\frac{b_E^2\lambda^2}{2(1-\lambda^2r_N^2)},
\qquad 0\le t\le1.
\quad}
\tag{6}
\]

Consequently, if \(G_t\sim\mathcal N(0,\chi(t))\), then for every integer \(p\ge0\),

\[
\boxed{\quad
\sup_{t\in[0,1]}
\left|\mu_t(Z_{N,t}^{\,p})-\mathbb E G_t^p\right|
\longrightarrow0.
\quad}
\tag{7}
\]

The same assertion holds for absolute moments of any fixed positive real order. For every \(L<\infty\),

\[
\boxed{\quad
\sup_{\substack{t\in[0,1]\\|\lambda|\le L}}
\left|\mu_t(e^{\lambda Z_{N,t}})
-\exp\!\left(\frac{\chi(t)\lambda^2}{2}\right)\right|
\longrightarrow0.
\quad}
\tag{8}
\]

These are fluctuation statements for the energy source in each stationary softened Gibbs state. An intermediate softened seam is not identified with a geometrically translated defect. The theorem does not establish a displacement-field scaling limit, a two-component vector limit, or positive overlap of entire translated straight-line states.

## Exact fold and association

Fold the original physical lattice across \(y=1/2\). Label both half lattices by \(a=(x,r,k)\), \(r\ge0\), and set

\[
\sigma_{x,r,k}=\omega_{x,-r,k},\qquad
\tau_{x,r,k}=\omega_{x,1+r,k}.
\tag{9}
\]

Every nearest-neighbor interaction within either open half has coupling \(+\beta\). Thus the two layers have the same ferromagnetic intralayer graph, with no gauge transformation needed. All signs occur in their matching-site rungs at \(r=0\):

\[
h_{x,0,k}=\begin{cases}
+\beta,&x\le0,\\
\beta(2t-1),&x=1,\\
-\beta,&x\ge2,
\end{cases}
\qquad h_{x,r,k}=0\quad(r>0).
\tag{10}
\]

In particular,

\[
X_k=\sigma_{1,0,k}\tau_{1,0,k}
=2\mathbf1_{\mathcal A}(1,0,k)-1,
\qquad \mathcal A=\{a:\sigma_a=\tau_a\}.
\tag{11}
\]

Start in finite free boxes symmetric about \(y=1/2\). The allocation weight from [replica-localization.md](../work/replica-localization.md) is

\[
Z_{H[\mathcal A],2\beta}Z_{H[\mathcal A^c],2\beta}
\exp\!\left(2\sum_{a\in\mathcal A}h_a\right).
\tag{12}
\]

Its lattice condition holds for arbitrary real \(h_a\). Therefore the finite vector of energies in (11) is associated for every \(t\), and indeed for arbitrary site-dependent softened parameters \(t_k\in[0,1]\). Infinite-volume association follows by local convergence to the unique state: every test function of finitely many energies is a function on the fixed finite space \(\{\pm1\}^m\).

Increasing any collection of the \(t_k\) increases the energy law in stochastic order. In finite volume, the derivative of an increasing observable is its covariance with the increasing sum of altered rung energies, multiplied by \(2\beta\), hence is nonnegative by association. The finite-volume ordering passes to every finite energy marginal and then to any cylinder observable. In particular, for \(s\le t\),

\[
(X_1,\ldots,X_N)_{\mu_s}
\ \le_{\rm st}\ (X_1,\ldots,X_N)_{\mu_t}.
\tag{13}
\]

This fold is fixed throughout the path. It verifies association of the physical energy (1) directly; no parameter-dependent quarter-turn or unproved continuation of a vector identity is involved.

## Covariance and parameter continuity

Stationarity in \(k\) follows from uniqueness and longitudinal translation invariance. Association gives nonnegative energy covariances. The [signed energy product theorem](../work/signed-energy-product.md) and the full critical propagator bound give, uniformly in \(t\),

\[
0\le c_t(n)\le\frac{2K_{\rm IR}^2}{n^2},\qquad n\ne0,
\qquad 0\le c_t(0)\le1.
\tag{14}
\]

The same upper bound holds in finite free folded boxes, and for a finite site-dependent source in any of the homogeneous backgrounds. Thus every finite rung set \(J\) satisfies

\[
\operatorname{Var}\!\left(\sum_{j\in J}X_j\right)\le A|J|.
\tag{15}
\]

Conditioning one endpoint spin of \(e(0)\) on every other spin gives a conditional field with absolute value at most \(6\beta\). Hence \(|m_t|\le\tanh(6\beta)\), so \(c_t(0)\ge\operatorname{sech}^2(6\beta)\). This proves (4).

For later use, stochastic monotonicity and (14) also yield

\[
0\le m_t-m_s\le2\beta A(t-s),\qquad 0\le s\le t\le1.
\tag{16}
\]

Indeed, in a finite free box the derivative of the mean of one rung under homogeneous change of all distinguished rungs is \(2\beta\) times the sum of its covariances with those rungs. That sum lies in \([0,A]\). Integrate first and then take the canonical volume limit. This argument proves (16) without an infinite-line differentiation claim.

Each finite-dimensional marginal of \(\mu_t\) depends continuously on \(t\). To see this, let \(t_j\to t\) and take a locally convergent subsequence of \(\mu_{t_j}\). Every finite conditional kernel converges because it depends on finitely many continuously varying couplings. The local limit is therefore DLR for the \(t\)-specification; uniqueness identifies it with \(\mu_t\). Compactness then gives convergence of the entire sequence. Consequently every fixed \(c_t(n)\) is continuous. The common summable majorant (14) makes the series for \(\chi(t)\) uniformly convergent, proving its continuity.

## Uniform block argument

This section gives the needed uniform form of the associated-variable central limit argument. Its characteristic-function ingredient is the elementary positive-quadrant-dependence identity used in C. M. Newman, [“Normal fluctuations and the FKG inequalities”](https://doi.org/10.1007/BF01197754), *Communications in Mathematical Physics* **74** (1980), 119–128, Lemma 3 and Theorem 1. The [published scan](https://scispace.com/pdf/normal-fluctuations-and-the-fkg-inequalities-f62ngj1qgx.pdf) was inspected. The original fixed-law theorem is already applied to the vector in [line-average-limit.md](../work/line-average-limit.md); uniformity below is proved explicitly.

For associated bounded real variables \(U,V\), their upper-tail covariance kernel is nonnegative and has integral \(\operatorname{Cov}(U,V)\). Integrating against the derivatives of \(e^{iax}\) and \(e^{iby}\) gives

\[
\left|\mathbb E e^{i(aU+bV)}
-\mathbb E e^{iaU}\,\mathbb E e^{ibV}\right|
\le |ab|\operatorname{Cov}(U,V).
\tag{17}
\]

There are no integrability difficulties here, since the variables to which it is applied are bounded block sums. Successively separate a block from the sum of preceding blocks; these sums are increasing functions of the associated coordinates.

Set \(S_{n,t}=\sum_{k=1}^n(X_k-m_t)\), and write

\[
v_n(t)=\frac{\operatorname{Var}(S_{n,t})}{n}
=c_t(0)+2\sum_{j=1}^{n-1}\left(1-\frac jn\right)c_t(j).
\]

For \(\ell\ge2\), (14) implies

\[
0\le\chi(t)-v_\ell(t)\le\varepsilon_\ell,
\qquad
\varepsilon_\ell=
4K_{\rm IR}^2\left(\frac1{\ell-1}+\frac{H_{\ell-1}}\ell\right)
\longrightarrow0.
\tag{18}
\]

Fix \(2\le\ell\le N\), put \(p=\lfloor N/\ell\rfloor\), \(n=p\ell\), and divide the first \(n\) sites into \(p\) blocks with centered sums \(B_1,\ldots,B_p\). By stationarity these have the same distribution, and \(|B_j|\le2\ell\). Equation (17) gives

\[
\begin{aligned}
\left|\mathbb E_t e^{iuS_{n,t}/\sqrt N}
-\left(\mathbb E_t e^{iuB_1/\sqrt N}\right)^p\right|
&\le\frac{u^2}{N}\sum_{i<j}\operatorname{Cov}_t(B_i,B_j)\\
&=\frac{u^2n}{2N}[v_n(t)-v_\ell(t)]
\le\frac{u^2}{2}\varepsilon_\ell.
\end{aligned}
\tag{19}
\]

The discarded remainder has at most \(\ell\) sites, so its contribution to the characteristic function is at most \(|u|\sqrt{A\ell/N}\) by (15).

The independent-block comparison needs no fixed block distribution as \(t\) varies. Centering, \(\mathbb E B_1^2=\ell v_\ell(t)\le A\ell\), and \(\mathbb E|B_1|^3\le2A\ell^2\) give a uniform Taylor remainder. Put \(a=\mathbb E_t e^{iuB_1/\sqrt N}\), \(q=u^2\ell v_\ell(t)/(2N)\), and \(b=e^{-q}\). Then \(|a|,|b|\le1\). Using \(|a^p-b^p|\le p|a-b|\) and \(|e^{-q}-(1-q)|\le q^2/2\) for every \(q\ge0\), one obtains

\[
\begin{aligned}
\left|\left(\mathbb E_t e^{iuB_1/\sqrt N}\right)^p
-\exp\!\left(-\frac{u^2n v_\ell(t)}{2N}\right)\right|
\le\frac{A|u|^3\ell}{3\sqrt N}
+\frac{A^2u^4\ell}{8N}.
\end{aligned}
\tag{20}
\]

Finally the difference between the Gaussian in (20) and \(e^{-u^2\chi(t)/2}\) is at most \(u^2[\varepsilon_\ell+A\ell/N]/2\). Combining the estimates, uniformly in \(t\), gives

\[
\begin{aligned}
\left|\mathbb E_t e^{iuZ_{N,t}}-e^{-u^2\chi(t)/2}\right|
\le{}&|u|\sqrt{\frac{A\ell}{N}}+u^2\varepsilon_\ell
+\frac{A|u|^3\ell}{3\sqrt N}\\
&+\frac{A^2u^4\ell}{8N}+\frac{Au^2\ell}{2N}.
\end{aligned}
\tag{21}
\]

For example, \(\ell=\lfloor N^{1/4}\rfloor\) proves convergence uniformly on each compact \(u\)-interval. This proof uses uniform covariance tails and bounded variables; it does not assume a uniform mixing coefficient or uniform transfer gap.

To obtain (5), suppose uniform distribution-function convergence fails and choose a witnessing sequence of parameters. Their susceptibilities have a subsequence converging to some \(v\in[\operatorname{sech}^2(6\beta),A]\). Equation (21) makes the associated laws converge weakly to \(\mathcal N(0,v)\). Weak convergence to a continuous distribution implies uniform convergence of their distribution functions. The comparison Gaussian laws converge uniformly to that same distribution, a contradiction. This also proves the asserted triangular-sequence statements.

## Endpoint determinant and admissible tilt

At \(t=0\), the endpoint estimate in [segment-moderate-amplitude.md, (14)–(19)](../work/segment-moderate-amplitude.md) gives

\[
\log\mu_0(e^{\lambda Z_{N,0}})
\le\frac{b_E^2\lambda^2}{2(1-\lambda^2r_N^2)},
\qquad |\lambda|r_N<1.
\tag{22}
\]

Here the determinant argument applies to any number of consecutive sites, including even \(N\). Its Gaussian comparison matrix is \(4K_N/\sqrt N\), where \((K_N)_{ij}=2K_{\rm IR}/(1+|i-j|)\). Its squared Hilbert–Schmidt norm is at most \(b_E^2\), and its operator norm is at most \(r_N\), which gives exactly (22).

For clarity, this estimate applies to the physical energy (1), although the earlier amplitude note labels an equivalent negative folded rung in the perpendicular fold. In the present fold let \(Y_k=\omega_{(0,0,k)}\omega_{(0,1,k)}\). Both \(X_k\) and \(Y_k\) are increasing allocation variables. At the original straight state,

\[
X_k+Y_k=\frac2vV_x(k),\qquad
\mu_0(X_k+Y_k)=0.
\tag{23}
\]

For nonnegative weights, association gives the convex-order comparison of the centered \(X\)-sum to the sum of the centered \(X\)- and \(Y\)-sums, by the derivative argument in [finite-segment-amplitude.md](../work/finite-segment-amplitude.md). Equation (23) identifies the latter with the vector sum. The vector Gaussian-bilinear determinant comparison therefore proves (22) directly in these coordinates. An overall convention change in the sign of \(V_x\) is immaterial because its scalar sum is symmetric.

At the other endpoint use the physical involution from [line-shift.md, (7)–(8)](../work/line-shift.md):

\[
(U\omega)_{(x,y,k)}=g_y\omega_{(2-x,y,k)},
\qquad g_y=+1\ (y\le0),\quad g_y=-1\ (y\ge1).
\tag{24}
\]

It sends \(\mu_0\) to \(\mu_1\) and every \(X_k\) to \(-X_k\). Hence \(Z_{N,1}\) has the law of \(-Z_{N,0}\), and (22) holds at both endpoints for either sign of \(\lambda\). Only the endpoint law identity is used; reflection is not claimed to produce an outward admissible coupling tilt.

For a general \(t\), a finite tilt \(e^{\lambda Z_{N,t}}\) changes the coupling on the \(N\) selected bonds by \(\lambda/\sqrt N\). Thus the whole tilt path remains in \([-\beta,\beta]\) whenever

\[
-2\beta t\sqrt N\le\lambda\le2\beta(1-t)\sqrt N.
\tag{25}
\]

Differentiating this finite-source log Laplace transform twice and using (15), with the source centered in its initial state, gives

\[
\log\mu_t(e^{\lambda Z_{N,t}})\le\frac A2\lambda^2
\quad\text{under condition (25).}
\tag{26}
\]

This is a finite-source derivative identity. Each intermediate law is the unique state with those finitely changed couplings, so the signed energy bound applies directly.

## Closing the endpoint interval

Suppose first \(\lambda\ge0\). If \(\lambda\le2\beta(1-t)\sqrt N\), use (26). Otherwise stochastic monotonicity (13) and (16) give

\[
\begin{aligned}
\mu_t(e^{\lambda Z_{N,t}})
&\le e^{\lambda\sqrt N(m_1-m_t)}
\mu_1(e^{\lambda Z_{N,1}})\\
&\le e^{2\beta A\lambda\sqrt N(1-t)}
\mu_1(e^{\lambda Z_{N,1}})
\le e^{A\lambda^2}\mu_1(e^{\lambda Z_{N,1}}).
\end{aligned}
\tag{27}
\]

For \(\lambda=-u\le0\), use (26) if \(u\le2\beta t\sqrt N\). In the remaining case the exponential of the raw sum is decreasing, so comparison with \(\mu_0\) gives

\[
\begin{aligned}
\mu_t(e^{-uZ_{N,t}})
&\le e^{u\sqrt N(m_t-m_0)}
\mu_0(e^{-uZ_{N,0}})\\
&\le e^{2\beta Au\sqrt Nt}\mu_0(e^{-uZ_{N,0}})
\le e^{Au^2}\mu_0(e^{-uZ_{N,0}}).
\end{aligned}
\tag{28}
\]

Combining (22), (26), (27), and (28) proves (6), including \(\lambda=0\). The endpoint comparison controls exactly the tail that is inaccessible to the direct admissible tilt.

Since \(r_N=O(\log N/\sqrt N)\to0\), equation (6) implies, for every fixed \(L<\infty\),

\[
\limsup_{N\to\infty}\sup_{t\in[0,1]}
\mu_t(e^{L|Z_{N,t}|})
\le2\exp\!\left[(A+b_E^2/2)L^2\right]<\infty.
\tag{29}
\]

Applying this with a larger parameter gives uniform integrability of every fixed power and of \(e^{\lambda Z_{N,t}}\) for \(\lambda\) in any chosen compact interval. Combine with (5) using the same subsequence argument as above. A convergent subsequence of the variances identifies the Gaussian limit; exponential uniform integrability passes the desired expectation to the limit. For (8), also extract a convergent subsequence of the Laplace parameters, and use the stronger exponential envelope to handle the moving parameter. This proves (7)–(8).

## Verification and boundary

The fold, covariance sum, parameter comparison, block characteristic-function estimate, and endpoint patch are given explicitly above. The imported allocation, signed energy, and determinant statements have their separate reviews in the linked source notes. No numerical experiment is required for this argument. The independent reviewer `pressure_limit_audit` checked all (1)–(29), including the physical fold, the endpoint convex-order identity, every block constant, both signs in the stochastic-order patch, and uniform exponential integrability. The review passed without a mathematical correction; its requested clarification that the power comparison uses \(b=e^{-q}\), which has modulus at most one without restricting \(q\), is incorporated above.

The result covers \(t_N\to0\) or \(t_N\to1\) at arbitrary rates. Without the endpoint determinant input, the direct variance interpolation alone supplies two-sided Laplace control only away from an endpoint at the relevant \(N^{-1/2}\) distance; a one-sided inward bound would not justify all-moment convergence at that endpoint. The stochastic-order patch is the additional step that removes that limitation here.
