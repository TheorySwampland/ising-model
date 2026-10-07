# A diagonal reflection bound for oblique twist loops

Research date: 2026-10-08. A fold through the site-reflection plane \(x=y\) gives a one-logarithm bound for a genuine oblique staircase sheet. The number of coordinate faces needed to describe this sheet grows under dilation, so this result is not a consequence of the fixed-complex theorem.

Put \(\beta=\beta_c\). For a finite set \(S\subset\mathbb Z^2\) of indices \((k,z)\), reverse the two primal bonds

\[
\{(k-1,k,z),(k,k,z)\},
\qquad
\{(k,k,z),(k,k+1,z)\},
\qquad (k,z)\in S.
\tag{1}
\]

Call this finite sign mask \(D_S\), its defect free energy \(F_{\rm diag}(S)\), and its complete dual flux boundary \(\gamma_S\). Write

\[
A=|S|,\qquad
P_k=|\partial_k S|,\qquad
P_z=|\partial_z S|,\qquad
P=P_k+P_z.
\tag{2}
\]

Here \(P_k,P_z\) count index-grid boundary edges in the indicated directions. For nonempty \(S\),

\[
\boxed{\quad
F_{\rm diag}(S)
\le\beta K_{\rm IR}P
\left[5+2\log\left(1+\frac{2A}{P}\right)\right].
\quad}
\tag{3}
\]

The actual dual edge length is

\[
\ell=|\gamma_S|=P_k+2P_z.
\tag{4}
\]

Planar isoperimetry in the index grid therefore yields

\[
\boxed{\quad
F(\gamma_S)\le
\beta K_{\rm IR}\ell
[5+2\log(1+\ell/8)].
\quad}
\tag{5}
\]

Cubic translations, coordinate permutations, and reflections give the same theorem for the corresponding diagonal orientations.

## The physical staircase sheet

The first bond in (1) crosses the dual plaquette

\[
x=k-\tfrac12,\qquad
y\in[k-\tfrac12,k+\tfrac12],\qquad
z'\in[z-\tfrac12,z+\tfrac12],
\]

and the second crosses the dual plaquette

\[
y=k+\tfrac12,\qquad
x\in[k-\tfrac12,k+\tfrac12],\qquad
z'\in[z-\tfrac12,z+\tfrac12].
\]

Their common vertical edge cancels in the boundary. In a horizontal cross-section their union follows the two-step staircase

\[
(k-\tfrac12,k-\tfrac12)
\longrightarrow(k-\tfrac12,k+\tfrac12)
\longrightarrow(k+\tfrac12,k+\tfrac12).
\tag{6}
\]

Call this pair of plaquettes one module. Neighboring modules in the \(k\) direction share one vertical edge; neighboring modules in the \(z\) direction share the two-edge staircase. Taking modules indexed by \(S\), modulo two, gives exactly the sign mask (1). Its exposed boundary consists of one edge per \(k\)-boundary incidence and two per \(z\)-boundary incidence. This proves (4), including holes and self-contacts.

Equivalently, the boundary of an ordinary index-grid plaquette patch is embedded into the physical dual lattice by replacing each index \(k\)-edge by the two steps in (6) and each index \(z\)-edge by a single vertical step. Thus (5) controls digitized oblique planar loops, including index-grid approximations to polygons or smooth curves in the plane \(x=y\).

## Folding through sites

Work first in a finite free cubic box invariant under the reflection

\[
\vartheta(x,y,z)=(y,x,z).
\]

Take the folded half-graph

\[
H=\{(x,y,z):x\ge y\},\qquad
\Gamma=\{(k,k,z)\}.
\]

The fixed vertices \(\Gamma\) belong to both copies. On each copy use coupling \(\beta\) for every edge except edges lying entirely in \(\Gamma\). Those are the \(z\)-edges, and their coupling in each copy is \(\beta/2\).

Introduce two spins \(\sigma_a,\tau_a\) at each half-graph vertex and a rung field of strength \(\lambda>0\) on the fixed plane:

\[
h_a=\lambda\eta_a,\qquad
\eta_{k,k,z}=1-2\mathbf1_S(k,z),
\]

with no rung away from \(\Gamma\). The reference field is \(h_a^+=\lambda\) on \(\Gamma\).

For fixed finite volume, as \(\lambda\to\infty\), the measure imposes

\[
\tau_a=\eta_a\sigma_a,\qquad a\in\Gamma.
\tag{7}
\]

Precisely, multiplying each partition function by \(e^{-\lambda|\Gamma|}\) and taking the limit leaves the sum restricted to (7). Each allowed boundary pair has two possible signs, corresponding to one ordinary physical spin; there is no extra normalization factor in the ratio.

For the positive reference, identify the two boundary spins and unfold the strict halves. The two \(\beta/2\) contributions on each fixed-plane \(z\)-edge sum to \(\beta\). This reconstructs the ordinary cubic ferromagnet exactly.

For the signed constraint, choose \(\sigma_a\) as the physical spin at a fixed vertex. The reflected strict half then has precisely the two reversed incident bonds in (1) at each negative vertex. A fixed-plane edge \(ab\) contributes

\[
\frac{\beta}{2}
(\sigma_a\sigma_b+\tau_a\tau_b)
=\frac{\beta}{2}(1+\eta_a\eta_b)\sigma_a\sigma_b.
\tag{8}
\]

Hence the only difference from the full-magnitude sign model (1) is that the \(P_z\) fixed-plane edges across changes of \(\eta\) have coupling zero. Denote this constrained signed model by the zero-edge model.

## Restoring the fixed-plane edges costs nothing in this upper bound

Layer interchange preserves the constrained law: it preserves both the identical intralayer couplings and the relation \(\tau=\eta\sigma\) on \(\Gamma\). On a physical boundary spin it acts by \(\sigma_a\mapsto\eta_a\sigma_a\). Every missing-edge observable \(\sigma_a\sigma_b\), for which \(\eta_a\eta_b=-1\), consequently changes sign.

Let \(X\) be the sum of these missing-edge spin products. The distribution of \(X\) in the zero-edge model is symmetric. Restoring all missing edges to \(+\beta\) simultaneously therefore gives

\[
\frac{Z_{\rm signed,full}}{Z_{\rm signed,zero}}
=\mathbb E_{\rm zero}e^{\beta X}
=\mathbb E_{\rm zero}\cosh(\beta X)
\ge1.
\tag{9}
\]

The positive reference at the endpoint is already the full homogeneous model. Consequently

\[
F_{\rm diag}(S)
\le\log Z_+-\log Z_{\rm signed,zero}.
\tag{10}
\]

No independent-edge assumption or signed GKS inequality enters (9). This common involution handles every missing edge at once.

## Prism interpolation and its limit order

Use coordinates

\[
r=x-y\ge0,\qquad k=y,
\qquad (x,y,z)=(k+r,k,z).
\]

The half-graph has three edge types:

\[
(r,k,z)\longleftrightarrow(r+1,k,z),\qquad
(r,k,z)\longleftrightarrow(r+1,k-1,z),\qquad
(r,k,z)\longleftrightarrow(r,k,z+1).
\tag{11}
\]

For an integer \(R\ge0\), let

\[
\Omega_R=\{(r,k,z):0\le r\le R,\ (k,z)\in S\}.
\tag{12}
\]

Multiply every intralayer coupling across \(\partial_H\Omega_R\) by \(t\in[0,1]\), in both layers simultaneously. At \(t=0\), reversing \(\tau\) inside \(\Omega_R\) changes exactly the negative rungs into positive ones and changes no nonzero intralayer interaction. Thus the signed and positive partition functions are equal.

For each finite \(\lambda\), the normalized folded comparison proved in [planar-prism-bound.md](planar-prism-bound.md) applies:

\[
L_{+,\lambda,t}(a,b)-L_{h,\lambda,t}(a,b)
\le M_{+,\lambda,t}(a,b).
\]

Here \(L\) is an intralayer correlation and \(M_+\) a cross-layer correlation in the positive reference. Differentiating and integrating the paired cut couplings gives

\[
\log Z_{+,\lambda}(1)-\log Z_{h,\lambda}(1)
\le
2\sum_{ab\in\partial_H\Omega_R}
J_{ab}\int_0^1M_{+,\lambda,t}(a,b)\,dt.
\tag{13}
\]

The rung field \(\lambda\) is not bounded by \(\beta_c\), so no cubic critical comparison is asserted at finite \(\lambda\). Instead take \(\lambda\to\infty\) at this fixed finite volume. The finite sums converge to the constrained models, and the correlations in (13) are bounded by one, so bounded convergence passes this limit through the finite integral.

The constrained positive reference at each \(t\) is now precisely a cubic ferromagnet with some couplings weakened from \(\beta\). Ordinary GKS comparison therefore gives

\[
M_{+,\infty,t}(a,b)
\le G_c(\vartheta b-a).
\tag{14}
\]

The order is essential: first the finite-volume constraint limit, then the weakened cubic comparison. Combining (10), (13), and (14) controls the actual full-magnitude defect.

The first edge type in (11) contributes only a cap of \(A\) edges. The second contributes \(P_k\) lateral edges at each level \(r=0,\ldots,R-1\) and another cap of \(A\) edges. The \(z\)-edges contribute \(P_z\) lateral edges at every depth \(r=0,\ldots,R\); their coupling at depth zero is \(\beta/2\).

The reflected displacements for the first two edge types are coordinate reflections or permutations of \((r+1,r,0)\). For a \(z\)-edge at depth \(r\), they are equivalent to \((r,r,1)\). Thus the exact propagator bound is

\[
\begin{aligned}
F_{\rm diag}(S)\le2\beta\Bigg[
&P_k\sum_{r=0}^{R-1}G_c(r+1,r,0)\\
&+P_z\left(\frac12G_c(0,0,1)
+\sum_{r=1}^{R}G_c(r,r,1)\right)\\
&+2A\,G_c(R+1,R,0)
\Bigg].
\end{aligned}
\tag{15}
\]

Empty sums are zero. The finite free box is chosen to contain \(\Omega_R\), its reflection, and their nearest-neighbor collar. After all preceding finite-volume steps, the endpoint ratio for the original mask \(D_S\) passes to the prescribed critical free state as a bounded positive local insertion. This is the only thermodynamic limit required.

## Optimization

Write \(H_R=\sum_{r=1}^R1/r\), with \(H_0=0\). The infrared estimate in (15) yields

\[
F_{\rm diag}(S)\le
2\beta K_{\rm IR}
\left[P H_R+\frac{P_z}{2}+\frac{2A}{R+1}\right].
\tag{16}
\]

For nonempty \(S\), choose \(R=\lfloor2A/P\rfloor\). Then

\[
H_R\le1+\log(1+2A/P),\qquad
\frac{2A}{R+1}\le P,\qquad P_z\le P.
\]

This proves (3), including \(R=0\). The planar index-grid inequality \(A\le P^2/16\) from [structured-loop-bound.md](structured-loop-bound.md), together with \(P\le\ell\), gives (5). The empty mask has cost zero.

## Scope

Every closed index-grid loop bounds a finite index plaquette chain, so (5) applies to its staircase image without a connectedness or simple-boundary assumption. In particular it supplies \(O(N\log N)\) for polygonal or smooth oblique loops of fixed macroscopic shape digitized in this reflection plane.

The [digitization transport theorem](digitization-transport.md) transfers the result at an additive \(O(N)\) cost to any fixed periodic word convention with the same segment displacements. Directions \((p,p,q)\), their signed coordinate permutations, and body diagonals are covered in this way. The further finite-polygon consequence is stated in [reflection-polygon-bound.md](reflection-polygon-bound.md).

The argument uses a lattice reflection. It does not establish the corresponding bound for an arbitrary rational reflection plane, or for a generic direction such as \((1,2,3)\). The subsequent [patch-composition obstruction](patch-composition-obstruction.md) shows that summing the present coordinate and diagonal patch bounds necessarily retains two logarithms on one explicit generic polygon, even after changing periodic words. This is a method obstruction, not a lower bound on the actual free energy. No continuum rotation invariance, line counterterm, or conformal limit is assumed.

## Review

Two independent reviewers checked the constrained partition normalization, the missing fixed-plane edges, their simultaneous restoration symmetry, prism edge counts, reflected distances, actual dual flux geometry, constants, and order of limits. A further reviewer checked the same construction and the transport interface. The review record is in [the oblique-loop message](../msg/oblique-loop-bound.md).
