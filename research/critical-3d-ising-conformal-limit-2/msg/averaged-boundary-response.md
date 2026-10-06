# Averaged local response under the actual boundary record

Written 2026-10-06. This note tests whether averaging the actual boundary response, in place of the worst-case free-half-space envelope in [the saturation criterion](boundary-saturation.md), supplies decay in observation strength. It gives an exact native obstruction to a particular mechanism: **at natural surface precision, annealing the posterior leaves every weighted one-site heat-bath energy asymptotically unchanged.** In addition, the worst-output heat-bath inverse gap is exactly independent of every positive precision profile on a fixed observation set.

These conclusions do not negate collective boundary prediction or uniform saturation. They identify why local posterior suppression and a worst-output Poincaré constant cannot themselves produce the desired strength decay. An averaged product involving the posterior inverse gap and energy remains a different, unresolved quantity. The conclusions hold before imposing a Gaussian scaling branch, so adding that branch or the conditional [finite-strength continuation theorem](source-strength-continuation.md) does not change these identities.

The subsequent [collective block analysis](collective-boundary-response.md) extends this obstruction to arbitrary overlapping blocks of shrinking physical diameter. It retains both half-spaces in the conditioned graph and gives the exact covariance-norm replacement for the single-site precision used here. It does not rule out macroscopic blocks or an averaged gap–energy estimate.

## Actual one-site cavity

Work in a finite symmetric free box of the critical nearest-neighbor Ising model. Its entire separating site plane has spin vector \(B\), with marginal \(\pi_0\). Let \(U\) be a real linear source in the positive open half-box and \(m(B)=\mathbb E[U\mid B]\). All plane configurations have positive probability.

Fix a plane site \(i\), condition on \(B_{-i}=b_{-i}\), and temporarily omit the edge from \(i\) to its positive inward neighbor \(v_i=i+e_1\). The positive-half cavity law keeps the original pair couplings and all the fields from \(b_{-i}\). Write

\[
t=\tanh\beta_c,\qquad
r_i=\langle\sigma_{v_i}\rangle_{\rm cav},\qquad
u_i=\langle U\rangle_{\rm cav},\qquad
C_i=\operatorname{Cov}_{\rm cav}(U,\sigma_{v_i}).
\tag{1}
\]

These are functions of the actual, correlated \(b_{-i}\); no independent boundary prior is substituted. Restoring \(B_i=b\in\{-1,1\}\) adds the factor \(e^{\beta_c b\sigma_{v_i}}\). Consequently

\[
m(b,b_{-i})
=\frac{u_i+tb\,\langle U\sigma_{v_i}\rangle_{\rm cav}}
       {1+tb r_i},\qquad
d_i(b_{-i}):=\frac{m(+1,b_{-i})-m(-1,b_{-i})}{2}
=\frac{tC_i}{1-t^2r_i^2}.
\tag{2}
\]

Both open half-boxes have the same cavity partition function by reflection. Integrating them out therefore gives the exact conditional plane law

\[
\pi_0(B_i=b\mid b_{-i})=\frac{e^{h_i b}}{2\cosh h_i},\qquad
h_i=\beta_c\!\!\sum_{\substack{j\sim i\\j\ {\rm in\ plane}}}\!\!b_j
       +2\operatorname{arctanh}(t r_i).
\tag{3}
\]

There are at most four planar neighbors, and \(|r_i|\le1\), so

\[
|h_i|\le6\beta_c.
\tag{4}
\]

The two half-box contributions in (3) are essential; the cavity field is not merely the four-neighbor planar field. Equations (2)–(4) are finite partition-function identities and use no correlation-cumulant monotonicity.

## Exact annealed heat-bath energy

Observe any plane set \(I\) through independent Gaussian channels

\[
Y_i=\sqrt{s_i}B_i+Z_i,\quad i\in I,\qquad Z\perp B,
\tag{5}
\]

and set \(s_i=0\) for unobserved sites. Let \(\pi_Y\) be the full plane posterior. For the fixed function \(m\), define its one-site heat-bath energy

\[
D_i^Y(m)=
\mathbb E_{\pi_Y}\!\left[
  \operatorname{Var}_{\pi_Y}(m(B)\mid B_{-i})
\right],
\qquad
D_i^0(m)=
\mathbb E_{\pi_0}\!\left[
  \operatorname{Var}_{\pi_0}(m(B)\mid B_{-i})
\right].
\tag{6}
\]

Thus \(D_i^Y\) still averages over the conditional distribution of \(B_{-i}\) under that output; the final annealing below also averages over the true output law.

For a scalar sign with prior \(\mathbb P_h(B=b)=e^{hb}/(2\cosh h)\), put

\[
\kappa_s(h)=\mathbb E_h\operatorname{Var}(B\mid\sqrt{s}B+Z).
\tag{7}
\]

Given all \(B_{-i}\), every record coordinate except \(Y_i\) becomes irrelevant for \(B_i\). Moreover, \(m(B)\) is affine in \(B_i\), with slope \(d_i(B_{-i})\). Integrating over the actual joint law of spins and observations gives

\[
\boxed{\quad
\mathbb E_Y D_i^Y(m)
=\mathbb E_{\pi_0}\!\left[d_i(B_{-i})^2\kappa_{s_i}(h_i(B_{-i}))\right],
\quad
D_i^0(m)=\mathbb E_{\pi_0}\!\left[d_i^2\kappa_0(h_i)\right].
\quad}
\tag{8}
\]

No approximation of the correlated plane marginal appears in (8).

The scalar MMSE has the exact derivative

\[
\kappa_s'(h)=-\mathbb E_h
 \operatorname{Var}(B\mid\sqrt{s}B+Z)^2.
\tag{9}
\]

One direct proof uses the Brownian record \(R_s=sB+W_s\). Its posterior mean has differential \(d\widehat B_s=V_s\,dJ_s\), where \(V_s=\operatorname{Var}(B\mid R_s)\) and \(J_s\) is the innovation Brownian motion. Since \(\kappa_s=1-\mathbb E\widehat B_s^2\), Itô isometry gives (9). All coefficients are bounded in this two-state experiment. Because \(0\le V_s\le1\), one has \(-\kappa_s\le\kappa_s'\le0\), hence

\[
e^{-s}\kappa_0(h)\le\kappa_s(h)\le\kappa_0(h)
\quad\text{for every real }h\text{ and }s\ge0.
\tag{10}
\]

Combining (8) and (10) proves

\[
\boxed{\quad
e^{-s_i}D_i^0(m)\le\mathbb E_YD_i^Y(m)\le D_i^0(m).
\quad}
\tag{11}
\]

This inequality in fact holds for any strictly positive correlated binary prior and any fixed function \(m\). The Ising calculation (1)–(4) identifies exactly which native response it measures. In particular,

\[
t^2\operatorname{sech}^2(6\beta_c)\,\mathbb E_{\pi_0}C_i^2
\le D_i^0(m)
\le\frac{t^2}{(1-t^2)^2}\,\mathbb E_{\pi_0}C_i^2.
\tag{12}
\]

Thus the prior energy is comparable, with lattice constants, to the squared response in the actual signed cavity fields. It is not the square of a free-boundary upper envelope.

## Weighted sum and natural scale

For deterministic \(w_i\ge0\), possibly depending on lattice mesh, let

\[
\mathcal D_w^Y(m)=\sum_iw_iD_i^Y(m),\qquad
\mathcal D_w^0(m)=\sum_iw_iD_i^0(m),\qquad
s_*=\max_i s_i.
\]

Equation (11) gives the dimension-free bound

\[
\boxed{\quad
e^{-s_*}\mathcal D_w^0(m)
\le\mathbb E_Y\mathcal D_w^Y(m)
\le\mathcal D_w^0(m).
\quad}
\tag{13}
\]

The same assertion holds if each weight is a nonnegative function of \(B_{-i}\), inserted inside the corresponding conditional expectation. It remains valid when the observation patch grows, because the constants do not count observed coordinates. The raw squared flip response itself has the even simpler identity \(\mathbb E_Y\mathbb E_{\pi_Y}d_i(B_{-i})^2=\mathbb E_{\pi_0}d_i(B_{-i})^2\) by the tower property.

At natural plane precision

\[
s_i\le s_*=\alpha c^2a^{2-2\Delta},\qquad \Delta<1,
\tag{14}
\]

every fixed finite continuum strength \(\alpha\) has \(s_*\to0\). Whenever the denominator is nonzero, (13) yields

\[
\frac{\mathbb E_Y\mathcal D_w^Y(m_a)}
     {\mathcal D_w^0(m_a)}\longrightarrow1.
\tag{15}
\]

Thus averaging the local posterior variance factor cannot supply an extra power of \(a\), or a decreasing factor in the subsequent \(\alpha\to\infty\) limit. If the unobserved energy itself has useful decay, (13) preserves that decay; it does not prove such a prior estimate. A fixed fractional reduction of this local energy requires nonvanishing microscopic precision, hence strengths of order at least \(a^{-(2-2\Delta)}\). That scale lies outside a statement proved separately at each fixed continuum \(\alpha\).

The local energy in (6) must also be distinguished from the Gaussian-filtering response \(\sum_i s_i\mathbb E\operatorname{Cov}(U,B_i\mid Y)^2\). The latter conditions only on the record, whereas (6) additionally conditions on every other microscopic boundary spin. Equation (15) is not an invariance statement for that collective filtering response or for the posterior variance of \(m_a\).

## Worst-output inverse gap

Fix the finite plane, the observed set \(I\), and a heat-bath generator that updates every plane coordinate at a fixed positive rate independent of the precision. For unit rates, its Dirichlet form is \(\mathcal D^Y=\sum_iD_i^Y\). Let

\[
C_{\rm P}(\pi)=\sup_{F\ {\rm nonconstant}}
\frac{\operatorname{Var}_\pi(F)}
     {\sum_i\mathbb E_\pi\operatorname{Var}_\pi(F\mid B_{-i})}
\tag{16}
\]

be its inverse spectral gap. It is finite for every strictly positive finite-state \(\pi\).

For all \(s_i>0\) on \(I\), the posterior has form

\[
\pi_y(b)=\frac{\pi_0(b)\exp(\sum_{i\in I}\sqrt{s_i}y_i b_i)}
                  {Z(y)}.
\tag{17}
\]

As \(y\) ranges over \(\mathbb R^I\), the vector \(h_i=\sqrt{s_i}y_i\) ranges over all real fields supported on \(I\). This family does not depend on the positive precision profile. Its actual output density is a finite positive Gaussian mixture and is everywhere positive. The finite-state heat-bath inverse gap is continuous at each finite field: the transition rates are analytic, and conjugating the generator by the square root of the positive invariant measure gives a continuously varying symmetric matrix with a positive first nonzero eigenvalue. Every neighborhood of every finite field therefore has positive output probability, and

\[
\boxed{\quad
\operatorname*{ess\,sup}_{Y}C_{\rm P}(\pi_Y)
=\sup_{h\in\mathbb R^I}C_{\rm P}(\pi_h),
\quad s_i>0\ (i\in I).
\quad}
\tag{18}
\]

In this finite setting the supremum is finite: compare \(\pi_h\) with the product sign law \(\nu_h(b)\propto e^{h\cdot b}\), taking zero fields off \(I\). The ratio of the largest to smallest density \(d\pi_h/d\nu_h\) is \(\max_b\pi_0(b)/\min_b\pi_0(b)\), independently of \(h\). Comparing variances and the heat-bath edge conductances \(xy/(x+y)\) gives \(C_{\rm P}(\pi_h)\le\max\pi_0/\min\pi_0\), since the unit-rate product gap is \(1\). This bound can grow with graph size and is not a continuum estimate. Equation (18) concerns a fixed update rule and fixed observation set; a precision-dependent rescaling of the generator would merely rescale both its energy and gap.

There is a quantitative obstruction to the resulting majorant. Put \(C_*=\sup_h C_{\rm P}(\pi_h)\). The zero-added-field prior belongs to the common posterior family, so (13) and the prior Poincaré inequality give

\[
C_*\,\mathbb E_Y\mathcal D^Y(m)
\ge e^{-s_*}C_{\rm P}(\pi_0)\mathcal D^0(m)
\ge e^{-s_*}\operatorname{Var}_{\pi_0}(m).
\tag{18a}
\]

For reflected sources, finite-box locality identifies \(\operatorname{Var}(m_a)=\mathbb E[U_aU_a^-]\). If the target's nondegenerate second-moment scaling gives a positive limit \(c_f\), then the worst-output Poincaré majorant on the left of (18a) has \(\liminf_{a\downarrow0}\ge c_f\) for every fixed \(\alpha\). Increasing \(\alpha\) afterward cannot make this majorant vanish. This is a lower bound on a proposed upper-bound expression, not a lower bound on the actual saturation error.

Typical posterior gaps might still improve. The distinct averaged bound

\[
\mathbb E\operatorname{Var}(m(B)\mid Y)
\le
\mathbb E_Y\!\left[C_{\rm P}(\pi_Y)\mathcal D^Y(m)\right]
\tag{19}
\]

retains a correlated product not determined by (13) or (18). Replacing that product by a product of expectations has no justification here.

## Status

The actual cavity formula, annealed response identity, weighted invariance, and worst-output gap invariance are exact finite-model conclusions. They remain uniform over finite free boxes in their local constants and over arbitrary patch sizes in (13). They do not assume the unproved half-space exponent \(q=2\), Gaussianity, the spatial source criterion, or an exchange of observation-strength and mesh limits.

They rule out obtaining uniform saturation merely from suppression of fully conditioned one-site sensitivity by natural weak observations, with or without a worst-output heat-bath Poincaré bound. A collective mechanism, an averaged gap-energy product estimate, or an independently proved decay of the native cavity response could still work. None is established by this note, so the saturation error and full research goal remain open.

The [independent full review](averaged-boundary-response-review.md) passed the actual cavity algebra, scalar MMSE derivative, weighted annealed bound, fixed-generator gap comparison, finite field-uniform inverse-gap bound, and majorant obstruction (18a). The coordinator also read the complete argument. Both reviews retain the distinction between this excluded local-energy mechanism and the unresolved collective saturation estimate.
