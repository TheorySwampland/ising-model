# Actual FK contacts, original-history entropy, and a finite geometric obstruction

Unit **Ising 3.3.8**. Batch **22**. Date: **2026-10-12 UTC**.

Authors: **/root/remote_intake** and **/root/linear_response**.
The latter supplied the mixed-pin interpolation route in Section 6;
the former derived and wrote the contact coupling, partition contact
identity, complete cactus construction, and the combined scope, and
independently checked the supplied interpolation route before writing it.
This is author work, not a review of EP20, PB18, SL19, or another unit.
Independent review of this complete manuscript is a separate task.

## 0. Result and exact remaining question

For the actual upper versus deleted FK prefix experiment of EP20,
the relative entropy is bounded by an actual FK contact count. A
counted query must be open in the independent original FK sample and
belong to a cluster containing an open edge of the actual deleted set
K. Both the original history distribution and the original FK law
remain in this estimate. A second bound measures genuine outside
connections between endpoints of K. A third, using actual mixed-spin
pins, pays an explicit covariance potential at every fresh queried
endpoint. None of these costs is silently declared small.

There is a finite obstruction to obtaining sublinear entropy from
bounded degree, a fixed finite coupling, and the original ordered
source/history formula alone. On a binary tree whose edges are
replaced by four-cycles, with a single fixed coupling and leaf source,
the original source/history average of the entropy of an m-query
prefix is at least a fixed positive constant times m. This holds for
the actual parity exploration with all zero queries retained. Its
proof does not condition on a rare history: every history for each
relevant source pair retains the required outside edges.

This graph family is an abstract finite cactus graph family. It is
not the original critical nearest-neighbor model on Z^3, and the
source is not the full Gaussian source. The result therefore leaves
open entropy control that uses those additional geometric and source
properties. It also does not refute a linear bound on early response:
entropy control is a sufficient route in EP20, not a proved necessary
condition for such a response bound. No positive macroscopic outside
feedback, pure-power field normalization, all-mesh field limit, or
Möbius covariance is obtained here.

## 1. Keep the two laws and the actual prefix

First use a finite free zero-field Ising graph with nonnegative finite
couplings J_e. Zero-coupling edges can be omitted. Parallel edges are
allowed; loops have constant spin interaction and cause no difficulty.
Write
\[
 t_e=\tanh J_e,\qquad p_e=1-e^{-2J_e}=\frac{2t_e}{1+t_e}.
 \tag{PG1}
\]
Fix a deleted edge set K and put F=E\setminus K. The lower law Q is
the genuine free FK law on F, with all vertices retained. The upper
law P is the F-marginal of the original free FK law \(\varphi\) on E.
Thus P is obtained by restricting an original sample; Q is obtained
by deleting the couplings before sampling. They are different laws.

Fix the independent seed and a predictable rule querying distinct
edges in F. Its first m queried labels and bits form \(\mathscr F_m\).
On a finite graph a completed scan is padded by a deterministic end
symbol. Let P_m,Q_m denote the two actual prefix distributions and
\[
 H_{K,m}=D(P_m\Vert Q_m).
 \tag{PG2}
\]
Every compatible finite bit prefix has positive probability in both
laws. Conditional open probabilities at the next edge are denoted
by s_j in P and r_j in Q. The common rule adds no likelihood factor
for the selected label. FK conditioning and monotonicity give
\[
 t_e\le r_j\le s_j\le p_e,
 \qquad
 H_{K,m}=E_P\sum_{j<m}\operatorname{kl}(s_j\Vert r_j).
 \tag{PG3}
\]
For a loop after the common open-prefix contractions, r_j=s_j=p_e.
For terminated steps the summand is zero. PG3 is the same exact
chain rule and the same physical laws as EP20; it is not a new
history measure or a replacement of its lower posterior by an upper
posterior.

For a full original FK sample \(\omega\), define
\[
 \begin{split}
 A_K^{\rm open}(\omega)
   &=\{v:\ v\text{ is an endpoint of an open nonloop edge in }K\},\\
 \mathcal C_K(\omega)
   &=\bigcup\{C:\ C\text{ is an }F\text{-cluster and }
                          C\cap A_K^{\rm open}(\omega)\ne\varnothing\},\\
 N_{K,m}(\omega)
   &=\sum_{j<m}\mathbf1\{\omega_{e_{j+1}}=1,
                          e_{j+1}\text{ has an endpoint in }\mathcal C_K\}.
 \end{split}
 \tag{PG4}
\]
Here the queried label is the label actually chosen from this
sample's original outside prefix. An open queried edge has either
both endpoints in this union or neither. Equivalently, its original
full FK cluster contains an open nonloop K-edge. The equality of
these descriptions follows by following a path until its first
K-edge: the segment before that edge uses only F. The open K-bits
and completed clusters in PG4 are proof observables, not extra
information revealed to the prefix rule. Always \(0\le N_{K,m}\le m\).

## 2. A finite coupling with a proved contact support

We first prove the coupling used below. Work on a finite graph H
with a free boundary condition and a second boundary condition
which identifies some vertices of a marked set A. All nontrivial
identifications of the second condition are inside A. The edge
parameters are identical in the two laws. There is a monotone
coupling \(\omega^-\le\omega^+\) in which every disagreeing edge has
both endpoints in the union of upper open clusters meeting A.

Here is a finite construction and a justification of its marginals.
Initially mark every vertex in A. Query an unqueried edge incident
to the current marked set, using a fixed tie-breaking order. Couple
its two conditional bits monotonically. Conditional FK monotonicity
applies at every stage: every lower revealed open edge is upper
open, every upper revealed closed edge is lower closed, and an
upper-open/lower-closed edge contracts the upper graph while deleting
the lower edge. These operations preserve the order of the two
remaining boundary conditions. If an upper-open edge reaches a new
vertex, mark that vertex. Continue until every edge incident to the
marked set has been queried, including its internal edges.

At that time all edges from the marked set to its complement are
closed in both configurations. The two conditional laws on the
unqueried complement are the same free FK law: all initial boundary
identifications and all differences between revealed bits are inside
the separated marked set. Complete that complement by one common
sample. The final marked set is exactly the union of the upper open
clusters meeting A. Thus a disagreement can occur only within it.

For clarity, the adaptive choice of an edge is not an assumption
about independence of the two exploration histories. The procedure
can be defined recursively on the number of remaining coordinates.
At any pair of partial records, choose the stated edge, couple its
two marginal conditional Bernoulli laws, and recursively couple the
two remaining conditional FK measures. For each value of one bit,
all branches for the other bit have that same measure as their
corresponding marginal. Summing these branches preserves the
required conditional marginal. Backward induction proves both
original FK marginals, including when the next chosen edge depends
on the upper record. The common terminal completion has the required
marginals because those remaining FK measures coincide. This also
proves the construction when A is empty: use a common full sample.

Apply this lemma at an actual compatible outside prefix. Delete its
closed edges and contract its common open edges in both laws.
Condition the upper law additionally on the K-bits, say
\(\omega|_K=\zeta\). Its law on the remaining outside edges is FK
with the boundary identifications induced by the open edges of
\(\zeta\). The lower law at the same prefix is free on that common
quotient. Mark the quotient vertices containing endpoints of open
nonloop K-edges. These are exactly the possible locations of the
additional identifications. If an open K-edge is already a loop in
the quotient, marking its vertex is harmless overcounting.

The lemma gives a coupling for every such \(\zeta\). A disagreement
at the next queried edge is upper-open and lies in an upper outside
cluster meeting these marked endpoints. Average the couplings over
the actual conditional upper distribution of \(\zeta\). Their lower
marginal is the same Q-law at this prefix for every \(\zeta\), so this
averaging preserves Q. Their upper marginal is precisely the
original upper law at the prefix. Therefore
\[
 0\le s_j-r_j
 \le P_\varphi\!\left(
      \omega_{e_{j+1}}=1,
      e_{j+1}\text{ meets }\mathcal C_K
                       \,\middle|\,\mathscr F_j\right).
 \tag{PG5}
\]
The conditioning in PG5 is the original outside prefix, not the
enlarged K-bit observation. K-bits were averaged with their exact
conditional law. The construction did not presume that law was
independent of the prefix.

## 3. Entropy paid by actual FK contacts

For \(0<r\le s<1\), the Bernoulli Jeffreys identity is
\[
 \operatorname{kl}(s\Vert r)+\operatorname{kl}(r\Vert s)
  =(s-r)\log\frac{s(1-r)}{r(1-s)}.
\]
In the FK interval in PG3 the odds ratio is at most
\[
 \frac{p_e(1-t_e)}{t_e(1-p_e)}=2.
\]
Both relative entropies are nonnegative, hence
\[
 \operatorname{kl}(s_j\Vert r_j)\le(\log2)(s_j-r_j).
 \tag{PG6}
\]
PG3, PG5, and the ordinary tower property under the actual upper law
now yield the contact bound
\[
 \boxed{H_{K,m}\le(\log2)E_\varphi N_{K,m}.}
 \tag{PG7}
\]
The upper expectation includes K-bits of the independent original
FK sample only in the contact indicator. Its queried prefix still
contains only F-bits. In particular PG7 introduces no \(|K|\) moment,
no conditioning on the K-bits in the final history experiment, and
no unidentified boundary or posterior comparison constant.

For a common bounded prefix stopping time \(\tau\le m\), pad after
stopping by the same deterministic end symbol in the two laws.
Its relative entropy chain is the sum over \(j<\tau\). The same
argument proves
\[
 H_{K,\tau}\le(\log2)E_\varphi N_{K,\tau},\qquad
 N_{K,\tau}=\sum_{j<\tau}\mathbf1\{
               \omega_{e_{j+1}}=1,\ e_{j+1}\text{ meets }\mathcal C_K\}.
 \tag{PG8}
\]
This stopping statement is bounded-horizon; no integrability of an
unbounded stopping time is asserted.

Now use the original ordered source/history prior, with a
nonnegative source w and \(V=\mu(\sum_xw_x\sigma_x)^2>0\):
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}V\,\pi_{x\to y}(h).
 \tag{PG9}
\]
The history is the actual terminal parity exploration, K=K_h
contains every queried edge including parity-zero queries, and the
diagonal pair has its single empty history. Let \(\rho\) be the
independent seed law. The fresh ordinary FK sample has law
\(\varphi\), independently of this full history and seed. Define
\[
 \overline H_m=E_{\nu\otimes\rho}H_{K_h,m},\qquad
 \mathfrak C_m=E_{\nu\otimes\rho\otimes\varphi}N_{K_h,m}.
\]
Since PG7 holds separately at every fixed history and seed,
\[
 \boxed{\overline H_m\le(\log2)\mathfrak C_m,
                   \qquad 0\le\mathfrak C_m\le m.}
 \tag{PG10}
\]
The same holds for the bounded stopping version. To improve EP20 by
this route one must now bound this exact occupation count, or its
relevant weighted version, under this exact product experiment.
The words "contact with K" alone are not such an estimate.

## 4. A partition identity that cancels isolated K-interactions

There is also a complementary bound using completed outside
connections. Fix K and let A be its set of endpoints. In an outside
configuration \(\omega|_F\), let \(\Pi_K(\omega)\) be the partition
of A induced by its genuine outside clusters. Put
\[
 r_K(\omega)=|A|-|\Pi_K(\omega)|.
 \tag{PG11}
\]
This is a connection rank, not the size of K and not the rank of a
newly imposed wired boundary condition. It counts the identifications
actually present in the completed outside sample.

Use the exact density of EP20/PT16:
\[
 D_K(\omega)=E_\epsilon\prod_{\{u,v\}\in K}
                 (1+t_e\epsilon_{C(u)}\epsilon_{C(v)}),\qquad
 \frac{dP}{dQ}=\frac{D_K}{E_QD_K}.
 \tag{PG12}
\]
Let \(\mu_K^0\) be the zero-field Ising law on vertex set A with only
the K-couplings present, and let
\[
 Z_K^0=E_{\xi\ {\rm iid\ fair\ on}\ A}
                          \prod_{e=\{u,v\}\in K}(1+t_e\xi_u\xi_v).
\]
For a partition \(\Pi\) of A, let \(E_\Pi\) be the event that spins
are equal within each block. Its iid probability is \(2^{-r}\),
where \(r=|A|-|\Pi|\). The iid law conditioned on \(E_\Pi\) assigns
independent fair signs to the blocks. Changing from that iid law
to \(\mu_K^0\) gives the exact identity
\[
 D_K(\omega)=Z_K^0\,2^{r_K(\omega)}
                             \mu_K^0(E_{\Pi_K(\omega)}).
 \tag{PG13}
\]
Moreover
\[
 2^{-r}\le\mu_K^0(E_\Pi)\le1.
 \tag{PG14}
\]
To prove the lower bound, impose the r equality constraints of a
spanning forest of the partition blocks, one at a time. Given
earlier equality constraints, the spin law is a zero-field
ferromagnetic Ising law on the corresponding quotient. A new
equality has probability \((1+G(u,v))/2\ge1/2\); nonnegativity of
this zero-field correlation follows directly from the positive
high-temperature expansion. Multiplying the r lower bounds proves
PG14. This proof remains valid with parallel edges and loops.

Write \(I_K=\log(D_K/Z_K^0)\). PG13--PG14 show
\(0\le I_K\le(\log2)r_K\). Because
\(dP/dQ=e^{I_K}/E_Qe^{I_K}\), data processing from the complete
outside sample to the actual prefix yields
\[
 \begin{split}
 H_{K,m}&\le D(P\Vert Q)
       =E_PI_K-\log E_Qe^{I_K}\\
       &\le E_PI_K\le(\log2)E_\varphi r_K(\omega|_F).
 \end{split}
 \tag{PG15}
\]
Thus K-interactions with no random outside endpoint identifications
contribute only the constant \(Z_K^0\), which cancels from the
normalized density. For example, if the outside partition of A is
always discrete, P=Q even when K is large or contains cycles.

Order the distinct vertices of A as \(a_1,\ldots,a_q\). In each
outside cluster, every A-vertex except its first contributes one to
the rank. Consequently this completed cost has the exact form
\[
 E_\varphi r_K
   =\sum_{i=1}^q P_\varphi\{a_i\longleftrightarrow_F
                                      \{a_1,\ldots,a_{i-1}\}\}
   \le\sum_{1\le i<j\le q}G(a_i,a_j).
 \tag{PG16}
\]
The connection in the equality uses only outside edges, sampled
under the original FK law. The inequality uses a union bound and
the original full FK connectivity identity. If K is the actual
random history set, these costs remain inside its original average.
In particular one may integrate
\[
 H_{K,m}\le(\log2)\min\{m,\ E_\varphi r_K\}
 \tag{PG17}
\]
without assuming \(E_\nu|K|<\infty\). Omitting the minimum and then
asserting a finite or small history average would require an
additional proof. PG15 also holds for the bounded stopping prefix.

## 5. A linear entropy lower bound in the actual finite history law

### 5.1. One fixed coupling and an exactly normalized leaf prior

Let \(T_n\) be the rooted full binary tree of depth n. Its vertices
at depth n are its \(2^n\) leaves. Replace every skeleton edge
\(e=(a,b)\), where a is the parent of b, by a four-cycle with two new
vertices \(u_e,v_e\) and edge set
\[
 \{a u_e,\ u_e b,\ a v_e,\ v_e b\}.
 \tag{PG18}
\]
Different cycles share only their skeleton articulation vertices.
The resulting graph is connected and has maximum degree six.
Give every edge the same coupling J, independent of n, defined by
\[
 t=\tanh J=\sqrt{\sqrt2-1}\in(0,1),\qquad
 T=\frac{2t^2}{1+t^4}=\frac1{\sqrt2}.
 \tag{PG19}
\]
Thus the incident coupling sum is at most \(b=6J<\infty\), uniformly
in n. No increasing coupling or changing finite-energy constant is
being used. Put \(w_x=1\) on the skeleton leaves and zero elsewhere.
Multiplying all these weights by \(V^{-1/2}\), if desired, makes
the source variance one and leaves the original prior PG9 unchanged.

The high-temperature correlation between the opposite gates of
one four-cycle is T. A source pair at skeleton vertices forces odd
parity across exactly the skeleton path between them. More
explicitly, the two edges in each two-edge arc have the same parity
because the intervening new vertex has no source. If their arc
parities are \(\alpha_e,\gamma_e\), the skeleton bit is
\(\alpha_e\mathbin\triangle\gamma_e\). Its boundary is the source
pair. On a tree there is exactly one such bit pattern: the simple
skeleton path. A path block therefore has arc patterns (1,0) or
(0,1), each of weight \(t^2\). A block off that path has patterns
(0,0) and (1,1), with weights 1 and \(t^4\). This proves both
factorization of the block parity choices under the actual source
law and
\[
 G(x,y)=T^{d_{T_n}(x,y)}
 \quad\text{for skeleton vertices }x,y.
 \tag{PG20}
\]
In particular distinct leaves with lowest common ancestor at depth
k have correlation \(T^{2(n-k)}=2^{-(n-k)}\). The number of ordered
leaf pairs with this ancestor depth is
\(2^k\cdot2\cdot(2^{n-k-1})^2=2^{2n-k-1}\). Hence
\[
 V=2^n+\sum_{k=0}^{n-1}2^{2n-k-1}2^{-(n-k)}
   =2^{n-1}(n+2).
 \tag{PG21}
\]
Under the original ordered-pair marginal in PG9, each depth
\(k=0,\ldots,n-1\) has probability exactly \(1/(n+2)\), and the
diagonal pairs have total probability \(2/(n+2)\). These probabilities
already contain the source correlation and the full denominator.

### 5.2. The actual exploration retains an edge in every descending block

Use precisely the parity-source algorithm of EX: at its active
source, query unqueried incident edges in a fixed order until an
odd edge is found; keep every zero query in K; traverse the odd
edge, toggle the residual sources, and stop when the active source
reaches the other source y. This is an ordinary deterministic
ordering instance of that algorithm on the finite graph, not a
new measure on completed paths.

Choose the order once as follows. At each skeleton vertex, all
incidences belonging to child blocks precede all incidences
belonging to its parent block. Within these groups choose a fixed
child order and a fixed u-before-v order. At a new degree-two
vertex choose any fixed order. These orders do not depend on the
source pair, the sampled parity configuration, or the revealed
history. They are consistent restrictions of the same rooted
infinite cactus ordering to every finite n. For the ordered pair
(x,y), begin at x as in the rooted source-pair law; for x=y use
the required empty history.

Fix distinct leaves x,y and any parity configuration having their
boundary. Let their lowest common ancestor have depth k and let
\(d=n-k\) be the number of blocks on the downward segment from that
ancestor to y. The following claim holds for every actual terminal
history of this configuration:

**Each of those d descending blocks has an outside edge f at its
child gate, on the zero arc, while its two odd-arc edges belong to K.**

We prove the claim including all possible off-path excursions.
For a descending skeleton block \(e=(a,b)\), the parity description
above says exactly one two-edge arc is odd and the other is zero.
Removing the block separates the child subtree containing y from
the part containing x. Every odd trail entering that subtree must
use the unique odd arc, and it cannot later leave through this
block: its two odd edges have already been consumed, and the
remaining arc is zero. Thus the first visit to the child subtree is
permanent and reaches b along both edges of the odd arc. In
particular these two edges are queried odd edges in K. Before this
entry, no vertex in the child subtree has been visited by the trail.

Let f be the edge of the other, zero arc incident to b. The new
vertex on that zero arc has no odd incident edge and is not a
source, so it is never active. The algorithm cannot query f from
that endpoint. It remains to show that f is never queried from b.

If b=y the algorithm stops immediately, before making a further
query. Otherwise exactly one child block of b lies on the remaining
path to y. It has one odd arc, so an unqueried odd child incidence
will be available until the algorithm departs permanently toward
y. By the specified ordering, the search at b cannot reach a
parent incidence, including f, while that odd child incidence
remains available. Other child blocks may be empty or may carry
full even cycles. They may cause any number of genuine excursions,
with all of their actual zero queries retained. Such an excursion
is in a different skeleton subtree, must return to b if it is to
continue the trail to y, and cannot have entered the subtree of
the distinguished child without first returning to b. Consequently
it cannot remove the still available odd incidence of that child.
Finiteness and the source-parity invariant ensure that these
excursions finish and the odd child arc is eventually used.

After that departure the same cut argument prevents a return to b.
This proves that f is never queried from either endpoint. An
earlier zero query at a on the zero arc is allowed and is retained
in K; it does not affect the argument for its child-end edge f.
No assumption of vertex self-avoidance of the entire exploration
was made. The proof used only the unique odd skeleton path, the
actual fixed ordering, the source invariant, and the finiteness of
the graph.

Both the identity of f and the ordered list of these d blocks are
known from the ordered pair and its terminal history: the record
identifies the odd arc in every traversed block. No unqueried bit
or additional parity observation is needed to choose this list.

### 5.3. The two exact prefix laws and their entropy

For every configuration on a finite tree of articulation blocks,
\[
 k(\omega)=1+\sum_B\big(k_B(\omega|_B)-1\big),
 \tag{PG22}
\]
where each block retains all of its vertices. To prove this, attach
the blocks successively at their single shared vertex. Identifying
that vertex joins exactly one component of the new block to one
component of the graph already attached, independently of which
edges are open. This argument is unchanged when block edges have
been deleted and blocks are disconnected. Formula PG22 factors the
FK weight into block weights. Thus both the original upper FK law
and the genuinely K-deleted lower FK law have independent blocks,
for each fixed actual terminal history h.

On an intact four-cycle a single-edge upper open probability is
\[
 s_4=\frac p2\left(1+\frac{t+t^3}{1+t^4}\right)
     =\frac{t+t^4}{1+t^4},\qquad
 s_4-t=\frac{t^4(1-t)}{1+t^4}>0.
 \tag{PG23}
\]
The first equality is the Edwards--Sokal edge formula with the
cycle adjacent-spin correlation. On any remaining edge of a finite
forest, the free FK law is independent Bernoulli(t): using
\(k=|V|-|\omega|\) in its weight gives open probability
\(p/(2-p)=t\). In each descending block the two odd-arc edges have
been deleted. Its remaining block graph is a forest, and its f-edge
is still present by Section 5.2. Hence its lower f-bit has exactly
this Bernoulli(t) law. Deletions in all other blocks do not alter it.

For fixed h, query first the f-edges in the descending order, taking
\(\ell=\min\{m,d\}\) of them. If \(d<m\), complete the requested
prefix by the fixed ordering of all other remaining edges, excluding
edges already queried, and then the deterministic end symbol if
necessary. This is a predictable outside rule allowed to use h.
It uses a point-mass independent seed and makes no FK-bit-dependent
choice among the first \(\ell\) labels. Those first bits are from
distinct blocks. Their upper law is
\(\operatorname{Ber}(s_4)^{\otimes\ell}\) and their lower law is
\(\operatorname{Ber}(t)^{\otimes\ell}\). Therefore, with the fixed
positive constant
\[
 \kappa=\operatorname{kl}(s_4\Vert t)>0,
\]
data processing to these first bits gives, for every actual h of
the given ordered pair,
\[
 H_{K_h,m}\ge\kappa\min\{m,d\}.
 \tag{PG24}
\]
The labels are included in both prefix distributions; at fixed h
they are the same deterministic labels. The independence used here
is independence of the fresh FK blocks at fixed h. No independence
between h and its own source parity graph is asserted or needed.

Average PG24 with the exact probabilities in PG21, and average all
terminal histories by their original probabilities, which sum to
one separately at each ordered pair. For \(1\le m\le n\) this gives
\[
 \begin{split}
 \overline H_m
   &\ge\frac{\kappa}{n+2}\sum_{d=1}^{n}\min\{m,d\}\\
   &=\frac{\kappa m(2n-m+1)}{2(n+2)}.
 \end{split}
 \tag{PG25}
\]
In particular, when \(n\ge2m\), the original prior gives
\(P\{d\ge m\}=(n-m+1)/(n+2)\ge1/2\), so already
\[
 \boxed{\overline H_m\ge\kappa m/2.}
 \tag{PG26}
\]
All couplings, degrees, finite-energy constants, parity rules, and
source normalizers have been paid. The history law in both joint
prefix experiments is the same original \(\nu\); the lower
experiment does not resample a new history from its deleted graph.
Thus \(\overline H_m\) is exactly the relative entropy of those
two joint experiments with the common original history marginal,
as in EP20.

Taking n=2m and letting m grow proves the announced obstruction to
a uniform o(m) entropy statement based only on these general finite
hypotheses. The graph has exponential skeleton growth and the
chosen leaf source. These features have not been identified with
the geometry or the Gaussian source of the original Z^3 problem.
In particular this argument supplies no lower bound for the
entropy of the original critical Gaussian history experiment.

## 6. A mixed-pin spatial cost under the same experiment

This section follows the route supplied by /root/linear_response,
with the full conditioning, interpolation, and transcript argument
written and checked here by /root/remote_intake. It is part of our
joint authorship, not an independent review contribution.

Suppose the incident coupling sum in the original upper graph is
at most b, and set \(s=\operatorname{sech}^2b\). For each vertex z
define the deterministic, fixed-K potential
\[
 T_K(z)=\sum_{e=\{u,v\}\in K}J_e\,[G(z,u)+G(z,v)].
 \tag{PG27}
\]
Original loops can be omitted from this sum because their spin
interaction is constant. Keeping them would only increase the
bound. The correlation G is the original upper zero-field one.

Consider any actual mixed-spin pin assignment on a set A, and an
unpinned fresh vertex z. Interpolate the K-couplings as \(\lambda J_e\),
\(0\le\lambda\le1\), keeping outside couplings fixed. The derivative
of the conditional mean is
\[
 \frac d{d\lambda}\mu_{\lambda}^{A,\eta}(\sigma_z)
   =\sum_{e=\{u,v\}\in K}J_e
                   \operatorname{Cov}_{\lambda}^{A,\eta}
                                  (\sigma_z,\sigma_u\sigma_v).
 \tag{PG28}
\]
The fields induced by the pins may have both signs. We do not use
positive-field GHS for these fields.

In any ferromagnetic Ising law with arbitrary fields, condition on
\(\sigma_z=+1\) and \(-1\) and couple the remaining spins
monotonically. Including z itself, let the two coupled configurations
be \(\sigma^+\ge\sigma^-\). Pointwise,
\[
 |\sigma_u^+\sigma_v^+-\sigma_u^-\sigma_v^-|
       \le(\sigma_u^+-\sigma_u^-)+(\sigma_v^+-\sigma_v^-).
\]
Multiplying its expected version by
\(\operatorname{Var}(\sigma_z)/2\) and using the two-value covariance
identity gives
\[
 |\operatorname{Cov}(\sigma_z,\sigma_u\sigma_v)|
       \le\operatorname{Cov}(\sigma_z,\sigma_u)
          +\operatorname{Cov}(\sigma_z,\sigma_v).
 \tag{PG29}
\]
This remains true for a pinned endpoint, whose corresponding
difference and covariance are zero. Apply the arbitrary-field DSS
comparison in the already fully read SL19: each covariance on the
right is at most the zero-field covariance on the unpinned
remaining graph, and then at most the original upper G by
ferromagnetic zero-field monotonicity. Integrating PG28 proves
\[
 |a_+(z;A,\eta)-a_-(z;A,\eta)|\le T_K(z),
 \tag{PG30}
\]
where the two conditional means use the same actual pin assignment.
Also their difference is at most 2. The lower finite-energy bound
gives \(1-a_-^2\ge s\): even after conditioning all other spins its
local field has absolute value at most b, and averaging preserves
the interval \([-\tanh b,\tanh b]\).

For a Bernoulli spin with the two means, the elementary chi-square
bound on relative entropy yields
\[
 D\!\left(\frac{1+a_+}{2}\,\middle\Vert\,
           \frac{1+a_-}{2}\right)
 \le\frac{(a_+-a_-)^2}{1-a_-^2}
 \le s^{-1}\min\{4,T_K(z)^2\}.
 \tag{PG31}
\]
Here the first D denotes the relative entropy of the Bernoulli
laws with the displayed probabilities. This is a comparison of
actual conditional distributions, not a cross-law comparison of
two posterior square norms.

Use the ordinary Edwards--Sokal realization in each model: sample
the corresponding spin configuration and independent uniforms on
F, and set \(\omega_e=\mathbf1\{U_e\le p_e\}
\mathbf1\{\sigma_u=\sigma_v\}\). Enlarge the prefix record by all
these independent uniforms and by the spins at every queried
endpoint, retaining each fresh spin only once. At fixed uniforms,
seed, and earlier endpoint spins, the next query label is known
from the same original rule. Revealing its first and then second
fresh endpoint adds only the displayed spin values. Every
compatible enhanced record is exactly that collection of spin
pins: the previously generated bits and labels add no constraint
on unseen spins. This statement holds under both spin laws because
the Edwards--Sokal rule and the outside edge parameters are the
same. Uniforms themselves have the same independent law in both
experiments, so they add no relative entropy term.

Let \(\mathcal T_m\) be the set of distinct fresh endpoints queried
through stage m of this enhanced construction. There are at most
2m of them. Apply the entropy chain rule to the endpoint substeps
and PG31, then forget the added spins and uniforms. Data processing
gives the original FK-prefix bound
\[
 \boxed{H_{K,m}\le s^{-1}
 E_{\mu\otimes U}\sum_{z\in\mathcal T_m}
                               \min\{4,T_K(z)^2\}.}
 \tag{PG32}
\]
The outer spin law in PG32 is the original upper law, because it
is the numerator law of the enhanced relative entropy. It is not
an evaluation of the lower posterior as an upper optimal clue.
The same proof applies up to a bounded common stopping time.

Integrate PG32 with the original \(\nu\otimes\rho\). Its summand is
bounded by 4 and there are at most 2m summands, so this operation
requires no moment of K. It leaves the cost
\[
 s^{-1}E_{\nu\otimes\rho\otimes\mu\otimes U}
       \sum_{z\in\mathcal T_m}\min\{4,T_{K_h}(z)^2\}
 \tag{PG33}
\]
fully present. A query can deliberately be close to K, since h is
known before outside sampling. Neither decay with distance nor a
small average of PG33 follows from its notation. In particular no
summability of the critical squared two-point function is assumed.

## 7. Original critical passage and the payable interface

The finite bounds PG7, PG15, and PG32 pass to the original critical
free state in the fixed-K, fixed-prefix order used in PB18, SL19,
and PT16. Here are the additional details for these observables.
Fix a finite K, a seed, and m first. A deterministic binary rule of
depth m selects only finitely many possible edge labels. Exhaust
the lattice by free boxes containing K and all those possible
labels. The upper and genuinely deleted lower prefix probabilities
converge, and their common finite-energy lower bounds keep every
compatible denominator away from zero at this fixed horizon.
Thus the finite-prefix relative entropy converges.

For PG7, couple the free FK boxes monotonically to the original
free FK limit. The finitely many possible prefix bits stabilize
almost surely. A connection between a queried edge and an open
K-edge is witnessed by a finite open path, so its indicator
converges as the boxes increase. Hence the actual contact count
converges and is bounded by m. PG7 passes by bounded convergence.
The same reasoning applies to a bounded stopping rule. It does
not require observation of those completed paths by the rule.

For PG15, only the partition of the fixed finite endpoint set A
is needed. Its outside connection indicators converge in the same
monotone construction; its rank is bounded by \(|A|\) at fixed K.
Alternatively its exact finite-K density and equivalence are
already supplied by PT16/EP20. Both routes are fixed-K arguments,
not an average of an exponential bound in \(|K|\).

For PG32, use the actual fixed-source Edwards--Sokal and finite-pin
passage of SL19. At fixed K and possible query labels, the spin
conditional probabilities converge, their finite-energy bounds
remain valid, and the finite sums in PG27 converge to the original
upper G. The enhanced transcript cost has at most 2m terms bounded
by 4, so its expectation passes as well. The DSS use here is the
already stated finite mixed-pin comparison and its SL19 passage;
no new infinite-field comparison is assumed.

Only after these fixed-history statements integrate the original
history and seed. K is finite almost surely in the adopted critical
terminal experiment. PG7's cost is bounded by m, PG17 retains its
minimum with m, and PG32's cost is bounded by 8m/s. Dominated
integration therefore requires neither \(E_\nu|K|\) nor a tail
estimate for the parity exploration. Each source scale is fixed
during this passage. Nothing in this argument exchanges an unpaid
joint growing-source, growing-history, and finite-box limit.

For the research Gaussian normalization of PB18, write
\(F_* =\sup_z\mu(\sigma_zX)\) and
\(n_{\rm eff}=V/F_*^2\). EP20, used as an already frozen theorem,
then gives from PG10
\[
 \frac{E_{\nu\otimes\rho\otimes\varphi}\sum_{j<m}q_j}{V}
 \le\min\left\{\frac{\mathcal R}{V},\frac{4m^2}{n_{\rm eff}},
       \frac{8m}{s^2n_{\rm eff}}
          \left(\frac{\log2}{2}+(\log2)\mathfrak C_m\right)\right\}.
 \tag{PG34}
\]
Here \(q_j\) and \(\mathcal R\) are the exact lower-variance drift
and total outside budget of PT/PB/EP. The source/history normalization
is unchanged. A bound \(\mathfrak C_m=O(1)\) would give a linear
early budget through this route. More generally
\(m(1+\mathfrak C_m)=o(n_{\rm eff})\) suffices for vanishing normalized
early response. Neither statement about \(\mathfrak C_m\) is proved
for the original Gaussian critical experiment here. PG25 shows why
such a claim cannot be inferred from the general finite hypotheses
alone. The partition cost or the spin potential may instead be
inserted in EP, with their actual expectations fully retained.

For EP's bounded stopping theorem with a deterministic endpoint
response cap \(a_h\) at each fixed history and seed, insertion of
PG8 gives a term proportional to
\(E_{\nu\otimes\rho}[a_h(c_0+(\log2)E_\varphi N_{K_h,\tau})]\),
where \(c_0=(\log2)/2\). The product remains inside the original
history average. An expected random endpoint cap is not a
deterministic cap in EP's exponential estimate, and the two
expectations cannot be separated without an additional argument.

## 8. Sources, actual reading, formation, and execution record

The following are the actual source versions read for this work.
"Complete" refers to continuous coverage of the displayed main
text, including recovery of any clipped earlier display. Reading
an existing report, source record, or review is not a new independent
mathematical review of its underlying paper or manuscript.

| Source | Exact identity and actual range | Use |
|---|---|---|
| PB18, `work/pinned-prefix-budget-batch-18.md` | Complete 746 LF; SHA256 `715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406`; Git blob `90601621a72a9435522d2fb255ba101c73c89f33` | Same original experiment, signed-free finite setup, quadratic budget, critical normalization and ordered limits. |
| SL19, `work/spin-lifted-prefix-budget-batch-19.md` | Complete 707 LF; SHA256 `643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a`; Git blob `af513d9412833c5f0cb9fdd2cd2314482fc7936e` | Actual spin observer, arbitrary-field DSS comparison, finite energy, and fixed-source passage. |
| EP20, `work/entropy-paid-early-response-batch-20.md` | Complete frozen 519 LF; SHA256 `af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428`; Git blob `934932fc5455aa6f951dc22812f95426f55f35b1` | Prefix entropy definition, entropy-paid response theorem, bounded stopping cap, exact fixed-K density, existing m log 2 and whole-K bounds. This reading supplies no EP review vote. |
| PT16, `work/prefix-variance-localization-batch-16.md` | Lines 150--275 only; full-file SHA256 `a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621`; Git blob `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072` | Direct check of PT8--PT15, true conditional future law and fixed-K density; full main not newly read. |
| `msg/author-handoff-batches-18-19.md` | Complete 235 LF; SHA256 `c2bbd652c642d1f166aef96093bb7d3a06789c330be289072238abd68ccc91c1`; Git blob `e37ae53d6bfb667373d8f39bb0eab4027e4d5fb7` | Actual postfreeze posterior-clue obstruction and separation of author/review roles. Historical publication statements are not reused as current status. |
| `msg/review-posterior-clue-counterexample-batch-19.md` | Complete 131 LF; SHA256 `5c567a57600cc53ef1ca79c391fa0d3b133d70bbb6a090f6ca8826f298e96a1b`; Git blob `5e60a9bb7aff217f6a67c0f2858b906ccecc017a` | Exact finite cross-law counterexample and its restricted scope; no unsupported C=1 posterior substitution is made here. |
| Ising 3.3.10 EX, `work/source-exterior-response.md` | Immutable pin `f448e5b75fcc51c72009b23e40c09a26c3532a05`; Git blob `47926f3cab0b801b346a5d53af03e1f469566a99`; lines 1--300 continuously | Actual cylinder law, zero-query convention, deterministic incident-edge source completion and EX9--EX12. The finite cactus adaptation is proved in Section 5, not attributed as a result of EX. Full EX manuscript/review not newly read. |
| Ising 3.3.10 MH, `work/macroscopic-history-loss.md` | Same immutable pin; Git blob `b6c3f672efa74661a22e5d0118b1b03fe135aea2`; lines 1--184 and 810--914 continuously | Original ordered rooted pair/history law and density; footer used only to locate EX and identify scope. Full MH manuscript/review not newly read. |
| Root `AGENTS.md` | Complete local text, read again before drafting; remote 30-LF blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a` had already been read completely at the immutable intake pin | Work restricted to this research unit; Python via uv. AGENTS2 was not read. |

The source versions above were accessed read-only. No other unit
was modified. No new primary-paper read is claimed for DSS: its
specific comparison is inherited with the scope documented in the
fully read SL19. The finite coupling in Section 2, the partition
identification argument, and the cactus calculations are proved
here, rather than imported from an unspecified coupling theorem.

The initial task was independent candidate research following the
completed P64 intake. Root supplied the question of reducing the
original-history prefix entropy and the requirement to preserve
the actual laws. /root/linear_response supplied the specific
mixed-pin covariance/interpolation route, before this manuscript
was drafted, and explicitly remains an author of that route.
/root/remote_intake developed the FK contact construction and the
finite original-history obstruction, sent their statements to root,
and then received the B22 filename and request for complete proof.
Root's task framing and publication coordination are not counted
as a nonauthor review or as a supplied derivation of Section 5.

All mathematics in this manuscript was derived and checked by hand.
No numerical enumeration, simulation, symbolic computation, Python
mathematical diagnostic, or mathematical code execution was run for
this work. A `uv run python -c ...` invocation read bytes and computed
source file lengths, LF counts, SHA256 hashes, and Git blob identities;
such file-identity work is not mathematical verification. Later
identity/readback checks may update the companion formation record,
but are not extra mathematical experiments. EP's earlier diagnostic
executions belong to EP's own disclosed record and were not rerun
or counted here. No commit, forum post, or cache operation was
performed by this author branch.

The mathematical candidate requires a complete nonauthor review
covering the recursive FK coupling, its original conditional K-bit
mixture, every actual-history branch in Section 5.2, both block
marginals, the ordered source normalizer, the mixed-pin conditional
transcript, and all limit/scope statements. A complete review of
that scope is not supplied by this author manuscript. The original
non-Gaussian conformal scaling-limit problem remains **OPEN**.
