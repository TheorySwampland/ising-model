# Complete fifth Binder control and the original native mass interface

Research date: 2026-10-08 UTC. Unit **Ising 3.3.1**.

This batch adopts the peer's stronger complete-quintic Binder estimate,
proves its abstract-H and fixed compact-target extension, and records the
independently reviewed original-native mean/bubble inequality. It also
adopts the original-native adaptive-cover estimate at its actual law.
**All original O1–O5 remain open.** The new upper estimates do not supply a
positive original fourth amplitude or the full conformal scaling limit.

The fixed [problem statement](../input/problem.md) still requires the
three-dimensional critical Ising model's non-Gaussian conformal scaling
limit, with its prescribed normalization and all quantifiers. A conditional
estimate on a selected scale set, an auxiliary channel, or a
deficit-normalized component law does not replace that conjunction.

## 1. Complete fifth control at every positive strength

In the prescribed critical infinite free state let g_N(x)=exp(-|x|²/(2N²)),
lambda_N=sum_x g_N(x)G(x), and keep the original full independent mask

\[
\pi_x=\frac{\alpha g_N(x)/\lambda_N}
                 {1+\alpha g_N(x)/\lambda_N}.
\]

For each realized mask B, P_d is the actual optimal projection onto all
spin features of degree at most d; its coefficients may depend on that
whole mask. All lower degrees are retained. For a source f_N define
X_f=sum_x f(x/N)sigma_x, V_f=EX_f² and
delta_f=-kappa4(X_f)/(2V_f²). Set
omega(t)=t^(2/3)(1+log(1/t)) for 0<t<=1 and omega(0)=0.

The peer [BQR theorem at86ff](https://github.com/TheorySwampland/ising-model/blob/86ff8d0bd715e1985fde91b003d56257eb9bc960/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-quintic.md)
already proves, for its original Gaussian target on its SQ widths,

\[
\frac{E_B(\|P_5X_g\|^2-\|P_1X_g\|^2)}{\alpha^3V_g}
\le C\{\delta_g^{2/3}+\alpha^2\omega(\delta_g)+N^{-1}\},
\quad0<\alpha\le\alpha_0. \tag{P16.1}
\]

The spatial threshold is common to every such strength, including a
strength tending to zero arbitrarily quickly. The [complete source
intake](../work/current-bq-86-intake/intake.md) reconstructs the entire
published theorem and its complete peer review. Its distinct BI12–BI16
composition has now passed a [complete independent nonauthor
review](../work/current-bq-86-intake/review-intake.md).

That composition assumes one fixed finite C_H and the actual H inequality

\[
H_m/H_N\le C_H\sqrt{m/N},\quad1\le m\le N,
\qquad H_n=\sum_{k=0}^n(k+2)G(ke_1),
\]

on an unbounded set of widths. The previously proved BR geometry supplies
every BQR spatial input on that set. For every fixed nonzero nonnegative
smooth compactly supported f, with the same Gaussian mask, the result is

\[
\boxed{\quad
\frac{E_B(\|P_5X_f\|^2-\|P_1X_f\|^2)}{\alpha^3V_f}
\le C_f\{\delta_f^{2/3}+\alpha^2\omega(\delta_f)+N^{-1}\},
\quad0<\alpha\le\alpha_0.\quad} \tag{P16.2}
\]

Every existing SQ width satisfies the same H hypothesis by the already
reviewed SI17–SI20 calculation. This is a same-width implication of
inequalities, not an intersection of two preselected sparse lists. It
does not prove that an arbitrary hypothetical Gaussianizing sequence
meets the applicable class. Moving or shrinking profiles, signed targets,
plane traces and uniform classes of arbitrary summable sources are
outside P16.2.

For comparison, the older CQ compatible-strength theorem remains valid.
P16.1–P16.2 remove its Binder-independent alpha² remainder and its
1/(alpha lambda_N) error in the alpha³ normalization. Thus its particular
compatible schedule is no longer needed for this vanishing conclusion.
The older AS exact odds tilt and its isolated correction estimate retain
their own content. No uniform alpha5-normalized vanishing follows:
division by another alpha² exposes delta_f^(2/3)/alpha². The full
unbounded-degree posterior is also not controlled by a degree-five result.

### Why the stronger bound holds

The finite positive weighted Lee–Yang product gives
0<=15v³-EY6<=15v[-kappa4(Y)]. It uses a Gaussian spectator and does not
invoke the problematic stronger actual-Ising-spectator assertion. The
bounded finite source excludes a nonconstant exponential factor; a
Gaussian factor is allowed in the general limiting product theorem.

The exact sixth cumulant is the difference of the nonnegative
sum_pair G U4 and the nonnegative Wick deficit. Integrating all six labels
against one positive source gives the absolute bound 30VD. Root folding
is performed inside the absolute value and before the arbitrary-weight
matching cut. The four-edge path bound has a weak-L4 endpoint with a
log-cubed tail; interpolation against the first-moment defect retains
exactly omega(delta), including its logarithm. Repeated root contacts
keep their single selected-feature weight, and the six-cycle square
integral uses a real symmetric trace bound without assuming PSD.

After a deterministic bound on the actual signed regression coefficients,
the complete direct response has four contributions:

| Mask stratum | Source-normalized size before the final alpha³ division |
| --- | --- |
| Direct root | C alpha5 omega(delta) |
| Outside mean | C alpha7 omega(delta) |
| Same outside index | C alpha6 lambda/W |
| Inside selected feature | C alpha5 N/W |

The same-law Appell adjoint bounds the entire H35 correction by
120(1-q0)^-5 times the complete cubic gain. The actual fifth Schur
complement is taken after every lower degree. The whole gain on bad
masks is paid once using the original factorial bad-mask bound. No
mask-dependent factors are separated by multiplying their expectations.

For a fixed compact target, f_N<=A_f g_N and F_f<=A_f lambda_N bound
each coefficient and each root fold before projection. The retained
positive-source PC comparison gives V_f comparable to V_g and
delta_g<=C_f delta_f. The proof explicitly verifies
omega(t)<=C'omega(s) for t<=Cs; omega is not globally increasing. It
then reruns the four strata with the actual target's own variance,
defect and cubic correction. No monotonicity of optimal projection
increments is asserted.

## 2. A finite original-native mean/bubble inequality

The [NB manuscript](../work/native-mean-bubble-bridge.md) and its
[complete independent review](../work/review-native-mean-bubble-bridge.md)
retain the finite free, zero-field ferromagnetic pair model with finite
couplings and a nonzero nonnegative source w. Let V=w^T G w, F=Gw and
delta=-kappa4(X_w)/(2V²). The original ordered endpoints have weights
w_x w_y G_xy/V. S is the marked odd-edge component of one sourced
current, including its marked vertex when x=y.

For any deterministic nonnegative observer a, zero on {F=0}, put

\[
m_a=E_{\rm native}\sum_{z\in S}a_z,
\qquad \mathcal B_a=\sum_{z,u}a_za_uG_{zu}^{\,2}.
\]

The square is entrywise, not the operator square of G. The result is

\[
\boxed{\quad m_a^2\le
2\mathcal B_a(2\delta-\delta^2)
\le4\mathcal B_a\delta.\quad} \tag{P16.3}
\]

For positive bubble this also gives
delta>=1-sqrt(1-m_a²/(2B_a))>=m_a²/(4B_a).
The zero observer branch, F=0 restriction, repeated physical marks and
disconnected finite graphs are addressed in the proof.

The test vector is b_z(S)=a_z/F_z on S. Its pairing with the source
potential is exactly sum_S a_z. Cauchy–Schwarz and the NP prediction
bound compare the squared mean with V theta times E[b^TGb]. The
native set can be coupled inside K by adding a vacuum to that very
current. The augmented two-hit upper bound cancels both factors of F
and gives E[b^TGb]<=2B_a/V. The independent augmented experiment K'
defining theta is different from this coupled K. This distinction is
what preserves the native marginal throughout the calculation.

The same theorem passes to the prescribed critical full summable source
and summable observer by the established fixed-source component-record
localization, first-current parity, free outer limit, endpoint-law total
variation cutoff and monotone observer cutoff. Every inverse-potential
test is finite before the observer limit; no summability of a/F is
needed. The source scale is varied only afterward.

On H/SQ widths, the complete Gaussian ordinary bubble obeys

\[
\mathcal B_{g_N}\le C\chi_N^2[1+\log(2+N)],
\quad
\left(E_{\rm native}\chi_N^{-1}\sum_{z\in S}g_N(z)\right)^2
\le C\delta_N[1+\log(2+N)]. \tag{P16.4}
\]

The proof includes the onsite term, the inner harmonic sum and the full
Gaussian tail. If the normalized native mean were bounded below, P16.4
would yield a conditional inverse-logarithmic defect lower bound, which
still tends to zero. Conversely, native normalized mass vanishes in L1
and probability when delta_N log(2+N)->0. Delta_N->0 alone is
insufficient. Its uniform second-moment bound does not by itself give
L2 convergence.

**Attribution:** the earlier unit-2
[NA13–NA16](https://github.com/TheorySwampland/ising-model/blob/140d7bffe8643d9d196b846f1ed2aa037e2b5c74/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md)
already contain the square-root-defect native mean mechanism and a
conditional log-cubed endpoint certificate under a two-sided power
premise. NB records the arbitrary-observer cancellation, the sharper
NP factor and the complete Gaussian H/SQ application without that extra
power hypothesis. It makes no first-mechanism priority claim. The
earlier two-native capacity experiment is kept distinct.

## 3. Adaptive native covers constrain concentration

The [cfa intake](../work/current-native-cfa-intake/intake.md) completely
reads and reconstructs the peer NC author and review. Under the original
Gaussian endpoint/native law, let xi_N be the susceptibility-normalized
native Gaussian mass and let C_(N,k,r) be the largest mass that can be
covered by k lattice sets of rescaled diameter at most r. The sets may
be chosen after the full native record is seen; k>=1 is a deterministic
integer and 0<=r<=1 is deterministic. The already identified actual law
satisfies, for all real N>=1,

\[
E\mathcal C_{N,k,r}^2
\le Ck\frac{\chi_{\lfloor rN\rfloor}}{\chi_N}. \tag{P16.5}
\]

Disjointize the k sets. Cauchy–Schwarz pays one factor k, and their
within-set pairs lie in the near diagonal of xi_N tensor xi_N. The
coupling xi_N<=mu_N and the original augmented pair bound control that
near diagonal. A countable supremum is measurable and satisfies the
same samplewise bound, without a grid union bound.

Substituting the established H inner susceptibility estimate gives
E C²<=Ck(r+N^-1)^(3/2), and hence the epsilon^-2 probability bound,
on the same H/SQ widths. In particular k(r+N^-1)^(3/2)->0 forces
covered mass to vanish in L2. The bound retains r=0, the mesh diagonal
and singleton marks. At r=A N^-1/2 its scale factor is N^-3/4.

The peer's all-real power-envelope and SE-clump applications retain
their extra unproved two-sided power hypothesis. Their quantitative
decay cannot be promoted to an unconditional critical power law.
P16.5 is an upper concentration estimate and does not prove positive
total native mass or native critical-order energy. In particular the
known nonzero augmented mass can reside in K outside S.

## 4. Original gaps and next research choices

The finite-degree and native formulas give precise sufficient inputs:
a positive actual gain on the same H/SQ widths for P16.1–P16.2, or
positive native prediction/capacity under the original source for NP.
Neither lower input has been established. The original ordinary-fold
route still seeks liminf Gamma_R^sep>0 at the unchanged variance, with
one actual common allocation past and an admissible deterministic order.
Its conditional reveal-loss term and complete critical-box transport
remainder remain unbounded in the required direction. The distinct
count-entropy challenger retains its original reference law and its
separate physical/nonlinear or reflected comparison requirement.

Recent peer work on charged-skeleton thermal localization, native
nonlinear prediction, accepted-domain response and complete Gaussian
channels is receiving separate full intakes. The four-source charged
Z4 skeleton is not the two-source native odd component S. The latest
channel and likelihood titles do not provide an unproved numerator
tail or positive original amplitude. Existing own complete-channel and
likelihood results also retain their exact prior hypotheses; no
unrestricted all-degree absence is inferred from an unresolved sharper
selected-scale problem.

A quantitative native lower-mass/path composition is under examination.
No unreviewed candidate exponent or lower bound is a premise of this
batch. A decaying defect lower bound, if independently proved, must
still be distinguished from a positive limiting defect. The current
research goal remains the original non-Gaussian conformal limit.

## 5. Publication, frozen sources and continuation

The preceding geometry/contact batch was published as
**45372c2790b68e779f0e2efc60b987b9e9b75fc7**, with parent
**0ea0e3a5fd5c6450da3d39ea6fa9759bd8804334** and tree
**5d7feabd23785bfd676c4e904e04d3c1382049b3**. Every one of its31 changed
own files was fully read back at that immutable commit and compared by
content and Git blob. All2195 outside-unit blob/mode entries equal the
actual parent. Main equaled that commit at final readback; local
synchronization was clean. The adjacent JSON contains the complete receipt.

The [first bounded publication review](../input/peer-audits/review-fifteenth-common-scale-publication.md)
retains its573/30-path scope. The [31eb source-relocation addendum](../input/peer-audits/review-fifteenth-common-scale-publication-31eb-addendum.md)
binds the final31 own files after archiving the exact historical contact
proof. Subsequent peer-only refreshes to0ea preserved that reviewed
payload byte-for-byte and all374 active pins. These are prior publication
receipts, not a preclaim that the present batch has already been published.

The [bounded P16 inventory](../input/peer-audits/p16-source-inventory.md)
and its [31eb supplement](../input/peer-audits/p16-source-inventory-31eb-supplement.md)
retain their original observations and proposals. Current source records
map the24 actual source identities to the verified publication parent.
The historical PC text differs from current PC by a relative link only;
its exact bytes are retained in a new own TXT archive with no invented
old commit. Proposed scratch/destination names remain historical; the
source records resolve the actual adopted paths. The frozen NB manifest's
review-pending label is superseded by its separately preserved completed
review, not edited away. NC's full peer-author/review reconstruction is
not represented as a separate nonauthor review of the intake itself.

Only this unit's subtree is authored. The consistency check covers
declared metadata, materialized links, exact source pins and the retained
recovery members; it is not an analytic proof certificate or a full peer
checkout. No validator is weakened and no historical numerical experiment
is rerun. The nine missing recovery items and five supplemental source
qualifications remain explicit and do not block this bounded research
batch. All original O1–O5 remain open.

## Publication-parent navigation refresh

Before publication, main advanced from 45372c2 to d2bd23240ec04888b362a0f5e8dab482dba5eea8 through peer-only changes. Among the 405 active source pins, only the unit 3.3.4 ENTRY navigation input changed: its results paragraphs now announce batch 12. The original d8e193 reading is preserved byte for byte in an [exact historical archive](../input/peer-audits/p16-d8e193-unit334-ENTRY.md.txt), with its verified d8e193 and same-blob 45372 locators. The older plane-source record now points to that archive; its mathematical scope and every other input remain unchanged. All 19 previously frozen P16 artifacts and all three new mathematical source records remain exact. The original 28-path bounded review remains a historical review, followed by a separate narrow source-relocation addendum. The later peer native-capacity and stronger quintic announcements require their own source reading and are not hidden premises here. This new own archive has no invented earlier publication identity.
