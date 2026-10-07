# Ordinary-fold connectors and the original fourth-defect amplitude

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.
This adopts the finite ordinary-bulk allocation certificate of the
equal-standing defect unit and places it under the unchanged original
source variance. The resulting sufficient geometric criterion applies
on every sufficiently large real scale. Its positive normalized
amplitude remains unproved; no original O1–O5 obligation is closed.

The peer theorem is read at
047b2744f581ba861fe41424c559588792a20d72. The own-unit context is
545da60a15bcc9aa5bd01447194c144b2afbd353. Exact paths, blobs and
inspection boundaries are stated below.

## 1. One original state, with a fixed microscopic reflection

Work in the original critical free, zero-field nearest-neighbor Ising
state on the full cubic lattice, at coupling beta=beta_c>0. Name the
left member of the original fixed opposite bulk profiles u and the
right member v; this merely relabels the two summands of w=u+v if
their earlier names were reversed. Thus u,v are fixed nonzero
nonnegative compactly supported smooth functions, and the support
of u is strictly inside x_1<0. For every real R>0 set

    u_R(x)=u(x/R),   v_R(x)=v(x/R),   w_R=u_R+v_R,
    M_f=sum_x f_x sigma_x,
    V_R=E M_(w_R)^2,
    D_R=-kappa_4(M_(w_R)),   delta_R=D_R/(2 V_R^2).        (OF1)

All sufficiently large R have u_R nonzero and V_R>0. No selected
susceptibility radii, power-law assumption, continuum field limit,
or reflection relation between the original u and v is imposed.

Use the fixed lattice reflection

    theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)

about the bond plane x_1=1/2. For integer n exhaust the lattice by
the symmetric free boxes Lambda_n={-n,...,n+1}^3. Their left halves
are W_n={-n,...,0} times {-n,...,n+1}^2; H_n is the induced half-graph.
For each fixed R take n large enough to contain the complete support
of w_R. The reflected support of u_R is then also in Lambda_n.

Fold the original spin at x in W_n into sigma_x and the original
spin at theta x into tau_x. The folded weight is exactly

    exp[ beta sum_(xy in E(H_n))(sigma_x sigma_y+tau_x tau_y)
                       +sum_(x in W_n) h_x sigma_x tau_x ],
    h_x=beta 1_{x_1=0}.                                  (OF2)

In particular this is an ordinary ferromagnet with positive boundary
rungs. There is no twist or independent-copy substitution. Put
s=(sigma+tau)/2, d=(sigma-tau)/2, and A={x:s_x is nonzero}. Its
finite allocation law is

    pi_n(A) proportional to
       Z_(H_n[A],2beta) Z_(H_n[A^c],2beta)
                                  exp(2 sum_(x in A) h_x). (OF3)

Here the Z's may be taken as ordinary spin partition functions; their
normalizing powers of two would multiply OF3 by a constant. Conditional
on A, the two colors are independent free zero-field ferromagnets on
the two induced half-graphs at coupling 2beta. The allocation law
satisfies the FKG lattice condition. This is allocation FKG, not an
FKG assertion for random-current edge multiplicities.

The auxiliary reflected smear

    B_(n,R)=sum_(x in W_n)u_R(x) tau_x

is the reflection of A_(n,R)=M_(u_R) in the same finite original
model. It need not be M_(v_R). In scaled coordinates its reflection
has a 1/R shift, which causes no difficulty: no limit theorem for
this auxiliary reflected test is used, and it disappears from the
final lower bound.

## 2. The four-source connector certificate and its order

Write

    t_beta=tanh(2beta),
    q_6=((1+t_beta)^6+(1-t_beta)^6)/2,
    kappa_beta=1/[4 cosh(6beta)^2],
    b_beta=kappa_beta t_beta^4/q_6^2>0.                    (OF4)

For a pivot i in W_n and B contained in W_n minus {i}, let phi_B
be the free q=2 FK law on H_n[B] at Ising coupling 2beta. Set

    C_i(B;x,y)=1_{x,y in B}
      sum_(r<s in N_i intersect B; x,y,r,s all distinct)
       [phi_B(x connects r, y connects s, x not connected y)
        +phi_B(x connects s, y connects r, x not connected y)],
    C_i^f(B)=sum_(x,y)u_R(x)u_R(y) C_i(B;x,y).             (OF5)

The ordering r<s is any fixed deterministic ordering of neighbors.
The source coordinates x,y are ordered. They are not replaced by
the neighbor connectors r,s. In each term of C_i the four indicated
labels are distinct, so in particular x=y terms are discarded there.

Let eta be a deterministic permutation of W_n and let F_(i,eta)^-
be the sigma-field of allocation bits revealed before i in that
order. Define

    I_(n,R,eta)=sum_(i in W_n) E_(pi_n)[
       E_(pi_n)(C_i^f(A minus {i}) | F_(i,eta)^-)
       E_(pi_n)(C_i^f(A^c minus {i}) | F_(i,eta)^-) ],
    I_(n,R)^*=max_(deterministic permutations eta) I_(n,R,eta).
                                                               (OF6)

There are finitely many permutations, so the maximum exists. The
chosen order may depend on n,R and the deterministic profiles or
law. It is fixed before allocation bits are sampled; no realized
future allocation can be used to select it.

On expanding OF6 there are four independent source sums x,y,z,t,
with coefficient u_R(x)u_R(y)u_R(z)u_R(t). Within each factor OF5
imposes its own distinct-label restriction. Across the two factors,
coordinates may repeat: a product of conditional expectations is
not a same-realization product of the two color indicators. Thus
neither equality of the four profiles nor a repeated source label
collapses this object to a two-source insertion. One may retain
only globally distinct quadruples for a lower bound, but that is
an optional restriction of the certificate, not its definition.

The common reveal past in OF6 is essential. It is not replaced by
two unconditional means or by independent allocation environments.

## 3. Finite original-model inequality, including its coefficient

For fixed n,R define the two conditional second moments

    F(A)=sum_(x,y in A)u_R(x)u_R(y)G_(H_n[A],2beta)(x,y),
    G(A)=sum_(x,y in A^c)u_R(x)u_R(y)G_(H_n[A^c],2beta)(x,y),
    mathfrakD_(n,R)=-Cov_(pi_n)(F,G)>=0.                  (OF7)

F increases and G decreases with A. With
S=(A_(n,R)+B_(n,R))/2 and T=(A_(n,R)-B_(n,R))/2, conditional color
independence and their zero conditional means give
mathfrakD=-kappa(S,S,T,T). The finite reflection symmetry kills
cumulants with an odd number of T's. Multilinearity gives the exact
identity

    8 mathfrakD_(n,R)
       =kappa(A_(n,R),A_(n,R),B_(n,R),B_(n,R))
                                            -kappa_4(A_(n,R)).
                                                               (OF8)

The first term on the right is nonpositive by the original
zero-field fourth-Ursell sign, since all four spin smears have
nonnegative coefficients. Consequently

    D_(Lambda_n)(u_R):=-kappa_(4,Lambda_n)(M_(u_R))
                                      >=8 mathfrakD_(n,R). (OF9)

For completeness, the precise peer connector step is

    mathfrakD_(n,R)>=b_beta I_(n,R,eta)
                              for every deterministic eta. (OF10)

Its ingredients and constants survive unchanged in OF2. Doob
orthogonality for the increasing functions F and -G expresses
their covariance as a sum of p_i(1-p_i) times their two conditional
reveal increments. Allocation conditional FKG bounds each reveal
increment below by the conditional expectation of its single-site
addition increment; it does not require that the addition increment
itself be increasing. Full conditional log odds are bounded in
absolute value by 2(|h_i|+beta deg_(H_n)(i))<=12beta. The same
probability interval survives partial conditioning, giving
p_i(1-p_i)>=kappa_beta.

Adding a pivot in a color graph reweights its old spins by the even
neighbor expansion Q_B=sum_(T subset N_i intersect B, |T| even)
t_beta^|T| sigma_T, whose expectation lies in [1,q_6]. Retaining
its two-neighbor terms, GKS and the Edwards–Sokal four-mark
decomposition lower-bound each addition increment by
(t_beta^2/q_6) C_i^f(B). The separated two-pair events in OF5 are
exactly the two retained partitions; the remaining FK covariance
and repeated-label terms are nonnegative. The source pair is
ordered and the neighbor pair unordered, so there is no additional
factor of two. These steps give OF10 with OF4, as in the peer's
equations (14)–(22).

Finally let K_(4,Lambda_n)(x_1,x_2,x_3,x_4) be minus the fourth
spin cumulant. It is nonnegative, including repeated coordinates.
For example K_4(x,x,y,z)=2G(x,y)G(x,z), which also covers further
coincidences. Since 0<=u_R<=w_R,

    D_(Lambda_n)(w_R)
     =sum_(x_1,...,x_4) product_j w_R(x_j) K_(4,Lambda_n)(x_1,...,x_4)
     >=D_(Lambda_n)(u_R)
     >=8 b_beta I_(n,R)^*.                               (OF11)

This source monotonicity uses the pointwise Ursell sign in one
fixed original graph. It is not a claim that the fourth deficit
is monotone as random domains or couplings change.

## 4. Original free exhaustion and volume-dependent optimal orders

Keep R fixed. All sources in OF11 have finite support. The free
box spin moments therefore converge to those of the prescribed
infinite critical free state. In particular

    V_(Lambda_n)(w_R)->V_R>0,
    D_(Lambda_n)(w_R)->D_R.                               (OF12)

The fourth cumulant need not be monotone in n: convergence of its
finite list of spin moments is enough. Define the nonnegative
geometric number

    Gamma_R=limsup_(n->infinity) I_(n,R)^*/V_R^2.         (OF13)

The denominator here is always the original infinite-state source
variance from OF1. OF11 bounds every optimized finite quantity by
the convergent sequence D_(Lambda_n)(w_R)/(8b_beta V_R^2).
Taking its limsup thus proves

    boxed: delta_R >=4 b_beta Gamma_R.                  (OF14)

This establishes the proposed coefficient four, not eight, because
the original delta_R is D_R/(2V_R^2). Equivalently one may replace
V_R^2 inside OF13 by V_(Lambda_n)(w_R)^2; OF11–OF12 show boundedness
and that this positive denominator change has the same limsup.

No limit of the optimal permutations is needed. There is no
infinite-volume allocation conditional law in OF13, and no exchange
of optimization with a limiting conditional expectation. The order
of operations is fixed R, finite deterministic maximum, then the
free-box limsup. A different prescribed symmetric free exhaustion
gives another valid certificate satisfying the same inequality;
independence of that geometric limsup from the exhaustion is not
asserted or required.

OF14 holds for every sufficiently large real R, not merely selected
radii. More generally its finite and fixed-scale versions hold
whenever the stated nonnegative sources are defined, u_R lies in
the folded half, and the source variance is nonzero. No pure-power
normalization or critical exponent was inserted in any step.

## 5. Explicit nonvacuity is much weaker than a positive amplitude

For a fixed nonzero smooth nonnegative u, choose a cube strictly
inside its left-half support on which u>=m_0>0. For large R take
a lattice pivot i_R in its scaled interior and four straight paths
in directions +e_2,-e_2,+e_3,-e_3, running from distinct neighbors
of i_R to source endpoints at distance r=floor(cR)>=2. Choose
c>0 small enough that every path stays in the positive cube.
The paths are vertex-disjoint, avoid i_R, and have r vertices each.

Prescribe the first two paths to color A and the other two to A^c.
With p_*=(1+exp(12beta))^(-1), its allocation cylinder E has
pi_n(E)>=p_*^(4r), uniformly in all sufficiently large outer boxes.
Within each color, open the two paths and close the edge boundary
of the first. This forces exactly the separated connection event
retained in OF5. FK conditional probabilities are at least t_beta
for an open edge and exp(-4beta) for a closed edge. Each of the
two closed path boundaries has at most 6r edges. Thus the product
of the two connector lower bounds is at least

    t_beta^(4(r-1)) exp(-48beta r).

For every reveal past the two conditional connector expectations
are bounded below by their respective constants times pi_n(E|past).
Jensen gives E pi_n(E|past)^2>=pi_n(E)^2. Retain this pivot and one
ordered source quadruple, whose source coefficient is at least
m_0^4. For every deterministic order and all sufficiently large n,

    I_(n,R,eta)>=m_0^4 t_beta^(4(r-1))
                              exp(-48beta r) p_*^(8r)
                         >=c exp(-CR).                   (OF15)

This is a same-model four-distinct-source witness; its bound is
uniform in the outer volume. It proves strict positivity of the
finite/limsup connector certificate, but its guaranteed normalized
size tends to zero. Indeed, bounded spins and compact smooth w give
V_R<=C R^6, so the elementary consequence is only

    Gamma_R>=c R^(-12) exp(-CR),
    delta_R>=c' R^(-12) exp(-CR).                         (OF16)

These are lower bounds tending to zero, not assertions that Gamma_R
itself tends to zero. They are not competitive with already known
polynomial microscopic defect bounds. Summing many possible witnesses
requires care with repeated counting and, more substantially, an
estimate overcoming their macroscopic connection costs.

The actual missing statement for this route is a scale-uniform
positive normalized collective certificate, for example

    liminf_(R->infinity) Gamma_R>0.                       (OF17)

It would imply a positive liminf of the original delta_R by OF14.
A subsequential positive Gamma only gives the corresponding
subsequential defect lower bound. Conversely, OF14 implies Gamma_R
vanishes along any branch where delta_R vanishes. There is no proved
reverse inequality Gamma_R>=c delta_R, and this note asserts no
equivalence between the certificate and the original defect.

## 6. A compatible actual full-bulk prediction coordinate

There is a short consequence using already published scalar
comparisons. Let g_R(x)=exp(-|x|^2/(2R^2)) and define the original
full-Gaussian-source Binder convention

    B_R=-kappa_4(M_(g_R))/(E M_(g_R)^2)^2.

The positive-source adoption, PC4, gives delta_R<=C_w B_R on every
sufficiently large real scale, with C_w depending only on the fixed
profile w. Combining it with OF14 yields

    B_R >=(4b_beta/C_w) Gamma_R.                          (OF18)

In the *separate, original full-bulk Gaussian-source observation
experiment*, let P_R be the complete posterior prediction energy
for the variance-one Gaussian-source smear and Q_R the complete
mask-dependent linear prediction energy. Its independent mask has
pi_x=t_x/(1+t_x), t_x=alpha g_R(x)/lambda_R^bulk, with
lambda_R^bulk=E[M_(g_R) sigma_0]. The adopted F5 theorem gives
P_R-Q_R>=c alpha^3 B_R^2 for every R>=R_0 and 0<alpha<=alpha_0,
with R_0 independent of alpha. Therefore

    P_R-Q_R>=c (4b_beta/C_w)^2 alpha^3 Gamma_R^2.         (OF19)

This compares scalar lower bounds through the proved PC4 estimate.
It does not change the Gaussian-source experiment to the compact
source w_R, equate their component laws, or replace its full-bulk
mask normalization by a plane observation norm. In particular a
positive lower bound for some other posterior gain cannot be
reversed through OF19 to prove a positive Gamma_R.

OF19 supplies an actual-response coordinate for a future lower bound
on the ordinary-fold geometry. Since OF17 is unproved, it provides
no currently established nonvanishing prediction gain or original
fourth amplitude. Moment convergence, full-sequence field uniqueness,
the fixed normalization, the full OS conjunction and special
conformal covariance retain their separate original obligations.

## 7. Attribution and checked scope

At fixed peer commit 047b2744f581ba861fe41424c559588792a20d72:

- research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-allocation.md,
  Git blob 48198d0e86364ef8c23ef8ec5c84163752fdbd06, supplies the
  ordinary-model fold, connected identity (9), finite connector
  theorem (14), reveal proof (15)–(22), and finite-energy witness
  (23)–(24). Its complete author text was read, including its
  fixed-test and unresolved-amplitude boundaries. Its msg summary,
  blob 18902db3ed0ddc6a819ca811701d1ab9225d61de, was also read.
- The underlying work/replica-localization.md in that peer unit,
  blob 617875d7af62c2547d47078407154839f23bb933, supplies the actual
  allocation FKG theorem. Its allocation weight, partition-function
  lattice-condition proof and induced-color normalization were
  reopened for this derivation. No twist covariance deficit is
  substituted for the ordinary-model quantity OF7.

At own-unit commit 545da60a15bcc9aa5bd01447194c144b2afbd353:

- work/positive-source-clock-and-defect-adoption.md, blob
  3571a9631fc76917a80bf74ad92fb48e89237c91, PC1–PC4 supplies the
  all-real-scale comparison used in OF18, with its existing peer
  Schwartz and fourth-root proof attribution retained.
- work/current-main-physical-gap-audit.md, blob
  e1e081c79286c8c9cf5cc3b5d1e98f5e48270b05, F1 and F5 supplies
  the compatible full-bulk prediction lower bound used in OF19.
  Its complete stated experiment and source-normalizer distinctions
  were read. The underlying CG/PS proofs keep their published
  independent audits; this note does not relabel them as a new
  whole-primary-source audit.

The finite original-defect domination, constants, fixed-R optimized
limsup, repeated-source scope, explicit witness and compatible
scalar combination OF1–OF19 are derived here. Primary Lebowitz,
GKS and FK inputs retain the peer's stated primary inspection and
the established own-unit sign audits. No newly proved correlation
sign, coupling monotonicity of a fourth cumulant, random-current
FKG, or hypothetical infinite allocation process is assumed.
