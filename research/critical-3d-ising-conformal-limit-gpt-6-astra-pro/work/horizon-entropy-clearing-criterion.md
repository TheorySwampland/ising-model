# Logarithmic support entropy at the proved clearing horizon

Research date: 2026-10-08. Unit: Ising 3.3.1. The exact support density,
plane-source contact estimate and growing clearing window are inherited
results, with immutable sources listed below. This note proves a
horizon-specific entropy criterion, supplies the full fixed enlarged-
patch extension of that window, and derives its reflected complete-
plane Schur consequence. The entropy premise itself is **unproved**
for the actual critical model. No original O1–O5 obligation is closed.

[Independent review](review-horizon-entropy-clearing-criterion.md) |
[Source record](../input/sources/horizon-entropy-clearing-criterion.json) |
[Actual straight-support budget](component-likelihood-low-moment-budget.md)

## 1. Original source, support law and statement

Work in the original infinite-volume critical free nearest-neighbor
zero-field Ising state on Z^3. Let u,v be fixed nonzero nonnegative
smooth profiles supported respectively in 3e_1+(-1,1)^3 and
-3e_1+(-1,1)^3. Set u_R(x)=u(x/R), v_R(x)=v(x/R), w_R=u_R+v_R.
Use the peer's selected square-root-contact radii and write

    C_R=E M_(u_R) M_(v_R),       V_R=E M_(w_R)^2,
    D_R=-kappa_4(M_(w_R)),       delta_R=D_R/(2V_R^2),
    a_R=(R+1)/chi_R,             chi_R=sum_(x in [-R,R]^3) G(x).
                                                               (HE1)

In particular C_R>0 and 0<delta_R<=1 at each sufficiently large
selected R. The source shapes, original state and normalization do
not change when the observing patch is enlarged or a component is
deleted.

Fix an integer L>=8 and put S=LR, Pi=Pi_S={0} times [-S,S]^2,
p=1_Pi and V_p=E M_p^2. Allowing an arbitrary fixed real L with
S=ceil(LR) only changes finite constants in the proofs below; the
integer version suffices for the final iterated limit.

Under Q_uv the ordered endpoint pair has probabilities
u_R(a)v_R(b)G(a,b)/C_R, followed by independent full currents with
source boundaries (ab, empty). Retain their complete positive-total-
current component C containing the marks. Q_p is the corresponding
ordered plane-pair law, including repeated marks and the sourceless
marked-root sector. Both are the prescribed free-exhaustion laws.

For a finite connected support S_0, use the internal connected-current
weights A_uv(S_0), A_p(S_0) of the companion note. On positive contact
the exact, unrenormalized density is

    L_(R,L)(S_0)=(V_p/C_R) A_uv(S_0)/A_p(S_0),
    Q_uv(dS_0, C meets Pi)=L_(R,L)(S_0) Q_p(dS_0),
    E_(Q_p)L_(R,L)=Q_uv(C meets Pi)<=1.
                                                               (HE2)

The exterior partition factor cancels in this ratio; it remains in
each of the two underlying component probabilities. Complete fixed-
source components are almost surely finite by the inherited free-
graph screen and infrared decay. Thus these are countable support
laws. Define

    X=a_R |C intersect Pi|,
    H_(R,L)=E_(Q_p)[L_(R,L) log_+ L_(R,L)] in [0,infinity].
                                                               (HE3)

The positive-contact submeasure has not been divided by its mass.
Use the convention 0 log_+0=0. All entropies below refer to the
projected complete support, not the parity-singular full-current law.

**The quantitative criterion.** For every t>0,

    E_(Q_uv) exp(-tX)
      <= C/L + 2 H_(R,L)/log(1+t/(32L))
                  +(1+t/(32L))^(-1/2).
                                                               (HE4)

Here C depends on the fixed source geometry but not R,L,t. An infinite
H gives the trivial extended inequality. Suppose on a selected branch
delta_R->0 that, for each fixed integer L>=8,

    H_(R,L)=o(log(1/delta_R)).                              (HE5)

At the already proved horizon T_R=delta_R^(-1/336), one then has

    limsup_R E C_after(T_R)(u_R,v_R)/C_R <= C/L,
    lim_(L->infinity) limsup_R
                  E C_after(T_R)(u_R,v_R)/C_R=0.
                                                               (HE6)

Every expectation of a cleared-domain covariance means its ordered
finite-free-box limit at fixed R,L,t. Section 3 proves the enlarged-
patch bound needed to use the same horizon in a reflected comparison.
If v is the reflection of u, Section 4 then gives, under (HE5),

    [C_R-||Proj_(complete plane-linear span) M_(u_R)||_2^2]
                                  /V_R ->0.               (HE7)

The statements (HE6)–(HE7) are conditional on (HE5). No estimate
proving (HE5) over all actual supports is supplied by this note or
the inspected peer inputs.

## 2. Exact entropy cutoff and order of limits

The original bulk localization theorem, plane-vacuum-clearing
(31)–(36), is uniform before averaging over these deterministic
endpoints. It gives Q_uv(X=0)<=C/L. The all-radius plane estimate
and its larger-patch comparison, covariance-flow (69), (77)–(79),
give with the unchanged a_R

    E_(Q_p) exp(-tX)<=c_(R,S)/(c_(R,S)+t),
    c_(R,S)=|Pi_S|/(a_R V_p)<=32L.                         (HE8)

Every Q_p record has a marked plane vertex, including a diagonal
source pair. Keep the bulk zero-contact term separately. For B>1,

    E_(Q_uv) exp(-tX)
      =Q_uv(X=0)+E_(Q_p)[L_(R,L) exp(-tX)]
      <=C/L + H_(R,L)/log B + B c_(R,S)/(c_(R,S)+t).

The high-density part uses L<=L log_+L/log B on {L>B}; the
remaining part uses L<=B. Taking B=sqrt(1+t/(32L)) and using the
monotonicity of c/(c+t) proves (HE4), including its factor two.

At fixed R,L,t the existing complete-record convergence passes the
finite clearing identity to

    E C_after(t)(u_R,v_R)/C_R=E_(Q_uv) exp(-tX).            (HE9)

We prove the entropy inequality directly for the resulting original
support laws. We assume no convergence of finite-box entropies and
no uniquely constructed infinite adaptive-domain clock. This is why
(HE3) is defined directly in the original infinite state.

At T_R=delta_R^(-1/336) and each fixed L,
log(1+T_R/(32L)) is asymptotic to log(1/delta_R)/336.
Under (HE5) the last two terms of (HE4) therefore tend to zero. This
proves (HE6). The order is always: free outer exhaustion at fixed
R,L,T_R; selected R limit at fixed L; only then L->infinity.
No L=L(R) or rate uniform in L is asserted.

The premise (HE5) is weaker than a uniform bound on H. It is not
logically comparable with uniform integrability of arbitrary density
families: UI can hold with infinite entropy, and sublogarithmic entropy
relative to a supplied horizon can allow escaping density mass. The
criterion addresses this growing horizon; it does not by itself
exclude a weak-limit zero atom at every fixed contact threshold.

## 3. The proved fixed enlarged-patch clearing window

We reconstruct the spatial extension of the existing covariance-flow
estimate (59). It is a theorem from the inspected inputs, not an
additional conjecture appended to (HE5). All spatial comparisons in
this section use the original translation-invariant state. Random
remainders enter only through finite identities and entrywise GKS.

### 3.1 Spatial envelopes beyond the original past cutoff

The selected radii have an integer n with 16R<=n<16(R+1). Put
h=G(ne_1). The square-root selector SQ11–SQ14 proves

    G(re_1)<=C h[(R+1)/(r+1)]^(3/2),  0<=r<=n,
    h>=c(R+1)^(-3/2),       chi_R comparable to (R+1)^3h.
                                                               (HE10)

For n<r<=B R at fixed B, axial monotonicity gives G(re_1)<=h.
The power ratio in (HE10) is bounded below in that range by a
positive B-dependent constant. Thus MMS extends its upper envelope
to all displacements needed in the enlarged patch, at cost C_L:

    G(x)<=C_L h R^(3/2)(1+|x|_infinity)^(-3/2),
    |nabla G(x)|<=C_L h R^(3/2)(1+|x|_infinity)^(-5/2),
                     |x|_infinity<=B_L R.                 (HE11)

The second line uses the inherited additive-gradient estimate at the
required comparison radii; beyond n the same axial monotonicity step
applies. Finitely many nearest sites are absorbed using hR^(3/2)>=c.
We do not assert that the selector itself supplies a past-scale bound
past n, or a power law on unbounded displacement ranges.

Two-dimensional shell counting now gives, for z in Pi and
R^(-1)<=rho<=1,

    sum_(y in Pi, |y-z|<=rho R) G(y,z)
                        <=C_L hR^2 rho^(1/2),
    sum_(y in Pi, |y-z|>rho R) G(y,z)^(3/2)
                        <=C_L h^(3/2)R^2 rho^(-1/4).
                                                               (HE12)

The first sum includes its diagonal. The second is the dyadic sum
of shell terms bounded by C_L h^(3/2)R^(9/4) r^(-1/4), from
r=rho R to O_L(R). Neither sum needs an infinite-range envelope.

### 3.2 Original bulk and enlarged plane response

Write D(f_1,f_2,f_3,f_4)=-kappa_4(M_(f_1),M_(f_2),M_(f_3),M_(f_4)).
For positive sources the tensor is nonnegative, and its fourth root
on the positive source cone has the already proved triangle/cover
bound. Set F_f(z)=E M_f sigma_z and U_f(z)=D(f,f,f,e_z).
The unchanged bulk source and the enlarged plane source satisfy

    C_R comparable to V_R comparable to R^6h,
    sup_(z in Pi) F_w(z)<=C_L R^3h,
    sup_(z in Pi) U_w(z)<=C_L D_R/R^3,
    cR^4h<=V_p<=C_LR^4h,
    sup_(z in Pi) F_p(z)<=C_LR^2h,
    sup_(z in Pi) U_p(z)<=C_L D(p,p,p,p)/R^2.
                                                               (HE13)

For the two bulk blocks, all pair distances for the lower covariance
comparisons have l1 length at most 12R<=n. MMS gives G>=h there,
and each fixed nonzero smooth profile has positive mass of order
R^3. The upper comparisons follow by summing (HE11).

For the plane variance lower bound, retain the old Pi_R inside Pi;
its two-point distances are inside the original selected cutoff. A
new covariance lower bound at distance LR is unnecessary. The plane
row sum and O_L(R^2) vertices give its upper bound.

For the bulk response, use visited-deletion-loss (16), whose stated
observation box may be any fixed bounded box. Its actual proof is
useful here: translate the four labels from each target z in Pi to
O(R^3) points in one fixed bulk cube. A single compact deterministic
positive envelope dominates every translated copy of the three bulk
source slots. Sum over those target points. A finite integer-
translation cover by a positive bump below the original fixed w
then bounds that envelope's fourth defect by C_L D_R. This gives
the R^(-3) response denominator using the original D_R.

The plane response uses the same argument with O(R^2) translations
inside the plane. A finite number, depending on L, of translates of
p covers the needed enlarged plane envelope. Its denominator is
R^2. In both arguments the positive fourth-root norm justifies the
cover comparison; no arbitrary coupling monotonicity of fourth
cumulants is imported.

Let delta_p=D(p,p,p,p)/(2V_p^2). The inherited finite inequality
delta_f>=V_f/(sum f)^2 passes to these finite original-state source
sums. Thus

    delta_R>=c h,             delta_p>=c_L h.              (HE14)

These scale-dependent bounds will absorb a lattice cutoff; they do
not give a positive scale-independent fourth defect.

### 3.3 Both normalized profile brackets

For a finite remainder A, use the original normalizers and set
K_A=a_R G_(A,Pi Pi),
f_A=sqrt(a_R/V_R) F_(w,A)|Pi,
f_A^p=sqrt(a_R/V_p) F_(p,A)|Pi. All matrices are zero extended.
For the rooted double-vacuum query process let Q_T^f and Q_T^(f^p)
denote the sums of squared Euclidean profile jumps up to T.
The finite mixed-root identity and annealed contraction give

    E Q_T^f <= (a_R^2 T/V_R)
          sum_(y,z in Pi) G(y,z) D(w,w,e_y,e_z).
                                                               (HE15)

This is the existing flow bracket argument with the enlarged finite
index set, using the unchanged w and a_R. Near the diagonal use
D(w,w,e_y,e_z)<=2F_w(y)F_w(z). Far from it use the established
fixed-pair positive-form inequality

    D(w,w,e_y,e_z)^2<=2 U_w(z) F_w(y) G(y,z).

With (HE12)–(HE13), a_R comparable to (R^2h)^(-1), and
D_R=2delta_R V_R^2, this yields

    E Q_T^f<=C_L T[rho^(1/2)+sqrt(delta_R)rho^(-1/4)].

Take rho=max(R^(-1),delta_R^(2/3)). Equations (HE10), (HE14)
absorb the microscopic alternative. Repeating the calculation for
p, with the R^(-2) compact-response denominator and V_p comparable_L
R^4h, gives

    E Q_T^f<=C_L T delta_R^(1/3),
    E Q_T^(f^p)<=C_L T delta_p^(1/3).                      (HE16)

The profile brackets are not assumed to be deterministic, and the
constants here do not depend on T.

### 3.4 Exact slab and positive-source angle

Normalize P=M_p/sqrt(V_p). For integer normal shifts |k|<=R,
expand E(P-tau_k P)^2 as a sum over plane pairs. Splitting transverse
displacements at |k|, use (HE11) near the diagonal and its additive
gradient beyond it. There are at most C_LR^2 pairs per displacement.
After division by V_p>=cR^4h,

    ||P-tau_k P||_2^2<=C_L (|k|/R)^(1/2).

Let S_epsilon=M_s be the exact uniform average of tau_k P over
|k|<=floor(epsilon R), 0<epsilon<=1. Then

    ||P-S_epsilon||_2<=C_L epsilon^(1/4),
    ||s||_infinity<=C/(epsilon R sqrt(V_p)),
    sum_x s_x<=C_L R^2/sqrt(V_p).

If epsilon R<1 the average is P and the coefficient upper bounds
remain valid. Take b to be the indicator of a bulk box of side
O_L(R) containing the slab. The bulk translation argument above
gives sup_x D(b,b,b,e_x)<=C_L D_R/R^3 on its support. Tensor
positivity therefore gives the sharper cubic height cost

    D(S_epsilon)<=||s||_infinity^3 sum_x s_x D(b,b,b,e_x)
          <=C_L D_R/(epsilon^3 R^4 V_p^2)
          <=C_L delta_R epsilon^(-3).                     (HE17)

For epsilon small enough in terms of L, normalize
Y=S_epsilon/||S_epsilon||_2, with ||S_epsilon||_2>=1/2. Then
1-E(PY)<=2||P-S_epsilon||_2^2<=C_L epsilon^(1/2).
Both P and Y have nonnegative source coefficients and unit variance.
The inspected positive-source angle theorem, endpoint-schur-corrector
(23)–(25), states delta_P<=2delta_Y+pi^2(1-E(PY)). It proves

    delta_p<=C_L[delta_R epsilon^(-3)+epsilon^(1/2)],
    delta_p<=C_L delta_R^(1/7) at epsilon=delta_R^(2/7).
                                                               (HE18)

Defects bounded away from zero are absorbed into C_L using delta_p<=1.
All translates and cover envelopes are compared in the original
state, before applying any random-domain statement.

### 3.5 Smoothing and the exact time polynomial

For every actual remainder, integer positive products of K_A are
dominated by convolutions of the two-dimensional kernel

    k_(R,L)(z)=C_L R^(-1/2)(1+|z|)^(-3/2)
                                      1_(|z|<=B_LR).

The counting-measure shell sum gives ||k_(R,L)||_(5/4)<=C_LR^(-2/5),
including its onsite term. Five-fold Young and PSD spectral calculus
give

    ||K_A^(5/2)||_(2 to infinity)^2
        =max_z (K_A^5)_(zz)<=C_L/R^2.                      (HE19)

Only integer products use entrywise positivity; no positivity of a
fractional matrix power is asserted. Also
||K_A||_(infinity to infinity)<=C_L and ||f_A||_infinity<=C_L/R.
For beta_eta=(K_A+eta I)^(-1)f_A, block covariance positivity gives
||K_A^(1/2)beta_eta||_2<=1. Hence
||K_A^3 beta_eta||_infinity<=C_L/R. The exact expansion

    beta_eta=eta^(-1)f_A-eta^(-2)K_A f_A
             +eta^(-3)K_A^2 f_A-eta^(-3)K_A^3 beta_eta

proves, for every eta>0,

    ||beta_eta||_infinity
        <=C_L R^(-1)(eta^(-1)+eta^(-2)+eta^(-3)).           (HE20)

Let ell_t(w)=1-V_after(t)(w)/V_R. The Gaussian covariance benchmark
on this same patch and rate is

    q_(R,L)(t)=t f_0^T(I+tK_0)^(-1)f_0,     q_(R,L)(0)=0.

For a fixed deterministic terminal T, use the adapted ridge
eta(t)=(T-t)^(-1). The exact finite backward identity, covariance-flow
(58), represents E ell_T-q_(R,L)(T) as a sum of nonnegative squared
profile/matrix innovations with the **post-query** ridge inverse.
That inverse has norm at most T-t. By (HE20) the predictable
regression coefficient has supremum norm at most
C_L (T-t)(1+T-t)^2/R. The pathwise jump comparison

    ||Delta K b||_2<= (B/R)||(-Delta K)p||_2
                   <=C_L B ||Delta f^p||_2,
                           ||b||_infinity<=B/R,

uses only entrywise nonpositivity of Delta K and a_R V_p<=C_LR^2;
it also applies to predictable b. Applying (HE16), then (HE18),
to the exact identity yields

    0<=sup_(0<=s<=T)[E ell_s(w)-q_(R,L)(s)]
      <=C_L[T^2 delta_R^(1/3)
                      +T^4(1+T)^4 delta_R^(1/21)].        (HE21)

The supremum is outside the expectation. The constant is independent
of T and R for each fixed L. At T_R=delta_R^(-1/336), its two powers
are at most C_L delta_R^(55/168) and C_L delta_R^(1/42), so

    sup_(0<=s<=T_R)[E ell_s(w)-q_(R,L)(s)]
                         <=C_L delta_R^(1/42).            (HE22)

At each fixed R,L,T_R, all sources and plane coordinates are finite.
Take genuine free outer boxes first. Original finite-source moments
and the deterministic covariance benchmarks converge; the finite
identities and bounds pass with their existing complete-record
limits. A sufficiently late volume threshold may depend on R,L,T_R.
This supplies the claimed fixed-L extension with unchanged time
powers. It supplies no bound uniform in L and no L=L(R) choice.

## 4. Reflected complete-plane Schur comparison

Assume now v_R=theta u_R for reflection across x_1=0. In the original
spin L2 space let P_plane be the closed linear span of all plane
spins, let g_R=Proj_(P_plane) M_(u_R), and put

    Phi_R=||g_R||_2^2,       N_R=C_R-Phi_R.

Reflection fixes every element of P_plane, so M_(v_R) has the same
projection g_R. For finite plane-linear g_n->g_R, reflection
positivity applied to M_(u_R)-g_n gives

    0<=lim_n E[theta(M_(u_R)-g_n)(M_(u_R)-g_n)]
      =C_R-Phi_R=N_R.                                    (HE23)

Use the ordinary L2 limit to pass all terms. No product of infinite
half-space conditional Gibbs laws is assumed.

Consider the actual independent erasure mask at time t on Pi, with
reveal probabilities 1-exp(-a_R t). Let P_t(u,v) denote full
posterior cross prediction from the mask and revealed spins, and
Q_t(u,v) the cross energy of their best deterministic-coefficient
linear prediction from the masked spins B_z sigma_z. The record
is fixed by reflection. Its two bulk conditional means coincide,
as do its two masked-linear projections. Therefore

    P_t(u,v)-Q_t(u,v)=[P_t(w,w)-Q_t(w,w)]/4>=0.

Moreover Q_t(u,v)<=Phi_R. For any deterministic-coefficient masked
linear variable Y, its expectation conditional on all spins is a
finite plane-linear sum, since the mask is independent. Thus
M_(u_R)-g_R is orthogonal to every Y on the product probability
space. Its masked projection is zero; the masked projection of
M_(u_R) is that of g_R, whose norm is at most ||g_R||_2.

Let H_t denote the existing current-hit prediction. Its correction
S_t=H_t-P_t has nonnegative entries for positive sources. In
particular 2S_t(u,v)<=S_t(w,w); no PSD assertion about this
entrywise correction is needed. The exact cross clearing identity
is C_R-H_t(u,v)=E C_after(t)(u_R,v_R). Combining the preceding
facts gives

    0<=N_R
      <=E C_after(t)(u_R,v_R)+H_t(u,v)-Q_t(u,v)
      = E C_after(t)(u_R,v_R)+S_t(u,v)
                         +[P_t(w,w)-Q_t(w,w)]/4
      <=E C_after(t)(u_R,v_R)+[H_t(w,w)-Q_t(w,w)]/2.

The final relaxation retains P_t(w,w)-Q_t(w,w)>=0. The exact
finite erasure regression bound gives Q_t(w,w)/V_R>=q_(R,L)(t),
whereas H_t(w,w)/V_R=E ell_t(w). Hence

    0<=N_R/V_R<=E C_after(t)(u_R,v_R)/V_R
                      +[E ell_t(w)-q_(R,L)(t)]/2.         (HE24)

Finite record identities first pass at fixed R,L,t. Reflection
positivity can first be taken in symmetric boxes and then in the
same original state. The complete plane-linear projection in
(HE23) is defined directly in that state.

At T_R, (HE6), (HE22), (HE24), and C_R/V_R<=1/2 imply, for
each fixed L,

    limsup_R N_R/V_R<=C'/L.

The quantity on the left is independent of L. Sending L to infinity
after this limsup proves (HE7), conditional only on (HE5) in addition
to the stated original-model and selected-branch hypotheses.

## 5. Exact sources, attribution and remaining question

The primary current, reflection-positivity, MMS, sliding-infrared,
additive-gradient and positive fourth-root inputs retain their
previous own-unit source audits. The endpoint 3/2 selector uses
the peer's stronger logarithmic bubble/finite Hardy proof; ordinary
bubble divergence alone is not substituted for that proof.

The following inspected proof bytes are unchanged from the read
checkpoint 18cfbfb38e5737cf6ed73278376a59634ab1a7a2 to preceding
publication ae26f4c77c1d839bff038e51c36c5a00fc282030:

| Input | Git blob | Locations used |
|---|---|---|
| Unit 2, plane-vacuum-clearing.md | f858933975587f6cb144c791107958c9fa82beb7 | (31)–(36) bulk localization; (46) original smooth-source geometry; (53)–(61) exact support law and scope |
| Unit 2, plane-clearing-covariance-flow.md | b3a403900caa68a4424fabf44e63fd845711e4ca | (1)–(15) rooted/profile inputs; (24)–(29) posterior and passage; (51)–(61) adapted ridge; (69), (77)–(79) plane tail and patch constant |
| Unit 3.3.3, square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | SQ5–SQ15 selector, normalizers, and stated Hardy dependency |
| Unit 2, visited-deletion-loss.md | 5643076271f091a8193151ca2ae1a05f827703af | Complete compact-source response proof (16) |
| Unit 2, endpoint-schur-corrector.md | 12f95767dd4b2a8f2e3b6719808085492b148764 | Positive block (6)–(8) and positive-source angle (23)–(25) |

The exact cutoff, horizon-specific formulation and reflected
comparison are deductions written here. The proof in Section 3
reconstructs the peer's mechanism on a fixed enlarged patch and
credits its exponents, rather than claiming a new better physical
rate. Its purpose is to remove an unnecessary extra hypothesis from
the entropy criterion. Independent review binds the final file bytes.

The companion straight-support theorem controls an actual entire
subfamily, including second moments and entropy; it also refutes
a graph-universal full-current entropy shortcut and gives the exact
tree multiport comparison. None of these statements bounds (HE3)
over all supports. Establishing (HE5), or a different averaged
estimate strong enough at T_R, remains the next original-source
question. Even its conditional Schur consequence is not by itself
non-Gaussianity, a full all-strength environment law, fixed-power
normalization, or a non-Gaussian conformal scaling limit.
