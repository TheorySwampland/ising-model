# Independent pressure-cancellation review for slab affinity

Research date: 2026-10-08. **Verdict: PASS.** The unrestricted quadratic slab-affinity argument passes an independent derivation. This review records the precise endpoint normalization, convex-pressure cancellation, Rényi transfer direction, constants, and order of limits. The completed written proof subsequently passed the [full-file review](slab-affinity-extension-review.md).

## Auxiliary physical central change

Use the exact transfer convention from [slab-affinity-swap-extension.md](slab-affinity-swap-extension.md): \(a_\theta(k)=T_\theta^kM_\theta\psi_0\), with \(M_\theta=e^{\theta E/2}\), \(T_\theta=M_\theta T_0M_\theta\). Fix an anchor amplitude \(a\), a target \(b\), and \(1\le h\le N/3\). Put \(n=N-h\), \(L=2n+1\), and \(d=|a-b|\).

Let \(Q_b\) have the target boundary vectors \(a_b(n)\), but central transfer \(T_a^{2h}\). This is a literal physical coupling model. Relative to \(P_b=P_{N,h,b}\), its source change is \((a-b)H_c\), where

\[
H_c=\frac12\sum_{j=-h}^{h-1}(E_j+E_{j+1}).
\]

The central interior amplitudes are \(a\), the two boundary amplitudes are \((a+b)/2\), and all exterior source amplitudes remain \(b\). The total source weight in \(H_c\) is \(2h\). At \(h=0\), the displayed sum is empty; equivalently, that case can be treated directly by the plane theorem. Writing two half-endpoint terms at \(h=0\) without the empty-sum convention would incorrectly include \(E_0\).

Let \(\Phi_\theta(L)\) be the logarithmic partition ratio for \(L\) consecutive rungs at uniform amplitude \(\theta\), and let \(\Phi_{b,\mathrm{mix}}(L+2h)\) be the corresponding ratio after the above central change. Positive-transfer Cauchy–Schwarz and the scalar Hölder inequality already checked in the linked note give

\[
-\log\mathcal A(P_a,Q_b)
\le3\varphi_n+\Psi,
\qquad
\varphi_n=-\log\mathcal A(P_{n,0,a},P_{n,0,b}),
\]

\[
\Psi=
\Phi_a(L-2h)+\frac12\Phi_a(L+2h)-\frac32\Phi_a(L)
+\frac12[\Phi_{b,\mathrm{mix}}(L+2h)-\Phi_b(L)].
\]

This normalization is exact: the powers of the original transfer maximum cancel. The initial half-source vectors \(M_\theta\psi_0\) are required for that cancellation and for the physical identification of the two boundary amplitudes.

## Length increment and mean comparison

All following statements may be used directly at finite transverse width. Write \(p_W(\theta)=\log(\lambda_\theta/\lambda_0)\) for the strip pressure. Two endpoint additions to a length-\(L\) segment, integrated over their independent amplitudes, give

\[
|\Phi_\theta(L+2)-2\Phi_\theta(L+1)+\Phi_\theta(L)|
\le\frac{D\theta^2}{(L+1)^2},
\qquad D=8\beta^2K_{\rm IR}^2.
\]

The increment limit is \(p_W(\theta)\), either from the positive transfer formula or from the known strip pressure. Summing the absolute curvature tail gives

\[
|p_W(\theta)-[\Phi_\theta(L+1)-\Phi_\theta(L)]|
\le\frac{D\theta^2}{L}.
\]

No sign of the length curvature is needed. In particular, the forward increment by \(2h\) has error at most \(2Dh\theta^2/L\), and the backward increment has error at most \(2Dh\theta^2/(L-2h)\).

The homogeneous strip mean is \(p'_W(b)=\bar\mu_{b,W}(E_0)\). Interpolating the missing exterior couplings from zero to \(b\), the signed energy covariance bound gives

\[
|\mu_{N,b,W}(H_c)-2h p'_W(b)|
\le\frac{4Dbh}{n}.
\]

Each central site is at distance at least \(n+1\) from either exterior tail, and the total central weight is \(2h\), giving the stated coefficient. The homogeneous limit in this step is only along the finite-width longitudinal strip, where the transfer representation identifies it directly.

## Convex-pressure cancellation

The absolute covariance row sum implies \(\operatorname{Var}(H_c)\le C_E\sum_jw_j^2\le2C_Eh\) along every admissible central interpolation. Hence

\[
\Phi_{b,\mathrm{mix}}(L+2h)
\le\Phi_b(L+2h)
+(a-b)\mu_{N,b,W}(H_c)+C_Ehd^2.
\]

Substitute this, the length increment estimates, and the mean comparison into \(\Psi\). The terms proportional to \(h\) are

\[
h[p_W(b)-p_W(a)+(a-b)p'_W(b)]\le0
\]

by convexity of the strip pressure. The remaining bound is

\[
\Psi\le\frac12C_Ehd^2+R,
\qquad
R=\frac{2Dh}{L-2h}+\frac{2Dh}{L}+\frac{2Dh}{n}.
\]

Since \(h\le N/3\) gives \(n\ge2h\),

\[
R\le\frac{5Dh}{n}\le\frac52D.
\]

The argument is uniform in transverse width. The pressure values disappear with a favorable sign, so no interchange of a pressure limit with the slab observation is required.

## Rényi transfer back to the actual target

For positive densities \(q,p,a_0\), two applications of Cauchy–Schwarz give

\[
\mathcal A(Q,A)^2
\le\mathcal A(P,A)\,\mathbb E_Q\sqrt{a_0/p}
\le\mathcal A(P,A)\exp\left[\frac12D_2(Q\Vert P)\right].
\]

Thus the useful direction is

\[
-\log\mathcal A(P,A)
\le-2\log\mathcal A(Q,A)+\frac12D_2(Q\Vert P).
\]

When \(d\le1/3\), orient the amplitudes so that \(2a-b\in[0,1]\). Such an orientation always exists. Since \(H_c\) is slab-measurable, the actual density of \(Q_b\) relative to \(P_b\) is its normalized central tilt. The interval through the doubled central change is admissible, including the half-weighted endpoints. Its second finite logarithmic difference gives

\[
D_2(Q_b\Vert P_b)\le2C_Ehd^2.
\]

Combining the estimates and using the short-plane bound \(\varphi_n\le L_nd^2/2\) proves the width-independent estimate

\[
-\log\mathcal A(P_a,P_b)
\le3L_nd^2+2C_Ehd^2+5D.
\]

## Removing the bounded remainder

First pass the last affinity inequality to the canonical complete-slab laws by finite observed marginals, local convergence, and exhaustion. Only then invoke the previously proved **canonical** Fisher estimate \(I_{N,h}(\theta)\le W_{N,h}\); its earlier proof did not require a fourth-moment bound uniform in width.

Set \(x=W_{N,h}d^2\). When \(x\le4\), the Fisher deficit bound gives \(\mathcal A\ge1-x/8\ge1/2\), so \(-\log\mathcal A\le x/4\). When \(x>4\), the bounded remainder obeys \(5D\le(5D/4)W_{N,h}d^2\). Both regimes therefore have the desired bound \(Cd^2[h+\log(2N)]\).

For \(d>1/3\), the previously checked linear-thickness bound has \(8\beta h\le72\beta d^2h\). For \(h>N/3\), the full-source midpoint bound gives \(C_E(2N+1)d^2/8=O(hd^2)\). These cases cover the remaining parameter range. The plane case \(h=0\) has its stronger existing direct theorem, and \(d=0\) has affinity one.

The proposed conclusion is therefore an unrestricted physical-slab affinity bound, with quadratic dependence on amplitude difference. It does not require an infinite-plane Markov assertion. This review does not infer a relative-entropy improvement from that affinity bound alone.
