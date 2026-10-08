# Segment endpoint and straight-vector spectral comparison

Research date: 2026-10-08. The main result of this note is an exact identity for a line-changing endpoint kernel, including its finite second inverse-gap moment, and an exact symmetry decomposition relating the physical vector to a straight-line bond energy. These do not identify the shifted-segment measure with the vector measure. The first inverse-gap estimate for the actual vector is supplied separately by the unit's spatial-folding argument; the interface addressed here is the stronger transfer of the endpoint identities or second inverse-gap control to that vector.

## Actual endpoint kernel

Use the straight critical twist, \(Q(k)=Q_{+x}(k)\), and

\[
H_N=\mu_\eta\prod_{k=1}^NQ(k)
=\int_{(0,1]}\lambda^N\,d\nu(\lambda),\qquad H_0=1,
\]

from [line-shift.md](line-shift.md). That note proves that \(\nu\) is a probability measure, its support reaches 1, it is not a point mass, and \(q=H_1<1\). Define

\[
G_N=H_N-2H_{N+1}+H_{N+2},\qquad N\ge0.
\tag{1}
\]

Longitudinal translation of the original straight state gives the exact physical expression

\[
\boxed{\quad
G_N=\mu_\eta\!\left[
(1-Q(0))\left(\prod_{k=1}^NQ(k)\right)(1-Q(N+1))
\right].\quad}
\tag{2}
\]

The intervening product changes the line position on the entire segment. Thus (2) is a two-endpoint insertion with a line-changing factor between its endpoints. It is not an undressed two-point function in the straight background.

Its positive spectral measure is known exactly:

\[
G_N=\int_{(0,1]}\lambda^N\,d\rho_G(\lambda),
\qquad d\rho_G(\lambda)=(1-\lambda)^2d\nu(\lambda).
\tag{3}
\]

In particular \(G_N>0\), and Tonelli's theorem gives the sum rules

\[
\boxed{\quad
\sum_{N=0}^\infty G_N=1-q,
\qquad
\sum_{N=0}^\infty(N+1)G_N=1-\nu(\{1\})\le1.
\quad}
\tag{4}
\]

Equivalently,

\[
\int_{[0,1)}\frac{d\rho_G(\lambda)}{(1-\lambda)^2}
=1-\nu(\{1\})\le1.
\tag{5}
\]

The two-sided susceptibility of the even extension of this kernel is

\[
G_0+2\sum_{N=1}^\infty G_N=1-H_2.
\tag{6}
\]

These identities are stronger than unweighted summability. For example,

\[
\rho_G([1-\varepsilon,1])\le\varepsilon^2,
\qquad
0<G_N\le\frac4{(N+2)^2},
\qquad N^2G_N\longrightarrow0.
\tag{7}
\]

For the pointwise upper bound, maximize \(\lambda^N(1-\lambda)^2\) over \([0,1]\); its maximum is attained at \(N/(N+2)\) for \(N>0\). For the final limit, \(N^2\lambda^N(1-\lambda)^2\) is uniformly bounded and tends to zero at every \(\lambda\in[0,1]\), including at 1 because of the vanishing factor. Dominated convergence in the probability measure \(\nu\) applies.

The logarithmic endpoint response from the segment note is related, but is a different object. With \(r_N=H_{N+1}/H_N\) and \(\mathcal E_N=\log(r_{N+1}/r_N)\),

\[
\frac{G_N}{H_N}
=(1-r_N)^2+r_N^2(e^{\mathcal E_N}-1).
\tag{8}
\]

The second term is the connected covariance of the two endpoint \(Q\) insertions in the shifted-segment background. The first is the product of their nonzero one-point differences. Formula (8) identifies exactly what centering and normalization do; replacing \(G_N\) by a straight-line covariance drops both the line-changing factor and this background dependence.

## Transfer origin of the dressing

At a finite symmetric transverse width, use the operators from the segment proof:

\[
S_i=B^{1/2}D_iB^{1/2},\quad
P_i=S_i/\Lambda,\quad
P_0\chi=\chi,\quad
P_1=UP_0U,\quad U^2=I.
\]

Then

\[
G_{N,W}
=\langle (I-P_1)\chi,\,P_1^N(I-P_1)\chi\rangle
=\langle (I-P_0)U\chi,\,P_0^N(I-P_0)U\chi\rangle.
\tag{9}
\]

This is the source of the two powers of \(1-\lambda\) in (3). In the ground-state transform of \(P_0\), write

\[
K_0(s,t)=\frac{P_0(s,t)\chi(t)}{\chi(s)},\qquad
\pi_0(s)=\chi(s)^2,\qquad
r_W(s)=\frac{(U\chi)(s)}{\chi(s)}.
\tag{10}
\]

The source in the second expression of (9) is \(\chi(I-K_0)r_W\). Moreover,

\[
\|r_W\|_{L^2(\pi_0)}=1,
\qquad
\pi_0(r_W)=\langle\chi,U\chi\rangle.
\]

Thus the finite inverse-gap estimate is the elementary fact that applying \(I-K_0\) to an \(L^2\) vector multiplies its spectral measure by \((1-\lambda)^2\). The input vector here is the ratio of the shifted and original Perron amplitudes. It is not the constant function 1 and not the physical local vector.

The symmetric transfer \(S_0\) uses the bond-centered factorization \(B^{1/2}D_0B^{1/2}\). Its stationary distribution \(\chi^2\) should not be confused with the physical slice distribution \(\psi^2\) for \(D_0^{1/2}BD_0^{1/2}\). One can regard the former as an exact auxiliary time-layer factorization. Neither factorization supplies an identification of \(r_W\) with a local multiplication observable on the original spins.

The underlying change is local in the transverse interaction, since

\[
A=B^{1/2}QB^{-1/2},\qquad P_1\chi=A\chi.
\]

But conjugating back to \(P_0\) leaves the changed Perron amplitude \(U\chi\). Boundedness of \(Q\) does not remove this amplitude. The presently proved coordinate bound on \(r_W\) grows exponentially with transverse area, so it is not a width-uniform replacement of the bridge amplitude by the original ground state. Equation (9), rather than an identification with \(V\), is the exact finite-transfer identity.

## Exact projection into the physical vector

There is a different, genuinely local spectral decomposition in the original straight state. Write the four elementary bulges as \(Q_{+x},Q_{-x},Q_{+y},Q_{-y}\), with common mean \(q\), and define centered scalar and quadrupole observables

\[
S=\tfrac14(Q_{+x}+Q_{-x}+Q_{+y}+Q_{-y})-q,
\qquad
B_2=\tfrac14(Q_{+x}+Q_{-x}-Q_{+y}-Q_{-y}).
\tag{11}
\]

The physical vector is \(V_x=(Q_{+x}-Q_{-x})/(2q)\), and the exact local identity is

\[
Q_{+x}-q=S+B_2+qV_x.
\tag{12}
\]

These three terms occupy distinct transverse square-group representations. The compensated reflection reversing \(x\) fixes \(S,B_2\) and reverses \(V_x\). A quarter-turn fixes \(S\) and reverses \(B_2\). Since the transformations act identically on every longitudinal slice, they kill all mixed correlations between the three terms at every separation. Each diagonal correlation has its own positive longitudinal spectral measure by [line-spectral.md](line-spectral.md). Uniqueness of a measure from its moments therefore proves

\[
\boxed{\quad
\rho_{Q_{+x}-q}=\rho_S+\rho_{B_2}+q^2\rho_V,
\qquad
q^2\rho_V\le\rho_{Q_{+x}-q}.
\quad}
\tag{13}
\]

The inequality is one of positive measures on every Borel set, not just a pointwise correlation bound. With \(s=\sinh(2\beta_c)\), \(v=s/q\), and \(X=\sigma_{(1,0,0)}\sigma_{(1,1,0)}\), let \(\rho_X\) mean the spectral measure of the centered observable \(X-\mu_\eta(X)\). The identity \(Q_{+x}=\cosh(2\beta_c)+sX\) makes (13)

\[
\rho_V\le v^2\rho_X.
\tag{14}
\]

This states a precise straight-energy-to-vector implication. The integrated softened-seam theorem controls \(\int_0^1\chi_X(t)\,dt\), however, and does not bound its value at \(t=0\). Furthermore the full square symmetry used in (13) is broken along that one-bond softening path. Equation (14) alone does not turn the integrated estimate into an endpoint spectral estimate.

The subsequent [physical-slice argument](physical-slice-response.md) supplies the complementary pointwise bound using allocation positivity. Together with the positive-measure implication here, it gives \(C_V(n)/v^2\le C_X(n)\le2C_V(n)/v^2\) at the geometric endpoint. Thus energy susceptibility is finite and the second inverse-gap finiteness question is equivalent for the two channels. The upper pointwise comparison is not promoted to a reverse spectral-measure domination, and it does not hold along the whole softened path by this symmetry argument.

One finite-separation consequence is immediate and valid without that missing step. Since \(H_2=\mu_\eta(Q(0)Q(1))\le1\), (13) gives

\[
q^2C_V(1)\le H_2-q^2\le1-q^2,
\qquad C_V(1)\le q^{-2}-1.
\tag{15}
\]

This is an actual local constraint; it is not a small-energy tail bound.

## A specific false transfer principle

The following finite-state family rules out deriving a uniform vector susceptibility bound from endpoint isospectrality, positive transfer, binary bounded \(Q\), and the segment sum rules alone. It is a test of that proposed implication, not a substitute model for the cubic Ising theorem. In particular it omits the actual Ising tensor-product longitudinal kernel and the model-specific critical propagator estimates used by the separate spatial-folding argument.

Use states \(j\in\mathbb Z/6\mathbb Z\), constants \(c>0\), \(0<\tau<1\), and \(\varepsilon>0\). Let

\[
h=(0,1,2,1,2,1),\quad r=e^c,\quad
D_0(j)=r^{h_j},\quad
B_\varepsilon=I+\tau R_3+\varepsilon J,
\tag{16}
\]

where \(R_3\) shifts a state by three and \(J\) is the all-ones matrix. Every entry of \(B_\varepsilon\) is positive, and it is positive definite because \(I+\tau R_3\ge(1-\tau)I\). It commutes with every cyclic shift and reflection. Define

\[
D_+(j)=D_0(j-1),\quad D_-(j)=D_0(j+1),\qquad
Q_\pm=D_\pm/D_0.
\]

Every height difference is \(\pm1\), so \(Q_\pm\) take precisely \(e^{-c},e^c\). Reflection \(j\mapsto-j\) preserves the original transfer and exchanges \(+,-\). Reflection \(j\mapsto1-j\) exchanges the original and plus-shifted transfer. Consequently the segment spectral construction, \(H_{N,\pm}\le1\), equality of endpoint pressures, and the softened-path symmetry \(t\leftrightarrow1-t\) all hold exactly. The endpoint-force weighted sum (4) holds as well. The softened pressure also has a uniformly bounded integrated susceptibility: its derivative is the expectation of \(\log Q_+\in\{-c,c\}\), so convexity gives \(\int_0^1p_\varepsilon''(t)\,dt\le2c\). Thus even that integrated bound does not prevent the vector divergence below.

Let \(\psi_\varepsilon\) be the Perron vector of

\[
T_\varepsilon=D_0^{1/2}B_\varepsilon D_0^{1/2},
\]

and let \(q_\varepsilon\) be the common mean of \(Q_\pm\) in its stationary slice law. The vector

\[
V_\varepsilon=\frac{Q_+-Q_-}{2q_\varepsilon}
=\frac{\sinh c}{2c q_\varepsilon}F,
\qquad
F=\log Q_+-\log Q_-=(0,-2c,0,0,0,2c)
\tag{17}
\]

is odd under the preserving reflection and is centered. Thus even the exact proportionality between the difference of binary insertions and the difference of their logarithms is retained.

For completeness, the divergence can be calculated directly. At \(\varepsilon=0\), two equal dominant blocks, on \((1,4)\) and \((5,2)\), have matrix

\[
K=r\begin{pmatrix}1&\tau\sqrt r\\\tau\sqrt r&r\end{pmatrix},
\qquad
\lambda_*=\frac r2(1+r+\Delta),\qquad
\Delta=\sqrt{(r-1)^2+4\tau^2r}.
\]

Write its normalized positive eigenvector as \((a,b)\), where

\[
a^2=\frac12\left(1-\frac{r-1}{\Delta}\right)>0,
\qquad b^2=1-a^2,
\qquad d=\sqrt r\,a+rb>0.
\]

Let \(\phi_1,\phi_2\) be these eigenvectors embedded in their respective blocks. Their even and odd combinations are \(\Phi=(\phi_1+\phi_2)/\sqrt2\) and \(w=(\phi_1-\phi_2)/\sqrt2\). The remaining block is \(K/r\), so it has a strictly smaller top eigenvalue. Now

\[
T_\varepsilon=T_0+\varepsilon zz^T,
\qquad z=D_0^{1/2}\mathbf1.
\]

The rank-one perturbation is reflection even. Hence \(w\) remains an exact eigenvector of eigenvalue \(\lambda_*\), while

\[
\Lambda_\varepsilon=\lambda_*+2d^2\varepsilon+O(\varepsilon^2),
\qquad\psi_\varepsilon\longrightarrow\Phi,
\qquad
\langle w,F\psi_\varepsilon\rangle\longrightarrow-2ca^2.
\tag{18}
\]

The normalized odd eigenvalue \(\lambda_*/\Lambda_\varepsilon\) thus approaches 1 with a nonvanishing vector spectral weight. Also

\[
q_\varepsilon\longrightarrow
q_0=r^{-1}+\frac{a^2}{2}(r-r^{-1})\in(0,1).
\]

For the upper bound, \(\tau<1\) implies \(\Delta<r+1\), so \(a^2<1/(r+1)\) and \(q_0<(r+1)/(2r)<1\). The two-sided vector susceptibility is therefore

\[
\boxed{\quad
\sum_{n\in\mathbb Z}\operatorname{Cov}(V_\varepsilon(0),V_\varepsilon(n))
\sim
\frac{\sinh^2(c)\,a^4\lambda_*}{q_0^2d^2}\,\varepsilon^{-1}.
\quad}
\tag{19}
\]

Indeed, the slow odd mode contributes its spectral weight times \((1+\lambda)/(1-\lambda)\); inserting (18) gives the displayed coefficient. The remaining odd eigenvalue stays a fixed distance below 1, so it contributes only \(O(1)\).

The inverse-transfer moments remain uniformly bounded as \(\varepsilon\downarrow0\): \(T_\varepsilon\ge(1-\tau)\min D_0\,I\), and its largest eigenvalue stays bounded on a fixed small \(\varepsilon\) interval. Thus control at the lower spectral endpoint does not prevent (19). To check the top endpoint as well, write

\[
B_\varepsilon^{1/2}=a_0I+b_0R_3+d_\varepsilon J,
\quad
a_0=\tfrac12(\sqrt{1+\tau}+\sqrt{1-\tau}),\quad
b_0=\tfrac12(\sqrt{1+\tau}-\sqrt{1-\tau}),
\quad
d_\varepsilon=\frac{\sqrt{1+\tau+6\varepsilon}-\sqrt{1+\tau}}6>0.
\]

All entries are positive. The original and reflected Perron vectors of the \(S\) transfer therefore have a strictly positive overlap at every \(\varepsilon>0\). This verifies the top spectral atom and zero segment rate in this concrete family, rather than inferring the overlap from isospectrality alone. The segment endpoint sum stays finite, \(\sum\mathcal E_N=-\log q_\varepsilon\to-\log q_0\), and its dressed force still obeys the uniform weighted bound (4), while the vector susceptibility diverges.

This disproves a width-independent comparison based only on those listed transfer and binary-insertion facts. It does not contradict the actual cubic vector's inverse-square upper bound: the family does not preserve the model-specific uniform critical propagator bound, the original Ising local geometry, or the four-axis plaquette law. Those extra ingredients are precisely what the spatial-folding proof uses.

## Consequence for the research route

The shifted segment gives an actual endpoint kernel with a finite second inverse-gap moment. The physical straight vector is an exact symmetry projection of a local edge-energy channel. The missing direct bridge lies between these two valid statements: one must control the line-changing insertion or the ratio of Perron amplitudes, rather than replacing it by 1. Equal endpoint pressures and finite integrated curvature along a softened coupling path do not perform that replacement.

This does not leave the first vector susceptibility as the research frontier: the separate spatial-folding result supplies that bound directly. The unresolved interface is a stronger comparison that could transfer second inverse-gap control, or eventually displacement-scale information, to the actual vector. No equality of \(\nu\) and \(\rho_V\), continuum translation generator, or non-Gaussian bulk conclusion is asserted.

The later [junction response theorem](junction-ward-response.md#a-convergent-native-energy-bridge) expresses the stationary energy covariance through a physical junction covariance and absolutely convergent third-response and covariance-product sums. Its half-diagonal third-response term has no proved little-o inverse-square bound. This gives an actual junction formula without transferring the dressed endpoint kernel's second inverse-gap bound to the vector.

The [conditional continuation](junction-conditional-response.md) combines the third-response and covariance-product corrections into a conditional-covariance difference and identifies a weighted junction moment with a finite-width overlap derivative. Its exact weakened-cylinder counterexample rules out a general positive-moment representation for junction covariance; it does not settle the native critical vector endpoint.

## Review

The six-state construction, binary insertion identity, two dominant blocks, rank-one eigenvalue splitting, normalization \(q_0\), and susceptibility coefficient were independently checked by a delegated reviewer and its independent audit. The reviewer also approved the complete written note, including the actual endpoint identities, weighted sum and asymptotic, positive-measure square-group decomposition, and distinction between the two transfer factorizations. Its requested clarification of the centered energy measure and the toy model's positive top overlap was incorporated. No new external source claim is needed for these direct finite-dimensional and finite-lattice calculations.
