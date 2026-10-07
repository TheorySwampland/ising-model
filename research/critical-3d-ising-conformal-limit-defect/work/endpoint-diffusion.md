# A diffuse conditional endpoint law

Research date: 2026-10-08. The four source profiles remain fixed nonzero nonnegative functions \(f_i\in C_c^\infty(\mathbb R^3)\), with pairwise disjoint compact supports. The state remains the homogeneous critical nearest-neighbor Ising free state on \(\mathbb Z^3\). No radial assumption is needed.

## Result

Put
\[
w_{i,R}(x)=b_R f_i(x/R),\qquad
M_{i,R}=\sum_xw_{i,R}(x)\sigma_x,\qquad b_R>0,
\]
and write
\[
Q(x_1,x_2,x_3,x_4)=-U_4(x_1,x_2,x_3,x_4)\ge0,
\]
\[
D_R=\sum_{\mathbf x}\left(\prod_iw_{i,R}(x_i)\right)Q(\mathbf x)>0.
\]
The first endpoint of the original four-source current mixture, conditioned on joining of its two source pairs, has marginal
\[
\pi_{1,R}(x)=
\frac{w_{1,R}(x)
\sum_{x_2,x_3,x_4}\prod_{j=2}^4w_{j,R}(x_j)
Q(x,x_2,x_3,x_4)}
{D_R}.
\tag{1}
\]
This formula also defines its critical-state limit entirely through finite spin moments. The other endpoint marginals are defined by permutation.

For every \(\varepsilon>0\), there are constants \(C_\varepsilon,R_\varepsilon\), depending on the fixed profiles and \(\varepsilon\), but not on \(R\) or \(b_R\), such that
\[
\boxed{\quad
\max_{1\le i\le4}\sup_x\pi_{i,R}(x)
\le C_\varepsilon R^{-3+\varepsilon},
\qquad R\ge R_\varepsilon.
\quad}
\tag{2}
\]
More explicitly, for each integer \(k\ge1\),
\[
\sup_x\pi_{i,R}(x)
\le C_k R^{-3+18/(k+3)},
\qquad R\ge R_k.
\tag{3}
\]

Consequently, for every lattice or Euclidean ball of radius \(r\ge0\),
\[
\boxed{
\sup_{i,z}\pi_{i,R}(B(z,r))
\le C_\varepsilon(r+1)^3R^{-3+\varepsilon}.
}
\tag{4}
\]
For each fixed \(0<\delta<1\), choosing \(\varepsilon=\delta\) gives
\[
\sup_{i,z}\pi_{i,R}\bigl(B(z,R^{1-\delta})\bigr)
\le C_\delta R^{-2\delta}\longrightarrow0.
\tag{5}
\]
The same bound holds for the probability that two independent draws from one endpoint marginal lie within this distance of one another. Independence here refers to two draws from the marginal, not to two endpoints in the same current configuration.

These are genuine critical-scale diffuse estimates. They do not assert a bounded macroscopic limiting density: concentration on a radius such as \(R/\log R\) is not excluded by (5). No positive normalized fourth-cumulant limit is assumed.

## Fixed-scale normalization and the polynomial lower bound

The current interpretation of (1) follows from the same exact switching normalization as in [shifted-current-seed.md](shifted-current-seed.md). In a finite free box, the source tuple has unconditioned weight proportional to
\(\prod_iw_{i,R}(x_i)G(x_1,x_2)G(x_3,x_4)\).
Its joining probability for a fixed tuple is
\[
\frac{Q(x_1,x_2,x_3,x_4)}
     {2G(x_1,x_2)G(x_3,x_4)}.
\]
Conditioning therefore leaves tuple weights \(\prod_iw_{i,R}(x_i)Q(\mathbf x)/D_R\), which gives (1). Fix \(R\) first and pass the finitely many spin moments through free-box exhaustion. No limiting nonlocal current event is needed.

Only the already proved polynomial lower bound is needed:
\[
\boxed{D_R\ge cb_R^4R^6.}
\tag{6}
\]
Indeed, the source-star inequality gives
\[
Q(x_1,x_2,x_3,x_4)
\ge2G(x_1,x_2)G(x_1,x_3)G(x_1,x_4).
\]
Every relevant distance is at most \(CR\). The classical critical lower estimate \(G(x,y)\ge c(1+\|x-y\|_\infty)^{-2}\) therefore bounds this seed below by \(cR^{-6}\). Each fixed nonzero nonnegative profile has \(\sum_xf_i(x/R)\asymp R^3\), proving (6). The primary two-point input and source-star proof are recorded in [collective-response-transfer.md](collective-response-transfer.md). The pointwise upper bound
\[
0\le Q(\mathbf x)\le2
\tag{7}
\]
follows from switching and \(G\le1\).

Neither (6) nor (7) is a continuum-amplitude assumption. The common coefficient \(b_R\) cancels from the endpoint law and from every estimate below.

## A positive smooth interpolation

Translation invariance is used only in the infinite critical state. For \(u_1=0\) and \(u_2,u_3,u_4\in\mathbb Z^3\), write \(Q(0,\mathbf u)=Q(0,u_2,u_3,u_4)\), and define
\[
H_R(t)=
\frac{R^3b_R^4}{D_R}
\sum_{u_2,u_3,u_4}
Q(0,\mathbf u)\prod_{i=1}^4 f_i(t+u_i/R),
\qquad t\in\mathbb R^3.
\tag{8}
\]
At lattice sampling points,
\[
H_R(x/R)=R^3\pi_{1,R}(x).
\tag{9}
\]
This follows by substituting \(x_j=x+u_j\) in (1). No correlation function at nonlattice sites is introduced: all \(Q(0,\mathbf u)\) remain fixed lattice coefficients. The parameter \(t\) only provides a smooth extension of the same endpoint array.

The extension is nonnegative and supported in the fixed compact support of \(f_1\). A single index set, independent of \(t\), suffices for the entire sum and all its derivatives. In fact, if a product of derivatives is nonzero, then
\[
t\in\operatorname{supp}f_1,\qquad
u_j/R\in\operatorname{supp}f_j-\operatorname{supp}f_1.
\]
Thus each \(u_j\) lies in a fixed \(O(R)\) box, and there are \(O(R^9)\) possible triples. Smooth derivatives have support within the original profile supports. The disjoint supports also exclude coincident marked coordinates whenever such a product is nonzero; the underlying spin bounds are valid with repeated marks as well.

Differentiate only the four fixed profiles in (8). Equations (6)–(7), the finite index count, and fixed derivative seminorms give, for every fixed multiindex \(\alpha\),
\[
\boxed{
\|\partial^\alpha H_R\|_\infty\le C_\alpha R^6.
}
\tag{10}
\]
The power \(6\) is independent of the derivative order. Indeed the numerator contains \(R^3b_R^4\), the index count contributes \(R^9\), and the denominator is at least \(cb_R^4R^6\).

Positivity and normalization of (1) also give
\[
R^{-3}\sum_{x\in\mathbb Z^3}H_R(x/R)=1.
\tag{11}
\]

## From sampled mass to continuous mass

For completeness, the needed sampling estimate follows directly by periodization and integration by parts. Use
\[
\widehat H_R(\xi)=\int_{\mathbb R^3}e^{-i\xi\cdot t}H_R(t)\,dt.
\]
The function \(\sum_xH_R((x+s)/R)\) is smooth and one-periodic in each coordinate of \(s\). Its Fourier coefficient at \(n\in\mathbb Z^3\) is \(R^3\widehat H_R(2\pi Rn)\), by a change of variables over the translated cells. Evaluating its absolutely convergent Fourier series at \(s=0\) yields
\[
R^{-3}\sum_xH_R(x/R)
=\sum_{n\in\mathbb Z^3}\widehat H_R(2\pi Rn).
\tag{12}
\]

For \(n\ne0\), integrate by parts \(m\) times in a coordinate with largest \(|n_j|\). The fixed support and (10) give
\[
|\widehat H_R(2\pi Rn)|
\le C_m R^{6-m}|n|^{-m}.
\]
For \(m>3\), this is summable in \(n\). Combining (11)–(12), and choosing \(m=8\), proves
\[
\int H_R(t)\,dt=1+O(R^{-2}).
\tag{13}
\]
Since \(H_R\ge0\), this is also its \(L^1\) norm. In particular, \(\|H_R\|_1\le2\) for all sufficiently large \(R\). The estimates use a fixed derivative order before taking \(R\to\infty\).

## High-order interpolation

Fix an integer \(k\ge1\). There exists a compact smooth signed kernel \(\psi_k\) with integral one and
\[
\int y^\alpha\psi_k(y)\,dy=0
\quad(1\le|\alpha|<k).
\tag{14}
\]
One elementary construction takes \(k\) distinct positive dilations of a fixed unit-integral bump. Choose their coefficients so their zeroth sum is one and their dilation-power sums of orders \(1,\ldots,k-1\) are zero. The Vandermonde system is invertible; every multivariate moment of a given total degree acquires the corresponding dilation-power factor.

Put \(\psi_{k,h}(y)=h^{-3}\psi_k(y/h)\). Taylor's formula and (14) imply
\[
\|H_R-H_R*\psi_{k,h}\|_\infty
\le C_k h^k\max_{|\alpha|=k}\|\partial^\alpha H_R\|_\infty.
\]
Meanwhile,
\[
\|H_R*\psi_{k,h}\|_\infty
\le \|\psi_k\|_\infty h^{-3}\|H_R\|_1.
\]
The kernel may be signed; positivity is required of \(H_R\) only to identify its controlled integral with its \(L^1\) norm. Equations (10) and (13) therefore give
\[
\|H_R\|_\infty\le C_k(h^{-3}+R^6h^k).
\]
Taking \(h=R^{-6/(k+3)}\) yields
\[
\boxed{\|H_R\|_\infty\le C_kR^{18/(k+3)}.}
\tag{15}
\]
Together with (9), this proves (3), hence (2). The argument applies to each endpoint after relabeling. Multiplying the atom bound by the number of lattice sites in a ball proves (4)–(5).

## Size and entropy of the endpoint law

Each marginal is supported on at most \(CR^3\) sites. Normalization and Cauchy–Schwarz give
\[
\sup_x\pi_{i,R}(x)\ge cR^{-3},
\qquad
\sum_x\pi_{i,R}(x)^2\ge cR^{-3}.
\]
The second quantity is at most the largest atom. Combining these lower bounds with (2) gives the sharp logarithmic exponents
\[
\boxed{
\sup_x\pi_{i,R}(x)=R^{-3+o(1)},
\qquad
\sum_x\pi_{i,R}(x)^2=R^{-3+o(1)}.
}
\tag{16}
\]
Likewise the Shannon entropy satisfies
\[
-\sum_x\pi_{i,R}(x)\log\pi_{i,R}(x)
=3\log R+o(\log R).
\tag{17}
\]
Its upper bound is the logarithm of the support cardinality, and its lower bound follows from minus the logarithm of the largest atom.

These statements concern the normalized source endpoint conditioned on joining. They do not lower-bound \(D_R\) beyond (6), construct a continuum field, or imply that any macroscopic weak limit of the endpoint law is nonatomic.

The [joint endpoint theorem](joint-endpoint-geometry.md) adds a uniform conditional atom bound and relative-coordinate nonconcentration. It proves the needed convolution comparison for arbitrary fixed nonnegative smooth profiles, with an arbitrarily small power loss and no radial assumption.

## Verification

The more general finite source-transport comparison and the complete interpolation argument are recorded in [endpoint-ballmass.md](../msg/endpoint-ballmass.md). The [independent written audit](../msg/endpoint-ballmass-review.md) passed that proof and this canonical version, including the simpler polynomial lower input, fixed index set, elementary periodization, dilation-based signed kernel, and final diffuse estimate. Its explicit large-\(R\) quantifier clarification is included above. The critical polynomial lower input was already independently checked in the source-star note. No numerical test or unknown scaling exponent is used.
