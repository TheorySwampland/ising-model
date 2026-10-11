# Coulomb capacity and decorated native paths

Date: 2026-10-12. Batch baseline: \(\texttt{56b43ac6}\). The [entry](../ENTRY.md) was reread in full. Work in the conditional branch \(A_c>0\) of [the native momentum theorem](native-momentum-response.md). In this branch the actual critical covariance satisfies \(G(x)\sim A_c/|x|_2\) uniformly at infinity, and [the classical field theorem](classical-field-limit.md) gives a Gaussian limit. The question is whether the original native component must nevertheless have capacity of order the source scale.

This note proves a precise obstruction to several proposed geometric inferences. A completely filled submacroscopic tube around a short path can still have vanishing normalized Coulomb capacity. In particular, there are legal native parity components with marked separation \(N\), \(N^2\) vertices, and intrinsic path length \(N^2\), whose actual capacity is only of order \(N/\log N\). These are positive but very rare native records, not a claimed typical geometry or a counterexample to a probabilistic native-capacity theorem.

## Actual capacity in the positive-amplitude branch

Since every fixed critical two-point function is positive, the uniform Coulomb asymptotic implies constants \(0<c<C<\infty\) such that

\[
 \frac{c}{1+|x|_1}\le G(x)\le\frac{C}{1+|x|_1}
 \qquad(x\in\mathbb Z^3).
 \tag{1}
\]

The constants may depend on the actual \(A_c>0\). Define the nonnegative capacity of a finite set \(T\) using this unchanged lattice covariance:

\[
 \operatorname{cap}_G(T)
 =\left[\inf_{\substack{\nu\ge0\\\sum_{x\in T}\nu(x)=1}}
       \sum_{x,y\in T}\nu(x)G(x-y)\nu(y)\right]^{-1},
 \qquad \operatorname{cap}_G(\varnothing)=0.
 \tag{2}
\]

This is the same actual-covariance capacity used in the inherited [native path-capacity theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md). No random-walk Green function replaces \(G\).

For the original smooth positive source \(M_N=\sum_xf(x/N)\sigma_x\), write
\[
 V_N=EM_N^2,\qquad F_N(x)=E(M_N\sigma_x),\qquad
 \delta_N=-\kappa_4(M_N)/(2V_N^2).
 \tag{3}
\]
Under (1), \(V_N\asymp_fN^5\), \(\sup_xF_N(x)\le C_fN^2\), and \(F_N(x)\ge c_fN^2\) on a fixed inner positive plateau \(U_N\). The inherited native-capacity inequality consequently gives

\[
 E_{Q_{w_N}}\operatorname{cap}_G(S\cap U_N)
 \le C_f\delta_NN=o(N)
 \quad\text{on the Gaussian branch}.
 \tag{4}
\]

Indeed its weighted capacity satisfies
\(\operatorname{Cap}_G(F_N;S\cap U_N)\ge c_fN^4\operatorname{cap}_G(S\cap U_N)\), while the inherited bound is
\(E\operatorname{Cap}_G(F_N;S)\le4\delta_NV_N\).
Thus an order-\(N\) lower capacity with fixed positive native probability would contradict the branch. Equation (4) itself is an upper restriction supplied by Gaussianity, not the missing geometric lower bound.

## Capacity of a decorated path

Let \(\gamma=(\gamma_0,\ldots,\gamma_L)\) be any nearest-neighbor lattice path, allowing repetitions, and set

\[
 T_r(\gamma)=\{x:\operatorname{dist}_\infty(x,\gamma)\le r\},
 \qquad r\ge0,\qquad a=r+1.
 \tag{5}
\]

There is a constant depending only on (1) such that

\[
 \boxed{\displaystyle
 \operatorname{cap}_G(T_r(\gamma))
 \le C\frac{L+a}{1+\log(1+L/a)}.}
 \tag{6}
\]

The path need not be monotone or prescribed in advance. In particular the estimate applies pathwise to a skeleton selected from an observed native record.

For each \(x\in T_r(\gamma)\), choose one nearest path index \(i(x)\in\{0,\ldots,L\}\). Since the segment of the path between two indices has its actual length,

\[
 |x-y|_1\le |i(x)-i(y)|+6r.
 \tag{7}
\]

For an arbitrary probability charge \(\nu\) on the tube, push it to the index distribution \(p\). If \(I,J\) are independent with law \(p\), (1) gives

\[
 \nu G\nu\ge c E\frac1{a+|I-J|}.
 \tag{8}
\]

Here the pushforward retains all multiplicities; no uniformity of the charge or path is assumed. For \(a\le s\le L\), partition the index interval into at most \(C(L+a)/s\) consecutive bins of length at most \(s\). Cauchy–Schwarz for their masses gives

\[
 P(|I-J|\le s)\ge c\,\frac{s}{L+a}.
 \tag{9}
\]

The exact layer-cake identity, with \(D=|I-J|\le L\), is

\[
 E\frac1{a+D}
 =\frac1{a+L}+\int_0^L
       \frac{P(D\le s)}{(a+s)^2}\,ds.
 \tag{10}
\]

Use (9) for \(s\ge a\) and retain the first term. This yields
\[
 E\frac1{a+D}\ge
 c\frac{1+\log(1+L/a)}{L+a}.
 \tag{11}
\]
When \(L<a\), the first term alone gives (11), with a changed absolute constant. Equations (8)–(11), valid for every charge, prove (6).

### Matching size for a monotone filled tube

If \(\gamma\) is coordinate-monotone and \(1\le r\le L\), then

\[
 \boxed{\displaystyle
 \operatorname{cap}_G(T_r(\gamma))
 \asymp\frac{L}{1+\log(L/r)}.}
 \tag{12}
\]

Only the lower direction remains to prove. Choose \(I\) uniformly from \(\{0,\ldots,L\}\) and \(Z\) uniformly from \(\Lambda_r\), independently, and use the trial charge
\(\nu=\mathcal L(\gamma_I+Z)\).
The difference \(Z-Z'\) has maximum point mass at most \(C(r+1)^{-3}\). The Coulomb upper bound and a lattice ball sum therefore give, uniformly in a translation \(y\),

\[
 E\,G(y+Z-Z')\le C/(r+1).
 \tag{13}
\]

For \(|i-j|>12r\), coordinate monotonicity also gives
\(|\gamma_i-\gamma_j|_1=|i-j|\), so the bounded shifts imply
\[
 E\,G(\gamma_i-\gamma_j+Z-Z')
 \le C/(1+|i-j|).
 \tag{14}
\]
Summing (13) over the \(O((L+1)(r+1))\) near-index pairs and (14) over the remaining pairs proves
\[
 \nu G\nu\le
 C\frac{1+\log(L/r)}{L}.
 \tag{15}
\]
This trial charge proves the lower capacity in (12). The upper direction is (6).

For \(L\asymp N\), every native set \(S\subseteq T_r(\gamma)\) therefore has the weighted-capacity upper bound

\[
 \frac{\operatorname{Cap}_G(F_N;S)}{V_N}
 \le\frac{C_f}{1+\log(N/(r+1))}
 \qquad(r+1\le N).
 \tag{16}
\]

This follows from \(\sup F_N^2/V_N\le C_f/N\), capacity monotonicity, and (6). Filling the whole tube with loops and branches cannot improve this estimate. A fixed power radius \(r=N^\alpha\), \(\alpha<1\), leaves an \(O(1/\log N)\) certificate; radius \(N/(\log N)^b\) leaves \(O(1/\log\log N)\). These are upper bounds on this capacity certificate, not upper bounds on the actual intersection probability.

## A necessary mass scale is still insufficient

Every finite connected set \(S\) of \(m\ge1\) lattice vertices has

\[
 \boxed{\displaystyle
 \operatorname{cap}_G(S)\le
 C\frac{m}{\log(2+m)}.}
 \tag{17}
\]

Take a spanning tree of its induced connected graph and a depth-first traversal of length at most \(2(m-1)\). Its radius-zero path neighborhood contains \(S\); apply (6) with \(r=0\). Thus an order-\(N\) capacity requires at least order \(N\log N\) native vertices. This is a necessary condition, not a converse.

The failure of the converse remains strong even when intrinsic path length is also specified. Let \(n\) be odd and let \(m\) be even with \(m\asymp\sqrt n\). Define the rectangular cylinder

\[
 S_{n,m}=\{0,\ldots,n\}\times\{0,\ldots,m-1\}^2.
 \tag{18}
\]

There is a nearest-neighbor Hamiltonian path through this whole set with endpoints
\(a=(0,0,0)\) and \(b=(n,0,0)\).
In a cross-section, use the usual row-by-row serpentine path from \((0,0)\) to \((0,m-1)\). Traverse that path forward in even longitudinal layers and backward in odd layers, joining consecutive layers at their common transverse endpoint. Since \(n\) is odd, the last layer ends at \((0,0)\).

Give precisely these Hamiltonian edges odd parity and every other incident edge even parity. The resulting native odd component is exactly \(S_{n,m}\), with boundary \(\{a,b\}\). It has

\[
 |S_{n,m}|=(n+1)m^2\asymp n^2,\qquad
 d_{\rm odd}(a,b)=(n+1)m^2-1\asymp n^2,\qquad
 |a-b|_1=n.
 \tag{19}
\]

All the ambient cubic bonds remain in the model. They merely have zero parity in this particular record.

On the other hand,

\[
 \boxed{\displaystyle
 \operatorname{cap}_G(S_{n,m})\asymp n/\log n.}
 \tag{20}
\]

For the upper bound, \(S_{n,m}\) is contained in a radius-\(m\) tube around the straight axis from \(a\) to \(b\). Equations (6) or (12), with \(m\asymp\sqrt n\), give \(Cn/\log n\). For the lower bound, the axis itself lies in \(S_{n,m}\); its uniform charge has energy at most
\[
 \frac{C}{(n+1)^2}
 \sum_{i,j=0}^{n}\frac1{1+|i-j|}
 \le C\frac{\log(2+n)}{n+1}.
 \tag{21}
\]
Capacity monotonicity proves the lower bound.

Since \(a,b\) differ only in the first coordinate, their coordinate-monotone connecting path is unique. A tube around it containing \(S_{n,m}\) must have radius at least \(m-1\). Thus this legal native geometry escapes every \(o(\sqrt n)\) monotone tube while retaining only the capacity in (20). Under \(A_c>0\), \(\chi_N\asymp N^2\), so it is not ruled out by the radius range of [the previously proved prescribed-tube escape theorem](native-current-geometry.md#source-averaged-exclusion-of-prescribed-tubes).

### Its native probability is retained

Place this cylinder inside a fixed positive plateau of the original smooth source at scale \(N\asymp n\), allowing a fixed proportional longitudinal length. In a finite outer free graph \(H\), let \(\xi\) be its Hamiltonian parity path and \(q=|S_{n,m}|\). The complete marked odd-record probability is exactly

\[
 Q_{w_N}(a,b,S_{n,m},\xi)
 =\frac{w_N(a)w_N(b)t^{q-1}}{V_{N,H}}
       \frac{Y_{H\setminus S_{n,m}}}{Y_H},
 \qquad t=\tanh\beta_c,
 \tag{22}
\]

where \(Y\) is the even-parity partition polynomial. This is the inherited native factorization, with the source correlation already canceled by its original mark weight.

There are at most \(6q\) edges incident to the cylinder. The normalized spin partition bound, followed by cancellation of the hyperbolic factors, gives
\[
 e^{-6\beta_cq}\le
 \frac{Y_{H\setminus S_{n,m}}}{Y_H}\le1.
 \tag{23}
\]
The upper bound also follows by retaining the exterior even graphs with no additional odd edges. Thus the record has positive probability at every fixed scale; passing the fixed finite parity event to the critical free state preserves (22)–(23). Under \(A_c>0\), \(V_N\asymp N^5\) and the endpoint source weights are bounded above and below, so constants give
\[
 cN^{-5}e^{-C N^2}
 \le Q_{w_N}(a,b,S_{n,m},\xi)
 \le CN^{-5}e^{-c N^2}.
 \tag{24}
\]

This explicitly prevents a false probabilistic interpretation of the example. It refutes a deterministic capacity inference from native admissibility, mass, intrinsic length, and the stated tube escape. It does not refute a positive-probability mass or occupation-energy theorem for the actual native law.

### One large excursion does not suffice either

A smaller admissible example separates tube escape from mass. Attach to a straight length-\(n\) source path a simple square cycle of side
\(R=\lfloor n^\alpha\rfloor\), \(1/2<\alpha<1\), in the transverse plane through its first endpoint. The cycle meets the source path only there. The resulting connected odd graph still has exactly its two endpoint sources, has \(O(n)\) vertices, and leaves every radius-\(o(R)\) tube around its unique monotone source path.

Equation (17) and the axis lower bound (21) nevertheless give capacity of order \(n/\log n\). One transverse excursion can therefore exceed the known corridor-escape scale without providing order-\(n\) capacity. Its probability under \(Q_w\) has not been bounded below uniformly.

## What a local loop argument must pay

In a finite graph, the complete joint source-pair and parity law has mass
\[
 Q_w(a,b,\eta)
 =\frac{w_aw_b t^{|\eta|}}{V_wY_H},
 \qquad \partial\eta=\{a\}\mathbin\triangle\{b\}.
 \tag{25}
\]
For an adaptive even-edge toggle
\(\Phi(a,b,\eta)=(a,b,\eta\mathbin\triangle C(\eta))\),
suppose \(|C(\eta)|\le L\) on an event \(E\), and each image has at most \(B\) preimages in \(E\). The source labels and denominator remain unchanged, and
\[
 \frac{Q_w(\Phi(a,b,\eta))}{Q_w(a,b,\eta)}
 =t^{|C(\eta)|-2|\eta\cap C(\eta)|}\ge t^L.
 \tag{26}
\]
Summing with its actual reconstruction multiplicity gives
\[
 Q_w(\Phi(E))\ge t^LQ_w(E)/B.
 \tag{27}
\]

This is a finite-energy surgery statement, not a stochastic enlargement of the native component. A plaquette toggle can replace a three-edge source path by its direct missing edge and remove two native vertices. Even when an insertion does add branches, (6) shows that decorations confined near a short skeleton need not remove the capacity logarithm. A successful loop construction must pay its length and multiplicity while producing spatially distributed excursions of a different kind.

## The free-boundary step still missing

The current [tube correlation proof](native-current-geometry.md#critical-correlation-inside-a-monotone-tube) uses a cross-section of \(O(r^2)\) edges and only the ambient bound \(G(x)\le C/|x|\). Its Simon contraction therefore begins at longitudinal distance \(L\asymp r^2\). A bound resembling a Gaussian Dirichlet cylinder would instead have scale \(L\asymp r\).

The full-space Coulomb and Gaussian field theorems do not identify the covariance of the finite free Ising cylinder with the killed Gaussian covariance. Even when an actual conditional boundary experiment has a Gaussian Dirichlet limit, DSS gives its covariance at most the free covariance. This is a lower comparison for the free-domain covariance, not the upper boundary estimate needed to improve the Simon contraction. No such reverse comparison is proved here.

The inspected predecessor capacity, IIC, and block results retain their original laws. The old straight-path and blob-plus-path examples did not control the filled thin cylinder's large intrinsic path length; the complete-total allocation obstruction concerns a different conditioning on two current colors. Their results are not replaced by this example. Fixed-window IIC convergence and meeting of independently augmented IICs also supply no source-scale native occupation-energy estimate.

The remaining sufficient target is a probability charge supported on \(S\cap U_N\), on an event of fixed positive original \(Q_{w_N}\)-probability, whose actual \(G\)-energy is at most \(C/N\). No such charge or native capacity lower bound was constructed. The positive-amplitude branch and the original non-Gaussian conformal-limit problem remain unresolved.
