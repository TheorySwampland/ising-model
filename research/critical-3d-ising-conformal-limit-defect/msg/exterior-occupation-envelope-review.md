# Exterior occupation envelope audit

Research date: 2026-10-08. This independent audit checks a scalar obstruction to inferring source-excluding occupation from positive source transport, exact repeated-label values, the switching upper bound, and the factor-four occupation sandwich. The construction below uses one scale-independent kernel and one scale-independent four-source function in each example. It does not construct an Ising state or a random-current component law.

## Verdict

Both proposed behaviors are consistent with the stated scalar inequalities. For the same fixed four smooth source profiles and the same separating collar, one example has scalar occupation of order \(R\), and another has occupation of order \(R^3\). Both have fully diffuse conditional endpoint and joint source laws. Thus these scalar inputs alone imply neither superlinear collar occupation nor a subvolume upper bound.

The scope restriction is essential: these are countermodels for the listed scalar inequalities, not counterexamples concerning the actual critical Ising fourth cumulant. In particular, no current law, exact random-domain clearing law, or connected random subset is supplied.

## Kernel and source geometry

Use
\[
g(x,y)=\frac1{1+\|x-y\|_1},\qquad x,y\in\mathbb Z^3.
\tag{E1}
\]
It is symmetric, translation invariant, invariant under the cubic group, and has \(g(x,x)=1\). The triangle inequality gives the multiplicative comparison
\[
g(x,z)g(z,y)\le g(x,y).
\tag{E2}
\]
It is also a positive semidefinite covariance kernel: write
\[
g(x,y)=\int_0^1t^{\|x-y\|_1}\,dt,
\]
where each integrand is the product of three positive semidefinite one-dimensional kernels \(t^{|m-n|}\). This positivity does not assert compatibility with the four-source functions constructed below.

The two-point powers satisfy
\[
c(1+\|x-y\|_\infty)^{-2}\le g(x,y)
\le C(1+\|x-y\|_\infty)^{-1},
\qquad \chi_R:=\sum_{\|x\|_\infty\le R}g(0,x)\asymp R^2.
\tag{E3}
\]
The kernel is decreasing in \(\ell^1\) distance. Its cube convolution bounds, including the smooth-profile coercivity used in the joint-source theorem, therefore follow by the same cube-layer argument; there is no missing two-point obstruction in this example.

Fix
\[
\eta=\frac1{100},\qquad a_j=10(j-1)e_1,
\qquad S_j(s)=\{x\in\mathbb Z^3:\|x-sa_j\|_\infty\le\eta s\},
\]
\[
\Omega_s=\{z\in\mathbb Z^3:s\le\|z\|_\infty\le2s\}.
\tag{E4}
\]
Choose fixed nonzero nonnegative \(f_j\in C_c^\infty(\mathbb R^3)\) supported inside the cube of radius \(\eta\) about \(a_j\), and set \(w_{j,R}(x)=b_Rf_j(x/R)\), with arbitrary \(b_R>0\). The collar \(\Omega_R\) is disjoint from every source support. It surrounds the first source and lies strictly before the other three source windows. Its cardinality is of order \(R^3\).

For \(s\ge1\), let \(\mathscr L_s\) consist of all tuples with one point in each \(S_j(s)\), together with all their common lattice translations, permutations, and cubic images. Let \(\mathscr H_s\) instead be the corresponding closure of
\[
\{(h,y_2,y_3,y_4):h\in\Omega_s,\ y_j\in S_j(s),\ j=2,3,4\}.
\tag{E5}
\]
Real scales \(s\ge1\) are allowed. Every seed tuple in either family has \(\ell^1\) diameter at most \(40s\). The use of all scales is what makes the resulting four-source functions independent of \(R\).

## Envelope and exact scalar property

For either seed family \(\mathscr S=\mathscr L\) or \(\mathscr H\), define
\[
B(\mathbf x)=2\sup_{h\in\mathbb Z^3}\prod_{i=1}^4g(x_i,h),
\]
\[
E_{\mathscr S}(\mathbf x)
=c_0\sup_{s\ge1}\sup_{\mathbf y\in\mathscr S_s}
s^{-2}\prod_{i=1}^4g(x_i,y_i),
\qquad Q_{\mathscr S}=\max\{B,E_{\mathscr S}\},
\tag{E6}
\]
where \(0<c_0\le2/41^2\). An empty seed set contributes zero. These are bounded nonnegative functions; symmetry and translation and cubic invariance follow from the seed closure.

Every seed amplitude is below every switching normalization:
\[
c_0s^{-2}\le2\min_{ij\mid k\ell}g(y_i,y_j)g(y_k,y_\ell).
\tag{E7}
\]
Indeed, each seed pair distance is at most \(40s\), and \(1+40s\le41s\) for \(s\ge1\). Multiplying (E7) by the four transport factors and applying (E2) along the paths \(x_i,y_i,y_j,x_j\) proves
\[
\boxed{0\le Q_{\mathscr S}(\mathbf x)
\le2\min_{ij\mid k\ell}g(x_i,x_j)g(x_k,x_\ell).}
\tag{E8}
\]
The same bound for \(B\) follows by applying (E2) through its hub. Termwise application of (E2) also gives every coordinate transport:
\[
\boxed{g(x_i,z)Q_{\mathscr S}(\mathbf x^{i\to z})
\le Q_{\mathscr S}(\mathbf x).}
\tag{E9}
\]
Taking suprema and then a maximum preserves this inequality.

Every repeated-label value is exact. At \((u,u,v,w)\), the hub \(h=u\) gives
\[
B(u,u,v,w)\ge2g(u,v)g(u,w),
\]
while (E8), using the pairing \((u,v)\mid(u,w)\), gives the reverse upper bound. Hence
\[
\boxed{Q_{\mathscr S}(u,u,v,w)=2g(u,v)g(u,w).}
\tag{E10}
\]
This includes all higher coincidences. Arbitrary translated seed tuples and intermediate coordinate coincidences cause no exception.

## Linear-occupation geometry

Consider \(Q_{\mathscr L}\). On an original source tuple \(x_j\in S_j(R)\), the direct seed at \(s=R\) and (E8) imply
\[
Q_{\mathscr L}(x_1,x_2,x_3,x_4)\asymp R^{-2}.
\tag{E11}
\]
For every \(z\in\Omega_R\), every distinguished index \(i\), and the other three source points in their original windows, the shifted tuple has all pair distances at least \((1-\eta)R\) in \(\ell^\infty\) norm and diameter at most \((32+\eta)R\). Consequently its hub envelope satisfies
\[
B(\mathbf x^{i\to z})\asymp R^{-3}.
\tag{E12}
\]
For the upper bound, any hub is within half the minimum pair distance of at most one source; the other three kernel factors are \(O(R^{-1})\). For the lower bound, choose one source as the hub.

It remains to bound every transported seed in (E6). Put \(\delta=1/4\). If \(s\le R/100\), a low seed has diameter at most \((30+2\eta)s\le0.3002R\). At most one matching displacement can be less than \(0.34R\), because two such displacements would force a target pair distance below
\[
(0.68+0.3002)R<(1-\eta)R.
\]
At least three factors are therefore \(O(R^{-1})\). Since \(s^{-2}\le1\), the transported seed is \(O(R^{-3})\).

For \(s\ge R/100\), it suffices to prove that every matching has some displacement at least \(\delta R\). Then \(s^{-2}\le10^4R^{-2}\) and that one displacement gives the required \(O(R^{-3})\) bound. For these geometric upper bounds, allow an arbitrary real common translation of the seed cubes. This enlarges the allowed matchings and therefore still bounds the lattice-translation envelope. It also permits reversal of a seed axis when the scale is not an integer.

If \(i\ne1\), the shifted tuple contains \(x_1\) and \(z\), whose distance is at most \((2+\eta)R\), and its diameter is at least \((20-2\eta)R\). A matching whose four displacements were less than \(\delta R\) would imply simultaneously
\[
s\le\frac{2+\eta+2\delta}{10-2\eta}R<0.252R,
\qquad
s\ge\frac{20-2\eta-2\delta}{30+2\eta}R>0.648R.
\tag{E13}
\]
This is impossible, regardless of seed orientation.

For \(i=1\), first rule out a seed axis perpendicular to \(e_1\). Its minimum diameter and the target maximum diameter would force
\[
s\le\frac{32+\eta+2\delta}{30-2\eta}R<1.1R.
\]
The seed's first-coordinate range is then at most \(2\eta s<0.022R\), whereas the target first-coordinate range is at least \((28-\eta)R\). Errors smaller than \(\delta R\) cannot bridge this difference. Reverse the label order for a seed axis \(-e_1\) and absorb its offset into the allowed real common translation, so it suffices to treat axis \(+e_1\).

The target first-coordinate order is \(z,x_2,x_3,x_4\). A close matching must preserve this order. Write the matched low seed as \(t+(y_1,y_2,y_3,y_4)\), with \(y_j\in S_j(s)\). Matching \(x_2,x_4\) to \(t+y_2,t+y_4\) gives
\[
20|s-R|\le2\eta(s+R)+2\delta R,
\qquad
s\le\frac{20+2\eta+2\delta}{20-2\eta}R<1.0271R.
\tag{E14}
\]
The match of \(x_2\) bounds the common translation by
\[
\|t\|_\infty\le10|s-R|+\eta(R+s)+\delta R.
\]
The match of \(z\) to \(t+y_1\) therefore implies
\[
\|z\|_\infty
\le10|s-R|+\eta R+2\eta s+2\delta R
\le\eta(2R+3s)+3\delta R<0.801R,
\tag{E15}
\]
contradicting \(z\in\Omega_R\). This treats every scale, translation, permutation, and cubic image. Together with (E12), it proves
\[
\boxed{Q_{\mathscr L}(\mathbf x^{i\to z})\asymp R^{-3}
\quad(z\in\Omega_R,\ 1\le i\le4).}
\tag{E16}
\]

## Volume-occupation geometry

Now use \(Q_{\mathscr H}\). The direct high seed gives, uniformly in \(z\in\Omega_R\),
\[
\boxed{Q_{\mathscr H}(z,x_2,x_3,x_4)\asymp R^{-2}.}
\tag{E17}
\]
The upper bound is (E8), since the shifted sources remain macroscopically separated.

On an original source tuple, the hub envelope is of order \(R^{-3}\). We show that its high transport envelope is at most this order. For \(s\le R/100\), the high seed diameter is at most \((32+\eta)s\le0.3201R\), while every original target pair distance is at least \((10-2\eta)R\). At least three matching displacements are at least \(0.34R\), by the same triangle argument as before. This gives the required bound.

For \(s\ge R/100\), again suppose that every matching displacement is smaller than \(\delta R\). A seed axis perpendicular to \(e_1\) is impossible: its second and fourth regular source points are separated by at least \((20-2\eta)s\) in that perpendicular coordinate, whereas all target coordinates in that direction lie in an interval of length \(2\eta R\). Thus
\[
s\le\frac{2\eta+2\delta}{20-2\eta}R<0.027R.
\]
On the other hand, comparison of target and seed diameters gives
\[
s\ge\frac{30-2\eta-2\delta}{32+\eta}R>0.92R,
\]
a contradiction. If the axis is \(-e_1\), reflect all points and then translate by \(30Re_1\). The original target remains in the same four-cube geometry with reversed source order. It therefore suffices to consider axis \(+e_1\).

The seed first point \(h\) has first coordinate between \(-2s\) and \(2s\), while its other three points have first coordinates near \(10s,20s,30s\). A close matching is consequently order preserving. Matching the second and fourth points gives (E14), including
\[
0.973R<s<1.0271R.
\tag{E18}
\]
Write the seed as \(t+(h,y_2,y_3,y_4)\), with \(h\in\Omega_s\). The match to \(x_2\) gives the same translation bound as before. Matching \(t+h\) to \(x_1\), whose norm is at most \(\eta R\), now yields
\[
\|h\|_\infty
\le10|s-R|+\eta(2R+s)+2\delta R
\le\eta(3R+2s)+3\delta R<0.801R<s.
\tag{E19}
\]
This contradicts \(h\in\Omega_s\). Hence at least one matching displacement is at least \(\delta R\), and every high seed contribution is \(O(R^{-3})\). We have proved
\[
\boxed{Q_{\mathscr H}(x_1,x_2,x_3,x_4)\asymp R^{-3}.}
\tag{E20}
\]

## Scalar occupation sandwich

For either four-source function, define
\[
2\tau_z(\mathbf x)
=\max_{1\le i\le4}g(x_i,z)Q(\mathbf x^{i\to z}).
\tag{E21}
\]
Equations (E9) and (E10) give
\[
\prod_{i=1}^4g(x_i,z)\le\tau_z(\mathbf x)\le\frac12Q(\mathbf x).
\tag{E22}
\]
If \(z\) equals any marked source, then \(2\tau_z(\mathbf x)=Q(\mathbf x)\). Thus the exact source-inclusion value, the product lower seed, and the elementary occupation cap are all retained.

Smear against the original four source weights and write
\[
D_R=\sum_{\mathbf x}\prod_iw_{i,R}(x_i)Q(\mathbf x),
\qquad
T_R(z)=\sum_{\mathbf x}\prod_iw_{i,R}(x_i)\tau_z(\mathbf x),
\]
\[
F_{i,R}(z)=\sum_xw_{i,R}(x)g(x,z),\qquad
q_{i,R}(z)=\sum_{(x_j)_{j\ne i}}\prod_{j\ne i}w_{j,R}(x_j)
Q(\mathbf x^{i\to z}).
\tag{E23}
\]
The sum of a pointwise maximum lies between the maximum of the sums and their sum. Therefore
\[
\boxed{\max_iF_{i,R}(z)q_{i,R}(z)
\le2T_R(z)\le\sum_iF_{i,R}(z)q_{i,R}(z),
\qquad 2T_R(z)\le D_R.}
\tag{E24}
\]
These are the factor-four sandwich and the occupation cap, with all four shifted deficits coming from the same symmetric \(Q\). Define the scalar occupation profile \(p_R(z)=2T_R(z)/D_R\in[0,1]\).

For both constructions, \(F_{i,R}(z)\asymp b_RR^2\) uniformly on \(\Omega_R\). In the low example, (E11) and (E16) give
\[
D_R\asymp b_R^4R^{10},\qquad q_{i,R}(z)\asymp b_R^3R^6,
\qquad p_R(z)\asymp R^{-2}.
\]
In the high example, (E17) and (E20) give
\[
D_R\asymp b_R^4R^9,\qquad q_{1,R}(z)\asymp b_R^3R^7,
\qquad p_R(z)\asymp1.
\]
The high upper bound uses the cap in (E24). Thus
\[
\boxed{\sum_{z\in\Omega_R}p_R(z)\asymp R
\quad\text{for }Q_{\mathscr L},\qquad
\sum_{z\in\Omega_R}p_R(z)\asymp R^3
\quad\text{for }Q_{\mathscr H}.}
\tag{E25}
\]

## Diffusion and scope

In either example, \(Q\) is uniformly comparable to a single power of \(R\) on the full original source product. Consequently its normalized four-source law obeys
\[
\Pi_R(\mathbf x)=\frac{\prod_iw_{i,R}(x_i)Q(\mathbf x)}{D_R}
\le CR^{-12}\prod_if_i(x_i/R).
\tag{E26}
\]
Every endpoint marginal and every endpoint law conditioned on any subset of the other endpoints has maximum atom at most \(CR^{-3}\). Summing (E26) over the \(O(R^3)\) possible common translations gives a relative-coordinate atom bound \(CR^{-9}\). These are stronger than the endpoint and joint diffusion inputs whose sufficiency was under examination.

The constructions therefore survive exact repeated-label seeds, arbitrary positive transport from those seeds and the specified separated seeds, covariance positivity, cubic symmetry, endpoint diffusion, relative-coordinate diffusion, and the scalar factor-four sandwich. The scale-independent definition also removes a possible loophole arising from retuning a scalar function separately at each \(R\).

The remaining distinction from the actual Ising problem is substantive. The kernel (E1) is a comparison covariance, and the functions (E6) have not been shown to be jointly realizable spin moments. The scalar quantity (E21) has not been shown to be a current connectivity mass. No joint law of random-domain covariance losses is supplied; positivity of a residual in the factor-four identity would not supply such a law. The audit consequently rules out an inference from exactly the listed inequalities and diffusion conclusions, while leaving open any argument that uses further Ising structure or the exact critical covariance and cumulant together.

The research lead independently reconstructed the envelope inequalities, both matching arguments, the repeated-label values, and the smeared powers. The real-translation enlargement in the upper matching bound was made explicit so that reversing an axis does not require a real scale to produce an integer lattice offset. This does not change the scale-independent lattice envelope itself. This file is an analytic audit; no numerical experiment is used.
