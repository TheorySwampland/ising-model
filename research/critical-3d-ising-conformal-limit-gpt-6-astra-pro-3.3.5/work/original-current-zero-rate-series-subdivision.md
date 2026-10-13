# Zero-rate series subdivision preserves the original fixed-mark current law

**Ising 3.3.5. Natural batch candidate 79, 2026-10-13 UTC.**
Mathematical authors: `/root/batch59_adoption_resume` and `/root`.
This finite author candidate is prepared for a new complete nonauthor review; no review verdict or author acceptance is pre-signed.
Author independent votes: **0**. The original three-dimensional target remains **OPEN**.

## 1. Precise scope and authorship

Let a finite simple ferromagnetic core graph have vertex set \(V_0\).
Replace its edges by finite paths with disjoint internal vertex sets, producing \(V\).
All original couplings are finite and nonnegative. The original full source is
\(X=\sum_{x\in V}w_x\sigma_x\), with every \(w_x\ge0\); internal source weights may all be strictly positive.
The observation rates satisfy \(q_x=0\) for every inserted internal vertex, and \(q_v\ge0\) on \(V_0\).
Only the inserted rates, not their sources, are set to zero.

The result below identifies the pushforward of the **original source-plus-vacuum current component law**, its likelihood ratio and every actual fixed deletion-matrix entry.
It is stronger than equality of an observed spin marginal, and its proof does not assume that marginal equality alone identifies current components.

The writing author found the series-reduction route, the nonnegative source transfer and the Laurent-polynomial identification of the projected current law.
Root proposed the cycle direction, checked the complete-component complement argument, source coefficients and Laurent recovery, and required the exact zero-rate and priority boundaries.
Root also proposed explicitly recording the same-process and moving-HS identities following from this exact projection; the writing author checked and added them below.
Those are mathematical author contributions, not an independent review.

The old premises are the original RP finite covariance identity as retained in accepted BSR76 and, for the final special graph classes, the accepted FC theorem including its adopted TG one-vertex closure.
No new external correlation theorem or mathematical program is used.

## 2. Exact spin reduction and preservation of the full source

For a replaced edge \(uv\), let \(p_e=\tanh J_e\) along its path and set
\(\tanh J'_{uv}=\prod_{e:u\leadsto v}p_e\).
Thus \(J'_{uv}\) is again finite and nonnegative, including zero-edge cases.
At fields supported on \(V_0\), summing the zero-field internal spins gives exactly the core Ising marginal with couplings \(J'\).
The multiplicative zero-field factors cancel in normalized partition functions:
\(\zeta_V(h)=\zeta'_{V_0}(h)\).

For an internal point \(x\) of this path, write
\(A_x=\prod_{u\leadsto x}p_e\) and \(B_x=\prod_{x\leadsto v}p_e\).
Conditionally on the two endpoint spins, and hence conditionally on all core spins,

\[
E[\sigma_x\mid\sigma_{V_0}]
=\frac{A_x\sigma_u+B_x\sigma_v}{1+A_xB_x\sigma_u\sigma_v}
=\alpha_x\sigma_u+\beta_x\sigma_v,
\quad
\alpha_x=\frac{A_x(1-B_x^2)}{1-A_x^2B_x^2},\qquad
\beta_x=\frac{B_x(1-A_x^2)}{1-A_x^2B_x^2}.
\]

The denominator is positive and both coefficients are nonnegative.
Summing all original internal source contributions defines core weights \(w'_v\ge w_v\) such that
\(E[X\mid\sigma_{V_0}]=X'=\sum_{v\in V_0}w'_v\sigma_v\).
This equality holds at every real field on the core; the coefficients are independent of that field.
Consequently \(F'_k=\operatorname{Cov}_0(X',\sigma_k)=F_k\) for every core root.
Keeping \(q'_v=q_v\), the original adaptation \(q_vF_v\le w_v\) implies \(q'_vF'_v\le w'_v\).
No source endpoint or source weight was discarded.

## 3. A connected original component gives the correct deleted core

Fix an original current component \(C\) containing a core root \(k\), and put \(D=C\cap V_0\).
The component is connected as a vertex set through its occupied original edges.
For any replaced path, if neither core endpoint belongs to \(D\), no internal point of the path can belong to \(C\): access from the core would pass through an endpoint.
If one or both core endpoints belong to \(D\), every remaining piece of the path in \(V\setminus C\) is a zero-field segment attached to at most one surviving core endpoint, or a zero-field isolated segment.
After summation, such a segment contributes a constant independent of its surviving endpoint spin.
The only effective edges between surviving core vertices are therefore exactly the edges of the induced reduced graph \(V_0\setminus D\).

All these constants cancel between the field and zero-field partition functions. Hence, for every real core field,

\[
\zeta_{V\setminus C}(h)=\zeta'_{V_0\setminus D}(h),\qquad
R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}=R'_D(h).
\]

The projection \(D\) is itself connected in the reduced graph and contains \(k\).
On the observed coordinates, with deleted covariances extended by zero,

\[
B_C^0(i,j)=\sqrt{q_iq_j}\,[G_{ij}-G^{V\setminus C}_{ij}]
=\sqrt{q'_iq'_j}\,[G'_{ij}-G'^{V_0\setminus D}_{ij}]
=B_D^{\prime0}(i,j).
\]

All rows involving inserted vertices are zero because their rates are zero. Static fields h in this section are spin fields. When differentiating in observed coordinates or evaluating along the actual output, use h_i=√q_i z_i; thus R_C(z) below abbreviates R_C(h=√q z).
This argument includes positive even current occupancies and repeated physical source endpoints; it has used connectedness, not a parity-only replacement of the component.

## 4. Recovering the original current pushforward from the covariance identity

Take \(F_k>0\), and let \(\nu_k(D)\) be the pushforward of the original \(Q_k(C)\) under \(C\mapsto C\cap V_0\).
Let \(Q'_k\) be the original source-plus-vacuum current law on the reduced graph with the full transferred source \(w'\).
The old RP/TG finite covariance identity, applied on each graph at every real core field, gives

\[
F_k\sum_D\nu_k(D)R'_D(h)^2
=\operatorname{Cov}_h(X,\sigma_k)
=\operatorname{Cov}'_h(X',\sigma_k)
=F_k\sum_DQ'_k(D)R'_D(h)^2.
\]

Multiplying by \(\zeta'_{V_0}(h)^2/F_k\) leaves a linear relation among the functions
\(\zeta'_S(h)^2\), where \(S=V_0\setminus D\subseteq V_0\setminus\{k\}\).
These functions are linearly independent: they are Laurent polynomials in \(x_v=e^{h_v}\).
If a nonzero relation existed, choose an inclusion-maximal \(S\) with nonzero coefficient.
The monomial \(\prod_{v\in S}x_v^2\) has positive coefficient in \(\zeta'_S(h)^2\).
It can occur in another term only when that term's index set contains \(S\); no strictly larger set has nonzero coefficient by maximality.
Its coefficient cannot cancel. Repeating this observation, or using the contradiction directly, proves independence, including \(S=\varnothing\).
Thus **\(\nu_k=Q'_k\)** exactly.

This static current-law identification itself does not depend on the observation rates.
The family of all real core fields is used to identify the finite coefficients algebraically; this use does not require changing the physical observation experiment or assigning positive rates to previously unobserved vertices.

This is an identification of the projected complete vertex-component law, not of individual edge-current configurations.
It retains the original source mixture and repeated-source channel; no single-current cluster law or new posterior was substituted.
For \(F_k=0\), use the original raw zero identity instead of a normalized channel.

## 5. Exact fixed-mark consequence and genuinely longer cycles

For every observed ordered label \(\ell=(k,i,j)\), all real core fields satisfy

\[
\Xi_\ell(h)=2f_kE_{Q_k}[B_C^0(i,j)R_C(h)^2]
=2f'_kE_{Q'_k}[B_D^{\prime0}(i,j)R'_D(h)^2]
=\Xi'_\ell(h).
\]

In particular any already proved fixed-mark comparison \(\Xi'_\ell(h)\le\Xi'_\ell(0)\) on the core transfers exactly to the subdivided original graph.
To spell out the original Gram assertion, put f_k=√q_k F_k, P_kij=2f_k E_Qk B_C^0(i,j), T0=Σ_kij P_kij² and g(C,Ĉ)=〈B_C^0,B_Ĉ^0〉HS. All ordered labels, including coincidences, remain. The proved equalities give f=f', P=P' on core labels, T0=T0', and g(C,Ĉ)=g'(D,D̂); every other label is zero. Hence the pushforward of Π0(k,C,Ĉ)=4f_k² Q_k(C)Q_k(Ĉ)g(C,Ĉ)/T0 is exactly Π0'(k,D,D̂), whenever T0>0. If no active root exists, use the raw zero tensor and form no normalized Gram.
It does not assert that the zero-field matrix \(B_C^0\) of each individual component is positive semidefinite.

There is also an exact process identity under the stipulated zero internal rates.
Every internal observed spin coordinate is \(s_x=\sqrt{q_x}\sigma_x=0\); its original raw output is independent pure Brownian noise.
The core output \(O_t|_{V_0}=t\sqrt{q'}\sigma_{V_0}+B_t|_{V_0}\) has exactly the reduced model's path law, because the core spin marginal and the original independent Brownian noises agree.
Only independent pure-noise coordinates are integrated out; neither an observation-dependent source nor a replacement posterior is introduced.
For \(D=C\cap V_0\), one has \(M_C=\sum_{v\in D}q_v=M'_D\), and \(R_C,d_C,\Delta_C\) on observed coordinates are exactly \(R'_D,d'_D,\Delta'_D\) as functions of the same core output.
The score and covariance identities follow by differentiating the already proved normalized partition identities in the observed core coordinates; internal rows are zero.
Together with the exact once-Gram pushforward, this gives, for every finite \(0\le v\le t\),

\[
\overline U(t)=E_{\Pi_0}E[K_t]=E_{\Pi'_0}E[K'_t]=\overline U'(t),\qquad
\mathcal H(t,v)=E_{\Pi_0}E[K_t(\|\Delta_C(O_v)\|_{HS}^2+\|\Delta_{\widehat C}(O_v)\|_{HS}^2)]
=\mathcal H'(t,v).
\]

Here \((C,\widehat C)\) is the original component pair, \(K_t=R_C(O_t)^2R_{\widehat C}(O_t)^2\), and primes denote the reduced objects rather than time derivatives.
The case \(v=t\) is the single-time moving-HS identity; the displayed equality retains the future weight \(K_t\) for \(v<t\).
These are exact identities of the original fees, not upper bounds or a claim that either moving fee has been paid.

Applying the old TG/FC comparison to an edge/triangle/chordless-four-cycle block core gives this conclusion for all of its zero-rate edge subdivisions.
In particular, on **any simple cycle of length at least five with at most four positive observation rates**, retain three or four vertices containing every positive-rate vertex and eliminate the remaining chains.
The reduced graph is a triangle or chordless four-cycle, so every actual fixed-B label obeys its zero-field maximum under the full original nonnegative source.
Extra retained vertices may have rate zero. Empty or zero active channels are handled by their raw zero identities.
For \(f_k>0\), the corresponding necessary local matrix \(E_{Q_k}[B_C^0(i,j)B_C^0]\) is positive semidefinite on the observed coordinates, by differentiating this exact maximum after composing h=√q z: ∇²_z Xi_ell(0)=−4f_k E_Qk[B_C^0(i,j)B_C^0]. The same core comparison also transfers its pointwise original Gram bound and, on integrating the actual output, gives Ubar(t)≤1 for every finite t on this restricted class. This is fixed-mark transport and still does not bound the moving HS fee.

This is a rate-supported subdivision extension of the old core comparison, not a new proof of the old triangle/four-cycle theorem.
The source may be strictly positive at every original vertex, but the inserted observation rates are **exactly zero**.
It does not cover the strictly positive Gaussian observation rates in the original critical-lattice setup, nor a general cycle with positive rates at five or more vertices.
Finite-model continuity cannot turn this statement into a uniform positive-rate window or an all-field estimate for nearby strictly positive rates.
No new moving-tensor budget, infinite-volume passage or three-dimensional conformal limit is claimed.

## 6. Status and directly used old sources

The necessary old identities are RP's original finite covariance/current representation and TG's corresponding finite source-pair identity.
The final graph-class implication invokes FC50–52, including the full source mixture and fixed-B consequence, and TG's single-vertex gluing result.
Their old mathematical priority and review status are not renewed by this candidate.
The companion source ledger records the exact direct premises and actual author reading. All new mathematics above is hand-derived. No numerical evidence, new independent review, author acceptance or publication success is claimed before those separate events occur.
