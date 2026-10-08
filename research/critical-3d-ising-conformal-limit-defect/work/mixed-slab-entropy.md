# Entropy from a physical mixed slab source

Research date: 2026-10-08. This note proves order-two Rényi bounds from an actual mixed-source physical slab law toward either uniform-source endpoint. The cost is \(O(h+(t-s)^2\log N)\), uniformly in transverse width and for the canonical complete slab. The same comparison gives outgoing relative-entropy bounds for any admissible central amplitude, including a literal one-sided unit-strength row shift.

The corresponding logarithmic bound between the two uniform endpoint laws in both relative-entropy directions remains unresolved. An exact conditional-susceptibility identity below identifies the missing term; the outgoing bounds here do not assume a triangle inequality for relative entropy. The later [boundary-score theorem](slab-boundary-score-entropy.md) controls the actual log likelihood in both directions and gives a different, subextensive \(o(N)\) bound whenever \(h=o(N)\), including fixed unit amplitude. It also treats the reverse endpoint-to-mixed directions, without removing the conditional-susceptibility term in the identity below.

For finite observations \(D\) in the central plane, the later [conditional susceptibility contrast](pinned-susceptibility-contrast.md) bounds the transported term uniformly in source length, with \(M_{|D|}=O(|D|^{18/5})\) and an explicit cubic entropy remainder. Its polynomial observation-size cost does not resolve the logarithmic complete-slab target.

The later [complete-plane fluctuation theorem](plane-susceptibility-fluctuation.md) and [complete-slab extension](slab-susceptibility-fluctuation.md) bound the actual conditional susceptibility relative to the unconditional source variance in \(L^2\), without observation-cardinality cost. The bound is \(O(\sqrt N[1+\log(2N)]^{3/2})\) at fixed thickness and yields normalized bulk cancellation under the actual mixed law for logarithmic half-thickness \(h\le\gamma\log N\) when \(8\beta^2K^2|t-s|^2+24\beta\gamma<1\). This controls the mixed-law expectation of each endpoint susceptibility; transport to the opposite uniform endpoint and logarithmic endpoint entropy remain unresolved.

## Physical source and theorem

Use \(\beta=\beta_c\), \(K=K_{\rm IR}\), and the physical rung energy \(E_k=2\beta\alpha_{q_k}\). Fix \(N\ge1\) and \(0\le h<N\), and put

\[
n=N-h,\qquad p=2h+1,\qquad
d=|t-s|,\qquad m=(s+t)/2,
\]

\[
B_c=\sum_{k=-h}^{h}E_k,\qquad
H_-=\sum_{k=-N}^{-h-1}E_k,\qquad
H_+=\sum_{k=h+1}^{N}E_k.
\tag{1}
\]

Let \(P_\theta=P_{N,h,\theta}\) be the complete physical slab law under the uniform source \(\theta(H_-+B_c+H_+)\). Let \(Q_{s,t}^{\,r}\) be the same slab marginal under

\[
sH_-+tH_++rB_c,\qquad s,t,r\in[0,1].
\tag{2}
\]

Write \(Q_{s,t}=Q_{s,t}^{\,m}\). Thus \(Q_{s,t}\) is a literal deterministic physical coupling field, with the full central source at its midpoint amplitude. Define

\[
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right),\qquad
L_n=\beta^2\left[1+\frac{4\pi^2}{3}K^2+8K^2\log(2n)\right],
\]

\[
C_{\rm out}=16\beta\max\{s,t\}\,h+L_nd^2.
\tag{3}
\]

**Theorem.** Uniformly on the finite transverse strips and for the canonical complete physical slab,

\[
\boxed{\quad
D_2(Q_{s,t}\Vert P_s),\quad
D_2(Q_{s,t}\Vert P_t)
\le C_{\rm out}.
\quad}
\tag{4}
\]

Here \(D_2(Q\Vert P)=\log\mathbb E_P[(dQ/dP)^2]\). Monotonicity of Rényi divergence gives the same upper bound for every order \(1\le\alpha\le2\), with \(D_1\) interpreted as relative entropy.

For every admissible central amplitude \(r\),

\[
\boxed{\quad
D(Q_{s,t}^{\,r}\Vert P_s),\quad
D(Q_{s,t}^{\,r}\Vert P_t)
\le C_Ep(r-m)^2+C_{\rm out}.
\quad}
\tag{5}
\]

At \(h=0\), the midpoint law is the physical Hellinger midpoint on every finite strip and

\[
D_2(Q_{s,t}\Vert P_s)=D_2(Q_{s,t}\Vert P_t)
=-2\log\mathcal A(P_s,P_t)\le L_Nd^2.
\tag{6}
\]

The equalities in (6) are finite-width identities; the bounds hold canonically. In particular, with \(s=0,t=1\) and \(r=0\) or \(1\), (5) gives \(O(h+\log(2N))\) outgoing entropy bounds for the physical one-sided unit shift. At \(r=0\), only the positive exterior row block is shifted. At \(r=1\), the central block and the positive exterior block are shifted.

The \(h\)-term in (4) does not have an additional factor \(d^2\). It vanishes from the theorem at a single observed plane. No bound on \(D(P_s\Vert P_t)\) or \(D(P_t\Vert P_s)\) is inferred from (4).

## Correct transfer boundary weight

Use the established finite-width transfer notation

\[
M_\theta=e^{\theta E/2},\qquad
T_\theta=M_\theta T_0M_\theta,\qquad
a_\theta(k)=T_\theta^kM_\theta\psi_0,
\tag{7}
\]

where \(T_0\psi_0=\lambda_0\psi_0\), \(\|\psi_0\|_2=1\), and \(T_0\) is symmetric with positive entries. It is useful also to write

\[
w_\theta(k)=(T_0e^{\theta E})^k\psi_0,\qquad
a_\theta(k)=M_\theta w_\theta(k).
\]

The source at the central boundary slices in \(Q_{s,t}\) is \(m\), not the average of \(m\) with the exterior amplitude. Its transfer boundary vectors are therefore

\[
c_s=M_{m-s}a_s(n)=M_mw_s(n),\qquad
c_t=M_{m-t}a_t(n)=M_mw_t(n).
\tag{8}
\]

In particular \(c_sc_t=a_s(n)a_t(n)\) pointwise. Omitting the factors \(M_{m-s},M_{m-t}\) would describe a different source at the two boundary slices.

Put

\[
A_s=\|a_s(n)\|_2,\qquad A_t=\|a_t(n)\|_2,\qquad
C_n=\langle a_s(n),a_t(n)\rangle,\qquad
\mathcal A_n=C_n/(A_sA_t).
\tag{9}
\]

The short-plane theorem gives \(-2\log\mathcal A_n\le L_nd^2\). The uniform-source and mixed-source unnormalized slab weights have transfer normalizers

\[
Z_s=\|a_s(N)\|_2^2,\qquad
Z_{s,t}=\langle c_s,T_m^{2h}c_t\rangle.
\tag{10}
\]

Each normalizer equals the corresponding physical partition ratio multiplied by the common factor \(\lambda_0^{2N}\).

## Positive growth and cancellation of the negative power

The already established pointwise norm-growth mechanism gives

\[
a_\theta(k+1)\le\lambda_0e^{2\beta\theta}a_\theta(k),
\qquad
w_\theta(k+1)\in
[\lambda_0e^{-2\beta\theta}w_\theta(k),
\lambda_0e^{2\beta\theta}w_\theta(k)].
\tag{11}
\]

All inequalities in this section are componentwise. Since
\(T_mc_t=M_mT_0e^{mE}w_t(n)\), comparison with \(e^{tE}\) and (11) imply

\[
T_mc_t\ge\lambda_0e^{-(2\beta t+\beta d)}c_t.
\]

Positive iteration and (8) therefore give

\[
Z_{s,t}\ge
\lambda_0^{2h}e^{-(4\beta t+2\beta d)h}C_n,\qquad
Z_s\le\lambda_0^{2h}e^{4\beta s h}A_s^2.
\tag{12}
\]

Now square the mixed physical slab density and divide by the uniform-\(s\) density. The central step kernel is exactly \(T_t\), since \(2m-s=t\). Its two boundary weights become

\[
b=M_{t-s}a_s(n)=M_tw_s(n),\qquad
\frac{a_t(n)^2}{b}.
\tag{13}
\]

Thus the order-two moment has the exact finite-strip formula

\[
\mathbb E_{P_s}\left(\frac{dQ_{s,t}}{dP_s}\right)^2
=\frac{Z_s}{Z_{s,t}^2}
\left\langle b,T_t^{2h}\frac{a_t(n)^2}{b}\right\rangle.
\tag{14}
\]

All vector divisions are pointwise. Although the second vector contains an inverse weight, self-adjointness transfers the matrix onto the first vector. Comparing \(e^{tE}\) with \(e^{sE}\) gives

\[
T_tb\le\lambda_0e^{2\beta(s+d)}b,
\qquad
\left\langle b,T_t^{2h}\frac{a_t(n)^2}{b}\right\rangle
\le\lambda_0^{2h}e^{4\beta(s+d)h}A_t^2.
\tag{15}
\]

Insert (12) and (15) into (14). All powers of \(\lambda_0\) cancel. Since \(s+t+d=2\max(s,t)\),

\[
\mathbb E_{P_s}\left(\frac{dQ_{s,t}}{dP_s}\right)^2
\le
e^{8\beta(s+t+d)h}\frac{A_s^2A_t^2}{C_n^2}
=e^{16\beta\max(s,t)h}\mathcal A_n^{-2}.
\tag{16}
\]

This proves the first bound in (4). Reflection exchanges \(Q_{s,t}\) with \(Q_{t,s}\) while leaving each uniform endpoint law invariant. Exchanging \(s,t\) then proves the second bound with the same constant.

No extrapolated amplitude \(2t-s\) is introduced. The cancellation in (14)–(15) is why an order-two bound is available for this outgoing mixed-state comparison. The corresponding uniform-endpoint Rényi formula has a different negative-power structure and is not estimated by this calculation.

The proof uses forward growth from \(n\) and requires only \(n\ge1\), so (4) holds for every \(h<N\), including slabs thicker than half the source.

## Central amplitude and spatial passage

The change \(Q_{s,t}\to Q_{s,t}^{\,r}\) is the actual slab-measurable exponential tilt \((r-m)B_c\). Every intermediate coupling is admissible, and the signed energy row sum gives \(\operatorname{Var}(B_c)\le C_Ep\). Therefore

\[
D(Q_{s,t}^{\,r}\Vert Q_{s,t})
\le\frac12C_Ep(r-m)^2.
\tag{17}
\]

For positive laws \(R,Q,P\), the entropy variational inequality implies

\[
D(R\Vert P)
=D(R\Vert Q)+\mathbb E_R\log\frac{dQ}{dP}
\le2D(R\Vert Q)+D_2(Q\Vert P).
\tag{18}
\]

To verify the direction, apply Jensen under \(R\) to
\(\log[(dQ/dP)/(dR/dQ)]\); its exponential has \(R\)-expectation
\(\int(dQ/dP)\,dQ\). Combining (17), (18), and (4) proves (5).

For the canonical order-two bound, first restrict each finite-width law to a finite set of observed slab spins. Rényi divergence decreases under this restriction. Local convergence passes the finitely many probabilities under their bounded finite source tilts. Exhaust the observed slab; conditional likelihood martingales pass their second moments to the complete marginal. At fixed finite source the likelihoods and their inverses are bounded, so the limiting density is well defined and these passages are legitimate. This proves (4) canonically. Equation (5) can then be proved directly in the canonical state using the bounded central source and (18).

The exact transfer formulas (6) and (14) are asserted only at finite width. No factorization across an infinite physical boundary is needed.

## Orientation entropy

There is also an entropy estimate for the two physical exterior orientations:

\[
\boxed{\quad
D(Q_{s,t}\Vert Q_{t,s})=
D(Q_{t,s}\Vert Q_{s,t})
\le16\beta\max(s,t)h+
\left(L_n+\frac12C_E+\beta^2\right)d^2.
\quad}
\tag{19}
\]

The equality follows from reflection. On a finite strip, let \(\pi_L,\pi_R\) be the two endpoint marginals of the bridge with weights \(c_s,T_m^{2h},c_t\), and let the reference plane law be
\(q_n=a_s(n)a_t(n)/C_n=c_sc_t/C_n\).
The logarithmic likelihood ratio is
\[
\log\frac{dQ_{s,t}}{dQ_{t,s}}
=r(X_{-h})-r(X_h),\qquad r=\log(c_s/c_t).
\]

The upper and lower versions of the growth estimate in (12) imply

\[
D(\pi_L\Vert q_n)\le(8\beta t+4\beta d)h,\qquad
D(\pi_R\Vert q_n)\le(8\beta s+4\beta d)h.
\tag{20}
\]

The two upper bounds sum to \(16\beta\max(s,t)h\). Put \(\delta=t-s\) and
\[
r_c=\log\frac{a_s(n)}{a_t(n)}
-\log\frac{A_s}{A_t}+\frac{\delta E}{2}.
\]
The deterministic centering cancels in the endpoint difference. Direct summation gives

\[
\mathbb E_{q_n}e^{r_c}
=\mathcal A_n^{-1}\mathbb E_{P_{n,0,s}}e^{\delta E/2},
\qquad
\mathbb E_{q_n}e^{-r_c}
=\mathcal A_n^{-1}\mathbb E_{P_{n,0,t}}e^{-\delta E/2}.
\tag{21}
\]

The full-source derivative of the central mean has absolute value at most \(C_E\), by the absolute covariance row sum. Thus
\(|\mathbb E_{P_{n,0,t}}E-\mathbb E_{P_{n,0,s}}E|\le C_Ed\).
Also \(E\) has range \(4\beta\), so Hoeffding's scalar bound gives a centered logarithmic moment at parameter \(\delta/2\) of at most \(\beta^2d^2/2\). Consequently

\[
\log\mathbb E_{q_n}e^{r_c}
+\log\mathbb E_{q_n}e^{-r_c}
\le-2\log\mathcal A_n+
\left(\frac12C_E+\beta^2\right)d^2.
\tag{22}
\]

Apply the entropy variational inequality to \(r_c\) under \(\pi_L\) and to \(-r_c\) under \(\pi_R\). Equations (20)–(22) prove (19) at finite width. Passing finite observed marginals and exhausting the slab proves its canonical inequality. At \(h=0\), the two mixed laws agree exactly.

The finite-strip density identity behind the outgoing entropy is

\[
D(Q_{s,t}\Vert P_s)+D(Q_{s,t}\Vert P_t)
=2\Xi(s,t)+D(Q_{s,t}\Vert Q_{t,s}),
\tag{23}
\]

where \(\Xi=[F(s,s)+F(t,t)]/2-F(s,t)\) is the established mixed partition exponent. This identity follows by multiplying the two mixed densities pointwise. It is consistent with (4), but no canonical factorization identity is needed for the entropy bounds already passed above.

## Remaining endpoint comparison

Let \(B=H_-+B_c+H_+\), \(\Phi(u)=\log\mu_0e^{uB}\), and

\[
U_u=\operatorname{Var}_{\mu_{N,u}}(B\mid\mathscr S_h).
\]

The bounded-source conditional exponential defines this variable directly in the canonical state. For \(s<t\), exact Taylor identities give

\[
\begin{aligned}
D(P_t\Vert P_s)
&=\int_s^t(u-s)
\left[I_u+\mathbb E_{P_u}U_u-\mathbb E_{P_t}U_u\right]du,\\
D(P_s\Vert P_t)
&=\int_s^t(t-u)
\left[I_u+\mathbb E_{P_u}U_u-\mathbb E_{P_s}U_u\right]du.
\end{aligned}
\tag{24}
\]

Their detailed derivation is recorded in [slab-entropy-transfer.md](../msg/slab-entropy-transfer.md). The Fisher parts have the desired \(O(d^2[h+\log(2N)])\) bound. The remaining parts transport the hidden conditional susceptibility to a different observed law. Existing signed-row moments control \(U_u\) in its matching law on the extensive \(N\) scale; they do not yet control these transported differences on the projected scale.

At finite width the endpoint obstacle can also be expressed using the actual mixed law:

\[
D(P_t\Vert P_s)=2D(P_t\Vert Q_{s,t})+2\Xi(s,t),\qquad
D(P_s\Vert P_t)=2D(P_s\Vert Q_{s,t})+2\Xi(s,t).
\tag{25}
\]

Reflection makes the expectations of \(\log q_{s,t}\) and \(\log q_{t,s}\) equal under each uniform endpoint law, proving (25) from the same pointwise identity as (23). Thus outgoing control from \(Q_{s,t}\) in (4)–(5) does not remove the reverse comparisons in (25).

The present theorem supplies actual physical mixed-state entropy bounds, including unit-strength sources. It neither disproves nor establishes the sharper uniform-endpoint entropy target and does not remove the \(N\)-factor from the previously proved endpoint entropy window.

## Review

The independent [source derivation and final actual-file review](../msg/slab-entropy-score.md) and a second [complete written review](../msg/mixed-slab-entropy-review.md) passed all (1)–(25), including the corrected boundary factors, cancellation of the inverse weight, all divergence directions, the central entropy transport, and the finite-width/canonical distinction. The [conditional-susceptibility derivation](../msg/slab-entropy-transfer.md) records the exact remaining endpoint term. The research lead read and reconstructed both the complete canonical proof and the detailed source notes, then read both actual-file reviews. The sole requested prose clarification after (20) was incorporated. The established affinity, Fisher, signed-energy, and score-moment proofs were used as inputs without rerunning their earlier checks. No navigation file or commit was changed.
