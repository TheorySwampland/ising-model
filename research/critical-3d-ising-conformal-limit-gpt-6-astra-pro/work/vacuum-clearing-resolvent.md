# Finite vacuum-clearing covariance and its backward resolvent

Research date: 2026-10-08. Unit: Ising 3.3.1. This finite reconstruction
and generalization concerns the O3 route; no complete original obligation
is discharged. A concurrent main refresh found that unit 2 had already
proved the same mixed-root identity and backward-ridge mechanism, with
stronger critical estimates. Section 9 records that discovery and exact
scope. The derivation here allows arbitrary nonnegative site rates,
possibly singular zero-extended covariances, and any valid fixed signed
envelope. It is accompanied by an
[independent review](review-vacuum-clearing-resolvent.md), a
[source record](../input/sources/vacuum-clearing-resolvent.json), and an
[exact finite checker](../checks/check_vacuum_clearing_resolvent.py).

## 1. Experiment and statement

Let H be a finite free zero-field Ising ferromagnet with finite
nonnegative couplings. No connectedness assumption is required. Fix a
finite observation set Pi contained in H and rates r_u>=0 on Pi. Extend
them by zero on H\Pi, and put A=diag(r_u). Let w>=0 be a fixed observing
source. Every remainder retains precisely these source coefficients.

Sample two independent full sourceless random currents on H. Independently
give each u in Pi a first-arrival exponential clock of rate r_u; a zero
rate means no arrival. At time t remove all complete current components
meeting a site whose clock has arrived. Let D_t be the induced remainder.
Equivalently reveal these components successively, skipping already
deleted roots. Complete-component factorization and exponential
memorylessness give, conditionally on the revealed history, a fresh
rooted two-vacuum deletion at each surviving u, at rate r_u. This is one
original double-vacuum record with independent marks, not a Q_w history.

For an induced set D, let C_D be its spin covariance, zero extended to the
original coordinate space R^H. Thus C_D is PSD, even if singular, and
GKS gives 0<=C_D(x,y)<=G_H(x,y) entrywise. Covariance differences between
nested remainders are entrywise nonnegative; they are NOT asserted PSD.
Write C_t=C_{D_t}, C_0=G_H and V_t=w^T C_t w.

For a PSD matrix C and s>=0 define without an inverse of C

    R_s(C)=C−s C A^(1/2)(I+s A^(1/2) C A^(1/2))^(−1)A^(1/2) C,
    q_s(C)=w^T R_s(C)w,
    h_s(C)=(I+s A C)^(−1)w.
                                                       (VR1)

The inverse in h exists: det(I+sAC)=det(I+s A^(1/2)CA^(1/2))>0.
R_s(C) is PSD, and R_0(C)=C. This is the Gaussian linear-resolvent
covariance of the original C, regardless of whether the Ising law is
Gaussian. For every real w, every finite T, and the actual clearing law,

    0 <= q_T(C_0)−E V_T.                                (VR2)

There is the exact nonnegative remainder formula (VR13) below. To obtain
an explicit upper bound, retain w>=0 and define

    r_* = max_{u in Pi} r_u,
    K = max_{u in Pi} sum_{v in Pi} G_H(u,v),
    F_* = max_{u in Pi} (G_H w)(u).

Empty maxima are zero. Suppose T r_* K<=1/2 and set the deterministic
nonnegative envelope

    W=w+2T r_* F_* 1_Pi.                                (VR3)

For fixed nonnegative W, use the mixed fourth response

    H_{W,D}(u,v)=−kappa_{4,D}(M_W,M_W,sigma_u,sigma_v),   (VR4)

with zero extension if u or v is absent. This is nonnegative. Then

    0 <= q_T(G_H)−E V_T
      <= (T^2/2) sum_{u,v in Pi} r_u r_v G_H(u,v) H_{W,H}(u,v).
                                                       (VR5)

All objects on the right are moments of the ORIGINAL graph and the
single fixed envelope W. For uniform rate a this is
(T^2 a^2/2) sum G_H H_W. If V_0>0, division by V_0 gives an original
variance-normalized excess bound. No estimate of this budget by the
original pure defect delta_w is included in this finite theorem.

More generally, (VR5) holds at ANY finite T whenever a fixed nonnegative
W is known to satisfy |h_s(C_D)|<=W for every actual induced remainder
D and every s in [0,T]. The small-time hypothesis above is one sufficient
way to construct that envelope; it is not used elsewhere in the proof.

## 2. Rooted mixed second-loss identity

In a fixed genuine remainder D and at a surviving root u, denote by
P_{u,D}=Q_{e_u,D} the complete u-component L in two sourceless currents.
The formal source pair is (u,u), and its deletion-source variance is one.
For an observing source w define, all within D,

    F_v=E[M_w sigma_v],  V=E M_w^2,
    Delta V=V−V_after,
    Delta F_v=F_v−F_after,v,
    g=G_D(u,v),  I_v=1_{v in L}.

The rooted replica identity is

    E_{P_u}(E_after exp(t M_w))^2
      =(E_D exp(t M_w))^2−(E_D[sigma_u exp(t M_w)])^2.
                                                       (VR6)

The quadratic coefficient, polarized in an arbitrary signed observing
source, gives the matrix rank-one identity

    E_{P_u}[C_D−C_{D\L}]=C_D e_u e_u^T C_D,
    E Delta V=F_u^2,  E Delta F_v=g F_u.                 (VR7)

The fourth coefficient gives, with D_w=−kappa_4(M_w) and
U_w(u)=−kappa_4(M_w,M_w,M_w,sigma_u),

    E D_{w,after}=D_w+6E(Delta V)^2−4F_u U_w(u).        (VR8)

These replica formulas are finite analytic identities and permit signed
observing sources; the deletion source remains e_u.

Apply (VR8) to w+t e_v and compare coefficients of t^2. Since
sigma_v^2=1 on surviving coordinates,

    [t^2]D_{w+t e_v}=12F_v^2,
    Delta V(w+t e_v)=Delta V+2t Delta F_v+t^2 I_v,
    F_u(w+t e_v)=F_u+t g,
    U_{w+t e_v}(u)=U_w(u)+3t H_{w,D}(u,v)+6t^2 F_v g+O(t^3).

Consequently

    12E F_after,v^2
     =12F_v^2+24E(Delta F_v)^2+12E[Delta V I_v]
        −24F_uF_vg−12g H_{w,D}(u,v).

On the other hand E F_after,v^2=F_v^2−2F_vgF_u+E(Delta F_v)^2
by (VR7). Cancellation proves the exact identity

    E(Delta F_v)^2+E[Delta V I_v]
        =G_D(u,v) H_{w,D}(u,v).                         (VR9)

For w>=0, GKS gives Delta V>=0, so

    E[( (C_D−C_after)w )_v^2]
        <=G_D(u,v)H_{w,D}(u,v).                         (VR10)

The factor is one, not two. For u=v, both terms on the left of (VR9)
are F_u^2 and H_{w,D}(u,u)=2F_u^2. Repeated source labels therefore agree
with the formula. If v is already absent, every term is zero. If the
observing source is extinct, every observing moment vanishes; P_u is
still defined and no observing-variance denominator is introduced.
For signed w, (VR9) still holds but (VR10) does not follow, because
Delta V is not known nonnegative.

## 3. Exact concave resolvent identity

For PSD matrices C,E, write B=E−C, without any order assumption on B.
Resolvent algebra gives

    q_s(E)−q_s(C)=h_s(C)^T B h_s(E),
    h_s(E)−h_s(C)=−s(I+s A E)^(−1)A B h_s(C).

Also (I+sAE)^(−1)A=A^(1/2)(I+s A^(1/2)EA^(1/2))^(−1)A^(1/2).
Thus the exact concave Bregman remainder is

    q_s(E)−q_s(C)−h_s(C)^T(E−C)h_s(C)
     =−s ||(I+s A^(1/2)EA^(1/2))^(−1/2)
                   A^(1/2)(E−C)h_s(C)||^2.             (VR11)

In particular the gradient in C is h_s(C)h_s(C)^T. Separately,

    partial_s q_s(C)=−h_s(C)^T C A C h_s(C).             (VR12)

These formulas hold at singular C and E and at s=0 by the displayed
definitions. They never require a Loewner order for a deletion jump.

## 4. Backward observable and its predictable generator

Fix T. At a pre-jump state D at time t, put s=T−t, C=C_D and
h=h_s(C). On a u-query let E=C_{D\L}. The deterministic time derivative
of q_{T−t}(C) is +h^T C A C h. The expected linear part of its jump is

    sum_u r_u E_{P_{u,D}}[h^T(E−C)h]=−h^T C A C h,

by (VR7); deleted roots have zero covariance columns and contribute zero.
These terms cancel exactly. The remaining generator is the negative
quantity from (VR11). Dynkin's identity therefore yields

    q_T(C_0)−E V_T
     =E integral_0^T (T−t) sum_{u in D_{t−} intersect Pi} r_u
        E_{P_{u,D_{t−}}} ||(I+(T−t)A^(1/2)C_after A^(1/2))^(−1/2)
                  A^(1/2)(C_after−C_{t−})h_{T−t}(C_{t−})||^2 dt.
                                                       (VR13)

The inner expectation is a conditional kernel expectation at the
predictable pre-jump state. In particular h is fixed while this kernel
is integrated. There are finitely many arrivals and finitely many
covariance states; all functions are bounded on [0,T]. No optional
stopping or uniform-integrability assumption is needed. Nonnegativity
gives (VR2), for signed as well as nonnegative w.

## 5. Signed resolvent coefficients and the fixed envelope

The vector h_s(C_D) need not be nonnegative. The proof does not assume
otherwise. Its difference from w is supported in Pi. For 0<=s<=T,
the Neumann series and entrywise covariance domination give

    |h_s(C_D)−w|_u
      <= s r_* F_* sum_{n>=0}(s r_* K)^n
      <=2T r_* F_* 1_{u in Pi}.
                                                       (VR14)

The Neumann series converges because T r_* K<=1/2. To see the precise
bound, (AC_D)w has each plane coordinate at most r_*F_* and has no
off-plane coordinate; every additional AC_D multiplies the plane
supremum norm by at most r_*K. Thus |h_s(C_D)|<=W in every state.

For a realized deletion, Delta C=C_D−C_after is entrywise nonnegative.
Consequently |Delta C h|<=Delta C W coordinatewise. Since the inverse
matrix in (VR13) is a PSD contraction, its integrand is at most

    (T−t) sum_{u,v in Pi} r_u r_v
       E_{P_{u,D}}[(Delta C W)_v^2]
     <=(T−t) sum_{u,v in Pi}r_u r_v G_D(u,v)H_{W,D}(u,v)
                                                       (VR15)

by (VR10). This is where the exact mixed identity removes the signed
resolvent problem without replacing the actual predictable h by a
claimed positive source.

## 6. Annealed mixed contraction and the constant one half

The inherited mixed component exchange, with observing sources
W,W,e_u,e_v and deletion source e_z, gives at every surviving query

    0<=E[H_{W,D_after}(u,v)|D]<=H_{W,D}(u,v).

It applies to disconnected remainders, repeated coordinates, deleted
coordinates, and an extinct observing source. Accordingly H_{W,D_t}(u,v)
is a nonnegative supermartingale in this genuine clearing filtration.
This is an annealed contraction, not deterministic domain monotonicity.
Since G_D(u,v)<=G_H(u,v) and H>=0, averaging (VR15) gives

    E[G_{D_t}(u,v)H_{W,D_t}(u,v)]
      <=G_H(u,v)H_{W,H}(u,v).

Integration of T−t from zero to T is T^2/2, proving exactly (VR5).
Zero rates, empty Pi, T=0, zero w, and source extinction cause no division
and agree with the formulas. For V_0-normalized statements assume V_0>0.

## 7. Exact finite posterior corollary

Independently across sites and independently of a spin configuration
sampled from the original Ising law, reveal each u in Pi with probability

    pi_u=1−exp(−T r_u).

The record contains the mask B and all revealed spins. Define its actual
posterior energy and its complete adaptive-mask linear energy by

    P_T=E[E(M_w | B,sigma_B)^2],
    L_adapt=sup score(L),  score(L)=2E[M_w L]−E L^2,

where L ranges over all predictors sum_{u in B}c_u(B)sigma_u. The mask is
finite, so this is an ordinary finite-dimensional conditional projection
supremum. Let L_fix be the same supremum restricted to deterministic
coefficients times the observed variables 1_{u in B}sigma_u. No mask
dependent coefficients are allowed in L_fix. The nested spaces give

    L_fix<=L_adapt<=P_T.                                (VR16)

Omit zero-probability coordinates. Since T and every rate are finite,
0<pi_u<1 at each remaining coordinate. The normalized record
Y_u=1_{u in B}sigma_u/pi_u is centered and has

    Cov(Y_u,Y_v)=G_H(u,v)+(pi_u^(−1)−1)1_{u=v},
    E[M_w Y_u]=(G_H w)(u).

Thus, writing S=diag(pi_u/(1−pi_u))=exp(TA)−I and using the resolvent
with precision S, direct finite linear regression gives

    L_fix=V_0−q_1^S(G_H)
         >=V_0−q_T^A(G_H)=:L_G.                         (VR17)

The superscript identifies the rate/precision matrix in (VR1). The
inequality follows from S>=TA in Loewner order and monotonicity of
Gaussian explained variance in its nonnegative precision. For example,
with covariance C its explained-variance matrix is
C^(1/2)[I−(I+C^(1/2)SC^(1/2))^(−1)]C^(1/2); matrix inverse reverses
Loewner order. No invertibility of C, S, or C restricted to Pi is needed.
The normal-equation inverse for the displayed Y variables is nonsingular
because their independent diagonal noise variances are strictly positive.

For w>=0, the actual Ising current-hit prediction inequality for each
deterministic B, followed by averaging over the independent mask, gives

    P_T<=H_clear:=V_0−E V_T.                            (VR18)

This uses the same terminal mask law as the clearing process. It does
not identify the posterior record with the current record. Combining
(VR2), (VR5), and (VR16)–(VR18) proves

    L_G<=L_fix<=L_adapt<=P_T<=H_clear,

    0<=P_T−L_adapt<=P_T−L_fix<=P_T−L_G
       <=H_clear−L_G=q_T^A(G_H)−E V_T
       <=(T^2/2)sum_{u,v}r_ur_vG_H(u,v)H_{W,H}(u,v).     (VR19)

Here W can be the small-time envelope (VR3), or any all-state envelope
specified after (VR5). The lower chain through P_T holds also for signed
targets. The upper comparison with H_clear is retained only for w>=0:
the inherited current-hit remainder is entrywise nonnegative, and is
not asserted PSD. If T=0 or every rate is zero, all explained variances
are zero. Every quantity in this corollary is a finite original-model
expectation; no continuum two-point hypothesis or likelihood limit is
used.

## 8. Inputs, provenance, and unresolved critical step

The following peer files were fetched at the common remote commit
`c43ae475f14f17af9cc6b4c0423f2657e66ce0ae`:

| File | Blob | Input actually used |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md | be85bd3cfddb178eba4159f32a548f4b1445fdb7 | Positive complete-component mixed exchange, Corollary 2 / (8a); its activity proof and this paragraph were read back |
| research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-variation.md | 35959933d88594eedba15bcfaa181e128930151d | Full file read; rooted replica (2), same-record filtration, mixed supermartingale method |
| research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Sections deriving (6)–(15), and complete clearing factorization (15b)–(15c), directly read for the actual positive-source posterior comparison; no new full historical audit claimed |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sparse-observation-equivalence.md | ce911f807040958e116d17113ce1d529c4325006 | Existing (SO9) fixed-coefficient erasure/Gaussian precision conversion, read for attribution; (VR17) reconstructs this elementary conversion and the additional precision ordering |

The algebra rederived here is the polarized identity (VR9), the exact
backward-resolvent cancellation, and the signed-envelope upper bound.
The posterior statement is a composition with the inherited current-hit
inequality and the existing erasure precision calculation; these two
inputs are not claimed as new discoveries.
The finite theorem does not use an unproved random-current FKG statement,
deterministic quartic domain monotonicity, or an inverse covariance matrix.

The quantity on the right of (VR5) involves W, including a possibly large
thin-plane source. It is not automatically bounded by the original
delta_w. The companion [selected-scale application](selected-plane-nonlinearity-bound.md)
supplies such an estimate on an unconditionally existing class of actual
critical scales, for every fixed bounded interval of observation
strength. That proof retains the original source, variance and free-state
limit order. A positive excess or another independent input is still
needed to establish non-Gaussianity. O1–O5 are not discharged by these
statements. No priority claim is made for elementary resolvent or
projection algebra.

## 9. Concurrent stronger result and retained role

The initial reconstruction used the c43ae475 snapshot in Section 8.
Before publication, main advanced through a merge to
713d2ff2239603eeda2f7e7d6db992c04ad1352b. Its unit-2
plane-clearing-covariance-flow.md has blob
66566341d21826c4fd66ad997d9620541afd47cc; its review has blob
e61c462c1b0d82d4e0e607a0d45693b395835cbc.

That manuscript's (3) is exactly (VR9). Its (51)–(52) use the full
post-jump inverse and the predictable pre-jump coefficients. The choice
of backward ridge in (58) is the same nonnegative error mechanism as
(VR11)–(VR13), written on the joint bulk/plane Schur complement. Its
(24)–(28) already give the actual posterior sandwich and its positive
cross-source consequence. A separate reader inspected the complete
current manuscript and review; the coordinator directly checked the
finite coefficient, posterior/limit sections and (51)–(73).

The peer's selected-scale estimate (59) is

    sup_(s<=T) (E ell_s−q_R(s))
      <= C[T^2 delta_R^(1/3)+T^4(1+T)^4 delta_R^(1/21)],

with a constant independent of T. It gives a growing window
T_R=o(delta_R^(−1/168)), as well as separate path and compensator
estimates. It is stronger on its actual selected critical class than
the conservative fixed-T modulus in our companion application.

Accordingly this batch retains an independent finite derivation, its
explicit nonuniform-rate/envelope form, and exact spin/full-current
calibration. It does not claim to have first closed the deterministic
resolvent or bounded-strength posterior gap. Continuation uses the
stronger peer theorem and targets the still-uncontrolled bulk
all-strength leakage or an independent positive excess.
