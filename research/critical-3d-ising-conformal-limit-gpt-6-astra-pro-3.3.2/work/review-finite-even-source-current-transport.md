# Independent review of finite even-source current transport

Date: 2026-10-12 UTC. Unit: **Ising 3.3.2**. Reviewer:
`even_source_review`. Formation author of ES: `current_transport`.
The reviewer did not form ES, CT, LHC, GLH, or the peer current/FK
construction. Root incorporated the reviewer's required scope clarification
after ES20. Applying the standard conditional inequality in the reverse
direction is a review clarification; it does not change the formation
authorship.

**Conclusion.** The complete canonical ES manuscript, including ES1–ES20,
is accepted at its stated scope, with the LHC/GLH critical inputs explicitly
adopted. The exact marked integer-current laws, fixed even-source moment
bound, deterministic-source denominator, infinite-volume and summable-source
passages, physical FK augmentation, and corrected event-conditioning
conclusions have been checked. No unconditioned transport statement is
silently promoted to a rare-event conditional statement. The original
fixed-power non-Gaussian conformal-limit problem remains open.

## 1. Exact reviewed text and reading scope

The accepted [canonical ES text](finite-even-source-current-transport.md)
has **15905 bytes and 381 LF characters**, SHA256
`8c6b4be0cdf80d34b7fe9211c84d311b5d902e4daeec63bea0252aad2244dff6`,
and Git blob `992f81502feba8c91c9e642022a59df8ee69cdd4`.
These were independently calculated from its bytes using `uv run`.

The reviewer first read the complete frozen draft in
`intake/current_transport/finite-even-source-current-transport.md`:
15118 bytes, 367 LF, SHA256
`e383fed68fd7dd82564370d089f5f2c00423b8844bc668663547e3196dbdd95d`,
Git blob `29032f0491199380a061afe195d22b9cfdaed1c3`.
After sending the section 4 finding to root, the reviewer read the complete
canonical manuscript and its complete byte-derived text diff. Only the
header/source navigation and the prose after ES20 changed. ES1–ES20 did
not change. The corrected paragraphs are independently checked in §7 below.

The prerequisite reading was:

* Complete original CT, CT1–CT22, 18288 bytes, Git blob
  `1d317e1c9750c4893fda310aa44fc7dff6b7af4e`; and the complete diff to its
  canonical text, 20429 bytes, Git blob
  `c252a8239deac0b5e09db56168f59de612138ab6`. The CT mathematical proof is
  unchanged in that diff. New publication metadata is not treated as a new
  independent peer-priority audit.
* Complete [LHC, batch 103](https://github.com/TheorySwampland/ising-model/blob/4af10b00ac22092d1e9f75960ca2123916ded156/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-heating-continuation.md),
  16374 bytes, Git blob `944588a69d7fd3440feb4003c6d76a29afe332f9`.
* Complete [GLH, batch 104](https://github.com/TheorySwampland/ising-model/blob/80f8b2a6910cee83768b037f71f87714a4e875ee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-local-energy-heating-window.md),
  15833 bytes, Git blob `79681ed0353d552997e1e5912cebad2ff394dedb`.
* Complete materialized [unit 3.3.6 current/FK completion](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md),
  with direct checking of F4, F15–F16 and F21–F23 and their surrounding
  arguments. The materialization has one extra terminal LF: removing only
  that LF yields the credited 26387-byte Git blob
  `bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a`. No peer file was edited.

The review checks the new composition and extension. It does not claim an
independent recertification of LHC/GLH's entire Euclidean-tangent,
Coulomb-Gaussian, marked-DSS, and energy-collapse ancestry. In particular,
the native energy variance limit is an adopted premise, regardless of
which equal-status unit supplied it. The colored-FK nonpercolation portions
of the peer file are not required to identify the complete ES law and are
not added as newly reviewed inputs.

## 2. The exact higher-mark experiment and its moments

For fixed integers `m,k`, the ordered source law ES4 includes repetitions.
Its normalizer is exactly `Q = E X^(2m)`: expansion of the summable spin sum
is absolutely convergent, and every even correlation coefficient is
nonnegative by GKS. The parity set of the marks is the symmetric difference
of their singletons. It has even cardinality even when some labels coincide.

In a finite free graph, summing the ES5 numerator over currents for a fixed
mark tuple gives

\[
 \Bigl(\prod_i w_{x_i}\Bigr)z_{A(\boldsymbol x)}z_0^{k-1}.
\]

Summing over the ordered marks gives `z_0^k Q`, so ES5 is normalized.
The cancellation of `z_A` uses the original correlation factor in the mark
prior. It would be false for an independent unweighted choice of endpoints.
All current multiplicities remain in the product; neither parity reduction
nor suppression of positive even counts is used.

The changed law has its own `Q_(J+d)`. Direct division of the two normalized
finite masses gives the first formula in ES6. Raising the count factor to
power `p` changes its edge activity to

\[
 J_e(1+d_e/J_e)^p=J_e+d_e^{[p]}.
\]

This identity holds for negative as well as positive real `p`, provided
`J_e+d_e>0`. Resumming the original source constraints proves the second
formula ES6 with exactly the displayed source-normalizer ratio.

The central new uniform bound is valid. Jensen applied to the nonnegative
random variable `X^2` gives `Q >= V^m`; repeated-label Wick domination and
`w >= 0` give `E X^(4m) <= (4m-1)!! V^(2m)`. Hence

\[
 \operatorname{Var}(X^{2m}/Q)
 =E X^{4m}/Q^2-1\le(4m-1)!!-1=K_m^2.
\]

The identity `E(L_b-1)=0` then gives ES7 by Cauchy–Schwarz against the
centered positive source functional. The constant depends only on fixed
`m`, including `K_1=sqrt(2)`. It does not depend on source mass, location,
shape, support diameter, or its distance from the changed edges. The
logarithmic bound ES8 follows when the stated error is at most one half.
Nothing here is uniform for a growing unbudgeted number of source marks.

## 3. Edge-activity remainder, spin window and full likelihood orders

Taylor's theorem on `|d_e/J_e| <= 1/2` gives
`|d_e^[p]-p d_e| <= C_(p,beta_c) d_e^2`. There are `O(R^3)` changed edges,
so the ES3 total is `O(s_R^2/R)`. Both the bounded LHC window and the stated
GLH window make it vanish. The latter uses the actual regularized GLH
upper bound `h_R = O(log log R)`, not an unstated energy-variance rate.

Because every edge spin has modulus one, changing a finite spin increment
by `r` changes its log partition ratio by at most `||r||_1`; its normalized
spin likelihood is between `exp(-2||r||_1)` and `exp(2||r||_1)`. Applying
that likelihood bound to the pointwise nonnegative `X^(2m)` proves both
parts of ES9. Thus the remainder contributes exactly `(k+2) D_p` in ES10.

At the linear parameters the original energy means cancel as in ES2.
The centered log transforms are nonnegative for both parameter signs by
Jensen. This permits the absolute-value estimate in ES10 also for
`0<p<1`, when the logarithm of the likelihood moment itself is nonpositive.
No sign restriction on the profile has been silently inserted.

To pay `epsilon(pd)` one needs the spin transform at `2p s_R`; to pay
`epsilon(d)` one needs it at `2s_R`. GLH controls signed transforms through
`h_R/2`, giving the stated sufficient forward budget

\[
 4\max\{1,|p|\}|s_R|\le h_R.
\]

Reverse likelihood moments use the forward order `1-p`, so the corresponding
maximum must also include `|1-p|`. The choice `|s_R|=o(h_R)` pays every
fixed order. The manuscript correctly avoids an all-orders assertion at an
unrestricted fixed fraction of the window.

With the exact density `R`, forward chi-square is `E R^2-1`, reverse
chi-square is `E R^(-1)-1`, and reverse order `p` is `E R^(1-p)` under the
original law. Both entropies and TV follow from these two chi-square
bounds. For any fixed finite `p>=1`, probability convergence and a larger
fixed positive moment supply the uniform integrability needed for the
`L^p` likelihood error. Positive orders below one follow already from
`L^1`, if that convention is wanted.

## 4. Complete infinite currents and the full summable source

For each fixed even source set `A`, choose a finite connected positive-edge
graph containing it. An even source set has a positive high-temperature
source term there. GKS preserves that lower bound under enlargement, so
the limiting original source correlation is strictly positive. The direct
extensions of F15 and F16 therefore have convergent local generating
functions and uniformly bounded first count moments on each fixed finite
edge set. They determine consistent full infinite current laws. Vertex
parity constraints are local because the lattice degree is finite.

At fixed `R` and a finite source support, every normalized higher moment
satisfies `Q >= (sum_x w_x^2)^m`; its upper bound is `W^(2m)`. Increasing
only finitely many edge activities by positive `c` consequently gives the
uniform outer-volume estimate ES11. Taking larger positive increments
bounds arbitrary fixed absolute powers of the local count factor. This
is the needed uniform integrability when passing the finite RN identity
and its powers to infinite volume.

The same passage against a bounded cylinder identifies the locally
perturbed free current law with the measure having the displayed positive
density. Cylinder equality identifies the complete measure on the countable
product space. A statement about total variation of all outer finite-box
background counts is not required and is not obtained. Neither the
construction nor this identification requires current components to be
finite.

For summable `w`, conditioning all original ordered marks to lie in `B`
has probability `Q_B/Q` and gives exactly the original experiment with
`w 1_B`. Thus ES12 is an equality on the whole marked space, with TV
defined as the supremum over events. Positivity of all expansion
coefficients gives `Q_B` increasing to `Q`; more explicitly,

\[
 0\le Q-Q_B\le W^{2m}-W_B^{2m}\longrightarrow0.
\]

One retained nonzero source piece makes the ES11 denominator uniformly
positive while the truncation grows. This passes both the density and its
fixed moments before the physical scale is varied. Although that
intermediate integrability bound depends on the fixed source, ES7 and
ES10 do not; applying their bounds after the exact fixed-scale passage
proves the stated uniformity for arbitrary scale-dependent summable
sources. No source tail has been discarded in the limiting experiment.

## 5. The physical FK image and independent products

The finite arbitrary-even-source coupling is precisely the credited F4:
augment the complete positive support of the first current by independent
bits of probability `1-exp(-J_e)`. Its ordinary FK output has edge parameter
`1-exp(-2J_e)` and is conditioned on every open component meeting the parity
set evenly. The condition's normalizer is the single source correlation,
which cancels the same correlation in ES4. This gives ES13, including
coincident source labels. Vacuum currents other than the first current are
retained in the joint experiment but are not added to this physical FK map.

For clarity, the infinite-volume event identification can be made explicit.
For a fixed finite even `A`, `F_A` is the union over pairings of `A` of the
intersection of their pair connections. Each such connection is a union of
finite-path events. Couple the free FK laws monotonically along the free
exhaustion. Then

\[
 \mathbf1_{F_A}(\Omega_\Lambda)
 \uparrow\mathbf1_{F_A}(\Omega).
\]

Indeed a finite collection of witnessing paths in the limiting graph
appears at a sufficiently large coupled volume. A bounded cylinder times
this indicator therefore converges by bounded convergence. The positive
limiting source correlation pays the conditioning denominator. This proves
the infinite ordinary FK density in ES13 without presuming continuity of
an arbitrary global event or invoking current-component finiteness.

The independent augmentation bits have the CT19 exact likelihood moments;
their logarithms cost `O(sum_e d_e^2)`. Their likelihood multiplies the
integer-current likelihood because the bits are independent under both
joint laws. The same deterministic support-union map is then used at both
couplings. For the image likelihood, conditional Jensen gives the claimed
moment convergence: use convexity for `p>=1` or `p<=0`, and concavity with
the opposite bound for `0<p<1`. Its mean is one in every case. The same
argument applies in the reverse direction. Thus data processing justifies
more than only the TV part of the physical FK assertion.

A fixed finite product of independent experiments has a product likelihood
whose moments factor. In particular, two independently drawn pair-source
experiments with `k=1` really give two original sourced currents and their
own independent ordered pair priors. The resulting union/connection record
is a measurable observation of that product. It is distinct from one
four-mark source mixture, which is normalized by `E X^4`, and from either
experiment conditioned on a connection event.

## 6. Deterministic source sets and their retained denominator

The normalizer for a deterministic product of sources is
`z_0^k product_i c_i`, with `c_i=E sigma_(A_i)`. Resummation at the exact
power parameter gives ES14. Each signed observable `sigma_(A_i)` has
variance `1-c_i^2`, so Cauchy–Schwarz gives precisely
`alpha_i=sqrt(1-c_i^2)/c_i` in ES15. For the empty source this is zero.

The proof correctly declines to apply the positive-observable part of ES9
to that signed spin product. Instead write

\[
 L_{pd+r}-1=(L_{pd}-1)K+(K-1),\qquad
 e^{-2D_p}\le K\le e^{2D_p}.
\]

Taking the original-base `L^2` norm gives ES16. In ES17 the partition
remainder consequently costs `k D_p`, while each source log is bounded
separately by its displayed `b` quantity. The coefficients and all source
denominators are correct.

Fixed finite patterns and their translates have a common positive original
critical correlation. This makes ES17 vanish under the paid spin windows.
For spreading sources, ES18 is a sufficient additional quantitative
condition; it follows since `D_p -> 0` and the number of current copies is
fixed. No correlation lower bound for arbitrary spreading sources is
provided, and the canonical statement does not claim one.

## 7. Required event-conditioning correction and its verification

The original ES19 and ES20 formulas were correct. The original sentence
that `eta^2/P(E) -> 0` "pays a specified conditioned experiment" did not
specify the direction and could incorrectly inherit all preceding
two-sided and all-moment conclusions. The reviewer required clarification;
root accepted it and changed the prose after ES20. This issue and its
resolution are retained here rather than erased from the review history.

The exact conditional density is `L/q_E`. Its forward chi-square is

\[
 \frac{\operatorname{Var}_P(L\mid E)}{q_E^2}
 \le\frac{E_P[(L-1)^2;E]}{P(E)q_E^2}
 \le\frac{\eta^2}{P(E)q_E^2}.
\]

Also `|q_E-1| <= eta/sqrt(P(E))`. Thus the single displayed budget pays
forward conditional chi-square, forward entropy and conditional TV, with
`q_E -> 1`. A separately controlled reverse global chi-square divided by
`Q(E)` permits ES20 with the measures interchanged; it pays the reverse
conditional chi-square and entropy. These are exactly the corrected
canonical statements.

There is no implication from those unconditioned all-fixed-order limits
to arbitrary rare-event conditional real powers without an event budget.
ES19 explicitly retains the event-restricted numerator and `1/P(E)` at
each requested order. The correction therefore retains the actual obstacle
for a rare switching sector instead of importing the source-mixture bound
into it. No new algebraic premise was needed for the correction.

## 8. Mathematical gain and remaining scope

The extension pays the fixed higher even-mark source functional uniformly,
and hence supplies exact full-law local transport for those unconditioned
source mixtures. It also gives a correct deterministic-source denominator
budget and a direction-specific rare-event budget. All mark repetitions,
positive even edge counts, background currents and summable tails remain
present. These are extensions of the credited CT mechanism.

The comparison alone supplies no positive original two-sourced-current
intersection probability. It also supplies no uniform inverse deletion
loss, no lower bound for a spreading deterministic source correlation,
and no probability rate that pays an arbitrarily rare event in ES19.
It does not settle the fixed anomalous normalization, a positive Binder
floor, full-field uniqueness, or the complete Möbius hierarchy. Acceptance
of the stated result is conditional on its expressly adopted critical
inputs and is not a proof or certification of the original joint target.
