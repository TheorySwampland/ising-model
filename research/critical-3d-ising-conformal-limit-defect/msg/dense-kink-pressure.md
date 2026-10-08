# A positive pressure cost for dense actual kinks

Research date: 2026-10-08. Every maximal shifted run has a uniform positive cost after its actual plateau pressure is subtracted, even when successive runs are separated by only one unchanged row. The estimate holds for any free transverse cylinder and any critically dominated signed transverse background with one full bond flip. In the canonical straight-line unit-shift geometry, the plateau pressure difference is zero. Consequently every nonconstant periodic binary word there has a positive pressure cost proportional to its number of excursions per period. The same estimate gives an explicit sequence of full-strength microscopic zigzags that converges geometrically to a straight line while its bare relative partition ratio tends to zero exponentially.

The separate straight plateau pressures are retained in finite width and in general signed backgrounds. No width-dependent dwell condition is imposed.

## Straight geometry and strict transfer input

Put \(\beta=\beta_c\). Use the actual straight twist with negative transverse bonds

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1.
\]

Let

\[
e_z=\{(1,0,z),(1,1,z)\},\qquad
X_z=\sigma_{(1,0,z)}\sigma_{(1,1,z)},\qquad
Q_z=e^{2\beta X_z}.
\tag{1}
\]

Flipping these bonds on an interval moves that part of the dual line by one transverse lattice step and retains its two endpoint connectors. For a finite row set \(I\), the actual finite-deformation ratio in the canonical straight state is

\[
H_I=\mu_\eta\prod_{z\in I}Q_z.
\tag{2}
\]

All sign fields are literal: the transverse field on an unchanged row is \(\kappa_-\), and on a shifted row it is \(\kappa_+\), with the changed bond going from \(-\beta\) to \(+\beta\). Every finite shifted run returns to the same complete original sign field. The vertical couplings remain positive and equal to \(\beta\).

The algebra below also applies when all other transverse couplings are any fixed signed values of magnitude at most \(\beta\). In that generalization, \(\mu_\eta\) in (2) denotes the corresponding stationary \(\kappa_-\) state, and \(Q_z\) remains the actual full bond flip. The straight-twist interpretation is the displayed specialization.

In any finite free transverse set \(W\) containing the changed bond, let

\[
S_\pm=\mathsf B_W^{1/2}D_\pm\mathsf B_W^{1/2},
\qquad
A=S_-/\Lambda_{-,W},\qquad B=S_+/\Lambda_{+,W},
\tag{3}
\]

where \(\mathsf B_W\) is the common positive vertical kernel and the two Perron eigenvalues are normalized separately. Both \(A\) and \(B\) are positive self-adjoint contractions with positive entries. Let \(u=\chi_{-,W}\) be the unit Perron vector of \(A\), and put \(p_W=\log(\Lambda_{+,W}/\Lambda_{-,W})\).

The [strict junction contraction](strict-junction-contraction.md) proves the uniform bound

\[
\boxed{\quad
\left\|\frac{A+B}{2}\right\|\le q<1,
\quad}
\tag{4}
\]

where one explicit choice is

\[
t=\tanh\beta,\qquad
c_1=\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2},
\qquad
\alpha=\sqrt{1+2c_1},\qquad
\kappa_*=\operatorname{artanh}(t^2),\qquad
q=
\frac{\sinh(\alpha(\beta+\kappa_*))}{\sinh(\beta+\kappa_*)}
\frac{\sinh(2\beta)}{\sinh(2\alpha\beta)}.
\tag{5}
\]

Its proof uses the uniform positive one-step energy covariance, positive longitudinal spectrum, and an endpoint comparison for the Perron eigenvalue along the admissible seam path. It allows unequal endpoint pressures and requires no reflection symmetry. Since \(\kappa_*<\beta\) and \(x\mapsto\sinh(\alpha x)/\sinh x\) is increasing for \(\alpha>1\), the displayed \(q\) is strictly less than one. Put \(c=-\log q>0\).

In the actual straight unit-shift geometry, the compatible sets invariant under \((x,y)\mapsto(2-x,y)\) have equal endpoint eigenvalues. The same source gives the sharper bound \(q_{\rm sym}=\cosh\beta/\cosh(\alpha\beta)\). Every argument below permits that replacement in those strips, but uses the general \(q\) unless stated otherwise.

## A direct noncommuting contraction

For any positive self-adjoint contractions \(A,B\) satisfying \(A+B\le2q\,\mathbf1\),

\[
\begin{aligned}
(BA)^*(BA)
&=AB^2A\\
&\le ABA\\
&\le2qA^2-A^3\\
&=q^2A-A(A-q\mathbf1)^2\\
&\le q^2\mathbf1.
\end{aligned}
\tag{6}
\]

The first inequality uses \(B^2\le B\), and the final square commutes with \(A\). Consequently

\[
\boxed{\quad
\|B^mA^n\|\le q,\qquad m,n\ge1.
\quad}
\tag{7}
\]

Indeed \(B^mA^n=B^{m-1}(BA)A^{n-1}\), and the two outer powers are contractions. This argument requires neither commutativity nor a replacement by Perron projectors.

## Finite collection of actual excursions

Suppose \(I\) consists of \(r\) nonempty maximal intervals, of lengths \(m_1,\ldots,m_r\ge1\), with \(n_j\ge1\) unchanged rows between consecutive intervals. Define the pressure-subtracted ratio \(\widetilde H_{I,W}=e^{-p_W|I|}H_{I,W}\). The exact sharp transfer formula is

\[
\widetilde H_{I,W}
=
\langle u,
B^{m_r}A^{n_{r-1}}\cdots
B^{m_2}A^{n_1}B^{m_1}u\rangle.
\tag{8}
\]

The reversal of longitudinal order is harmless because this scalar equals its transpose. Since \(Au=u\), insert one \(A\) at the right exterior and group the exact product as

\[
\widetilde H_{I,W}
=
\left\langle u,
(B^{m_r}A^{n_{r-1}})\cdots
(B^{m_2}A^{n_1})(B^{m_1}A)
u\right\rangle.
\tag{9}
\]

There are exactly \(r\) factors controlled by (7). Positivity of the actual insertion and the norm estimate give

\[
\boxed{\quad
0<e^{-p_W|I|}H_{I,W}
=\widetilde H_{I,W}\le q^r.
\quad}
\tag{10}
\]

The inserted exterior \(A\) leaves the scalar unchanged by the Perron equation. It is not an additional physical kink or an assumed projector factor.

At fixed finite \(I\), free-cylinder exhaustion converges to the canonical stationary \(\kappa_-\) state. The [canonical junction pressure theorem](canonical-junction-bridge.md) also gives \(p_W\to p\), where \(p\) is the actual pressure per row for changing the whole straight plateau from \(\kappa_-\) to \(\kappa_+\). The source in (2) is bounded and finite, so (10) passes to full space. The elementary pointwise lower bound on that source is \(H_I\ge e^{-2\beta|I|}\). Therefore

\[
\boxed{\quad
c\,r
\le-\log H_I+p|I|
\le(2\beta+p)|I|.
\quad}
\tag{11}
\]

The same inequalities hold in every finite free cylinder with \(p_W\) in place of \(p\). Since \(|p|\le2\beta\), the displayed upper bound is at most \(4\beta|I|\). The lower bound depends on the number of maximal shifted runs; their lengths and the positive gaps between them can be arbitrary. Adjacent shifted intervals must be merged before counting \(r\).

For the actual canonical straight unit shift, the established translation pressure is \(p=0\). Thus its uncorrected finite insertion satisfies

\[
\boxed{\quad
c\,r\le-\log H_I\le2\beta|I|.
\quad}
\tag{11a}
\]

The uncorrected finite-cylinder version of (11a) requires \(p_W=0\), as holds in the compatible strips; in other free cross-sections the factor in (10) remains explicit.

## Periodic word pressure

Take a nonconstant binary row word of period \(T\), with \(r\ge1\) maximal shifted runs on the cyclic word. Choose the period cut inside an unchanged run. The word then consists of blocks with shifted lengths \(m_i\ge1\) and unchanged lengths \(n_i\ge1\), with

\[
\sum_{i=1}^r(m_i+n_i)=T,
\qquad
M=\sum_{i=1}^r m_i.
\]

The complete sign field returns to \(\kappa_-\) after every excursion. In any free cylinder, its normalized period matrix is, in one chosen longitudinal orientation,

\[
\mathcal P_W
=(B^{m_r}A^{n_r})\cdots(B^{m_1}A^{n_1}).
\tag{12}
\]

It has positive entries, so its Perron eigenvalue \(\rho(\mathcal P_W)>0\) determines the actual pressure relative to the straight \(\kappa_-\) plateau:

\[
p_{T,W}=M p_W+\log\rho(\mathcal P_W).
\]

No operator gap for this nonsymmetric product is asserted. The norm estimate alone yields

\[
\rho(\mathcal P_W)\le\|\mathcal P_W\|\le q^r.
\tag{13}
\]

For the canonical full-space definition, repeat the shifted row set of this word over \(N\) consecutive periods and call the resulting finite set \(I_N\). It has \(Nr\) maximal shifted runs and \(NM\) shifted rows. The periodic packet theorem supplies the actual pressure

\[
p_T=\lim_{N\to\infty}\frac1N\log H_{I_N}.
\tag{14}
\]

This limit is per complete period. Applying (11) before taking it gives

\[
\boxed{\quad
c\,r\le M p-p_T\le(2\beta+p)M.
\quad}
\tag{15}
\]

Thus the excess pressure cost per longitudinal row, after the actual plateau pressures are subtracted, is at least \(c\,r/T\), or \(c/2\) times the density of actual kinks. In the canonical straight-line unit-shift case \(p=0\), this is the uncorrected cost and its upper bound is \(2\beta M/T\). The inequality remains valid at one-row spacing and arbitrary kink density permitted by the binary lattice word.

This canonical conclusion does not require an interchange of growing transverse width and the number of periods. One first obtains the finite-insertion bound in full space, then takes its established packet pressure limit. At fixed \(T\), the common packet endpoint error also identifies \(p_T=\lim_Wp_{T,W}\). Formula (12) uses each plateau's own Perron eigenvalue, while the term \(M p_W\) restores the physical normalization relative to \(\kappa_-\). No uncorrected zero-pressure assertion is made for a general free cross-section or a general signed background.

The two constant words have no excess interface cost. Their relative pressures are respectively zero and \(T p\); both are zero in the canonical straight unit-shift geometry.

## Microscopic zigzag obstruction

Consider the actual finite row sets

\[
I_N=\{1,3,\ldots,2N-1\}.
\tag{16}
\]

They produce \(N\) nonempty unit bulges separated by one straight row. The geometry uses only the two complete straight-line sign fields \(\kappa_-,\kappa_+\), and returns to \(\kappa_-\) after every bulge and at both exterior ends. The canonical pressure difference is zero, so (11a) gives

\[
\boxed{\quad
e^{-2\beta N}\le H_{I_N}\le q^N,
\qquad
cN\le-\log H_{I_N}\le2\beta N.
\quad}
\tag{17}
\]

Embed the same critical lattice model at spacing \(a\), with integers \(N=N(a)\) such that \(2N(a)a\to L>0\). On a longitudinal segment of length \(2Na\), the deformed line alternates between the original position and a position one lattice step away. Its transverse connectors also lie in that width-\(a\) strip. Its Hausdorff distance from the corresponding straight segment is at most \(a\), with matching exterior straight portions.

Nevertheless its actual bare relative ratio tends to zero:

\[
H_{I_{N(a)}}\le
\exp[-cN(a)]
=\exp\!\left[-\frac{cL+o(1)}{2a}\right].
\tag{18}
\]

The elementary lower bound in (17) also gives

\[
\frac{cL}{2}
\le\liminf_{a\downarrow0}a[-\log H_{I_{N(a)}}]
\le\limsup_{a\downarrow0}a[-\log H_{I_{N(a)}}]
\le\beta L.
\tag{19}
\]

Thus Hausdorff closeness alone does not make the unrenormalized line-deformation ratio close to one. The number of transverse connector bonds is \(2N\), diverging in lattice units, and their total physical length \(2Na\) tends to \(L\) rather than disappearing. The kink count also diverges. This is not a smooth tangent approximation. The result is an actual fixed-model obstruction to bare continuity under this geometric convergence; it does not rule out a perimeter or corner counterterm, a renormalized continuum defect, or select the required counterterm.

## Scope

The strict excess cost counts actual closed binary excursions produced by one full transverse bond flip. It holds for all finite free cross-sections and critically dominated signed transverse backgrounds, with a common positive vertical transfer and each plateau's actual pressure retained. In the canonical straight unit-shift geometry, the plateau pressure vanishes and the bounds apply directly to the bare relative ratio. Compatible finite strips also have zero plateau-pressure difference and permit the sharper \(q_{\rm sym}\).

This is a dense-kink lower bound and a microscopic zigzag obstruction. It does not prove a generic one-logarithm ribbon upper bound, a positive infinite-width individual affinity, or a continuum conformal limit.

## Review

The complete actual file passed the [independent review](dense-kink-pressure-review.md), including the noncommuting polynomial bound, exact run count, separate plateau normalizations, canonical pressure passage, and the geometric scope of the zigzag example. The strict mean-transfer input also passed its [independent actual-file audit](strict-junction-contraction-review.md). The research lead's separate full read found no correction.
