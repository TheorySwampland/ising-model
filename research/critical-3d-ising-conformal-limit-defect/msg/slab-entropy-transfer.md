# Conditional susceptibility in slab entropy transfer

Research date: 2026-10-08. Baseline: `3e4492564c1881bd4d409403bf3a0b6cbd0c0cb5`. This investigation derives exact physical-slab entropy identities and the finite-strip Rényi transfer formula. It does not establish the proposed \(O((t-s)^2[h+\log N])\) relative-entropy bound or an order-greater-than-one Rényi bound on that scale. The identities isolate the additional input needed beyond the proved affinity theorem.

## Exact projected entropy identity

Write \(B=B_N=\sum_{k=-N}^{N}2\beta\alpha_{q_k}\), let \(\mu_u\propto e^{uB}\mu_0\), and observe the complete physical slab sigma-algebra \(\mathscr S_h\). At fixed \(N,h\), define

\[
\Phi(u)=\log\mu_0(e^{uB}),\qquad
K_u=\log\mathbb E_{\mu_0}[e^{uB}\mid\mathscr S_h],
\]

\[
U_u=\partial_u^2K_u
=\operatorname{Var}_{\mu_u}(B\mid\mathscr S_h),
\qquad
I_u=\operatorname{Var}_{\mu_u}
\bigl(\mathbb E_{\mu_u}[B\mid\mathscr S_h]\bigr).
\tag{1}
\]

The complete slab marginal is \(dP_u/dP_0=e^{K_u-\Phi(u)}\), and total variance gives

\[
\Phi''(u)=I_u+\mathbb E_{P_u}U_u.
\tag{2}
\]

These are canonical identities: the finite source is bounded, so its conditional exponential and all required derivatives exist directly on the infinite-volume probability space. No infinite-plane Markov property is used.

For \(s<t\), Taylor's formula based at the final endpoint gives

\[
K_t-K_s=(t-s)\partial_tK_t
-\int_s^t(u-s)U_u\,du.
\]

Taking expectation under \(P_t\), with \(\mathbb E_{P_t}\partial_tK_t=\Phi'(t)\), proves

\[
\boxed{\quad
D(P_t\Vert P_s)
=\int_s^t(u-s)
\left[I_u+\mathbb E_{P_u}U_u-\mathbb E_{P_t}U_u\right]du.
\quad}
\tag{3}
\]

Taylor's formula based at the initial endpoint similarly gives

\[
\boxed{\quad
D(P_s\Vert P_t)
=\int_s^t(t-u)
\left[I_u+\mathbb E_{P_u}U_u-\mathbb E_{P_s}U_u\right]du.
\quad}
\tag{4}
\]

The first term of either integral is at most \(W_{N,h}(t-s)^2/2\), by the proved uniform Fisher theorem. The remaining terms compare the conditional susceptibility \(U_u\) under a different amplitude's **observed** law. They have no established sign or bound on the desired logarithmic scale.

At finite transverse width, \(U_u\) decomposes into the two exterior conditional variances, since the central source is slab-measurable and the open halves are conditionally independent given the slab. The two terms are functions of the boundary spin configurations. Their expectation under \(P_t\), while the conditional fluctuation is computed at amplitude \(u\), is not an ordinary energy covariance in one deterministic physical coupling field. Replacing that expectation by \(\mathbb E_{P_u}U_u\) would silently delete the unproved term in (3).

For the symmetric entropy, the residual is explicitly

\[
\begin{aligned}
D(P_t\Vert P_s)+D(P_s\Vert P_t)
={}&(t-s)\int_s^t I_u\,du\\
&+\int_s^t\left[
(t-s)\mathbb E_{P_u}U_u
-(u-s)\mathbb E_{P_t}U_u
-(t-u)\mathbb E_{P_s}U_u\right]du.
\end{aligned}
\tag{5}
\]

Thus an appropriate upper transport estimate for this conditional-susceptibility residual would complete the entropy objective. The existing scalar pressure cancellation for affinity does not supply that estimate.

## Moment control does not yet remove the residual

The new uniform signed-row moments imply, at the matching amplitude,

\[
\|U_u\|_{L^p(P_u)}
\le\|B-\mu_u(B)\|_{L^{2p}(\mu_u)}^2
\le C_p(2N+1),\qquad p\ge1.
\tag{6}
\]

The first inequality follows by bounding conditional variance by the conditional second moment around the full mean, and then applying conditional Jensen. The second uses the already proved signed-row score bound with coefficient vector \(2\beta\mathbf1_{[-N,N]}\); its norm is \(2\beta\sqrt{2N+1}\).

This is a valid uniform bound in the actual inhomogeneous background, but its scale remains the full source length. It also does not by itself bound \(\|U_u\|_{L^p(P_t)}\) for \(t\ne u\) on the required scale. The issue is the transported fluctuation, not the existence of moments. No impossibility theorem for a sharper bound is asserted.

## Rényi transfer at finite width

Use the already verified transfer convention

\[
a_\theta(k)=T_\theta^kM_\theta\psi_0,
\quad M_\theta=e^{\theta E/2},
\quad T_\theta=M_\theta T_0M_\theta,
\quad n=N-h.
\]

For \(\alpha>1\), put

\[
r=(1-\alpha)s+\alpha t,
\qquad
w_\alpha(x)=a_s(n,x)^{1-\alpha}a_t(n,x)^\alpha.
\]

The exact Rényi moment of the complete physical slab is

\[
\boxed{\quad
\int p_t^\alpha p_s^{1-\alpha}
=\frac{\langle w_\alpha,T_r^{2h}w_\alpha\rangle}
{\|a_t(N)\|_2^{2\alpha}\|a_s(N)\|_2^{2(1-\alpha)}}.
\quad}
\tag{7}
\]

This is a finite-width identity. Every source half-amplitude is linear in the physical path exponent, so \(\theta\mapsto\log a_\theta(k,x)\) is convex. Consequently

\[
w_\alpha(x)\le a_r(n,x).
\tag{8}
\]

If \(r\in[0,1]\), positive transfer multiplication makes (7) at most the full-source Rényi partition ratio. With \(\Phi\) as above this gives only

\[
\begin{aligned}
D_\alpha(P_t\Vert P_s)
&\le\frac{\Phi(r)-\alpha\Phi(t)+(\alpha-1)\Phi(s)}{\alpha-1}\\
&\le\frac\alpha2 C_E(2N+1)(t-s)^2.
\end{aligned}
\tag{9}
\]

The final inequality integrates the full-source variance bound over the admissible extrapolation interval. This reproduces the full-source scale rather than the desired projected scale. When \(r\notin[0,1]\), the critically dominated comparison cannot simply be applied to that real extrapolated field; the finite outward-score bounds have their separate stated range.

The spectral Cauchy–Schwarz and positive-vector Hölder estimate used in the affinity theorem lower-bound a geometric-mean transfer expression. Equation (7), in contrast, requires an **upper** bound with a negative power of \(a_s\). Substituting (8) is legitimate, but leaves the extensive pressure term in (9). A sharper control of this negative-power boundary expression, or of the residual in (3)–(5), remains the concrete missing estimate.

## Scope

No existing proof or numerical scan was rerun. The identities concern the actual finite-source physical laws; they are not spectral toy counterexamples. They do not rule out the target entropy bound. No canonical file, navigation, or commit was changed.
