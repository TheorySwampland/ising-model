# Source-skeleton localization of critical response

Research date: 2026-10-08. The full result is [critical-response-localization.md](../work/critical-response-localization.md). It gives a compact critical contact and clearing estimate for the nonzero-residue source skeleton, and an endpoint response bound whose cost is tied to deletion of that skeleton. All four original nonnegative smooth disjoint profiles and their normalization remain fixed.

## Critical contact and clearing

Let \(K_{\rm sk}\) be the actual charged residue-flow skeleton, \(W_R\) the previously proved source-excluding thermal shell, and \(V_R\) its endpoint vertices. Put
\[
T_R=\sum_{e\in W_R\cap E(K_{\rm sk})}h(r_e),
\qquad N_R^{\rm sk}=|K_{\rm sk}\cap V_R|,
\qquad
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}.
\]
Exact exterior vacuum cancellation gives
\[
\boxed{
\mathbb E_{\rm crit}e^{-\tau(s)T_R}
\le\frac{Q_R(s)}{Q_R(0)}
\le CR^8e^{-\gamma R\mathfrak m(s)},
\qquad T_R\le6N_R^{\rm sk}.
}
\]
Thus, for the already proved \(s_R\downarrow0\), with \(\tau_R=\tau(s_R)\),
\[
\mathbb E_{\rm crit}e^{-6\tau_RN_R^{\rm sk}}\le CR^{-4},
\qquad
\mathbb P_{\rm crit}
\left(N_R^{\rm sk}\le\frac{\log R}{3\tau_R}\right)\le CR^{-2}.
\]
The component in these formulas is the source skeleton itself. Zero-residue decorations in the larger filled current component do not contribute.

There is an exact deletion experiment realizing this contact transform. In a finite graph, sample one vacuum residue flow and remove every nonzero-residue component meeting a deterministic marked set \(B\), including isolated marked vertices. With original source coefficients restricted to the induced remainder \(D_B\),
\[
\boxed{\mathbb E Q_{D_B}=Q_G\,\mathbb P(K_{\rm sk}\cap B=\varnothing).}
\]
The complete marked vacuum record contributes a complement partition function which cancels the normalizer of \(Q_{D_B}\). Reversing the order of the vacuum and charged-component records proves the identity without an association assumption.

Independent site clocks on the fixed compact source-excluding window \(V_R\) therefore give a normalized remaining-deficit limit at most \(CR^{-4}\) at rate \(6\tau_R\) and time one. At the smaller rate \(6\tau_R/\log R\), the large-\(R\) upper limit is \(e^{-4t}\) for each fixed \(t>0\). Each assertion takes free-box exhaustion at fixed \(R\) first. No infinite exterior residue-flow law is assumed. This protocol differs from the previous clearing of full double-current components.

## Entropy and endpoint response

Under common tangent cooling \(t_e(u)=t_e(0)e^{-u}\) on a finite \(W\), let \(S\) be the complete internal source-skeleton record, including the original ordered source tuple. Write \(\eta_u\) for its law, \(B_p\) for the full charged-flow reverse entropy, \(B_0^H\) for the vacuum reverse entropy on a graph \(H\), and
\[
L(\tau)=\log(Q_0/Q_\tau),\qquad
\delta_0=-\partial_u\log Q_u|_{u=0}.
\]
The exterior conditional on \(S\) is an unrestricted vacuum residue flow on \(G\setminus K_{\rm sk}\). Hence
\[
\boxed{
B_p(\tau)=D(\eta_0\Vert\eta_\tau)
+\mathbb E_{\eta_0}B_0^{G\setminus K_{\rm sk}}(\tau).
}
\]
This identifies the precise cancellation in
\[
L=\tau\delta_0+B_0^G-B_p.
\]
In particular, the entropy of the endpoint tuple remains included.

Let \(M_H(u)\) denote the vacuum mean residue degree on \(W\cap E(H)\), and put
\[
\mathcal M_W(u,K)=M_G(u)-M_{G\setminus K}(u)\ge0.
\]
It is an explicit source-free two-point deletion observable: an edge of tangent \(t_e\) contributes vacuum mean \(2t_e(G_H(e)-t_e)/(1-t_e^2)\). Its entropy difference satisfies
\[
B_0^G(\tau)-B_0^{G\setminus K}(\tau)
=\tau\mathcal M_W(0,K)-\int_0^\tau\mathcal M_W(u,K)\,du.
\]
Consequently,
\[
\boxed{
\delta_0\ge
\left[
\frac{L(\tau)+D(\eta_0\Vert\eta_\tau)}{\tau}
-\mathbb E_{\eta_0}\mathcal M_W(0,K_{\rm sk})
\right]_+.
}
\]
The cost is averaged under the original source-skeleton law. The canonical note also gives a quadratic refinement through domain losses of two-point crossing products, and a spatial upper envelope for the mean deletion cost. No monotonicity of energy covariance is assumed.

The critical passage constructs the softened skeleton laws by bounded finite-window density ratios relative to the established critical internal-record law. The skeleton entropy is an actual relative entropy of those countable-record laws. Full-flow entropy symbols in the critical formulas mean scalar limits of finite-volume entropies, not entropies of an unconstructed infinite exterior law.

## Concrete gain and remaining estimate

Attach arbitrarily many source-free plaquettes to a fixed four-source tree through a chain of bridges. This is an explicit family of finite induced cubic graphs. Cool the source-carrying central bridge and the plaquettes together. The exact source ratio remains \(Q_\tau/Q_0=e^{-2\tau}\), while the previous global vacuum entropy grows linearly with the number of plaquettes and its endpoint certificate becomes zero.

The localized cost is exactly zero: every bridge into a source-free appendage has residue zero, the source skeleton stays in the core, and its complement retains all spectator vacuum factors. The new bound gives the exact endpoint response \(\delta_0=2\), independently of the number of spectators. The general bridge cancellation holds for four arbitrary fixed source weights inside the core; unit point weights are used only for this explicit equality calculation.

This proves a genuine finite cubic improvement and a stronger critical geometric statement, while leaving the macroscopic endpoint amplitude unresolved. A quantitative bound on the original-law skeleton deletion footprint is still needed. No superlinear occupation power, quantitative mass exponent, or positive continuum fourth amplitude is claimed.

The root and coordinating agent independently reconstructed the finite factorization, entropy signs, critical limits, residue-clearing identity, and spectator example. The separate [actual-manuscript review](critical-response-localization-review.md) records the non-author audit. No numerical scan, source-profile change, navigation edit, or commit was used.
