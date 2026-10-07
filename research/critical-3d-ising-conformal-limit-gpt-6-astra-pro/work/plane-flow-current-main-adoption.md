# Newly merged covariance-flow proof: overlap and adoption audit

Research date: 2026-10-08. Unit: Ising 3.3.1. Independent delegated read-through, with coordinator reconstruction of the key finite and asymptotic calculations. Initial fixed remote main:
`713d2ff2239603eeda2f7e7d6db992c04ad1352b`, tree
`9923d6c49d47557b2ee9ebc067d6fb7049e85b37`.

This refresh supersedes the earlier c43ae47 reading boundary for claims
about what other units have already proved. All peer retrievals were read-only through the GitHub connector. This adoption record changes only Ising 3.3.1. The read-through itself ran no numerical checker; the separately retained exact finite checker has its own scope.

## 1. Sources and reading scope

| File | Blob | Actual reading |
| --- | --- | --- |
| unit-2 msg/plane-clearing-covariance-flow.md | 66566341d21826c4fd66ad997d9620541afd47cc | FULL 1,193 lines, equations (1)–(73), all appended proofs and limit/scope paragraphs |
| unit-2 msg/plane-clearing-covariance-flow-review.md | e61c462c1b0d82d4e0e607a0d45693b395835cbc | FULL review, including every dated supplement and the final endpoint-exhaustion discussion |
| 3.3.3 work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | Sections 1–2 and Section 3 through SQ14 directly reread; remainder identified but not newly full-audited |
| unit-2 msg/endpoint-schur-corrector.md | 12f95767dd4b2a8f2e3b6719808085492b148764 | Positive-source angle section (23)–(25), directly read and independently derived from its two PSD bounds |
| unit-2 ENTRY.md | a1cbced8d807075742fc7687635cae64e345461c | General task/record instructions and navigation, not mathematical evidence |

Here unit-2 means `research/critical-3d-ising-conformal-limit-2` and 3.3.3
means `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`.
The Hardy bubble proof and upstream current-screen proof retain their
earlier audit status; this refresh does not relabel their citations as a
new full reconstruction. The main's positive-form algebra, rooted
identity, backward ridge and quantitative bounds were checked directly.

## 2. Decisive finding

The newly merged unit-2 proof has ALREADY CLOSED the covariance-flow and
fixed-strength posterior gap that our c43ae47 survey had still found
open. It is substantially stronger than our drafted fixed-T modulus on
its unconditional selected critical radii. Our unpublished root mixed
identity and backward-resolvent derivation overlap its formulas exactly.
The discrete slab comparison also already occurs there. These must now
be adopted/credited, not presented as missing or newly discovered in our
unit.

The remaining original problem is not closed: neither the new peer proof
nor our draft proves a positive excess over the complete linear benchmark,
full bulk saturation, or the non-Gaussian conformal field limit.

## 3. Exact overlap of the finite formulas

The peer's (1)–(2) are the full multivariate rooted replica coefficients.
Its (3) is exactly our VR9, including the coefficient one and the
nonnegative coordinate-deletion term:

    E_z(Delta F(y))^2 + E_z[Delta V 1_{y in C_z}]
      =G(y,z) D(w,w,e_y,e_z).

The proof retains formal repeated roots, absent coordinates and extinct
observing sources. For signed observing sources the equality survives,
but dropping the coordinate-deletion term is unavailable; this is also
explicitly recognized in its (50).

Its normalized variables are

    K_t=a G_{D_t,PiPi},  f_t=sqrt(a/V)F_{D_t}|Pi,
    v_t=V(D_t)/V,  ell_t=1−v_t.

The exact drifts (5) are dK=−K^2dt+dM, df=−Kfdt+dN,
dell=||f||^2dt+dm. The full-profile bracket (6) is our same mixed budget,
with one time integration rather than the backward remainder:

    E sum_{t<=T}||Delta f_t||^2
      <= (a^2 T/V) sum_{y,z in Pi}G_H(y,z)D_H(w,w,e_y,e_z).

Its (51)–(52) introduce the ridge beta_eta=(K+eta I)^−1 f and retain
the newly deleted coordinates in the compensated innovation. With
eta(t)=1/(T−t), eta'=eta^2 cancels the predictable drift. Formula (58) is

    E ell_T−q_R(T)
     =E sum_{0<t<T} zeta_t^T(K_t+(T−t)^−1 I)^−1 zeta_t >=0,
    zeta=Delta f−Delta K beta_{1/(T−t),t−}.

This is mathematically the same backward remainder as our VR13. Set
tau=T−t and use our signed source

    h=w−sqrt(aV) beta_{1/tau} on Pi, with h=w off Pi.

Then zeta=sqrt(a/V)(Delta C h)|Pi, while the post-query inverse equals
tau(I+tau a C_after,PiPi)^−1. Each peer jump cost is exactly our Bregman
jump remainder divided by V. The jump-sum and generator-integral forms
are related by the ordinary predictable compensator identity. Neither
proof uses current FKG or PSD order between realized covariance domains.

Our arbitrary nonnegative diagonal rates and the full PSD-matrix Bregman
presentation are a broader formulation than the peer's uniform plane
rate. They are not a separate discovery of the underlying cancellation.

The peer's (24)–(26) also already give the exact erasure posterior
sandwich, with b_t=(exp(at)−1)/a and q_R(b_t)>=q_R(t). Thus our posterior
lower is doubly inherited: the earlier SO9 regression conversion and the
new peer's already assembled current/posterior chain.

## 4. Actual selected-scale strength and quantitative rates

The peer uses the square-root-contact radii R=floor(n/16), h=q(n), for
which

    chi_R ~ R^3 h,  h>=cR^(−3/2),
    G(x)<=C h (R/(1+|x|))^(3/2)

on the required past-scale region. This is unconditional, not an
assumption rho>3/2. SQ5 is the earlier proven actual logarithmic bubble
lower bound. MMS implies

    B_R<=26 sum_{r<=R} F(r)^2/(r+1), F(r)=(r+1)^(3/2)q(r),

so limsup F>0. If F is unbounded, choose records. If F is bounded, choose
arbitrarily late F values above a fixed positive threshold; its finite
global supremum gives a common past-envelope constant. This yields SQ9
in both cases. The endpoint exponent 3/2 is therefore justified by the
stronger Hardy logarithmic bubble input, not by merely rho>=3/2.

The positive-form inequalities (4) are

    U(y,z)<=2F(y)F(z),
    U(y,z)^2<=2 U^(3)(z) F(y) G(y,z).

Together with compact-source U^(3)<=CD/R^3, near/far plane sums give
the full-profile bracket O(T delta^(1/3)), equation (10). The original
source-star lower bound delta>=ch>=cR^(−3/2) absorbs the lattice cutoff.

Its initial trace comparison (12) already uses the EXACT DISCRETE
slab average, the normal-translation L2 bound, positive sixth moments
and the fourth-defect source norm. This yields delta_plane<=Cdelta^(1/17),
with no field-law hypothesis. Thus this mechanism also overlaps our
draft's original slab argument.

Its later (53) improves the trace transfer to

    delta_plane <= C(delta epsilon^(−3)+epsilon^(1/2))
                <= Cdelta^(1/7).

The improvement is substantive and checked: bound only three slab source
slots by the maximum coefficient, retain the fourth slot's total mass,
and use the compact-response bound. Then use the positive-source angle
inequality delta_Y<=2delta_X+pi^2(1−E XY) for unit-variance positive
sources, rather than the weaker fourth-moment Lipschitz comparison.

For an independent check of that angle input, let EX^2=1, EXY=0 and
delta=(3−EX^4)/2. Ordinary covariance Cauchy gives
(EX^3Y)^2<=2(1−delta)EX^2Y^2, while fixed-positive-pair Hessian positivity
gives (EX^3Y)^2<=2delta(EY^2−EX^2Y^2). Combining them yields
(EX^3Y)^2<=2delta(1−delta)EY^2. Along a normalized positive-source path
delta'=−2EX^3X', hence the derivative bound (23) follows, and integration
along the positive great-circle path proves (24)–(25). No unsigned
fourth-tensor flattening is used.

All-state smoothing (54) uses positive integer matrix powers and Young:
||K_A^(5/2)||_{2->infty}<=C/R. Fractional powers enter only through PSD
spectral calculus, not entrywise comparison. Joint covariance positivity
gives ||K^(1/2)beta_eta||<=1, leading to

    ||beta_eta||_infty <= C/R (eta^−1+eta^−2+eta^−3).

The backward ridge then proves its (59):

    sup_{s<=T}(E ell_s−q_R(s))
      <=C[T^2 delta^(1/3)+T^4(1+T)^4 delta^(1/21)].

Constants are independent of T. Therefore at
T_R=delta^(−1/336), mean gap and each posterior error are O(delta^(1/42));
any T_R=o(delta^(−1/168)) is allowed. The separate deterministic-grid
argument gives a squared pathwise-supremum loss error O(delta^(1/63))
at that explicit horizon. Our fixed-T delta^(1/105)+N^(−1/25) conclusion
is weaker on the common actual selected sequence.

## 5. Further results that should be reused, with their exact limits

The peer additionally proves:

- All-strength convergence of the unweighted profile and prescribed
  tested covariance vectors, not operator-norm convergence.
- Global scalar clearing bracket <=(8/3)sqrt(delta), by mixed contraction
  and the same supermartingale layer-cake method used in our Q-source
  lifetime note. The experiments remain distinct.
- Exact unregularized Schur leakage (47), with the POST-query inverse
  and compensated innovation. The raw PRE-query inverse bracket has a
  positive lower bound (49), but does not bound that leakage.
- For every fixed plane coefficient b, (66) gives
  E integral_T^infty||K_t b||^2dt<=||b||^2/T.
- For the plane observing source p, the profile and bracket tail decay
  as C/(1+t)^2. Under the original plane-source pair-current law Q_g,
  (69) gives P(a M_Pi<=epsilon)<=e c_g epsilon/(1+c_g epsilon) and
  E(aM_Pi)^(-r)<=Gamma(1−r)c_g^r for 0<r<1. This is not a bulk-source
  law or a single-root vacuum law.
- A ridge tending to zero over the entire finite experiment can have
  total innovation O(delta^(1/168)), equation (72).

The last statement does not close the full-strength gap. Formula (73)
retains the nonnegative integrated random ridge drift; after subtracting
the original regularization bias, its difference is still uncontrolled.
The finite-horizon backward estimate grows with T and cannot simply be
sent to infinity. The original bulk profile has no established integrable
tail, and complete-plane regression coefficients are not uniformly
localized in one macroscopic patch or controlled on random remainders.

## 6. Verification verdict and integration recommendation

I found no blocking mathematical error in the directly checked main
formulas, constants, signed-source distinctions, or outer-limit order.
The whole manuscript and review were read; the longest historical
dependencies were not newly reconstructed in full. All spatial estimates
are applied in the original state and returned to eventual fixed-R
free-box tails by finite-moment convergence. Fixed chosen horizons/ridges
precede outer-volume exhaustion; the selected-radius limit comes later.

Treatment adopted for this publication batch:

1. Adopt and link these stronger peer results explicitly, including the
   later (53), (58)–(65), and (66)–(73) supplements.
2. Relabel our finite proof as an independently reconstructed general-rate
   formulation of the already published mixed identity/backward mechanism.
3. If retained, present our S_alpha / nonuniform bounded-rate theorem as
   a generalization under a weaker stated spatial input, not as closing
   an absent actual-model fixed-strength posterior gap.
4. Do not spend another batch merely optimizing fixed-strength powers.
   The live original-target question is bulk saturation/full Schur
   leakage or a positive fixed-strength excess, with the experiment and
   complete linear benchmark held fixed.

Neither this refresh nor the peer theorem solves O3 or the complete
original O1–O5 problem. It does materially change what is already proved
and what the next research batch should target.

## 7. Latest status and component-likelihood frontier, directly checked

The unit-2 status at the same pinned main has blob
`05bd2567b85adc780c5701331f27beabaeb87d9f`. Its late narrative points to
a further source-law transfer supplement, which was fetched and read
in full (main lines 805–939; review lines 221–260):

- `msg/plane-vacuum-clearing.md`, blob
  `f858933975587f6cb144c791107958c9fa82beb7`, equations (53)–(61).
- `msg/plane-vacuum-clearing-review.md`, blob
  `cec1d3abc5c4b4ddca5fba64c9b3373345f14598`.

These are unit-2 paths. The rest of the large main file was not newly
read in full in this refresh. I directly recomputed the new component
factorization, averaged transfer bound, path weights, incident-edge
count, and moment threshold.

For a finite component vertex set S, W_S(a,b) is the connected-spanning
two-current coefficient with sources (ab, empty), including marked
diagonal roots. Set A_uv(S)=sum u_a v_b W_S(a,b) and
A_p(S)=sum over ordered plane endpoints W_S(z,z'). Both component laws
have the common exterior factor Z_(H\S)^2/Z_H^2. Therefore, on positive
plane contact, the bulk submeasure has exact density

  L(S)=(V_p/C_uv) A_uv(S)/A_p(S)

relative to the original plane-pair law Q_p. In particular E_Qp L<=1;
this is not a conditional bulk law and leaves a separate zero-contact
mass. A positive-coupling spanning tree with even occupied edges ensures
A_p(S)>0 on every positive-contact bulk atom.

The unconditional plane-source tail already proved in flow (69) yields

  Q_uv(0<aM<=epsilon)
  <=E_Qp[L 1_(L>B)]+e c_p B epsilon,
  c_p=|Pi|/(a V_p).

For whole-plane bulk contact, a finite patch of radius LR contributes
only the additional C/L escape/zero-contact error and c_p<=C L^2.
Thus uniform integrability of L at every fixed L would suffice; a
uniform L^q moment for some q>1 is stronger and also sufficient.
Neither is established. This exact likelihood interface is already
written and must not be reintroduced as a new result.

The actual-model obstruction is also valid: a straight path of ell_R
edges joining opposite bulk source blocks and crossing the plane once
has W_S(0,0)=(sinh^2 beta_c)^ell_R and endpoint coefficient
(sinh beta_c cosh beta_c)^ell_R. Hence
L(S)>=c R^-2(coth beta_c)^ell_R. The component has positive limiting
mass, since its exterior partition ratio is at least
exp(-2 beta_c |E_inc(S)|), with |E_inc(S)|=5 ell_R+6. Consequently

  E_Qp L^q >= c_q R^(-2q-4)
    exp{ell_R[q log coth beta_c+2 log sinh beta_c-10 beta_c]},

which diverges for
q>(10 beta_c-2 log sinh beta_c)/log coth beta_c>2.
This disproves uniform pointwise domination and sufficiently high
moments, including on small-contact atoms. It does not disprove UI,
small moments above one, or a defect-sensitive averaged estimate.

The source-law frontier is therefore precise: establish an averaged
bound on this actual connected-support likelihood, or control the
bulk integrated ridge drift/leakage by a different method. An arbitrary
component-event factor cannot be inserted into an existing two-hit
identity to bypass the likelihood. Plane-source fractional reciprocal
moments by themselves do not imply its required integrability.


## 8. Later readback at 18cfbfb: mixed sources and every plane radius

Before publication, main advanced through four compatible peer commits to
`18cfbfb38e5737cf6ed73278376a59634ab1a7a2`. The flow manuscript now has
blob `b3a403900caa68a4424fabf44e63fd845711e4ca`, and its review has blob
`b5a6df5769d2d5f28f9fce9d93e171c84052cd82`. The preceding 713d2ff
manuscript and review are exact byte prefixes. Both readers read the
complete new (74)–(79) and their reviews. The coordinator separately
recomputed the covariance Cauchy bound, Mellin constant, cube-overlap
count, and enlarged-patch clock normalization.

For a positive bulk source u and a positive plane source g, the original
ordered mixed law Q_(u,g) includes an actual plane endpoint, including
the marked diagonal sector. With X=a M_Pi,
A_(u,g)=sqrt(V_u V_g)/C(u,g), and c_g=||g||_2^2/(a V_g), (74) proves

    E exp(-tX) <= min(1, A_(u,g) sqrt(c_g/(c_g+t))),
    E X^(-r) <= A_(u,g) c_g^r Gamma(1/2-r)/sqrt(pi),  0<r<1/2.

The selected bulk/plane source comparisons in (75) keep A bounded, so
this gives a uniform square-root lower tail for those actual mixed
laws. It does not give a uniform fixed individual bulk-endpoint bound.

The plane-only law is stronger and no longer needs selected radii.
The cube source W_R is a sum of 2R+1 identical-norm plane slices, while
its variance is at least (R+1)^3 chi_R by exact overlap counting.
Consequently (77) gives

    V_(p_R) >= (R+1)^3 chi_R/(2R+1)^2,
    c_(p_R)=|Pi_R|/(a_R V_(p_R)) <=16,
    a_R=(R+1)/chi_R.

Thus (78) proves E exp(-t a_R M)<=16/(16+t), the lower-tail bound
16 e epsilon/(1+16 epsilon), and reciprocal moments
16^r Gamma(1-r) for every r in (0,1), at every integer R>=1.
Translation invariance is used only after the fixed-radius free-box
limit. No tightness or reciprocal first-moment conclusion is inserted.

For S=ceil(LR), the old clock a_R is retained and (79) gives
c_(R,S)<=32 L. Therefore the cutoff term in the already published
bulk likelihood criterion improves from C L^2 B epsilon to
C L B epsilon. The C/L localization error keeps its selected bulk-scale
scope, and uniform integrability of the bulk support likelihood remains
unproved. Mixed laws and contact-size-biased laws are still different
from the original opposite-bulk-source law.

Exact current source pins, reading limits, and the stronger original
research frontier are recorded in the [source record](../input/sources/plane-flow-current-main-adoption.json)
and [continuation frontier](continuation-frontier-2026-10-08.md).
