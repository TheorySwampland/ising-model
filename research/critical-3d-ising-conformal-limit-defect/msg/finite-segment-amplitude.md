# Finite segment amplitude report

The complete proof is [work/finite-segment-amplitude.md](../work/finite-segment-amplitude.md). It obtains a controlled finite-amplitude regime for the **complete physical spin slice**, using the actual energy source and retaining orientations.

## Energy moment control

For nonnegative longitudinal weights, let \(X_q\) and \(X_p\) be the two centered allocation-row sums. Association proves convex order:

\[
X_q\le_{\rm cx}X_q+X_p=\frac2v\sum_kw_kV_y(k).
\]

Differentiate \(\mathbb E\varphi(X_q+sX_p)\) and apply FKG to \(X_p\) and the increasing function \(\varphi'(X_q+sX_p)\). This works for either sign of a Laplace parameter. The centered energy is not assumed symmetric.

The established all-order vector bound therefore controls the centered segment score

\[
B_N=2\beta_c\sum_{k=-N}^N(\alpha_q(k)-\mathbb E\alpha_q(k)),
\]

with moment scale

\[
L_N=16\beta_c K_{\rm IR}\sqrt{\pi^2/3-1}\sqrt{2N+1},
\qquad
\mathbb E B_N^{2k}\le[(2k-1)!!]^2L_N^{2k}.
\]

## Actual finite-amplitude bound

Let \(P_{\theta,N}\) be the full \(z=0\) physical-spin marginal after tilting by \(e^{\theta B_N}\), and let \(P_0\) be the original slice law. Write \(I_N\le\overline I_N=O(\log N)\) for the previously proved physical-slice Fisher coefficient. For \(a=|\theta|L_N\le1/4\),

\[
\sqrt{\chi^2(P_{\theta,N}\mid P_0)}
\le |\theta|\sqrt{I_N}+2a^2,
\]

\[
J(P_{\theta,N},P_0)
\le6\theta^2I_N+15\theta^4L_N^4,
\]

\[
\mathcal A(P_{\theta,N},P_0)
\ge\left[1+(|\theta|\sqrt{I_N}+2a^2)^2\right]^{-1/2}.
\]

The second formula bounds the sum of the two relative entropies. Reverse entropy uses conditional Jensen, not an unjustified reverse consequence of \(\chi^2\).

The explicit remainder is the key new input. Convex order applies to \((e^{\theta x}-1-\theta x)^2\), giving

\[
\|e^{\theta B_N}-1-\theta B_N\|_2\le2\theta^2L_N^2.
\]

Projecting this remainder onto the physical plane and keeping the normalizer proves the displayed bounds. The argument is directly in the physical spin law and does not use allocation affinity as a lower bound for physical affinity.

## Growing support

For \(\theta_N=t/L_N\), \(|t|\le1/4\),

\[
\limsup_N J(P_{\theta_N,N},P_0)\le15t^4,
\qquad
\liminf_N\mathcal A(P_{\theta_N,N},P_0)
\ge(1+4t^4)^{-1/2}>0.
\]

For literal softened couplings one takes \(t\ge0\). At the smaller explicit amplitude \(\theta_N=N^{-3/4}\), the same inequalities give

\[
J=O(N^{-1}),\qquad \operatorname{TV}=O(N^{-1/2}),\qquad 1-\mathcal A=O(N^{-1}).
\]

These estimates replace the previous unspecified \(O_N(\theta^3)\) remainder by uniform inequalities on a stated growing-segment regime. For fixed nonzero \(t\), convergence back to \(P_0\) is not proved. The amplitude window shrinks with \(N\), so \(\theta=1\) for a completely shifted arbitrarily long segment and the infinite-line Perron overlap remain outside the result.

## Review

An independent reviewer checked the convex-order argument, the energy scale, both remainder bounds, the reverse-entropy argument, and the affinity direction. Its final full reading approved the constants, growing-segment rates, and physical-plane scope; the zero-amplitude strict-inequality typo was corrected. No numerical experiment or new continuum assumption is used. No commits were made.
