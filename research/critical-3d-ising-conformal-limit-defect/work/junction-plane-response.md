# Exact response mass on a junction depth plane

Research date: 2026-10-08. The actual critical unit junction has a positive response with an exact finite sum over each entire transverse–longitudinal allocation plane. The sum is a bulk spin propagator divided by the finite relocation coefficient. This gives exact allocation transport costs and uniform transverse-tail control at the fixed junction, without a softened-parameter integral. It does not prove the native inverse-square little-o limit or the second inverse-gap endpoint.

## Physical fold and profile

Use the original coordinates and canonical states of [junction-ward-response.md](junction-ward-response.md). Let \(\omega\) be the physical spin, and put \(\beta=\beta_c\), \(s=\sinh(2\beta)\), \(b=\tanh\beta\), and \(v_0=\operatorname{sech}^2\beta\), so \(sv_0=2b\). Fold through \(y=1/2\), without a gauge change:

\[
u_{r,x,z}=\omega_{x,-r,z},\qquad
v_{r,x,z}=\omega_{x,1+r,z},\qquad
\alpha_{r,x,z}=u_{r,x,z}v_{r,x,z},\qquad r\ge0.
\tag{1}
\]

Both open layers have positive nearest-neighbor couplings \(\beta\). The junction's signed interactions become on-site rungs only at \(r=0\), with coefficients

\[
h_J(0,x,z)=
\begin{cases}
+\beta,&x\le0\text{ or }(x=1,\ z\ge1),\\
-\beta,&x\ge2\text{ or }(x=1,\ z\le0).
\end{cases}
\qquad X_z=\alpha_{0,1,z}.
\tag{2}
\]

The established allocation FKG lattice condition allows all these signed rung fields. Finite free-fold association and field order pass to the canonical state by local convergence.

Let \(\mu_0\) be the straight left plateau with positive rungs at \(x\le0\), and \(\mu_1\) the right plateau with positive rungs at \(x\le1\). Define

\[
M_r(x)=\mu_0(\alpha_{r,x,0}),\qquad
g_r=G_c(0,2r+1,0)>0,
\qquad d_r(x)=M_r(x-1)-M_r(x).
\]

The endpoint fields satisfy \(h^1(x)=h^0(x-1)\ge h^0(x)\). Translation covariance and allocation order give \(\mu_1(\alpha_{r,x,0})=M_r(x-1)\) and \(d_r(x)\ge0\). Reflection \(x\mapsto1-x\) followed by reversal of all \(v\) spins gives \(M_r(1-x)=-M_r(x)\). Observing far to the left or right, canonical local stability gives the all-positive or all-negative rung model. The former glues the two halves into the bulk critical ferromagnet; reversing the \(v\) layer gauges the latter to it. The physical pair in (1) has separation \(2r+1\). Consequently

\[
M_r(-\infty)=g_r,\qquad M_r(+\infty)=-g_r,
\qquad \sum_xd_r(x)=2g_r.
\tag{3}
\]

This is the profile argument of [boundary-step-response.md](boundary-step-response.md#exact-step-profile), with transverse axes relabelled.

## Fixed-junction plane sum

Set

\[
m_r(x,z)=\mu_J(\alpha_{r,x,z}),\qquad
R_r(x,z)=\operatorname{Cov}_{\mu_J}(X_1,\alpha_{r,x,z})\ge0.
\]

The accepted finite relocation density, applied to the bounded two-site observable (1), gives

\[
sR_r(x,z)=m_r(x,z)-m_r(x,z-1),
\qquad
s\sum_{z=L}^{U}R_r(x,z)=m_r(x,U)-m_r(x,L-1).
\tag{4}
\]

At every fixed \(r,x\), local stability far from the junction gives \(m_r(x,+\infty)=M_r(x-1)\) and \(m_r(x,-\infty)=M_r(x)\). Sending the two finite limits in (4) to infinity, then applying positivity, Tonelli, and (3), proves

\[
\boxed{
\sum_{z\in\mathbb Z}R_r(x,z)=\frac{d_r(x)}s,
\qquad
\sum_{x,z\in\mathbb Z}R_r(x,z)=\frac{2g_r}s.
}
\tag{5}
\]

Thus the full plane sum is finite at this actual junction. The earlier straight-state plane response was controlled only after integration over the homogeneous softened parameter. No infinite-volume differentiation is used here.

For the physical rung plane, let \(a=(\cosh(2\beta)-q)/s\) as in the junction note. Its profile has \(M_0(0)=a\), \(M_0(1)=-a\), while \(R_0(1,z)=K_{z-1}\) and \(R_0(1,1)=v_0\). Hence

\[
\boxed{
\sum_zR_0(1,z)=\frac{2a}s,\qquad
\sum_{x\ne1,z}R_0(x,z)=\frac{2(g_0-a)}s,\qquad
\sum_{(x,z)\ne(1,1)}R_0(x,z)=\frac{2(g_0-b)}s.
}
\tag{6}
\]

This preserves the existing column sum. Positivity gives \(g_0\ge a>b\), with the second inequality already supplied by \(q<1\).

## Transverse and rectangular tail

For integers \(A\le B\), the first identity in (5) telescopes again:

\[
\sum_{x=A}^{B}\sum_zR_r(x,z)=\frac{M_r(A-1)-M_r(B)}s.
\]

For \(I_M=\{1-M,\ldots,1+M\}\), \(M\ge0\), profile antisymmetry gives

\[
\boxed{
\sum_{x\notin I_M,z}R_r(x,z)
=\frac{2[g_r-M_r(-M)]}s.
}
\tag{7}
\]

Define the critical plus-boundary magnetization modulus

\[
m_c(M)=m^+_{B_M(0),\beta_c}(0),\qquad
B_M(p)=\{q:|q-p|_1\le M\}.
\]

For the physical endpoints \(p=(-M,-r,0)\), \(q=(-M,1+r,0)\), let \(U=B_M(p)\cup B_M(q)\). Every vertex of \(U\) has \(x\le0\); negative plateau bonds are \(y\)-bonds at \(x\ge1\), so none is incident to \(U\). The plateau and homogeneous specifications therefore agree on all internal and crossing edges. Their two-endpoint marginals are mixtures of the same finite kernels. The [common-mixture bound](thermodynamic-limit.md#stability-of-the-sign-background) gives total variation at most \(m_U^+(p)+m_U^+(q)\le2m_c(M)\). The product observable has oscillation two. Combining this with (7) proves, uniformly in \(r\),

\[
\boxed{
0\le g_r-M_r(-M)\le4m_c(M),\qquad
\sum_{x\notin I_M,z}R_r(x,z)\le\frac{8m_c(M)}s\longrightarrow0.
}
\tag{8}
\]

Critical uniqueness gives \(m_c(M)\to0\); no power law is assumed. The bound observes every longitudinal coordinate at once.

For any finite transverse interval \(I\) and integers \(L\le U\), (4) also gives the exact rectangular tail

\[
\boxed{
\sum_{(x,z)\notin I\times[L,U]}R_r(x,z)
=\frac1s\left(2g_r-
\sum_{x\in I}[m_r(x,U)-m_r(x,L-1)]\right).
}
\tag{9}
\]

This tends to zero under exhausting rectangles. At fixed longitudinal interval, each bracket lies between zero and \(d_r(x)\), whose sum is \(2g_r\), so dominated convergence also justifies either iterated strip limit. No rate for the longitudinal tail is obtained.

## Exact allocation transport

Let \(\nu_J\) be the full allocation law and \(\nu_{J,h}\) the law with the junction relocated upward by \(h\ge1\). The latter lowers the selected rung on rows \(1,\ldots,h\), hence \(\nu_{J,h}\preceq\nu_J\). Finite-dimensional order and compactness give an ordered coupling of all allocation coordinates. Writing \(I=(1+\alpha)/2\), its mismatch probabilities are

\[
\mathbb P(I_{r,x,z}\ne I^{(h)}_{r,x,z})
=\frac{m_r(x,z)-m_r(x,z-h)}2
=\frac s2\sum_{j=0}^{h-1}R_r(x,z-j).
\tag{10}
\]

Tonelli and (5) give expected mismatch count \(hg_r\) on the entire depth plane. Every coupling has mismatch probability at least the difference of the one-site probabilities; the ordered coupling attains that lower bound simultaneously. Therefore, for arbitrary deterministic \(w_r\ge0\),

\[
\boxed{
\inf_\Gamma\mathbb E_\Gamma
\sum_{r,x,z}w_r\mathbf1_{I_{r,x,z}\ne I^{(h)}_{r,x,z}}
=|h|\sum_{r\ge0}w_rg_r.
}
\tag{11}
\]

This is an extended-nonnegative identity; negative \(h\) is handled by reversing the order. Each fixed plane has finitely many disagreements almost surely. The bulk infrared bound gives

\[
\mathbb E\sum_{0\le r\le R,x,z}
\mathbf1_{I_{r,x,z}\ne I^{(h)}_{r,x,z}}
\le |h|K_{\rm IR}\left[1+\frac12\log(2R+1)\right].
\tag{12}
\]

Here both laws are junction laws and every longitudinal coordinate is included. The earlier straight-plateau transport theorem observed one longitudinal slice. No ordered physical-spin coupling is asserted.

## Conditional discrepancy

Condition the junction on \(X_1=\pm1\), obtaining \(\mu_J^\pm\) and their allocation laws \(\nu_J^\pm\). Finite allocation FKG gives conditional order; local convergence passes it to the canonical laws because the conditioning probabilities converge to \((1\pm b)/2>0\). Choose an ordered full-allocation coupling \(\Gamma\), and define

\[
D_a=\frac{\alpha_a^+-\alpha_a^-}2\in\{0,1\},\qquad
Q_a=\frac{\alpha_a^++\alpha_a^-}2\in\{-1,0,1\}.
\]

Binary conditioning gives \(\mathbb E D_{r,x,z}=R_r(x,z)/v_0\). Equation (5) therefore proves the exact optimal plane mismatch cost

\[
\boxed{
\mathbb E N_r=\frac{g_r}{b},\qquad
N_r:=\sum_{x,z}D_{r,x,z}<\infty\quad\text{almost surely}.
}
\tag{13}
\]

At \(r=0\), the pin forces \(D_{0,1,1}=1\); the expected central-column count is \(a/b\), and the expected off-column count is \((g_0-a)/b\).

For any subset \(E\) of a fixed depth plane, the same coupling bounds the total variation of the entire observed allocation configurations by \(\sum_{(r,x,z)\in E}R_r(x,z)/v_0\). In particular (7)–(8) give

\[
\boxed{
\|\nu_J^+|_{\{r\}\times I_M^c\times\mathbb Z}
-\nu_J^-|_{\{r\}\times I_M^c\times\mathbb Z}\|_{\rm TV}
\le\frac{g_r-M_r(-M)}b
\le\frac{4m_c(M)}b\longrightarrow0,
}
\tag{14}
\]

uniformly in \(r\). This follows from the union bound for any mismatch in \(E\), so infinite observed sets cause no additional limit assumption.

For two folded sites \(a,c\), expansion of \(\alpha^+=Q+D\), \(\alpha^-=Q-D\) cancels both self-covariance terms and gives

\[
\boxed{
\operatorname{Cov}_{\mu_J^+}(\alpha_a,\alpha_c)
-\operatorname{Cov}_{\mu_J^-}(\alpha_a,\alpha_c)
=2\operatorname{Cov}_\Gamma(D_a,Q_c)
+2\operatorname{Cov}_\Gamma(Q_a,D_c).
}
\tag{15}
\]

At \(a=(0,1,n)\), \(c=(0,1,m)\), this is exactly the \(\Delta(n,m)\) in [junction-conditional-response.md](junction-conditional-response.md). It holds for every ordered coupling, has no prescribed sign, and is not summed over a plane without a separate absolute-convergence argument.

## Native endpoint and source

The new plane sum, known transverse marginal, and conditional tail comparison localize the actual discrepancy cloud beyond the previous one-column statement. They do not imply \(k^2K_k\to0\): no scale-uniform comparison spreads an axial response over a two-dimensional neighborhood, and the discrepancy set is not proved connected in the plane. Equation (15) also leaves its dependence on the distant common field \(Q\) uncontrolled. The signed half-diagonal in

\[
C_X(k)=K_k+b\sum_{r\ge2}\Delta(r,r+k)
\]

therefore has no new \(o(k^{-2})\) estimate. The native vector's little-o bound and second inverse-gap endpoint remain open.

The [complete source](../msg/junction-plane-response.md) retains the expanded derivation. Its [independent actual-file review](../msg/junction-plane-response-review.md) passed the plane mass, both telescopes, the quantitative tail and crossing-edge agreement, transport constants, conditional formula, and endpoint limitation; a separate parent audit agreed. This canonical consolidation adds no mathematics. Its [separate promotion review](../msg/junction-plane-response-review.md#canonical-promotion-review) passed all fifteen formulas and the conditional-response continuation pointer with no correction required. No old verifier or numerical scan was rerun, and no infinite physical-slice Markov property was used.
