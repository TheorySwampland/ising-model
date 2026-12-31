# A separating-plane obstruction to a recordwise tree-port comparison

Ising 3.3.3, 2026-10-07 UTC. The complete independent
[review](review-separating-cycle-port-obstruction.md) accepts EP1–EP23
at their stated single-record and selected-radius scopes. The initial intake is commit
`76bb137fbaa4b37527ad948e6eb10d8d02e0b08a`; the concurrent source refresh
is `e539912cf0114839dc64fb69c521e57ed8b36bd0`, both in TheorySwampland/ising-model.
The frozen 332-line v1 is retained unchanged at SHA-256
`817e0e0ed7295bcff3b748f61401074f0a6fe80457abb4491175afb6295281c1`.
The separate intake audits record the complete peer reading scopes.

The concurrently published Ising 3.3.1 connected-support-separator-
obstruction.md, CS5–CS8 (blob `e2218f4c065c20de88f7dc87c649df3b79135197`),
already contains the exact connected-current color count and general
cycle formulas. It also proves failure of factor two for a uniform
critical cubic support with reflected point roots. Those formulas were
independently derived in v1 before this refresh, and are explicitly
credited to that published source here. The additions in this note
are an unbounded ratio at one fixed coupling, whole macroscopic smooth
source sums, horizon-small contact, and the high branch-density comb
variant below. These are not claims of priority for the shared count
or of a contradiction to the concurrently published low-branch budget.

This note proves an obstruction to extending LM6 of Ising 3.3.1 from
trees to arbitrary complete component supports. The querying set in
the obstruction really separates the two sources. It can be the
intersection of a positive-probability component record with the
actual coordinate plane of the original critical three-dimensional
model, with fixed smooth macroscopic source shapes and the original
coupling. The comparison fails even on records whose normalized
contact is small at the proved HE clearing horizon, including records
with limiting induced branch density 1/4. Their aggregate
importance is a different question: the displayed records have an
exponentially vanishing entropy contribution. No failure of HE5, no
positive critical fourth amplitude, and no non-Gaussianity follows.

## 1. The exact proposed comparison and its measure

For a finite connected induced support S, let W_S(a,b) be the sum of
weights of two full currents on S with boundaries (a triangle b, empty),
whose positive total support is connected and spans S. Repeated marks
remain marked roots. Write W_S(a,a)=W_S(0), independent of a in S.
For deterministic nonnegative sources u,v and p=1_Pi define

    A_uv=sum_ab u_a v_b W_S(a,b),
    A_up=sum_az u_a p_z W_S(a,z),
    A_vp=sum_bz v_b p_z W_S(b,z),
    A_p=sum_zz' p_z p_z' W_S(z,z').                         (EP1)

Only the restriction of each source to S enters these expressions.
For the full original graph H, C_uv=E_H M_u M_v and V_p=E_H M_p^2.
The endpoint law Q_uv chooses ordered endpoints with probabilities
u_a v_b G_H(a,b)/C_uv, then independent full currents with boundaries
(ab,empty). It retains the entire positive-total-current component.
The plane law Q_p includes equal endpoint labels. Exactly

    Q_uv(C=S)=A_uv Z_(H\S)^2/(C_uv Z_H^2),
    Q_p(C=S)=A_p Z_(H\S)^2/(V_p Z_H^2),
    L_uv(S)=(V_p/C_uv) A_uv/A_p.                           (EP2)

The density describes the positive-plane-contact submeasure without
renormalizing its mass. The corresponding definitions apply to Q_up,
Q_vp and their densities relative to Q_p, with C_up,C_vp as their
original normalizers. The tree theorem LM6 is

    A_uv A_p <= 2 A_up A_vp.                              (EP3)

Equivalently, with its exact normalizers, it gives

    L_uv <= 2 [C_up C_vp/(C_uv V_p)] L_up L_vp.

We shall disprove replacement of 2 by any fixed finite constant on
general separating-plane supports. The normalizer in this display
cannot repair the obstruction: it cancels algebraically to (EP3).

## 2. A useful exact connected-current count

All edges in the construction have one fixed coupling beta>0. Put

    t=tanh(beta), r=t^(-1), A=sinh(beta)^2,
    B=sinh(beta)cosh(beta)=Ar,
    A=t^2/(1-t^2).                                        (EP4)

If m=n_1+n_2 is a fixed total current, let M=sum_e m_e and let v be
the number of vertices of its connected spanning support. Temporarily
label its M parallel copies. The mod-two incidence map of this
connected multigraph has rank v-1. For any prescribed even first-
current boundary the number of allocations of copies to the first
color is exactly 2^(M-v+1). When the total boundary is ab, imposing
the first boundary ab then imposes empty second boundary. Consequently

    W_S(a,b)=2^(1-|S|)
       sum_(partial m=ab, supp m connected spanning S)
                    product_e (2 beta)^(m_e)/m_e! .       (EP5)

The formula also holds for a=b. Factorials account for the passage
from labeled copies to the original integer occupations. All sums
are nonnegative and absolutely convergent. On a fixed occupied simple
edge graph, summing a positive even total occupation gives 2A on an
edge; summing an odd total occupation gives 2B. A graph with e occupied
edges therefore has the common additional factor 2^(e-v+1), followed
by its allowed total-parity sum with odd/even ratio r. For a spanning
tree this factor is one; for a simple spanning cycle it is two.

## 3. The cycle coefficients, including the repeated-mark sector

Let C_n be a simple cycle of length n>=4, and let d in {0,...,n-1}
be the oriented cyclic distance between two marks. Every connected
spanning occupied edge set is either the full cycle or one of its n
spanning paths. Of the paths, d omit an edge of the first arc and
leave an odd source path of length n-d; n-d leave an odd source path
of length d. The two total-parity choices on the full occupied cycle
are the two arcs. Equation (EP5) gives exactly

    W_d=A^(n-1)[(d+2A)r^(n-d)+(n-d+2A)r^d],
    W_0=A^(n-1)[n+2A(1+r^n)].                             (EP6)

The first formula includes d=0 and equals the second formula there.
In particular the diagonal/root sector has not been dropped. As a
separate check of that sector, with every cycle edge present the
two individual even-current parities are empty or the whole cycle.
The four choices have total weight 2A^n+2B^n, exactly its contribution
to (EP6). The n spanning trees contribute n A^(n-1).

By rotation invariance every row of (W_Cn(z,z')) has the same sum.
Set

    R_n=sum_(d=0)^(n-1) W_d/W_0
       =1+ 2 sum_(j=1)^(n-1)(j+2A)t^j
                    / [n t^n+2A(1+t^n)].                 (EP7)

This notation R_n is a dimensionless row ratio, not the bulk scale.
Since the denominator is at least 2A,

    1 <= R_n <= C_beta := (1+t)^2/[t(1-t)],
    R_n -> C_beta as n->infinity.                         (EP8)

Indeed the upper bound is
1+A^(-1)sum_(j>=1)j t^j+2sum_(j>=1)t^j; inserting (EP4) reduces it
to C_beta. The same sums and n t^n->0 prove the limit. No numerical
value or approximation to beta_c is used.

## 4. An exact separating-set counterexample with whole source sums

Attach two disjoint finite tree paths to one vertex z of C_n, meeting
each other and the cycle only at z. Call them the plus and minus
stems. Let their total number of edges be m. Take any nonzero
nonnegative u supported in the plus stem away from z and any nonzero
nonnegative v in the minus stem away from z. The querying set is
the whole cycle, with p identically one there. Removing it separates
every u vertex from every v vertex. Let d_x be the stem distance to z,
and put

    U=sum_x u_x r^(d_x), V=sum_y v_y r^(d_y),
    W_*=A^m W_0.                                         (EP9)

Every stem edge is a bridge and must be occupied in a connected
spanning record. The bridge parity is fixed by the source boundary:
its two-current weight is A with no separated source and B on the
marked path to z. The cycle receives the remaining source parity.
This gives, with no inequality,

    W_S(x,y)=W_* r^(d_x+d_y),
    W_S(x,z')=A^m r^(d_x) W_Cn(z,z'),
    W_S(z',z'')=A^m W_Cn(z',z''),
    A_uv=W_* U V,       A_up=W_* U R_n,
    A_vp=W_* V R_n,     A_p=W_* n R_n.                   (EP10)

The variables x,y belong to opposite stems and z',z'' to the cycle.
The extra letters U,V in (EP9) are source sums, not spin variances.
They cancel in the comparison:

    A_uv A_p/(A_up A_vp) = n/R_n >= n/C_beta -> infinity. (EP11)

Thus no support-independent coefficient works in (EP3), even though
the querying set is a separator and includes all of its vertices with
equal weights. The statement holds uniformly over every nonzero
choice of the two stem source profiles. It does not depend on two
fixed endpoint marks.

## 5. Original critical three-dimensional realization

We now use beta=beta_c in the actual infinite critical free state.
Choose once and for all a nonnegative smooth function psi supported
in (-1,1)^3, with psi(0)>0, and define the fixed shapes

    u(x)=psi(x-3e_1),  v(x)=psi(x+3e_1),
    u_R(x)=u(x/R),     v_R(x)=v(x/R).                     (EP12)

One may take psi even in x_1 if reflection matching is desired. The
counterexample does not use such matching. Let R run through the
integer square-root-contact radii, set k_R=floor(R^(1/4)), and restrict
to R large enough that k_R>=3. In the plane x_1=0 take the lattice
perimeter of the square [0,k_R]^2 in coordinates (x_2,x_3), based at
z=(0,0,0). Its length is n_R=4k_R. Attach the two normal axis stems
from z to plus and minus 4R e_1. Denote this finite vertex set by S_R.

The induced nearest-neighbor graph on S_R is precisely that square
cycle and these two stems. Opposite sides of the square are separated
by at least three lattice spacings; the stems meet its plane only at
z. There are no hidden chords or edges between the stems and other
cycle vertices. All retained edges have their original beta_c, and
all crossing occupations are zero in the event C=S_R.

For every fixed L>=8, the original patch Pi_(LR) meets S_R in exactly
the whole cycle. It separates the two stem sources. The restrictions
of (EP12) to the stems are nonzero, since the points plus and minus
3R e_1 have coefficient psi(0)>0. Their shapes and ambient plane
weights are unchanged as R varies. Equation (EP11) therefore disproves
the original-state recordwise likelihood comparison on these actual
records, with divergence at least c R^(1/4).

At each fixed R these records have positive mass under Q_uv, Q_p,
Q_up and Q_vp. Internally all the displayed weights are positive.
In a containing free box, if E_inc(S_R) is its set of incident lattice
edges, the normalized spin partition representation gives

    Z_H <= exp(beta_c |E_inc(S_R)|) Z_(H\S_R).

Hence the common exterior ratio in (EP2) has a strictly positive
lower bound at this fixed R, uniform over containing boxes. The
normalizers converge to positive original-state quantities. The
standard closed-record exhaustion thus gives positive original-state
probability of this exact S_R. There is no lower bound uniform in R.

In fact these records are in the small-contact region of the proved
growing horizon. On the selected radii the inspected SQ/HE inputs give

    chi_R >= c R^(3/2),      a_R=(R+1)/chi_R <= C R^(-1/2),
    delta_R >= c R^(-3/2),  T_R=delta_R^(-1/336)
                                         <= C R^(1/224).

Their deterministic contact count is n_R. Consequently

    a_R n_R <= C R^(-1/4) ->0,
    T_R a_R n_R <= C R^(-55/224) ->0.                    (EP13)

Given this component support, its probability of avoiding the
independent plane marks at rate a_R up to T_R is exactly
exp(-T_R a_R n_R), which tends to one. This is a conditional statement
on a rare fixed support record; it is not a lower bound on the
unconditional uncleared covariance.

## 6. Its entropy and low-moment masses nevertheless vanish

This calculation keeps the original exterior factor and rules out an
overinterpretation of (EP13). Put e_R=8R+n_R. The unicyclic graph S_R
has exactly e_R vertices and e_R internal edges. Its full lattice
collar therefore has 6e_R-2e_R=4e_R crossing edges. Its normalized
zero-field current partition function is

    Z_(S_R)=cosh(beta_c)^(e_R)(1+t^(n_R)).

Restrict every crossing edge to even occupation in the sourceless
current expansion. This positive subseries proves in every containing
free box with the full collar

    Z_H >= Z_(S_R) Z_(H\S_R) cosh(beta_c)^(4e_R),
    Z_(H\S_R)^2/Z_H^2
       <= cosh(beta_c)^(-10e_R)/(1+t^(n_R))^2.            (EP14)

The fixed smooth source coefficients are bounded. Their geometric
stem sums satisfy U,V<=C r^(4R). Formula (EP6) gives W_0<=C'_beta B^n,
because n t^n is bounded. With m=8R in (EP10),

    A_uv <= C_(beta,psi) B^(e_R).

The actual selected-scale covariance lower bound is
C_R>=c R^6 h_R>=c R^(9/2), where h_R is the SQ axial value. Apply
(EP2) and (EP14), first exhaust the free outer boxes at this fixed R,
and set

    kappa=t(1-t^2)^4 in (0,1).

This gives the actual atom bound

    Q_uv(C=S_R) <= C R^(-9/2) kappa^(8R+n_R).            (EP15)

Moreover V_p/C_R<=C_L R^(-2), and (EP10) gives

    L_uv(S_R) <= C_L R^(-2) r^(8R)/(n_R R_(n_R)),
    log_+ L_uv(S_R) <= C_L R.

Thus its contribution to the exact unrenormalized entropy is

    E_(Q_p)[L_uv log_+L_uv; C=S_R]
       =Q_uv(C=S_R) log_+L_uv(S_R)
       <= C_L R^(-7/2) kappa^(8R+n_R) ->0.              (EP16)

The equality is the component density identity, not an entropy
comparison of parity-singular full currents. One can likewise retain
the explicit low-moment budget. If

    1<=q<=q_lo:=2+4 log(1-t^2)/log t,
    b_q=t^(2-q)(1-t^2)^4 <=1,

then the same calculation gives

    E_(Q_p)[L_uv^q; C=S_R]
       <= C_(q,L) R^(-2q-5/2) n_R^(1-q)
                       b_q^(8R) kappa^(n_R) ->0.        (EP17)

These bounds concern the displayed single support per radius, not
the sum over all unicyclic or multiply connected supports. A general
family requires its actual combinatorial and exterior-mass budget.

## 7. A high branch-density variant outside the new low-branch class

The concurrent low-branching-support-budget.md (LB) proves an averaged
vanishing likelihood moment for all original supports with induced
branch count at most epsilon_*(|S|-1), for one fixed epsilon_*<1/12.
The unadorned stems in Section 5 have only one branch vertex, so LB
already removes that whole low-density class from its unresolved
count-entropy contribution. This distinction motivates the following
variant; it does not weaken the validity of that published theorem.

Keep the same cycle, plane, fixed smooth sources and two axis stems.
Let j_R=floor((4R-1)/3). To each stem, at each of its internal points
plus or minus 3j e_1, 1<=j<=j_R, attach one leaf in the plus e_2
direction. Call the new induced support S_R^comb. The leaf coordinates
are (plus or minus 3j,1,0). They have normal distance at least three
from the plane and are mutually separated along either stem by three.
A leaf has exactly one nearest neighbor in the support, its parent.
There are no leaf-to-cycle, leaf-to-other-stem, or leaf-to-leaf edges.
Since 3j<=4R-1, every attachment is at an internal stem vertex.
Thus the two off-plane branches are induced trees and all cycle and
separator properties from Section 5 remain valid.

With n=n_R, their combined number of edges, total support size and
induced branch count are exactly

    m_R=8R+2j_R,       |S_R^comb|=|E(S_R^comb)|=m_R+n,
    B(S_R^comb)=1+2j_R,
    B(S_R^comb)/(|S_R^comb|-1) -> 1/4.                    (EP19)

The origin has degree four; the 2j_R attachment vertices have degree
three; all other vertices have degree one or two. Therefore, for all
sufficiently large R, these records lie outside every threshold
epsilon_* allowed in LB17, since that theorem chooses epsilon_*<1/12.
This is a statement about membership in the class remaining after
that particular low-branch removal, not a lower probability bound
for the comb subfamily.

The bridge proof of (EP10) works without alteration on arbitrary
tree branches meeting only at z: one query has one source in each
branch, so precisely the unique paths from those sources to z carry
odd/even bridge weight B, while all other bridges carry weight A.
For the full actual restrictions of the smooth sources define

    U_comb=sum_(x in plus tree) u_R(x) r^(dist_tree(x,z)),
    V_comb=sum_(y in minus tree) v_R(y) r^(dist_tree(y,z)),
    W_*^comb=A^(m_R) W_0.

They are nonzero because the axial points plus and minus 3R e_1
remain present. Replacing U,V,W_* in (EP10) by these expressions
gives exactly

    A_uv A_p/(A_up A_vp)=n_R/R_(n_R) -> infinity.          (EP20)

Thus all leaf source weights, as well as every axial source weight,
are summed and cancel. No source is chosen after observing currents.
At each tree depth there are at most two vertices. The largest depth
is at most 4R, and the weaker bound 4R+1 is also sufficient. Geometric
summation therefore gives

    U_comb,V_comb <= C_(beta,psi) r^(4R+1).

The original plane contact count is still exactly n_R. In particular
both bounds (EP13), including the actual horizon exponent -55/224,
hold unchanged. All edges still have the one original coupling.

The finite collar and internal partition count remain unicyclic:
with e=m_R+n_R, there are exactly 4e crossing edges and
Z_(S_R^comb)=cosh(beta_c)^e(1+t^n_R). Consequently (EP14) holds
with this new e. Since m_R>=8R and r>1, the last source bound gives

    A_uv <= C_(beta,psi) A^(m_R) r^(8R) B^(n_R)
           <= C_(beta,psi) B^(m_R+n_R),
    L_uv(S_R^comb) <= C_L R^(-2) r^(m_R)/(n_R R_(n_R)),
    log_+ L_uv(S_R^comb) <= C_L R.                        (EP21)

Fixed factors r^2 from the harmless 4R+1 bound are included in the
constants. They may depend on beta_c, the fixed profile psi and,
where displayed, fixed L; none depends on R or n_R. Original
normalizers C_R,V_p have not changed because only the specified
component record, rather than either source experiment, was changed.
The original-law atom and its entropy contribution thus satisfy

    Q_uv(C=S_R^comb) <= C R^(-9/2) kappa^(m_R+n_R),
    E_Qp[L_uv log_+L_uv;C=S_R^comb]
                    <= C_L R^(-7/2) kappa^(m_R+n_R).      (EP22)

For the same range 1<=q<=q_lo in Section 6,

    E_Qp[L_uv^q;C=S_R^comb]
      <= C_(q,L) R^(-2q-5/2) n_R^(1-q)
                             b_q^(m_R) kappa^(n_R) ->0.  (EP23)

The full-collar upper bound and strictly positive lower atom bound
are first applied in genuine finite boxes at fixed R, and then
passed to the original state exactly as before. These are single-
record estimates. They neither sum all supports of branch density
near 1/4 nor control the remaining reference count law. In particular
(EP19)–(EP23) coexist with LB21a, which assigns asymptotically full
bulk mass to the entire high branch-density remainder.

## 8. Consequence and exact remaining task

The construction rules out any universal recordwise bound

    L_uv <= K [C_up C_vp/(C_uv V_p)] L_up L_vp             (EP18)

with fixed K on all original positive-contact supports, even after
restricting to a true separating plane and to records with
T_R a_R |C intersect Pi| tending to zero. The bound fails with fixed
smooth bulk profiles, a fixed ambient plane indicator, and no change
of beta_c. It cannot be restored merely by replacing a tree path by
a separator or by asserting an arbitrary-cycle analogue of LM6.

The example does not rule out an averaged inequality with a controlled
error, a size- or topology-dependent factor whose original-law budget
is summable, or direct control of the entropy on the uncleared region.
Equations (EP15)–(EP17) show why it does not disprove HE5. The newer
contact-count-entropy-reduction.md further shows that
the weaker entropy of the pushforward count density is sufficient;
the displayed recordwise obstruction does not refute that criterion.
A successful argument must still control the remaining original-law
count subdensity, or prove another sufficient averaged bound.
Spin-posterior estimates
from CR/AL do not supply that change of measure by themselves.

## 9. Provenance and checking scope

The exact component density is plane-vacuum-clearing (53)–(55), blob
`f858933975587f6cb144c791107958c9fa82beb7`. The tree comparison is
component-likelihood-low-moment-budget LM4–LM8, author blob
`3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555`. The original normalizers,
selected radius estimates, and T_R are horizon-entropy-clearing-criterion
HE1, HE10, HE13–HE14, HE22, blob
`fdd4af53822352f0f48a36c21ba772cb2671ea10`. All three source texts were
read at their relevant full proof scopes; both target authors and
both companion reviews were read completely. The attached source
audit lists the other prerequisite proofs actually read.

The shared color count and general cycle formula in (EP5)–(EP6) are
also published as concurrent CS5–CS8, as credited at the beginning.
The complete CS author and review, and the complete LB, contact-count
entropy and induced-path authors and reviews at e539, were read before
composing this v2. The corresponding source intake gives exact hashes.
The high-branch comparison uses only LB17's explicit epsilon_*<1/12;
it does not require the infrared numerical certificate used in the
peer's fixed ten-cycle example or the proof of its scalar path gap.
Equations (EP7)–(EP23) and their stated scope are the present
reconstruction and extension. Exploratory finite graph enumerations
first rejected a nonseparating
four-cycle extension and then motivated the construction. None is a
premise of this proof. The explicit cycle count, geometric series,
bridge factorization, induced-graph collar count, and original-law
mass calculation provide its exact verification. No unspecified
continuum law, power-law ansatz, new thermodynamic limit, or entropy
limit interchange is used.


Publication provenance: the reviewed v2 is 21,720 bytes / 460 lines,
SHA256 b2fe379f22f8aa0e80eca0d45361db259d939d087a48650a2f68e2cccbb066b0,
Git blob 2061891b10cf27910f714434e5f781c8faa9b433. Adoption changes
only the opening status and adds this paragraph; no mathematical
formula or scope was changed. The [two complete intake audits and
exact source manifest](../input/component-entropy/README.md) retain
the original reading boundaries, concurrent CS attribution and the
v1-to-v2 changes. The independent [exact checker](../checks/separating-cycle/check_cycle_and_geometry.py)
and its [output](../checks/separating-cycle/check_cycle_and_geometry.json)
are preserved byte for byte.
