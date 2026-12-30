# What the first-order conformal gap is, and what it is not

Written 2026-10-06. The uniform bridge estimate and the annealed source-response theorem prove that fixed local source changes have a vanishing effect on the actual critical four-point connection channel. They do not make the first-order special-conformal response vanish. Pointwise signed \(o(a)\) control would be sufficient for the direct derivative approach, but it is not logically necessary for a distributional Ward proof: exact summation by parts passes to a weak derivative without that rate. A new signed conservation or cancellation identity could prove its vanishing directly.

This note checks the relevant existing finite identities, supplies the complete weak passage, and separates the missing cancellation from a mere regularity estimate. No new scaling-limit construction or special-conformal invariance is claimed.

## 1. Exact mechanisms already present in the peer units

All following references are read-only at commit 34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3.

* [current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), blob 2beace67bf155cf0aff62f71cf0e680e7b92a04c: Eqs. (7)–(9) give source transport and its incident-edge sum; (12)–(14) give the exact central fourth-order Ward expression; (29)–(30) state the missing weak cancellation. I rechecked the factorial normalization, moved-source anchor convention, bridge parity, and the disjoint incident-edge pivotal budget. These are identities, not harmonicity statements.
* [source-bond-defect.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/source-bond-defect.md), blob 190b46a2dc962c57ef9db43c0267425377302817: Eqs. (12)–(16) replace an active-pair occupation response by a dipole of genuine coupling derivatives, with the stated spectator error. The proof retains the vacuum-current term and all spectator pairs. Its \(O(a^{2\Delta-1})\) divided error is conditional on the stated separated scaling bounds; it does not cancel the surviving dipole.
* [compensated-dipole.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-2/msg/compensated-dipole.md), blob 7719ca8d26e1a3db23e5dd25fcfdf0b9aa53d265: Eqs. (2)–(7) remove a two-bond contact term exactly by adding a ferromagnetic chord; (16a) proves a weak source-displacement formula by summation by parts; (17)–(20) identify a spatial energy flux and retain its uncontrolled bulk sum. I read and checked the full note, including positivity, finite-box normalization, multi-star expansion, the two-cross-pair normalizer bound, and the weak passage.
* [angular-conformal-ward.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/angular-conformal-ward.md), blob 09e57a231a92739373bbf4c4c211c220cb15d566: Eqs. (25)–(35) turn the four-point problem into the four vertex Euler equations for a fixed normalized channel; similarity supplies only their sum. I checked this reduction by the independent Gram coordinates of a nondegenerate tetrahedron. The note's contact-removal argument removes a contact-only defect after separated cancellation, not the separated defect itself.

The finite-spin Ward route also already supplies a signed generator and a vanishing product-rule error: [lattice-ward-route.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md), blob 96fb62f0b6cb06fd58c4a5f8d17dd5f6f8111fe8, Eqs. (1)–(10). Its skew-symmetry cancels an ultraviolet factor in the product remainder. It does not turn the inserted residual into zero. Thus that algebraic cancellation cannot be substituted for the missing Ward cancellation.

## 2. What symmetrization actually cancels

For one moved source \(u\), partner \(r\), and opposite pair \(s,t\), use the unshifted law \(\mathbb P^{ur,st}\). Write
\[
p=p_{ur;st},\qquad p_\pm=p_{u\pm e_\mu,r;st},\qquad
L_\pm=\frac{n_{1,\{u,u\pm e_\mu\}}}
 {J\,G(u\pm e_\mu-r)/G(u-r)}.
\]
Both \(L_\pm\) have mean one. The endpoint-response identity gives
\[
p_\pm-p=\operatorname{Cov}(L_\pm,{\bf1}_E)-R_\pm,
\qquad R_\pm\ge0.
\tag{1}
\]
The gain \(R_\pm\) is evaluated in its respective moved-source law; it is not an event probability in the original law unless transported explicitly. Consequently
\[
p_+-p_-=\operatorname{Cov}(L_+-L_-,{\bf1}_E)-(R_+-R_-),
\tag{2}
\]
whereas
\[
p_++p_--2p=
\operatorname{Cov}(L_++L_--2,{\bf1}_E)-(R_++R_-).
\tag{3}
\]
Equation (3) probes a second difference. It cannot set the first difference in (2) to zero. In particular, the two nonnegative gains add in (3). The older weighted incident-edge sum is the corresponding positive-conductance identity; it has an occupation-covariance forcing term and supplies no discrete harmonic equation.

A reflection reversing \(e_\mu\) swaps the two terms only if it also preserves the entire source-labelled law and the connection event. In the generic source configuration it moves the other sources, so the two expectations in (2) are not equal by symmetry. At reflection-invariant configurations an exact cancellation is valid, but it does not extend to arbitrary separated configurations.

There is a particularly transparent spin check in the exact homogeneous model. Put
\[
D_{x,\mu}=\sigma_x(\sigma_{x+e_\mu}-\sigma_{x-e_\mu}).
\]
Reflection gives \(\langle D_{x,\mu}\rangle=0\). For the inherited ferromagnetic range \(|\delta|\le\beta_c\), the compensated triangle construction has the exact infinite-volume density
\[
\frac{d\mu^\delta}{d\mu}=1+sD_{x,\mu},\qquad
s=\tfrac12\tanh(2\delta).
\tag{4}
\]
Its opposite-parameter density is \(1-sD_{x,\mu}\), so the equal mixture of these two measures is exactly the unperturbed measure. But their signed response is
\[
\frac{\langle F\rangle_{\delta}-\langle F\rangle_{-\delta}}{2}
=s\langle FD_{x,\mu}\rangle.
\tag{5}
\]
For \(F=\sigma_x\sigma_r\), this is
\[
s\,[G(r-x-e_\mu)-G(r-x+e_\mu)].
\tag{6}
\]
Thus the symmetric parameter average removes the signed probe, while the antisymmetric combination retains the geometric source derivative. The normalization symmetry alone does not annihilate the inserted response. Under the peer note's derivative convergence hypotheses, (6) has precisely the generally nonzero first-order derivative identified there.

The new uniform bridge bound makes the \(R_\pm\) small at zeroth order. The annealed theorem makes the whole differences in (1) small at zeroth order. Neither assertion identifies or cancels their coefficients after division by the mesh.

## 3. Complete weak summation-by-parts passage

The following deterministic lemma states the needed rate-free fact explicitly. Let \(\mathcal O\) be an open subset of a finite-dimensional configuration space \(\mathbb R^d\). Let \(P_a\) be functions on \(a\mathbb Z^d\cap\mathcal O\), uniformly bounded on compact subsets, whose piecewise-constant interpolations converge in \(L^1_{\mathrm{loc}}(\mathcal O)\) to \(P\). Locally uniform separated convergence, as in the inherited current hierarchy, is more than sufficient.

For a coordinate \(j\), define
\[
D_{j,a}P_a(z)=\frac{P_a(z+ae_j)-P_a(z-ae_j)}{2a}.
\]
Let \(F\in C_c^\infty(\mathcal O)\) and \(v\in C^\infty(\mathcal O;\mathbb R^d)\). For all sufficiently small meshes the support of every shifted test remains a compact subset of \(\mathcal O\). Reindexing the finite lattice sums gives exactly
\[
a^d\sum_z F(z)\sum_jv_j(z)D_{j,a}P_a(z)
=-a^d\sum_z P_a(z)\sum_jD_{j,a}(Fv_j)(z).
\tag{7}
\]
There is no boundary term: all test factors vanish outside a common compact subset. Taylor's formula gives
\[
D_{j,a}(Fv_j)=\partial_j(Fv_j)+O(a^2)
\]
uniformly on that compact set. Uniform local boundedness controls the accumulated error, since its normalized lattice volume is bounded. Convergence of the interpolations and the smooth test then gives
\[
\lim_{a\downarrow0}a^d\sum_z
F(z)\sum_jv_j(z)D_{j,a}P_a(z)
=-\int P(z)\sum_j\partial_j(Fv_j)(z)\,dz
=\left\langle\sum_jv_j\partial_jP,F\right\rangle.
\tag{8}
\]

For the four-point channel, \(d=12\) and \(\mathcal O=\operatorname{Conf}_4(\mathbb R^3)\). For each source-coordinate move define the exact signed response
\[
C_{i\mu,a}
=\tfrac12\left[
\operatorname{Cov}(L_{i\mu,+}-L_{i\mu,-},{\bf1}_E)
-(R_{i\mu,+}-R_{i\mu,-})
\right]
=aD_{i\mu,a}P_a.
\tag{9}
\]
Each term uses the partner/opposite-pair anchors appropriate to that moved source, as in the source-transport proof. Combining (7)–(9) yields
\[
\lim_{a\downarrow0}
a^{11}\sum_zF(z)\sum_{i,\mu}v_\mu(z_i)C_{i\mu,a}(z)
=\left\langle\sum_i v(z_i)\cdot\nabla_iP,F\right\rangle.
\tag{10}
\]
This passage assumes the indicated separated channel limit; the new local-mixing estimate does not construct it.

Equation (10) needs no pointwise control on \(C_{i\mu,a}/a\). It proves existence and identifies the weak limit; it does not prove that the right side is zero. Once the limiting covariance has its Riesz form, the paired covariance prefactor already has the scalar conformal transformation law. The remaining four-point conformal condition is exactly the vanishing of this channel derivative for the special-conformal vector fields.

This is why the missing step can be formulated as a signed weak cancellation. Pointwise \(C_{i\mu,a}=o(a)\), uniformly on separated compact sets, would imply it, but is stronger than necessary. An exact conservation identity, or an estimate directly on the weighted sum in (10), could prove it without that pointwise rate.

## 4. A bounded smooth shape that retains a first-order conformal response

Here is a deterministic example testing only the proposed inference from zeroth-order continuity and Euclidean/similarity symmetries. It is not an Ising correlation, not a construction of a current law, and not a counterexample to the original problem.

For a separated four-point configuration put
\[
s_{ij}=|x_i-x_j|^2,\qquad
T=\sum_{i<j}s_{ij},\qquad Q=\sum_{i<j}s_{ij}^2,
\qquad H(x)=\frac Q{T^2}.
\tag{11}
\]
Because \(T>0\), \(H\) is smooth, indeed analytic, on the separated configuration space. It is invariant under every Euclidean isometry, every common dilation, and every permutation of the four labels. The elementary inequalities
\[
T^2/6\le Q\le T^2
\]
give \(1/6\le H\le1\).

Write
\[
\mathcal L_i=\sum_{j\ne i}s_{ij}\partial_{s_{ij}},\qquad
T_i=\sum_{j\ne i}s_{ij},\qquad
Q_i=\sum_{j\ne i}s_{ij}^2.
\]
Direct differentiation gives
\[
\mathcal L_iH=\frac{2(Q_iT-QT_i)}{T^3},\qquad
\sum_i\mathcal L_iH=0.
\tag{12}
\]
At the nondegenerate tetrahedron
\[
(x_1,x_2,x_3,x_4)=(0,e_1,e_2,e_3)
\]
one has \(T=9,Q=15\), and
\[
(\mathcal L_1H,\mathcal L_2H,\mathcal L_3H,\mathcal L_4H)
=(-12,4,4,4)/243.
\]
For \(v_b(x)=2(b\cdot x)x-|x|^2b\), the squared-distance identity is
\[
\delta s_{ij}=2b\cdot(x_i+x_j)s_{ij}.
\]
It follows that
\[
\sum_i v_b(x_i)\cdot\nabla_iH
=2b\cdot\sum_i x_i\mathcal L_iH
=\frac8{243}\,b\cdot(1,1,1)
\tag{13}
\]
at this tetrahedron. In particular the special-conformal derivative is nonzero for \(b=e_1\), despite all stated finite and continuous similarity symmetries.

Restrict \(H\) to each physical mesh to obtain \(P_a(z)=H(z)\). Every fixed number of one-step source moves changes \(P_a\) by \(O_K(a)\) on a separated compact set, hence by \(o(1)\). It has stronger zeroth-order continuity than the newly proved qualitative source estimate. Nevertheless its divided central differences converge to the nonzero derivative (13). A nonnegative smooth test supported in a sufficiently small neighborhood of this tetrahedron makes the weak limit (10) nonzero as well.

Thus even smoothness and full Euclidean/similarity invariance do not supply the missing signed conformal cancellation. The example does not attempt to satisfy all moment inequalities, reflection positivity, channel relations, or current identities of the Ising model. Those additional model properties remain possible sources of the needed new mechanism.

## 5. Concrete scope of the remaining problem

The old thermal-flux identity has a genuine local cancellation: writing \(D_{x,\mu}=E_{x,\mu}-E_{x-e_\mu,\mu}\) transfers a smooth coefficient to its lattice gradient. But for a special-conformal coefficient this gradient is a nonzero position-weighted energy insertion. The fixed-number-of-defects normalization estimate does not control the resulting macroscopic signed sum. The new fixed-window bridge estimate does not remove that sum either.

Likewise, an entrywise upper bound on a mixed coupling Hessian is not a signed spatial second-difference estimate. The two derivatives vary different objects, and using negative coefficients in an entrywise upper bound would require an additional lower bound or an exact cancellation. No such implication is made here.

The meaningful alternatives are therefore a sufficiently small signed response for conformal weights, a conservation identity for their weak sum, or another actual-lattice mechanism controlling the three remaining four-point vertex directions and their higher-order counterparts. The present estimates improve local source comparison and identify the residual precisely. They do not prove that every conformal proof must first establish a pointwise derivative rate.
