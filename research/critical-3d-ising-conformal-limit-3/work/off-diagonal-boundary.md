# Off-diagonal control of an auxiliary zero exterior

Written 2026-10-12. This note compares the original free Ising law in a cube with the law induced by setting the auxiliary field on its entire exterior to zero. The latter has an exact signed quadratic correction supported on the boundary. Its leading diagonal term is constant on spin configurations and cancels. An inherited signed energy estimate then controls the complete normalizer and yields a total-variation error
\[
O_\beta\!\left(N\sqrt{\log(eN)}/\lambda^2\right)
\quad\text{if } C_\beta N/\lambda^2<1/2.
\tag{1}
\]
Here \(N\) is the cube radius and \(\lambda\) is the auxiliary representation parameter. The original coupling remains \(\beta=\beta_c\). No premise about \(A_c\), a scaling limit, or an anomalous exponent is used.

This pays a zero-record-to-free-law comparison, including bounded macroscopic magnetic source experiments. It does not compare the zero record with a typical exterior record. That separate gap in [the free-boundary route](free-boundary-response.md) remains.

## Exact spin law at zero exterior

Let \(I=\Lambda_N\) lie inside a larger finite free box \(\Lambda\), set \(S=\Lambda\setminus I\), and take
\[
B_\Lambda=\lambda\mathbf1+\beta A_\Lambda,\qquad \lambda>6\beta.
\tag{2}
\]
The fixed-model auxiliary lift used in [native instability](native-instability.md) has joint density proportional to
\[
\exp\{-\tfrac12\phi^TB_\Lambda^{-1}\phi+\sigma^T\phi\}\,d\phi.
\tag{3}
\]
Gaussian integration recovers the original Ising interaction, since its diagonal term is spin-independent.

Condition \(\phi_S=0\) through its continuous finite-dimensional density, sum the uncoupled spins on \(S\), and integrate \(\phi_I\). The resulting interior spin interaction is
\[
\tfrac12\sigma_I^T(B_{II}-D_{N,\Lambda})\sigma_I,\qquad
D_{N,\Lambda}
=B_{IS}B_{SS}^{-1}B_{SI}
=\beta^2 A_{IS}(\lambda\mathbf1+\beta A_{SS})^{-1}A_{SI}.
\tag{4}
\]
This is the exact Schur complement, with its full normalizer retained.

The Neumann series converges absolutely for \(\lambda>6\beta\). At fixed \(I\), increasing the outer free box gives an entrywise limit \(D_N\): terms for paths that reach the remote outer boundary lie in the geometric-series tail. Let \(Q_{N,\lambda}^0\) denote the resulting interior law. This finite-box prescription defines the zero exterior; no value is assigned to an unspecified version of conditional probability on an infinite-dimensional null event.

If \(P_N\) is the genuine free critical Ising law on \(I\), then
\[
\boxed{
\frac{dQ_{N,\lambda}^0}{dP_N}
=\frac{e^{F_{N,\lambda}}}{P_Ne^{F_{N,\lambda}}},
\qquad
F_{N,\lambda}
=-\sum_{x<y,\ x,y\in I}D_N(x,y)\sigma_x\sigma_y.}
\tag{5}
\]
The diagonal was removed using \(\sigma_x^2=1\). Every unordered distinct pair is counted once.

## Boundary cancellation and sign

Write \(\partial I\) for the inner vertex boundary and \(d_{\rm out}(x)\) for the number of neighbors of \(x\) outside \(I\). Each exterior site adjacent to an axis-aligned cube has exactly one neighbor in that cube. Thus
\[
A_{IS}A_{SI}=\operatorname{diag}(d_{\rm out}(x)).
\tag{6}
\]
In
\[
D_N=\frac{\beta^2}{\lambda}
\sum_{n\ge0}(-\beta/\lambda)^n A_{IS}A_{SS}^n A_{SI},
\tag{7}
\]
the \(n=0\) term is therefore diagonal. Define the genuine off-diagonal incident mass
\[
b(x)=\sum_{y\in I,\ y\ne x}|D_N(x,y)|.
\]
Then
\[
\boxed{
b(x)\le\frac{6\beta^3}{\lambda(\lambda-6\beta)}d_{\rm out}(x),
\qquad b(x)=0\quad(x\notin\partial I).}
\tag{8}
\]
Indeed \(A_{SI}\mathbf1\le\mathbf1\), each exterior adjacency row sums to at most six, and the initial row sums to \(d_{\rm out}(x)\). Sum this bound over \(n\ge1\). For \(\lambda\ge12\beta\), it is \(C_\beta\lambda^{-2}\) on the boundary, uniformly in the outer box.

Every path in a fixed entry of (7) has the parity of \(|x-y|_1\). Hence
\[
D_N(x,y)=(-1)^{|x-y|_1}|D_N(x,y)|.
\tag{9}
\]
The tilt strengthens opposite-parity pairs and adds negative same-parity couplings. No ferromagnetic ordering of \(Q_{N,\lambda}^0\) and \(P_N\) is asserted.

The geometry is essential: if \(S\) is only one plane and both half-spaces are retained in \(I\), then a removed vertex touches both retained sides. The matrix in (6) has off-diagonal entries, producing an \(O(\lambda^{-1})\) cross-half-space term. The estimate (8) does not apply to that different experiment.

## Signed energy bound with the complete normalizer

The [signed energy product theorem](../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md#theorem) explicitly allows arbitrary pair probes, zero couplings, mixed-sign reference interactions, and every finite graph. Its determinant consequence is proved in [spatial score concentration](../../critical-3d-ising-conformal-limit-defect/work/spatial-score-concentration.md). Keeping the incident mass, rather than its nearest-neighbor degree simplification, permits dense boundary pairs here.

Set \(d_{xy}=-D_N(x,y)\), \(a_{xy}=|d_{xy}|\), and let \(G_I\) be the actual free-cube two-point function. On labeled pair endpoints, put
\[
\mathsf P_{e\alpha,f\gamma}
=\sqrt{a_ea_f}\,G_I(x_e^\alpha,x_f^\gamma),
\qquad r=\|\mathsf P\|,\qquad H^2=\operatorname{Tr}\mathsf P^2.
\tag{10}
\]
Shared physical endpoints retain separate labels. For
\(\psi(s)=\log P_Ne^{sF_{N,\lambda}}\), the inherited comparison gives
\[
\boxed{\psi''(s)\le\frac{H^2}{2(1-|s|r)^2}\qquad(|s|r<1).}
\tag{11}
\]

The extension to nonlocal pairs uses precisely the same finite-graph proof. Add those pairs as edges with zero baseline coupling. Dominate \(J+s d\) by the positive graph \(J+|s|a\). The energy product theorem gives the two crossed propagator products in its covariance derivative, so the cooperative endpoint Riccati comparison applies. With \(S\) swapping the two labels of each pair, its explicit upper propagator is \(\mathsf P(\mathbf1-|s|S\mathsf P)^{-1}\). Since \(-\mathbf1\preceq S\preceq\mathbf1\), its squared trace is at most \(\operatorname{Tr}[\mathsf P^2(\mathbf1-|s|\mathsf P)^{-2}]\). The pair-covariance estimate contributes the factor one half in (11). No intermediate mixed-sign law is treated as ferromagnetic, and no changed partition function is dropped.

The nonzero eigenvalues of \(\mathsf P\) equal those of
\(\operatorname{diag}(\sqrt b)G_I\operatorname{diag}(\sqrt b)\), and
\[
H^2=\sum_{x,y\in\partial I}b(x)b(y)G_I(x,y)^2.
\tag{12}
\]
Domain monotonicity and the native infrared bound give \(G_I(x,y)\le C/(1+|x-y|)\). The boundary is a union of six two-dimensional lattice faces, so, uniformly in \(x\in\partial I\),
\[
\sum_{y\in\partial I}G_I(x,y)\le CN,\qquad
\sum_{y\in\partial I}G_I(x,y)^2\le C\log(eN).
\tag{13}
\]
Two-dimensional annular summation proves both estimates; edges and corners only cause bounded multiple counting. Equations (8), (12), and the Schur bound yield
\[
\boxed{
r\le C_\beta N/\lambda^2,\qquad
H^2\le C_\beta N^2\log(eN)/\lambda^4
\quad(\lambda\ge12\beta).}
\tag{14}
\]
Only the valid ambient infrared upper bound was used. No Dirichlet covariance upper bound has been inserted.

## Complete-law and source comparison

Write \(Q=Q_{N,\lambda}^0\), \(P=P_N\). Integration of (11) gives
\[
\boxed{
D(Q\Vert P),\ D(P\Vert Q)
\le\frac{H^2}{4(1-r)^2}\qquad(r<1).}
\tag{15}
\]
Indeed the two entropies are respectively
\(\int_0^1s\psi''(s)\,ds\) and \(\int_0^1(1-s)\psi''(s)\,ds\). Pinsker and (14) give (1).

For \(2r<1\), the second finite difference of \(\psi\) also gives
\[
\chi^2(Q\Vert P)
=e^{\psi(2)-2\psi(1)}-1
\le\exp\!\left\{\frac{H^2}{2(1-2r)^2}\right\}-1.
\tag{16}
\]
Its triangular integration weight has total mass one. The reverse direction follows in the same way from \(\psi(1)+\psi(-1)\). These formulas include the complete likelihood normalizers.

Let \(X_N\) be a fixed-dimensional vector of real spin sources in \(I\), whose absolute-coefficient envelopes have uniformly bounded variances under \(P_N\). The infrared sums verify this for classical bulk sources normalized by \(N^{-5/2}\), and smooth face sources normalized by \(N^{-3/2}\). Ordinary Ising pairing domination gives uniform exponential moments for bounded real source parameters.

When \(H\to0\) and \(r<1/4\), (16) and Cauchy–Schwarz therefore imply, uniformly on \(|t|\le T\),
\[
|Q_Ne^{t\cdot X_N}-P_Ne^{t\cdot X_N}|\le C_T H.
\tag{17}
\]
The same estimate holds after any fixed number of source derivatives: polynomial factors are paid by the same uniform exponential moments. Spin-flip symmetry makes both real magnetic normalizers at least one. Thus the complete spin laws tilted by the same source satisfy
\[
\boxed{
\sup_{|t|\le T}
\|Q_N^{\,t\cdot X_N}-P_N^{\,t\cdot X_N}\|_{\rm TV}
\le C_T H\longrightarrow0
\quad\text{if }\frac{\lambda_N^2}{N\sqrt{\log(eN)}}\longrightarrow\infty.}
\tag{18}
\]
The spin observable and its normalization are unchanged between the two experiments. This conclusion supplies no limit for the genuine free-domain covariance.

## Remaining rare-record gap

The signed estimate improves the deterministic action cost \(O(N^2/\lambda^2)\), which would require \(\lambda\gg N\). After retaining diagonal cancellation and controlling the actual normalizer, \(\lambda^2\gg N\sqrt{\log N}\) suffices.

Neither estimate pays the cost of replacing a typical exterior auxiliary record by zero. Increasing \(\lambda\) reveals the spins more accurately in a typical record; it does not make the zero record typical. Known compression of typical macroscopic boundary experiments therefore cannot simply be evaluated there. In particular, (18) does not transfer an original conditional Dirichlet Gaussian law to a free-domain Dirichlet covariance upper bound. The sign of \(A_c\), that boundary upper bound, and the non-Gaussian conformal target remain unresolved.
