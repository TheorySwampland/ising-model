# Nonauthor review of the current angular-fusion response

Ising 3.3.10, batch 10, 2026-10-09 UTC.  
Reviewer: /root/sct_center, distinct from author /root/fusion_current.  
Reviewed manuscript: [current-fusion-response.md](current-fusion-response.md),
complete 736-line draft, Git blob
06da7ab7a1aa498aaa8625c0aec8a932894e20ba.  
The complete handoff was also read:
msg/current-fusion-response.md, blob
4ce58db960580a3866992c9c18d749f123a37c4a.

**Disposition: PASS for CF1-CF30 and all unnumbered claims at their
stated scopes. No mathematical revision is required.**

The new estimates are finite local identities and the conditional
endpoint-collision bound CF28. They do not prove the critical bump
premise, a common finite nonzero Ward amplitude, the signed SCT
shell condition, or the original joint scaling-limit statement.
The source-preserving current formula is accepted with its complete
occupation-minus-joint-cut bracket, not with either component dropped.

## 1. Complete reading and independent reconstruction

The main manuscript was read without omitted sections, including
the repeated-label proof, finite-volume qualification and the
finite-current sector in Section 7. The draft's hash was checked
again after the read and still matched the value above.

The following substantive points were reconstructed independently:

| Scope | Result of review |
|---|---|
| CF1-CF4 | Finite switching, all repeated labels, and the crossed upper bound have the correct parity and normalization. |
| CF5-CF9 | Subtracting one strand on each of two distinct NN edges gives the stated factorial weight. Nonzero deletion difference requires both total counts to be exactly one. |
| CF10-CF13 | The diagonal average, common plaquette anchor, actual component centers, off-diagonal sign and contraction factor two are retained. |
| CF14-CF18 | Conditional edge-count independence, bounded parity projection and the two diagonal parity events have the stated coefficient. |
| CF19-CF24 | The equal plaquette-bond deletion identity is scalar; the two-axis star restoration is the stated nontrivial hyperbolic matrix. |
| CF25-CF28 | Inclusion-exclusion restores every doubly counted endpoint term; source smoothness at the actual midpoint gives the claimed a^2 raw bound. |
| Sections 6-7 | Only complete spin-identified current expressions are passed to infinite volume; the stable-occupation sector is a finite positive-probability witness with the stated limited conclusion. |
| CF29-CF30 | Prior Wick removal and the new endpoint removal leave exactly the stated still-open common-amplitude response. |

No numerical current sampling, finite-spin enumeration, or old
checker was run. The risks are the exact finite identities,
sources, factors and limit order; those are treated analytically
below.

## 2. Four-variable switching, including repeated labels

For fixed total current N, label every edge copy. A coloring into
two currents has weight w(N), and the number of colorings with
given edge counts supplies the binomial factors needed for
w(n)w(m). Recoloring a path selected from N changes both source
sets by its two endpoints and preserves any function of N.
The source-current partition function is normalized by Z_empty,
with the spin partition function's factor 2^|Lambda| cancelling
from every spin expectation.

In CF2 the source set A is the parity of the four labeled
variables. Each N component therefore contains an even number
of those labels, counted with multiplicity. The component of
the distinguished label r contains either two or four labels.
Accordingly the sum of its three connection indicators to the
other labeled positions is one or three. Subtracting the three
paired correlations from the four-point moment gives the
coefficient -2 for the event that all four labels connect.

This remains correct if labels coincide. A selected pair of
identical labels gives an indicator equal to one and requires
no path recoloring. For example, when the four labels all
coincide the cumulant is 1-3 = -2 and the event is certain.
When exactly the two external labels coincide away from r,s,
their double multiplicity still contributes an even number
to its component. No distinctness assumption was hidden in
the component count.

Recoloring y to z on that common-component event changes
(A,empty) to ({r,s},B), where B is the external parity set.
The first new current connects r,s, and the second connects
y,z when distinct. Thus the event reduces to connection of
r to y in their total current. Permuting the labels before
dropping that probability gives the crossed CF4 bound. These
steps verify CF2-CF4 in finite volume, which is all that is
needed as the current input.

## 3. Factorial insertion and why the cut is genuinely joint

Let gamma use distinct edges e,f and distinct endpoints r,s.
For a sourceless first current n with n_e,n_f >= 1,
n' = n - 1_gamma has precisely the two sources r,s.
The inverse map adds one strand to each edge. Edge by edge,

\[
\frac{\beta^{n_e}}{n_e!}\frac{n_e}{\beta}
 =\frac{\beta^{n_e-1}}{(n_e-1)!}.
\]

The two factors multiply, so there is no extra factor 2 and no
factorial involving the sum of the two counts. The probability
normalization on (empty,B) contributes
Z_empty Z_B/Z_empty^2 = G_Lambda(y,z), proving CF6.

On this insertion support, all three gamma vertices are connected
in N = n+m. Therefore H_b(N) is the same for any of the three
allowed anchors. Removing strands can only decrease the connection
from the endpoint r to the external y. This gives D_gamma in
{0,1}, as in CF7.

The nontrivial point is CF8. The first current after subtraction
has sources r,s and therefore still connects them. If either
total marked count was at least two, that edge remains occupied
after subtraction. It then joins the middle vertex to the already
connected r,s component. Both removed strands have endpoints
already connected in the post-subtraction total graph. Restoring
them changes no connectivity, so D_gamma must be zero.

Consequently D_gamma nonzero forces both total counts to equal
one. Since the first current already has a positive count on
each, the two first-current counts are one and the two
second-current counts are zero. On this support n_e n_f = 1.
Expanding W_gamma H_gamma with
H_gamma = H_b - D_gamma therefore gives exactly

\[
\frac{G_\Lambda(y,z)}{\beta^2}
\left(\mathbb E[n_e n_f H_b]-\mathbb P(D_\gamma=1)\right).
\]

Neither an ordinary one-edge pivotal probability nor a cut term
with an unretained factorial multiplicity would be correct.
The occupation contribution remains in the formula.

## 4. Actual tensor signs and the bounded parity observable

At a diagonal vertex each fusion pair has the same midpoint x.
Multiplying CF9 by the tensor's -beta/2 and subtracting the
diagonal average gives the positive b_a^2/beta coefficient in
the first line of CF13.

For the plaquette, the positive spin pair is (1,2), represented
by edges (a,b), and the negative pair is (0,3), represented by
(a,c). Both paths contain vertex 0, while their physical
midpoint is the plaquette center. Because CF9 represents
-u4/2, multiplying u4(1,2)-u4(0,3) by beta/2 produces the
negative b_a^2/beta coefficient in CF13. The eventual tensor
contraction, rather than the component itself, still counts
i<j twice.

Conditional on the entire edge parity, the source constraint is
already fixed. The remaining edge-count weights factor.
An even edge has normalizer cosh(beta) and mean
beta tanh(beta); an odd edge has normalizer sinh(beta) and
mean beta coth(beta). Thus CF14 is exact, including edges
whose even parity allows a zero count.

In CF15 the same insertion map now starts from source B and
ends at B symmetric-difference {r,s}. It gives the physical
spin monomial with precisely those two additional labels,
even when one label is already in B.

For each plaquette diagonal there are two actual paths.
Averaging them gives the difference

\[
\frac\beta4
\left(t_a t_b+t_c t_d-t_a t_c-t_b t_d\right)
=\frac\beta4(t_a-t_d)(t_b-t_c).
\]

Since t_eta is affine in eta, this is kappa_beta times
(eta_a-eta_d)(eta_b-eta_c). It is nonzero only when both
opposite-edge parity pairs differ. The two positive patterns
have internal boundary {1,2}; the two negative ones have
internal boundary {0,3}. The other boundary patterns give zero.
This verifies the coefficient and sign in CF16 without
assuming anything about exterior sources.

In particular, a corner carrying a physical source changes the
relation between internal parity and exterior attachment parity.
The manuscript retains that qualification. Conditional parity
means alone cannot project the connection event in CF9, because
the connectivity of an even edge also depends on whether its
count is zero. The text correctly keeps CF18 as a full-tensor
formula, separately from the connected bracket.

## 5. Four-bond restoration: scalar shear and diagonal mixing

For the plaquette let
D = sigma_1 sigma_2 - sigma_0 sigma_3 and
H = (sigma_0+sigma_3)(sigma_1+sigma_2).
If D is nonzero, exactly one of the two opposite spin pairs
disagrees. Its sum is zero and hence H = 0. If D = 0,
D exp(tH) = D is automatic. This proves CF20 pointwise and
with no restriction on an additional observable F.

Tilting the model with those four bonds deleted by exp(tH)
therefore changes the D F insertion only by its partition
ratio. For t >= 0 the high-temperature expansion of the
added four bonds has nonnegative spin expectations in the
ferromagnetic deleted model, so its normalizer is at least
one; |H| <= 4 gives the upper bound exp(4t). Thus the
interval [exp(-4t),1] for its inverse is valid.

At a two-axis star, D_ij nonzero instead makes H_ij equal
to plus or minus two. Hence
D H^2 = 4D. With R = D H/2, multiplication by H satisfies
D H = 2R and R H = 2D. Exponentiating this two-dimensional
linear action gives exactly cosh(2t) and sinh(2t) in CF23,
and the normalized tilt gives CF24.

Flipping the center spin leaves D fixed and changes R's
sign. Both center-spin values have positive conditional
probability at finite coupling. Thus R is not pointwise
a scalar multiple of D. This establishes the stated local
mixing obstruction; it says nothing by itself about whether
their long-distance operator projections might coincide.
The manuscript does not attempt to accumulate the local
plaquette partition ratios over an extensive overlapping
family.

## 6. Endpoint inclusion-exclusion and the actual a^2 gain

The repeated-spin identity is
u4(r,s,r,z) = -2G(s-r)G(z-r). It follows directly by expanding
the fourth cumulant: the terms containing G(s,z) cancel and
the other two paired terms agree.

Summing the two rows y=r,s and the two columns z=r,s gives
the first line of CF26, with J = f F_g + g F_f.
Their intersections were counted twice. When both external
labels equal r, or both equal s, the cumulant is -2G(s-r).
When they are r,s in either order, it is -2G(s-r)^2.
Subtracting these intersection contributions gives the
two positive correction lines of CF26 with coefficient
2b_a^2. No endpoint case is missing.

At a fixed actual midpoint, each bracket in CF26 is an even
function of the relative half-displacement. For the diagonal
comparison its scalar G factor is the same G(2e_i) in all
three directions. For the plaquette comparison the two
factors G(e_i-e_j) and G(e_i+e_j) agree by an exact coordinate
reflection. Their squares agree as well. These factors
are not differentiated or approximated.

The continuous convolution estimate WM7 gives
||J||_C_b^2 <= C M a^3/|b_a|. The even second-order Taylor
remainder in its endpoint sum costs a^2, and multiplying
by |b_a| gives C M a^5. The other two even brackets have
ordinary source C2 bounds and coefficient b_a^2, so they
cost C b_a^2 a^2. This is CF27 at the original vertex and
plaquette centers.

The actual raw contraction has O(a^-3) coefficient sites
in a fixed compact support and no volume factor. Hence
CF28 is C(M a^2+b_a^2 a^-1). For the target power the second
term is c^2 a^(5-2Delta), which is o(a^2) throughout the
requested interval. Arbitrary signed bounded coefficient
arrays require no further derivative of the coefficient;
the Taylor expansion acts only on the displayed smooth
source expressions.

This conclusion has exactly the endpoint-equality set in
CF25. It neither removes a neighborhood nor controls
generic external coincidences away from the stress endpoints.
At the separated WM25 strain/probe test these endpoint
terms are absent already, as the manuscript explicitly
acknowledges.

## 7. Thermodynamic and source-sum limits

For every fixed source pair, toggling a fixed high-temperature
path is a bijection between empty-source and pair-source
parity configurations. With tau = tanh(beta), each path edge
changes the weight by either tau or tau^-1, so the full ratio
is at least tau^|path|. This proves the stated finite-box
positive lower bound for G_Lambda(y,z). For a general fixed
even source set, the same argument uses the symmetric
difference of finitely many pairing paths; thus the local
parity discussion for CF18 also has a positive denominator.

Convergence of fixed spin moments and the positive
denominator then give a limit for the complete CF6
expectation and the complete CF9 bracket. Neither
occupation expectation nor deletion probability needs
to have been separately identified in infinite volume.
This is sufficient for CF13 as it is actually defined.

For a local edge-parity cylinder, summing the edge counts
on those fixed edges contributes their sinh/cosh factors.
The remaining current partition function has source
B symmetric-difference the boundary of the prescribed
parity. Its ratio to Z_B can be written as

\[
\frac{\mu_\Lambda\!\left[
 \sigma_{B\triangle\partial k}
 e^{-\beta\sum_{e\in K}\sigma_e}\right]}
 {\mu_\Lambda[\sigma_B]}.
\]

The numerator contains a bounded local function and the
denominator has the positive limit just checked. Thus all
parity-cylinder probabilities converge consistently.
This local argument does not establish continuity of
the nonlocal connection event, nor does the manuscript
use it that way.

Finitely deleted spin measures are likewise the normalized
bounded positive local tilt of the original state. This
defines the infinite-volume identities for any bounded
measurable F without presuming convergence of arbitrary
bounded finite-box observables.

At a fixed mesh, bounded spins and Schwartz summability
give absolute convergence of every external-label sum.
The order finite label truncation, finite-box limit,
removal of the label truncation is legitimate. No
thermodynamic limit is interchanged with a scaling limit.

## 8. The stable-occupation sector really leaves a bulk term

The witness in Section 7 is consistent with the first
current being sourceless. Its exterior odd attachments
at plaquette vertices 1 and 2 can be supplied by a NN
path running above the plaquette in the unused coordinate
direction. With no other exterior attachment, the
two internal parity possibilities are
eta_a = eta_b = t, eta_c = eta_d = 1-t.
They each contain two even and two odd edges.

Require every plaquette count to be at least two. Even
edge counts then have normalizer cosh(beta)-1 and mean
m_E = beta sinh(beta)/(cosh(beta)-1). Odd counts start at
three, have normalizer sinh(beta)-beta and mean
m_O = beta(cosh(beta)-1)/(sinh(beta)-beta). The products
of normalizers of the two parity patterns agree, giving
probability one half to each after conditioning.

A second-current path from the external -e_k through
vertex 0 to -e_i makes H_0 equal to one and need not use
any plaquette edge. Since every first-current plaquette
count is at least two, both marked deletions leave those
edges occupied. Both joint cuts vanish. Nevertheless
conditional independence of the edge counts within a
fixed parity pattern gives

\[
\frac12\left[
m_E(m_E-m_O)+m_O(m_O-m_E)\right]
=\frac12(m_E-m_O)^2.
\]

This is strictly positive. To check strictness without
a numerical approximation, set
h(beta) = beta sinh(beta)-2(cosh(beta)-1).
Then h(0) = h'(0) = 0 and h''(beta) = beta sinh(beta)>0
for beta>0. Thus h>0 and the two means differ.

The finite graph can contain both explicit exterior
paths, and all specified finite count patterns have
positive weight. The assertion is about a finite-box
sector; it does not claim positive probability for
forcing all infinitely many exterior counts to zero.
This confirms that deleting the displayed occupation
term is invalid. It does not exclude a different
representation whose cancellations involve other
sectors after integration.

## 9. Sources, scopes and collaboration

The reviewer independently read the complete WM manuscript
at blob e1ae97ef5265ca174a2da040232b3f767c233050 earlier
in this batch for the separate SCT branch. Its same-mesh
WM2/WM7, actual matrix and Wick estimate are precisely
the dependencies used here. Sections 3-5 and the ending
source note of moment-transfer.md, blob
7bb8d3ce97680dc8e090ef863e077c9bf85d811e, were read for
M10-M18. The earlier parts of that manuscript were
not reread in this review.

The primary source was independently opened:
[Aizenman-Duminil-Copin, author PDF dated 18 June 2020](https://www.ihes.fr/~duminil/publi/20194dising.pdf).
The cover date and complete Sections 2.1-2.2 were read,
including (2.6), (2.11) and the stated infinite-volume
continuity qualification. Only the classical
finite-current provenance is checked against it here;
the needed formulas have been rederived above.
No four-dimensional estimate, improved diagram bound
or infinite-current event-continuity theorem is adopted.
Other visible text was context, not a new input.

The four required entrance files were already read
completely in this branch, without opening AGENTS2.md.
Root assigned this review after the two branches had
reported their distinct directions. The author then
sent the frozen hash and highlighted the intended
risks. The reviewer had not participated in the CF
derivations; the subsequent cross-review is nonauthor
and coordinated, not blind.

CF29 is a rigorous conditional reduction to the
collision-free connected angular kernel with the
specified meaning of that phrase. CF30, its common
nonzero Z_T, the M0 premise and the whole target
remain open. No source, sign, normalization, actual
midpoint or limit-order defect requiring correction
was found in the reviewed draft.

## 10. Additional CF16 exterior-parity consequence

After the original complete review was written, the author
proposed making one immediate consequence of CF16 explicit.
The proposal was checked independently and accepted; it is
an addition, not a correction to the frozen original proof.

Fix the entire parity outside the four plaquette edges
under the same prescribed source law B. The boundary
identity on the four corners gives

\[
\partial(\eta|_\square)
=B|_{\{0,1,2,3\}}\triangle
  \partial(\eta|_{\text{outside }\square})|_{\{0,1,2,3\}}.
\]

The exterior data and B therefore determine the internal
boundary appearing in CF16. Its two compatible internal
configurations, when conditioned on possible exterior
data, differ by the whole four-edge cycle. This changes
both differences eta_a-eta_d and eta_b-eta_c by a minus
sign, leaving their product unchanged. More directly,
CF16 already expresses the shear observable solely as a
function of this boundary.

Thus the parity shear variable is a deterministic
function of that exterior data and B; resampling only
the internal cycle cannot reduce this particular
conditional response. The physical source parity at
a corner must remain in the displayed symmetric
difference. The result is about this parity projection,
not an identity between original spin conditionals
and edge-parity conditionals or a bound for the
remaining exterior-source bias.

The author inserted this 19-line consequence after CF16
and added three lines in Section 6 spelling out the
finite pairing-path lower bound for a general even B.
Both inserted passages were read back completely at
main hash 8cb1c9a2799844a8ea762208a072e321bb967d4e
(758 lines, 28,978 bytes) and pass review. The general-B
argument is the one already reconstructed in Section 7
of this review; no source law changes.

As a scope check, deleting exactly those two additions
from the new text recovers the original 736-line
reviewed blob 06da7ab7a1aa498aaa8625c0aec8a932894e20ba.
This checks that the supplemental review covers the
entire mathematical change without rerunning an
unrelated calculation. The original CF1-CF30 disposition
remains PASS; status and provenance updates after this
review do not require a new mathematical argument.
