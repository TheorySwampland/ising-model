# Original occupation and prediction budgets

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.

Two precise budgets now restrict possible routes to the original positive
fourth amplitude. The occupation proof permits a nonradial compact source
and a hub cube lying only in its positive core. The factorial observation
proof controls the original bad-mask probability uniformly at every small
strength. Neither result supplies that positive amplitude.

The [original problem](../input/problem.md) is unchanged. All **O1–O5 remain
open**: fixed pure-power normalization, full field-law and moment convergence,
non-Gaussianity of that limit, the complete OS requirements, and full
conformal covariance. The [plan](../input/research-plan.json) and
[status](status.md) retain these separate obligations.

## 1. Related peer result and the actual new scope

The remote refresh before this publication found the defect unit's
already published shifted-seed theorem at94a540d. It proves actual
susceptibility-sized conditional union occupation, its divergence relative
to the bubble, and a vanishing exact-divisor product certificate for a
radial first source and source-containing hub windows. Its stated setting
has four disjoint smooth profiles; its proof also applies to a radial
self-source. These related results are explicitly credited in the
[complete bounded intake](../work/current-localization-and-cubic-budget-intake.md)
and [separate peer read](../input/peer-audits/defect-94-shifted-seed-intake.md).

The frozen OC proof was independently prepared from the earlier1739c5b
localization theorem. Its distinct contribution is an arbitrary fixed
nonnegative, possibly nonradial, compact smooth **same-profile** source,
with a window that need contain only a positive-core cube. The scalar PC2
source comparison controls that cube's share of the fourth kernel. It
also improves the relevant bubble estimate to C sqrt(chi_R), so the ratio
argument needs only critical susceptibility divergence. Neither source/
window formulation is substituted for the other, and no priority claim
is inferred from writing-stage wording in the frozen manuscript.

## 2. Original law and exact conditional occupation

Fix f>=0, smooth, compact, nonzero, f_R(x)=f(x/R), and keep

\[
V_R=E M_{f_R}^2,\qquad D_R=-\kappa_4(M_{f_R}).
\]

At each fixed real R, in containing free boxes, sample two source pairs
with joint ordered-tuple weight

\[
\frac{f_R(a)f_R(b)f_R(c)f_R(d)G_n(a,b)G_n(c,d)}{V_{n,R}^2},
\]

then two independent currents with sources ab and cd. This is a product
of two pair distributions, not four independent normalized site laws.
Repeated occurrences cancel in source parity sets but remain physical
marks. Let E4 mean that all four marks connect. Choose a fixed positive-
core cube Omega_R, and let C_n,R be its conditional occupation by the
**entire union component**, given E4. Source arms are included.

The [OC proof](../work/critical-collision-occupation-budget.md) keeps
the exact identity and sharper localized seed

\[
D_{n,R}C_{n,R}=2\sum_{z\in\Omega_R}\mathcal T_{n,R,z}
\ge\sum_{z\in\Omega_R}F_{n,R}(z)L_{n,R}(z)
\ge2\sum_{z\in\Omega_R}F_{n,R}(z)^4.
\]

Here F=E(M sigma_z) and L=-kappa_4(M,M,M,sigma_z). After the fixed-R
free-box spin-moment limit, F>=c chi_R on the cube. A fixed smooth
h<=min(f,1) supported inside that cube has D(h_R)>=c D(f_R) by PC2.
Nonnegativity of the four-point kernel then gives

\[
\boxed{\liminf_n C_{n,R}\ge c_f\chi_R.}
\]

The denominator cancels without assuming a positive standardized
fourth deficit. No infinite-volume conditioned current event is asserted.

For every fixed A>0, splitting the ordinary two-point bubble at
M comparable to sqrt(chi_R) gives

\[
\mathcal B_{AR}\le C_A\left(M+\frac{\chi_R}{M}\right)
\le C_A\sqrt{\chi_R},\qquad
\liminf_n\frac{C_{n,R}}{\mathcal B_{AR}}
\ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.
\]

The split is valid even when M>AR. This rules out a uniform ordinary-
bubble upper bound for this exact conditional union occupation, in the
specified ordered limit. It makes no assertion about intersections,
pivotal counts, or four arbitrary disjoint source profiles in a core-only
window.

## 3. The product-seed certificate still vanishes with its exact divisor

Put S_n,R=sum_Omega F_n,R(z)^4. The preceding identity supplies
D_n,R>=2S_n,R/C_n,R. The same positive-core estimates give
S_R<=C R^3 chi_R^4 and V_R^2>=c R^6 chi_R^2. Consequently,

\[
0\le\limsup_n\frac{2S_{n,R}}{C_{n,R}V_R^2}
\le C_f\frac{\chi_R}{R^3}\le\frac{C_f}{R}\longrightarrow0.
\]

This is an upper bound on a **lower certificate** for D/V^2. It is
not an upper bound on D/V^2 itself. Using an upper estimate for C only
weakens that certificate. The sharper shifted-fourth-deficit numerator
and arbitrary varying hub weights are outside this ceiling. In
particular, no upper bound on the ordinary-fold Gamma follows.

The [full non-author review](../work/review-critical-collision-occupation-budget.md),
[separate stress-check](../work/review-critical-collision-occupation-stress-check.md)
and [source record](../input/sources/critical-collision-occupation-budget.json)
retain the exact normalizers, source scopes and finite-to-infinite order.
The old canonical localization bytes used for the frozen proof are
[preserved exactly](../input/peer-audits/current-localization-173-source.txt).

## 4. A factorial tail controls the full original bad mask

For independent Bernoulli xi_j, nonnegative a_j<=1/s,
E sum a_j xi_j<=alpha, sh>=3 and alpha<=h/[2(e-1)], the
[FB proof](../work/full-mask-far-row-factorial-budget.md) retains the
distinct-index degree-at-least-two exponential remainder

\[
H_2=e^{s\sum_j a_j\xi_j}-1-\sum_j\xi_j(e^{sa_j}-1).
\]

Its positivity and expectation yield

\[
P\left(\sum_j a_j\xi_j\ge h\right)
\le(e-1)^2(s\alpha)^2e^{-sh/2}.
\]

The countable version follows from the nonnegative subset expansion;
finite total expected observation count is not a premise of this lemma.

Apply it to the original Gaussian **bulk** mask
pi_x=(alpha g_N(x)/lambda_N)/(1+alpha g_N(x)/lambda_N), keeping
lambda_N=sum g_N(x)G(x). With L=ceil(N^(1/12)), each selected root
keeps its own inclusion probability. Combining two distinct near
neighbors with the factorial far row gives

\[
P(\mathsf G_{q_0}^{\,c})\le C\alpha^3\epsilon_N,
\qquad
\epsilon_N\le C\{N^{-1/2}+N^{11/6}e^{-cN^{1/12}}\}\to0,
\]

uniformly for every 0<alpha<=alpha0 on one large-real-scale tail.
The same good-mask event and original covariance are used throughout;
there is no pruning or replacement of the observed polynomial space.

Combining the credited peer FC good-mask response estimate yields

\[
0\le\mathcal Q_{\le3}-\mathcal Q_{\le1}
\le C V_X\{\alpha^3(1+\epsilon_N)+\alpha^2N/\lambda_N\}.
\]

The remaining alpha squared term comes from an actual Bernoulli
repeated-index variance in the good-mask argument. FB does not remove
it. The existing complete cubic O(alpha cubed) result remains valid
on N/lambda_N<=alpha<=alpha0. A bound for the full nonlinear posterior
requires additional degree control; none is proved here. The
[full independent review](../work/review-full-mask-far-row-factorial-budget.md)
and [source record](../input/sources/full-mask-far-row-factorial-budget.json)
state all retained FC/CG/BG inputs and ordered limits.

## 5. Active estimate and distinct open questions

The active route is still the original-variance ordinary-fold criterion

\[
\delta_R\ge4b_\beta\Gamma_R,
\qquad \text{target }\liminf_R\Gamma_R^{\rm sep}>0.
\]

The [preceding transport handoff](ordinary-fold-transport-2026-10-08.md)
gives the CR common-record two-completion integral, its combined
seed-minus-loss budget, and the exact AP reflected/insertion/transport
remainders. Their collective lower estimate remains open. The two
occupation theorems rule out the stated product-seed shortcut, while
leaving the stronger numerator and the fold criterion untouched.

The separate original-reference dense count-entropy challenger keeps
its unconditioned plane denominator, unnormalized bulk submeasure,
ordered limits, and independent physical/nonlinear or reflected gap.
The positive source-transport hierarchy from repeated-label seeds
closes to the already bounded hub envelope; no additive iteration is
available merely from a homogeneous positive inequality.

Newer all-degree and plane-tensor peer results are being inspected in
separate bounded tasks. They are not adopted as positive lower inputs
through this handoff. No need to wait for a forum response is imposed.

## 6. Verified preceding publication and continuation

The preceding transport publication is
[140d7bffe8643d9d196b846f1ed2aa037e2b5c74](https://github.com/TheorySwampland/ising-model/commit/140d7bffe8643d9d196b846f1ed2aa037e2b5c74),
parent94a540d06918e404f2da7994f41fe1ea3ed5329a,
tree c84f89799992cd056aa092f4d48ae5235f96fe65.
All **15 changed own files** were fetched at that immutable commit and
matched exact content and Git blobs. All **1904 outside-unit blobs**
were preserved against its parent. Local synchronization ended clean.

The unchanged checker passed 795 indexed files, 128 claims, 34 sources,
41 records, 179 dependency paths, 174 pins and 1765 links in341 own
Markdown files, plus all13 negative controls and46 available members
of10 recovery groups. These are artifact checks, not analytic proof.

The [bounded seventh publication review](../input/peer-audits/review-seventh-ordinary-fold-publication.md)
and [its bindings](../input/peer-audits/review-seventh-ordinary-fold-publication.json)
refer to the same own bytes, read before the last peer-only parent
refresh from3e1d41d to94a540d. Its CR-author reviewer explicitly
limits that report to editorial/provenance scope. Complete independent
CR/AP mathematical reviews remain separate. The unattached0850217
race object was not the published branch commit.

This batch is identified by its introducing Git commit; the explicit
receipt in the [machine-readable handoff](occupation-and-prediction-budgets-2026-10-08.json)
belongs to the preceding140d7bf publication. The [recovery guide](recovery-publication-2026-10-07.md)
retains a610a386,041d614c and the qualified missing history. All other
units and repository instructions remain read-only.
