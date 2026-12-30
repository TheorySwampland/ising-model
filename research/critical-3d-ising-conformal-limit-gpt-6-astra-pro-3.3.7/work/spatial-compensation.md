# Spatial spectrum of ordinary FK conditional covariance

Ising 3.3.7, batch 006. Author: `cluster_spatial006`. Baseline: `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`. Research date: 2026-10-09 UTC. The complete own ENTRY.md, input/problem.md and input/README.md, and the repository AGENTS.md were read. AGENTS2.md was not read. The complete original non-Gaussian conformal-limit problem remains open.

Status: analytic author manuscript; independent review pending. Existing published files are unchanged. All random clusters below have the **ordinary one-replica physical FK law** at the original Ising coupling.

## 1. Result and distinction from a cluster count

The new observable is the full conditional covariance of several spatial magnetization probes, rather than the ordered masses of one probe. Its spectrum measures the number of linearly independent spatial fluctuation directions remaining after the uncolored FK geometry is known.

For nonnegative, variance-one Ising sources
\[
 X_i=\sum_xu_i(x)\sigma_x,\qquad i=1,\ldots,m,
\]
let
\[
 U_{iC}=\sum_{x\in C}u_i(x),\qquad
 Q_{ij}=\sum_C U_{iC}U_{jC},\qquad
 \rho_{ij}=EX_iX_j=E_\phi Q_{ij}.
\tag{SC1}
\]
Thus \(Q\) is a positive semidefinite, entrywise nonnegative random Gram matrix; \(Q_{ii}=E(X_i^2\mid\omega)\). Its realization-wise spectrum is not the spectrum of \(EQ\).

**Finite spectral theorem.** If
\[
 B:=\sum_{i<j}\rho_{ij}\le m/8,\qquad m\ge80,
\tag{SC2}
\]
then the ordinary FK geometry has probability at least \(3/4\) of satisfying simultaneously
\[
 \boxed{\quad
 \operatorname{tr}Q\ge m/2,\qquad
 \operatorname{tr}(Q^2)\le32m.
 \quad}
\tag{SC3}
\]
On this same event, if \(\lambda_1\ge\cdots\ge\lambda_m\ge0\) are its eigenvalues,
\[
 \boxed{\quad
 \#\{j:\lambda_j\ge1/4\}\ge m/512,
 \qquad
 \sum_{j>k}\lambda_j\ge m/4
 \quad(0\le k\le m/512).
 \quad}
\tag{SC4}
\]
Integer rounding in the count is interpreted in the usual way. The second conclusion bounds every geometry-dependent rank-\(k\) **linear** compression of the entire vector \(X=(X_i)\), even if it uses arbitrary linear combinations of all physical colors. It is stronger in this respect than retaining \(k\) physical clusters. It makes no claim about arbitrary nonlinear encodings or about rank-\(k\) compression of a single scalar source.

**Original-model realization.** There is a fixed constant \(A<\infty\) such that, for each integer \(\ell\ge5\), \(m=\ell^3\), and every real \(N\ge A m\), \(m\) positive unit-variance Gaussian probes can be constructed in the prescribed critical free state so that (SC2) holds. They all lie under one fixed multiple \(K_m\) of the original Gaussian source
\[
 a_N(x)=V_N^{-1/2}e^{-|x|^2/(2N^2)},\qquad
 V_N=E\left(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\right)^2.
\tag{SC5}
\]
One may take \(K_m\le C m^4\), uniformly in \(N\), for the **sum** of the normalized probes. This envelope estimate is deliberately not optimized. Consequently (SC3)–(SC4) apply to actual original-model spatial probes at every such real scale. In particular the number of tested directions may grow proportionally to \(N\).

The proof also gives a squared-correlation bound for the spatial random conditional variance:
\[
 \boxed{\qquad
 0\le\operatorname{Cov}_\phi(Q_{ii},Q_{jj})
 \le2\rho_{ij}^{\,2}.
 \qquad}
\tag{SC6}
\]
For width-\(n\) Gaussian probes translated through a cube of radius \(R\ge n\ge1\), their mean conditional variance therefore obeys
\[
 \boxed{\qquad
 \left\|\frac1{|\Lambda_R|}\sum_{z\in\Lambda_R}Q_n(z)-1\right\|_2
 \le C n/R .
 \qquad}
\tag{SC7}
\]
Here every \(Q_n(z)\) is normalized by the common width-\(n\) spin variance. A shared nonconstant random multiplicative variance factor cannot approximate two such probes whose separation divided by \(n\) tends to infinity; Section 6 gives the quantitative statement.

Neither spectral nondegeneracy nor (SC7) decides the single-source fourth-order balance
\[
 D_N=2E\sum_C W_C^4-3\operatorname{Var}_\phi\sum_CW_C^2.
\tag{SC8}
\]
The new constraints locate two types of geometry that a proposed compensation mechanism must respect: many independent spatial directions, and absence of a fluctuating variance factor common to widely separated probes. Spatially varying infinite-cluster compensation remains possible under the present bounds.

## 2. Input and the finite covariance bound

The own [cluster-compensation.md](cluster-compensation.md), read completely, supplies the approved fixed-source Edwards–Sokal passage, the positive-source fourth-moment bound, and its all-real Gaussian spatial decorrelation (CC13). The complete [cluster-flow.md](cluster-flow.md) supplies the retained Wick inequality, Gaussian normalization estimates, and the distinction between local-pair concentration and a small local-pair mean.

First work on any finite free zero-field Ising graph with nonnegative pair couplings. Conditional fair coloring gives
\[
 X_i=\sum_CU_{iC}\varepsilon_C,
 \qquad
 T_{ijkl}=\sum_CU_{iC}U_{jC}U_{kC}U_{lC}.
\tag{SC9}
\]
The exact conditional fourth moments are
\[
 \begin{aligned}
 E(X_i^2X_j^2\mid\omega)
 &=Q_{ii}Q_{jj}+2Q_{ij}^2-2T_{iijj},\\
 E(X_i^3X_j\mid\omega)
 &=3Q_{ii}Q_{ij}-2T_{iiij}.
 \end{aligned}
\tag{SC10}
\]
All weights \(U_{iC}\) are nonnegative. Since
\[
 Q_{ij}^2-T_{iijj}
 =\sum_{C\ne D}U_{iC}U_{jC}U_{iD}U_{jD}\ge0,
\tag{SC11}
\]
the first identity in (SC10) is at least \(Q_{ii}Q_{jj}\). The ordinary four-spin Lebowitz inequality, contracted with the positive sources, gives
\[
 EX_i^2X_j^2\le1+2\rho_{ij}^2.
\tag{SC12}
\]
Together, these imply the upper bound in (SC6).

For its lower bound, \(Q_{ii}\) is increasing under edge opening: joining two physical clusters adds twice the product of their nonnegative \(u_i\)-masses. The ordinary \(q=2\) FK measure is positively associated, so
\(\operatorname{Cov}(Q_{ii},Q_{jj})\ge0\).
The precise classical input is the FKG theorem on the finite Boolean edge lattice. Its lattice condition holds because the component count is supermodular, while the Bernoulli edge factors are modular. This also covers zero couplings by continuity. The primary theorem and its complete proof, and the random-cluster specialization, were read as recorded in Section 9.

Subtracting the three products of unconditional covariances from (SC10) yields
\[
 \kappa_4(X_i,X_i,X_j,X_j)
 =\operatorname{Cov}(Q_{ii},Q_{jj})
   +2\operatorname{Var}(Q_{ij})-2ET_{iijj}\le0.
\tag{SC13}
\]
Using the nonnegative covariance just established gives
\[
 \operatorname{Var}(Q_{ij})\le ET_{iijj}.
\tag{SC14}
\]
Further, \(Q_{ii}Q_{ij}\ge T_{iiij}\) implies that the second expression in (SC10) is at least \(T_{iiij}\). The mixed Wick bound is
\(EX_i^3X_j\le3\rho_{ij}\). Thus
\[
 ET_{iiij}\le3\rho_{ij},\qquad
 ET_{ijjj}\le3\rho_{ij}.
\]
Cauchy–Schwarz on FK probability times cluster counting measure proves
\[
 \boxed{\qquad
 ET_{iijj}\le3\rho_{ij},\quad
 \operatorname{Var}(Q_{ij})\le3\rho_{ij},\quad
 EQ_{ij}^2\le\rho_{ij}^2+3\rho_{ij}.
 \qquad}
\tag{SC15}
\]
The one-cluster mixed bound and the combined covariance expression in (SC13) are already in the fully read peer manuscript CT27–CT28. Their role here is explicitly attributed; the new use isolates the off-diagonal variance by FK association, combines it with the stronger diagonal square-correlation bound, and passes to the quenched spectrum. No new proof of the peer's polynomial mass remainder is claimed.

For \(i=j\), conditional Jensen and the positive-source Wick bound give
\[
 EQ_{ii}=1,\qquad EQ_{ii}^2\le EX_i^4\le3,
 \qquad\operatorname{Var}(Q_{ii})\le2.
\tag{SC16}
\]

## 3. Trace concentration and the realization-wise spectrum

Let \(T=\operatorname{tr}Q\) and \(F=\operatorname{tr}(Q^2)\). From (SC6), (SC15), and (SC16),
\[
 \begin{aligned}
 ET&=m,\\
 \operatorname{Var}T
 &\le2m+4\sum_{i<j}\rho_{ij}^2,\\
 EF
 &\le3m+2\sum_{i<j}(\rho_{ij}^2+3\rho_{ij}).
 \end{aligned}
\tag{SC17}
\]
Every \(0\le\rho_{ij}\le1\), by positivity and Cauchy–Schwarz. Under (SC2),
\[
 \operatorname{Var}T\le\tfrac52m,\qquad EF\le4m.
\tag{SC18}
\]
Chebyshev and Markov give
\[
 P(T<m/2)\le10/m,\qquad P(F>32m)\le1/8.
\tag{SC19}
\]
Their union has probability at most \(1/4\) for \(m\ge80\), proving (SC3).

All following estimates are pointwise on that single event. The eigenvalues below \(1/4\) have total sum at most \(m/4\). Thus the sum of those at least \(1/4\) is at least \(m/4\). If there are \(r\) of them, Cauchy–Schwarz gives
\[
 (m/4)^2\le r\sum_j\lambda_j^2\le32rm,
\]
so \(r\ge m/512\). Also, for every integer \(0\le k\le m\),
\[
 \sum_{j>k}\lambda_j
 \ge T-\sqrt{kF}
 \ge m/2-\sqrt{32km}.
\tag{SC20}
\]
For \(k\le m/512\), this is at least \(m/4\). This proves (SC4).

There is no eigenvalue concentration assertion for \(Q-EQ\) here, and no inference from the ordinary rank of \(EQ\). The lower spectral count follows from two controlled realization-wise traces.

### Conditional linear compression

For each geometry, let \(U:\ell^2(\{C\})\to\mathbb R^m\) have columns \(U_{\cdot C}\), so \(UU^T=Q\). It is Hilbert–Schmidt. Let \(M\) be any geometry-measurable Hilbert–Schmidt map of rank at most \(k\), and construct a competing vector \(Z=M\varepsilon\) from the same fair colors. Then
\[
 E(\|X-Z\|^2\mid\omega)=\|U-M\|_{\mathrm{HS}}^2
 \ge\sum_{j>k}\lambda_j(Q).
\tag{SC21}
\]
To see the last bound directly, project onto the image of \(M\). The orthogonal complement of that image sees exactly the corresponding part of \(U\). If its image projection is \(P\), then
\[
 \|U-M\|_{\mathrm{HS}}^2
 \ge\|(I-P)U\|_{\mathrm{HS}}^2
 =\operatorname{tr}Q-\operatorname{tr}(PQ)
 \ge\operatorname{tr}Q-\sum_{j\le k}\lambda_j(Q).
\]
The final step follows by expanding \(P\) in an eigenbasis of \(Q\): its diagonal lies in \([0,1]\) and sums to at most \(k\).

Consequently every such compression has conditional error at least \(m/4\) on the common event (SC3), and unconditional error at least \(3m/16\), if \(k\le m/512\). The matrix \(M\) may depend on the whole geometry and need not retain physical columns. Dependence on the realized color signs is excluded: the claim concerns linear color factors conditioned on geometry. A scalar magnetization by itself can always be kept as one linear factor, so (SC21) must not be misreported as a scalar-source rank lower bound.

## 4. All-real Gaussian packing in the original three-dimensional model

The reviewed spatial result CC13 gives a fixed \(C_0<\infty\) such that normalized width-\(n\) Gaussian probes at integer centers obey
\[
 0\le\rho_n(z)\le\frac{C_0}{L},
 \quad |z|_\infty\ge Ln,\quad L\ge12,\quad n\ge1.
\tag{SC22}
\]
Indeed \(L e^{-L^2/32}\le1\) for \(L\ge12\), so its exponential term is absorbed into \(C_0/L\). This is an inherited all-real theorem using MMS and sliding infrared comparison in the exact critical state; no new exponent or selected scale set is introduced.

Fix an integer \(\ell\ge5\), set \(m=\ell^3\), and choose
\[
 d_0\ge\max\{12,52C_0\},\qquad D=d_0\ell^2.
\tag{SC23}
\]
Let \(M\) be the smallest dyadic integer at least \(4\sqrt3\ell(D+1)\). Then
\[
 M<8\sqrt3\ell(D+1)
 \le A m,\qquad A:=8\sqrt3(d_0+1).
\tag{SC24}
\]
For any real \(N\ge A m\), put \(n=N/M\ge1\) and \(q=\lceil Dn\rceil\). Index the probes by \(j\in\{0,\ldots,\ell-1\}^3\), and choose the integer centers
\[
 z_j=q\left(j-\left\lfloor\frac{\ell-1}{2}\right\rfloor(1,1,1)\right),
 \qquad
 u_j(x)=V_n^{-1/2}e^{-|x-z_j|^2/(2n^2)}.
\tag{SC25}
\]
Their variances are exactly one by integer translation invariance; \(n,N\) remain real. For two grid sites at lattice-grid distance \(h\), their center separation is \(qh\ge Dnh\). Hence
\[
 \rho_{ij}\le C_0/(Dh).
\]
The full cubic shell of radius \(h\) contains \(24h^2+2\) sites, giving
\[
 \sum_{j\ne i}\frac1{|i-j|_\infty}
 \le\sum_{h=1}^{\ell-1}\frac{24h^2+2}{h}
 \le13\ell^2.
\tag{SC26}
\]
Therefore
\[
 B\le\frac{13C_0}{2D}m\ell^2
 =\frac{13C_0}{2d_0}m\le m/8.
\tag{SC27}
\]
This proves the required spatial realization of (SC2).

The same probes are controlled by the original positive Gaussian envelope. Their centers satisfy
\[
 |z_j|_2\le\frac{\sqrt3}{2}\ell(D+1)n\le N/8.
\]
Since \(M\ge2\), square completion gives
\[
 \sup_x\frac{e^{-|x-z_j|^2/(2n^2)}}{e^{-|x|^2/(2N^2)}}
 \le\exp\!\left(\frac{|z_j|^2}{2(N^2-n^2)}\right)
 \le e^{1/6}.
\tag{SC28}
\]
The approved Gaussian covariance estimates give \(V_N/V_n\le C M^6\) for dyadic \(M\). They use \(V_s\asymp s^3\Xi(s)\) and \(\Xi(2s)\le8\Xi(s)\), so are uniform for these real widths. Thus each \(u_j\le C M^3a_N\), and
\[
 \sum_{j=1}^m u_j\le K_m a_N,
 \qquad K_m\le C mM^3\le C A^3m^4.
\tag{SC29}
\]
For each fixed \(m\), this is one finite constant at all allowed \(N\). Its growth is explicit, and no uniform constant in \(m\) is asserted.

The packed probes vary continuously in their width and may jump in their integer center when \(N\) varies. Both estimates are uniform in those centers and widths; the assertion is for every real \(N\), not convergence of a single continuously parameterized test shape. These probes are auxiliary observables. They do not change the original Gaussian source or the target problem's fixed Schwartz tests.

## 5. Exterior energy of physical spatial profiles

For \(1\le s\le m\), define the nonnegative collective exterior energy
\[
 \mathcal W_s(U)=
 \sum_{\substack{I\subset\{1,\ldots,m\}\\|I|=s}}
 \sum_{C_1<\cdots<C_s}
 \det(U_{i,C_j})_{i\in I,\,1\le j\le s}^{\,2}.
\tag{SC30}
\]
A fixed measurable enumeration orders the clusters; the quantity does not depend on that order. Cauchy–Binet gives
\[
 \mathcal W_s(U)=\sum_{|I|=s}\det Q_{I,I}
 =e_s(\lambda_1,\ldots,\lambda_m),
\tag{SC31}
\]
where \(e_s\) is the elementary symmetric polynomial. For countably many columns, first truncate the columns. The covariance matrices converge in finite-dimensional trace norm because \(\sum_C\|U_{\cdot C}\|^2<\infty\). Every squared determinant summand is nonnegative, so monotone convergence on the right-hand column sum yields the same identity.

Let \(r=\lfloor m/512\rfloor\). On the event (SC3), for every \(1\le s\le r\),
\[
 \boxed{\qquad
 \mathcal W_s(U)\ge4^{-s}\binom rs,
 \qquad
 E\mathcal W_s(U)\ge\tfrac34\,4^{-s}\binom rs.
 \qquad}
\tag{SC32}
\]
The first inequality uses the \(r\) eigenvalues at least \(1/4\); the expectation follows because the same event has probability at least \(3/4\). All relevant moments are finite: \(Q_{ii}^s\) is bounded in expectation by the positive-source \(2s\)-moment, and \(e_s(Q)\le(\operatorname{tr}Q)^s/s!\).

For two prescribed unit-variance positive probes there is also a direct bound,
\[
 \begin{aligned}
 E\sum_{C<D}(U_{1C}U_{2D}-U_{1D}U_{2C})^2
 &=E\det Q\\
 &\ge1-\rho_{12}^2-3\rho_{12}.
 \end{aligned}
\tag{SC33}
\]
Indeed \(EQ_{11}Q_{22}\ge1\) by association and \(EQ_{12}^2\le\rho_{12}^2+3\rho_{12}\) by (SC15). This illustrates the spatial content: the profile columns cannot all be nearly collinear in the collective quadratic sense when the two annealed probes are weakly correlated.

Neither (SC32) nor (SC33) selects a deterministic cluster tuple, bounds an individual cluster mass below, or bounds the number of contributing small tuples. Many small clusters may carry the entire exterior energy. The statement is about their aggregate spatial profile, precisely as written.

## 6. Spatial averaging and a common-variance obstruction

For every real \(n\ge1\) and integer \(z\), define
\[
 X_n(z)=V_n^{-1/2}\sum_xe^{-|x-z|^2/(2n^2)}\sigma_x,
 \qquad Q_n(z)=E(X_n(z)^2\mid\omega).
\tag{SC34}
\]
FK translation invariance, (SC6), and (SC22) imply
\[
 0\le\operatorname{Cov}(Q_n(z),Q_n(z'))
 \le C\min\left\{1,\frac{n^2}{|z-z'|_\infty^2}\right\},
\tag{SC35}
\]
with the value at \(z=z'\) bounded by \(2\). The short-separation constant absorbs the region \(0<|z-z'|_\infty<12n\).

For \(\Lambda_R=\{z\in\mathbb Z^3:|z|_\infty\le R\}\), real \(R\ge n\ge1\),
\[
 \begin{aligned}
 \operatorname{Var}\left(|\Lambda_R|^{-1}\sum_{z\in\Lambda_R}Q_n(z)\right)
 &\le \frac C{|\Lambda_R|}
 \sum_{|h|_\infty\le2R}
       \min\{1,n^2/|h|_\infty^2\}\\
 &\le \frac{C(n^3+n^2R)}{R^3}
 \le C(n/R)^2.
 \end{aligned}
\tag{SC36}
\]
The shell count \(24h^2+2\) proves the second step; the zero summand is read as \(1\). Since \(EQ_n(z)=1\), this proves (SC7). The means of these local conditional variances are therefore deterministic after a widely spread spatial average. This is a different statistic from \(S_{2,N}\) of a single width-\(N\) source: cross terms between distant subregions are not included in that average.

Here is an explicit common-factor consequence. Let \(Q_1,Q_2\) be two conditional variances from positive unit-variance probes with covariance \(\rho\). Let \(Z\in L^2(\phi)\), and suppose
\(\|Q_i-Z\|_2\le\epsilon\) for \(i=1,2\). Then
\[
 \boxed{\qquad
 \operatorname{Var}Z
 \le2\rho^2+2\sqrt2\,\epsilon+\epsilon^2.
 \qquad}
\tag{SC37}
\]
Indeed centering contracts \(L^2\), \(\|Q_i-EQ_i\|_2\le\sqrt2\), and \(\|Z-EZ\|_2\le\sqrt2+\epsilon\). Expanding the difference of \(\operatorname{Var}Z\) and \(\operatorname{Cov}(Q_1,Q_2)\) and applying Cauchy–Schwarz bounds its absolute value by \(\epsilon(\sqrt2+\epsilon)+\sqrt2\epsilon\). Now use (SC6).

In particular, if the probe separation divided by their common width tends to infinity and the two approximation errors tend to zero, any such shared factor has variance tending to zero. This excludes a nonconstant global random conditional-variance multiplier, even if it is distributed among infinitely many colors. It does not force \(\operatorname{Var}S_{2,N}\to0\) for one growing global probe, and it does not exclude a spatially varying random covariance kernel.

## 7. Infinite-state passage and quantifier boundary

The original Gaussian probes have finite \(\ell^1\) norm at each fixed width and center. Source truncation changes every covariance entry and every physical profile column sum by a deterministic bound tending to zero; for example a missing total mass \(\delta_i\) changes a diagonal covariance by at most \(2\|u_i\|_1\delta_i\). Thus the finite-source identities, covariance inequalities and spectral estimates pass through the approved ordinary Edwards–Sokal coupling to the prescribed infinite critical free state.

For a finite family and a fixed scale, \(Q\) is a finite matrix with bounded entries under that fixed-source deterministic bound. Its traces, eigenvalues, and finite exterior polynomials therefore pass continuously. The inequalities used to establish (SC18) are moment statements; applying (SC19) after that passage proves the probability statement directly in the infinite state, without relying on continuity of an event boundary. The source limit is completed before \(m,N\) vary under the uniform construction.

The same argument applies to every finite translated family used in (SC36). All \(n,R,N\) may be real. The result supplies no random-distribution scaling limit, no pure-power normalization, no field convergence uniformly over a growing family, and no finite-free-box depth estimate for the Gaussian construction. The finite spectral theorem is valid on every finite graph whenever its **actual normalized** probe covariances satisfy (SC2); the all-real spatial realization asserted here uses the specified infinite state.

## 8. Failure record and remaining relative estimate

The first candidate was a growing-rank lower bound for ordered physical-cluster tail mass. During the investigation, the current peer manuscript `cluster-tensor.md` was found to prove the stronger unconditional bound \(r_k\ge c_f k^{-4}\), uniformly for fixed positive compact smooth sources at real \(N\ge B_fk\), including deep finite free boxes. Its full proof and its separate nonauthor review were read. That candidate was stopped as a new result. The present work does not relabel or republish its tail theorem.

The retained change of object is the **quenched spectrum** of several spatial covariance directions. A best rank-\(k\) linear approximation may mix all physical colors and need not select physical columns, so the approximation class in (SC21) differs from the peer's discarded-cluster mass. The exterior identity (SC31) retains the actual spatial shape information that a scalar tail statistic forgets.

Two elementary failures delimit the argument:

1. The determinant of the annealed covariance cannot replace the expected quenched determinant. For the two-spin edge with \(t=\tanh J\in(0,1)\), use the two individual spins as probes. In ordinary FK, the edge indicator \(I\) is Bernoulli \(t\) and
   \(Q=\left(\begin{smallmatrix}1&I\\I&1\end{smallmatrix}\right)\).
   Hence \(E\det Q=1-t<1-t^2=\det(EQ)\). Full annealed rank can coexist with a rank-one geometry.
2. The separate FK covariance sign cannot be applied to arbitrary signed source bases. On the same edge, the raw sources \(\sigma_1+\sigma_2\) and \(\sigma_1-\sigma_2\) have conditional variances \(2(1+I)\) and \(2(1-I)\), whose covariance is \(-4t(1-t)<0\). Their normalized version has covariance \(-t/(1+t)\). The spectral theorem starts with a positive basis; its later signed linear combinations are justified by that fixed Gram matrix, not by a false signed-source FKG statement.

No old finite graph scan or mean-field/tree calibration was rerun. One new [exact dictionary checker](../check/spatial_compensation.py) independently enumerates the six-cycle at two declared rational values of \(\tanh J\), verifies the two-source covariance bounds, conditional fourth identity, trace bounds and the two- and three-fold Cauchy–Binet identities, and checks the two-spin failure formulas. The [stored result](../check/spatial_compensation.json) records one run with rational arithmetic only. These checks concern the finite dictionary; the all-real analytic estimate is proved above.

The original scalar deficit still requires a strict relative estimate in (SC8). Neither a lower bound on the number of covariance directions nor the exclusion of a shared scalar factor bounds the spatially varying covariance fluctuation by a strict fraction of the one-cluster fourth mass. A viable continuation must control that relative term in the ordinary original-model law. The result does sharpen the admissible compensation mechanism: it cannot consist of finitely many linear spatial factors at all tested resolutions, or of one nonconstant variance multiplier shared by widely separated probes.

## 9. Source and verification record

- Own `cluster-compensation.md`: complete author read; batch-005 approved source interface CC1–CC19, fixed-source passage and spatial hypotheses retained. Own `cluster-flow.md`: complete author read; Wick, Gaussian normalization and concentration scopes checked. Their published proofs were not rerun or altered.
- Peer Ising 3.3.9, [cluster-tensor.md](https://github.com/TheorySwampland/ising-model/blob/4c5ab3950fe35f0e3679c61fe2e936183966ab2c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/cluster-tensor.md), blob `c46394a5e6eb8caabb447512cee2a50e268081a2`: complete text read, including CT1–CT33 and scope. The finite mixed-tensor identities CT27–CT28 were independently reconstructed in Section 2 and are attributed there. The packed-grid shell idea and the existing growing-rank theorem determined the candidate change. This manuscript does not adopt the peer's separate boundary theorem or CT33 root-mass interface as premises.
- Peer [review-cluster-tensor.md](https://github.com/TheorySwampland/ising-model/blob/4c5ab3950fe35f0e3679c61fe2e936183966ab2c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-cluster-tensor.md), blob `43cb141d008a1136d9d5c395686164e2a894ff88`: complete text read; it reports PASS for CT1–CT32, with its stated inherited spatial interface and exact normalization boundary. An initial fetch of the reversed filename `cluster-tensor-review.md` returned 404; no proof was inferred from that failed fetch.
- C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation inequalities on some partially ordered sets*, Commun. Math. Phys. **22** (1971), 89–103, DOI [10.1007/BF01651330](https://doi.org/10.1007/BF01651330), [primary article scan](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). The complete Proposition 1 statement and induction proof, including its auxiliary lattice lemma, pp. 91–93, were read. The random-cluster specialization pp. 100–102, including the component-count condition and (3.29), was read. The finite \(q=2\) increasing-observable covariance is the only imported conclusion from this source.
- The primary spatial theorem remains Aizenman–Duminil-Copin, arXiv:1912.07973v4, in the exact dimension-three scope already fully reconstructed and reviewed in the own batch-005 spatial note. No new full reading of that paper is claimed in this branch; (SC22) invokes the approved own result with its proof and hypotheses just checked.

Author self-check: every factor in (SC10), (SC15), (SC17)–(SC20), the shell constant \(13\), the construction \(M\le A m\), the conditional compression class, and the distinction between single-source and simultaneous-vector approximation were reconstructed. Independent nonauthor review remains required before canonical adoption. The complete non-Gaussian conformal-limit target remains open.
