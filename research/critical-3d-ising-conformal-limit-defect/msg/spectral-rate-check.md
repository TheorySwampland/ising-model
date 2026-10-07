# Fixed-probe decay and spectral endpoint

Research date: 2026-10-08. This checks a quantitative consequence missing from the original boundary-magnetization argument. No numerical verification or re-audit of the established thermodynamic and transfer proofs was needed.

## Result

Every pair of fixed bounded local probes in any deterministic zero-field background with nearest-neighbor couplings \(|\kappa_e|\le\beta_c\) has covariance bounded by a constant times the inverse separation in three dimensions. The constant is explicit in the probes' finite Walsh expansions. For the straight-line vector of [vector-response.md](../work/vector-response.md),

\[
0\le C(n)\le \frac{4K_{\rm IR}}{n}\left(\frac{\sinh(2\beta_c)}q\right)^2
\le\frac{4K_{\rm IR}M^2}{n},\qquad n\ge1,
\tag{1}
\]

where \(q\) and \(M=e^{2\beta_c}\sinh(2\beta_c)\) have the meanings fixed there. Combined with the positive spectral representation in [line-spectral.md](../work/line-spectral.md), this implies \(\rho([1-\varepsilon,1])=O(\varepsilon)\). It supplies neither an \(n^{-4}\) upper bound nor a positive low-energy lower bound.

## Source contract

* C. M. Newman, [Disordered Ising systems and random cluster representations](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), printed p. 255, equation (3.6), states the following comparison. If the ferromagnet with absolute couplings has a unique infinite-volume Gibbs state, then the unique signed state satisfies

    \[
    |\mu_\kappa(\sigma_S\sigma_T)-\mu_\kappa(\sigma_S)\mu_\kappa(\sigma_T)|
    \le \sum_{x\in S,y\in T}\mu_{|\kappa|}(\sigma_x\sigma_y).
    \tag{2}
    \]

    Here \(S,T\) are finite sets and \(\sigma_S=\prod_{x\in S}\sigma_x\). This is a deterministic infinite-volume statement; the later remark on i.i.d. interactions is separate. The coefficient in the source is one. The source uses exponent \((\beta_N/2)\sum_eJ_e\sigma_x\sigma_y\), so set \(\beta_NJ_e/2=\kappa_e\). This comparison is used as a literature result, not claimed as a new proof.
* H. Duminil-Copin and R. Panis, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), dated April 9, 2024, printed p. 3, equation (1.6), records the pointwise infrared estimate for the homogeneous nearest-neighbor Ising model in \(d\ge3\): for \(\beta\le\beta_c\) and \(x\ne0\),

    \[
    G_\beta(x):=\langle\sigma_0\sigma_x\rangle_\beta
    \le K_{\rm IR}\|x\|_\infty^{-(d-2)}.
    \tag{3}
    \]

    The source explicitly uses both the infrared bound and Messager–Miracle-Solé inequalities to obtain this spatial estimate. A Fourier-space upper bound alone is not being inverted as a pointwise inequality. The critical homogeneous free state here agrees with the unique state identified in the thermodynamic note.

The qualitative critical boundary modulus is enough for the uniqueness hypothesis in (2), but a decay rate for that modulus is not used. Specifically, the ferromagnet \(|\kappa|\) is unique because its finite-volume plus magnetization is bounded above by that of the homogeneous critical ferromagnet, whose infinite-volume magnetization vanishes. Ferromagnetic coupling monotonicity in finite free volumes, followed by the unique limits, gives

\[
0\le\mu_{|\kappa|}(\sigma_x\sigma_y)\le G_{\beta_c}(x-y).
\tag{4}
\]

Thus all estimates below are uniform over the signed backgrounds and weakened couplings under consideration. No ferromagnetic inequality is applied directly to the signed spin law.

The comparison also covers a finite free volume: extend its couplings by zero on every edge not entirely inside that volume. The resulting full-lattice signed and absolute-coupling systems consist of a finite interacting component and independent exterior spins, so both have unique Gibbs states. Applying (2) gives the finite free comparison, whose ferromagnetic right side is bounded by the infinite homogeneous critical two-point function. This does not supply the analogous estimate with arbitrary fixed boundary spins.

## Local observable

Let \(F\) depend on a finite spin set \(A\). Its unique Walsh expansion and a useful seminorm are

\[
F=\sum_{S\subseteq A}\widehat F(S)\sigma_S,
\qquad
\widehat F(S)=2^{-|A|}\sum_{s\in\{\pm1\}^A}F(s)\prod_{x\in S}s_x,
\]

\[
w_F(x)=\sum_{\substack{S\subseteq A\\x\in S}}|\widehat F(S)|,
\qquad
W(F)=\sum_{x\in A}w_F(x)=\sum_{S\subseteq A}|S|\,|\widehat F(S)|.
\tag{5}
\]

Adding a constant to \(F\) leaves \(W(F)\) unchanged. Parseval and Cauchy–Schwarz give the crude finite bound \(W(F)\le |A|2^{|A|/2}\|F\|_\infty\).

Expanding both observables, applying (2) term by term, using (4), and exchanging the finite sums yields

\[
\boxed{
|\operatorname{Cov}_\kappa(F,G)|
\le\sum_{x\in A,y\in B}w_F(x)w_G(y)G_{\beta_c}(x-y).
}
\tag{6}
\]

Consequently, for disjoint supports separated by \(r=\operatorname{dist}_\infty(A,B)\ge1\),

\[
|\operatorname{Cov}_\kappa(F,G)|\le\frac{K_{\rm IR}W(F)W(G)}r.
\tag{7}
\]

For a fixed real-valued one-slice observable and its translate by \(n\) longitudinal steps, every cross-pair of sites has sup-norm separation at least \(n\). Hence

\[
0\le C_F(n)\le K_F/n,\qquad K_F=K_{\rm IR}W(F)^2,
\tag{8}
\]

where the lower bound comes from the straight-line spectral theorem. Equation (6) itself does not require a straight line or covariance positivity.

For each vector component in the cited note, there are exactly two degree-two monomials with coefficient magnitudes \(s/(2q)\), where \(s=\sinh(2\beta_c)\). Therefore \(W(V_i)=2s/q\), proving (1). This is an upper estimate for the exact lattice shape-ratio vector, without asserting continuum operator matching.

## Spectral endpoint

Suppose \(C_F(n)=\int_{[0,1]}\lambda^n\,d\rho_F(\lambda)\) and (8) holds. For \(0<\varepsilon\le1/2\), put \(n=\lfloor\varepsilon^{-1}\rfloor\). Since \(n\ge(2\varepsilon)^{-1}\) and \((1-\varepsilon)^n\ge(1-\varepsilon)^{1/\varepsilon}\ge1/4\),

\[
\boxed{
\rho_F([1-\varepsilon,1])\le4C_F(n)\le8K_F\varepsilon.
}
\tag{9}
\]

For the energy measure \(\nu_F\), the pushforward under \(E=-\log\lambda\) of the restriction to \((0,1]\), the same argument with \(n=\lfloor\varepsilon^{-1}\rfloor\) gives

\[
\nu_F([0,\varepsilon])\le eC_F(n)\le2eK_F\varepsilon,
\qquad 0<\varepsilon\le1.
\tag{10}
\]

This is an upper bound on cumulative low-energy weight; it does not assert an absolutely continuous measure or a bounded density. Neither a gap nor spectral mass arbitrarily near zero is forced. A possible atom at \(\lambda=0\) contributes only at separation zero.

There are two elementary additional consequences.

* For each integer \(k\ge1\), complete monotonicity improves (8) to a finite-difference bound:

    \[
    0\le(-1)^k\Delta^kC_F(n)
    =\int\lambda^n(1-\lambda)^k\,d\rho_F
    \le 3K_F(2k)^k n^{-k-1},\qquad n\ge2.
    \tag{11}
    \]

    To see this, split \(n=\lfloor n/2\rfloor+\lceil n/2\rceil\), bound \(\lambda^{\lceil n/2\rceil}(1-\lambda)^k\le(2k/n)^k\), and use \(C_F(\lfloor n/2\rfloor)\le3K_F/n\). This is longitudinal regularity; it does not change the scaling bound on the undifferentiated probe.
* For the centered average \(\overline F_N=N^{-1}\sum_{j=1}^N(F_j-\mu_\eta(F))\), stationarity gives

    \[
    \operatorname{Var}(\overline F_N)
    =\frac{C_F(0)}N+\frac2{N^2}\sum_{n=1}^{N-1}(N-n)C_F(n)
    \le\frac{C_F(0)+2K_F(1+\log N)}N.
    \tag{12}
    \]

    Thus line averages converge in \(L^2\) at an explicit rate. The estimate \(C_F(n)\le K_F/n\) does not prove summability of the susceptibility; a logarithmic divergence remains allowed.

## Why the earlier qualitative input alone is insufficient

The positive-measure constraint, absence of endpoint atoms, and qualitative decay alone do not yield (8). For example,

\[
d\nu(E)=\mathbf1_{(0,e^{-1})}(E)\frac{dE}{E\log^2(1/E)}
\tag{13}
\]

is a probability measure with no atom at zero. Its Laplace moments \(C(n)=\int e^{-nE}\,d\nu(E)\) tend to zero and obey all Hausdorff complete-monotonicity, Hankel-positivity, and log-convexity constraints after \(\lambda=e^{-E}\). For \(n\ge e\),

\[
C(n)\ge e^{-1}\nu([0,1/n])=\frac{e^{-1}}{\log n}.
\tag{14}
\]

This example is only an obstruction to inference from the scalar spectral constraints; it is not asserted to arise from the specified nearest-neighbor Ising model. The independent comparison (2) and the homogeneous bulk spatial bound (3) rule out this slow tail for the actual fixed local probes.

Finally, (7) depends on the size and Walsh coefficients of both supports. It therefore does not replace the thermodynamic note's qualitative bound, which controls every remote bounded \(G\) without a support-size factor. In particular it proves no power-law bound on critical plus-boundary magnetization, no finite-volume error rate for arbitrary boundary data, and no sharp displacement scaling. The two bounds control different questions.

## Independent check

A parallel source/interface check confirmed that Newman's (3.6) applies to deterministic couplings, that the uniqueness hypothesis for the absolute-coupling model follows under the present bound, and that ferromagnetic monotonicity permits replacement by the homogeneous critical two-point function. A targeted independent review of this written note passed the weighted Walsh estimate, vector constant, both spectral endpoint constants, finite-difference bound, average-variance bound, and finite free-volume extension. The original transfer and thermodynamic proofs were not rerun.
