# Radial shell occupation and the source-transport limitation

Research date: 2026-10-08. This note concerns the same critical free state and fixed smooth nonnegative probes as [the shifted-source seed](../work/shifted-current-seed.md). It establishes an unconditional linear occupation bound for an annulus excluding every source. It also gives an explicit scalar witness showing why the full-correlator source comparison, even combined with the radial convolution bound, cannot by itself upgrade that conclusion to a superlinear power.

## Fixed shell

Write

\[
w_{i,R}(x)=b_R f_i(x/R),\qquad
f_1(u)=\varphi(|u-u_0|_2),
\]

where \(\varphi\) is nonzero, nonnegative, smooth, compactly supported, and nonincreasing. Let \(\rho\) be its support radius. Thus the support of \(f_1\) is the closed ball of radius \(\rho\) about \(u_0\). The other three fixed compact supports are disjoint from that ball, so

\[
d_*:=\min_{2\le i\le4}\operatorname{dist}(u_0,\operatorname{supp}f_i)>\rho.
\]

Choose fixed numbers

\[
\rho<r_-<r_+<d_*,\qquad
\Omega_R=\{z\in\mathbb Z^3:r_-R\le |z-Ru_0|_2<r_+R\}.
\tag{1}
\]

This is a source-excluding annulus of cardinality comparable to \(R^3\). Both its width and its distance from the first source are positive fixed multiples of \(R\). No source profile is translated, enlarged, or replaced.

In a finite connected free box containing the probes and annulus, let \(E_4\) be the joining event in the original source-current mixture. Let \(N_{\Omega_R}\) count vertices of the joining component in \(\Omega_R\), as in the linked seed note.

## Deterministic crossing bound

Every current pair in \(E_4\) has a nearest-neighbor path in its union from its first marked source \(x_1\) to its second marked source \(x_2\). These satisfy

\[
|x_1-Ru_0|_2\le\rho R<r_-R,
\qquad
|x_2-Ru_0|_2\ge d_*R>r_+R.
\]

Take a simple such path. Euclidean distance from \(Ru_0\) changes by at most one across each edge. Before its first vertex of radius at least \(r_+R\), consider its last vertex of radius below \(r_-R\). The intervening vertices belong to \(\Omega_R\), are distinct, and number at least \((r_+-r_-)R-2\). Consequently, for every sufficiently large free box,

\[
\boxed{
E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
\ge (r_+-r_-)R-2.
}
\tag{2}
\]

Positive lattice couplings and nonzero source weights make the conditioning event have positive probability in sufficiently large connected boxes. The estimate is pointwise on that event; it uses no correlation estimate and no claim about infinite-volume current laws. In particular,

\[
\boxed{
\liminf_{\Lambda\uparrow\mathbb Z^3}
E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
\ge cR.
}
\tag{3}
\]

This bound does not contradict a bubble-sized occupation upper bound for this shell: the ordinary infrared estimate gives only \(B_{CR}\le C'R\). The superlinear source-containing-window bound from the linked note does not transfer through path geometry alone.

## What the shifted seed transfers directly

Keep all three other source profiles fixed and put

\[
F_R(z)=\sum_xw_{1,R}(x)G(x,z),\qquad
q_R(z)=-\kappa(\sigma_z,M_2,M_3,M_4),\qquad
D_R=\sum_xw_{1,R}(x)q_R(x).
\]

The finite-box shifted seed, followed by the fixed-\(R\) spin-moment limit, gives

\[
\liminf_{\Lambda\uparrow\mathbb Z^3}
E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
\ge \frac{\sum_{z\in\Omega_R}F_R(z)q_R(z)}{D_R}.
\tag{4}
\]

The fixed-scale denominator is positive, as proved in the seed note. Equation (4) therefore makes no nonlocal current-event convergence assumption.

The [exact source comparison](shifted-source-transport.md) says

\[
q_R(z)\ge G(z,x)q_R(x).
\tag{5}
\]

Set \(W_R=\sum_xw_{1,R}(x)\) and

\[
A_R(z)=\sum_{x:w_{1,R}(x)>0}\frac{w_{1,R}(x)}{G(z,x)}.
\]

All denominators are positive. Multiplying the reversed form \(q_R(x)\le q_R(z)/G(z,x)\) by \(w_{1,R}(x)\) and summing gives the exact elimination

\[
q_R(z)\ge\frac{D_R}{A_R(z)},\qquad
\liminf_\Lambda E[N_{\Omega_R}\mid E_4]
\ge\sum_{z\in\Omega_R}\frac{F_R(z)}{A_R(z)}.
\tag{6}
\]

For a fixed target \(z\), the ratio \(1/A_R(z)\) is sharp under the full collection of transport comparisons, including the pointwise occupation constraint. Indeed, \(h^{(z)}(u)=1/G(z,u)\) satisfies those comparisons by GKS, has source normalizer \(A_R(z)\), and has \(h^{(z)}(z)=1\). Moreover, \(G(z,u)\ge G(z,x)G(x,u)\) implies \(F_R(u)h^{(z)}(u)\le A_R(z)\). Different targets need not have the same extremizer; the global witness below handles their simultaneous sum.

Because every source-to-shell displacement is at most \(CR\), the classical all-direction lower bound \(G(x,z)\ge cR^{-2}\) implies

\[
F_R(z)\ge cW_RR^{-2},\qquad
A_R(z)\le CW_RR^2,
\qquad
\sum_{z\in\Omega_R}\frac{F_R(z)}{A_R(z)}\ge\frac cR.
\tag{7}
\]

The stronger scalar input from [the susceptibility proof](../../critical-3d-ising-conformal-limit/work/susceptibility-bound.md) gives, using MMS and fixed-ratio susceptibility comparison,

\[
\min_{\substack{x\in\operatorname{supp}w_{1,R}\\z\in\Omega_R}}
G(x,z)
\ge\frac{c}{\chi_R+R\sqrt{\chi_R}}
\ge\frac{c'}{R\sqrt{\chi_R}}.
\]

Here the last step uses \(\chi_R\le CR^2\). Hence the lower certificate in (6) obeys

\[
\sum_{z\in\Omega_R}\frac{F_R(z)}{A_R(z)}
\ge c\frac{R}{\chi_R}.
\tag{8}
\]

Neither (7) nor (8) improves the direct crossing bound (2). In particular, \(\chi_R\ge cR^{4/3}\) does not turn (8) into a growing power: it is a lower bound on the denominator, not an upper bound.

## Explicit transport witness

There is a stronger reason that iterating or globally optimizing the source comparisons cannot force a superlinear result from these scalar constraints. Let

\[
S_R=\{x:w_{1,R}(x)>0\},\qquad
h_R(z)=\max_{x\in S_R}G(z,x).
\tag{9}
\]

This auxiliary function is not asserted to be the actual smeared fourth cumulant. It is a witness for the precise collection of scalar constraints under discussion.

First, \(0<h_R\le1\), and \(h_R(x)=1\) for \(x\in S_R\). By GKS,

\[
G(y,x)\ge G(y,z)G(z,x)
\]

for every \(x,y,z\). Taking the maximum over \(x\in S_R\) yields every exact transport comparison, in both directions:

\[
h_R(y)\ge G(y,z)h_R(z).
\tag{10}
\]

Its source normalizer is exactly

\[
D_R^{(h)}=\sum_xw_{1,R}(x)h_R(x)=W_R.
\]

It also satisfies the pointwise occupation constraint furnished by the shifted seed and \(\mathcal T_z\le D_R/2\):

\[
F_R(z)h_R(z)\le W_R=D_R^{(h)}.
\tag{11}
\]

The radial convolution theorem \(F_R\ge c\chi_Rw_{1,R}\) and all properties of the true covariance \(G\), including susceptibility bounds and any regular-scale selection, remain unchanged. The auxiliary collision-conditioned endpoint distribution is \(w_{1,R}/W_R\); it satisfies the existing endpoint-spread bound as well, since its maximum is \(O(R^{-3})\) and \(\chi_R\le CR^2\).

On \(\Omega_R\), every \(z\) lies at distance at least \((r_--\rho)R\) from \(S_R\). The ordinary infrared bound therefore gives

\[
h_R(z)\le\frac CR,\qquad
F_R(z)\le\frac{CW_R}{R}.
\]

Consequently,

\[
\boxed{
\frac{\sum_{z\in\Omega_R}F_R(z)h_R(z)}{D_R^{(h)}}
\le CR.
}
\tag{12}
\]

Thus nonnegativity, the exact normalizer, every full-correlator source comparison, the pointwise bound (11), the radial convolution theorem, and the known covariance estimates admit a shifted-seed numerator of at most linear size outside the source. No superlinear lower bound on that numerator follows from this collection of inputs alone. This witness does not place an upper bound on the actual conditional occupation or actual fourth cumulant, and it need not satisfy additional Ising identities involving the other three probes.

The simpler eliminated certificate in (6) itself has the same ceiling without a witness: infrared separation gives \(A_R(z)\ge cW_RR\) and \(F_R(z)\le CW_R/R\), so its sum is at most \(CR\).

## Product certificate consequence

Let \(c_{R,\Lambda}=E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]\), \(L_{R,\Lambda}=\sum_{z\in\Omega_R}\prod_{i=1}^4F_i^\Lambda(z)\), and \(V_{*,R}=\sqrt{\prod_i\langle M_i^2\rangle}\). The product-seed certificate is \(2L_{R,\Lambda}/c_{R,\Lambda}\). Combining (2) with the previously proved smooth-probe bound

\[
\sup_zF_i(z)^2\le C_i\frac{\chi_R}{R^3}\langle M_i^2\rangle
\]

and \(|\Omega_R|\le CR^3\) gives

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\frac{2L_{R,\Lambda}}{c_{R,\Lambda}V_{*,R}}
\le C\left(\frac{\chi_R}{R^2}\right)^2\le C'.
\tag{13}
\]

Thus linear shell crossing alone does not establish the vanishing \(C/R\) ceiling proved for the source-containing window. Equation (13) would vanish along a sequence satisfying \(\chi_R/R^2\to0\); that extra conclusion is not assumed or proved here.

## Remaining input

The concrete unconditional conclusion for the source-excluding annulus is (3). A stronger power would require an additional property of the actual three-probe function \(q_R\), or a direct current-cluster estimate. A source-exit comparison strong enough to relate its exterior mass to its interior mass would qualify; it has not been proved here. Ordinary GKS source transport and regular-scale covariance information do not provide that property.

The complete note passed a [separate written review](radial-shell-occupation-review.md) of the path count, transport elimination, scalar witness, normalization, and limit scope. No numerical test was used.
