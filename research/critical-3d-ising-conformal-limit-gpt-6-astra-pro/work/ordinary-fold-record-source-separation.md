# Macroscopic source separation for ordinary-fold connectors on record scales

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.
Fixed remote main: 1ceed41df13de010e0050c2f52e16c7a84474de0.
The two complete peer manuscripts were read, independently rederived
in their new mathematical steps, fetched through the GitHub connector,
and cached with their exact Git blobs. Their normalized endpoint
theorem is combined below with the ordinary-fold source certificate.

**Outcome.** The inspected BC1–BC31 derivations pass within their
stated inherited actual-model inputs. They give complete macroscopic
pair-collision control for the Gaussian defect-weighted endpoint law
on a positive-density running-record set. A valid new composition
with the ordinary-fold pointwise connector bound gives a stronger
source restriction on that same record set:

    0<=Gamma_R-Gamma_R^macro(epsilon)
                      <=C delta_R epsilon^(gamma/3).     (FCB1)

This is relative to the original compact-source defect delta_R,
without assuming it or the Gaussian Binder amplitude is bounded
below. It does not compare Gamma_R from below to delta_R. It does
not establish positive Gamma, a positive original amplitude, or
intersection of the record set with an arbitrary prescribed branch.

## 1. Exact source objects and reading boundary

The peer author is
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md:

- Git blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b;
- 25840 bytes, SHA256
  1feb63749cb96b924b96a320a1d55fa1d3e9f4101caac6302d9968f07080881e;
- exact scratch cache: 1ceed-bc-author.md.

Its complete non-author review is the adjacent
work/review-fourth-block-collision-separation.md:

- Git blob dba25b7d2369af2ed571e03deb32bf614174ffcf;
- 19499 bytes, SHA256
  b04dbeb05a9d275a301793a413eb35717e46a9e7ce1a1e83a02f20d61ec67de2;
- exact scratch cache: 1ceed-bc-review.md.

The published peer review originally binds a frozen v2 author of
25327 bytes, SHA256
f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8,
Git blob cba8f94574791df201608d7bb4ccde4b3052923f. Its own preserved
prepublication review is 19098 bytes, SHA256
c4e5388fc3179f3cb526c9bacdb3b336b002d3128f93811cc033d608c2c92cdf,
Git blob b6a4d7f1d99643e48a147a4ef228e1b28a19b822. The current
author/review explicitly identify their later changes as publication
status and provenance only. This intake does not claim an independent
byte reconstruction of those unavailable prepublication objects;
instead, all mathematics of the current published author and the
entire current review were read directly and independently checked.

The author was read completely, including BC1a and the record-set
density proof; the complete review was read separately. A truncated
initial display was followed by a direct read of the entire remaining
author Sections 5–8, so no theorem tail was inferred from a title or
review verdict.

The following exact upstream texts were additionally read in the
ranges relevant to the new theorem, with their attribution retained:

| Source | Git blob | Fresh scope |
|---|---|---|
| 3.3.2 gaussian-law-flow-gradient-energy.md, fixed a3514b234d3ada80f3469226d35216fef4c38659 | 40df2e0064ab7415e42bf4893a81209dc0cc439c | Fourth-defect flow §5, complete growth/mean §6 through (6.5), source record §10 |
| 3.3.2 normalized-fourth-macroscopic-spread.md, same fixed blob as the BC source table | 8e7b30a201b60e074f42aa5628c495d289e46b01 | Complete author, especially exact center factor MS9–MS12a and derivative bound MS13–MS16 |
| 3.3.3 gaussian-heat-scale-bridge.md, fixed new main | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Complete GHSC5–GHSC10: fixed-pair Hessian, positive-cone fourth-root norm, Gaussian convolution and exponential moment 81 |
| 3.3.2 complete-source-separation.md, fixed a351 | 88943b1c8af6720db554adff6dc7441f037b48b7 | The zero-tilt four-label CS25 and conditional macroscopic CS30–CS31, as scope comparison; not a new audit of its whole Taylor theorem |
| Own positive-source-clock-and-defect-adoption.md, fixed 545da60a15bcc9aa5bd01447194c144b2afbd353 | 3571a9631fc76917a80bf74ad92fb48e89237c91 | PC1–PC4, with full positive-source comparison already independently audited; used explicitly below |

The new upstream scratch caches are 1ceed-bc-source-flow.md,
1ceed-bc-source-heat.md and 1ceed-bc-source-complete.md. Their bytes
rehash to the displayed Git blobs. The older exact macroscopic-spread
cache is new-batch22-normalized-fourth-macroscopic-spread.md, likewise
rehashed to the displayed blob.

Ding–Song–Sun arXiv:2107.09243v3 was reopened directly. Corollary 1.3,
equation (1.4), states the individual-spin covariance maximum for
arbitrary real background fields on every finite ferromagnetic graph.
The adjacent Remark 1.4 explicitly rejects monotonicity along a
general signed field ray. Only the maximum at zero and its Hessian
are used. The retrieval was https://arxiv.org/html/2107.09243v3,
lines 62–84; the complete paper's induction is not re-audited here.

The actual growth inputs V_(g,R)/R^(13/3)->infinity and
R^(3/4)log(2+R)B_R->infinity are freshly checked as stated in the
fixed flow manuscript. Its full historical native-capacity,
weighted-radial-growth and strict-susceptibility proof chains are
inherited inputs, not newly re-proved by this intake. The BC author
and independent review disclose the same boundary. The earlier
SD tempered compactness and positive-source comparison retain their
already completed independent audits.

## 2. The finite block contraction is valid

For a symmetric nonnegative tensor T_abcd whose every fixed-pair
matrix is positive semidefinite, set

    m0=sum_abcd T_abcd,
    m2=sum_abc T_aabc,
    m3=sum_ab T_aaab,
    m4=sum_a T_aaaa.

For fixed a,c, Cauchy–Schwarz in the PSD matrix (T_bdac) gives

    (sum_b T_abac)^2<=T_aaac sum_bd T_bdac.

Summing square roots in a,c and applying scalar Cauchy–Schwarz
gives m2^2<=m3 m0. For fixed a the matrix (T_bcaa) similarly gives
m3^2<=m4 m2. If m2>0, eliminate m3 and divide by m2 to obtain

    m2^3<=m4 m0^2.

If m2=0, m3=0 because its nonnegative summands occur in m2. All
zero cases therefore pass. The countable-cell result follows by
finite restrictions and monotone convergence; no inverse matrix or
nonlocal conditioning is inserted.

DSS gives precisely the PSD condition for the actual fourth defect:
for fixed z,t and arbitrary signed finite f, differentiate the scalar
function Cov_(sf)(sigma_z,sigma_t) twice at its zero-field maximum.
This gives -kappa_4(sigma_z,sigma_t,M_f,M_f)>=0. Contracting z,t
with nonnegative block-source weights preserves PSD. It is not a
Loewner maximum for the whole covariance matrix in an arbitrary
field. Repeated labels, including z=t, are covered; for z=t the
second derivative is explicitly -2(E sigma_z M_f)^2.

For the actual Gaussian-weighted four-endpoint law, the normalized
block tensor is the contraction of the original K4 with four
nonnegative block sources, divided by D(g_R). Its total mass is
one; m2 is the same-cell probability for marks 1,2 and m4 is the
all-four-in-one-cell probability. Thus m2<=m4^(1/3) is a statement
about that actual probability law. It is not obtained by extracting
coefficients from an equal-profile polynomial inequality.

Finite sources and free boxes are exhausted first, followed by
Gaussian tails at fixed R and then the countable cells. Bounded
spin cumulants justify these passages. The exponent one third is
sharp for this algebraic class, as T_abcd=n^(-4) shows.

## 3. The scale record argument and its density

Write g_R(x)=exp(-|x|^2/(2R^2)), D_g(R)=-kappa_4(M_(g_R)),
V_g(R)=E M_(g_R)^2, B_R=D_g(R)/V_g(R)^2, and

    Pi_R(x_1,...,x_4)=product_j g_R(x_j) K4(x_1,...,x_4)/D_g(R).

The ordered translation change x_1=a, x_j=a+v_j, v_1=0 has
multiplicity one. Completing the square gives

    D_g(R)=sum_v K4(0,v) exp(-calR(v)/(2R^2)) Theta_R(barv),
    calR(v)=sum_j|v_j-barv|^2=(1/4)sum_(i<j)|v_i-v_j|^2,
    Theta_R(b)=sum_a exp(-2|a+b|^2/R^2).

The exact theta series has uniform relative error O(exp(-cR^2))
around (pi/2)^(3/2)R^3. The corresponding logarithmic derivative
has exponentially small error as well. Therefore the positive rooted
relative sum A(R), with Theta omitted, satisfies D_g(R) comparable
to R^3 A(R). Its all-zero term is two, and its derivatives on compact
width intervals are dominated by nine-dimensional Gaussian sums.

The two credited all-scale growth inputs imply

    A(R)>=c R^(59/12)/log(2+R),

since 2(13/3)-3-3/4=59/12. For 0<gamma<59/12 define

    h(t)=log A(exp t)-gamma t,
    H(t)=max_(t0<=s<=t) h(s),
    E_gamma={R>=R0:h(log R)=H(log R)}.

This closed running-record set obeys
A(r)/A(R)<=(r/R)^gamma for every R in E_gamma and R0<=r<=R.
The source-center factor is retained when applying this estimate
to Pi_R; it yields the complete near-full-diagonal bound

    Pi_R(calR/R^2<=eta^2)<=C eta^gamma

whenever 0<eta<=1 and eta R>=R0.

The fixed-pair Hessian also makes the gradient response d_R
nonnegative. Reconstructing the old raw source flow gives

    d_(log R)log D_g(R)=12-12 d_R/B_R+e_R/B_R,

with e_R exponentially small. Subtracting the exact common-center
derivative gives the upper bound for the rooted derivative

    0<=d_(log R)log A(R)<=9+rho_R,
    integral_(R0)^infinity rho_R dR/R<infinity.

The Binder lower rate is used only to make this error integrable;
no positive Binder limit is assumed. A running maximum of a C1
function is locally Lipschitz. Off its contact set it is locally
constant; at almost every contact point its derivative equals h'.
Thus

    0<=H'(t)<=[9-gamma+rho_(exp t)] 1_{exp t in E_gamma}.

Integrating, using h(T)>=(59/12-gamma)T-log T+O(1), proves

    lower_log_density(E_gamma)>=(59/12-gamma)/(9-gamma).

No monotonicity of A(R)/R^gamma, integer-width interpolation, or
unjustified derivative of an arbitrary monotone function is used.
The examples gamma=2 and gamma=4 give respectively 5/12 and
11/60. A positive lower logarithmic density is not an intersection
theorem for an arbitrary unbounded or Gaussianizing subsequence.

## 4. Full pair separation and the normalized limit

For Euclidean near-pair threshold epsilon R, use eight half-open
cubic grids of side 4epsilon R shifted by 0 or 2epsilon R in each
coordinate. A pair at distance at most epsilon R lies together in
at least one grid cell, including grid-boundary cases. If all four
marks share one cell then calR/R^2<=72epsilon^2. The previous
full-diagonal estimate and m2<=m4^(1/3), followed by the eight-grid
and six-pair union bounds, give

    Pi_R(min_(i<j)|X_i-X_j|_2<=epsilon R)
                               <=C_gamma epsilon^(gamma/3) (FCB2)

for R in E_gamma sufficiently large at each fixed
0<epsilon<1/sqrt(72). The written proof is finite-width and is
uniform once sqrt(72)epsilon R exceeds the fixed starting width.

The Gaussian widening comparison yields the moment bound
E_(Pi_R)exp(sum_j|X_j|^2/(4R^2))<=81, with no reciprocal B_R.
This and the inherited Schwartz compactness prevent lost probability
mass in the weighted endpoint limit. The open-set side of Portmanteau
is used in the right direction to transfer FCB2 to shrinking open
collision neighborhoods. Their intersection is the union of all
six pair diagonals. Since the Gaussian product is positive on every
compact set, zero weighted collision mass implies zero collision
mass for the positive, locally finite unweighted limiting kernel.

A countable cover by products of four disjoint rational balls and
inner regularity gives four fixed separated smooth nonnegative
tests with positive limiting normalized fourth integral. All of
this is still after division by D_g(R)=V_g(R)^2 B_R. It supplies
no positive lower bound on B_R. This is stronger than the earlier
off-full-diagonal theorem and than the earlier macroscopic claim
requiring regular variation and a positive Binder bound.

## 5. Exact composition with the original ordinary-fold certificate

Keep the original fixed nonnegative compact smooth profiles
u_R(x)=u(x/R), v_R(x)=v(x/R), with u supported in the left half-space,
w_R=u_R+v_R and u_R<=w_R. Write V_R=E M_(w_R)^2 and
delta_R=D_(w_R)/(2V_R^2). The frozen ordinary-fold interface OF1–OF14
defines the same original allocation certificate and constant b_beta:

    Gamma_R=limsup_n max_(deterministic eta) I_(n,R,eta)/V_R^2,
    delta_R>=4b_beta Gamma_R.

The kernel used below is defined in the separate mesoscopic manuscript
ordinary-fold-mesoscopic-source-separation.md, MS1–MS3, frozen SHA256
8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414,
Git blob 7561d5417e1bf8fe1140139ada40ab6290694c3d. These labels refer
to our ordinary-fold manuscript, not the peer's earlier macroscopic-
spread notation. The ordinary-fold interface itself has frozen SHA256
99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da,
Git blob cf5f3169f76b13178e109013523be707ff3a531b.

For fixed epsilon>0 restrict the connector sum to four source coordinates
whose six max-norm distances are all greater than epsilon R, and
set

    Gamma_R^macro(epsilon)=limsup_(n->infinity)
         max_(deterministic eta) I_(n,R,eta)^sep(epsilon R)/V_R^2.
                                                               (FCB3)

Real epsilon R in this event is literal; source coordinates remain
lattice sites. No alteration of the allocation law, reveal past or
source weights is made.

For each finite n and each order, our pointwise MS3 bound gives

    I_(n,R,eta)^near(epsilon R)
      <=[3/(4b_beta)] sum_x product_j u_R(x_j) K_(4,n)(x)
                         1_{min_(i<j)|x_i-x_j|_infinity<=epsilon R}.

Crucially, MS3 was proved by applying the six-partition theorem to
four delta profiles, for that same deterministic order. It was not
deduced coefficientwise from D(u_R)>=8b_beta I(u_R). An order
chosen optimally for u_R is still a permitted deterministic order
for this pointwise theorem.

The right side is independent of eta. The usual max-minus-max
inequality therefore holds before the outer limit. For each fixed
R the source support is finite, so that whole right side converges
by the original free-state spin moments, even though K_(4,n) need
not be monotone in n. Taking limsups gives

    0<=Gamma_R-Gamma_R^macro(epsilon)
      <=[3/(4b_beta V_R^2)] sum_x product_j u_R(x_j) K4(x)
                         1_{min_(i<j)|x_i-x_j|_infinity<=epsilon R}.
                                                               (FCB4)

There is no limiting connector kernel or infinite allocation
conditional law in this passage.

Let A_u=sup_z u(z) exp(|z|^2/2)<infinity. Compact support makes
u_R<=A_u g_R pointwise at the same scale and center. Since K4>=0,
the sum in FCB4 is at most

    A_u^4 D_g(R)
         Pi_R(min_(i<j)|X_i-X_j|_infinity<=epsilon R).

The positive-source comparison PC2, applied to the fixed w=u+v,
supplies a constant L_w such that

    D_g(R)^(1/4)<=L_w D_(w_R)^(1/4),
    D_g(R)/V_R^2<=2 L_w^4 delta_R.                        (FCB5)

This is an unnormalized scalar fourth-root comparison in the same
original state. It does not identify any endpoint or current law.
There is no need to compare the Gaussian and compact variances
separately, and no Binder lower bound is introduced.

A max-norm pair distance at most epsilon R has Euclidean distance
at most sqrt(3)epsilon R. For every fixed
0<epsilon<1/sqrt(216), FCB2–FCB5 yield on E_gamma, for all
sufficiently large R depending on epsilon,

    0<=Gamma_R-Gamma_R^macro(epsilon)
       <=[3 A_u^4 L_w^4/(2b_beta)] delta_R
                 Pi_R(min_(i<j)|X_i-X_j|_2<=sqrt(3)epsilon R)
       <=C_(gamma,u,w,beta) delta_R epsilon^(gamma/3).    (FCB6)

This proves FCB1. In particular,

    lim_(epsilon down to 0) limsup_(R->infinity, R in E_gamma)
       [Gamma_R-Gamma_R^macro(epsilon)]/delta_R=0.        (FCB7)

The division is legitimate: at every sufficiently large fixed R,
the diagonal fourth kernel and positive source make delta_R>0.
The outer-free-box limit is taken before varying R or epsilon.

## 6. Precisely what the composition strengthens

The all-scale mesoscopic theorem remains unchanged: its
sqrt(chi_R)/log(2+chi_R) cutoff and O(log^(-2)chi_R) loss hold at
every sufficiently large real R under their weaker inputs. FCB6
adds a fixed macroscopic cutoff on a particular positive-density
record set, using the stronger BC growth/flow structure. It does
not replace the all-scale assertion.

Because 0<=delta_R<=1, a positive liminf of Gamma_R *along E_gamma*
allows one fixed epsilon>0 for which Gamma_R^macro(epsilon) also
has positive liminf there. The converse is immediate from
Gamma_R^macro<=Gamma_R. The same statement holds for a positive
limsup on that record set after restricting to an appropriate
subsequence. The value of epsilon may depend on the unproved
positive lower amplitude. If Gamma_R is positive only on some
unrelated branch, BC supplies no intersection with that branch.

No relative error with denominator Gamma_R follows from FCB7
unless an additional lower comparison Gamma_R>=c delta_R is
proved on the relevant scales. No such comparison is assumed or
obtained here. Likewise BC's nonzero normalized fourth kernel
does not force a positive connector coefficient: the known
pointwise inequality has the upper-bound direction i_eta<=C K4.

Thus the new peer result genuinely permits a macroscopically
separated formulation of the connector amplitude task on its
record scales. It neither proves that task nor transfers the
defect-normalized endpoint probability to the original component
count law Q_uv/Q_p. The original positive amplitude, fixed-power
normalization, full field limit and conformal requirements remain
open.
