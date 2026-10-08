# Exact response mass on a junction depth plane

Research date: 2026-10-08. The actual critical unit junction has a finite positive response summed over each entire transverse–longitudinal allocation plane. Its mass is exactly a bulk spin propagator divided by the relocation coefficient. This strengthens the existing junction column sum to a two-dimensional plane sum at the actual fixed junction, without a softened-parameter integral. It does not establish the native inverse-square little-o limit or the second inverse-gap endpoint.

## Physical fold and plateau profile

Retain the original coordinates of [junction-ward-response.md](../work/junction-ward-response.md). Let \(\omega\) denote the physical spin and put \(\beta=\beta_c\), \(s=\sinh(2\beta)\), \(b=\tanh\beta\), and \(v_0=\operatorname{sech}^2\beta\), so \(sv_0=2b\). Fold through \(y=1/2\), with no gauge change:

\[
u_{r,x,z}=\omega_{x,-r,z},\qquad
v_{r,x,z}=\omega_{x,1+r,z},\qquad
\alpha_{r,x,z}=u_{r,x,z}v_{r,x,z},\qquad r\ge0.
\tag{1}
\]

The two open layers have only positive nearest-neighbor couplings \(\beta\). All signed bonds are on-site rungs at \(r=0\); there are no rungs at \(r>0\). In the sharp junction their coefficient is

\[
h_J(0,x,z)=
\begin{cases}
+\beta,&x\le0\text{ or }(x=1,\ z\ge1),\\
-\beta,&x\ge2\text{ or }(x=1,\ z\le0).
\end{cases}
\tag{2}
\]

In particular \(X_z=\alpha_{0,1,z}\) is exactly the physical selected rung from the junction note. The allocation lattice condition applies to (2): the finite free-fold allocation laws are FKG for every choice of these signed rung fields. Their order and association pass to the canonical state by the already established local convergence.

Let \(\mu_0\) be the left plateau, whose positive rungs have \(x\le0\), and \(\mu_1\) the right plateau, whose positive rungs have \(x\le1\). Define

\[
M_r(x)=\mu_0(\alpha_{r,x,0}),\qquad
g_r=G_c(0,2r+1,0)>0.
\tag{3}
\]

The profile argument in [boundary-step-response.md](../work/boundary-step-response.md#exact-step-profile), with the transverse axes relabelled, gives

\[
\mu_1(\alpha_{r,x,0})=M_r(x-1),\qquad
d_r(x):=M_r(x-1)-M_r(x)\ge0,
\tag{4}
\]
\[
M_r(1-x)=-M_r(x),\qquad
M_r(-\infty)=g_r,\quad M_r(+\infty)=-g_r,
\quad\sum_xd_r(x)=2g_r.
\tag{5}
\]

The orientation in (4) matters: moving the negative-rung threshold from \(x\ge1\) to \(x\ge2\) increases the field, so it increases the allocation profile. The two limits in (5) follow by observing far to the left or right and applying canonical local stability. Positive rungs on the whole plane glue the two halves into the critical ferromagnet; negative rungs on the whole plane are gauged to the same model by reversing all \(v\) spins. The physical pair in (1) is separated by \(2r+1\), giving exactly \(\pm g_r\).

## Exact plane sum

Write

\[
m_r(x,z)=\mu_J(\alpha_{r,x,z}),\qquad
R_r(x,z)=\operatorname{Cov}_{\mu_J}(X_1,\alpha_{r,x,z})\ge0.
\tag{6}
\]

The previously proved bounded finite relocation density, applied to the local pair observable in (1), gives

\[
\boxed{sR_r(x,z)=m_r(x,z)-m_r(x,z-1).}
\tag{7}
\]

No infinite-volume differentiation is involved. Although the endpoints in (1) are separated when \(r>0\), the observable is a bounded function of two fixed sites at each fixed \(r\), which is exactly within the relocation identity's scope.

For integers \(L\le U\), finite telescoping gives

\[
s\sum_{z=L}^{U}R_r(x,z)=m_r(x,U)-m_r(x,L-1).
\tag{8}
\]

Translating the observation to \(z\to+\infty\) or \(z\to-\infty\) gives the right or left plateau by canonical local stability. Thus \(m_r(x,+\infty)=M_r(x-1)\) and \(m_r(x,-\infty)=M_r(x)\). Positivity in (6) and (8) then prove the exact identities

\[
\boxed{
\sum_{z\in\mathbb Z}R_r(x,z)=\frac{d_r(x)}s,
\qquad
\sum_{x,z\in\mathbb Z}R_r(x,z)=\frac{2g_r}s.
}
\tag{9}
\]

Tonelli justifies the double sum, and (5) identifies its finite value. This is a fixed-junction theorem. The corresponding earlier straight-state plane response was bounded only after integrating the homogeneous softened parameter.

For the physical rung plane \(r=0\), retain \(a=(\cosh(2\beta)-q)/s\) from the junction note. Then \(M_0(0)=a\), \(M_0(1)=-a\), and

\[
R_0(1,z)=K_{z-1},\qquad
R_0(1,1)=v_0,
\]
\[
\boxed{
\sum_zR_0(1,z)=\frac{2a}s,\qquad
\sum_{x\ne1,z}R_0(x,z)=\frac{2(g_0-a)}s,\qquad
\sum_{(x,z)\ne(1,1)}R_0(x,z)=\frac{2(g_0-b)}s.
}
\tag{10}
\]

These checks preserve the original column normalization. Positivity also gives \(g_0\ge a>b\). The first inequality is consistent with the raw signed spin comparison; the strict second one was already proved from \(q<1\).

## Exact tail formula

For integers \(A\le B\), summing the first identity in (9) telescopes in the transverse coordinate:

\[
\sum_{x=A}^{B}\sum_zR_r(x,z)
=\frac{M_r(A-1)-M_r(B)}s.
\tag{11}
\]

In particular, for the transverse interval \(I_M=\{1-M,\ldots,1+M\}\), \(M\ge0\),

\[
\boxed{
\sum_{x\notin I_M,z}R_r(x,z)
=\frac{2[g_r-M_r(-M)]}s\longrightarrow0.
}
\tag{12}
\]

This tail controls all longitudinal coordinates at once. There is a uniform quantitative modulus for it. Define

\[
m_c(M)=m^+_{B_M(0),\beta_c}(0),\qquad
B_M(p)=\{q:|q-p|_1\le M\},\qquad M\in\mathbb Z_{\ge0}.
\]

For the physical endpoints \(p=(-M,-r,0)\), \(q=(-M,1+r,0)\), take \(U=B_M(p)\cup B_M(q)\). Every site in \(U\) has \(x\le0\). Every negative bond of the left plateau is a \(y\)-bond at \(x\ge1\), so none has an endpoint in \(U\): the plateau and homogeneous critical specifications agree on all edges incident to \(U\), including crossing edges. Their two-endpoint marginals are therefore mixtures of the same finite kernels. The accepted [common-mixture and local-agreement bound](../work/thermodynamic-limit.md#stability-of-the-sign-background) gives total variation at most \(m_U^+(p)+m_U^+(q)\le2m_c(M)\). The product spin observable has oscillation two. Thus, uniformly in the depth \(r\),

\[
\boxed{
0\le g_r-M_r(-M)\le4m_c(M),\qquad
\sum_{x\notin I_M,z}R_r(x,z)
\le\frac{8m_c(M)}s\xrightarrow[M\to\infty]{}0.
}
\tag{12a}
\]

Critical uniqueness gives \(m_c(M)\to0\). No power law for this modulus, or rate for the longitudinal strip tail, is assumed.

A complete rectangular tail also has an exact formula: for a finite transverse interval \(I\) and \(L\le U\),

\[
\sum_{(x,z)\notin I\times[L,U]}R_r(x,z)
=\frac1s\left(2g_r-
\sum_{x\in I}[m_r(x,U)-m_r(x,L-1)]\right).
\tag{13}
\]

The right side tends to zero under an exhausting sequence of rectangles. At fixed longitudinal interval, one may instead sum over all \(x\): each bracket in (8) is nonnegative and at most \(d_r(x)\), whose sum is \(2g_r\). Dominated convergence therefore also justifies either iterated strip limit.

## Allocation transport

Let \(\nu_J\) be the complete allocation law and \(\nu_{J,h}\) its junction relocated upward by an integer \(h\ge1\). The latter lowers the selected rung on rows \(1,\ldots,h\), so \(\nu_{J,h}\preceq\nu_J\). A coupling ordered on all allocation coordinates exists by finite-dimensional order and compactness. Use \(I=(1+\alpha)/2\in\{0,1\}\) for the mismatch cost.

The relocated one-site mean is \(m_r(x,z-h)\). Under any ordered coupling,

\[
\mathbb P(I_{r,x,z}\ne I^{(h)}_{r,x,z})
=\frac{m_r(x,z)-m_r(x,z-h)}2
=\frac s2\sum_{j=0}^{h-1}R_r(x,z-j).
\tag{14}
\]

Equations (9) and (14) prove

\[
\boxed{
\mathbb E\sum_{x,z}\mathbf1_{I_{r,x,z}\ne I^{(h)}_{r,x,z}}
=h g_r.
}
\tag{15}
\]

At each fixed depth there are finitely many disagreements almost surely. For nonnegative deterministic depth weights \(w_r\), the exact optimal expected cost is

\[
\boxed{
\inf_\Gamma\mathbb E_\Gamma
\sum_{r,x,z}w_r\mathbf1_{I_{r,x,z}\ne I^{(h)}_{r,x,z}}
=h\sum_{r\ge0}w_rg_r,
}
\tag{16}
\]

as an identity of extended nonnegative numbers. Indeed every coupling has each mismatch probability at least the difference of its one-site probabilities, while the ordered coupling attains all these lower bounds simultaneously. For negative \(h\), reverse the order and replace \(h\) by \(|h|\).

The standing infrared bound consequently gives, for \(R\ge0\),

\[
\mathbb E\sum_{0\le r\le R,x,z}
\mathbf1_{I_{r,x,z}\ne I^{(h)}_{r,x,z}}
\le |h|K_{\rm IR}\left[1+\frac12\log(2R+1)\right].
\tag{17}
\]

Unlike the earlier transport theorem for straight plateaus on one longitudinal slice, (15)–(17) concern two junction laws and include every longitudinal coordinate. They remain allocation statements, with no analogous ordered physical-spin coupling asserted.

## Conditional discrepancy and the covariance difference

Now condition the actual junction on \(X_1=\pm1\), obtaining \(\mu_J^\pm\) and their allocation marginals \(\nu_J^\pm\). Allocation FKG gives \(\nu_J^-\preceq\nu_J^+\). This can be proved in finite free boxes and passed through local convergence, since the two conditioning-event probabilities converge to \((1\pm b)/2>0\). Thus there is an ordered coupling \((\alpha^+,\alpha^-)\) of the complete conditional allocation laws.

At a folded site \(a\), put

\[
D_a=\frac{\alpha_a^+-\alpha_a^-}2\in\{0,1\},\qquad
Q_a=\frac{\alpha_a^++\alpha_a^-}2\in\{-1,0,1\}.
\tag{18}
\]

The binary conditional-mean formula gives \(\mathbb E D_{r,x,z}=R_r(x,z)/v_0\). Consequently

\[
\boxed{
\mathbb E N_r=\frac{g_r}{b},\qquad
N_r:=\sum_{x,z}D_{r,x,z}<\infty\quad\text{almost surely}.
}
\tag{19}
\]

This is again the exact minimal expected mismatch cost on that plane. At \(r=0\), the pin itself forces \(D_{0,1,1}=1\), the expected central-column count is \(a/b\), and the expected off-column count is \((g_0-a)/b\).

For any subset \(E\) of a fixed depth plane, the coupling inequality also gives a tail-total-variation estimate for the entire observed allocation configuration:

\[
\|\nu_J^+|_E-\nu_J^-|_E\|_{\rm TV}
\le\sum_{(x,z):(r,x,z)\in E}\frac{R_r(x,z)}{v_0}.
\tag{20}
\]

Thus (12), for example, implies

\[
\boxed{
\|\nu_J^+|_{\{r\}\times I_M^c\times\mathbb Z}
-\nu_J^-|_{\{r\}\times I_M^c\times\mathbb Z}\|_{\rm TV}
\le\frac{g_r-M_r(-M)}b\longrightarrow0.
}
\tag{21}
\]

Combining (21) with (12a) yields the depth-uniform estimate

\[
\boxed{
\sup_{r\ge0}
\|\nu_J^+|_{\{r\}\times I_M^c\times\mathbb Z}
-\nu_J^-|_{\{r\}\times I_M^c\times\mathbb Z}\|_{\rm TV}
\le\frac{4m_c(M)}b\longrightarrow0.
}
\tag{21a}
\]

Finally, for any two folded sites \(a,c\), the conditional covariance difference has the exact coupling identity

\[
\boxed{
\operatorname{Cov}_{\mu_J^+}(\alpha_a,\alpha_c)
-\operatorname{Cov}_{\mu_J^-}(\alpha_a,\alpha_c)
=2\operatorname{Cov}_\Gamma(D_a,Q_c)
+2\operatorname{Cov}_\Gamma(Q_a,D_c).
}
\tag{22}
\]

Expand \(\alpha^+=Q+D\), \(\alpha^-=Q-D\); the common and discrepancy self-covariances cancel. Restricting \(a=(0,1,n)\), \(c=(0,1,m)\) gives exactly the \(\Delta(n,m)\) in [junction-conditional-response.md](../work/junction-conditional-response.md). The formula holds for every ordered coupling and has no prescribed sign. No plane summation of (22) is used without a separate absolute-convergence argument.

## Endpoint limitation

The response plane in (9) is positive and summable, with a known total and transverse marginal. This gives exact finite-discrepancy and far-plane comparison statements for the actual conditional laws. It supplies a possible starting point for geometric localization of the discrepancy cloud in (22).

It does not imply \(k^2K_k\to0\): summability on a plane gives no scale-uniform lower spread of the mass at the axial site \((x,z)=(1,1+k)\) into a two-dimensional neighborhood. A comparison controlling such spread, or a sharper estimate on the correlation of \(D\) with the distant common field \(Q\), is still absent. The discrepancy set is not proved connected in the plane. Nor does the result control the signed half-diagonal sum of (22) at order \(o(k^{-2})\). The bridge to \(C_X(k)\), and hence to the native vector, retains that gap.

Only the accepted relocation identity, allocation order, canonical local stability, critical bulk propagator, and elementary finite telescoping were used. No old verifier or numerical scan was rerun. No conclusion about the infinite physical-slice Markov property is needed.

The [independent actual-file review](junction-plane-response-review.md) reconstructed all equations (1)–(22), including the physical geometry, both telescopes, the full-plane and conditional transport constants, and the retained endpoint limitation, with no correction required. Its appended narrow review also passed the quantitative transverse-tail insertions (12a) and (21a), including the crossing-edge agreement and depth-uniform constants. A separate parent audit reached the same conclusion.
