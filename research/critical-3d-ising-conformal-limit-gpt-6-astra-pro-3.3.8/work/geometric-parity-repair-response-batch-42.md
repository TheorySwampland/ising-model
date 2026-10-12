# Geometric parity repair and the complete outside FK response

**Unit:** Ising 3.3.8. **Batch:** 42, 2026-10-12 UTC.
**Mathematical authors:** /root/global_route and /root.
**Status:** complete author candidate; nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Result and the law it preserves

The minimum odd-cluster matching in PM36 ignores the geometry of
the retained graph. Its vanishing does not control the cost of a
parity repair which must use actual retained edges. This note defines
that latter cost, proves its full-response lower bound, and identifies
an exact forest case. A family of actual NN cycles separates the two
certificates by an exponentially large ratio.

The cost is evaluated under a fresh, fully deleted free FK law.
Its parity labels have the actual marginal of an independent original
vacuum high-temperature configuration. No optimized law replaces
either distribution. The optimization is a pointwise lower bound on
an actual ordered coupling; its optimizing repair is not asserted to
have the parity-conditioned FK distribution.

Begin with a finite free graph with homogeneous coupling beta > 0.
All vertices remain under edge deletion. The original application
will use the NN edge set E of Z^3 at beta_c and a finite K subset E.
Put

\[
 t=\tanh\beta,\qquad H=E\setminus K,\qquad
 M_w(C)=\sum_{x\in C}w_x,\qquad W=\sum_xw_x<\infty ,
 \quad w_x\ge0 .
 \tag{GR1}
\]

Write phi_H for the free q=2 FK law, whose edge parameter is
p=1-exp(-2 beta), and define the same full source-square target as PM:

\[
 S_w^H(\omega)=\sum_{C\in\mathcal C_H(\omega)}M_w(C)^2
       =\sum_{x,y}w_xw_y1_{\{x\leftrightarrow_H y\}},
 \qquad 0\le S_w^H\le W^2 .
 \tag{GR2}
\]

All source pairs in this display are ordered. In particular diagonal
terms are constant under every repair. For a finite even vertex set A,
reduced modulo two, put

\[
 I_A^H=1_{\{\text{each H-open cluster has even A parity}\}},
 \qquad g_A^H=\varphi_H I_A^H .
 \tag{GR3}
\]

The exact PM4--PM7 insertion density, mixture and vacuum marginal are

\[
 \begin{split}
 D_K&=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,&
 Z_K&=\varphi_HD_K\ge1,&
 d\psi_K&=(D_K/Z_K)\,d\varphi_H,\\
 q_K(B)&=\frac{t^{|B|}g_{\partial B}^H}{Z_K},&
 \psi_K f&=\sum_{B:\,g_{\partial B}^H>0}
                 q_K(B)\varphi_H(f\mid I_{\partial B}^H=1).
 \end{split}
 \tag{GR4}
\]

Here psi_K is the actual H-edge marginal of phi_E. In finite volume,
q_K is P_E^empty(eta intersect K=B). In the original infinite state it
is that same canonical free-vacuum finite-pattern marginal. The
finite-volume verification is the cluster-color expansion of
product_(e in K)(1+t sigma_(e-)sigma_(e+)) and the decomposition of
the vacuum HT sum according to its K restriction. These identities
and their original infinite-state passage are adopted from PM36.

In particular

\[
 \begin{split}
 R_K(w)&=\psi_KS_w^H-\varphi_HS_w^H
           =\operatorname{Cov}_{\varphi_H}(S_w^H,D_K)/Z_K,\\
 L_K(w)&=\varphi_ES_w^E-\varphi_HS_w^H,\qquad
 V_E(w)=\varphi_ES_w^E,\qquad
 0\le R_K(w)\le L_K(w)\le V_E(w).
 \end{split}
 \tag{GR5}
\]

Both the parity event and source-square observable remain on H.
No larger restoration graph is substituted for one of them.

## 2. Repair by actual retained edges

Let

\[
 \mathscr F_H(A)=
   \{F\subset H:\ F\text{ is a finite edge set and }\partial F=A\}.
 \tag{GR6}
\]

Edges already open in omega are allowed to belong to F. Adding F
means opening its remaining closed edges, without closing or
resampling any existing edge.

Call A feasible in H when this family is nonempty. In a finite or
countable locally finite graph, feasibility is equivalent to each
deterministic H-component containing an even number of A vertices:
pair the finitely many marks within each component, choose finite
paths, and take their symmetric difference. Conversely each finite
graph component has an even number of odd-degree vertices.

For the free FK law at strictly positive coupling on present edges,
feasibility is also equivalent to g_A^H>0. If F is feasible, the event
that all its edges are open has probability at least t^|F|>0, and it implies
I_A^H=1. If I_A^H=1 in any configuration, pair the A vertices within
each of its open clusters and take finite connecting paths. Their
symmetric difference is a member of GR6. This last implication is
pointwise and does not require that the open clusters be finite.

Define the geometric repair cost by

\[
 \mathfrak g_A^H(\omega;w)=
 \begin{cases}
 \displaystyle\inf_{F\in\mathscr F_H(A)}
       [S_w^H(\omega\cup F)-S_w^H(\omega)],
                                    &\mathscr F_H(A)\ne\varnothing,\\
 0,                                 &\mathscr F_H(A)=\varnothing .
 \end{cases}
 \tag{GR7}
\]

The infeasible convention causes no loss: precisely those labels have
zero weight in GR4. An empty A is feasible with F empty and cost zero.
On a finite graph the infimum is a minimum. On a countable graph the
family of finite F is countable, so the infimum is measurable. Each
source square is a bounded measurable countable sum of connection
indicators. In all cases

\[
                  0\le\mathfrak g_A^H(\omega;w)\le W^2 .
 \tag{GR8}
\]

Cycles in F may be erased one at a time without changing its boundary
or increasing its repair cost. Consequently the infimum may be
restricted to finite parity forests in H. This does not make the
cost additive over their edges: a repair can merge several existing
clusters, and all the resulting cross products contribute.

### Exact pointwise characterization

For feasible A,

\[
 \mathfrak g_A^H(\omega;w)
 =\inf_{\substack{\omega'\supseteq\omega\\I_A^H(\omega')=1}}
             [S_w^H(\omega')-S_w^H(\omega)] .
 \tag{GR9}
\]

The upper configurations in this expression use only H edges.
For one direction, omega union F has even A parity on every cluster
whenever partial F=A, so it is admissible on the right.
For the other direction, an admissible omega' contains finitely many
finite paths pairing all marks within its open clusters. Their
symmetric difference F has boundary A and is contained in omega'.
Then omega union F is a subconfiguration of omega', and the
nonnegative source square is increasing. This proves GR9.

In particular every ordered pair of configurations satisfying the
actual parity constraint obeys the pointwise bound

\[
 \omega^-\le\omega^+,\ I_A^H(\omega^+)=1
 \quad\Longrightarrow\quad
 S_w^H(\omega^+)-S_w^H(\omega^-)
             \ge\mathfrak g_A^H(\omega^-;w).
 \tag{GR10}
\]

GR9 also gives an optimality statement with a limited meaning:
this is the greatest lower bound depending on omega^- alone that
is valid for every such ordered pair. It does not claim an optimal
transport between the two FK probability laws, or identify the
distribution of a minimizing repair with either law.

### Comparison with unrestricted matching

Let m_A^H be precisely PM10's minimum over perfect matchings of all
A-odd lower clusters, including zero-mass clusters. Under any repair,
each resulting cluster contains an even number of those odd clusters.
Pair them within that resulting cluster. If it combines lower
clusters C_i, its source-square increment is
2 sum_(i<j) M_w(C_i)M_w(C_j), which contains every selected pairing
product and other nonnegative terms. Thus PM12 applies to every F
in GR7 and proves

\[
                     m_A^H(\omega;w)\le
                        \mathfrak g_A^H(\omega;w)
 \quad\text{for feasible A}.
 \tag{GR11}
\]

For infeasible A the matching itself need not be zero. Comparisons
using GR11 will therefore omit those labels, whose actual q_K weight
is zero. No pointwise GR11 assertion is made for infeasible A.

The new cost includes intermediate lower clusters which a retained
path must meet, even if they carry no A mark. It still keeps all
zero-source clusters: they can route a repair, but cannot authorize
a connection that H does not possess.

For two distinct feasible marks A={u,v}, there is a more explicit
path formula. Any finite F with boundary {u,v} contains a finite
simple u-to-v path; discarding its other edges can only reduce cost.
Conversely any such path is feasible. If C_1,...,C_j are precisely
the distinct lower open clusters meeting the selected path P, then

\[
 \mathfrak g_{\{u,v\}}^H(\omega;w)
 =\inf_{P:u\to v\ {\rm simple\ in}\ H}
       \left[\left(\sum_{i=1}^jM_w(C_i)\right)^2
                                -\sum_{i=1}^jM_w(C_i)^2\right].
 \tag{GR12}
\]

All those clusters merge after opening P. No other lower cluster
merges. This is a source-mass cost, not the length of P and not
an asserted lower bound on the probability that P is open.

## 3. Conditional covariance and the full vacuum average

Association of the unconditioned FK law and monotonicity of I_A^H
give, when g_A^H>0,

\[
 \varphi_H(f\mid I_A^H=1)\ge\varphi_Hf
              \quad\text{for every bounded increasing }f.
 \tag{GR13}
\]

On a finite graph this gives an edgewise ordered coupling of the
two displayed laws. To recall the finite transport argument from PM9,
join each lower state x to its upper states y>=x. For a set T of
lower states, the permitted upper neighbors are its upward closure.
Their upper probability is at least the lower probability of that
closure, hence at least the lower probability of T. These weighted
Hall inequalities produce a unit flow with the prescribed marginals.
No FKG assertion for the conditioned measure is required.

Use GR10 in that actual coupling. Multiplying its expected increment
by g_A^H gives

\[
 \boxed{\quad
 \operatorname{Cov}_{\varphi_H}(S_w^H,I_A^H)
       \ge g_A^H\,\varphi_H[\mathfrak g_A^H(\cdot;w)] .
 \quad} \tag{GR14}
\]

When g_A^H=0 both sides are zero with the convention in GR7.
When g_A^H=1, almost every lower configuration already has even
A parity. It contains a finite F with boundary A, so its repair
cost is zero and both sides again vanish.

Define the complete geometric certificate, retaining the true
normalizer and every positive-probability label, by

\[
 \mathcal P_K(w)=
   \sum_{\substack{B\subseteq K\\g_{\partial B}^H>0}}
       q_K(B)\,\varphi_H[\mathfrak g_{\partial B}^H(\cdot;w)] .
 \tag{GR15}
\]

Equivalently, draw an original vacuum eta^0 and a fresh omega with
law phi_H independently. Then

\[
 \mathcal P_K(w)=
 E_{\eta^0\sim\mathbf P_E^\varnothing}E_{\omega\sim\varphi_H}
       \mathfrak g_{\partial(\eta^0\cap K)}^H(\omega;w).
\]

Sum GR14 with coefficients t^|B|/Z_K, and use GR4, GR5 and GR11:

\[
 \boxed{\qquad
 0\le\mathcal M_K(w)\le\mathcal P_K(w)
              \le R_K(w)\le L_K(w)\le V_E(w).
 \qquad} \tag{GR16}
\]

Here mathcal M_K is PM15's existing minimum-matching certificate.
The argument does not take a sample-dependent choice of H or A
inside a fixed-law expectation. K and its source weights are fixed
before the fresh FK draw. The repair optimization in GR7 is inside
the expectation because GR10 is a pointwise bound valid for every
ordered coupling realization; no path-specific probability estimate
is optimized after its sample.

## 4. The original infinite state without a repair-infimum limit

Take E to be the NN lattice at beta_c and fix finite K and finite A.
The exact free H law and the insertion identities are those of PM36.
The following construction proves GR14 directly in an ordered
coupling of the infinite laws. It does not assert convergence of
the finite-box repair minima to GR7.

Assume g_A^H>0. Exhaust H by finite free boxes containing A and all
endpoints of K, extending configurations by closed exterior edges.
The lower free FK configurations can be coupled increasingly to
their canonical limit. A connection between two fixed A vertices
in the limiting configuration has a finite path witness. Therefore
the partition of A in these increasing configurations eventually
stabilizes almost surely, and its even-parity indicator converges.
In particular the finite g_(A,n) tends to g_A^H>0.

For a bounded cylinder f, both f and the indicator converge in that
coupling, so bounded convergence gives

\[
 \varphi_{H_n}(f\mid I_A^{H_n}=1)
     \longrightarrow \varphi_H(f\mid I_A^H=1).
 \tag{GR17}
\]

The finite conditional laws are well-defined for all sufficiently
large boxes: one finite feasible F eventually lies in every box
and has positive all-open probability.

For each such box choose the finite ordered coupling from GR13.
The pair configuration space is a countable product of finite
spaces, hence compact and metrizable. Take a weakly convergent
subsequence of its coupling laws. The first marginal is phi_H;
GR17 identifies the second on cylinder functions with
phi_H(. | I_A^H=1). Cylinder probabilities determine both probability
laws. Each coordinate order condition is closed and has probability
one in every finite coupling, so the limiting coupling has
omega^-<=omega^+ almost surely.

This is a subsequence of auxiliary coupling laws for one fixed H
and A. It is not a subsequence of physical scales or a field-limit
claim; every fixed real Gaussian scale in section 7 is treated.

The second marginal has I_A^H=1 almost surely by its identified law.
For every realization, its finite parity-path witness supplies the
F in the proof of GR10, even if some cluster is infinite. Apply GR10
in this coupling and integrate. Summable w gives the deterministic
bound W^2 for both source squares and the repair cost, so their
expectations exist directly. This proves GR14 for the actual
infinite laws and every nonnegative w in ell^1.

The finitely many labels in GR4 then give GR15--GR16 without a
further infinite sum over B. This passage needs no finite-cluster
tail, no mean cluster size, and no claim that an infinite optimizing
repair is attained. In particular it does not interchange an outer
free-box limit with a later Gaussian scale limit.

## 5. Exactness on a forest

This section is a finite or countable forest statement, with its
own free FK law. It is a scope check and a useful exact case, not
a claim that the actual finite-deletion graph of Z^3 is a forest.

If H is a forest and A is feasible, there is a unique finite edge
set F_A with boundary A. The symmetric difference of two such sets
would be a finite even subgraph of a forest, which must be empty:
any nonempty finite forest has a leaf of odd degree. Moreover,
the finite-witness argument from section 2 gives

\[
 I_A^H(\omega)=1_{\{F_A\subseteq\omega\}},\qquad
 \mathfrak g_A^H(\omega;w)
                  =S_w^H(\omega\cup F_A)-S_w^H(\omega).
 \tag{GR18}
\]

The free q=2 FK measure on a forest has independent edges with
open probability p/(2-p)=t. Conditioning on F_A being open therefore
amounts exactly to forcing those edges open and leaving every
other edge unchanged in law. The map omega to omega union F_A
is an actual ordered coupling with the two required marginals.
Consequently

\[
 \operatorname{Cov}_{\varphi_H}(S_w^H,I_A^H)
      =g_A^H\,\varphi_H\mathfrak g_A^H,\qquad
                 \mathcal P_K(w)=R_K(w)
          \quad\text{whenever the retained H is a forest}.
 \tag{GR19}
\]

The latter conclusion retains the original q_K for whichever finite
added K is being considered. Infeasible labels still have zero
weight. Countable forests follow from the same product law and the
finite F_A; summable sources use the bound W^2.

## 6. An exact NN cycle separates repair from matching

For an integer r>=1, take only the perimeter edges of the planar
NN rectangle [0,r] times [0,1] in Z^3. Put v_0=(0,0,0),
follow the bottom side to (r,0,0), then the right side and the top
side to v_L=(0,1,0), where L=2r+1. Let H be this L-edge path,
and let K consist of the left vertical edge {v_L,v_0}.
Thus E=H union K is a genuine simple NN cycle of length L+1.
All couplings equal the same fixed beta>0.

Give weight one to v_0 and v_1 and weight zero to every other vertex.
Under the fresh phi_H law the path bits are independent Bernoulli(t),
and

\[
 \varphi_H S_w^H=2+2t,\qquad
 A=\{v_0,v_L\},\qquad g_A^H=t^L,\qquad
 q_K(K)=\frac{t^{L+1}}{1+t^{L+1}} .
 \tag{GR20}
\]

For this A the unique forest repair opens the full path. The repaired
source square is 4. Hence

\[
 \varphi_H\mathfrak g_A^H=2(1-t),\qquad
 \mathcal P_K(w)=R_K(w)
       =\frac{2(1-t)t^{L+1}}{1+t^{L+1}}>0 .
 \tag{GR21}
\]

The matching cost is nonzero only if the first path edge is closed
and every other path edge is open. Indeed, if the first edge is open,
both source vertices are in the v_0 cluster and the other odd cluster
has mass zero. If it is closed, the v_L cluster has mass one precisely
when all L-1 remaining edges connect it to v_1. On that event the two
odd masses are one and one. It follows that

\[
 \varphi_H m_A^H=2(1-t)t^{L-1},\qquad
 \mathcal M_K(w)=t^{L-1}\mathcal P_K(w),\qquad
                 \frac{\mathcal M_K(w)}{R_K(w)}=t^{L-1}.
 \tag{GR22}
\]

For L>=3 the two costs already differ on a positive-probability
configuration where every H edge is closed: matching pairs masses
one and zero at no cost, whereas every actual retained path must
also collect the source at v_1, at cost two. As r increases with
beta fixed, the ratio in GR22 tends to zero.

The actual response in GR21 also tends to zero. Its factor q_K(K)
has not disappeared. This family proves a strict separation of
certificates, not a positive critical scaling amplitude or a
counterexample to a theorem about the full cubic lattice.

There is also no general bound mathfrak g_A^H<=S_w^H analogous to
PM's matching bound. Take an n-vertex path, put weight one at every
vertex, and mark its two endpoints. On the all-closed configuration,
S=n and mathfrak g=n^2-n. More generally its forest formula gives
E mathfrak g=n^2-E S, while

\[
 E_{\varphi_H}S
      =n+2\sum_{d=1}^{n-1}(n-d)t^d
      \le n\,\frac{1+t}{1-t}.
 \tag{GR23}
\]

Thus even the expected geometric repair cost may be much larger than
the lower variance. GR16 bounds its actual q_K-weighted average,
not every conditional-label cost before that weighting.
The matching-collapse proof's use of m_A<=S therefore cannot be
transferred to the new quantity by changing its name.

## 7. Original histories, source envelopes and the remaining estimate

Return to the original critical cubic lattice. For a nonzero
nonnegative summable w, use exactly the proper SP first-pair law

\[
 \nu_w(x,y,h)=
       \frac{w_xw_yG_E(x,y)}{V_E(w)}\,\pi_{x\to y}(h).
 \tag{GR24}
\]

Every zero query remains in K_h. The diagonal x=y has its single
genuine empty history. The adopted critical completion theorem
gives a finite K_h almost surely; no query-count moment is used.
Independently draw an additional original vacuum eta^0. Given h,
draw a fresh omega_h with law phi_(E minus K_h), independently of
that vacuum. GR15 and GR16 give the true original-prior statement

\[
 \boxed{\quad
 \begin{split}
 0\le E_{\nu_w}\mathcal M_{K_h}(w)
 &\le E_{\nu_w}\mathcal P_{K_h}(w)\\
 &=E_{\nu_w}E_{\eta^0}E_{\omega_h}
       \mathfrak g_{\partial(\eta^0\cap K_h)}^{E\setminus K_h}
                                                (\omega_h;w)\\
 &\le E_{\nu_w}R_{K_h}(w)\le V_E(w).
 \end{split}
 \quad} \tag{GR25}
\]

For the empty history the repair cost is zero. Nonnegativity and
GR16 prove integrability in GR25; the much larger fixed-source
bound W^2 is not averaged against a query-count factor.

For fixed omega and F the source-square increment is a quadratic
form with nonnegative coefficients:
sum_(x,y) w_x w_y 1{x,y newly connected by F}. Consequently the
infimum in GR7 is monotone in each nonnegative source coefficient.
If 0<=z_h<=w, keep the original nu_w, vacuum and fresh-deleted
sampling laws unchanged. Entrywise nonnegativity of the response
kernel in PM23 and the same argument give

\[
 0\le E_{\nu_w}\mathcal P_{K_h}(z_h)
       \le E_{\nu_w}R_{K_h}(z_h)
       \le E_{\nu_w}R_{K_h}(w)\le V_E(w).
 \tag{GR26}
\]

In particular, for every real N>0 set
g_N(x)=exp(-|x|_2^2/N^2), A_N^2=sum_(x,y)g_N(x)g_N(y)G_E(x,y),
and w_N=g_N/A_N. These are the original summable Gaussian weights
with V_E(w_N)=1. For any specified r_N>=0 the same prior admits
z_(h,N)=w_N 1_{x notin V_h+B_(r_N)}, with the genuine SP visited
set and the lattice l1 ball used in MB32. GR26 applies to that
far source. It does not supply a new near-buffer error estimate.

The positive lower limits
liminf_N E_(nu_(w_N)) P_(K_h)(w_N)>0, or their far-source versions,
are **not proved**. Neither the forest equality nor the pointwise
optimization gives them. The new target requires control of actual
retained-graph parity repairs with the true joint vacuum label and
history distribution. A vanishing unrestricted-matching lower bound
does not decide it; a large unweighted repair cost does not decide
it either, because q_K can suppress that label as in GR21.

The resulting response is one of the positive terms in the existing
SP/HV four-point variance-loss representation. This note establishes
the new lower interface and its exact tests. It does not construct
the fixed pure-power normalizer, an all-real-mesh limiting field,
non-Gaussianity, full OS properties or Möbius covariance.

## 8. Sources, formation and review boundary

The adopted actual density, conditional coupling, vacuum marginal,
history convention and prior matching are in
[PM36](parity-cluster-matching-response-batch-36.md) and its
[complete existing review](../msg/review-parity-cluster-matching-batch-36.md).
The complete PM main524 and review274 were read for this candidate.
[FH34](full-fk-cluster-response-batch-34.md), lines 1--238, was read
for the original response and the difference from a path-probability
certificate. No new complete FH review is claimed.

The direct peer reads were SP1--280 and SP475--677 at immutable pin
63a39a234d604e289221b6c7de66893e6e23f8b2, and HV315--550 at pin
e2b23524f92a8807ac1993f75d6ca8f174e81fa8. SP supplies the actual
first-pair kernel and its credited HC proper-completion premise.
HV was read to check its distinct source-square-biased FK completion
and the Var(S)/V correction; that completion is not used as a new
lower bound here. The new author has not read complete SP, HV or HC
proof packets in this batch and does not inherit other agents'
readback or independent-review claims.

The local UG41 lines 1--168 were read for the exact definition and
stated scope of the earlier minimum-matching obstruction. Its proof
is not an input to GR7--GR26. Local keyword screening found PM36's
earlier parity-repair section; it does not establish exhaustive
novelty across other units or literature. Public lower-bound and
random-current navigation is background only, not a new proof premise.

The geometric cost, path characterization, response inequality,
forest equality, NN cycle separation and source-envelope application
were formed by /root/global_route. Root supplied the precise
finite-conditional-coupling compactness route used in section 4,
including the need to avoid a claimed limit of repair infima and to
dispose of infeasible labels without infinity times zero. Root is
a mathematical coauthor of this manuscript and cannot supply its
nonauthor review. Author self-checks are not independent review.

The finite examples above are exact hand calculations. No simulation,
CAS or numerical model enumeration is a premise. Any later diagnostic
or document checks will be recorded with their actual scope in the
[formation record](../msg/formation-geometric-parity-repair-response-batch-42.md).
The completed candidate still requires complete nonauthor review.
