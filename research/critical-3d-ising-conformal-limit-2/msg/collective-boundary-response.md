# Spatial block response at natural precision

Written 2026-10-06, from baseline `0176eb46c7d592a9d27a936a4b01bf8fbb864381`. The committed [local-response result](averaged-boundary-response.md) and its review were read before this extension. Old research units remain read only.

The one-site obstruction extends to blocks containing a diverging number of microscopic spins. **Every block whose physical diameter tends to zero has asymptotically unchanged annealed heat-bath energy at each fixed continuum observation strength**, assuming the bulk covariance upper envelope supplied by the target's full second-moment scaling. The relevant observation budget is a covariance operator norm, not the number of spins times their precision. Consequently, passing to arbitrary overlapping, shrinking physical blocks does not rescue the worst-output Poincaré argument.

The result leaves macroscopic blocks and the averaged gap–energy product open. No upper bound establishing saturation through either mechanism is obtained here. The proof retains the actual plane marginal, the actual conditional mean of the bulk source, and the signed fields created by fixing the other plane spins.

## Conditional slit graph

Let \(\Lambda\) be a finite symmetric free box, \(P_\Lambda\) its separating site plane, and \(B=(\sigma_i)_{i\in P_\Lambda}\). The intended source is

\[
U_a=c a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
M_a=m_a(B)=\mathbb E[U_a\mid B],
\tag{1}
\]

where the compact support of \(f\) lies a positive physical distance inside one half-box. The finite block argument below applies to every real function \(F(B)\); it will be used for this unchanged \(m_a\).

For a nonempty plane block \(Q\subset P_\Lambda\), condition on its complete complement \(B_{Q^c}=b\). The remaining Ising graph is

\[
D_Q=\Lambda\setminus(P_\Lambda\setminus Q).
\tag{2}
\]

It consists of both open half-boxes joined through the retained window \(Q\). The fixed spins create signed site fields on \(D_Q\); all its original nonnegative pair couplings remain. Write \(G^{Q}\) for the restriction to \(Q\times Q\) of the zero-field free covariance on \(D_Q\).

Observe a plane set \(I\) by \(Y_i=\sqrt{s_i}B_i+Z_i\), with independent standard Gaussian noises and \(s_i\ge0\), setting \(s_i=0\) off \(I\). Let \(S_Q=\operatorname{diag}(s_i:i\in Q)\). Define

\[
K_Q=S_Q^{1/2}G^QS_Q^{1/2},\qquad
\kappa_Q=\|K_Q\|_{\rm op}.
\tag{3}
\]

The dependence of the true conditional plane law on \(b\) is retained throughout. The free graph in (3) is only a deterministic covariance comparator.

## Exact block interpolation

Fix \(b\), and write \(F_b(B_Q)=F(B_Q,b)\). Run the conditional Brownian experiment

\[
R(t)=tS_Q^{1/2}B_Q+W(t),\qquad 0\le t\le1.
\]

Its terminal sufficient statistic is equivalent to the original channels on \(Q\). Let

\[
r_b(t)=\mathbb E\!\left[
 \operatorname{Var}(F_b(B_Q)\mid R(t),B_{Q^c}=b)
 \,\middle|\, B_{Q^c}=b\right].
\tag{4}
\]

The finite Bayesian martingale identity gives

\[
-r_b'(t)=
\mathbb E\!\left[c_t^{\mathsf T}S_Qc_t\mid B_{Q^c}=b\right],
\qquad
c_t=\operatorname{Cov}(B_Q,F_b\mid R(t),b).
\tag{5}
\]

At each output, let \(C_t=\operatorname{Cov}(B_Q\mid R(t),b)\) and \(v_t=\operatorname{Var}(F_b\mid R(t),b)\). Ordinary covariance Cauchy–Schwarz implies

\[
c_t^{\mathsf T}S_Qc_t
\le v_t\,\|S_Q^{1/2}C_tS_Q^{1/2}\|_{\rm op}.
\tag{6}
\]

For example, apply scalar Cauchy–Schwarz to \(F_b\) and \(u^{\mathsf T}S_Q^{1/2}B_Q\), choosing \(u\) in the direction of \(S_Q^{1/2}c_t\).

The posterior adds only signed site fields on \(Q\), since the observation penalty \(-t\sum_i s_iB_i^2/2\) is constant. Association and [Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/pdf/2107.09243v3) therefore give, entrywise,

\[
0\le (C_t)_{ij}\le G^Q_{ij}.
\tag{7}
\]

For a signed vector \(v\), replace \(v\) by \(|v|\) in its quadratic form and use (7). This proves

\[
\|S_Q^{1/2}C_tS_Q^{1/2}\|_{\rm op}\le\kappa_Q.
\tag{8}
\]

It does not assert the generally unsupported Loewner inequality \(C_t\preceq G^Q\). Equations (5)–(8) imply \(-\kappa_Q r_b(t)\le r_b'(t)\le0\), hence

\[
e^{-\kappa_Q}r_b(0)\le r_b(1)\le r_b(0).
\tag{9}
\]

All constants are independent of the fixed complement \(b\).

## Annealed weighted block energy

Let \(\pi_0\) and \(\pi_Y\) be the actual prior and posterior plane marginals. Define the block heat-bath energy

\[
D_Q^\pi(F)=
\mathbb E_\pi\operatorname{Var}_\pi(F\mid B_{Q^c}).
\tag{10}
\]

Once \(B_{Q^c}\) is fixed, all records outside \(Q\) are redundant for the remaining spins. Averaging (9) over the original complement distribution therefore gives the exact comparison

\[
\boxed{\quad
e^{-\kappa_Q}D_Q^{\pi_0}(F)
\le\mathbb E_Y D_Q^{\pi_Y}(F)
\le D_Q^{\pi_0}(F).
\quad}
\tag{11}
\]

This averaging uses the true joint law of \(B,Y\), rather than an independent field distribution or a substituted boundary measure.

For any finite collection \(\mathscr Q\) of possibly overlapping blocks and deterministic weights \(\lambda_Q\ge0\), with at least one positive weight, set

\[
\mathcal D_{\mathscr Q}^{\pi}(F)
=\sum_{Q\in\mathscr Q}\lambda_QD_Q^\pi(F),
\qquad
\kappa_*=\max_{\lambda_Q>0}\kappa_Q.
\]

Then

\[
\boxed{\quad
e^{-\kappa_*}\mathcal D_{\mathscr Q}^{\pi_0}(F)
\le\mathbb E_Y\mathcal D_{\mathscr Q}^{\pi_Y}(F)
\le\mathcal D_{\mathscr Q}^{\pi_0}(F).
\quad}
\tag{12}
\]

The sharper weighted sum of the separate factors \(e^{-\kappa_Q}\) also follows from (11). Neither estimate contains the number of blocks.

## Physical block scale

Assume

\[
\tau(x)\le C(1+|x|)^{-2\Delta},
\qquad \frac12<\Delta<1,
\qquad s_i\le\alpha c^2a^{2-2\Delta}.
\tag{13}
\]

As recalled in [the boundary-information note](boundary-information.md#source-and-hypothesis), the target's full pure-power second-moment convergence implies the covariance envelope in (13) by the inherited MMS argument. It remains an explicit assumption for a sparse scaling subsequence.

Free-domain monotonicity gives \(G^Q_{ij}\le\tau(i-j)\). If \(Q\) has lattice diameter at most \(L_Q\), the two-dimensional row sum satisfies

\[
\sup_{i\in Q}\sum_{j\in Q}G^Q_{ij}
\le C(1+L_Q)^{2-2\Delta}.
\tag{14}
\]

The diagonal is included. Since each \(\sqrt{s_i s_j}\le \alpha c^2a^{2-2\Delta}\), the Schur row bound yields

\[
\kappa_Q\le C\alpha\,[a(1+L_Q)]^{2-2\Delta}.
\tag{15}
\]

The constant \(C\) depends on the covariance-envelope constant, \(\Delta\), and the fixed normalization \(c\), but not on \(\alpha\), the observed set, the block collection, or the outer box.

Thus, for a block collection with

\[
\varepsilon_a=a\left(1+\max_{\lambda_Q>0}L_Q\right)\longrightarrow0,
\tag{16}
\]

one has, for every fixed finite \(\alpha\),

\[
e^{-C\alpha\varepsilon_a^{2-2\Delta}}\mathcal D_{\mathscr Q}^{\pi_0}(F_a)
\le\mathbb E_Y\mathcal D_{\mathscr Q}^{\pi_Y}(F_a)
\le\mathcal D_{\mathscr Q}^{\pi_0}(F_a).
\tag{17}
\]

The annealed-to-prior ratio tends to \(1\) whenever the prior energy is nonzero. This holds for arbitrary mesh-dependent \(F_a\), in particular \(m_a\), and uniformly in the outer free box.

This criterion is substantially sharper than the crude observation count \(s|Q|\). At uniform natural precision, for square blocks with \(L_Q\asymp a^{-\gamma}\) and \(1-\Delta<\gamma<1\), that count diverges, since \(s|Q|\asymp\alpha a^{2-2\Delta-2\gamma}\). Nevertheless, (15) tends to zero as \(\alpha a^{(1-\gamma)(2-2\Delta)}\), and (17) still forbids local energy suppression.

For fixed physical diameter \(\ell>0\), the exponent in (15) is instead of order \(\alpha\ell^{2-2\Delta}\). A fixed fractional reduction of a block's energy is therefore possible only when its physical size is at least a constant times \(\alpha^{-1/(2-2\Delta)}\). This is a necessary scale restriction from the lower bound, not a contraction theorem for larger blocks. Blocks of fixed positive physical size are not ruled out.

## General fixed-rate block generator

Suppose \(\mathscr Q\) and its positive update rates \(\lambda_Q\) define an irreducible block heat-bath chain on the finite plane. For instance, it suffices that their union covers every plane site. Its Dirichlet form is \(\mathcal D_{\mathscr Q}^{\pi}\). Define

\[
C_{\mathscr Q}(\pi)
=\sup_{F\ {\rm nonconstant}}
\frac{\operatorname{Var}_\pi(F)}{\mathcal D_{\mathscr Q}^{\pi}(F)}.
\tag{18}
\]

Keep the update rule fixed while varying the observation precision. For every positive precision profile on a fixed observed set \(I\), the posterior family still consists of exactly all tilts

\[
\pi_h(b)\propto\pi_0(b)e^{\sum_{i\in I}h_i b_i},
\qquad h\in\mathbb R^I.
\]

Its output density is everywhere positive, and the finite-state block gap is continuous in every finite field. The argument in [the local-response note](averaged-boundary-response.md#worst-output-inverse-gap) therefore applies to this generator as well:

\[
C_{\mathscr Q,*}:=\operatorname*{ess\,sup}_Y C_{\mathscr Q}(\pi_Y)
=\sup_{h\in\mathbb R^I}C_{\mathscr Q}(\pi_h)
\ge C_{\mathscr Q}(\pi_0).
\tag{19}
\]

The supremum is finite at each finite graph. Indeed, compare with the product sign measure \(\nu_h\propto e^{h\cdot b}\). If \(m\le d\pi_h/d\nu_h\le M\), variance comparison costs at most \(M\), whereas \(D_Q^{\pi_h}(F)=\inf_g\mathbb E_{\pi_h}(F-g(B_{Q^c}))^2\ge mD_Q^{\nu_h}(F)\). The ratio \(M/m=\max\pi_0/\min\pi_0\) is field-independent. The product block chain has inverse gap \(1/r_{\min}\), where \(r_{\min}=\min_i\sum_{Q\ni i}\lambda_Q>0\), as follows directly from its product basis. These finite-graph constants need not be uniform in the mesh.

Combining (12) and (19) gives the quantitative obstruction

\[
\boxed{\quad
C_{\mathscr Q,*}\,\mathbb E_Y\mathcal D_{\mathscr Q}^{\pi_Y}(F)
\ge e^{-\kappa_*}C_{\mathscr Q}(\pi_0)
                     \mathcal D_{\mathscr Q}^{\pi_0}(F)
\ge e^{-\kappa_*}\operatorname{Var}_{\pi_0}(F).
\quad}
\tag{20}
\]

For \(F=m_a\), reflection and finite-box locality give \(\operatorname{Var}_{\pi_0}(m_a)=\mathbb E[U_aU_a^-]\). If this covariance has the positive target limit \(c_f\), then under (16) the left side of (20) has \(\liminf_{a\downarrow0}\ge c_f\) at every fixed \(\alpha\). Neither increasing the observation patch nor taking \(\alpha\to\infty\) afterward makes this particular majorant vanish. The bound is uniform over the outer boxes, so the usual diagonal finite-free-box passage preserves this conclusion.

There is also a restriction on a block scheme chosen separately at each continuum strength. At each fixed \((a,\alpha)\), fix the observed set and generator independently of the output; they may change between experiments. Assume the same positive source-variance limit \(c_f\) along the chosen outer-box exhaustion for each fixed \(\alpha\). If the maximum physical block diameter satisfies \(\limsup_{a\downarrow0}\varepsilon_{a,\alpha}\le\ell(\alpha)\), then the same proof, with the constant from (15) independent of \(\alpha\), gives

\[
\liminf_{a\downarrow0}
C_{\mathscr Q,*}\,
\mathbb E_Y\mathcal D_{\mathscr Q}^{\pi_Y}(m_a)
\ge c_f\exp[-C\alpha\ell(\alpha)^{2-2\Delta}].
\tag{21}
\]

Thus even blocks of diameter \(\ell(\alpha)=O(\alpha^{-1/(2-2\Delta)})\) leave this majorant bounded away from zero after taking the mesh limit and then increasing strength. Along any strength sequence where the majorant vanishes, the block scale must exceed \(\alpha^{-1/(2-2\Delta)}\) by an unbounded factor. This is a necessary restriction on that method, not a claim that larger blocks succeed.

Equation (20) bounds a proposed upper-bound expression from below. It does not bound the true posterior saturation error from below. Nor does it address output-dependent update rules or the correlated average \( \mathbb E[C_{\mathscr Q}(\pi_Y)\mathcal D_{\mathscr Q}^{\pi_Y}(m_a)]\).

## Remaining collective question

The exact block interpolation proves that every shrinking physical block scheme retains its prior response at each fixed natural strength, even when each block contains many individually weak records. A worst-output block Poincaré argument then fails quantitatively for a nondegenerate reflected source. This is a scale-specific restriction on an actual-model method, not a generic boundary replacement example.

Fixed physical blocks evade that restriction. Their conditioned response is still governed by the slit graph (2), with the actual signed complement fields. Dropping those fields through DSS gives the free covariance on \(D_Q\), retaining both half-boxes and their connecting window; it does not replace this graph by a free half-space. No useful upper bound on that slit response is established here. Separately, applying the earlier coordinate-oscillation envelope to \(m_a\) returns to the demanding free-half-space sensitivity estimate identified in [the saturation note](boundary-saturation.md#calibration-and-missing-estimate). That comparison supplies no new useful upper bound either. The averaged inverse-gap–energy product remains uncontrolled. Neither the Gaussian branch alone nor finite-strength source continuation is used to claim a uniform estimate for these quantities.

No saturation theorem or new bare sufficient criterion is asserted. The new conclusions are the exact covariance-operator interpolation (11)–(12), the physical block scale (15)–(17), and the obstructions (20)–(21) for every irreducible fixed-rate block generator in the stated regimes.

The [independent full review](collective-boundary-review.md) passed (1)–(21), including the original DSS statement, covariance-operator interpolation, signed-field conditioning, weighted overlap, physical block scale, product-block gap, and strength-dependent block choice with constants independent of \(\alpha\). Its clarification distinguishing the free slit graph from the separate half-space sensitivity comparison is incorporated above. The review does not certify a macroscopic-block or averaged-product upper bound.
