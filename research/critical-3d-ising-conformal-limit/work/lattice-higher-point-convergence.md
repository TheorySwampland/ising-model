# Pointwise higher correlations from field convergence

The [generic derivative refinement](current-source-transport.md#generic-first-derivative) upgrades the value convergence here to uniform first lattice-difference convergence on separated compact sets without coordinate projection ties. It uses bounded analytic interpolation of the same matrix Hausdorff representation and assumes neither a power exponent nor a full-family limit.

**Later strengthening, 2026-10-02.** The [contact contraction theorem](contact-moment-decomposition.md) removes the contact-free premise from the current dichotomy at the end of this note. Every connected fourth cumulant is an ordinary density even with covariance contact; every non-Gaussian tangent has a separated witness. The pointwise current ratio is defined whenever \(C_0\ne0\), while \(C_0=0\) forces Gaussian white noise.

Written 2026-09-29. Independently reviewed derivation. For the exact critical nearest-neighbor free Ising state, convergence of the smeared field moments implies locally uniform convergence of the rescaled lattice correlations at pairwise distinct points. The proof uses both site and bond reflection positivity to control translations of separated clusters, then reaches a generic configuration through strict cuts. No exponent, full rotations, or higher-point lattice limit is assumed.

This strengthens the regularity result in [finite-mirror analyticity](higher-point-analyticity.md): it identifies the values of the microscopic correlation functions along the same subsequence, rather than only the analytic representative of their limiting distribution.

## Statement

Let \(a_j\downarrow0\), let \(b_j>0\), and suppose

\[
X_j(f)=b_j\sum_{x\in\mathbb Z^3}\sigma_xf(a_jx)
\]

converges in law and with all mixed Schwartz moments to a field \(X\). The law convergence alone supplies those moment bounds by [the compactness argument](compactness-route.md). Write \(S_m\) for its limiting moment distribution and \(s_m\) for its real-analytic representative on

\[
\operatorname{Conf}_m(\mathbb R^3)
=\{(y_1,\ldots,y_m):y_i\ne y_\ell\text{ for }i\ne\ell\}.
\]

For a nonzero limit, comparison with a fixed positive normalization bump reduces this subsequence to one of the normalized tangents considered in the analyticity theorem. A zero limit has identically zero moments and analytic representatives as well.

For lattice configurations \(y_i\in a_j\mathbb Z^3\), define

\[
K_j(y_1,\ldots,y_m)
=\left(\frac{b_j}{a_j^3}\right)^m
\mathbb E\prod_{i=1}^m\sigma_{y_i/a_j}.
\tag{1}
\]

Then for every compact \(A\subset\operatorname{Conf}_m(\mathbb R^3)\),

\[
\sup_{y\in A\cap(a_j\mathbb Z^3)^m}
|K_j(y)-s_m(y)|\longrightarrow0.
\tag{2}
\]

The same conclusion holds for the piecewise constant extension using coordinatewise floors, on every such compact set. In particular, the full pure-power field limit requested in the problem, if constructed, automatically has the corresponding locally uniform separated lattice hierarchy. This result does not construct that full limit or its normalization.

Odd orders vanish exactly. Below take a fixed even \(m\ge2\).

## Uniform bound away from collision

Put \(N_j=\lfloor a_j^{-1}\rfloor\). Bounded variance of a fixed nonnegative smooth bump that is at least one on a unit cube gives

\[
b_j^2a_j^{-3}\chi_{N_j}\le C,
\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x).
\tag{3}
\]

The susceptibility comparison for this bump and arbitrary meshes is proved in [the arbitrary-tangent note](arbitrary-tangent-covariance.md). The MMS and sliding infrared bounds used there imply that, for every \(r>0\),

\[
\sup_j\ \sup_{|a_jz|\ge r}
\left(\frac{b_j}{a_j^3}\right)^2G(z)
\le B(r)<\infty,
\tag{4}
\]

after discarding finitely many \(j\). For example one can take a constant multiple of \(r^{-3}+r^{-1}\), with the constant also depending on the variance bound in (3). For \(r\le1\), compare \(G(z)\) to an axial correlation at distance of order \(r/a_j\), and use the susceptibility at that distance, bounded by \(\chi_{N_j}\). For \(r\ge1\), the sliding infrared inequality bounds that susceptibility by \(Cr^2\chi_{N_j}\). This also proves (4) for all pairs farther apart than \(r\), without an upper bound on their distance.

The Ising pairing inequality consequently bounds every \(K_j\) whose points have minimum separation at least \(r\) by

\[
0\le K_j(y)\le(m-1)!!\,B(r)^{m/2}.
\tag{5}
\]

The same argument applies to the higher even moments that occur as reflection-positive norms below. Repeated lattice sites are excluded there by explicit gaps, not by discarding their contribution after taking a limit.

Let \(\widetilde K_j\) be the floor extension of (1). On a compact subset of configuration space, its integral against a smooth test differs by \(O(a_j)\) from the corresponding atomic moment distribution: replace the test's average on each product cell by its value at the cell corner and use (5) on a slightly larger compact set. Thus

\[
\widetilde K_j\longrightarrow S_m
\quad\text{as distributions on }\operatorname{Conf}_m.
\tag{6}
\]

For clarity, mixed-moment convergence first proves this on tensor products supported in products of mutually disjoint small balls. Finite sums of these tests approximate any smooth compact configuration-space test, using a finite cover and tensor density. The uniform local mass bound (5) controls the approximation. No convergence of point evaluations is assumed in (6).

## A discrete matrix moment lemma

Let \(H(k)\), \(k=0,1,\ldots\), be bounded Hermitian \(q\times q\) matrices. Suppose both matrix Hankel forms

\[
\sum_{i,\ell}u_i^*H(i+\ell)u_\ell\ge0,
\qquad
\sum_{i,\ell}u_i^*H(i+\ell+1)u_\ell\ge0
\tag{7}
\]

are positive for every finitely supported sequence \(u_i\in\mathbb C^q\). Then there is a finite positive-semidefinite matrix measure \(Q\) on \([0,1]\) such that

\[
H(k)=\int_{[0,1]}\lambda^k\,dQ(\lambda),
\qquad Q([0,1])=H(0).
\tag{8}
\]

Here is a direct proof. Give vector polynomials the semidefinite inner product specified by the first form in (7), and let \(T\) shift their coefficient sequence by one. The Hankel identity makes \(T\) symmetric. Cauchy–Schwarz gives

\[
\|Tv\|^4\le\|v\|^2\|T^2v\|^2.
\]

Thus \(T\) preserves the null space. For each fixed polynomial \(v\), the sequence \(u_n=\|T^nv\|^2\) is bounded, because the entries of \(H\) are bounded, and is log convex by the same inequality. A bounded nonnegative log-convex sequence has \(u_1\le u_0\): otherwise its positive successive ratios are nondecreasing and force exponential growth. The case \(u_0=0\) is already covered by the null-space argument. Hence \(T\) is a contraction on the quotient and extends to its Hilbert completion. The second form in (7) makes \(T\) positive. Its spectral measure is supported in \([0,1]\); compressing that measure to the \(q\) constant vectors proves (8).

For any two labels \(a,b\), matrix-measure Cauchy–Schwarz now gives

\[
\begin{split}
|H_{ab}(k+1)-H_{ab}(k)|
&\le
\sup_{0\le\lambda\le1}\lambda^k(1-\lambda)
\sqrt{H_{aa}(0)H_{bb}(0)}\\
&\le\frac{\sqrt{H_{aa}(0)H_{bb}(0)}}{k+1}.
\end{split}
\tag{9}
\]

The shifted positivity in (7) is essential: the unshifted form alone permits negative spectral values and persistent alternating sequences.

## One lattice cut

Use a primitive mirror vector

\[
v\in\{e_i,\ e_i+e_\ell,\ e_i-e_\ell:i<\ell\}.
\tag{10}
\]

Fix a real separated configuration and a partition \(L\sqcup R\) with a strict gap in the \(v\) projection. Work in a sufficiently small fixed neighborhood where the minimum physical separation is at least \(d>0\) and the normal gap is at least \(\gamma>0\).

For a lattice configuration in this neighborhood, choose an allowed reflection plane

\[
v\cdot x=c
\]

near the midpoint of the lattice projection gap. Coordinate mirrors allow \(c\in\frac12\mathbb Z\); diagonal mirrors allow \(c\in\mathbb Z\). Its reflection \(\theta\) preserves the lattice. Up to a bounded lattice rounding error, both clusters have distance at least \(\gamma/(2a_j)\) from the plane.

Write \(Z_j(x)=(b_j/a_j^3)\sigma_x\). Choose a positive integer \(r_j\) of order \(\gamma/(a_j|v|)\), with a sufficiently small fixed proportionality constant, and define positive-side polynomial observables

\[
A_1=\Theta\prod_{i\in L}Z_j(y_i/a_j),
\qquad
A_2=\tau_{-r_jv}\prod_{i\in R}Z_j(y_i/a_j),
\]

where \(\Theta\) reflects the observable and conjugates its coefficient. The right cluster retains a fixed fraction of its gap after this shift. Put

\[
H_{ab}(k)=\mathbb E[(\Theta A_a)\tau_{kv}A_b],
\qquad k\ge0,\quad a,b\in\{1,2\}.
\tag{11}
\]

Lattice reflection positivity and translation invariance give the first form in (7). They give the second form too: reflection in

\[
v\cdot x=c-\frac{|v|^2}{2}
\]

equals \(\tau_{-v}\theta\), so its reflected norm gives \(H(i+\ell+1)\) after a common translation. This plane is again allowed. For a coordinate vector it changes a site mirror to a bond mirror or conversely. For a primitive diagonal vector it shifts the integer intercept by one, remaining a site mirror. Coordinate bond positivity follows from the positive ferromagnetic edge factor; diagonal site positivity follows by conditioning on the fixed-plane spins. These are the inherited lattice mirror forms already used in the covariance argument.

All centers in each diagonal entry \(H_{aa}(k)\) are pairwise separated by a fixed multiple of \(\min(d,\gamma)/a_j\), uniformly in \(k\ge0\). Within a cluster this uses \(d\); between its reflected halves it uses the retained gap, which increases with \(k\). Equations (4)–(5) therefore bound \(H_{11}(k)\) and \(H_{22}(k)\), and positivity bounds the other entries. Their bounds depend on \(m,d,\gamma\), not on \(j\), \(k\), or the diameter of the external configuration.

The original moment is \(H_{12}(r_j)\). Translating the right cluster by one lattice vector \(v\) replaces it by \(H_{12}(r_j+1)\). Equation (9) proves

\[
|K_j(y+a_jV_R)-K_j(y)|\le C_{m,d,\gamma}a_j,
\tag{12}
\]

where \(V_R\) equals \(v\) on labels in \(R\) and zero on the others. The negative step follows by comparing \(r_j-1\) and \(r_j\), or by applying (12) at the shifted configuration. The estimate remains uniform throughout the chosen real neighborhood. Common translations leave \(K_j\) exactly invariant.

## Identification at a generic configuration

Call a configuration coordinate-generic if each coordinate gives distinct projections of all labeled points. Near such a configuration, all successive coordinate projection gaps stay bounded below.

Fix a coordinate and order its labels. Translating a single label by one unit in that coordinate is the composition of translating its upper cluster by one unit and the next upper cluster by minus one unit. At the two ends of the ordering, an empty cluster is omitted and the full cluster is a common translation. Thus at most two applications of (12) control each single-label coordinate step.

Discrete coordinate paths in a sufficiently small box about the generic configuration stay in a neighborhood with those same positive gaps. Consequently

\[
|K_j(y)-K_j(z)|\le C\bigl(|y-z|+a_j\bigr)
\tag{13}
\]

there, using any fixed product norm. Multilinear interpolation changes the floor extension by \(O(a_j)\) and gives uniformly bounded, uniformly Lipschitz functions on a smaller box. Their subsequential continuous limits agree with the distributional limit (6), hence with \(s_m\). This proves

\[
K_j(q_j)\longrightarrow s_m(q)
\quad\text{whenever }q_j\to q
\text{ and }q\text{ is coordinate-generic}.
\tag{14}
\]

Only coordinate cuts are used in this step, so there is no finite-index sublattice issue.

## Passing a projection tie

Fix an arbitrary separated configuration \(p\). Let \(V\) be the span of its strict allowed-mirror cut vectors and common translations, and choose a basis from those finitely many vectors. The [reachability proof](higher-point-analyticity.md#reaching-a-generic-point-through-stable-cuts) shows that \(p+V\) contains coordinate-generic points arbitrarily close to \(p\).

Recall the elementary reason. If two distinct points tie in coordinate \(i\), some other coordinate \(\ell\) separates them. A threshold for the normal \(e_i+e_\ell\), avoiding every projected point, separates this pair and defines a strict cut whose motion changes their \(i\)-projection difference. Thus \(p+V\) is contained in none of the finitely many coordinate-tie hyperplanes.

Choose a fixed small coefficient vector \(t=(t_1,\ldots,t_D)\) such that

\[
q=p+\sum_{\ell=1}^Dt_\ell V_\ell
\]

is generic. The coefficients can be arbitrarily small because the chosen cut vectors form a basis of \(V\). Keep their total size small enough that every partial translation remains inside one neighborhood of \(p\) where all the chosen cuts retain their strict gaps.

For any lattice configurations \(p_j\to p\), implement these translations using integer multiples of \(a_jV_\ell\), rounding \(t_\ell/a_j\) to the nearest integer. The resulting \(q_j\) tends to \(q\). Telescoping (12) along the entire path yields

\[
|K_j(p_j)-K_j(q_j)|
\le C_p\sum_{\ell=1}^D|t_\ell|+O(a_j).
\tag{15}
\]

The constant \(C_p\) is fixed by the stable cuts at \(p\). It does not worsen when the newly created generic gaps at \(q\) are small. Applying (14) for this fixed \(q\) gives

\[
\limsup_j|K_j(p_j)-s_m(p)|
\le C_p\sum_\ell|t_\ell|+|s_m(q)-s_m(p)|.
\]

Let the coefficients tend to zero through generic choices. Continuity of \(s_m\), already supplied by the finite-mirror analytic theorem, makes the right side tend to zero. Thus convergence holds for every sequence \(p_j\to p\), including every tied configuration.

If (2) failed on a compact set, choose lattice configurations with a uniformly positive error and take a convergent subsequence in that compact set. The preceding sequential conclusion and continuity of \(s_m\) contradict the error. This proves (2), and the floor extension follows by rounding and the same continuity.

No multivariate analytic interpolation of lattice data is used. Analyticity is used only for the continuity of the already identified limiting representative; stable real cut paths transfer lattice values to a generic point.

## A pointwise current consequence

Suppose the limiting covariance has no contact term and is nonzero. Its function \(C_0\) is strictly positive at every nonzero point by [the positive mass representation](radial-mass-representation.md). Let \(u_4=s_4-\sum_{\pi}\prod_{\{i,\ell\}\in\pi}C_0(y_i-y_\ell)\). Write the current connection probability with the free-box exhaustion convention of [the current criterion](non-gaussian-route.md): take that limit at fixed lattice sources first. No continuity of a global connectivity event under merely local current convergence is used. The exact switching identity and (2) give locally uniform convergence of the original two-source-pair connection probability:

\[
\mathbf P^{x_1x_2,x_3x_4}
(x_1\leftrightarrow x_3\text{ in }n_1+n_2)
\longrightarrow
p(y)=\frac{-u_4(y)}
{2C_0(y_1-y_2)C_0(y_3-y_4)}
\tag{16}
\]

whenever \(a_jx_i\to y_i\) with distinct limits. This is the unaugmented current event of [the non-Gaussian criterion](non-gaussian-route.md). The limit \(p\) is real analytic and takes values in \([0,1]\).

In this contact-free case, either \(X\) is Gaussian and \(p\) vanishes identically, or \(p\) is positive on an open dense subset of configuration space and its zero set has Lebesgue measure zero. Indeed, pairing domination with a locally integrable covariance makes every moment measure absolutely continuous: each Wick term is a product on disjoint pairs of variables, hence locally integrable. This is the [correlation-measure argument](correlation-measure.md) with \(C_0\) in place of the Riesz kernel. Thus a nonzero fourth defect cannot be supported only on collision sets. Fourth-defect detection for Ising limits and the identity theorem on the connected space \(\operatorname{Conf}_4(\mathbb R^3)\) give the dichotomy. A nonzero real-analytic function has a null zero set.

No argument here selects either alternative or proves a positive connection probability. The result turns any future separated current estimate into a statement about the actual pointwise limiting event and prevents its nonzero analytic defect from being confined to a special open region.

## Review

The stable-cut passage through projection ties was independently checked at the derivation stage. The conformal-route owner, compactness-route owner, and a separate normalization reviewer each read and passed the complete written proof. Their checks covered the discrete matrix moment lemma and its null quotient, shifted coordinate and diagonal mirrors, unequal cluster degrees, every normalization factor, local moment-distribution identification, generic lattice interpolation, the fixed-constant tie detour, and the contact-free current consequence. The free-box convention for the current probability was made explicit after review.
