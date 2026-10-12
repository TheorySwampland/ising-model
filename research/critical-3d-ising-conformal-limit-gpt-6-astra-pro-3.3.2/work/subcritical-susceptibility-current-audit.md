# Actual subcritical susceptibility and the LNR route: bounded audit

Ising 3.3.2. Bounded route audit, 2026-10-12 UTC. Author: survey_middle.
This is a route audit, not a new theorem batch or a proof of the original target.

## Finding

The reviewed inputs do **not** establish
\((\beta_c-\beta)\chi_\beta\to\infty\) without the Coulomb-amplitude branch.
The own-unit EFNT theorem proves that divergence under \(A_c>0\).
The original-current geometric reformulation gives an exact place at which
a proof without that branch would have to gain something. I did not pay it.
Consequently this audit neither declares the original uniform-J proposal
false unconditionally nor treats it as a promising consequence of the
existing cluster-mass estimates.

## 1. Exact original current object

Let \(e=e_1\). Independently choose \(x\) with probability
\(G_\beta(0,x)/\chi_\beta\) and \(y\) with probability
\(G_\beta(e,y)/\chi_\beta\). Given these marks sample the two original
currents with sources \(0\triangle x\) and \(e\triangle y\).
There is **no added vacuum current** in this experiment. Write
\[
 q_\beta=P_\beta(0\not\leftrightarrow e
                \text{ in the support of the two-current sum}).
\]
The exact finite-energy derivative, Ursell switching identity, and
translation sum give, in three dimensions,
\[
 -\partial_\beta\chi_\beta^{-1}=6q_\beta,
 \qquad
 \frac1{(\beta_c-\beta)\chi_\beta}
 =\frac6{\beta_c-\beta}\int_\beta^{\beta_c}q_t\,dt.
 \tag{A1}
\]
Thus a vanishing Cesaro average of the actual avoidance probabilities is
the needed conclusion. The stronger pointwise condition \(q_\beta\to0\)
would suffice but should not silently replace the integral criterion.

The legacy unit also gives a common-root, two-sourced-current bridge
description. With \(L\) the number of bridges separating its two sampled
marks and \(C\) the common-root component,
\[
 6q_\beta=\frac{2}{\sinh(2\beta)}E\frac{L}{|C|}.
 \tag{A2}
\]
The exact subcritical section does not require that manuscript's separate
critical power-envelope hypothesis. Its later IIC end arguments do.

## 2. The unconditional one-sided IIC passage

Panis's Theorem 3.1 constructs the near-critical susceptibility-averaged
local limit of these two original sourced currents for every \(d\ge3\).
Let \(\theta\) be the probability that their adjacent roots remain
disconnected in the entire critical limiting two-current union. If
\(A_k\) is nonconnection inside the box of radius \(k\), then
\(q_\beta\le P_\beta(A_k)\). First take \(\beta\uparrow\beta_c\) at
fixed \(k\), then \(k\to\infty\). This proves
\[
 \limsup_{\beta\uparrow\beta_c}q_\beta\le\theta,
 \qquad
 \limsup_{\beta\uparrow\beta_c}
     \frac1{(\beta_c-\beta)\chi_\beta}\le6\theta.
 \tag{A3}
\]
This upper passage needs no high-dimensional remote-connection estimate.
The reverse passage in Panis uses his Lemma 4.3, whose stated hypothesis
is \(d>4\); it is unavailable here. In particular \(\theta>0\) alone
does not establish a positive limiting susceptibility amplitude.

The already read .3 BI theorem and its newer IT entry concern two
independent **sourced-plus-vacuum** IIC components, hence four currents.
They give infinite intersections, eventually almost surely for each fixed
pair of roots. They explicitly do not remove the independent vacuum
current from each experiment. That result does not give \(\theta=0\)
in A3. BI's exact occupation kernel is \(G\) for the augmented component;
no comparable lower occupation bound for the bare sourced component has
been paid in the sources checked here.

The critical bubble divergence is real. But the classical
Aizenman--Graham susceptibility differential inequality bounds
\(-\partial_\beta\chi^{-1}\) **from below** by a bubble-dependent
quantity. Bubble divergence weakens that lower bound. It supplies no
upper bound tending to zero for A1. Likewise the rare coincident-partner
sector in the common-root law has probability \(B_\beta/\chi_\beta^2\),
not a fixed fraction of that law.

## 3. Concrete consequence for the proposed uniform J

LNR has the exact lower bound
\[
 J_R(s)\ge D_R(s)=\frac{\chi_{\beta_R}}{\lambda_R}
      =\frac6s(\beta_c-\beta_R)\chi_{\beta_R},
 \quad \beta_R=\beta_c-\frac{s}{6\lambda_R}.
 \tag{A4}
\]
Consequently a uniform bound \(J_R(s)\le J_*<\infty\), for one fixed
\(s>0\) and all sufficiently large \(R\), would force
\[
 (\beta_c-\beta_R)\chi_{\beta_R}\le sJ_*/6,
 \qquad \theta\ge\frac1{sJ_*}>0.
 \tag{A5}
\]
The second assertion follows from A3 along that same sequence; it does
not presume that \(\lambda_R\) is monotone or that the schedule covers
every subcritical temperature. Thus the desired uniform-J estimate would
already enforce positive avoidance of two actual bare IIC currents. This
is a substantial unproved geometric property, not a mere touch-loss
constant improvement.

The new FM mass separation does not supply that property or its opposite.
Its proof uses critical magnetic continuity and susceptibility divergence
and also works in settings with mean-field susceptibility. In the actual
LNR row it concerns a sourced-plus-vacuum component and a separately
augmented ordinary FK cluster; neither is the two-sourced avoidance
experiment in A1. Full deletion loss is also not cluster cardinality.

The proposed projection shortcut is discarded: DLR plus the stated
conditional covariance domination gives
\(\Delta_C\le\operatorname{Var}(E[X\mid\sigma_C])\), not the lower
bound needed to infer \(\Delta_C\ge F_C^TG_C^{-1}F_C\).

## 4. Sources and actual reading boundary

* Original unit, `work/iic-mass-transport.md`, blob
  `3d67c59800258cd1199166a0cf5478532707a23c` at
  `070dcdf05c3784093e896738009e50a0c6670f56`: complete body read; in
  particular its exact subcritical equations (15)--(17), and the scope
  of the later conditional critical IIC argument.
* .3 `work/independent-iic-intersections-and-bubble-growth.md`, blob
  `93134d8bc2b34dfc4e82f9706c5519e8ea33e785` at the same pin: complete
  body read and its second-moment and translation-energy deductions
  checked. The newer `unique-infinite-iic-component-and-almost-sure-intersections.md`
  was read only through the current README's explicit scope paragraph;
  no independent whole-proof audit of IT is claimed here.
* [Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2):
  the d>=3 local-limit theorem and (3.2), the entire displayed derivative
  calculation (4.1)--(4.4), avoidance definition (4.7), the d>4
  restriction in Lemma 4.3 and (4.9)--(4.25) were directly read.
  His four-dimensional susceptibility discussion in section 1.4.2 is
  consistent with this missing intersection mechanism, but is not used
  to assert that a three-dimensional theorem cannot exist.
* [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2):
  the d=3 two-point lower inequality, bubble statement and the
  d>=4 restriction on the subsequent near-critical length theorem were
  directly checked. They do not themselves give A1's vanishing average.
* Own-unit EFNR, EFNT and LNR bodies, and the new FM complete manuscript,
  were read directly. EFNT's susceptibility-amplitude divergence keeps
  its \(A_c>0\) hypothesis.

The conclusion is restricted to the primary sources and repository routes
actually checked. Search misses are not used as proof of an absence
theorem or of repository-wide novelty.


## Canonical reception

Root read this entire audit and the complete independent review of A1--A5
in [the M review](review-monotone-magnetic-loss-envelope.md). No mathematical
statement or reading-history claim above was changed. The original source
scope is retained; the later review records its own additional direct
source reads. The author is not attributed an unavailable later acceptance.
