# Diffuse response on a finite bundle of bond rows

Research date: 2026-10-08. The weighted line-response theorem extends to a fixed finite family of bond orbits under one lattice translation. Bonds in the family may share endpoints, and their directions may differ. This is the input needed for the actual two-component vector probe: its two components together use four sides of one frustrated plaquette, so separate one-row Gaussian limits do not identify their joint law.

The proof below keeps endpoint copies as matrix indices. It uses the previously proved finite signed energy comparison and finite complex interpolation argument, and explicitly checks the new multiplicities, shared-endpoint issue, and spatial summation. Outward references used in the comparison are finite-volume probability measures. No infinite-slice Markov property is used.

## Fixed bundle

Fix a nonzero \(v\in\mathbb Z^3\) and \(m\) nearest-neighbor bonds

\[
e_\alpha=\{x_\alpha^0,x_\alpha^1\},\qquad 1\le\alpha\le m,
\]

no two of which are translates of each other by an integer multiple of \(v\). Write

\[
e_{i\alpha}=e_\alpha+iv,
\qquad E_{i\alpha}=\sigma_{x_\alpha^0+iv}\sigma_{x_\alpha^1+iv},
\qquad (i,\alpha)\in\mathbb Z\times\{1,\ldots,m\}.
\tag{1}
\]

All bonds in (1) are distinct. Their endpoints need not be distinct. Fix a coordinate \(j\) with \(|v_j|\ge1\), and let \(D\) be the largest difference of the \(j\)-coordinates among the \(2m\) prototype endpoints. Use the standing constant \(K_{\rm IR}\ge1\) and set

\[
h(n)=\frac1{1+|n|},\qquad
q=\|h\|_2=\sqrt{\frac{\pi^2}{3}-1},\qquad
B=K_{\rm IR}(D+2).
\tag{2}
\]

The critical homogeneous propagator satisfies, for every endpoint type,

\[
G_c(x_\alpha^u+iv,x_\gamma^w+kv)
\le B h(i-k).
\tag{3}
\]

Indeed, the distance is at least \(|i-k|-D\) when this quantity is positive. For \(|i-k|>D\), the ratio \((1+|i-k|)/(|i-k|-D)\) is at most \(D+2\); for the remaining indices use \(G_c\le1\). This includes coincident physical endpoints. The same estimate holds in finite homogeneous critical free graphs by comparison.

Let \(\kappa\) be any critically dominated signed baseline, \(|\kappa_e|\le\beta_c\). In a finite graph sums run over the bundle bonds present there. In its canonical state let \(d=(d_{i\alpha})\in\ell^2\), and put

\[
R=\|d\|_2,
\qquad \varepsilon=\|d\|_\infty,
\qquad
\mathfrak a(d)=\sup_i\sum_{k,\alpha}|d_{k\alpha}|h(i-k).
\tag{4}
\]

The score is the centered sum

\[
X_d=\sum_{i,\alpha}d_{i\alpha}
\bigl(E_{i\alpha}-\mu_\kappa E_{i\alpha}\bigr),
\tag{5}
\]

interpreted in \(L^2\) for infinite support. The covariance bound from (3) gives
\(\operatorname{Var}(X_d)\le2mB^2q^2R^2\), so this interpretation is well defined and independent of the truncation.

## Statement

There is a constant \(C_3=C_3(m,B)\) specified below such that

\[
\boxed{
\left|\log\mu_\kappa(e^{\lambda X_d})
-\frac{\lambda^2}{2}\operatorname{Var}_{\mu_\kappa}X_d\right|
\le\frac{C_3(m,2B)}6\,|\lambda|^3\varepsilon R^2,
\qquad 4B\mathfrak a(d)|\lambda|\le\frac12.
}
\tag{6}
\]

The zero score is treated separately. Both signs of \(\lambda\), arbitrary coefficient signs, arbitrary baseline signs, and shared endpoints are included. No admissibility of \(\kappa+\lambda d\) is required for this score statement.

Every fixed \(\ell^2\) score has all real exponential moments and an entire moment generating function. Suppose \(\kappa_N\) are arbitrary critically dominated signed baselines and

\[
\sup_N\|d_N\|_2<\infty,
\qquad \|d_N\|_\infty\to0,
\qquad \operatorname{Var}_{\mu_{\kappa_N}}X_{d_N}\to V\ge0.
\tag{7}
\]

Then

\[
\boxed{
X_{d_N}\Longrightarrow\mathcal N(0,V),\qquad
\mu_{\kappa_N}(e^{zX_{d_N}})\longrightarrow e^{Vz^2/2}
\quad\hbox{locally uniformly for }z\in\mathbb C.
}
\tag{8}
\]

The convergence includes every polynomial moment and every fixed exponentially weighted polynomial moment. The constants depend on the fixed bundle, so (8) does not treat a growing number of bond types without tracking that dependence.

## Shared endpoints and weighted propagation

Write \(a_{i\alpha}=|d_{i\alpha}|\). Index a matrix by the two labeled endpoint copies of every bundle bond, even when two copies represent the same physical spin. Define

\[
P(d)_{i\alpha u,k\gamma w}
=\sqrt{a_{i\alpha}a_{k\gamma}}\,
G_c(x_\alpha^u+iv,x_\gamma^w+kv),
\qquad H=\|P(d)\|_{\rm HS},\quad r=\|P(d)\|_{\rm op}.
\tag{9}
\]

A repeated physical endpoint simply repeats a row and column of the correlation Gram matrix before the diagonal conjugation. Thus \(P(d)\) is still positive semidefinite and has nonnegative entries. It may be singular; the proof never inverts it.

Put \(\bar a_i=\sum_\alpha a_{i\alpha}\), so \(\|\bar a\|_2\le\sqrt mR\). Equation (3), the four endpoint choices, and Young's inequality give

\[
H^2\le4B^2\sum_{i,k}\bar a_i\bar a_kh(i-k)^2
\le4mB^2q^2R^2.
\tag{10}
\]

Weighted Schur with the endpoint weights \(\sqrt{a_{i\alpha}}\), omitting zero rows, gives

\[
r\le2B\mathfrak a(d).
\tag{11}
\]

Neither the Schur weights nor \(\bar a\) need belong to \(\ell^1\). Finite compression and exhaustion justify the infinite operators.

In a finite free graph increase the positive critical couplings on the bundle by \(s a_{i\alpha}\), and let \(P_s\) be the analogous weighted propagator. Let \(S\) swap the two endpoint copies of each bond, leaving their labels distinct. Differentiating the positive spin correlations gives

\[
0\le P_s'\le P_sSP_s
\quad\hbox{entrywise}.
\tag{12}
\]

For each physical source bond, the two terms of the spin-energy covariance envelope are exactly the two terms indexed by its endpoint copies in the matrix product. Shared physical endpoints introduce factors \(G(x,x)=1\) where appropriate; they introduce no extra source multiplicity because the physical bonds in (1) are distinct.

The cooperative comparison from [weighted line response](weighted-line-response.md#finite-positive-comparison) therefore applies without change:

\[
P_s\le P_0(I-sSP_0)^{-1}\quad\hbox{entrywise},
\qquad
\|P_s\|_{\rm HS}\le\frac{H}{1-sr},\quad sr<1.
\tag{13}
\]

Only \(I-sSP_0\) is inverted. The argument uses the nonnegative Neumann series and finite-dimensional Grönwall, not a semidefinite-order comparison. Initial finite propagators and both norms are bounded by their critical kernels, as before.

The signed energy envelope and the same trace count give

\[
\operatorname{Var}_{\kappa+\lambda d}
\left(\sum_{i,\alpha}d_{i\alpha}E_{i\alpha}\right)
\le\frac12\operatorname{Tr}(P_{|\lambda|}SP_{|\lambda|}S)
\le\frac{H^2}{2(1-|\lambda|r)^2}.
\tag{14}
\]

The trace is over endpoint copies and still contains exactly two copies of each crossing product. Integrating proves the uniform score bound

\[
\boxed{
\log\mu_\kappa(e^{\lambda X_d})
\le\frac{H^2\lambda^2}{4(1-|\lambda|r)},
\qquad |\lambda|r<1.
}
\tag{15}
\]

For an infinite score, first pass fixed finite support through canonical local convergence, then use its \(L^2\) truncations and Fatou. A finite head is bounded, while the tail has arbitrarily small \(H\) by (10). This proves all real exponential moments for each fixed score. Dominated differentiation gives its entire moment generating function; no zero-free assertion for that entire function is made.

## Inherited spatial third response

Here are the explicit constants for the new bundle multiplicity. For \(b\ge1\), put

\[
\rho_{m,b}=\frac1{8\sqrt m\,qb},
\qquad
L_{m,b}=\frac{13}{\rho_{m,b}}(8b^2)^{4/5},
\]

\[
C_{\rm tail}(m,b)
=\frac{4\sqrt5\,m^{3/2}L_{m,b}}{1-2^{-1/10}},
\qquad
C_3(m,b)=9m^2L_{m,b}+C_{\rm tail}(m,b).
\tag{16}
\]

Suppose a finite signed model is dominated by a positive reference \(J\) whose endpoint propagator is at most \(b h(i-k)\). There is no criticality assumption on this auxiliary reference. For a unit \(\ell^2\) coefficient direction \(w\), its aggregated absolute weights have norm at most \(\sqrt m\). The elementary kernel inequality

\[
h(i-l)h(k-l)\le h(i-k)[h(i-l)+h(k-l)]
\]

therefore yields the scalar positive-reference comparison

\[
M(s)\le b+4\sqrt m\,q\int_0^sM(u)^2du,
\qquad M(s)\le2b\quad(0\le s\le\rho_{m,b}).
\tag{17}
\]

The resulting real covariance envelope is \(\min\{1,8b^2h(i-k)^2\}\). Contracting it against \(w\) bounds the real score variance by \(8mb^2q^2\). Since
\(8mb^2q^2\rho_{m,b}^2=1/8\),
the centered characteristic-function denominator has real part at least \(15/16\) on the same complex disk. The existing finite complex-covariance bound by six and fourth-order centered differentiation formula thus apply with precisely this new radius. They prove, with
\(T(i\alpha,k\gamma,l\zeta)=\operatorname{cum}(E_{i\alpha},E_{k\gamma},E_{l\zeta})\),

\[
\left(\sum_{l,\zeta}|T(i\alpha,k\gamma,l\zeta)|^2\right)^{1/2}
\le L_{m,b}h(i-k)^{8/5}.
\tag{18}
\]

This use of the [signed third-response interpolation](signed-spatial-third-response.md#complex-covariance-and-differentiation) needs no disjointness of probe endpoints. Its normalized differentiation formula already permits repeated spin factors and repeated energy labels; the present statement additionally indexes all distinct source bonds of the bundle.

Fix \((i,\alpha)\) and an integer \(R_0\ge1\). On the positional annulus
\(R_0<\max\{|k-i|,|l-i|\}\le2R_0\),
symmetry permits either distant label to be chosen as \(k\). There are \(2R_0m\) such \((k,\gamma)\), and at most \(5R_0m\) allowed \((l,\zeta)\). Cauchy–Schwarz and (18) give

\[
\sum_{R_0<\max\{|k-i|,|l-i|\}\le2R_0}|T(i\alpha,k\gamma,l\zeta)|
\le4\sqrt5\,m^{3/2}L_{m,b}R_0^{-1/10}.
\tag{19}
\]

The sum on the left includes both type indices. Summing dyadic annuli, and bounding the \(9m^2\) central terms by \(L_{m,b}\), proves

\[
\sup_{i,\alpha}\sum_{k,\gamma,l,\zeta}|T(i\alpha,k\gamma,l\zeta)|
\le C_3(m,b).
\tag{20}
\]

The companion tail is \(C_{\rm tail}(m,b)R_0^{-1/10}\). These are finite-graph estimates; at an original critically dominated baseline they also pass by finite local moments and exhaustion to its canonical state.

## Expanding real interval and Gaussian limit

For the particular direction \(d\), the weighted scalar comparison improves (17) to

\[
G_{\beta_c+s|d|}(x_\alpha^u+iv,x_\gamma^w+kv)
\le\frac{B}{1-4B\mathfrak a(d)s}\,h(i-k),
\qquad 4B\mathfrak a(d)s<1.
\tag{21}
\]

This follows from the same kernel inequality, whose weighted convolution is now bounded by \(2\mathfrak a(d)h(i-k)\). Consequently every signed finite tilt in the interval of (6) is dominated by a positive reference with endpoint constant \(2B\). Applying (20), bounding one coefficient by \(\varepsilon\), and using \(2|d_Ad_B|\le d_A^2+d_B^2\) for the other two gives

\[
|\psi_d'''(\lambda)|
\le C_3(m,2B)\varepsilon R^2,
\qquad \psi_d(\lambda)=\log\mu_\kappa(e^{\lambda X_d}).
\tag{22}
\]

Its centered initial values prove (6). For infinite \(d\), finite truncations preserve the interval; (11) makes \(|\lambda|r\le1/4\) there, so (15) at twice the parameter supplies exponential uniform integrability even at its endpoints. The variance converges by the bounded covariance operator, and (6) follows for the actual limiting score.

For every integer \(L\ge1\), a near/far split gives

\[
\mathfrak a(d)
\le m\varepsilon[1+2\log(L+1)]
+\frac{\sqrt{2m}\,R}{\sqrt{L+1}}.
\tag{23}
\]

If \(d\ne0\), choose \(L=\lceil(R/\varepsilon)^2\rceil\). Since \(R\ge\varepsilon\) and \(m\ge1\),

\[
\mathfrak a(d)\le5m\varepsilon[1+\log(R/\varepsilon)].
\tag{24}
\]

Under (7), this tends to zero, so every fixed real parameter interval eventually lies in (6). The variance limit gives the Gaussian logarithmic moment there. Tightness follows from the variance bound; exponential uniform integrability identifies every subsequential law by that moment generating function. The same bounds at larger positive and negative parameters control every exponentially weighted polynomial. They also give local equicontinuity and convergence of the complex transforms on compact sets. This proves (8), including \(V=0\).

## Scope and review

The theorem is for a fixed finite bundle. It allows arbitrary deterministic critically dominated signed baselines and all diffuse real coefficient directions, including those increasing the magnitudes of some saturated couplings. It does not assert an extensive three-dimensional cumulant bound, a fourth derivative of line pressure, or a continuum displacement interpretation.

The subsequent [symmetric bundle response](../msg/symmetric-bundle-response.md) inherits the sharper logarithmic third-cumulant tail from a common finite positive reference. It controls the anchored sum of absolute third-tensor differences and gives a cubic Taylor remainder with an additional logarithmic Hölder factor. For the actual vector, odd symmetry removes the cubic term. This refinement still assumes no absolutely summable fourth row cumulant and constructs no infinite enhanced reference state.

The precise vector application and its exact normalization are recorded in [the bundle interface](../msg/vector-energy-bundle-interface.md). That application uses four bond types sharing the four plaquette spins; the copied-endpoint construction above explicitly covers this geometry. The independent [complete actual-file review](../msg/finite-bundle-response-review.md) passes equations (1)–(24), including the shared-endpoint matrix count, bundle constants, canonical exponential passage, and full complex limit. Its integer-annulus clarification is incorporated. A second independent geometry and constant check also passed. No previously completed proof or numerical test was rerun.
