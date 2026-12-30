# The dimensional ceiling on an original-source dilution certificate

2026-10-07 UTC. Ising 3.3.3. The complete non-author [review](review-dilution-window-dimension-budget.md) accepts DC1–DC11 with their additional two-point upper premise and separate variance condition. This is an upper bound on a finite dilution lower-bound witness; the actual fourth defect is not upper-bounded by it.

The coefficients are exactly WD1–WD2 of [weighted-dilution-local-budget.md](weighted-dilution-local-budget.md), frozen author SHA-256 `506c7f46099cc6b20e0426a1472b385dc735b7638ffd875cc845601425675f88`, and the **defect unit's** [smooth-bulk-response.md](https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-response.md), blob `4572aada6509f7402ae488ee53060e42696040f6`. WD3's nonuniform entry inequality is credited to the stronger concurrent [CA1](https://github.com/TheorySwampland/ising-model/blob/f374f14f1588dfbe447269fb54a6a61a99896505/research/critical-3d-ising-conformal-limit-defect/msg/collective-route-audit.md). No state, source or normalization changes here. The final adoption paragraph records the reviewer's checked extension of the same ceiling to that stronger CA1 certificate.

## 1. Hypotheses and the witness being bounded

Work in the actual infinite-volume critical free nearest-neighbor
Ising state on Z^3. Assume only the following additional two-point
upper bound for some fixed p in (1,2):

    G(x,y) <= C_P (1+|x-y|_infinity)^(-p).                (DC1)

Let Delta=p/2, fix c>0 and nonnegative compactly supported bounded
functions f_1,...,f_4 on R^3 with pairwise disjoint supports. Smooth
test functions, as in the original target, are included. For every
real mesh 0<a<=1 put

    b_a=c a^(3-p/2),
    M_(a,i)=b_a sum_x f_i(ax) sigma_x,
    F_(a,i)(z)=E[M_(a,i) sigma_z].                         (DC2)

Fix a finite edge set E_a, possibly depending arbitrarily on a. Let
a_e,b_ef,r_e,Psi be exactly WD1–WD4 for the four sources (DC2), with
K_e=beta_c. The two nonnegative original-source certificates are

    W_a(E_a)=max_(0<=p_e<=1)
                 [2 sum_e p_e a_e-2 sum_(e,f) p_e p_f b_ef],
    L_a(E_a)=sum_e Psi(a_e,r_e).                         (DC3)

Both bound D_a=-kappa(M_(a,1),...,M_(a,4)) from below, and L_a<=W_a.
Their definitions are finite even when no optimizer is specified in
advance. They retain the original source weights and covariance law.

The claim below concerns W_a and L_a only. The fact that one knows
D_a>=W_a>=0 never permits turning an upper bound on W_a into an upper
bound on D_a.

## 2. A global profile bound retaining the correct normalization

For constants depending on C_P,p,c and the four fixed profiles, but
independent of a,z,

    F_(a,i)(z) <= C a^(p/2) (1+|az|_infinity)^(-p).       (DC4)

Here and below a larger C may be used from line to line. To prove
(DC4), put every profile support in [-L,L]^3 with L>=1. If
|az|<=2L+2, the weighted sum in (DC2), before multiplication by b_a,
is at most C a^(p-3). Indeed its points lie in a ball of radius C/a
about z, and shell counting gives

    sum_(|x-z|<=C/a)(1+|x-z|)^(-p)
       <= C sum_(j=0)^(C/a) (1+j)^(2-p)
       <= C a^(p-3),                                  (DC5)

using p<3. On this bounded macroscopic region the decay factor in
(DC4) is bounded below by a fixed positive constant. If
|az|>2L+2, every x with f_i(ax)!=0 has |x-z|>=|z|/2.
There are at most C a^-3 such x. Thus

    F_(a,i)(z) <= C a^(3-p/2) a^-3 |z|^-p
               = C a^(p/2)|az|^-p.

This proves the global estimate, including the microscopic diagonal
and every real mesh. No lower two-point bound or point-kernel limit
has been used.

The original Lebowitz energy-covariance upper bound gives, for every
nearest-neighbor edge e={u,v},

    0<=Cov(M_(a,3)M_(a,4),sigma_u sigma_v)
         <=F_(a,3)(u)F_(a,4)(v)+F_(a,3)(v)F_(a,4)(u).

The weights (1+|au|)^(-p) and (1+|av|)^(-p) are comparable uniformly
for nearest neighbors and 0<a<=1. Substitution into WD1 gives

    0<=a_e<=C a^(2p)(1+|au|_infinity)^(-4p),             (DC6)

with either endpoint chosen as u.

## 3. Entire planar and bulk window ceilings

Since b_ef>=0 and Psi(a,r)<=2a, every finite window satisfies

    0<=L_a(E_a)<=W_a(E_a)
       <=2 sum_(e in E_a)a_e
       <=C a^(2p) sum_(e in E_a)
                            (1+|au_e|_infinity)^(-4p),   (DC7)

where u_e is either endpoint. In particular the crude cardinality
form is W_a(E_a)<=C a^(2p)|E_a|.

Suppose E_a consists of edges crossing a coordinate plane, with the
plane allowed to depend on a. The sum in (DC7), even if extended to
all edges crossing that plane, is at most

    C sum_(z in Z^2) (1+a|z|_infinity)^(-4p)
       <= C a^-2,                                     (DC8)

because 4p>2. The bound is uniform in the plane's normal coordinate:
discarding that coordinate only increases each summand. Bounded
multiplicity and a fixed number of adjacent planes, or a fixed-width
lattice slab of tangential edges, give the same bound. Therefore

    sup_(finite planar E_a) W_a(E_a)
       <=C a^(2p-2) -->0,                1<p<2.         (DC9)

The supremum is over finite subsets of the full plane edge family.
One does not need to construct an infinite Bernoulli dilution or
interchange its expectation with an infinite current law. Increasing
the tangential window beyond a fixed macroscopic patch cannot avoid
this ceiling.

For arbitrary finite edge windows anywhere in Z^3, the same argument
uses bounded endpoint multiplicity and 4p>3 to give

    sup_(finite E_a subset E(Z^3)) W_a(E_a)
       <= C a^(2p-3).                                 (DC10)

Consequently, if p>3/2 even the complete three-dimensional window
budget for this certificate tends to zero. If 1<p<=3/2, (DC10)
does not force vanishing; it supplies no positive lower bound either.
More generally, a family with at most C a^-d edges has ceiling
C a^(2p-d), with the obvious additional slowly varying factor when
one is present in its cardinality.

All statements are uniform over deterministic choices of inclusion
probabilities p_e based on the original finite or infinite spin
moments. Permitting a more accurate optimization than the local row
majorant cannot exceed the same ceiling in (DC7).

## 4. Original Binder normalization and the unresolved bulk route

Let f>=f_1+...+f_4 be a fixed nonzero nonnegative smooth compactly
supported bulk profile, let M_(a,f) use the same b_a, and assume
in addition

    liminf_(a downarrow0) V_a>0,
    V_a=E[M_(a,f)^2].                                  (DC11)

This assumption holds on the specified sequence if the two-point
Riesz limit with the same normalization is available and f is
nonzero; the limit is the strictly positive integral
c^2 integral f(x)f(y) C_R |x-y|^-p dx dy. Alternatively (DC11) may
simply be stated as the needed positive variance condition. It is
not inferred from the upper bound (DC1).

The original Binder lower-bound witnesses 12W_a/V_a^2 and
12L_a/V_a^2 consequently vanish on every sequence covered by (DC11)
for planar windows when p>1; for arbitrary three-dimensional windows
they vanish when p>3/2. If a two-point limit is given only along a
subsequence, this normalized conclusion is restricted to that same
subsequence. The unnormalized estimates (DC4)–(DC10) themselves hold
for every real mesh under (DC1).

For finite outer free boxes containing the four supports and window,
G_H<=G_infinity ensures all upper estimates are uniform in the outer
box. The finite certificate first passes at fixed a and finite E_a
to the prescribed infinite state, as in WD9. The displayed supremum
bounds are then just deterministic bounds on this collection of
finite-window certificates. No exchange of scale and volume limits
or infinite-volume susceptibility derivative is needed.

This isolates a useful direction change: under the target power-law
upper bound with Delta>1/2, planar collective LPS dilution cannot
provide the missing positive normalized fourth amplitude, even
after arbitrary spatial optimization. The bulk interval
1<p<=3/2 remains a possible use of that comparison. Its native
energy-response lower budget, equivalently the fused-terminal
two-current avoidance mixture in WD10–WD11, is still unproved here.
None of these certificate ceilings proves Gaussianity, disproves a
different planar Markov argument, or proves the original conformal
scaling-limit target.


## Adoption, concurrent certificate, and provenance

The stronger CA1 allows amplitudes t_e in [0,K_e] and replaces the endpoint average by the endpoint maximum. Its leading coefficient obeys

    t_e max{F_1(u)F_2(u),F_1(v)F_2(v)} R_34(e) <= 2a_e.

The cost is still nonnegative. Thus the supremum of its certificate over both probabilities and amplitudes is at most 4 sum_e a_e. DC6 and the same full-plane/full-bulk sums prove the identical exponents 2p−2 and 2p−3, with at most a fixed additional factor two. This consequence was independently proved in RDC6 of the companion review and checked by root against the exact CA1–CA2 source. It adds no assumption and is an upper bound on the stronger certificate only.

The frozen DC author object has 7,809 bytes / 181 lines, SHA-256 `6ec9fd45cd03b6e87bef454473b37db58216ee40ccac7ee3ecc355cfb44fc4eb`, Git blob `fddddca3f76900fb29d9112141b864e085db56f7`. Root read the complete author proof and all 111 lines of the non-author review. Adoption replaces the opening status/source attribution and adds this reviewed concurrent-source consequence and provenance; DC1–DC11 and all their limit statements are unchanged. The [manifest](../input/local-response-source-manifest.json) preserves both frozen objects and the exact attribution update.
