# DLR innovation white noise

Written 2026-09-29 for the exact critical free nearest-neighbor Ising state in [the problem](../input/problem.md). The single-site DLR innovation has a Gaussian white-noise limit at its own normalization, independent of every subsequential limit of the normalized spin field. The proof uses conditional centering, the local Gibbs specification, and ergodicity. It does not require a mixing rate or assume that the spin limit is Gaussian.

This strengthens the second-moment obstruction in [the local composite note](composite-response.md#exact-residual-scale): amplifying the innovation beyond its natural scale actually destroys tightness. It does not exclude a Gaussian white-noise tangent of the spin field or prove eventual relative susceptibility growth.

## Statement

Write
\[
h_x=\beta_c\sum_{y\sim x}\sigma_y,
\qquad \eta_x=\sigma_x-\tanh h_x,
\qquad v=\mathbb E[\operatorname{sech}^2h_0].
\]
The [previous exact calculation](composite-response.md#dlr-innovation) gives
\[
\mathbb E[\eta_x\mid\sigma_y:y\ne x]=0,
\qquad
\mathbb E[\eta_x\sigma_y]=v\mathbf1_{\{x=y\}},
\tag{1}
\]
and
\[
\mathbb E[\eta_0\eta_x]=
\begin{cases}
v,&x=0,\\
-b,&|x|_1=1,\\
0,&|x|_1>1,
\end{cases}
\qquad m_\eta:=v-6b>0.
\tag{2}
\]
In particular, positivity of \(m_\eta\) is an exact-model result, not an additional nondegeneracy hypothesis here.

For every real scale \(N\to\infty\), define
\[
Y_N(f)=N^{-3/2}\sum_{x\in\mathbb Z^3}f(x/N)\eta_x,
\qquad f\in\mathcal S(\mathbb R^3).
\tag{3}
\]
Then \(Y_N\) converges in law in strong \(\mathcal S'\), with all mixed Schwartz moments, to centered Gaussian white noise \(W_\eta\) with covariance
\[
\mathbb E[W_\eta(f)W_\eta(g)]
=m_\eta\int_{\mathbb R^3}f(z)g(z)\,dz.
\tag{4}
\]

More generally, let
\[
X_N(g)=b_N\sum_xg(x/N)\sigma_x,
\qquad b_N>0,
\qquad N^{3/2}b_N\longrightarrow0.
\tag{5}
\]
Suppose along a sequence that \(X_N\) converges in strong \(\mathcal S'\), with all mixed Schwartz moments, to a field \(\Phi\), and that the uniform spin moment bounds from [the compactness argument](compactness-route.md#lattice-moment-inequality) hold. Then
\[
\boxed{\quad (X_N,Y_N)\ \Longrightarrow\ (\Phi,W_\eta),
\qquad \Phi\text{ and }W_\eta\text{ are independent}.\quad}
\tag{6}
\]
All mixed Schwartz moments converge as well.

The normalization \(b_N=\operatorname{Var}(\sum_x\psi(x/N)\sigma_x)^{-1/2}\) used in the [contact criterion](contact-white-noise-criterion.md) satisfies (5), since
\[
N^{3/2}b_N\asymp\chi_{\lfloor N\rfloor}^{-1/2}\longrightarrow0.
\tag{7}
\]
Thus (6) applies to every normalized spin tangent already supplied by compactness. No power-law covariance assumption is used.

## Ergodicity input

[Aizenman–Duminil-Copin–Sidoravicius](https://www.unige.ch/~duminil/publi/Ising3d.pdf) prove vanishing spontaneous magnetization at criticality for the three-dimensional nearest-neighbor model. Their Proposition B.1 states the corresponding uniqueness of the critical Gibbs state. The specified critical free state is consequently translation ergodic. Only the mean ergodic theorem for bounded local observables is needed below.

In particular, for a bounded local random variable \(J\) and a compact continuous function \(u\),
\[
N^{-3}\sum_xu(x/N)J\circ\tau_x
\longrightarrow\mathbb EJ\int u
\quad\text{in }L^2.
\tag{8}
\]
To justify this weighted form, first take a step function on finitely many rectangular boxes and apply the mean ergodic theorem to the growing lattice rectangles. Approximate \(u\) uniformly on one compact box; boundedness of \(J\) controls the approximation error uniformly in \(N\). Integer parts at the rectangle boundaries have negligible normalized volume. The same proof permits arbitrary positive real scales \(N\), rather than only integer scales.

## Vanishing isolated center

For a tuple \((x_1,\ldots,x_k)\), form a graph on its labeled positions, joining labels \(i,j\) whenever
\[
|x_i-x_j|_1\le1.
\tag{9}
\]
Equality is included: two occurrences of the same site are joined. If label \(i\) is an isolated component, every factor \(\eta_{x_j}\), \(j\ne i\), is measurable without \(\sigma_{x_i}\). Equation (1) therefore gives
\[
\mathbb E\prod_{j=1}^k\eta_{x_j}=0.
\tag{10}
\]
This is stronger than finite-range covariance. It is the higher-moment input that a central limit argument requires.

If the centers lie in a box of side \(O(N)\), tuples with a specified component structure having \(c\) components number at most \(C_kN^{3c}\). Choose one root per component; connectedness then places all other centers within bounded distance of that root, with finitely many possibilities depending only on \(k\). Since \(|\eta_x|\le2\), this counting also controls their total absolute contribution to a moment expansion.

## Uniform moment bound

For every positive integer \(m\) and every finitely supported real family \(r\),
\[
\mathbb E\left|\sum_xr_x\eta_x\right|^{2m}
\le C_m\left(\sum_xr_x^2\right)^m.
\tag{11}
\]
Indeed, (10) leaves only component partitions with component sizes at least two. For a connected component of size \(\ell\), there are finitely many relative-position patterns. For each pattern, bound \(\ell-2\) coefficient factors by \(\|r\|_\infty\) and sum the other two by Cauchy–Schwarz. Its coefficient sum is at most
\[
C_m\|r\|_\infty^{\ell-2}\|r\|_2^2.
\]
Drop restrictions between distinct components and multiply these bounds. If there are \(c\le m\) components, the result is at most
\[
C_m\|r\|_\infty^{2m-2c}\|r\|_2^{2c}
\le C_m\|r\|_2^{2m}.
\]
There are finitely many labeled component partitions, proving (11). The bound extends the sum continuously to \(r\in\ell^2\) in every fixed \(L^{2m}\).

For \(r_x=N^{-3/2}f(x/N)\), its squared \(\ell^2\) norm is bounded by a fixed Schwartz seminorm, uniformly for \(N\ge1\). Smooth compact cutoffs approximate a Schwartz \(f\) in this discrete norm uniformly in \(N\ge1\). Thus (11) also permits passage from compact tests to Schwartz tests in every fixed moment.

## Pair contribution

Fix a real compact smooth \(f\), and define the random pair sum
\[
A_N(f)=N^{-3}\sum_x\sum_{|d|_1\le1}
f(x/N)f((x+d)/N)\eta_x\eta_{x+d}.
\tag{12}
\]
Each \(\eta_x\eta_{x+d}\) is a translate of a bounded local observable. Replacing \(f((x+d)/N)\) by \(f(x/N)\) changes (12) by \(O_f(N^{-1})\), deterministically. Equations (8) and (2) give
\[
A_N(f)\longrightarrow
a_f:=m_\eta\int f^2
\quad\text{in }L^2.
\tag{13}
\]
The variables \(A_N(f)\) are uniformly bounded, so this convergence holds in every finite \(L^r\).

Expand the \(k\)-th moment of (3). By (10), every surviving component has at least two labels. If \(k\) is odd, there are at most \((k-1)/2\) components; after multiplication by \(N^{-3k/2}\), their total contribution is \(O_{f,k}(N^{-3/2})\). Thus every odd moment tends to zero. Spin reversal in fact makes these odd moments exactly zero at each \(N\).

If \(k=2m\), every tuple containing a component of size at least three has at most \(m-1\) components, and hence total normalized contribution \(O_{f,m}(N^{-3})\). Every remaining tuple has a unique partition of its labels into pair components. For one fixed pairing, dropping the condition that its different pairs be disconnected yields exactly \(\mathbb E[A_N(f)^m]\). Tuples added by this removal have at most \(m-1\) components and again cost \(O_{f,m}(N^{-3})\). There are \((2m-1)!!\) pairings, so
\[
\mathbb E Y_N(f)^{2m}
=(2m-1)!!\,\mathbb E A_N(f)^m+O_{f,m}(N^{-3})
\longrightarrow(2m-1)!!\,a_f^m.
\tag{14}
\]
These are the Gaussian moments. Applying this scalar calculation to every linear combination of a finite family of innovation tests, and polarizing the moment polynomials, proves all Gaussian mixed-moment limits with covariance (4).

## Mixed spin moment

Fix compact smooth real tests \(f,g\), put \(Z_N=X_N(g)\), and consider
\[
\mathbb E[Y_N(f)^k Z_N^s],\qquad k,s\ge0.
\tag{15}
\]
Expand only the \(k\) innovation sums at first. For a fixed tuple of innovation centers, let \(S\) be the set of its singleton components in the graph (9), and let \(\ell=|S|\). These are distinct, pairwise nonadjacent sites. Moreover, every nonsingleton innovation factor is measurable without the spins in \(S\).

Condition on all spins outside \(S\). The nearest-neighbor DLR specification makes the spins in \(S\) independent, with conditional means \(t_i=\tanh h_i\). Write
\[
w_i=b_Ng(i/N),\qquad
Z_0=Z_N-\sum_{i\in S}w_i\sigma_i.
\tag{16}
\]
The variable \(Z_0\) is measurable outside \(S\). For every nonnegative integer \(a\),
\[
\mathbb E[(\sigma_i-t_i)\sigma_i^a\mid\sigma_{S^c}]
=
\begin{cases}
0,&a\text{ even},\\
1-t_i^2,&a\text{ odd}.
\end{cases}
\tag{17}
\]
Expanding \((Z_0+\sum_{i\in S}w_i\sigma_i)^s\), each surviving monomial therefore contains at least one factor \(w_i\) for every \(i\in S\). If \(\ell>s\), the conditional expectation vanishes exactly. Otherwise \(|w_i|\le C_gb_N\), \(b_N\le1\) eventually, and \(|Z_0-Z_N|\le C_gkb_N\). Boundedness of the other innovation factors and the assumed uniform spin moments imply
\[
\left|\mathbb E\left[\left(\prod_{j=1}^k\eta_{x_j}\right)Z_N^s\right]\right|
\le C_{f,g,k,s}b_N^\ell.
\tag{18}
\]
The bound is uniform in the tuple of centers. It uses a conditional expansion of the full spin smear, so no assumption about a single unsmeared spin correlation is needed.

If the nonsingleton innovation components number \(c\), the number of tuples is \(O_{f,k}(N^{3(c+\ell)})\), with \(2c\le k-\ell\). Including the innovation normalization, their contribution is bounded by
\[
C_{f,g,k,s}(N^{3/2}b_N)^\ell
N^{-\frac32(k-\ell-2c)}.
\tag{19}
\]
Every term with \(\ell\ge1\) tends to zero by (5). If \(\ell=0\) and some component has at least three labels, the last power also tends to zero. This proves that only pure pair components can survive; for odd \(k\), none exist.

For \(k=2m\), the same removal of interpair restrictions as in (14) costs \(O_{f,g,k,s}(N^{-3})\). This time uniform \(\mathbb E|Z_N|^s\), together with bounded innovation factors, controls the error. Consequently
\[
\mathbb E[Y_N(f)^{2m}Z_N^s]
=(2m-1)!!\,\mathbb E[A_N(f)^mZ_N^s]+o(1).
\tag{20}
\]
By (13), boundedness of \(A_N(f)\), and Cauchy–Schwarz using the uniform \(2s\)-th spin moment,
\[
\mathbb E[A_N(f)^mZ_N^s]
-a_f^m\mathbb EZ_N^s\longrightarrow0.
\tag{21}
\]
Thus all limits in (15) factor into an innovation Gaussian moment and the corresponding spin moment. Applying this to arbitrary linear combinations of the innovation tests and, separately, of the spin tests, then polarizing, proves factorization for every mixed polynomial in a finite family of both kinds of tests. Equation (11), the uniform spin moments, and Hölder's inequality extend this conclusion to Schwartz tests by cutoff approximation.

## Field convergence

The exact finite-range covariance (2) gives
\[
\mathbb E|Y_N(f)|^2
\le (v+6b)N^{-3}\sum_x|f(x/N)|^2
\le C\,p(f)^2
\tag{22}
\]
for a fixed continuous Schwartz seminorm \(p\), uniformly for \(N\ge1\). The characteristic functionals are therefore equicontinuous. The strong-dual tightness criterion already checked in [the compactness note](compactness-route.md#one-test-compactness-criterion) proves tightness of \(Y_N\); together with the assumed tightness of \(X_N\), it proves joint tightness.

The moment bounds (11) ensure uniform integrability of all fixed innovation moments and, with the spin moment bounds, of all fixed mixed moments. Every innovation limit consequently has the Gaussian finite-dimensional moments established in (14). The Gaussian law is moment determined, so the full innovation field converges to (4).

For the joint statement, (20)–(21) identify all finite-dimensional mixed moments with those of the product of \(\Phi\) and \(W_\eta\). The inherited spin moment bounds give exponential integrability of every finite spin vector: for a signed test, first dominate the coefficients of its even-moment expansion by a nonnegative Schwartz majorant and then use the Ising Wick bound. The innovation vector in this product is Gaussian. This product distribution is moment determined. Every joint subsequential limit is therefore the stated product. Compact smooth tests determine the Borel law of a tempered distribution, proving independence of the full fields and (6), in addition to the mixed-moment convergence already established.

## Amplification consequence

Let \(f\ne0\) be a real Schwartz test. For any deterministic real \(d_N\) satisfying
\[
|d_N|N^{3/2}b_N\longrightarrow\infty,
\tag{23}
\]
the amplified normalized innovation
\[
d_Nb_N\sum_xf(x/N)\eta_x
=d_NN^{3/2}b_NY_N(f)
\tag{24}
\]
is not tight. In fact its absolute value tends to infinity in probability. To see this, \(Y_N(f)\) converges to a nondegenerate Gaussian, and for every fixed \(M\) the shrinking interval \(|Y_N(f)|\le M/(|d_N|N^{3/2}b_N)\) has probability tending to zero. This follows by first enclosing it in \([-\varepsilon,\varepsilon]\), using convergence in law, and then sending \(\varepsilon\downarrow0\).

For the susceptibility normalization (7), the critical infrared bound \(\chi_{\lfloor N\rfloor}\le CN^2\) gives
\[
N^2N^{3/2}b_N\asymp
\frac{N^2}{\sqrt{\chi_{\lfloor N\rfloor}}}\ge cN\longrightarrow\infty.
\]
Thus the lattice-Laplacian amplification \(N^2b_N\sum_xf(x/N)\eta_x\) is not tight even without a power-law hypothesis.

In the pure-power notation of [the local composite note](composite-response.md#exact-residual-scale), with \(a=N^{-1}\) and
\[
\Psi_a(f)=c\,a^{3-p/2}\sum_xf(ax)\eta_x,
\]
one has the exact relation
\[
a^{-2}\Psi_a(f)=c\,a^{-(1+p)/2}Y_{1/a}(f).
\tag{25}
\]
For \(p>-1\), in particular for the candidate range, this quantity is not tight. This upgrades the previously calculated divergent second moment to a distributional obstruction.

## Scope

The innovation noise is independent of every normalized spin tangent because a singleton innovation can couple to a spin smear only through its own lattice site, with cost \(N^{3/2}b_N\to0\). Pair components retain the positive local variance \(m_\eta\). Their limit does not distinguish a white-noise spin tangent from a nonlocal or non-Gaussian spin tangent.

In particular, microscopic measurability of \(\eta\) with respect to all lattice spins does not imply that \(W_\eta\) is measurable with respect to \(\Phi\). The proved independence and nondegeneracy show why such a passage cannot be assumed. The present argument supplies no lower bound on \((\chi_{2N}-\chi_N)/\chi_N\), no finite-susceptibility consequence of Gaussian spin convergence, and no exclusion of the contact alternative in the [white-noise criterion](contact-white-noise-criterion.md).

## Review

An independent reviewer, the route coordinator, and the research lead each read the complete proof and passed the isolated-center expansion, arbitrary-weight moment bound, weighted ergodic pair limit, mixed singleton estimate, strong-dual convergence, moment determinacy, and amplification consequence. No review requested a correction. The note is frozen after these reviews. No coupling monotonicity of a fourth Ursell function is used.
