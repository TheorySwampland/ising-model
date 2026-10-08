# Entropy from a physical mixed slab

Research date: 2026-10-08. Baseline: `3e44925`. This note proves outgoing Rényi and relative-entropy bounds for actual physical mixed-source slab laws. It also bounds both directions of the exterior-swap relative entropy and gives a forward entropy bound for a literal unit-strength mixed source. The endpoint-to-endpoint relative-entropy estimate remains open. An exact finite-strip identity isolates its remaining reverse-divergence requirement.

The transfer mechanism and the outgoing order-two estimate were proposed by the coordinating slab author (`lattice_response`) and reconstructed independently here. All transfer operations below are at finite transverse width. The resulting inequalities pass to the canonical complete physical slab; no infinite-boundary factorization is asserted.

## Statement

Use the source notation of [the slab affinity theorem](../work/slab-affinity-response.md):

\[
E_k=2\beta\alpha_{q_k},\quad
B_c=\sum_{k=-h}^{h}E_k,\quad
H_-=\sum_{k=-N}^{-h-1}E_k,\quad
H_+=\sum_{k=h+1}^{N}E_k,
\tag{1}
\]

where \(\beta=\beta_c\), \(N\ge1\), and \(0\le h<N\). Put \(n=N-h\), \(p=2h+1\), and

\[
D=8\beta^2K_{\rm IR}^2,\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K_{\rm IR}^2\right),
\]

\[
L_n=\beta^2\left[1+\frac{4\pi^2}{3}K_{\rm IR}^2
+8K_{\rm IR}^2\log(2n)\right].
\tag{2}
\]

Let \(P_\theta=P_{N,h,\theta}\) be the complete physical slab law for uniform amplitude \(\theta\) on \([-N,N]\). For \(s,t,r\in[0,1]\), let \(Q_{s,t}^{r}\) be the complete physical slab law of the actual source

\[
sH_-+tH_++rB_c.
\tag{3}
\]

Write \(m=(s+t)/2\), \(d=|t-s|\), and \(Q_{s,t}=Q_{s,t}^{m}\). This is the exterior mixed model, not the auxiliary half-weighted central model used in the earlier affinity proof.

**Outgoing Rényi bound.** Uniformly on finite transverse strips and canonically,

\[
\boxed{\quad
D_2(Q_{s,t}\Vert P_s),\ D_2(Q_{s,t}\Vert P_t)
\le K_{N,h}(s,t),
\quad
K_{N,h}(s,t)=16\beta\max\{s,t\}h+L_nd^2.
\quad}
\tag{4}
\]

The same estimates hold with \(Q_{t,s}\) in place of \(Q_{s,t}\). They imply the same bound for relative entropy and for every Rényi order \(1<\alpha\le2\).

**Exterior swap bound.** In either direction,

\[
\boxed{\quad
D(Q_{s,t}\Vert Q_{t,s})
=D(Q_{t,s}\Vert Q_{s,t})
\le16\beta\max\{s,t\}h
+\left[L_n+\frac12C_E+\beta^2\right]d^2.
\quad}
\tag{5}
\]

At \(h=0\), the two mixed plane laws agree, so this swap entropy is exactly zero.

**Central amplitude bound.** For every \(r\in[0,1]\),

\[
\boxed{\quad
D(Q_{s,t}^{r}\Vert P_s),\ D(Q_{s,t}^{r}\Vert P_t)
\le C_E(2h+1)(r-m)^2+K_{N,h}(s,t).
\quad}
\tag{6}
\]

The thickness cost in these statements is not claimed to be quadratic in \(d\). In particular they do not prove the desired endpoint bounds \(D(P_s\Vert P_t),D(P_t\Vert P_s)\le Cd^2[h+\log(2N)]\).

## Corrected boundary vector

At finite width, use the symmetric positive physical transfer matrix and endpoint convention already established in the affinity theorem:

\[
M_\theta=e^{\theta E/2},\qquad
T_\theta=M_\theta T_0M_\theta,\qquad
T_0\psi_0=\lambda_0\psi_0,\qquad \|\psi_0\|_2=1,
\]

\[
w_\theta(n)=(T_0e^{\theta E})^n\psi_0,
\qquad a_\theta(n)=M_\theta w_\theta(n).
\tag{7}
\]

Here \(E\) is the diagonal one-slice energy, with values \(\pm2\beta\). Define

\[
c_s=M_{m-s}a_s(n)=M_mw_s(n),\qquad
c_t=M_{m-t}a_t(n)=M_mw_t(n).
\tag{8}
\]

These factors are required because the central source in (3) has full amplitude \(m\) at both slab boundaries. Its unnormalized slab path weight is

\[
c_s(x_{-h})
\prod_{j=-h}^{h-1}T_m(x_j,x_{j+1})
c_t(x_h),
\qquad
Z_{s,t}=\langle c_s,T_m^{2h}c_t\rangle.
\tag{9}
\]

The same formula also applies at \(h=0\): the central transfer product is empty, and \(c_sc_t=a_s(n)a_t(n)\) pointwise.

Let

\[
A_s=\|a_s(n)\|_2,\qquad A_t=\|a_t(n)\|_2,
\qquad C=\langle a_s(n),a_t(n)\rangle,
\]

\[
\mathcal A_n=C/(A_sA_t),\qquad
q_n(x)=\frac{a_s(n,x)a_t(n,x)}{C}
=\frac{c_s(x)c_t(x)}{C}.
\tag{10}
\]

The actual short-plane theorem gives \(-\log\mathcal A_n\le L_nd^2/2\).

Positivity and \(|E|\le2\beta\) imply the componentwise growth bound

\[
\lambda_0e^{-2\beta\theta}w_\theta(n)
\le w_\theta(n+1)
\le\lambda_0e^{2\beta\theta}w_\theta(n).
\tag{11}
\]

Moreover, \(|m-\theta|=d/2\) for \(\theta=s,t\), so

\[
\lambda_0e^{-(2\beta\theta+\beta d)}c_\theta
\le T_mc_\theta
\le\lambda_0e^{2\beta\theta+\beta d}c_\theta.
\tag{12}
\]

Indeed, \(T_mc_\theta=M_mT_0e^{mE}w_\theta(n)\); compare \(e^{mE}\) with \(e^{\theta E}\), then apply (11). Iterating these positive matrix inequalities is legitimate and introduces no width-dependent minimum eigenvalue.

## Outgoing order-two calculation

Squaring the central kernel of \(Q_{s,t}\) and dividing by that of \(P_s\) gives exactly

\[
\frac{T_m(x,y)^2}{T_s(x,y)}=T_t(x,y),
\tag{13}
\]

because \(2m-s=t\). In particular this operation does not create an inadmissible extrapolated coupling.

Put

\[
\zeta=M_{t-s}a_s(n)=M_tw_s(n).
\]

The two boundary factors in the same quotient are

\[
\frac{c_s^2}{a_s(n)}=\zeta,
\qquad
\frac{c_t^2}{a_s(n)}=\frac{a_t(n)^2}{\zeta}.
\tag{14}
\]

With \(Z_{s,s}=\|a_s(N)\|_2^2\), direct summation of the slab path weights therefore gives

\[
\exp D_2(Q_{s,t}\Vert P_s)
=\frac{Z_{s,s}}{Z_{s,t}^2}
\left\langle\zeta,T_t^{2h}\frac{a_t(n)^2}{\zeta}\right\rangle.
\tag{15}
\]

Although the right boundary quotient need not itself be a physical half-source vector, self-adjointness moves the positive power onto \(\zeta\). Its growth is controlled directly:

\[
T_t\zeta=M_tT_0e^{tE}w_s(n)
\le\lambda_0e^{2\beta(s+d)}\zeta.
\tag{16}
\]

The lower comparison is also valid, but only the upper one is needed here. Consequently

\[
\left\langle\zeta,T_t^{2h}\frac{a_t(n)^2}{\zeta}\right\rangle
\le\lambda_0^{2h}e^{4\beta(s+d)h}A_t^2.
\tag{17}
\]

The other two factors satisfy

\[
Z_{s,s}\le\lambda_0^{2h}e^{4\beta sh}A_s^2,
\qquad
Z_{s,t}\ge\lambda_0^{2h}e^{-(4\beta t+2\beta d)h}C.
\tag{18}
\]

Insert these in (15). The powers of \(\lambda_0\) cancel, and the remaining exponent is

\[
4\beta(s+d)h+4\beta sh+2(4\beta t+2\beta d)h
=8\beta(s+t+d)h
=16\beta\max\{s,t\}h.
\]

Thus

\[
\exp D_2(Q_{s,t}\Vert P_s)
\le e^{16\beta\max\{s,t\}h}\mathcal A_n^{-2}.
\tag{19}
\]

The plane affinity estimate proves (4) for this orientation. Reflection preserves both endpoint laws and exchanges \(Q_{s,t}\) with \(Q_{t,s}\). Reflection followed by parameter exchange proves the same bound with target \(P_t\), and also proves both bounds for \(Q_{t,s}\). Monotonicity of Rényi divergence in its order gives the stated orders through two and their relative-entropy limit.

For \(h=0\), (15) is an exact plane identity:

\[
D_2(Q_{s,t}\Vert P_s)
=D_2(Q_{s,t}\Vert P_t)
=-2\log\mathcal A_n.
\tag{20}
\]

Equality (20) is asserted here only at finite width. Its uniform upper bound passes canonically.

## Exterior-swap entropy

The left and right endpoint marginals of (9) are

\[
\pi_L(x)=\frac{c_s(x)(T_m^{2h}c_t)(x)}{Z_{s,t}},
\qquad
\pi_R(x)=\frac{c_t(x)(T_m^{2h}c_s)(x)}{Z_{s,t}}.
\tag{21}
\]

By (12), their densities relative to \(q_n\) obey the pointwise upper bounds

\[
\log\frac{\pi_L}{q_n}\le(8\beta t+4\beta d)h,
\qquad
\log\frac{\pi_R}{q_n}\le(8\beta s+4\beta d)h.
\]

Therefore

\[
D(\pi_L\Vert q_n)+D(\pi_R\Vert q_n)
\le16\beta\max\{s,t\}h.
\tag{22}
\]

Define

\[
r_c(x)=\log\frac{c_s(x)}{c_t(x)}-\log\frac{A_s}{A_t}
=\log\frac{a_s(n,x)}{a_t(n,x)}-\log\frac{A_s}{A_t}
+\frac{t-s}{2}E(x).
\tag{23}
\]

The central correction in the last term is essential. The exact boundary likelihood ratio gives

\[
D(Q_{s,t}\Vert Q_{t,s})
=\pi_L(r_c)-\pi_R(r_c).
\tag{24}
\]

Reflection shows that the reverse divergence has the same value. With \(\delta=t-s\), the two exponential moments under \(q_n\) are

\[
q_n(e^{r_c})=\mathcal A_n^{-1}P_{n,0,s}(e^{\delta E/2}),
\qquad
q_n(e^{-r_c})=\mathcal A_n^{-1}P_{n,0,t}(e^{-\delta E/2}).
\tag{25}
\]

The absolute covariance row bound gives

\[
|P_{n,0,t}(E)-P_{n,0,s}(E)|\le C_Ed.
\]

Hoeffding's bounded-variable estimate, with \(E\in[-2\beta,2\beta]\), bounds each centered log moment in (25) by \(\beta^2d^2/2\). Hence

\[
\log q_n(e^{r_c})+\log q_n(e^{-r_c})
\le-2\log\mathcal A_n+
\left(\frac12C_E+\beta^2\right)d^2.
\tag{26}
\]

For any positive density \(\pi\) relative to \(q\), the elementary entropy variational inequality is

\[
\pi(f)\le D(\pi\Vert q)+\log q(e^f).
\]

Apply it to \((\pi_L,r_c)\) and \((\pi_R,-r_c)\). Equations (22), (24), (26), and the plane affinity bound prove (5). At \(h=0\), both endpoint marginals equal \(q_n\), and (24) is exactly zero.

## A literal central amplitude

The change from \(Q_{s,t}\) to \(Q_{s,t}^{r}\) is the slab-measurable exponential tilt \((r-m)B_c\). Every central amplitude on this path lies in \([0,1]\). Its source variance is at most \(C_Ep\), so

\[
D(Q_{s,t}^{r}\Vert Q_{s,t})
\le\frac12C_Ep(r-m)^2.
\tag{27}
\]

For any three positive probability laws, an entropy transport inequality follows directly from the variational formula:

\[
D(U\Vert P)
\le2D(U\Vert R)+D_2(R\Vert P).
\tag{28}
\]

Indeed, write \(D(U\Vert P)=D(U\Vert R)+U\log(dR/dP)\), and apply the variational inequality relative to \(R\) to the second term. Its exponential normalizer is \(R(dR/dP)=\exp D_2(R\Vert P)\). This argument is not an assumed triangle inequality for relative entropy.

Applying (28) with \(U=Q_{s,t}^{r}\), \(R=Q_{s,t}\), and either endpoint law proves (6). In particular, when \((s,t)=(0,1)\) and \(r\in\{0,1\}\), every source bond has literal amplitude zero or one. Both endpoint targets satisfy

\[
D(Q_{0,1}^{r}\Vert P_0),\ D(Q_{0,1}^{r}\Vert P_1)
\le\frac14C_E(2h+1)+16\beta h+L_n.
\tag{29}
\]

For fixed slab thickness this is an \(O(\log N)\) bound for an actual unit-strength mixed source. Its direction is from the mixed law toward each uniform endpoint; no reverse or endpoint-to-endpoint conclusion is asserted.

## Exact residual for endpoint entropy

At finite width let \(F(s,t)\) be the logarithm of the full partition ratio for the source in (3) at \(r=m\), and put

\[
\Xi(s,t)=\tfrac12[F(s,s)+F(t,t)]-F(s,t).
\]

The physical slab densities obey the pointwise relation

\[
q_{s,t}\,q_{t,s}=e^{2\Xi(s,t)}p_s p_t.
\tag{30}
\]

Its expectation under the mixed law gives the exact outgoing identity

\[
D(Q_{s,t}\Vert P_s)+D(Q_{s,t}\Vert P_t)
=D(Q_{s,t}\Vert Q_{t,s})+2\Xi(s,t).
\tag{31}
\]

Its expectation under either reflection-invariant endpoint law gives

\[
\boxed{\quad
D(P_t\Vert P_s)=2D(P_t\Vert Q_{s,t})+2\Xi(s,t),
\qquad
D(P_s\Vert P_t)=2D(P_s\Vert Q_{s,t})+2\Xi(s,t).
\quad}
\tag{32}
\]

For this last step, reflection makes the two divergences from a fixed endpoint to \(Q_{s,t}\) and \(Q_{t,s}\) equal. The known physical covariance estimate gives

\[
|\Xi(s,t)|\le\tfrac12\mathcal L_{N,h}d^2,
\qquad
\mathcal L_{N,h}
=\tfrac14C_E(2h+1)
+D[1+\log(N+h)+\log(2n)].
\tag{33}
\]

Consequently the desired uniform finite-width endpoint estimate is equivalent, up to model constants, to bounding both reverse divergences \(D(P_s\Vert Q_{s,t})\) and \(D(P_t\Vert Q_{s,t})\) at order \(d^2[h+\log(2N)]\). The new outgoing estimates (4) concern the opposite direction. Neither (28) nor the swap bound reverses that direction.

This is an exact residual criterion within the actual finite-strip physical model. Equations (30)–(32) are not asserted as canonical infinite-slab identities. A uniform bound for the reverse divergences would, however, prove the corresponding canonical endpoint inequality by the same observation passage used below.

## Canonical passage and scope

For fixed \(N,h,s,t,r\), all source tilts are bounded and strictly positive, uniformly in width. Apply data processing to any finite set of observed physical slab spins. Local convergence passes its probabilities and each finite source tilt to the canonical law. Increase the observation to the entire slab. Conditional likelihood martingales converge in every finite \(L^p\), since the full finite-source likelihood ratios are bounded; this passes the order-two moments and the relative entropies. Thus (4)–(6) and (29) hold for the canonical complete physical slab with the same constants. Reflection also proves the canonical equality of the two swap entropy directions.

The result gives actual mixed-source Rényi control through order two and an actual unit-strength forward entropy bound. It does not remove the factor \(N\) from the previously proved endpoint entropy window, bound the reverse divergences isolated in (32), establish a positive overlap of entire translated line states, or identify a continuum displacement observable. No stationarity of the mixed slab was assumed. No higher conditional moment on a graph of several glued half-spaces was substituted for an actual physical covariance.

The corrected boundary factors, kernel quotient, exponent cancellation, endpoint normalization, entropy variational step, and residual identities were reconstructed independently from the proposals of the coordinating slab author (`lattice_response`). No earlier proof check or numerical scan was rerun. Only this research note was created; no canonical file, navigation file, or commit was changed.

## Final canonical review

The actual written [mixed-slab entropy theorem](../work/mixed-slab-entropy.md), all equations (1)–(25), was subsequently read in full. The linked [conditional susceptibility identity](slab-entropy-transfer.md) was also read at its point of use. The final mathematical review passes.

* Canonical (1)–(6) state the correct physical sources and divergence directions. The order-two and order-one bounds run from the actual mixed law to either uniform endpoint. The central-amplitude extension runs in the same direction. The plane equalities are explicitly restricted to finite width. The literal sources at \((s,t,r)=(0,1,0)\) and \((0,1,1)\) are correctly described, and the thickness cost is not silently claimed to contain \(d^2\).
* Canonical (7)–(16) retain both endpoint corrections \(c_s=M_{m-s}a_s\) and \(c_t=M_{m-t}a_t\). Their product is \(a_sa_t\), while the outgoing second-moment quotient has exactly the kernel \(T_t\), the positive vector \(b=M_tw_s(n)\), and the inverse vector \(a_t(n)^2/b\). Self-adjointness moves the entire positive matrix power onto \(b\), where its growth is controlled. The three exponent contributions sum to \(16\beta\max(s,t)h\), and the transfer eigenvalue powers cancel. Reflection and parameter exchange give the other target with the same constant. No doubled or extrapolated amplitude is used. The calculation needs only \(n=N-h\ge1\), so there is no unmentioned thin-slab restriction.
* Canonical (17)–(18) use the full central source with variance bound \(C_E(2h+1)\). The exponential-family entropy bound has coefficient one half. The variational transport inequality then introduces the factor two and gives exactly \(C_E(2h+1)(r-m)^2+C_{\rm out}\). Its direction is correct and does not rely on an entropy triangle inequality. The finite-observation and likelihood-martingale passage of the order-two bound is legitimate because each fixed finite-source likelihood ratio is bounded and strictly positive. The central tilt can then be handled directly in the canonical law.
* Canonical (19)–(23) use the corrected boundary ratio, including \((t-s)E/2\). The two endpoint entropy upper bounds sum to \(16\beta\max(s,t)h\). The two exact reference exponential moments each contain \(\mathcal A_n^{-1}\); the mean difference contributes at most \(C_Ed^2/2\), and the two centered scalar moments contribute \(\beta^2d^2\). These give the stated swap bound in both directions. Its canonical equality of the two directions follows from reflection, while the pointwise product identity behind (23) is used only at finite width.
* Canonical (24) follows directly by writing the marginal log density as \(K_u-\Phi(u)\), where \(K_u=\log\mathbb E_0[e^{uB}\mid\mathscr S_h]\), and using \(K_u''=U_u\) together with total variance \(\Phi''(u)=I_u+\mathbb E_{P_u}U_u\). Taylor expansion based at \(t\) has weight \(u-s\), and expansion based at \(s\) has weight \(t-u\), exactly as displayed. All expectations under the differing observed laws are retained. Boundedness of the finite source justifies the derivatives and integrals on the canonical probability space without a Markov assertion.
* Canonical (25) has the correct sign of \(2\Xi\). The pointwise finite-strip identity \(q_{s,t}q_{t,s}=e^{2\Xi}p_sp_t\), followed by reflection under each uniform endpoint, gives both displayed reverse-divergence formulas. Thus the outgoing order-two theorem does not bound the reverse terms needed for endpoint-to-endpoint entropy. No canonical factorization equality is inferred.

All constants, endpoint cases, parameter ranges, spatial limits, and linked source interfaces check. The sole requested canonical prose clarification after (20) is incorporated and confirmed: the two displayed **upper bounds** sum to the stated constant; the divergences themselves are not asserted equal to that constant. This does not change any equation or conclusion. The source note's central-amplitude superscripts were also corrected typographically. No mathematical correction remains.

The partial theorem is substantive for actual physical laws, including literal unit-strength sources. Its remaining-endpoint section accurately preserves the unresolved sharper entropy target and the existing window's factor \(N\). No new avenue, old proof rerun, numerical scan, canonical edit, navigation edit, or commit was performed in this final review.
