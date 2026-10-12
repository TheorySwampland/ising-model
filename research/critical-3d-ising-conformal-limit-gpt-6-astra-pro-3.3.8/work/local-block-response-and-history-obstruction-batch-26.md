# Local block response and an obstruction under the original history law

**Unit:** Ising 3.3.8.  
**Batch:** 26, 2026-10-12.  
**Author:** /root/linear_response.  
**Status:** Author manuscript; full nonauthor review pending.  
**Formation and actual source reading:** [formation record](../msg/formation-local-block-history-obstruction-batch-26.md).

## 0. What this batch establishes

The source-pair hit inequality in unit 3.3.10 [SP, HS] has a consequence
for the original moving history law that closes a proposed sufficient
condition left unpaid in batch 25 [AG]. For a nonnegative summable
source with endpoint field maximum F_*, the original history average
of the AG geometric quantity A_K is at most 12 F_* squared. Under the
existing variance-one Gaussian normalization, [PB] makes this O(1/N)
for every real N>=4. Thus this particular geometric quantity cannot
carry a positive macroscopic response lower bound.

We also prove a short-path block extension of the retained-leaf
argument. A sum Q_K over suitable unit squares satisfies a response
lower bound with a constant depending only on the fixed coupling.
Every nonempty finite edge set in the whole cubic lattice has such
a square. Consequently its outside response is strictly positive
for every everywhere-positive summable source, including every
original full Gaussian source. This covers the star example on
which the one-edge AG quantity vanishes.

The same original hit inequality gives E_nu Q_K<=48 F_* squared.
Both local geometric lower bounds therefore vanish after Gaussian
source/history averaging. This is an upper bound on the geometric
quantities, not on the true outside response R_K or its average.
No positive macroscopic response, vanishing true response, critical
exponent, pure-power normalization or conformal limit is proved.

## 1. Fixed sources, actual histories and the outside response

Work first in a finite connected free nearest-neighbor graph of the cubic
lattice, keeping every vertex when deleting edges. The homogeneous
coupling is beta>0. Write

\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t}.
 \tag{BH1}
\]

For an edge set F, let phi_F be its free q=2 FK law, with
G_F(a,b)=phi_F(a connected to b), including G_F(a,a)=1.
The infinite-state statements below use precisely the original
critical free state, beta=beta_c, and its free finite-deletion states.
Unsubscripted G and phi refer to the full original graph E.

Fix w>=0 before any pair, parity, history or FK sampling. In infinite
volume assume W=sum_x w_x<infinity and w not identically zero. Put

\[
 X=\sum_xw_x\sigma_x,\qquad
 V=\mu_c[X^2]>0,\qquad
 F(a)=\sum_xw_xG(a,x),\qquad F_*=\sup_a F(a)\le W.
 \tag{BH2}
\]

In finite volume replace mu_c by the corresponding free spin state.
All the sums defining these quantities are absolutely convergent.
The letter F(a) denotes the source field; an edge set used as a
subscript on phi or G denotes a graph.

For distinct x,y, let pi_(x to y) be the actual deterministic
neighbor-order trail law obtained from the original parity source
{x,y}. It starts at x, queries each eligible edge at most once,
records zero queries, follows each odd query, and stops immediately
upon reaching y. Let K_h be all its queried edges and V_h its
visited vertices, including initial and terminal vertices.
A zero query's other endpoint need not lie in V_h.
For x=y use the genuine empty history, K_h=V_h=empty.
The original ordered source-pair/history probability is

\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h).
 \tag{BH3}
\]

It is a probability because each fixed-pair law is proper and
V=sum_(x,y) w_x w_y G(x,y). The infinite critical proper-completion
statement is the HC input used in [SP, MH, PT]. No completion
claim conditional on the separate field premise M0 is substituted
for it. In particular, nu is not a new law favoring helpful geometry.

For finite K contained in E and a full edge configuration omega, set

\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\ {\rm through}\ 
                     \omega\cap(E\setminus K)\}},
 \qquad 0\le S^K\le W^2,
 \tag{BH4}
\]

\[
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K,
 \qquad 0\le R_K\le V,\qquad
 \mathcal R(w)=E_\nu R_{K_h}.
 \tag{BH5}
\]

The upper expectation uses the actual full FK law and then ignores
K in the observable. The lower expectation uses the fresh deleted
law. Monotonicity gives the lower sign, and
S^K<=S^empty with E_phi_E S^empty=V gives the upper sign.
This is the outside response of [MH, PT, OF, CF, AG], not the full
variance loss V minus G_(E minus K)(w,w).

## 2. The original hit bound and a weighted-visit lemma

### 2.1 The exact source-pair inequality

The operative source statement is HS10 and the display preceding
SP16, before the latter's M0-dependent physical-field estimates:

\[
 G(x,y)\,\pi_{x\to y}(a\in V_H)
       \le G(x,a)G(a,y).
 \tag{BH6}
\]

Here is the finite proof, to specify the event and law being used.
Lift the sourced high-temperature parity to an integer current n
with sources {x,y}, and add an independent vacuum current m.
The parity trail has exactly its original law under this lift:
for each edge, summing beta^k/k! over even and odd k gives
cosh(beta) and sinh(beta), with ratio t. A visited a lies on
the odd trail from x and hence is connected to x in n+m.

For completeness, the needed finite switching identity is

\[
 G(x,y)\,
 P^{\{x,y\},\varnothing}(x\leftrightarrow a\text{ in }n+m)
       =G(x,a)G(a,y).
 \tag{BH7}
\]

Fix the total current n+m and label its edge copies. A split of
these copies between the two currents encodes the binomial
factors in their weights. On the connection event choose a path
from x to a, depending only on the total labeled graph, and
exchange the colors of one selected copy on each path edge.
This is a weight-preserving involution changing the source pair
({x,y},empty) into ({a,y},{x,a}). Every pair with the latter
sources already has x connected to a in its second current,
so there is no remaining connection restriction on that side.
Sum the equality and divide by the square of the vacuum current
partition function. This gives BH7. For a=x the switch is empty;
for a=y it gives the same identity with the vacuum first current.
Containment of the visited event proves BH6 when x differs from y.
Its left side is zero under the empty diagonal convention.

For the actual infinite critical history, first intersect the
visit event with completion in at most L queries. At fixed x,y,L
this is a finite union of finite cylinders: nearest-neighbor
motion and the bounded degree leave only finitely many possible
query transcripts. Its finite-box probability is bounded by BH6.
Pass to the original free-box limit for these cylinders and the
two-point functions, then let L increase to infinity. The
unconditional fixed-pair HC completion used in SP pays this last
limit. This is precisely the infinite hit passage given in SP
Section 5. A nonlocal visit event has not been passed directly
through weak convergence, and no mean history length is used.

Multiplying BH6 by the original source weights and using Tonelli
gives, without any change of normalization or law,

\[
 \nu(a\in V_H)
 =\frac1V\sum_{x,y}w_xw_yG(x,y)
                         \pi_{x\to y}(a\in V_H)
 \le\frac{F(a)^2}{V}.
 \tag{BH8}
\]

### 2.2 Translation and the shifted source covariance

From here through BH13 work in the translation-invariant original
infinite state. For any fixed integer shift delta, define
X_delta=sum_a w_(a+delta) sigma_a. Translation invariance implies
mu_c[X_delta^2]=V. Since G>=0 and |X_delta|<=W,
Cauchy--Schwarz gives

\[
 0\le C_\delta
 :=\sum_a w_{a+\delta}F(a)
 =\mu_c[X_\delta X]\le V.
 \tag{BH9}
\]

All sums are justified by w in ell^1, not by a summability
assumption on the critical covariance.

Let D be a finite collection of integer shifts, permitting
multiplicity, and let c_delta>=0 be fixed coefficients. Write

\[
 L_w(a)=\sum_{\delta\in D}c_\delta w_{a+\delta},
 \qquad C_D=\sum_{\delta\in D}c_\delta.
 \tag{BH10}
\]

If a nonnegative history quantity Y satisfies the pointwise bound

\[
 Y(h)\le F_*\sum_{a\in V_h}L_w(a),
 \tag{BH11}
\]

then its expectation under the original BH3 law satisfies

\[
 \begin{split}
 E_\nu Y
 &\le\frac{F_*}{V}\sum_a L_w(a)F(a)^2\\
 &\le\frac{F_*^2}{V}\sum_{\delta\in D}c_\delta
                                  \sum_a w_{a+\delta}F(a)\\
 &\le C_D F_*^2.
 \end{split}
 \tag{BH12}
\]

The first step uses BH8, the second F(a)<=F_*, and the third BH9.
Tonelli applies to every nonnegative sum. In particular BH12
proves finiteness even if the unweighted expected number of
visited vertices has not been bounded. With

\[
 n_{\rm eff}(w)=\frac{V}{F_*^2},
 \qquad E_\nu Y\le \frac{C_D V}{n_{\rm eff}(w)},
 \tag{BH13}
\]

this is a general limitation on geometric quantities admitting
BH11 with a fixed finite total coefficient C_D.

## 3. The additive one-edge quantity cannot have macroscopic mass

Recall the exact AG geometry, with every source vertex retained:

\[
 H_{K,u}=E\setminus(K\cup\operatorname{star}_E(u)),\qquad
 F_{H_{K,u}}(z;w)=\sum_xw_xG_{H_{K,u}}(z,x).
 \tag{BH14}
\]

For e={u,v} in K, let C_K(e) contain both endpoint orientations
(u,v) and every z for which {u,z} is in E minus K. There are
at most ten choices. An empty maximum or sum is zero. Define

\[
 \begin{split}
 m_K(e)&=\max_{(u,v,z)\in\mathcal C_K(e)}
      w_u F_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v),\\
 A_K(w)&=\sum_{e\in K}m_K(e),\\
 B_K(w)&=\sum_{e\in K}\sum_{(u,v,z)\in\mathcal C_K(e)}
      w_u F_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v).
 \end{split}
 \tag{BH15}
\]

The fresh deletion comparison gives F_(H_(K,u))(z;w)<=F(z)<=F_*,
and every two-point function is at most one. Thus for e={u,v},

\[
 m_K(e)\le F_*\max\{w_u,w_v\}
                  \le F_*(w_u+w_v),\qquad B_K\le10A_K.
 \tag{BH16}
\]

Apply this to an actual history. Assign each queried edge to the
endpoint that was active when that edge was queried. This endpoint
lies in V_h even for a zero query. Each edge is queried once, so
at most six edges are assigned to any one visited vertex; repeated
visits do not create additional incident edges. At a vertex a the
sum of their other endpoint weights is bounded by the sum over
all six neighbors. Therefore

\[
 A_{K_h}(w)\le F_*\sum_{a\in V_h}
       \left(6w_a+\sum_{d:\ |d|_1=1}w_{a+d}\right).
 \tag{BH17}
\]

The unvisited endpoint of a zero query has been charged through
its actual visited active endpoint; it has not been declared
visited. BH12 with total coefficient 6+6=12 proves

\[
 \boxed{\quad
 E_\nu A_{K_h}(w)\le12F_*^2,\qquad
 E_\nu B_{K_h}(w)\le120F_*^2.
 \quad}
 \tag{BH18}
\]

These upper bounds need only the definition of AG's quantities,
not an assumption that its response lower bound has been reviewed.
Section 4 below also derives the one-edge lower bound as the
length-one case of the block argument.

For the exact existing Gaussian normalization use, for every real
N>=4,

\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=\mu_c\!\left[\left(\sum_xg_N(x)\sigma_x\right)^2\right],
 \quad w_N(x)=g_N(x)/A_N,\quad V_N=1.
 \tag{BH19}
\]

Here A_N is the scalar normalizer; A_K is the geometric quantity.
PB25--PB31 prove for the full actual critical covariance

\[
 F_{*,N}=\frac{\Gamma_N}{A_N},\qquad
 \Gamma_N=\sum_xg_N(x)G(0,x),\qquad
 n_{{\rm eff},N}=\frac{A_N^2}{\Gamma_N^2}
                           \ge c_{\rm eff}N.
 \tag{BH20}
\]

The constant c_eff>0 is independent of real N>=4. The spectral
input adopted in PB is the full covariance density
rho_c<=C_IR/E(k), with E(k)=2 sum_i(1-cos k_i) and no omitted
zero-frequency atom. This batch uses the proved PB consequence;
it does not replace the state, infer pointwise power-law decay,
or supply a new infrared-bound proof. Consequently

\[
 E_{\nu_N}A_{K_h}(w_N)
      \le\frac{12}{n_{{\rm eff},N}}
      \le\frac{12}{c_{\rm eff}N}\longrightarrow0.
 \tag{BH21}
\]

In AG the proposed uniform positive lower bound on this average
was explicitly unpaid at its formation/freeze. BH21 now rules out
that sufficient condition for the original source and history law.
It supplies no upper bound on the larger true response R_K.
The frozen AG manuscript remains a record of its earlier state.

## 4. Restoring short deleted paths with the same target

### 4.1 Exact block density and an increasing even-cluster expansion

Fix a finite K and choose pairwise edge-disjoint subsets
B_1,...,B_s of K. Restore these blocks in order, then all remaining
edges of K. Every expectation throughout uses the same observable
S^K from BH4, ignoring all of K even after some edges are restored.
For current edge sets E_0=E minus K, E_1,...,E_r=E this gives

\[
 R_K=\sum_{i=1}^r
   \left(E_{\varphi_{E_i}}S^K-
                         E_{\varphi_{E_{i-1}}}S^K\right),
 \qquad\text{each increment is nonnegative}.
 \tag{BH22}
\]

The last assertion is FK monotonicity for the increasing fixed
target. The indices in this telescope are auxiliary restorations,
not query indices of the actual observer process.

Consider one block B absent from its current pre-restoration
graph F. Independently color the F-open clusters by fair signs
epsilon_C. Restoring all edges of B has the following exact
marginal density on the old F-edge configuration:

\[
 \frac{D_B(\omega)}{E_{\varphi_F}D_B},\qquad
 D_B(\omega)
 =E_\epsilon\prod_{\{u,v\}\in B}
             (1+t\epsilon_{C_\omega(u)}\epsilon_{C_\omega(v)}).
 \tag{BH23}
\]

Indeed the Edwards--Sokal sum over each new bond contributes
(1-p)+p 1_(signs equal)=(1-p/2)(1+t sign_u sign_v);
the constants cancel after normalization. Equivalently the
spin Boltzmann factors have the same nonconstant product.
This is the current graph's density, including its already
restored K edges, not a density frozen at the initial graph.

For a finite vertex parity set A, let I_A(omega) be one if every
F-open cluster contains an even number of members of A, and
zero otherwise. In particular I_empty=1. Expanding BH23 gives

\[
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},
 \qquad 1\le D_B\le(1+t)^{|B|}.
 \tag{BH24}
\]

Here partial C is the set of odd-degree vertices of C. The
cluster-sign expectation of its spin monomial is exactly
I_(partial C). Each I_A is increasing: if it is one, merging
open clusters merges even parity counts, which stay even.
Thus every summand in BH24 is increasing and has a nonnegative
coefficient.

Suppose B is the edge set of a simple path
a=v_0,v_1,...,v_ell=b, with ell>=1 and B contained in K.
The full subset C=B contributes t^ell I_{a,b}, where
I_{a,b}=1_(a connected to b in the current graph F).
Because S^K ignores B, its block increment has no change of target:

\[
 \begin{split}
 \Delta_B
 &=\frac{\operatorname{Cov}_{\varphi_F}(S^K,D_B)}
                              {E_{\varphi_F}D_B}\\
 &\ge \left(\frac{t}{1+t}\right)^\ell
             \operatorname{Cov}_{\varphi_F}(S^K,I_{a,b}).
 \end{split}
 \tag{BH25}
\]

Every other covariance discarded from the expansion is
nonnegative by FK association. The denominator is bounded by
(1+t)^ell, involving only this block and not all of K.

### 4.2 A paid retained leaf and the true all-K-deleted cavity

We use the conditional covariance fact proved in CF6--CF9.
For bounded increasing f,g under a finite FK law and any fixed
edge pattern c on a set D,

\[
 \operatorname{Cov}(f,g)\ge
 P(\omega_D=c)\operatorname{Cov}(f,g\mid\omega_D=c)\ge0.
 \tag{BH26}
\]

To recall the necessary signs, every conditional FK law is
associated after deleting closed edges and identifying open
endpoints. For patterns c<=c', their conditional laws on the
remaining coordinates are ordered: a common-uniform heat-bath
coupling has open probability t or p, increasing with the other
bits and the imposed boundary partition. Finite irreducible
heat-bath chains have their FK stationary laws, so a stationary
limit of this coupling proves the ordering. It also orders the
conditional expectations of f and g, including their observed
coordinates. The observed marginal is associated. Consequently
both terms of the total covariance decomposition are nonnegative,
and one may retain the selected conditional covariance with
its actual pattern probability. Association alone without this
conditional monotonicity would not justify BH26.

Choose a retained edge f={a,z} in E minus K at one endpoint a of B.
In its current pre-restoration graph F, close every other present
edge incident to a. Denote this event by C_a. At least the first
B edge at a is still absent. Since the degree is at most six,
there are at most four such present edges to close. Finite energy
gives the true, current-law probability bound

\[
 \varphi_F(C_a)\ge(1-p)^4.
 \tag{BH27}
\]

This includes any previously restored K edges incident to a.
It is an auxiliary conditioning inside the proof of the fixed
response, not a conditioning of the original history prior.

Let L=F minus star_E(a), retaining a as an isolated vertex.
Given C_a, the only possible incident open edge is f. Its bit
Z is independent of the exterior phi_L configuration and has
Bernoulli(t) law: opening a leaf merges exactly two components,
so the open/closed weight ratio is p/[2(1-p)].
On L let

\[
 \begin{split}
 M&=\sum_{x\ne a}w_x
     1_{\{z\leftrightarrow x\ {\rm using}\ L\setminus K\}},\\
 J&=1_{\{z\leftrightarrow b\ {\rm using}\ L\}},\\
 S_{\rm ext}^K
   &=\sum_{x,y\ne a}w_xw_y
     1_{\{x\leftrightarrow y\ {\rm using}\ L\setminus K\}}.
 \end{split}
 \tag{BH28}
\]

The configurations, rather than just the deterministic graphs,
are understood in these connection indicators. M and the target
ignore every K edge. J can use earlier restored K edges.
The exact leaf identities are

\[
 S^K=S_{\rm ext}^K+w_a^2+2w_a ZM,\qquad
 I_{a,b}=ZJ.
 \tag{BH29}
\]

Independence of Z gives

\[
 \begin{split}
 \operatorname{Cov}(S^K,I_{a,b}\mid C_a)
 &=t\operatorname{Cov}_{\varphi_L}(S_{\rm ext}^K,J)\\
 &\quad+2w_a\left[t(1-t)E_{\varphi_L}(MJ)
                   +t^2\operatorname{Cov}_{\varphi_L}(M,J)\right]\\
 &\ge 2w_a t(1-t)E_{\varphi_L}(MJ).
 \end{split}
 \tag{BH30}
\]

All three exterior observables are increasing. FK association
also gives E(MJ)>=EM EJ. The true cavity H_(K,a) of BH14
is contained in L. Comparing their free FK laws orders the
increasing M and J. In the smaller graph M is exactly the
cluster source mass at z and J its connection to b. Therefore

\[
 E_{\varphi_L}(MJ)\ge
 F_{H_{K,a}}(z;w)\,G_{H_{K,a}}(z,b).
 \tag{BH31}
\]

The term x=a is zero in this source field since a is isolated
and z differs from a. No source coefficient has been dropped
or renormalized. In particular BH31 does not replace this
all-K-deleted cavity by the undeleted original field.

Combining BH25--BH31 proves the fixed-block estimate

\[
 \boxed{\quad
 \Delta_B\ge
 2t(1-t)(1-p)^4\left(\frac{t}{1+t}\right)^\ell
    w_aF_{H_{K,a}}(z;w)G_{H_{K,a}}(z,b).
 \quad}
 \tag{BH32}
\]

It holds for either path orientation and each eligible retained
leaf edge, at any restoration stage with B still absent.
In particular restoring all edges singly, selecting the largest
allowed term independently at each stage, and using BH22 yields

\[
 R_K\ge c_{\rm leaf}A_K(w),\qquad
 c_{\rm leaf}=\frac{2t^2(1-t)(1-p)^4}{1+t}>0.
 \tag{BH33}
\]

Thus the AG lower bound used for comparison here also follows
from the present proof. BH18 and BH33 have opposite inequality
directions around A_K and do not imply an upper bound on R_K.

## 5. Unit squares, ten colors and strict positivity for every finite K

Call a unit lattice square P eligible when its edge set
B(P)=P intersect K is a simple path of length ell=1,2 or 3.
In the length-two case its two edges must be adjacent.
The other edges of P form a retained simple path from one
endpoint a of B(P) to its other endpoint b.
For either orientation a to b, let z be the first vertex
after a on this complementary retained path. Then {a,z}
is in E minus K. Its remainder from z to b avoids a and
lies in H_(K,a), with length 3-ell. Hence finite energy gives

\[
 G_{H_{K,a}}(z,b)\ge t^{\,3-\ell}.
 \tag{BH34}
\]

For ell=3 this is the length-zero path z=b and G(b,b)=1.
Define the finite nonnegative sum

\[
 W_K(P;w)=
   \max_{\text{two endpoint orientations}}
                       w_aF_{H_{K,a}}(z;w),\qquad
 Q_K(w)=\sum_{P\ {\rm eligible}}W_K(P;w).
 \tag{BH35}
\]

There are at most 4|K| eligible squares, since each includes
a K edge and each cubic edge belongs to exactly four unit
squares. Using BH34 in BH32 and ell<=3 gives for its block

\[
 \Delta_{B(P)}\ge\kappa_\square W_K(P;w),\qquad
 \kappa_\square=
      \frac{2t^4(1-t)(1-p)^4}{(1+t)^3}>0.
 \tag{BH36}
\]

Two eligible squares conflict only if their K-edge portions
share an edge. A given square has at most three K edges,
each contained in at most three other squares. The conflict
graph therefore has maximum degree at most nine; double
counting other squares only enlarges this bound. A greedy
coloring of this finite graph uses at most ten colors.

Within any one color, the K-blocks are edge-disjoint. Restore
all those blocks, then the remaining K edges, keeping S^K
fixed throughout. BH22 and BH36 lower-bound R_K by kappa
times the sum of W over that color. Some color has at least
one tenth of the total nonnegative W weight. Therefore

\[
 \boxed{\quad
 R_K\ge\frac{\kappa_\square}{10}Q_K(w),\qquad
 0\le Q_K(w)\le\frac{10V}{\kappa_\square}.
 \quad}
 \tag{BH37}
\]

Shared vertices or retained edges between squares are allowed.
Only the to-be-restored K blocks must be disjoint. No independence
of different square events is used, and no K-size moment or
exponential-in-|K| comparison is present.

Now let K be any nonempty finite subset of the edges of the
whole infinite cubic lattice. Choose e in K parallel to a
coordinate vector e_i and another coordinate vector e_j.
Among the translates e+n e_j, n>=0, some last one lies in K,
because K is finite and e itself is in K. That edge and the
next translate are opposite edges of one unit square, with
different K membership. On a four-cycle this excludes the
patterns with zero or four K edges and the pattern with two
opposite K edges. The remaining possibilities are one edge,
two adjacent edges, or three consecutive edges. Thus

\[
 K\ne\varnothing,\ |K|<\infty
 \quad\Longrightarrow\quad
 \text{there is an eligible unit square}.
 \tag{BH38}
\]

If w_x>0 at every vertex, then each candidate orientation on
that square has w_a F_(H_(K,a))(z;w)>=w_a w_z>0, since the
diagonal connection at z is one. From BH37,

\[
 \boxed{\quad
 K\ne\varnothing,\ |K|<\infty,\ w_x>0\ \forall x
       \quad\Longrightarrow\quad R_K>0.
 \quad}
 \tag{BH39}
\]

For K=empty, R_K=0. The existence assertion BH38 uses the
whole cubic lattice; it is not an assertion for an arbitrary
finite graph where, for example, K may be the entire edge set.
For K=star_E(x), the AG quantity vanishes: an orientation
from x has no retained incident edge, and in an orientation
toward x the cavity isolates x. Yet a square through x with
two perpendicular incident edges has exactly two adjacent K
edges, so its contribution to Q_K is strictly positive.
This explains the added scope of BH39 on the original lattice.

## 6. The square quantity also vanishes under the original history

For any eligible square, the true deletion comparison gives

\[
 W_K(P;w)\le F_*\max_{v\in P}w_v
                         \le F_*\sum_{v\in P}w_v.
 \tag{BH40}
\]

If K=K_h is an actual queried set, each eligible square includes
a queried edge. The active endpoint of that query is a vertex
of the square and belongs to V_h. Thus every eligible square
contains at least one genuinely visited vertex. Overcounting by
all such visited vertices, and then by all squares through each,
gives the pathwise bound

\[
 Q_{K_h}(w)\le F_*\sum_{a\in V_h}
           \sum_{\substack{P\ {\rm unit\ square}\\a\in P}}
                        \sum_{v\in P}w_v.
 \tag{BH41}
\]

At a fixed vertex a, choose two different coordinate axes in
three ways and signs along each axis in four ways. These give
exactly twelve unit squares containing a, each with four
vertices. Their vertex offsets are fixed integer shifts from a,
with repetitions counted. Equivalently their weight sum is

\[
 \sum_{i<j}\sum_{s,r\in\{-1,1\}}
  \bigl(w_a+w_{a+s e_i}+w_{a+r e_j}
                       +w_{a+s e_i+r e_j}\bigr).
 \tag{BH42}
\]

There are exactly 3 times 4 times 4=48 terms. BH12 therefore
proves the original-law estimate

\[
 \boxed{\quad
 E_\nu Q_{K_h}(w)\le48F_*^2,\qquad
 E_{\nu_N}Q_{K_h}(w_N)
    \le\frac{48}{n_{{\rm eff},N}}
    \le\frac{48}{c_{\rm eff}N}\longrightarrow0.
 \quad}
 \tag{BH43}
\]

Eligibility was not assumed independent of the history or
source. Its dependence is retained until the positive pathwise
overcount BH41. No zero-query endpoint is misclassified as
visited. By BH5 and BH37 the same actual averages satisfy

\[
 0\le\frac{\kappa_\square}{10}E_\nu Q_{K_h}
       \le\mathcal R(w)\le V.
 \tag{BH44}
\]

In particular Q_K is automatically integrable before any
asymptotic estimate, with no assumption about E_nu |K_H|.
For the full positive Gaussian source, every nonempty actual
history has R_(K_h)>0 by BH39. This is a pointwise positive
statement, compatible with BH43 and with an unknown macroscopic
limit for mathcal R_N. Existing OF/CF quantitative average lower
bounds remain separate, stronger information at their explicitly
vanishing orders; they are not replaced by a claimed uniform
positive constant here.

## 7. Limits, scope and the next missing estimate

The block proof is first a finite free-graph calculation at any
fixed beta>0. For a fixed finite K in the infinite lattice,
place all selected finite paths, squares and incident edges
inside increasing free boxes. First restrict w to a finite
source set. Free FK graph-inclusion couplings can be chosen
increasing along these boxes: adding edges orders the law,
by conditional FK monotonicity. Their limit is the specified
free FK state, and a connection in the limiting configuration
is witnessed by a finite path. Under this increasing coupling
each of the finitely many needed connection indicators
converges to its actual limiting indicator. This applies also
when the observable ignores the same fixed K.

It follows that the expectations and covariances in BH22--BH37
pass to the full free state and the corresponding fixed
finite-deletion free states. The finite closure patterns have
the positive probability lower bound BH27; conditional
expectations may alternatively be passed through their
positive-probability ratios. Every comparison is made at fixed
K and a fixed finite restoration list before averaging.

Remove the finite source restriction afterwards. If a source
tail of mass epsilon is discarded, any quadratic cluster-mass
observable changes by at most 2W epsilon, uniformly in the
partition, and any source field changes by at most epsilon.
Since 0<=S^K<=W^2, these bounds pass every displayed response,
field and covariance to the original full summable source.
The finite sums and maxima defining A_K and Q_K also pass.
For the Gaussian family this is done at each real N with its
original A_N. No uniform bound on W_N as N increases is used.

The hit bound has its separate finite-cylinder/completion
passage in Section 2. After that step, all uses of nu are
direct countable sums over the original proper law BH3.
Nonnegativity and the proved uniform bounds pay Tonelli.
The graph couplings used for the block proof do not replace
the parity history law, and the restoration indices do not
stand for actual upper conditional-variance-loss queries.

There are thus two exact, simultaneous conclusions. Short
blocks remove the star blind spot and give strict outside
response for every nonempty finite deletion in the original
Gaussian model. The original moving history law, however,
forces the two local geometric averages in BH21 and BH43 to
vanish. More generally BH13 rules out a macroscopic positive
average for any candidate bounded as in BH11 with a fixed
finite total shift weight.

The true R_K may be much larger than these local lower
certificates. A viable positive macroscopic-response estimate
must therefore use information not bounded by this particular
finite-shift, one-visited-vertex form. That missing estimate,
and the original problem's fixed pure-power normalization,
full-sequence uniqueness, non-Gaussianity, OS requirements and
complete conformal covariance, remain open in this batch.

## 8. Sources and status boundaries

[SP] Unit 3.3.10, source-pair-response.md, Section 5 and the
original-law definitions; [HS] that unit's
history-stress-response.md, HS9--HS13. Both were accessed at
immutable repository commit 63a39a234d604e289221b6c7de66893e6e23f8b2.
Current returned Git blobs are respectively
eb56daf5ed8006712e83bbf71421c4c724e27535 and
541a45753ca72db4e239b3e4250cdd1427b57f18.
BH7 restates the classical finite switching proof supplied
there; BH8--BH18 and BH40--BH43 are the present deductions
under the original source/history weights.

Their complete existing nonauthor reviews were read, at the
same pin: source-pair-response-review.md, blob
e2d647a73b325e4c644873a479074b35169c437a, and
history-stress-response-review.md, blob
682f12cb3b564a0e9dc6d95c09866367a1ce94bf. They bind the
sources' earlier mathematical freezes; the exact distinctions
between those identities, current main files, actual read
ranges and unavailable old freeze blobs are recorded in the
formation file. Reading those reviews is not a new review vote.
The collaborator named /root in SP belongs to that source's
own formation; it is not this unit's present root.

[PB] This unit, pinned-prefix-budget-batch-18.md, PB25--PB31,
supplies the Gaussian n_eff estimate and its full critical
spectral input. [CF] cavity-one-query-response-floor-batch-23.md,
CF6--CF16, supplies the paid conditional-covariance and retained
leaf method, restated and extended here. [AG]
additive-cavity-geometry-batch-25.md supplies the named
one-edge quantity and its star blind spot. AG was frozen and
awaiting full nonauthor review during this manuscript's
formation; no review outcome for it is assumed here.
[MH, PT, OF] are the established original-law and outside
response antecedents identified precisely in the formation
record. No B22 or B24 claim is a mathematical premise.

After the present derivation and first complete draft, the author
read unit 3.3.1's FCB and BCV manuscripts and the complete BCV
review at commit 784a5d194915451054be6682ff2f56f002d27653.
FCB/BCV use a full double-current root vertex hole, two source
pairs and the original selected pool weight. Their quantity is
a product of single-point boundary linear-prediction energies
on two sides of a cut chosen before the exterior is sampled.
BCV proves its vanishing using a plus-magnetization times hit
bound and the already paid near-source-part remainder.
Those are a related, distinct source experiment and certificate.
The present A_K and Q_K use the actual parity queried-edge set,
one original source-pair law and the hit/shift argument above.
No BCV lemma is a premise or a claimed new result here, and
no priority or uniqueness claim is made for certificate
obstructions. The exact files and complete readback are in
the formation record.

This is the author's new derivation and full self-check,
with independent review still pending. The present root
selected the route and requested complete law/source/limit
accounting, without supplying a proof step. No new numerical
or symbolic mathematics program was run for this batch.
