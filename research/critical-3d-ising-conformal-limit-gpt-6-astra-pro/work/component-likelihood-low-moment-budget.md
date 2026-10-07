# A low-moment budget for straight critical supports and tree source transfer

Research date: 2026-10-08. Unit: Ising 3.3.1. This note continues the
original bulk-source contact-transfer question after the clearing
resolvent publication. It proves a bound for an entire specified family
of actual critical component supports, and two finite source-transfer
statements. It does not prove uniform integrability over all supports
or a positive critical fourth defect.

[Independent review](review-component-likelihood-low-moment-budget.md) |
[Source record](../input/sources/component-likelihood-low-moment-budget.json) |
[Entropy/time-window criterion](horizon-entropy-clearing-criterion.md)

## 1. Exact measure and normalization

All current supports are complete positive-total-current components.
The finite graph has free boundary, zero field and nonnegative pair
couplings. Write Z_H for its sourceless-current partition sum, equal to
the spin partition sum divided by 2 to the number of vertices. For a
connected induced vertex set S and marked a,b in S, let W_S(a,b) be the
weight of two internal full currents with sources (ab, empty), whose
total support is connected and spans S. At a=b the source boundary is
empty but the root remains marked. The singleton empty-edge case has
weight one.

For nonnegative sources u,v and a queried set Pi, put p=1_Pi and

    A_uv(S)=sum_(a,b in S) u_a v_b W_S(a,b),
    A_p(S)=sum_(z,z' in S intersect Pi) W_S(z,z'),
    C_uv=E M_u M_v>0,     V_p=E M_p^2>0.

The original source-pair law chooses ordered endpoints with weights
u_a v_b G_H(a,b)/C_uv and then independent sourced-plus-vacuum currents.
Both component probabilities retain the same exterior factor:

    Q_uv(C=S)=A_uv(S) Z_(H minus S)^2/(C_uv Z_H^2),
    Q_p(C=S)=A_p(S) Z_(H minus S)^2/(V_p Z_H^2).
                                                               (LM1)

Consequently on positive plane contact the bulk submeasure has density

    L_uv(S)=(V_p/C_uv) A_uv(S)/A_p(S),
    Q_uv(dS, C meets Pi)=L_uv(S) Q_p(dS),
    E_(Q_p)L_uv=Q_uv(C meets Pi)<=1.                           (LM2)

It is not renormalized by the positive-contact probability. These
identities are the already published peer component-likelihood theorem;
the exact source pins and reading scope are recorded in Section 6.

## 2. A real finite graph rules out a universal entropy channel

Take a path of ell edges with fixed coupling beta>0. Let u and v be
unit sources at its opposite endpoints, and let p be one marked
interior vertex. Write t=tanh(beta), r=t^(-1). The sourced current is
odd on every edge, so Q_uv(C=H)=1. Under Q_p both currents are
sourceless. On a tree their occupations are even independently between
edges; the occupied-union probability on each edge is

    (cosh(beta)^2-1)/cosh(beta)^2=t^2.

The complete root component is the whole path precisely when all its
edges are present. Thus

    Q_p(C=H)=t^(2ell),   L_uv(H)=t^(-2ell),
    L_uv(S)=0 for S different from H,
    E_(Q_p)[L_uv log L_uv]=2ell log r,
    E_(Q_p)L_uv^q=r^(2(q-1)ell),                    q>1.      (LM3)

The factor in (LM1) is retained: for S=H its numerator is one, while
its normalized exterior factor is Z_H^(-2), not one.

Before the component projection, the two full-current laws are mutually
singular because their first-current parity boundaries differ. The
total current also reveals that boundary. Their input relative entropy
is infinite, so data processing supplies no finite upper bound for the
component likelihood. Formula (LM3) shows that the projected entropy
itself has no universal graph-independent constant bound.

Both source laws nevertheless have exactly one queried contact. This
separates a good contact tail from a bound on support likelihood. It
does not refute an entropy bound for the prescribed full critical
cubic model with its macroscopic source normalizers.

## 3. Exact tree port comparison, including ordered repeated endpoints

On a finite tree S with strictly positive edge couplings beta_e, define

    W_0=product_(e in S) sinh(beta_e)^2,
    d(a,b)=sum_(e in the a-b path) log coth(beta_e).

Tree parity gives the exact formula

    W_S(a,b)=W_0 exp(d(a,b)).                                (LM4)

Indeed each edge on the marked path has odd/even weight
sinh(beta_e)cosh(beta_e); every other edge has occupied even/even
weight sinh(beta_e)^2. This includes the marked diagonal a=b and
nonuniform couplings.

If z separates a from b, (LM4) gives W_ab W_zz=W_az W_zb. The same
single-articulation identity follows by factoring connected records
over its branches, with the first-current parities cancelling at the
shared vertex and the vacuum parity remaining empty. A factor-one
extension after averaging over several ports is false: on a uniform
path take a=0,z=d,z'=2d,b=3d and Pi={z,z'}. Then

    A_uv/W_0=r^(3d),       A_p/W_0=2(1+r^d),
    A_up/W_0=A_vp/W_0=r^d+r^(2d),
    (A_uv A_p)/(A_up A_vp)=2r^d/(1+r^d) ->2.                 (LM5)

A sharp factor two does hold on every tree. The weighted tree
four-point property says that the largest of
d(a,b)+d(z,z'), d(a,z)+d(b,z'), d(a,z')+d(b,z) is attained at least
twice. For completeness, remove the minimal subtree connecting the
four marks and suppress its degree-two vertices. Each terminal branch
contributes equally to all three sums, and its possible central edge
contributes either zero to one sum and twice its length to the other
two, or zero to all if it has length zero. This proves the property,
including coincident marks. Exponentiation gives

    W_ab W_zz' <= W_az W_bz' + W_az' W_bz.

Sum over every ordered nonnegative source and plane pair to obtain

    A_uv(S) A_p(S) <=2 A_up(S) A_vp(S).                     (LM6)

When C_up,C_vp>0, its density form is

    L_uv(S) <=2 [C_up C_vp/(C_uv V_p)] L_up(S)L_vp(S).       (LM7)

If a mixed normalizer is zero, retain (LM6); do not define a zero-
denominator likelihood. The constant two is sharp by (LM5).

No cyclic-support extension of (LM6) is proved here. Atomwise
covariance Cauchy–Schwarz is unavailable: even the two-vertex endpoint
matrix is W_0 times [[1,r],[r,1]], which has a negative eigenvalue.
Moreover, mixed-source contact tails do not bound the likelihood
product in (LM7). The inequality does not close bulk transfer.

## 4. An entire straight-support family in the actual critical model

Now use the original infinite-volume critical free state on Z^3 and
the peer's unconditional selected square-root-contact radii R. Write
h_R=G(n_R e_1), with n_R comparable to R as in that construction.
Fix nonzero nonnegative smooth profiles u,v supported respectively in
3e_1+[-1,1]^3 and -3e_1+[-1,1]^3, and set
u_R(x)=u(x/R), v_R(x)=v(x/R). Thus the two unchanged source blocks
are separated from the plane x_1=0 by at least 2R.
Take p=1_(Pi_ceil(LR)), keep L fixed, and retain the original clock
normalization a_R=(R+1)/chi_R. The inspected spatial input gives

    C_uv >= c R^6 h_R,   h_R>=c R^(-3/2),
    V_p/C_uv <= C_L R^(-2).                                (LM8)

The same comparisons hold in each fixed R's sufficiently late free
outer-box tail. They are not asserted in every smaller box. If a
source vanishes on a particular support, that support contributes
zero to the bulk likelihood.

Fix K and L>=K. Let T_(R,K) be all induced axis-normal straight path
vertex sets S inside [-KR,KR]^3 which meet the supports of both u_R
and v_R. Each has one plane vertex, all of its internal edges are
parallel to e_1, and

    cR<=ell(S)<=C_K R,        |T_(R,K)|<=C_K R^4.             (LM9)

The count uses two transverse integer coordinates and the two interval
endpoints. The lower length bound uses the actual separation of the
two source blocks. Every such S is a possible full component record
in the critical lattice; only its internal induced graph is a tree.

Put t=tanh(beta_c) in (0,1), r=t^(-1). If the interval endpoints are
A<B, then ell=B-A. Opposite support positions give the sharper
geometric-sum bound

    A_uv(S)/W_0
      = (sum_a u_a r^a)(sum_b v_b r^(-b))
      <= ||u||_infinity ||v||_infinity
                        r^(B-A)/(1-r^(-1))^2.
                                                               (LM10)

The indices a,b are their first coordinates on this fixed line, with
u on the positive side. Thus this bound has no extra R^2 factor.
Since S has one queried plane vertex, A_p(S)=W_0. Equations (LM2),
(LM8) and (LM10) give

    L_uv(S)<=C_L R^(-2)r^ell.                              (LM11)

An additional boundary factor is available in the partition function.
In Z_H keep arbitrary sourceless currents inside S and outside S, and
an arbitrary even current, including zero occupation, on each crossing
edge. Every retained
configuration still has empty source boundary. Positivity yields

    Z_H >= Z_(H[S]) Z_(H minus S)
                         product_(e crossing S) cosh(beta_c).
                                                               (LM12)

For a straight path with its full ambient nearest-neighbor collar,
there are ell internal edges and 4ell+6 crossing edges. Also
Z_(H[S])=cosh(beta_c)^ell. Hence

    Z_(H minus S)^2/Z_H^2
      <= cosh(beta_c)^(-2(5ell+6)).                         (LM13)

This is an upper bound from a positive current subseries. It is
different from the finite-energy lower bound used in the peer's
high-moment counterexample. No partition factor is discarded or
reversed.

Combining (LM1), (LM8), (LM10) and (LM13) gives

    Q_uv(C=S)
       <= C R^(-9/2) [t(1-t^2)^4]^ell,
    E_(Q_p)[L_uv^q; C=S]
       <= C_(q,L) R^(-2q-5/2)
                         [t^(2-q)(1-t^2)^4]^ell,  q>=1.   (LM14)

Here the second identity uses Q_uv(C=S)L_uv(S)^(q-1), with zero
density atoms contributing zero.

Define the explicit threshold

    q_lo=2+4 log(1-t^2)/log t
        =2+8 log cosh(beta_c)/log coth(beta_c)>2.            (LM15)

For 1<=q<=q_lo the bracket in (LM14) is at most one. Summing over
the full finite family (LM9) proves

    E_(Q_p)[L_uv^q; C in T_(R,K)]
      <= C_(q,L,K) R^(3/2-2q)
                  [t^(2-q)(1-t^2)^4]^(cR) ->0.             (LM16)

At q=q_lo the exponential bracket equals one and the displayed
polynomial still decays. In particular the entire family's second
moment contribution tends to zero, including a polynomial bound
O(R^(-5/2)). Its entropy contribution also satisfies

    E_(Q_p)[L_uv log_+L_uv; C in T_(R,K)]
      <= C_(L,K) R^(1/2) [t(1-t^2)^4]^(cR) ->0,             (LM17)

because log_+L_uv(S)<=C+ell log r<=C_K R. These statements first
pass through free outer boxes at fixed R,L,K; that scale's family is
finite. Only then is R taken along its selected sequence. No uniform
outer-exhaustion rate is assumed.

## 5. Relation to the existing high-moment obstruction

The peer's actual critical straight-path lower bound forces sufficiently
high moments to diverge, at

    q>q_hi=(10 beta_c-2 log sinh(beta_c))/log coth(beta_c).

There is no conflict with (LM16): exact algebra gives

    q_hi-q_lo
      =10 [beta_c-log cosh(beta_c)]/log coth(beta_c)>0.       (LM18)

The numerator is positive for every finite beta_c>0. We make no claim
in the interval between these two sufficient thresholds. The new upper
bound covers all the straight supports in a fixed macroscopic box,
not merely the single previously used atom. It still does not control
branched, bent or cyclic connected supports, or their total likelihood
entropy. Thus the actual averaged low-moment route remains open.

## 6. Sources and research consequence

The exact (LM1)–(LM2) law and the high-q counterexample are unit-2
`plane-vacuum-clearing.md` (53)–(61), blob
`f858933975587f6cb144c791107958c9fa82beb7`, with its review blob
`cec1d3abc5c4b4ddca5fba64c9b3373345f14598`. The normalizers and current
plane/mixed-source tail inputs were read at
`18cfbfb38e5737cf6ed73278376a59634ab1a7a2`: flow blob
`b3a403900caa68a4424fabf44e63fd845711e4ca`, review blob
`b5a6df5769d2d5f28f9fce9d93e171c84052cd82`, including (74)–(79).
They remain unchanged at this unit's preceding publication
`ae26f4c77c1d839bff038e51c36c5a00fc282030`.

The new work is the exact entropy obstruction, tree multiport bound,
and complementary low-moment budget for the actual straight-support
family, including the crossing-even-current factor. No general
M-matrix assertion, deterministic fourth-cumulant monotonicity,
current FKG, Gaussian field premise or numerical beta_c value enters.
No new computational test is needed for the displayed positive-series,
geometric-series and tree-metric calculations.

The next useful estimate must address the average over the remaining
actual supports. A universal full-current entropy shortcut is invalid;
the known straight-path obstruction does not preclude the required
low-moment bound. The companion time-window criterion specifies one
quantitative entropy estimate that would suffice for the continuing
bulk covariance question. That estimate is still an unproved premise.
