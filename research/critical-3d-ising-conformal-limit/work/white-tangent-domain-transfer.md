# White tangents under free-domain restriction

Written 2026-09-29. For the prescribed critical free nearest-neighbor Ising state, a hypothetical pure-contact covariance tangent survives restriction to a free finite cube of fixed macroscopic size, with the same normalization. The entire field in that cube converges to white noise restricted to the cube, including every mixed moment. This is a consequence of scalar locality and an arbitrary-field Ising covariance inequality; it does not follow from the covariance estimates alone. There is also conditional concentration given every spin in an opposite closed half-space. Neither conclusion supplies the absolute boundary-flux estimate needed for a finite-size contraction.

The subsequent [reflected-current screen theorem](reflected-current-screen.md#white-sequence-consequence) proves conditional white-law concentration along a hypothetical white tangent for fixed bulk probes supported a positive macroscopic distance inside a cube, given every spin in its exterior. Reflection and current screening therefore close the joined-face prediction gap discussed below. Vanishing of the marked FK boundary mass or the accumulated reveal remainder, an absolute flux contraction, and exclusion of the white endpoint remain open.

## Statement

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
X_N(f)=\frac1{\sqrt{N^3\chi_N}}\sum_x f(x/N)\sigma_x.
\tag{1}
\]

Suppose, along integers \(N_j\to\infty\),

\[
\nu_{N_j}:=\frac1{\chi_{N_j}}\sum_xG(x)\delta_{x/N_j}
\longrightarrow\delta_0.
\tag{2}
\]

The [contact criterion](contact-white-noise-criterion.md) and normalized compactness then give \(X_{N_j}\Rightarrow W\), where \(W\) is standard Gaussian white noise, with all mixed Schwartz moments. The covariance convention is \(\mathbb E W(f)W(g)=\int fg\). Assumption (2) is not asserted to hold or to be impossible in the exact model.

Fix \(\ell>0\), put \(L_N=\lfloor\ell N\rfloor\), and let

\[
Q=(0,\ell)^3,\qquad
D_N=\{1,\ldots,L_N-1\}^3.
\]

Let \(\sigma^{D_N}\) have the critical Ising law in \(D_N\) with free boundary, and extend its normalized field by zero:

\[
Z_N(f)=\frac1{\sqrt{N^3\chi_N}}
\sum_{x\in D_N}f(x/N)\sigma_x^{D_N}.
\tag{3}
\]

Along the same sequence,

\[
\boxed{Z_{N_j}\Rightarrow W_Q\quad\text{in strong }\mathcal S',\qquad
\mathbb E W_Q(f)W_Q(g)=\int_Qfg,}
\tag{4}
\]

and all mixed Schwartz moments converge. The same assertion holds for a fixed translated cube, with lattice-rounded faces. The limiting field is the restriction of white noise to the cube, extended by zero, rather than the unrestricted white field.

No exponent, covariance power law, or rate of convergence in (2) is assumed.

## Prediction from a closed half-space

First consider a finite free box invariant under the reflection \(\theta\) in a coordinate site plane \(P\). Let \(H_+\) and \(H_-\) be its open halves. Given all spins on \(P\), the two halves are independent and their conditional laws are reflections of one another. Consequently, for any real bounded function \(F\) of the positive-half spins,

\[
\operatorname{Var}\bigl(\mathbb E[F\mid\sigma_P]\bigr)
=\operatorname{Cov}(F,\theta F).
\tag{5}
\]

Conditioning on all spins in the opposite closed half \(H_-\cup P\) gives the same predictor in this finite box.

In the infinite free state, an inequality suffices and avoids assuming infinite-half-space conditional independence. Fix a finite subset \(A\) of that opposite closed half-space and a bounded local \(F\). In every sufficiently large symmetric free box, projection onto \(\sigma_A\) has no larger variance than projection onto its entire opposite half. Thus

\[
\operatorname{Var}\bigl(\mathbb E[F\mid\sigma_A]\bigr)
\le\operatorname{Cov}(F,\theta F).
\]

At fixed \(A\) and fixed support of \(F\), finite-spin convergence passes this inequality to the prescribed infinite state. Increasing \(A\) to the closed half-space and using the \(L^2\) martingale convergence theorem gives

\[
\boxed{
\operatorname{Var}\bigl(\mathbb E[F\mid\mathcal B_-]\bigr)
\le\operatorname{Cov}(F,\theta F),}
\tag{6}
\]

where \(\mathcal B_-\) is the sigma-field of every spin in that closed half-space. The same proof applies to any square-integrable local \(F\), since its support is finite and its values are bounded at each fixed lattice scale.

Take a finite vector \(V_N=(X_N(f_1),\ldots,X_N(f_r))\) with compact smooth tests supported a positive distance inside the open positive half-space. Under (2), the joint vector \((V_N,\theta V_N)\) converges to independent copies of the corresponding white Gaussian vector. For every real bounded continuous \(F\), (6) therefore yields

\[
\mathbb E\left|
\mathbb E[F(V_N)\mid\mathcal B_-]-\mathbb E F(V_N)
\right|^2\longrightarrow0.
\tag{7}
\]

Equivalently, the conditional law of each fixed vector converges weakly in probability to its deterministic white Gaussian law. One may use a countable bounded-Lipschitz determining family; tightness of the unconditional vectors controls the conditional tails in probability.

There is a quantitative version for \(f_i\ge0\) and \(F\in C_b^1\). Association and its covariance estimate from [the compactness note](compactness-route.md#clustering-from-covariance-decay) give

\[
\operatorname{Var}\bigl(\mathbb E[F(V_N)\mid\mathcal B_-]\bigr)
\le\sum_{i,k}\|\partial_iF\|_\infty\|\partial_kF\|_\infty
\operatorname{Cov}(X_N(f_i),X_N(\theta f_k)).
\tag{8}
\]

In particular the nonlinear prediction conclusion requires no approximation by polynomials in coarse boundary spins. It remains an averaged statement under the actual boundary marginal, not a supremum over imposed boundary conditions.

## A pointwise image inequality

Let \(D\) be a finite reflection-symmetric nearest-neighbor domain, let \(P\) be its coordinate site plane, and let \(H\) be one open half. Denote zero-field free covariances by \(G_D\) and \(G_H\). For \(x,y\in H\), conditioning on the plane spins gives an Ising model on \(H\) with arbitrary, possibly mixed-sign, external fields.

[Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1) bounds its truncated covariance by \(G_H(x,y)\). The finite-domain Markov property identifies the covariance of the conditional means with \(G_D(x,\theta y)\). Total covariance and GKS domain monotonicity therefore prove

\[
\boxed{
0\le G_D(x,y)-G_H(x,y)\le G_D(x,\theta y).}
\tag{9}
\]

The imported inequality applies to arbitrary site fields; no unproved monotonicity in their magnitudes or in a fourth cumulant is used. The finite symmetric exhaustion of a half-space or an orthant passes (9) to those free infinite-domain states. All correlation limits here use GKS monotone free exhaustion.

The distinction from the [fixed Gaussian lattice comparison](lattice-mixture-plateau.md) is specific: scalar spin conditioning on a separating site plane leaves exactly the same nearest-neighbor Ising interaction in each half, with only site fields added. A scalar mixture of massive Gaussian covariances does not have this conditional local specification.

## A dyadic image bound for a cube

For an integer \(L\ge2\), write

\[
D_k=\{1,\ldots,2^kL-1\}^3,\qquad k\ge0,
\]

and let \(\theta_{r,i}\) reflect coordinate \(i\) in the plane \(x_i=r\). For \(x,y\in D_{k-1}\), cut \(D_k\) successively along its three midpoint planes \(x_i=2^{k-1}L\), retaining the lower half each time. Every intermediate domain remains invariant under the next reflection. Applying (9) and then bounding the remaining domain covariance by the full covariance gives

\[
0\le G_{D_k}(x,y)-G_{D_{k-1}}(x,y)
\le\sum_{i=1}^3G(x-\theta_{2^{k-1}L,i}y).
\tag{10}
\]

The increasing domains \(D_k\) exhaust the positive octant \(O\). Three further orthogonal cuts through the origin compare its free state with the full free state. Summation consequently gives, for every \(x,y\in D_0\),

\[
\boxed{
0\le G(x-y)-G_{D_0}(x,y)
\le\sum_{i=1}^3G(x-\theta_{0,i}y)
+\sum_{k\ge1}\sum_{i=1}^3G(x-\theta_{2^{k-1}L,i}y).}
\tag{11}
\]

There is no assertion that six successive cuts of the full lattice preserve all reflection symmetries. The dyadic exhaustion is what handles the opposite faces. The sum converges by the infrared bound.

## Vanishing image loss along a white tangent

Two established covariance facts make (11) uniform after normalization. First, for every fixed \(r>0\), (2) and MMS imply

\[
\frac{N^3}{\chi_N}
\sup_{|z|_\infty\ge rN}G(z)\longrightarrow0.
\tag{12}
\]

Indeed, \(G(z)\le q(|z|_\infty)\), where \(q(n)=G(ne_1)\) is decreasing. An annulus with radii fixed positive multiples of \(rN\), whose sites have \(\ell^1\) norm at most \(\lfloor rN\rfloor\), has \(c_rN^3\) sites and covariance at least \(q(\lfloor rN\rfloor)\). Its mass divided by \(\chi_N\) tends to zero under (2), proving (12), with harmless integer rounding.

Second, the MMS and sliding infrared bounds give, for \(|z|_\infty\ge N\),

\[
G(z)\le C\frac{\chi_N}{N^2|z|_\infty}.
\tag{13}
\]

This follows from \(q(R)\le C\chi_R/R^3\) and \(\chi_R/R^2\le C\chi_N/N^2\); see [the arbitrary-tangent covariance proof](arbitrary-tangent-covariance.md).

Fix a compact set \(K\subset Q\), and apply (11) with \(L=L_N\). Every image displacement at a fixed dyadic index is separated from zero by a positive multiple of \(N\), uniformly for \(x/N,y/N\in K\). Its normalized contribution vanishes by (12). For all sufficiently large \(k\), uniformly in \(N\), its distance is at least \(c_\ell2^kN\), so (13) bounds its normalized contribution by \(C_\ell2^{-k}\). Dominated summation proves

\[
\boxed{
\frac{N^3}{\chi_N}
\sup_{x/N,y/N\in K}
\bigl[G(x-y)-G_{D_N}(x,y)\bigr]\longrightarrow0.}
\tag{14}
\]

No relative rate in (2) is needed: finitely many image terms are taken to their limit before the summable tail is made small.

## Law and moment transfer

For a nonnegative weight \(w_N(x)=w(x/N)\) compactly supported inside \(Q\), (14) gives

\[
\frac1{N^3\chi_N}
\sum_{x,y}w_N(x)w_N(y)
\bigl[G(x-y)-G_{D_N}(x,y)\bigr]\longrightarrow0.
\tag{15}
\]

The [FK envelope coupling](near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) applies to deleting all edges between \(D_N\) and its complement. It couples the two zero-field spin laws so that the squared discrepancy of any test dominated in absolute value by \(w_N\) is bounded by the variance deficit in (15). One envelope therefore transfers any finite family of signed interior tests, with the same normalization. The infinite-state coupling is obtained by taking free-volume limits at fixed \(N\); it needs no coloring assertion for infinite FK clusters.

To include the boundary layer, choose a smooth nonnegative envelope \(u_\delta\), bounded uniformly in \(\delta\), supported in a \(C\delta\)-neighborhood of \(\partial Q\), and at least one on the relevant inner layer. White convergence gives

\[
\limsup_j\mathbb E X_{N_j}(u_\delta)^2
=\int u_\delta^2\le C_Q\delta.
\tag{16}
\]

GKS bounds every free-cube nonnegative layer variance by the corresponding full-state variance. For an envelope on the entire cube, split its weights into an interior part and a layer part. The covariance deficit has nonnegative entries and is bounded entrywise by \(G\). Cauchy–Schwarz in the full state bounds the cross term by the square root of the two full variances. Equation (15) applies to the interior part, and (16) then makes the remaining deficit vanish by taking \(j\to\infty\) and afterward \(\delta\downarrow0\). In particular,

\[
d_N:=\frac{
\operatorname{Var}\bigl(\sum_{x\in D_N}\sigma_x\bigr)
-\operatorname{Var}_{D_N}^{\mathrm f}\bigl(\sum_{x\in D_N}\sigma_x\bigr)
}{N^3\chi_N}\longrightarrow0.
\tag{17}
\]

The same FK coupling with the envelope \(\mathbf1_{D_N}\) consequently gives, for every real Schwartz \(f\),

\[
\mathbb E\left|Z_N(f)-
\frac1{\sqrt{N^3\chi_N}}\sum_{x\in D_N}f(x/N)\sigma_x\right|^2
\le\|f\|_\infty^2d_N.
\tag{18}
\]

Boundary-layer approximation also shows that the full-state expression on the right converges to \(W(\mathbf1_Qf)\). It follows that every finite vector of free-cube smears has the desired Gaussian limit.

Pairing domination, GKS comparison with \(G\), and fixed-factor susceptibility bounds give a common Schwartz seminorm bound for the covariance and uniform moments of every order, for both fields in (18). The [strong-dual compactness argument](compactness-route.md) therefore proves tightness in strong \(\mathcal S'\), and the finite-dimensional identification proves (4). Uniform higher moments upgrade the \(L^2\) discrepancy to every fixed finite \(L^p\) and pass every mixed moment. The free-cube fields are not assumed stationary.

## An explicit closed-boundary criterion

There is also a sufficient concentration criterion that keeps the actual free-domain boundary response. Let \(D\) be a finite cube, let \(B\) be its external vertex boundary, and write \(u_z\in D\) for the unique inward neighbor of \(z\in B\). Use the actual boundary marginal from the infinite critical state. For nonnegative weights \(w_x\) in \(D\) and a coefficient \(b>0\), set

\[
c_z(w)=\tanh\beta_c\,b\sum_{x\in D}w_xG_D(x,u_z),
\qquad
\mathcal E_D(w)=\sum_{z,z'\in B}c_z(w)c_{z'}(w)G(z-z').
\tag{19}
\]

For \(M=b\sum_xw_x\sigma_x\) and \(m(\sigma_B)=\mathbb E[M\mid\sigma_B]\), Ding–Song–Sun Theorem 1.1 gives

\[
\operatorname{osc}_z m\le2c_z(w).
\tag{20}
\]

Indeed, flipping only \(\sigma_z\) changes the interior field by \(\pm\beta_c\) at \(u_z\), against an arbitrary background from the other boundary spins. The source theorem bounds the resulting change of each spin mean by its zero-background change. The latter is exactly \(2\tanh\beta_c\,G_D(x,u_z)\), by expanding the one-site exponential tilt. Finite-domain DLR identifies this conditional law without an infinite-boundary passage.

Put \(L=\sum_zc_z(w)\sigma_z\). Both \(L+m\) and \(L-m\) are increasing functions of the boundary spins by (20). Association of their actual marginal gives \(\operatorname{Cov}(L+m,L-m)\ge0\), or

\[
\boxed{\operatorname{Var}\bigl(\mathbb E[M\mid\sigma_B]\bigr)
\le\operatorname{Var}L=\mathcal E_D(w).}
\tag{21}
\]

The same bound applies to a bounded function \(F\) of finitely many signed bulk smears \(V_i=b\sum_xf_{i,x}\sigma_x\), with coordinate Lipschitz constants \(a_i\), after setting \(w_x=\sum_i a_i|f_{i,x}|\). Under a single boundary flip, monotone coupling of the two conditional Ising laws bounds the change of \(\mathbb E F(V)\) by the corresponding change for that envelope. Thus its conditional mean has the same oscillation bound, and the preceding association argument still applies even when \(F\) is not increasing.

Consequently, \(\mathcal E_{D_N}(w_N)\to0\) for every fixed macroscopic envelope would give conditional finite-dimensional white-law concentration given the entire microscopic closed boundary, assuming (2). This is an explicit sufficient condition, not an estimate proved to vanish here.

Replacing the free response in (19) by the full-space kernel loses essential information. For uniformly bounded weights supported a fixed positive fraction of the cube size from its boundary, MMS gives \(c_z\le CbN^3q(cN)\). The boundary covariance row sum is at most \(CH_N\), where \(H_N=\sum_{k=0}^N(k+2)q(k)\), with fixed-factor comparisons absorbing the cube size. With \(b=(N^3\chi_N)^{-1/2}\), this only yields

\[
\mathcal E_{D_N}(w_N)
\le C\frac{N^5H_Nq(cN)^2}{\chi_N}.
\tag{22}
\]

The numerical expression on the right, without its fixed constant, actually diverges along a white sequence. The [reflected bound](annular-growth-refinement.md) gives \(q(cN)\ge c'/(NH_N)\). Existence of a white sequence gives \(\chi_N=o(N^2)\) there and, by sliding infrared comparison, \(H_N=o(N)\). Hence that expression is at least \(c'N^3/(\chi_NH_N)\to\infty\). This is not a lower bound on \(\mathcal E_{D_N}\) or on the conditional predictor variance. It shows precisely why this full-space replacement cannot prove the desired concentration; a useful estimate must retain additional free-boundary decay.

## Remaining boundary information

The conditional concentration in (7) concerns a single opposite half-space. It does not bound the predictor given the union of all six outer faces, or under an imposed plus boundary. Small projections onto several separate sigma-fields do not by themselves control projection onto their join. The dyadic proof closes the free-cube law comparison without asserting that stronger conditional statement.

Nor does (4) yield a critical finite-size contraction. For a centered free cube \(\Lambda_N\), the critical sharpness criterion requires its boundary flux

\[
\varphi_c(\Lambda_N)=\beta_c
\sum_{\substack{u\in\Lambda_N,\ v\notin\Lambda_N\\u\sim v}}
G_{\Lambda_N}^{\mathrm f}(0,u)
\ge1.
\tag{23}
\]

The box convention only changes fixed radii. A strict upper bound below one for some box would contradict criticality. The white assumption and the full-space upper comparison give only

\[
\varphi_c(\Lambda_N)
\le C N^2 q(cN)=o(\chi_N/N),
\tag{24}
\]

along the selected sequence, with a fixed \(c>0\). Since \(\chi_N/N\to\infty\), this is compatible with (23). In fact the [annular refinement](annular-growth-refinement.md) proves \(N^2q(N)\to\infty\) unconditionally, so this crude full-space upper comparison cannot itself certify contraction. The finite-cube white law and its negligible normalized boundary layers do not control the boundary sum on its absolute scale or its suppression relative to the full-space kernel.

Thus the result supplies genuine finite-domain stability of a hypothetical white tangent. Excluding it still needs an additional boundary-response or other binary Ising estimate; eventual strict susceptibility doubling, regular variation, and the full conformal limit remain unresolved.

## Review

Two independent reviewers and the research lead read and passed the complete written proof. Their checks covered the closed-half-space projection limit, the DSS direction, dyadic opposite-face handling and summability, signed-test FK coupling, boundary-layer extension, strong-dual tightness and moments, the closed-boundary association criterion, and the distinction between a divergent numerical majorant and the actual response functional. A stale equation reference and the bounded-envelope wording were corrected. The Ding–Song–Sun primary statements were read directly in their specified version, now [archived with checksums](../input/arxiv/2107.09243v3/metadata.json); no new critical exponent or boundary estimate is imported.
