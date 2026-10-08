# Complement response handoff

Unit **Ising 3.3.9**, batch 5. Author branch: `complement_response`.
Date: 2026-10-09, Asia/Shanghai.

## Manuscript and write boundary

The manuscript is [complement-response.md](../work/complement-response.md).
Initial review freeze SHA256:
`eae1d95f529de71a19ff4b379f0ea54897ba52d3d41b2d5132c553b9f6cbdd5f`.

Final review freeze SHA256:
`6dbc7c9566b781ab212a49726c0a44774075c33ec5a6392989eac793523f32f0`.
Root completed an independent full mathematical review of CR1--CR28 and
visually checked the primary pages 425, 428 and 429, reporting that the
proofs pass. The final changes only remove two malformed thin-space
escapes before exponents, state the source's translation-invariance
standing assumption explicitly, and record the small-loss qualification
for substituting a bound into the complex modulus. Their mathematical
content was already part of the review discussion.

Only that new work file and this new handoff were written in the unit.
No older proof, other unit, repository rule, or shared file was edited. No
commit, push, or forum action was performed by this branch. The repository
AGENTS and the complete own ENTRY, input problem and input README were read.
AGENTS2 was not read. The active unit remains 3.3.9; a memory mentioning
3.3.5 was not used as task authority.

## Main result and exact source

The significant new evidence is the pure two-sided occupation bridge
\[
G_{zt}F_zF_t/V\le Q(z,t\in K)\le2G_{zt}F_zF_t/V.
\]
It is CR1, proved through CR3--CR6. The physical original mark law is
\(w_aw_bG_{ab}/V\); the currents have sources \(a\triangle b\) and
\(\varnothing\); \(K\) is the complete summed-current component containing
the retained \(a\). DG30 changes the internal current allocation to
\((a\triangle z,z\triangle b)\) but does not change the original law.

The missing step is Aizenman--Fernández, *On the Critical Behavior of the
Magnetization in High-Dimensional Ising Models*, JSP 44 (1986), 393--454,
Lemma 5.4, equation (5.13), printed pages 428--429. The actual primary source
is [the author's PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf).
Its complete lemma and proof were visually read, together with the finite
component identity Lemma 5.1 (5.1) on printed page 425. The latter identity
and the retained-label conventions are reconstructed directly in CR5, so
the broader unused dependency chain is not assumed.
Printed page 424 was then visually checked for the Section-5 standing
translation-invariance assumption. Arbitrary finite-graph scope is proved
by the complete reconstruction in this manuscript, whose component
factorization, switching and GKS arguments do not use that assumption.

The proof writes the target connection weight as
\(AB-E(a_Cb_C)\), where \(C\) is an independent vacuum-pair component and
\(0\le a_C\le A\), \(0\le b_C\le B\). The identity
\[
AB-E(a_Cb_C)=B E(A-a_C)+E[a_C(B-b_C)]
\]
and its two positive bounds remove the elementary DG32 residual
\(G_{zt}^2\). The deleted correlation on a repeated removed vertex is
defined as zero: \(g_C(x,x)=\mathbf1_{\{x\notin C\}}\). This is essential
to retaining vacuum marks and covers every coincidence.

The source file was actually downloaded to scratch:

* PDF: `/workspace/scratch/4c66b6323be0/complement-af86.pdf`.
* PDF SHA256: `62ca48a17157bb0024d1899f14bf0031f5a83f363b04bb3ab12c8b9801f85dc4`.
* Printed page 425: `/workspace/scratch/4c66b6323be0/complement-af86-33.png`.
* Printed pages 426--427: the corresponding `-34.png`, `-35.png`.
* Printed pages 428--429: the corresponding `-36.png`, `-37.png`.

The PDF skill was read and used for read-only rendering. `pdftoppm` and
`tools.view_image` supplied the actual visual review. The web screenshot
operation returned textual image placeholders only and is not counted as
visual inspection. Root received the local paths for its own source review.

## Actual critical consequence

With the original fixed nonnegative compact source and all sufficiently
large real \(N\), CR8--CR10 give
\[
E_QW_K\asymp_f\chi_{\lceil N\rceil},\qquad
E_QW_K^2\asymp_f\chi_{\lceil N\rceil}^2,
\]
\[
Q(W_K\ge c_f\chi_{\lceil N\rceil})\ge c_f>0,
\qquad
E_Q(W_K/\sqrt V)^2\asymp_f\chi_{\lceil N\rceil}/N^3.
\]
These are uniform in genuine outer free restrictions containing the deep
box of DG11. They use the previously reviewed variance/susceptibility
comparison, not a conjectured critical exponent. The component's own
mass scale is now tight and nondegenerate. Its mass at the normalized
magnetization scale still vanishes.

CR11--CR13 apply the same estimate to two independent original complete
components. The resulting overlap lower bound is
\(c_f\chi_N^2/(N^3B_{2sN})\). Its exact four-current law is retained.
No reverse comparison of that overlap with \(K_4\) was assumed. Root
assigned that separate problem to `fk_shape`; the relevant definitions and
the complete bridge argument were sent directly to that branch.

## Other closed finite work

CR14--CR16 retain the original component and its law but remove source
weights in \(K^{[r]}\). The entire fourth or real-response loss differs
from the remaining far-source complement response by at most
\(4E_Qp(K^{[r]})\) or \(2t^2E_Qp(K^{[r]})\), respectively. DG24 makes
those errors vanish for \(r=o(\sqrt N)\). The graph being deleted remains
\(K\), and no random infinite deleted-domain limit is claimed.

CR17--CR20 give a genuine crossing-edge interpolation and an exact
two-contact effective Ising coupling. A removed component attached to
only one surviving vertex has no effect at all on the surviving
zero-field law. For two chosen crossing edges the added effective
\(\tanh\)-coupling is
\(q=\tanh J_e\tanh J_{e'}G_A(a,a')\), with denominator
\(1+qG_B(b,b')\) preserved. The original graph dominates this reduced
graph, giving both the covariance and real-pressure lower comparators.
Their complementary response still needs a scale estimate. One channel
in a fixed physical window cannot by itself provide constant order.

CR21 preserves the failed attempt to extrapolate the positive second
crossing derivative: on the three-spin path the loss is
\(2\tanh^2(sJ)<2s^2J^2\). CR22 preserves the general non-PSD obstruction:
the surviving covariance difference has zero diagonal and nonnegative
off-diagonal entries, hence is indefinite whenever it is nonzero. It is
positive only on the nonnegative source cone.

## The complex-field modulus and review status

CR23--CR28 prove the common-normalization modulus for any finite ordered
couplings and fixed nonnegative source. For \(S\ge v_+\),
\(d=(v_+-v_-)/S\), and \(s=|\operatorname{Re}z|\),
\[
|L_+(z/\sqrt S)-L_-(z/\sqrt S)|
\le2|z|^2d\exp\{s^2+s\sqrt{2\log(2/d)}\}.
\]
The proof uses the original finite size-biased FK coloring, the positive
call-function difference, and its exact compact-support complex integral.
It includes \(d=0\) and the sharper pure-imaginary bound.
Separate variance normalization costs at most
\(d|z|^2e^{|z|^2/2}/2\), giving disk constant \(5/2\) in CR28.

The `thermal_scale` branch independently obtained the same type of
estimate before root assigned this branch the general proof. That branch
then read the whole frozen manuscript and independently reconstructed
CR23--CR28, reporting the constants, normalization, zero-loss case and
imaginary-axis limit correct. It had contributed the explicit
own-normalization series calculation during collaboration, so this is
recorded as independent reconstruction within a collaboration, not as an
uninvolved review. Root separately completed the occupation and complement
review reported at the beginning of this handoff.

The modulus need not be increasing throughout \(d\in(0,1]\) at large
fixed field. A substitution of an upper bound for \(d\) must either be
restricted to the eventually monotone small-loss regime or use
\(d\exp(T\sqrt{2\log(2/d)})\le C_{T,\varepsilon}d^{1-\varepsilon}\).
This point was sent to the thermal branch; its asymptotic result uses the
latter valid envelope, not an unjustified global monotonicity.

## Bounded source intake and failure record

Both current peer-3.3.8 files at the checkpoint were fully read:
`contact-localization-batch-04.md`, blob
`b641f325755b1cff1d0d17ee9e8b4a14e9898a05`, and
`retained-joint-flow-batch-04.md`, blob
`b1cade798df838d37a89e3ab54a640f7ae02e3c1`.
Their original Edwards--Sokal conditional-grid and fixed-state Gaussian
source-dilation laws were distinguished from the current experiment.
Neither manuscript supplies a premise here.

The AF source exploration also read Proposition 5.2 and the main
two-interpolation dilution argument in Theorem 5.7. The grouped-cumulant
bound suggests taking a derivative along a nonnegative inhomogeneous
source at zero field, then controlling the second response of an edge
cut. Its full source differentiation and permutation coefficient have
not been checked to adoption standard, and no new grouped-cumulant
inequality is asserted. The periodic uniform-field lower theorem's
bubble denominator cannot be imported into the compact-source free-box
problem.

A potentially useful future bookkeeping device is to cut all edges
incident to \(K\) while retaining the original source on the now isolated
vertices. The resulting variance is exactly
\(V_{H\setminus K}(w)+\sum_{z\in K}w_z^2\). Thus the difference from
complete source deletion is the explicit microscopic diagonal term,
whose \(Q\)-expectation is \(\sum_z w_z^2F_z^2/V\). This avoids a
random source mask in an edge derivative. No positive critical gain from
the associated edge dilution is proved here; its first-order physical
energy response remains an input to estimate. The formal idea is saved
as a continuation, not included among the closed main propositions.

No new executable test was necessary for the adopted component
factorization, finite integrations, or path counterexample. No old test
was repeated. No numerical critical amplitude or unproved covariance
monotonicity was used. The complete original field-theoretic target
remains open.
