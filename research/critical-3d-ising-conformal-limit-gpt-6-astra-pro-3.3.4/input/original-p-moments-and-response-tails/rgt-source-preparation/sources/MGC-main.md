# Uniform mass truncation and density cost for the actual terminal-pool response

Ising 3.3.3; MGC-v1 author candidate, 2026-10-12 UTC. Current new-proof author: /root. This manuscript follows the original [derivation record](derivation-notes.md), begun after the actual clock reading 02:25:20 UTC. It supplies an explicit uniform response-tail estimate and a conditional-product refinement of the already established unscaled pool estimate. It is not an independent review of its sources, and has no complete nonauthor review yet.

At this manuscript's formation, MCE has a complete nonauthor review and actual author acceptance. PPD-v1 has been read in full by root and is undergoing its own complete nonauthor review; its source status remains explicit. The Ising applications below use precisely stated PPD inputs, whose separate disposition must be retained when this candidate is adopted. No PPD or MCE frozen source is changed. Selected-spin's separate actual fixed-mass response research is not an input to this proof.

The main conclusion is limited but concrete. For the unchanged original bounded completion density, the response lost by discarding records with \(W_E>L\lambda_R\) is at most \(C B\log(eL)/L\), uniformly in the real source scale and original Gaussian intensity. Consequently an actually proved positive lower bound for the ungated response suffices for a fixed finite mass gate. This does **not** prove that positive lower bound. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Original objects and exact source inputs

Use the prescribed critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\). At every fixed real \(R\ge1\) retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 \lambda_R=\sum_xw_R(x)G(0,x),\quad
 V_R=\mu(M_{w_R}^2)>0,\quad
 p=\tanh^2\beta_c>0 .
 \tag{MGC1}
\]
The original probability \(\mathbf P_R\) samples the ordered generating pair and independent ordered target pair with the same original prior
\[
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R.
 \tag{MGC2}
\]
The currents have their original generating source \(a\triangle b\) and second vacuum source. Coincident physical marks remain marked. Run the unchanged nominal NS exploration with its stipulated proper history and its actual ordinary completion. The pool \(E\), entire integer record \(\beta\), and complete current \(N=n_1+n_2\) are the original ones. All original positive queried counts remain in \(N\). The physical kernel is \(K_{\mathbb Z^3}(N)\), with its fair component colors and original augmentation, as in [SSG](sources/SSG-main.md) and [PPD](sources/PPD-main.md); it is not the fresh residual-graph kernel.

Let \(E_N\) integrate that physical kernel given all pre-color information. Set
\[
 C_N=\sum_{\text{raw }K}W_K^2,\quad
 X=C_N/V_R,\quad d_R=E_{\mathbf P_R}X,\quad
 A_N=E_N(M_{w_R}^1)^2,\quad Y=A_N/V_R,\quad
 \mathcal T_N(w,v)=E_N[M_w^1M_w^2M_v^1M_v^2].
 \tag{MGC3}
\]
The sum includes isolated raw components. A legal source \(0\le v_\beta\le w_R1_E\) is chosen from the original observer record. It need not be determined by the coarse parity record.

All expectations below are under the original probability, unless an actual physical/channel expectation is written. A nonnegative pre-color density \(j_R\) defines the unnormalized finite measure \(d\mathfrak F_R=j_R\,d\mathbf P_R\), then extended by the same physical kernel and Gaussian channel. It may depend on the complete integer current. Write \(m_R=E j_R\). No density is divided by \(m_R\) in the estimates. The bounded branch assumes \(0\le j_R\le B\); growth and \(L^q\) variants will state their own hypotheses.

The already proved [MCE19–21](sources/MCE-main.md) give
\[
 E e^{Y/8}\le1+\sqrt3<3,\qquad E e^{X/4}\le3.
 \tag{MGC4}
\]
Their source is the true natural physical density \(h_w\) with \(\|h_w\|_{L^2(\mu\otimes\mu)}\le\sqrt3\), conditional Jensen, and nonnegative-source Ising moment ceilings. This does not assume an a.s. bound on \(h_w\), independence after selection, or a selected exponential moment under a normalized tilted law.

The precise PPD inputs needed here are
\[
 Z:=W_E/\lambda_R,\quad EZ^2\le K_p:=2/p^2,\qquad
 0\le\mathcal T_N(w,v)\le W_E^2 A_N .
 \tag{MGC5}
\]
PPD12 and PPD19 prove them on this original probability. PPD19 is obtained by original parity-conditioned genuine queried padding and the old fixed-source [GM6 identity](sources/GM-main.md), before any IIC or moving-root limit. It does not import the moments of a different root law. Its nonnegative mixed-moment statement is under the actual \(K_G\) kernel.

For the unscaled refinement, retain the **unselected** coarse field
\(\mathscr H_{\rm par}=\sigma(\bar\beta,c,d)\), without integer amplitudes, additional selection data, colors, or outputs. The pointwise conditional bound is
\[
 Z_E:=W_E^2/V_R\le p^{-2}\bar X,\qquad
 \bar X=E[X\mid\mathscr H_{\rm par}].
 \tag{MGC6}
\]
This is PPD5, not a pointwise bound by the realized \(X\). Its [SP source](sources/SP-main.md) supplies independent double-even padding only at the specified original parity conditioning. Neither \(j_R\) nor the richer observer record is added to that conditioning.

## 2. A uniform tail lemma with no independence assumption

Let \(P\) be any probability space and let \(Z,Y\ge0\) satisfy
\[
 EZ^2\le K<\infty,\qquad E e^{Y/c}\le A<\infty,
 \quad c>0,\quad A\ge1.
 \tag{MGC7}
\]
Let \(j\ge0\), and fix \(2<q\le\infty\). Write
\[
 q'=\frac q{q-1},\qquad r=\frac{2q}{q-2},\qquad
 b=1-\frac2q=\frac2r,\qquad B_q=\|j\|_{L^q(P)}<\infty.
 \tag{MGC8}
\]
At \(q=\infty\), these conventions mean \(q'=1,r=2,b=1\). For \(L\ge1\) choose \(T=2cr\log(eL)\). Then
\[
 \boxed{\quad
 E[jZY1_{\{Z>L\}}]\le
 B_q\,2cr\log(eL)
 \left(K^{1/q'}L^{-b}
       +\sqrt K\,A^{1/r}(eL)^{-2}\right).
 \quad}
 \tag{MGC9}
\]

**Proof.** Split according to \(Y\le T\) and \(Y>T\). On the first part Hölder with \(q,q'\) gives
\[
 E[jZY1_{\{Z>L,Y\le T\}}]
 \le T B_q\,\|Z1_{\{Z>L\}}\|_{q'}
 \le T B_q K^{1/q'}L^{\,1-2/q'}
 =T B_qK^{1/q'}L^{-b}.
 \tag{MGC10}
\]
Indeed \(q'<2\) and \(Z^{q'}1_{\{Z>L\}}\le L^{q'-2}Z^2\). On the second part drop \(1_{\{Z>L\}}\), and use Hölder with \(q,2,r\), whose reciprocal exponents sum to one. For \(y\ge T\ge2cr\), \(y^r e^{-y/c}\) is nonincreasing. Thus
\[
 E[Y^r1_{\{Y>T\}}]\le A T^re^{-T/c},\qquad
 E[jZY1_{\{Y>T\}}]
 \le B_q\sqrt K\,A^{1/r}T e^{-T/(cr)}
 =B_q\sqrt K\,A^{1/r}T(eL)^{-2}.
 \tag{MGC11}
\]
Adding proves MGC9. The same Hölder inequality and the exponential moment ensure \(E jZY<\infty\). At \(K=0\), \(Z=0\) a.s. and every asserted term is zero. At \(B_q=0\), the finite measure is zero. No independence of \(j,Z,Y\), no conditioning of \(j\), and no normalization is used. \(\square\)

For a uniformly bounded family of \(B_q,K,A,c\) with fixed \(q>2\), the right side tends to zero uniformly as \(L\to\infty\), at rate \(O(\log(eL)L^{-1+2/q})\). This is an analytic uniform-integrability statement for the weighted response majorant, not merely for the probability of a large-pool event.

## 3. The actual response and a single fixed mass gate

For \(W_E>0\), put
\[
 D_N=\frac{\mathcal T_N(w,w1_E)}{\lambda_R V_R W_E},
 \quad
 \mathcal J_R=E[j_R D_N],\quad
 \mathcal J_{R,L}=E[j_R D_N1_{\{W_E\le L\lambda_R\}}].
 \tag{MGC12}
\]
On a zero-weight pool define these ratios to be zero. In the original nonzero-prior experiment the pool contains a positive-weight generating mark, so \(W_E>0\) a.s. This convention also covers degenerate masks without forming an invalid quotient.

MGC5 gives \(0\le D_N\le ZY\). Applying MGC9 with \(c=8,A=3,K=2/p^2\) proves, for every real \(R\ge1\), every \(L\ge1\), and every original density \(j_R\le B\),
\[
 \boxed{\quad
 0\le\mathcal J_R-\mathcal J_{R,L}
 \le \varepsilon_{B,p}(L):=
 32B\log(eL)\left(\frac{2}{p^2 L}
       +\frac{\sqrt6}{p e^2L^2}\right)
 \xrightarrow[L\to\infty]{}0.
 \quad}
 \tag{MGC13}
\]
The bound is independent of \(R\), of the particular completion rule within this density class, and of the original channel intensity. The actual \(j_R\) and the actual experiment remain unchanged; the gate is part of the statistic. This also gives the analogous \(L^q\), \(q>2\), response-tail estimate by substituting \(K=2/p^2,c=8,A=3\) in MGC9. That latter assertion concerns response tails only.

Let \(\mathcal R\) be any specified family of real scales, with the same fixed \(p>0,B<\infty\). If a separate proof gives \(\mathcal J_R\ge j_0>0\) on \(\mathcal R\), choose **one** finite \(L\ge1\) so that \(\varepsilon_{B,p}(L)\le j_0/2\). Then
\[
 \mathcal J_{R,L}\ge j_0/2\quad(R\in\mathcal R).
 \tag{MGC14}
\]
Conversely \(\mathcal J_R\ge\mathcal J_{R,L}\) by nonnegativity. In particular,
\[
 \liminf_{\substack{R\to\infty\\R\in\mathcal R}}\mathcal J_R>0
 \quad\Longleftrightarrow\quad
 \text{there is a fixed finite }L\ge1
 \text{ with }
 \liminf_{\substack{R\to\infty\\R\in\mathcal R}}\mathcal J_{R,L}>0.
 \tag{MGC15}
\]
For the forward implication choose a strictly smaller positive \(j_0\) than the liminf and use MGC14 on a tail. A statement on a subsequence remains on that subsequence; a statement on all real scales retains that full quantifier. This proof creates no new positive-response family.

## 4. Consequence for the original bounded positive observable

Keep the same two original Gaussian outputs on \(E\),
\[
 Y_z^i=\sqrt{\alpha_Rw_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i,
 \quad
 \widetilde S_i=\sum_{z\in E}\sqrt{w_R(z)/W_E}\,Y_z^i,
 \quad
 F_{t,L}=\frac12\left(1+1_{\{W_E\le L\lambda_R\}}
             \sin(t\widetilde S_1)\sin(t\widetilde S_2)\right).
 \tag{MGC16}
\]
The channel noises \(Z_z^i\) in this display are distinct from the pool mass \(Z\) in MGC5. On a zero-weight pool put \(\widetilde S_i=0\), so \(F_{t,L}=1/2\) and its centered product is zero. On a nonempty pool the coefficient vector has norm one. The observer uses only \((\beta,Y_E^1,Y_E^2)\); latent currents, component signs, augmentation and outside outputs are not added. The statistic changes no observation intensity.

[PPD26–27](sources/PPD-main.md) establish \(F_{t,L}\in[0,1]\), its fixed-record Gaussian Lipschitz bound \(t/\sqrt2\), and
\[
 \mathfrak r_{t,L}:=2\int U F_{t,L}\,d\mathfrak F_R
 \ge e^{-t^2}t^2\alpha_R\mathcal J_{R,L}
          -B L^2\alpha_R^2t^4,\qquad
 U=M_w^1M_w^2/V_R.
 \tag{MGC17}
\]
These are older trial estimates; the new contribution here is the paid uniform response loss MGC13.

Suppose a separate theorem supplies \(\mathcal J_R\ge j_0>0\) on the same family, and \(0<\alpha_R\le\alpha_0<\infty\). Necessarily \(B>0\). Choose \(L\) as in MGC14, then one fixed \(t>0\) with
\[
 t^2\le\min\left\{1,\frac{e^{-1}j_0}{4 B L^2\alpha_0}\right\}.
 \tag{MGC18}
\]
Combining MGC14 and MGC17 gives
\[
 \mathfrak r_{t,L}\ge\frac{e^{-1}}4\,t^2\alpha_Rj_0.
 \tag{MGC19}
\]
To check the constants, the positive term is at least \(e^{-1}t^2\alpha_Rj_0/2\), while MGC18 bounds the error by \(e^{-1}t^2\alpha_Rj_0/4\).

For \(m_R>0\), put \(\mathscr E_{\rm nat,pool}=\int(E_{\mathfrak F_R/m_R}[U\mid\beta,Y_E^1,Y_E^2])^2d\mathfrak F_R\): the conditional expectation uses the normalized law, while its square is integrated against the original finite measure. PPD's global color reversal gives \(\int U\,d\mathfrak F_R=0\). The legal centered product \(T_{t,L}=2F_{t,L}-1\) satisfies \(|T_{t,L}|\le1\), so its response is exactly \(\mathfrak r_{t,L}\). Cauchy for this measurable trial yields
\[
 \mathscr E_{\rm nat,pool}
 \ge\frac{\mathfrak r_{t,L}^2}{m_R}
 \ge\frac{e^{-2}t^4j_0^2}{16B}\,\alpha_R^2 .
 \tag{MGC20}
\]
Here \(m_R\le B\). Positive \(\mathcal J_R\) already excludes \(m_R=0\); otherwise all unnormalized quantities are zero and no normalized conditional expectation is formed. This is a conditional lower bound on the scale \(\alpha_R^2\), not an unscaled positive limit as \(\alpha_R\to0\). It does not pay a native information comparison or Binder floor. PPD's denominator and sine error require a bounded density; MGC9 alone does not extend MGC17–20 to arbitrary \(L^q\) selections.

## 5. The density threshold in the abstract tail lemma

The condition \(q>2\) cannot be relaxed to a mere bounded \(L^2\) norm using only MGC7. This is an **abstract probability example**, not an Ising completion or an actual-model counterexample. For \(n\ge2\), let \(P_n(A_n)=n^{-2}\), and set
\[
 Z_n=n1_{A_n},\quad Y_n=1,\quad
 j_n=n1_{A_n}+1_{A_n^c}.
 \tag{MGC21}
\]
Then \(E Z_n^2=1\), \(E e^{Y_n/8}=e^{1/8}<3\),
\(\|j_n\|_2^2=2-n^{-2}\), and \(E j_n=1+n^{-1}-n^{-2}\ge1\).
For every fixed \(L<n\),
\[
 E[j_nZ_nY_n1_{\{Z_n>L\}}]=1.
 \tag{MGC22}
\]
All \(L^q\) norms of \(j_n\), \(1\le q\le2\), are also bounded by \(\sqrt2\). Thus even positive total mass and bounded second moments in MGC7 do not pay uniform response-tail decay at the \(L^2\) density endpoint. No claim is made that native Ising restrictions realize these variables or that stronger actual-model information could not handle that endpoint.

## 6. Refined cost for the unscaled mixed pool moment

This section concerns a different normalization. For any legal \(0\le v_\beta\le w_R1_E\), retain
\[
 \kappa_R(v)=E[j_R\mathcal T_N(w,v)]/V_R^2,\qquad
 0\le r_R^{(4)}(v)\le\kappa_R(v).
 \tag{MGC23}
\]
The second quantity is precisely PPD13's nonnegative FCC four-component part. The upper direction follows from PPD14's actual physical-sign expansion. No replacement of its source or latent information is made.

Assume \(0<d_R\le1\), and put \(\ell_R=\log(e/d_R)\). For real \(s\ge1\) define the MCE constant
\[
 D_s=(32s)^{2s-1}+3\,4^{-s}(32s)^{2s}e^{-2s}.
 \tag{MGC24}
\]
MCE25–27, with first field \(\mathscr H_{\rm par}\) and second field the full original pre-color sigma-field, gives
\(E(\bar X Y)^s\le D_s d_R\ell_R^{\,2s-1}\).
Those fields need not coincide or be nested. MGC5–6 first imply
\(\mathcal T_N(w,v)/V_R^2\le Z_EY\le p^{-2}\bar X Y\).
Consequently
\[
 \begin{aligned}
 0\le r_R^{(4)}(v)\le\kappa_R(v)
 &\le p^{-2}D_1 B_R d_R\ell_R
 &&(0\le j_R\le B_R),\\
 \kappa_R(v)
 &\le p^{-2}D_{q'}^{1/q'}B_q(R)
       d_R^{1/q'}\ell_R^{\,2-1/q'}
 &&(1<q<\infty,\ q'=q/(q-1)),
 \end{aligned}
 \qquad D_1=32+768e^{-2}.
 \tag{MGC25}
\]
Here \(B_R<\infty\) in the first branch and \(B_q(R)=\|j_R\|_{L^q(\mathbf P_R)}<\infty\) in the second. The last step is ordinary Hölder on \(\mathbf P_R\), **after** the pointwise conditional bound. No \(j_R\) is moved through a conditional expectation, and it need not be parity measurable. The \(q>1\) condition in MGC25 is different from the \(q>2\) condition for the normalized response tail.

If \(d_R=0\), \(X=0\) a.s., hence \(\bar X=0\), \(Z_E=0\), and the quantities in MGC25 are zero. If \(d_R>1\), MCE's finite exponential-moment bounds still control each fixed mixed moment, without using the logarithmic formula.

The separately proved [MPC all-real estimate](sources/MPC-main.md), \(d_R\le C R^{-1/3}\), now gives for all sufficiently large **real** \(R\),
\[
 \kappa_R(v)\le C_pB_R R^{-1/3}\log R,\qquad
 \kappa_R(v)\le C_{p,q}B_q(R)
 R^{-1/(3q')}(\log R)^{\,2-1/q'}.
 \tag{MGC26}
\]
For rigor in the substitution, \(d^a[\log(e/d)]^b\) is increasing in \(d\) on some interval \((0,d_0]\), since its derivative has the sign of \(a-b/\log(e/d)\). Apply this to the whole function with \(a=1,b=1\), or \(a=1/q',b=2-1/q'\). An upper bound on \(d_R\) alone does not upper-bound \(\log(e/d_R)\) in isolation.

Thus \(B_R=o(R^{1/3}/\log R)\) suffices for disappearance of this **unscaled** mixed moment; for fixed \(q>1\), the sufficient condition is
\(B_q(R)=o(R^{1/(3q')}/(\log R)^{2-1/q'})\).
Conversely a fixed positive floor for this same \(\kappa_R(v)\) would force \(B_R\ge c_p\kappa_0 R^{1/3}/\log R\) eventually on that family. This is a necessary cost, not a construction of an admissible density or a sufficient response mechanism. The constants keep the prescribed critical \(p>0\) fixed; no uniformity over changed couplings is claimed.

PPD already proved fixed-\(B\) disappearance at an unoptimized \(R^{-1/9}\) upper rate. MGC25–26 refine its rate and allowed density growth by using the later MCE conditional-product estimate; they do not first establish that disappearance. Dividing MGC25 by the random \(W_E\) would change the integrand and does not bound \(\mathcal J_R\). In fact the exact relation
\[
 \kappa_R(w1_E)=\frac{\lambda_R^2}{V_R}\,
                 E[j_R ZD_N]
 \tag{MGC27}
\]
retains an additional random weight \(Z\). Vanishing of \(\kappa_R\) is compatible with a positive \(\mathcal J_R=E[j_RD_N]\), and with nonvanishing optimal prediction.

## 7. Limits, provenance and remaining proof obligation

The new estimates operate directly on the already constructed original infinite-current probability at each fixed \(R\). They do not introduce a new nonlocal current convergence theorem. PPD's fixed-source full-component and integer-record passage, supplied by its SP/CFK/GM sources, precedes restoration of both full Gaussian priors. MCE's moment bounds use the same physical marginal at that fixed scale. Only after these actual laws exist are the elementary conditional expectations and Hölder estimates used here.

For the observation statements, PPD's original countable Gaussian statistics converge in their stated \(L^2\) sense. MGC13 gives a uniform response majorant for the subsequent \(L\)-truncation; it does not justify an arbitrary adaptive rule by weak convergence. The order for MGC14–20 is: establish a lower response on its stated real-scale family, choose one finite \(L\) from that uniform bound, then one \(t\), and finally vary \(R\) and the already prescribed \(\alpha_R\). No mass cutoff is tuned silently to \(R\).

MCE, MPC, SSG and FCC keep their actual author/reviewer identities. The new MGC proof and its choices of thresholds/constants are root's; PPD's geometry, fixed-source mass application and original Gaussian trials remain selected_spin_route's earlier work. The elementary gate lemma, its actual-pool application, the explicit single-gate/sine consequence, the abstract endpoint example, and the conditional-average density refinement are the current contributions. Their composed nature is explicit; this is not a claim of repository-wide novelty or an additional review vote for the sources.

The source and contact ledger binds exact copies and actual root reading scope. Neither selected-spin's subsequent IRM-\(\mathcal J\) derivations nor unread later peer manuscripts are premises here. All older frozen objects are unchanged. No mathematical program, simulation, symbolic algebra, proof checker or received helper was run.

What remains for this route is an actual fixed positive lower bound on the unchanged \(\mathcal J_R\), together with any further original information comparison needed to obtain a native surplus. The present result removes a separate response-tail payment once such positivity is proved; it supplies no positivity itself. The fixed pure power, all-positive-real-mesh unique field limit, all Schwartz mixed moments, OS/clustering, non-Gaussianity, smooth separated kernels and full Möbius covariance of the original problem remain unproved.
