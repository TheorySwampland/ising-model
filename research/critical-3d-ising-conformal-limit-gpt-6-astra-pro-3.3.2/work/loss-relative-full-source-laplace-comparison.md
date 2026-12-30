# A loss-relative Laplace comparison for a full positive source

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
Date: 2026-10-12 UTC. Status: unchanged author-v1 with completed independent review;
the [complete report and actual author acceptance](review-loss-relative-and-dyadic-full-source-laplace-comparisons.md) are preserved.
The original three-dimensional non-Gaussian conformal-limit problem remains open.

The finite theorem below applies to every ferromagnetic graph and every
nonnegative source, with no restriction on the number of source sites.
Its price is an explicit fourth-order factor. It retains the actual
zero-field-normalized Laplace transform in the denominator. After the
fixed-parameter passage, it therefore applies to the original full Gaussian
source and the original susceptibility row. The direction is a lower bound
on the full-hole ratio, and consequently an upper certificate for the
small-loss sector in terms of an actual localized-field covariance row.
The upper estimate needed on that new response row is not proved here.

The coordinating investigator supplied formation feedback on the complete
path's fourth-order budget and suggested retaining the unlinearized
difference bound. Those checks are formation contributions, not
independent review.

The raw moment-increment mechanism is credited to the complete Defect
all-even Wick theorem, already used in own HF18--20. No new higher-cumulant
monotonicity is claimed. In particular, the excluded general high-Ursell
auxiliary assertion in the earlier CJN audit is not an input.

## 1. Finite theorem and the complete loss

Let \(H\) be a finite free zero-field Ising graph, with finite
\(J_e\ge0\) on unordered edges. For \(f_i\ge0\), write
\[
 X_f=\sum_{i\in H}f_i\sigma_i,\qquad
 V_H=E_HX_f^2,\qquad K_H=3V_H^2-E_HX_f^4,\qquad
 L_H(tf)=E_H e^{tX_f}.
 \tag{LR1}
\]
The field \(tf\) is an exponent field; all graph laws in these definitions
are normalized at zero field. For any deterministic \(C\subseteq H\), let
\(D=H\setminus C\) be the genuine induced free graph and put
\[
 \Delta_C=V_H-V_D(f_D),\qquad
 a_C=\sum_{i\in C}f_i^2,\qquad
 {\cal R}_t(C)=\frac{L_D(tf_D)}{L_H(tf)}.
 \tag{LR2}
\]
The empty-graph Laplace transform is one. These definitions include all
ordered variance pairs and every physical source in \(C\).
The complete loss is not the exterior-only loss. Ordinary GKS, or the
cut graph below, gives \(0\le a_C\le\Delta_C\le V_H\).

Define the deterministic full-graph costs
\[
 B_H(t)=\frac{t^2V_H}{2}-\log L_H(tf),\qquad
 \Theta_H(t)=\frac{K_Ht^4}{24},\qquad E_H(t)=e^{\Theta_H(t)}.
 \qquad 0\le B_H(t)\le\Theta_H(t).
 \tag{LR3}
\]
The last inequality is the finite Lee--Yang estimate used in LNR2;
its exact adopted scope and elementary scalar proof are recalled below.

**Theorem 1.** For every real \(t\), every such \(H,f,C\),
\[
 \boxed{\quad
 0\le\log\frac{L_H(tf)}{L_D(tf_D)}
 \le\frac{t^2}{2}\left[a_C+
          E_H(t)(\Delta_C-a_C)\right]
 \le\frac{t^2}{2}E_H(t)\Delta_C .
 \quad}
 \tag{LR4}
\]
There is also the exact unlinearized raw increment, for every integer \(n\ge1\),
\[
 0\le E_HX_f^{2n}-E_DX_{f_D}^{2n}
 \le (2n-1)!!\left[V_H^n-V_D(f_D)^n\right],
 \tag{LR5}
\]
and its summed consequence
\[
 0\le L_H(tf)-L_D(tf_D)
 \le e^{t^2V_H/2}-e^{t^2V_D(f_D)/2}.
 \tag{LR6}
\]
Consequently, with \([z]_+=\max\{z,0\}\),
\[
 \boxed{\quad
 {\cal R}_t(C)\ge
 \max\left\{
  \exp\!\left[-\frac{t^2}{2}
       \{a_C+E_H(t)(\Delta_C-a_C)\}\right],
  \left[1-e^{B_H(t)}(1-e^{-t^2\Delta_C/2})\right]_+
       \right\}.
 \quad}
 \tag{LR7}
\]
The exact full \(B_H(t)\) in the second expression is not a hole
quantity or an unnormalized partition function.

These statements cover zero couplings, disconnected graphs, vanishing
source coefficients, \(C=\varnothing\), \(D=\varnothing\), \(f=0\), and
\(t=0\). Spin-flip symmetry reduces their proof to \(t\ge0\).
The unit-factor version of LR4, with \(E_H(t)\) removed from its
coupling cost, is not asserted.

## 2. The credited all-even increment and the genuine denominator

For a finite labeled list \(A=(x_1,\ldots,x_{2n})\), let
\(G_J(A)=E_J\prod_i\sigma_{x_i}\), and let \(W_J(A)\) be its sum over
perfect pairings, each pairing weighted by the product of its
two-point functions. Defect's finite theorem proves, for \(J^0\le J^1\),
\[
 0\le G_{J^1}(A)-G_{J^0}(A)
 \le W_{J^1}(A)-W_{J^0}(A),\qquad
 0\le G_J(A)\le W_J(A).
 \tag{LR8}
\]
The positions are labeled; physical repetitions are allowed throughout.
Its proof uses a positive recursion for the Wick deficit \(W-G\) and
the normalized clock-character comparison. It does not identify that
deficit with a higher Ursell cumulant.

Contract LR8 with the nonnegative ordered coefficients
\(f_{x_1}\cdots f_{x_{2n}}\). The contraction of each perfect pairing
is \(V_J(f)^n\), so
\[
 0\le E_{J^1}X_f^{2n}-E_{J^0}X_f^{2n}
 \le(2n-1)!!\{V_{J^1}(f)^n-V_{J^0}(f)^n\}.
 \tag{LR9}
\]
On a finite nonnegative coupling path \(J(v)\) with every
\(\dot J_e(v)\ge0\), differentiation of these actual finite laws gives
\[
 0\le \frac{d}{dv}E_vX_f^{2n}
 \le n(2n-1)!!V_v(f)^{n-1}\dot V_v(f),
 \qquad \dot V_v(f)\ge0,\qquad \dot K_v(f)\ge0.
 \tag{LR10}
\]
At a zero coupling this is a right derivative. The last assertion is
precisely the \(n=2\) instance:
\(K_v=3V_v^2-E_vX_f^4\). No all-order cumulant sign is used.

Let \(W=\sum_i f_i\). Since \(|X_f|\le W\), finite differentiation
under the exponential series is justified uniformly for \(t\) in
each compact interval. For example, a single-edge derivative of the
\(2n\)-th moment has absolute value at most \(2W^{2n}\), and there are
only finitely many edges in the path. Summing LR10 therefore yields
\[
 \begin{split}
 0\le\dot L_v(tf)
 &\le \frac{t^2}{2}\dot V_v(f)e^{t^2V_v(f)/2},\\
 0\le\frac{d}{dv}\log L_v(tf)
 &\le \frac{t^2}{2}\dot V_v(f)
          \frac{e^{t^2V_v(f)/2}}{L_v(tf)}
  =\frac{t^2}{2}\dot V_v(f)e^{B_v(t)} .
 \end{split}
 \tag{LR11}
\]
The identity on the second line is the normalization payment.
Replacing its denominator by the Gaussian exponential would remove
the very cost that must be controlled.

For completeness, the finite positive-source Lee--Yang product adopted
in LNR has \(L(tf)=\prod_j(1+\alpha_jt^2)\), with
\[
 \alpha_j\ge0,\qquad V=2\sum_j\alpha_j,\qquad
 K=12\sum_j\alpha_j^2,\qquad
 x-\frac{x^2}{2}\le\log(1+x)\le x\quad(x\ge0).
 \tag{LR12}
\]
It gives LR3. This product is for the even entire transform of a
bounded finite spin sum. The paired imaginary-axis zeros have no
quadratic Gaussian factor; LNR supplies the finite product premise.
If some \(f_i=0\), first use \(f_i+\varepsilon>0\) on that same finite
graph and pass the resulting inequality by finite moment and transform
continuity. The case \(f=0\) is direct. The infinite-volume proof below
passes the finite inequality and does not assume an infinite
Lee--Yang product.

## 3. A cut path whose variance costs add to the full loss

Keep every vertex of \(H\), keep the induced couplings in \(D\),
and set every coupling with an endpoint in \(C\) to zero.
Denote this cut graph by \(H_0\). All \(C\) spins are now isolated:
\[
 L_{H_0}(tf)=L_D(tf_D)\prod_{i\in C}\cosh(tf_i),\qquad
 V_{H_0}(f)=V_D(f_D)+a_C,\qquad
 K_{H_0}(f)=K_D(f_D)+2\sum_{i\in C}f_i^4.
 \tag{LR13}
\]
Restore precisely those cut couplings linearly from zero to their
full values, retaining the same \(f\). LR10 gives
\(K_v(f)\le K_H(f)\), while LR3 gives
\(B_v(t)\le K_v(f)t^4/24\le\Theta_H(t)\).
Integrating LR11 along this finite path proves
\[
 0\le\log L_H(tf)-\log L_{H_0}(tf)
 \le\frac{t^2}{2}E_H(t)
              [V_H(f)-V_{H_0}(f)]
 =\frac{t^2}{2}E_H(t)(\Delta_C-a_C).
 \tag{LR14}
\]
This does not assert that \(B_v(t)\) is increasing in the couplings
or that \(B_v(t)\le B_H(t)\). Both would be additional premises.

For the source part, give the isolated \(C\) vertices the source
\(vf_C\), \(0\le v\le1\), with the \(D\) graph and source fixed.
Its transform, variance and fourth deficit are explicitly
\[
 \begin{split}
 L_v&=L_D(tf_D)\prod_{i\in C}\cosh(tv f_i),&
 V_v&=V_D(f_D)+v^2a_C,\\
 K_v&=K_D(f_D)+2v^4\sum_{i\in C}f_i^4,&
 \frac{d}{dv}\log L_v
 &=t\sum_{i\in C}f_i\tanh(tv f_i)
 \le t^2v a_C=\frac{t^2}{2}\dot V_v .
 \end{split}
 \tag{LR15}
\]
Here \(K_v\le K_{H_0}\le K_H\) as well. The source cost integrates
to at most \(t^2a_C/2\); it needs no exponential fourth-order factor.
Both pieces have nonnegative increments, and their variance increments
are exactly \(a_C\) and \(\Delta_C-a_C\).
Adding LR14 and LR15 proves LR4.

This order of operations cuts all interactions involving \(C\), including
its internal edges. Retaining interactions inside \(C\) would change
LR13 and would require another source payment; no such unrecorded graph
is used.

## 4. The unlinearized difference and its remaining denominator

Put \(g=f1_D\), still viewed as a source on the full graph \(H\).
In the ordered expansion of \(X_f^{2n}-X_g^{2n}\), every coefficient
is nonnegative. Bound each actual even spin product by its ordinary
Wick polynomial from LR8. The pairing contraction gives exactly
\[
 0\le E_HX_f^{2n}-E_HX_g^{2n}
 \le (2n-1)!![V_H(f)^n-V_H(g)^n].
 \tag{LR16}
\]
This includes tuples that hit \(C\) multiple times. No cancellation of
a repeated physical spin is used to remove its positive coefficient.

Now cut all edges involving \(C\) while retaining \(g\).
The \(C\) spins have zero source, so the final moments are precisely
the \(D\)-graph moments. The ordered-coupling comparison LR9 gives
\[
 0\le E_HX_g^{2n}-E_DX_{f_D}^{2n}
 \le (2n-1)!![V_H(g)^n-V_D(f_D)^n].
 \tag{LR17}
\]
The two power differences telescope to LR5. This is the same
source-then-coupling mechanism explicitly paid in HF18; keeping
the power difference instead of its linear relaxation is an elementary
consequence of that credited argument. Sum the absolutely convergent
even series, using
\(\sum_{n\ge0}(2n-1)!!\,t^{2n}V^n/(2n)!=e^{t^2V/2}\),
to obtain LR6.

Only after obtaining that difference do we divide by the actual
\(L_H(tf)=e^{t^2V_H/2-B_H(t)}>0\). Thus
\[
 {\cal R}_t(C)
 \ge 1-e^{B_H(t)}(1-e^{-t^2\Delta_C/2}).
 \tag{LR18}
\]
Together with positivity and LR4 this proves LR7.
If \(B_H(t)\) is itself replaced in LR18 by \(\Theta_H(t)\),
that relaxed expression is bounded above by
\(e^{-E_H(t)t^2\Delta_C/2}\). Indeed, for \(E\ge1\) and
\(0\le y\le1\), convexity gives \(y^E\ge1+E(y-1)\).
Thus the useful separately retained information in LR18 is its
actual full transform \(B_H(t)\), not a second improvement obtained
by inserting the same fourth-order upper bound twice.

## 5. Fixed summable sources and arbitrary fixed holes

Theorem 1 passes directly to any countable locally finite graph with
finite nonnegative edge couplings, its zero-field free state,
a fixed \(f\in\ell^1\), \(f\ge0\), and any fixed set \(C\), finite
or infinite. Both the original and the induced hole graph use their
actual free exhaustions.

Here are the details. In finite induced exhaustions, every fixed even
spin correlation increases under graph enlargement and is at most one
by GKS; odd correlations vanish. The finite-dimensional joint
probabilities are finite Walsh sums of those moments and therefore
converge consistently. This defines the free limiting law, independently
of the chosen cofinal exhaustion. Apply the same construction on
the induced graph \(D=H\setminus C\).

If \(W=\sum_i f_i\) and \(q_N=\sum_{i\notin H_N}f_i\), bounded spins give,
for every fixed positive integer \(k\),
\[
 |X_f-X_{f1_{H_N}}|\le q_N,\quad
 |X_f^k-X_{f1_{H_N}}^k|\le kW^{k-1}q_N,\quad
 |e^{tX_f}-e^{tX_{f1_{H_N}}}|
       \le |t|e^{|t|W}q_N .
 \tag{LR19}
\]
First pass a fixed finite source support using the just established
joint laws, and then let its deterministic tail decrease to zero.
This proves convergence of all fixed moments, and of \(L\) uniformly
on compact real \(t\)-intervals. The fourth deficit follows from the
second and fourth moments. The same bounds apply to the hole source.

For \(C_N=C\cap H_N\), the finite quantities consequently converge to
\[
 \Delta_C=V_H(f)-V_D(f_D),\quad
 a_C=\sum_{i\in C}f_i^2,\quad
 {\cal R}_t(C)=L_D(tf_D)/L_H(tf),\quad
 B_H(t)=t^2V_H(f)/2-\log L_H(tf).
 \tag{LR20}
\]
All transforms are at least one by zero-field spin flip, so denominators
and logarithms pass continuously. Taking limits in LR3--7 proves the
claimed infinite-graph assertions. In particular, no interpolation over
infinitely many edges and no infinite partition function is needed.

This is a fixed-parameter theorem: it applies at any fixed finite
\(\beta\) for the prescribed free state, including at criticality,
without a susceptibility assumption. Current averaging is a separate
step below and is performed only at strictly subcritical \(\beta\).

## 6. The original full Gaussian source and original row

Return to the nearest-neighbor model on \(\mathbb Z^3\). For every real
\(R\ge1\), \(s>0\), with the displayed \(\beta>0\), retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}.
 \tag{LR21}
\]
Every source, hole, current and field below is evaluated at that same
actual \(\beta<\beta_c\); \(C_R\) remains the original critical variance.

For each endpoint \(y\), use exactly the independent zero-field currents
with sources \(\varnothing,\{0\}\triangle\{y\}\), their original factorial
weights and individual source partition functions. Let \(\mathcal C\)
be the complete positive-support union component rooted at zero.
Every positive even count remains present. If \(y=0\), the physical
root and its component remain although the source set is empty. Put
\[
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
             E_\beta^{\varnothing,\{0\}\triangle\{y\}}
                         F(\mathcal C),\qquad
 D_\chi=\nu(1)=\frac{\chi_\beta}{\lambda_R}.
 \tag{LR22}
\]
There is no change to the endpoint prior; \(\nu\) is a finite measure,
and \(P_\chi=\nu/D_\chi\) is its explicitly normalized probability.

Use the full infinite induced complement of each realized component and
write
\[
 \rho=\frac{V_\beta(w_R)}{C_R}\le1,\quad
 \epsilon=\frac{K_\beta(w_R)}{2C_R^2}\le
 \delta_R:=\frac{K_{\beta_c}(w_R)}{2C_R^2},\quad
 r=\frac{\Delta_{\beta,\mathcal C}(w_R)}{C_R},\quad
 \alpha=\frac{\sum_{x\in\mathcal C}w_R(x)^2}{C_R}.
 \qquad C_R^{-1}\le\alpha\le r\le\rho\le1 .
 \tag{LR23}
\]
The fourth comparison is the \(n=2\) ordered-coupling theorem, passed
at fixed summable source. The lower bound retains the root
\(w_R(0)=1\). The source is the entire Gaussian, with no support or
box-radius cutoff in any final definition.

At \(t=u/\sqrt{C_R}\), define
\(\Theta_R(u)=\epsilon u^4/12\),
\(E_R(u)=e^{\Theta_R(u)}\), and
\(B_R(u)=u^2\rho/2-\log L_\beta(uw_R/\sqrt{C_R})\).
Theorem 1 gives the pointwise actual-component bound
\[
 \boxed{\quad
 {\cal R}_{uw_R/\sqrt{C_R}}(\mathcal C)^2
 \ge e^{-u^2[\alpha+E_R(u)(r-\alpha)]}
 \ge e^{-u^2E_R(u)r}.
 \quad}
 \tag{LR24}
\]
The separately retained full-transform bound is
\[
 {\cal R}_{uw_R/\sqrt{C_R}}(\mathcal C)^2
 \ge\left[1-e^{B_R(u)}(1-e^{-u^2r/2})\right]_+^2,
 \qquad 0\le B_R(u)\le\epsilon u^4/12 .
 \tag{LR25}
\]
These are lower bounds on the ratio square. No extension from
the Gaussian field to a larger homogeneous field is made in this
direction.

At the same localized Gaussian field, define the actual covariance row
\[
 S_{\rm loc}(u)
 =\frac1{\lambda_R}\sum_y
     \operatorname{Cov}_{\beta,\,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)
 =\nu\!\left({\cal R}_{uw_R/\sqrt{C_R}}^2\right),
 \qquad 0<S_{\rm loc}(u)\le D_\chi .
 \tag{LR26}
\]
Here the nonnegative summable field gives the genuine finite-volume
limit, equivalently the bounded tilt of the zero-field free law.
The equality is EFNR14 with its complete-component normalization,
followed by EFNR18--20 at this fixed strictly subcritical \(\beta\).

More explicitly, for each fixed \(y\), EFNR20 gives total variation
convergence of the whole finite component on finite vertex sets.
For every fixed such set, Section 5 passes the actual full and hole
transforms, and the ratio lies in \([0,1]\).
Restrict to finitely many component sets, pass there, and pay the
complement by that bound. The endpoint sum is dominated by the
summable \(G_\beta(0,y)\). This proves LR26 and legitimizes averaging
LR24--25. It is not total variation convergence of all infinite
current counts, or a passage uniform in \(\beta,y,R\).

## 7. Paid response and small-loss comparisons, and the remaining premise

Averaging LR24, using Jensen in the explicitly normalized
\(P_\chi\), or using \(1-e^{-z}\le z\), gives
\[
 S_{\rm loc}(u)
 \ge D_\chi\exp\!\left[-u^2E_R(u)\frac{\nu(r)}{D_\chi}\right],
 \qquad
 0\le D_\chi-S_{\rm loc}(u)\le u^2E_R(u)\nu(r).
 \tag{LR27}
\]
These are actual localized-field statements. They are lower response
bounds and do not furnish an upper bound on the inverse-loss row.

For any \(\eta>0\), LR24 restricted to \(r\le\eta\) gives
\[
 \boxed{\quad
 F_R(\eta):=\nu(r\le\eta)
 \le e^{u^2\eta\exp(\epsilon u^4/12)}\,S_{\rm loc}(u)
 \qquad(u>0).
 \quad}
 \tag{LR28}
\]
In probability notation the same assertion is
\[
 P_\chi(r\le\eta)
 \le e^{u^2\eta\exp(\epsilon u^4/12)}
                  \frac{S_{\rm loc}(u)}{D_\chi}.
 \tag{LR29}
\]
The factor \(D_\chi=\chi_\beta/\lambda_R\) has not been discarded.

The fourth-order range can be made explicit. For a fixed \(T>0\), put
\[
 \eta_T=e^{-T}\sqrt{\frac{\epsilon}{12T}},\qquad
 u_\eta=e^{-T/2}\eta^{-1/2}.
 \quad
 \eta\ge\eta_T\ \Longrightarrow\
 \frac{\epsilon u_\eta^4}{12}\le T,\quad
 u_\eta^2\eta\,e^{\epsilon u_\eta^4/12}\le1,\quad
 F_R(\eta)\le e\,S_{\rm loc}(u_\eta).
 \tag{LR30}
\]
This pays a constant-factor comparison at loss resolution at least
of order \(\sqrt\epsilon\). The unrestricted formulas LR24 and LR28
remain true outside this range, but their exponential cost can be
large. In particular, one cannot use a bounded fourth-order factor
at \(u=\delta_R^{-1/2}\) without an additional bound on
\(\epsilon\delta_R^{-2}\).

There is a precise upper certificate for the original inverse-loss row
\({\cal J}_R(s)=\nu(r^{-1/2})\) if the actual localized response can be
controlled. Since \(C_R^{-1}\le r\le1\), layer cake gives
\[
 \begin{split}
 {\cal J}_R(s)
 &=D_\chi+\frac12\int_{C_R^{-1}}^1
                          \eta^{-3/2}F_R(\eta)\,d\eta\\
 &\le D_\chi+\frac12\int_{C_R^{-1}}^1\eta^{-3/2}
       \min\!\left\{D_\chi,\,
       e^{u(\eta)^2\eta\exp(\epsilon u(\eta)^4/12)}
                          S_{\rm loc}(u(\eta))\right\}\,d\eta .
 \end{split}
 \tag{LR31}
\]
Here \(u(\eta)>0\) can be any finite measurable choice for which the
integrand is measurable; the explicit continuous choice LR30 suffices
on its stated interval. No law is changed in this layer-cake identity.

For example, let
\(\eta_0=\max\{C_R^{-1},\eta_T\}\le1\).
Using monotonicity of \(F_R\) only for the remaining lower interval,
and LR30 at \(\eta_0\) and above, gives the entirely explicit
\[
 \boxed{\quad
 {\cal J}_R(s)\le D_\chi+
    (\sqrt{C_R}-\eta_0^{-1/2})
           \min\{D_\chi,e\,S_{\rm loc}(u_{\eta_0})\}
 +\frac12\int_{\eta_0}^1\eta^{-3/2}
           \min\{D_\chi,e\,S_{\rm loc}(u_\eta)\}\,d\eta .
 \quad}
 \tag{LR32}
\]
The coefficient of the unresolved lower interval is nonnegative.
It vanishes if \(\eta_0=C_R^{-1}\).
If the condition \(\eta_0\le1\) is not met, LR31 still applies but
LR32 is not used.

No upper estimate on \(S_{\rm loc}(u)\) strong enough to make LR31
or LR32 uniformly bounded is supplied. In particular,
\(S_{\rm loc}(u)\le D_\chi\) merely returns the elementary
\({\cal J}\le\sqrt{C_R}D_\chi\). The response in LR26 is a covariance
row at the localized Gaussian field. It is not
\(m_\beta(h)/(h\lambda_R)\), the integrated homogeneous-field response
in M and LNR. Field ordering does not supply the upper comparison needed
to replace \(S_{\rm loc}\) by that integrated homogeneous-field quantity
in LR28.
The original inverse moment and D's joint cardinality/loss remainder
therefore still lack a proved upper bound at the required scaling level.

## 8. Direct source audit and exact scope

The following raw sources were completely read for this derivation.
The four current own objects M, D, EFNR and HF were freshly retrieved
at immutable main \(388e0d5856a451fe6857237ffcade012a7a1a895\), saved
without mathematical changes, and read through their full stated LF
counts. Their header history is left intact in the raw snapshots.

| Source | Git blob | Exact bytes / LF | Use and bounded deduplication |
|---|---|---:|---|
| Defect, signed-energy-product.md | 4b31d0e121b4678328a042b8ca4518afc62bb4b0 | 11241 / 303 | Full normalized clock-character premise for the all-even recursion; its literal original CR is preserved. |
| Defect, wick-increment-comparison.md | 8adf595f9eb316e9908855e0260afdfddfed08c1 | 17165 / 305 | Full finite all-even theorem, repeated labels, and positive Wick-deficit recursion. |
| LNR, log-normalizer-inverse-deletion-loss.md | cb700ef91476b08e23c8a2c00dae50aa509c39f6 | 12659 / 197 | Finite Lee--Yang bound, actual full loss and original normalization. |
| M, monotone-magnetic-loss-envelope.md | 5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df | 14534 / 396 | Ratio upper envelopes and the explicit unproved unit-factor scalar inequality in its Section 7. |
| D, magnetic-small-loss-and-vertex-envelope.md | a7ce6bd19d29859b790f7ce2e1350d34bf918acb | 7459 / 123 | Its actual small-loss alternative and unpaid joint cardinality/loss remainder; neither is replaced. |
| EFNR, exterior-field-normalizer-loss-and-subcritical-response.md | 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 | 25009 / 333 | Complete current identity, actual source normalizers, full-hole definitions and fixed-subcritical component/row passage. |
| HF, growing-upper-coupling-free-box-window.md | 4b5d8b43f4bfac1e6010df8b04f6fe68e7f70ddf | 26741 / 682 | HF18--20 already sum all-even source/coupling increments for raw moments and entire transforms. That mechanism is credited, not claimed anew. |

The Defect sources were directly retrieved at
\(070dcdf05c3784093e896738009e50a0c6670f56\):
[signed energy product](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)
and [all-even Wick increments](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md).
The fully read earlier local all-even snapshot differs from the fresh
raw object only by one terminal LF; the raw object, its coefficients
and mathematical body are the ones adopted here.
The directly read
[LNR source](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md)
has the identity recorded above.

The own current source bodies are
[M](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md),
[D](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/magnetic-small-loss-and-vertex-envelope.md),
[EFNR](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md),
and [HF](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-upper-coupling-free-box-window.md).
EFNR11/13 bound the raw difference from below and hence the ratio from
above. HF18--20 control raw transform differences but do not supply
the normalized coupling-path payment LR11--15.
M expressly leaves the unit-factor inequality unpaid. Those distinctions
are the bounded basis for separating the present result from the
directly read precedents; no exhaustive repository-wide priority claim
is made.

The finite Lee--Yang and complete-current ancestry is adopted at those
fully read sources' stated scope. This is not a new whole review of
every primary ancestor. The literal full component, its positive even
counts, the same \(\beta_R(s)\), the critical \(C_R\), all real Gaussian
radii, and the true row mass survive every displayed estimate.
No positivity of an event-filtered kernel, arbitrary signed-field
monotonicity, high-order Ursell coupling sign, or sixth-order matrix
positivity is used.

No mathematical program, simulation, symbolic computation, or numerical
scan was executed for this derivation. The earlier finite six-source
exploration belongs to its separate unchanged record and is not an
input here. The deductions above are analytic; scripts were used only
to retrieve, preserve and identify source and manuscript bytes.
There is no claimed Binder floor, non-Gaussian limit, full-mesh
uniqueness, fixed anomalous power, or conformal covariance.
