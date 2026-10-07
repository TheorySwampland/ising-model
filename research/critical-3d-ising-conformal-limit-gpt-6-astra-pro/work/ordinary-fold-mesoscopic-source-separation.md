# Removing near source quadruples from the ordinary-fold certificate

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.
For the ordinary-fold connector certificate in the original critical
model, all coincident and sufficiently close source quadruples can
be removed with a quantitative error tending to zero. The separation
radius diverges in lattice units and is sublinear in the source scale.
The result holds at every sufficiently large real scale, with no
pure-power, selected-radius, or continuum-field hypothesis.

This is an additive reduction of the actual geometric amplitude
question. It does not prove that amplitude is positive, does not give
fixed macroscopic source separation, and does not identify the
connector certificate with the original fourth deficit.

## 1. The unchanged original certificate and its positive kernel

Retain the original state, profiles u_R<=w_R=u_R+v_R, variance V_R,
fixed bond-plane fold, symmetric free outer boxes Lambda_n, allocation
law pi_n and deterministic reveal orders eta from
[ordinary-fold-connector-defect-interface.md](ordinary-fold-connector-defect-interface.md).
In particular all profiles are fixed nonzero nonnegative compact
smooth functions sampled at scale R, and u_R lies in the folded
left half. The original quantities are

    V_R=E M_(w_R)^2,
    delta_R=-kappa_4(M_(w_R))/(2 V_R^2),
    Gamma_R=limsup_n max_eta I_(n,R,eta)/V_R^2,
    delta_R>=4 b_beta Gamma_R,

where beta=beta_c and b_beta>0 is OF4. Both the allocation law and
all source normalizers remain those of the ordinary model.

Expand the two source sums in the connector certificate. For four
formal vertices x_1,x_2,x_3,x_4 in the folded half-graph W_n define

    i_(n,eta)(x_1,x_2 | x_3,x_4)
      =sum_(pivots i) E_(pi_n)[
         E(C_i(A minus i;x_1,x_2) | F_(i,eta)^-)
         E(C_i(A^c minus i;x_3,x_4) | F_(i,eta)^-) ].       (MS1)

Every coefficient is nonnegative. The C_i and common reveal past
are exactly OF5–OF6; this expansion performs no averaging or change
of source law. Therefore

    I_(n,R,eta)=sum_(x_1,...,x_4)
       product_(j=1)^4 u_R(x_j)
                            i_(n,eta)(x_1,x_2|x_3,x_4).   (MS2)

The four sums are independent. Within each individual C_i, the two
source labels and its two neighbor connectors are required to be
distinct. Repeated labels across the two conditional factors are
allowed in MS1–MS2 and are included in the removal proved below.

Let K_(4,n)(x_1,x_2,x_3,x_4) denote minus the fourth spin cumulant
in the original free model on Lambda_n, with these vertices regarded
as original left-half lattice vertices. Apply the peer's six-partition
connector theorem to the four delta profiles f_j=1_{x_j}. For this
same deterministic reveal order it gives

    K_(4,n)(x_1,x_2,x_3,x_4)
       >=(4 b_beta/3) sum_(P subset {1,2,3,4}, |P|=2)
                                           I_(P|P^c).

Keep only P={1,2}, whose term is MS1. Thus

    0<=i_(n,eta)(x_1,x_2|x_3,x_4)
                  <=[3/(4 b_beta)] K_(4,n)(x_1,x_2,x_3,x_4).
                                                               (MS3)

This coefficient remains valid with coincident formal source labels.
There are six nonnegative partition terms; no equality of the
P|P^c and P^c|P terms is assumed. In particular, the positive boundary
rungs do not make the allocation law invariant under A↔A^c.

For every pairing ij|kl, finite four-point switching gives

    0<=K_(4,n)(x_1,x_2,x_3,x_4)
                      <=2 G_n(x_i,x_j)G_n(x_k,x_l).       (MS4)

Repeated parity sources retain their marked roots, so MS4 includes
all coincidences. The identity underlying MS4 is the physical
two-current meeting formula; no augmentation comparison or
random-current FKG is used.

## 2. Susceptibility and smooth-source variance at every large scale

All quantities in this section refer to the original infinite free
state. Set

    G(z)=E sigma_0 sigma_z,
    chi_r=sum_(z in Z^3, |z|_infinity<=r) G(z),   r>=0.    (MS5)

Real radii therefore use their integer part. Translation invariance,
G>=0 and positive definiteness suffice for the fixed-dilation and
variance comparisons below. They are not inferred from a selected
two-point envelope.

For integer m>=1 put Q_m={0,...,m-1}^3 and

    A_m=E (sum_(x in Q_m) sigma_x)^2
       =sum_z product_(j=1)^3 (m-|z_j|)_+ G(z).           (MS6)

Counting displacements and retaining |z|_infinity<=2m in A_(4m)
gives

    A_m<=m^3 chi_m,
    A_(4m)>=(2m)^3 chi_(2m).

Partition Q_(4m) into its 64 translates of Q_m. The L2 triangle
inequality and translation invariance give A_(4m)<=64^2 A_m,
without any independence assumption. Consequently

    chi_(2m)<=512 chi_m.                                (MS7)

Iteration and monotonicity imply chi_(cR)<=C_c chi_R for every
fixed c>=1 and sufficiently large real R. They also imply
chi_(cR)>=c'_c chi_R for every fixed c in (0,1), with integer
rounding absorbed in constants depending on c. For example use
floor(cR)>=cR/2 at large R and a fixed number of doublings to
reach ceil(R). These constants need not be sharp.

For every fixed nonzero nonnegative compact smooth profile f there
are constants 0<c_f<=C_f<infinity such that

    c_f R^3 chi_R <= V_(f,R):=E M_(f_R)^2
                                      <=C_f R^3 chi_R     (MS8)

for all sufficiently large real R. To prove the upper bound, the
support has at most C_f R^3 vertices, f is bounded, and all pair
displacements are at most a fixed multiple of R. Bound each row
sum by that multiple's susceptibility and use MS7.

For the lower bound, f>=a_f>0 on a fixed open cube. For large R
its scaled interior contains an integer translate of Q_m with
m comparable to R. Nonnegative correlations and translation
invariance give V_(f,R)>=a_f^2 A_m. In MS6 retain
|z|_infinity<=floor(m/2), where every displacement weight is at
least (m/2)^3. Then use MS7 to compare chi_floor(m/2) with chi_R.
This proves the lower bound with no spatial power hypothesis.

In particular MS8 applies to w and to u. Also V_(u,R)<=V_R because
0<=u_R<=w_R and G>=0. Neither MS7 nor MS8 is being applied to a
translated random remainder or to a fixed small free outer box.

## 3. Uniform near-pair error before any optimization or limit

For integer r>=1 define a near-source quadruple by

    E_r={min_(1<=i<j<=4) |x_i-x_j|_infinity<=r}.

Let I_(n,R,eta)^near(r) be the MS2 sum restricted to E_r, and let
I_(n,R,eta)^sep(r) be its complementary sum. Thus

    I_(n,R,eta)=I_(n,R,eta)^sep(r)+I_(n,R,eta)^near(r),

with both terms nonnegative. For one designated pair ij, MS3–MS4
and summation of the other two independent source coordinates give

    sum_(|x_i-x_j|_infinity<=r) product_j u_R(x_j) i_(n,eta)
      <=[3/(2b_beta)]
          [sum_(x,y; |x-y|_infinity<=r)u_R(x)u_R(y)G_n(x,y)]
          V_(Lambda_n)(u_R).                             (MS9)

Finite free-volume monotonicity gives G_n(x,y)<=G(y-x), and hence
V_(Lambda_n)(u_R)<=V_(u,R). Boundedness and compact support of u
give the original-state near-pair sum the upper bound

    sum_(x,y; |x-y|_infinity<=r)u_R(x)u_R(y)G(y-x)
                                      <=C_u R^3 chi_r.   (MS10)

Use the union bound over the six pairs, then V_(u,R)<=V_R and
the lower bound for V_R in MS8. There is a finite constant C,
depending only on beta and the fixed profiles, for which

    0<=I_(n,R,eta)^near(r)/V_R^2
                                      <=C chi_r/chi_R.   (MS11)

This bound is uniform in the outer box n once the source is
contained, and in every deterministic reveal order eta. In fact
the same upper bound holds for a truncated source in smaller boxes.
It uses the original infinite-state V_R in the denominator. One
may in particular take every integer 1<=r<=cR with c fixed; no
uniform finite-box version of MS8 is needed.

## 4. Optimization, outer limsup, and a diverging separation radius

Define the separated-source certificate using the same finite
optimization and free exhaustion as the original one:

    Gamma_R^sep(r)=limsup_(n->infinity)
                      max_eta I_(n,R,eta)^sep(r)/V_R^2.   (MS12)

The maximizing order for the separated sum may differ from that
for the full sum. Uniformity in MS11 nevertheless gives, for each n,

    0<=max_eta I_(n,R,eta)-max_eta I_(n,R,eta)^sep(r)
                                    <=C V_R^2 chi_r/chi_R.

Both sequences are bounded by the finite fourth-defect inequality.
Taking limsups therefore proves

    0<=Gamma_R-Gamma_R^sep(r)<=C chi_r/chi_R.              (MS13)

This uses neither a limiting allocation law nor an exchange of a
supremum with a limiting conditional expectation.

For the actual critical model, the inherited infrared bound and
critical susceptibility divergence give

    chi_r<=C_IR r^2   (r>=1),        chi_R->infinity.       (MS14)

For the latter one may use the established critical bubble divergence:
sum_(|z|<=R)G(z)^2 tends to infinity and G(z)^2<=G(z). No lower
susceptibility exponent is needed. Set deterministically

    r_R=max{1, floor[sqrt(chi_R)/log(2+chi_R)]}.           (MS15)

Then r_R tends to infinity. Moreover MS14 implies

    r_R/R ->0,
    chi_(r_R)/chi_R<=C/[log(2+chi_R)]^2                  (MS16)

for all sufficiently large real R. Indeed sqrt(chi_R)/R is bounded,
while log(2+chi_R) diverges; eventually the expression inside the
floor is at least two, and chi_(r_R)<=C_IR r_R^2.

Write Gamma_R^sep=Gamma_R^sep(r_R). The main conclusion is

    boxed: 0<=Gamma_R-Gamma_R^sep
                    <=C/[log(2+chi_R)]^2 ->0.            (MS17)

In particular, the two geometric certificates have identical liminf
and limsup as R tends to infinity, and the same vanishing branches.
A positive liminf for Gamma is equivalent to a positive liminf for
Gamma^sep. Their ratio need not tend to one when Gamma itself is
small; MS17 is an additive assertion only.

## 5. What has been removed, and what remains open

Every quadruple retained in Gamma_R^sep has four pairwise distinct
source coordinates with every lattice distance greater than r_R,
where r_R grows without bound. All within-factor and cross-factor
source collisions, and all closer pairs, have vanishing normalized
total contribution uniformly before choosing the reveal order.
The original source weights, four independent sums, common reveal
past, induced FK laws, and original variance are unchanged.

The cutoff is sublinear: r_R/R tends to zero. Thus the scaled source
points may still approach a proper partial diagonal. This proof does
not retain a fixed positive macroscopic separation epsilon R, nor
show that the certificate has positive mass there. An estimate of
chi_(epsilon R)/chi_R uniformly small as epsilon tends to zero,
or another argument, would be needed to extract that stronger
conclusion from MS13.

The four source endpoints in the explicit OF15 path witness are
separated by a fixed multiple of R, so that witness survives this
cutoff for all sufficiently large R. Its exponentially small lower
bound remains only a nonvacuity check; it does not approach a
positive normalized amplitude.

The already proved original-defect inequality still gives

    delta_R>=4b_beta Gamma_R>=4b_beta Gamma_R^sep.         (MS18)

No reverse bound by delta_R is obtained. The positive-amplitude
task may now be posed entirely on these separated four-source
connectors, but its positive answer remains unproved. All original
O1–O5 obligations retain their separate status.

## 6. Dependencies and independent proof boundary

The full ordinary-fold interface used here is the frozen author
manuscript ordinary-fold-connector-defect-interface.md, SHA256
99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da,
Git blob cf5f3169f76b13178e109013523be707ff3a531b. Its source and
review records preserve its separate peer adoption and original
normalization. It is not changed by this source restriction.

The coefficient MS3 is reconstructed directly from the defect
unit's full six-partition theorem (8),(14) at fixed commit
047b2744f581ba861fe41424c559588792a20d72:
research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-allocation.md,
blob 48198d0e86364ef8c23ef8ec5c84163752fdbd06. Delta profiles are
permitted by that finite theorem; no distinct-profile hypothesis
or allocation-complement symmetry is added.

The following own-unit inputs are pinned at
545da60a15bcc9aa5bd01447194c144b2afbd353, with paths relative to
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro:

- work/physical-iic-deficit-interface.md, blob
  4d2714ab3fabe34025249f972edcc2debc9e6768, PI9: the finite physical
  four-point switching identity including repeated formal marks.
  Its original ADC attribution and normalization were reopened;
  only its elementary probability upper bound is used in MS4.
- work/augmented-iic-infinite-overlap.md, blob
  220a6e7cd39fa3f1ea5c415f09727e11613ce8e4, Section 1: actual
  critical bubble divergence, attributed there to Duminil-Copin–Panis
  arXiv:2404.05700v2, Theorem 1.8. No IIC overlap statement is used.
- work/selected-bubble-source-scales.md, blob
  52a3cd27eddcf7fa424140b96cbca0f200cf78a4, Section 1: the inherited
  actual infrared bound, with its primary Duminil-Copin–Panis
  equation (1.6) attribution. Its selected-scale hypotheses are
  not imported into this proof.

The variance comparison MS6–MS8 is proved here from positivity,
translation invariance and the L2 triangle inequality. It is the
same elementary cube method used previously for the squared
covariance kernel, now applied to G itself. The four-point kernel
bound, source summation, uniform optimization error and deterministic
mesoscopic cutoff were rederived explicitly. No numerical test,
new primary infrared proof, or covariance power asymptotic is claimed.
