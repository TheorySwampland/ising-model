# Critical source completion through finite FK couplings

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11.  
**Author:** /root/history_stress.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Status:** HC1--HC22 and the entire manuscript passed the
[full nonauthor review](source-completion-response-review.md)
by /root/frontier_transfer, with no unresolved mathematical objection.
The reviewed mathematical freeze is Git blob
196b3cffab9ada5d19e57c53da01db2d5173cc2f, 25,325 bytes, 595 lines.
The author read the complete 528-line review, Git blob
7c6897d202802f909522d6277ca68d5ac8c9422b, and accepted its exact scope.
Only this status changed after that review; author readback is not
another independent review. This manuscript is separate from the
already reviewed [HS manuscript](history-stress-response.md);
the HS mathematical text has not been changed.

## 0. Result, scope, and the remaining quantitative problem

For the original zero-field nearest-neighbor Ising model on
\(\mathbb Z^3\), at its actual critical inverse temperature \(\beta_c\),
the source-completing exploration of [EX Section 3](source-exterior-response.md)
terminates almost surely in the infinite free parity law for every
fixed finite even source set \(B\). Every queried zero edge is counted.
In particular, the limiting masses EX22 exhaust the source law:
\[
 q_{B,N}\downarrow0,\qquad \sum_{h\ {\rm terminal}}\pi_B(h)=1 .
\tag{HC1}
\]
This removes the qualitative completion premise in EX24--EX25 for
this original model and these fixed sources.

The proof uses an exact finite FK--parity coupling and the established
vanishing of spontaneous magnetization at criticality. It also gives
a finite-size tail in terms of the actual plus-boundary magnetizations:
for sufficiently large integer \(R\),
\[
 G_B\,q_{B,6|Q_R|}
 \le \sum_{y\in B}
       \mu^+_{Q_{R-1},\beta_c}(\sigma_y)
 \longrightarrow0,\qquad Q_R=[-R,R]^3\cap\mathbb Z^3 .
\tag{HC2}
\]
No decay exponent for this right side is inserted.

Neither M0 nor a normalization \(b_a\) is needed for HC1--HC2.
The result supplies no finite moment of the query count, no uniform
estimate for source sets moving with the mesh, and no payment for the
raw \(a^{-3}\) stress sum. The quantitative, premise-dependent
statements HS21--HS25 retain exactly their previous hypotheses and
content. Section 6 gives an additional uniform local-parameter result
only for a fixed finite set of actual NN couplings.

## 1. A finite free FK law and uniform parity subgraphs

First fix a finite connected free NN graph \((V,E)\) and a common
\(\beta>0\). Retain every vertex, including any isolated vertices
arising in subgraphs. Write
\[
 t=\tanh\beta,\quad p=1-e^{-2\beta},\quad
 Z_B^{\rm HT}=\sum_{\partial\eta=B}t^{|\eta|},\quad
 P^B(\eta)=\frac{t^{|\eta|}1_{\{\partial\eta=B\}}}{Z_B^{\rm HT}},
 \quad G_B=\frac{Z_B^{\rm HT}}{Z_\varnothing^{\rm HT}} .
\tag{HC3}
\]
Every source list is first reduced to its parity set \(B\).
Here \(B\) is even; odd sets do not define this probability law.
Connectedness and positive couplings give \(G_B>0\), including
\(G_\varnothing=1\).

The elementary edge identity
\[
 e^{\beta\sigma_u\sigma_v}
  =e^\beta\big[(1-p)+p\,1_{\{\sigma_u=\sigma_v\}}\big]
\]
gives, after summing spins, the finite free FK law
\[
 \varphi^f(\omega)=\frac1{Z_{\rm FK}}\,
       2^{k(\omega)}p^{|\omega|}(1-p)^{|E|-|\omega|}.
\tag{HC4}
\]
Conditional on \(\omega\), assign an independent uniform sign to
each of its \(k(\omega)\) components. The resulting spin marginal
is precisely the original finite free Ising law. This derives the
finite spin/FK identity needed below.

For a fixed \(\omega\), the number of its even subgraphs is
\[
 \#\{\eta\subset\omega:\partial\eta=\varnothing\}
       =2^{|\omega|-|V|+k(\omega)} .
\tag{HC5}
\]
Indeed, choose a spanning forest of \(\omega\). Choose arbitrarily
the bits on its nonforest edges. Starting at the leaves of each
tree, parity then determines each remaining forest-edge bit
uniquely; the last vertex is automatically even. There are
\(|\omega|-|V|+k(\omega)\) freely chosen bits.

Sample \(\omega\) under HC4 and then an even \(\eta\subset\omega\)
uniformly. Dividing HC4 by HC5 makes the joint weight proportional to
\[
 2^{|V|}(p/2)^{|\omega|}(1-p)^{|E|-|\omega|}
      1_{\{\eta\subset\omega,\ \partial\eta=\varnothing\}} .
\tag{HC6}
\]
For fixed \(\eta\), sum independently over the edges of
\(\omega\setminus\eta\). Its marginal weight is proportional to
\[
 (p/2)^{|\eta|}(1-p/2)^{|E|-|\eta|}.
\]
Since \(p/(2-p)=t\), this is exactly \(P^\varnothing\).
In particular, vacuum occupied parity edges are contained in
the sampled free FK configuration.

The corresponding source version is equally exact. Define the finite
event
\[
 A_B(\omega)=
 \{\text{every component of }\omega\text{ contains an even number
 of vertices of }B\}.
\]
The conditional spin coloring gives
\[
       \varphi^f(A_B)=\mu^f(\sigma_B)=G_B .
\tag{HC7}
\]
The product of the cluster signs has conditional expectation one
on \(A_B\) and zero otherwise. A subgraph
\(\eta\subset\omega\) with \(\partial\eta=B\) exists exactly on
\(A_B\): necessity is the degree-sum parity in each component;
sufficiency follows by pairing its source vertices along forest
paths. Whenever it exists, the set of all such \(\eta\) is a
translate, under symmetric difference, of the even cycle space,
and so also has cardinality HC5.

Consequently the following finite experiment has marginal \(P^B\):
\[
 \omega\sim\varphi^f(\,\cdot\,\mid A_B),\qquad
 \eta\mid\omega\ \text{uniform among }
           \{\eta\subset\omega:\partial\eta=B\}.
\tag{HC8}
\]
The verification repeats HC6 with \(\partial\eta=B\); \(A_B\) is
then implied and contributes only the normalization \(G_B\).
For every increasing event \(\mathcal E\) of occupied edges, this
coupling gives
\[
       G_B P^B(\mathcal E)
          \le \varphi^f(\mathcal E\cap A_B)
          \le \varphi^f(\mathcal E).
\tag{HC9}
\]
All uniform selections and all conditioning on \(A_B\) in this
section take place on finite graphs. No uniform measure on an
infinite cycle space, or conditioning on an infinite-cluster
partition, has been introduced.

## 2. From the critical spin theorem to finite FK clusters

We give the precise finite boundary comparison rather than assume
an infinite-volume FK coloring statement. Let a free box
\(\Lambda\) contain \(Q_R\), and let \(x\in Q_{R-1}\).
Conditional on the edges outside \(E(Q_R)\), the internal FK law
has the boundary partition of \(\partial Q_R=Q_R\setminus Q_{R-1}\)
induced by exterior connections. This follows by factoring the
cluster count in HC4: exterior components disjoint from the
boundary contribute a constant; every other exterior component
identifies its boundary vertices.

For any prescribed boundary partition, the conditional probability
that one internal edge is open, given all the other edges, is
\[
 p\quad\hbox{if its endpoints are already connected},\qquad
 \frac{p}{2-p}\quad\hbox{otherwise}.
\]
Connection here includes the prescribed identifications. These
probabilities increase when edges are added or the boundary is
more strongly wired. Coupled finite heat-bath updates, using the
same edge and uniform random variable in both systems, preserve
that order. Their finite irreducible chains converge to the
respective FK laws. Thus any induced boundary partition is
dominated by the partition wiring all of \(\partial Q_R\) together.

In that fully wired law, fix the wired component's spin to \(+1\)
and independently color every other component by a uniform sign.
The same edge identity used for HC4 identifies the spin marginal
on \(Q_{R-1}\) with the ordinary plus-boundary Ising law there.
Edges having both endpoints in the boundary contribute constants.
The factor two for the wired component is also a constant and
does not change the normalized FK law. Therefore
\[
 \begin{split}
 \varphi^f_{\Lambda,\beta}
  \big(x\stackrel{\omega|_{E(Q_R)}}\longleftrightarrow\partial Q_R\big)
 &\le \varphi^{\rm wired}_{Q_R,\beta}
                 (x\longleftrightarrow\partial Q_R)\\
 &=\mu^+_{Q_{R-1},\beta}(\sigma_x)
       =:m^+_{R,\beta}(x).
 \end{split}
\tag{HC10}
\]
The connection event is a finite cylinder. A path from \(x\)
to the boundary in a larger graph has an initial segment up to
its first boundary hit that lies in \(Q_R\), so this comparison
also controls the usual boundary-hit event.

The only critical analytic theorem used here is
\[
       m^*(\beta_c)=0,\qquad
       m^+_{R,\beta_c}(x)\longrightarrow0
              \quad\text{for every fixed }x\in\mathbb Z^3 .
\tag{HC11}
\]
The first assertion is the nearest-neighbor \(d=3\) application
of Aizenman--Duminil-Copin--Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
Corollaries 1.4--1.5 and Section 3.3, with the main critical
criterion and its proof in Theorem 1.2 and Sections 3.1--3.2.
The model here has exactly their zero field, translation-invariant
unit NN interaction; it is ferromagnetic, locally finite,
aperiodic and reflection positive, and the associated walk in
three dimensions is transient. The second assertion follows from
their definition and free/plus thermodynamic limits in Section 1.1,
with translation invariance of the infinite plus state.
We use this zero-magnetization conclusion only, without a rate.

For completeness the infinite free FK law can be obtained using
the same finite comparisons. The restriction of a larger free
box to a smaller one is a mixture of boundary wirings, each
dominating the smaller free law. Thus every increasing cylinder
probability increases with the boxes. Inclusion-exclusion
recovers every cylinder pattern from such probabilities, giving
a unique weak limit \(\varphi^f_\beta\) on the countable edge
product space. Pass \(\Lambda\uparrow\mathbb Z^3\) in HC10 at
fixed \(R\), then let \(R\to\infty\) at \(\beta=\beta_c\).
Local finiteness of the graph identifies an infinite component
with connections to every distant boundary. Hence
\[
 \varphi^f_{\beta_c}(x\text{ lies in an infinite component})=0,
 \qquad
 \varphi^f_{\beta_c}(\text{all components are finite})=1 .
\tag{HC12}
\]
The second assertion follows by a countable union over \(x\).
It has been derived from the primary spin theorem and explicit
finite couplings, without an additional infinite-FK theorem.

## 3. The infinite parity law and a bounded source toggle

The vacuum parity law has an unambiguous free-box limit.
For any fixed finite edge set \(K\), the finite HT and spin
partition functions give
\[
 P^\varnothing_\Lambda(\eta|_K=0)
  =(\cosh\beta)^{|K|}
       \mu^f_{\Lambda,\beta}
          \left(e^{-\beta\sum_{e\in K}\sigma_{e^-}\sigma_{e^+}}\right).
\tag{HC13}
\]
The right side is a bounded local spin expectation and converges
in the free limit. Inclusion-exclusion expresses each other
parity pattern on a finite set in terms of all-zero events.
Thus all cylinder probabilities converge consistently and
define \(P^\varnothing_\beta\). Its boundary is empty almost
surely: each vertex parity is a cylinder involving its six edges,
and there are only countably many vertices. This is the local
construction also used in CF Section 6 and EX Section 6.

In the finite coupling HC6, a parity connection is an FK
connection. Taking the limit of each finite boundary event in
HC10 therefore gives the same bound for
\(P^\varnothing_{\beta_c}\). HC11 then proves that all vacuum
parity components are finite almost surely. Equivalently one
could pass a subsequence of the joint laws HC6, since the
relation \(\eta\subset\omega\) is closed; that alternative
does not require any infinite uniform-subgraph assertion.

Fix a finite even \(B\). Choose a fixed finite edge set \(S\)
with \(\partial S=B\), by pairing the vertices of \(B\) along
finite NN paths and taking their symmetric difference.
Set \(\tau_S\xi=\xi\triangle S\) and
\[
 W_S(\xi)=\prod_{e\in S}t^{\,1-2\xi_e},\qquad
             t^{|S|}\le W_S\le t^{-|S|}.
\]
For every sufficiently large finite box and every function \(F\)
on parity configurations, the change of variables
\(\eta=\tau_S\xi\) gives
\[
 P^B_\Lambda(F)
   =\frac{E_{P^\varnothing_\Lambda}
                   [W_S(\xi)F(\tau_S\xi)]}
          {E_{P^\varnothing_\Lambda}W_S},\qquad
 E_{P^\varnothing_\Lambda}W_S=G_{B,\Lambda}.
\tag{HC14}
\]
In particular \(G_{B,\Lambda}\ge t^{|S|}>0\).
The weight \(W_S\) is a bounded local function, so both numerator
and denominator converge for each cylinder \(F\).
This defines the unique free-box limit
\[
 P^B_\beta=(\tau_S)_\#
        \left(\frac{W_S}{G_B}\,P^\varnothing_\beta\right),
 \quad G_B=E_{P^\varnothing_\beta}W_S
               =\mu^f_\beta(\sigma_B)>0,\quad
 t^{2|S|}\le \frac{W_S}{G_B}\le t^{-2|S|}.
\tag{HC15}
\]
The expression is independent of the choice of \(S\), since all
its cylinder probabilities are the same finite-box limits.
It is a bounded tilt of the vacuum law followed by a finite
toggle. It is not an absolute-continuity assertion between
\(P^B_\beta\) and \(P^\varnothing_\beta\) on their distinct
boundary supports when \(B\ne\varnothing\).

A finite toggle cannot turn an all-finite-component
configuration into one with an infinite component. Deleting
edges only splits components; adding finitely many edges joins
only finitely many old components touching their finitely many
endpoints. Their union is finite. The bounded tilt preserves
almost-sure properties. Thus at criticality
\[
  P^B_{\beta_c}
   \big(\partial\eta=B\text{ and every occupied parity component
       is finite}\big)=1 .
\tag{HC16}
\]
This conclusion holds for every fixed finite even \(B\), without
the bump premise or an assumption on its correlation decay.

## 4. The complete EX exploration, including zero queries

Run exactly the deterministic EX Section 3 rule, with its fixed
neighbor order and fixed rule for choosing a residual source.
Initially \(K=k=\varnothing\) and \(R=B\). At an active
\(v\in R\), query distinct unqueried incident edges until an odd
one \(\{v,w\}\) appears. Every queried edge enters \(K\);
only that odd edge enters \(k\). Update
\(R\) to \(R\triangle\{v,w\}\), continue the trail or start at
another residual source as prescribed, and stop when \(R\)
is empty.

For every finite prefix the invariant
\(\partial(\eta|_{E\setminus K})=R\) remains valid on
\(\mathbb Z^3\), because the verification is vertexwise and
each vertex has finite degree. In particular an active source
has an odd number of unqueried odd incident edges. The search
cannot fail while \(R\ne\varnothing\).

Let \(C_B(\eta)\) be the union of the occupied \(\eta\)-components
meeting \(B\). Under HC16 this is a finite set. Every active or
visited vertex belongs to \(C_B\): new active vertices are
reached through occupied edges from an old active vertex, and
each new trail starts at an original source or at an already
visited endpoint. A zero query can have its other endpoint
outside \(C_B\), but does not move the active vertex. Therefore
every queried edge is incident to \(C_B\), and each is queried
at most once. If \(\tau\) is the number of queries, then
\[
             \tau=|K_H|\le6|C_B(\eta)|<\infty
                       \quad P^B_{\beta_c}\text{-almost surely}.
\tag{HC17}
\]
To justify completion rather than just this bound on possible
queries, suppose the procedure never completed. Its parity
invariant would always require another available odd edge and
therefore further queries. This contradicts the finite number
of incident edges just counted. The terminal state consequently
has \(R=\varnothing\). This proves HC1.

For the empty set \(B\), the rule stops immediately with its
single empty history, \(\tau=0\) and \(q_{\varnothing,N}=0\).
For nonempty \(B\), neither vertex self-avoidance nor a finite
expectation of \(|C_B|\) or \(\tau\) was used.

## 5. A source-weighted plus-boundary tail and the limiting mixture

There is also a direct tail bound that retains the source
normalization. Suppose \(B\subset Q_{R-1}\), and first work in
a finite free box \(\Lambda\supset Q_R\). If all active vertices
remain in \(Q_R\), at most \(6|Q_R|\) distinct edges can be
queried. Thus \(\tau>6|Q_R|\) forces an occupied path from an
original source to \(\partial Q_R\). Apply the finite source
coupling HC8, the union bound over the distinct vertices of
\(B\), and HC10:
\[
 \begin{split}
 G_{B,\Lambda}P^B_\Lambda(\tau>6|Q_R|)
 &\le G_{B,\Lambda}
     P^B_\Lambda(B\stackrel{\eta|_{E(Q_R)}}\longleftrightarrow
                                                \partial Q_R)\\
 &\le \sum_{y\in B}
      \varphi^f_{\Lambda,\beta_c}
       (y\stackrel{\omega|_{E(Q_R)}}\longleftrightarrow\partial Q_R)\\
 &\le\sum_{y\in B}m^+_{R,\beta_c}(y).
 \end{split}
\tag{HC18}
\]
The event of completing within a fixed \(N\) queries is a finite
union of finite cylinders: the rule can inspect only edges
within graph distance \(N\) of the fixed original sources.
Its probability therefore passes to the parity limit HC15.
Taking \(\Lambda\uparrow\mathbb Z^3\) in HC18 at fixed \(R\)
gives HC2, and then HC11 gives HC1 again with an explicit
finite-size upper bound. This argument does not pass a
nonlocal event \(A_B\) through the infinite-volume limit.

For any terminal finite history, its cylinder probability is
exactly the free limit of EX11, namely EX22:
\[
 \pi_B(h)
 =\frac{(\tanh\beta_c)^{L_h}(\cosh\beta_c)^{|K_h|}}{G_B}\,
       \mu^f_{\beta_c}
           \left(e^{-\beta_c\sum_{e\in K_h}\sigma_{e^-}\sigma_{e^+}}
           \right).
\tag{HC19}
\]
The family of finite terminal histories is countable, its
events are disjoint, and HC17 says their union has probability
one. Therefore its tail is precisely EX23,
\(q_{B,N}=P^B_{\beta_c}(\tau>N)\), with no missing infinite-history
mass.

Write \(\tau_e=\sigma_{e^-}\sigma_{e^+}\) for a spin bond.
Fix a finite multilinear edge-polynomial representative
\(\mathcal P(z)=\sum_Sc_S\prod_{e\in S}z_e\), with each edge
appearing at most once per monomial. Reduce repeated edge
powers using \(\tau_e^2=1\) before recording, and fix the
coefficients and edge representation before observing the
history. For this representative, the record \(X_h\) of
EX13--EX15 is uniformly bounded by the finite polynomial
constant \(M_{\mathcal P}\) in EX24.
Hence the exact identity becomes the absolutely convergent sum
\[
 \frac{\mu^f_{\beta_c}[\sigma_B\mathcal P(\tau_e)]}{G_B}
    =\sum_h\pi_B(h)\,
          \mu_{K_h}[\mathcal P(X_h)] ,
 \qquad
       \overline\mu_{B,\infty}:=\sum_h\pi_B(h)\mu_{K_h}
                  \text{ is a probability measure}.
\tag{HC20}
\]
Here \(\mu_{K_h}\) is the genuine free state with every queried
edge deleted, including its zero-parity queries. The observable
record stays inside the expectation. The positive fresh-spin
mixture \(\overline\mu_{B,\infty}\) is the separately sampled
experiment of EX25; it does not identify the signed spin
insertion \(\sigma_B\) with a positive conditional spin law.
Its truncated/fallback version EX25 converges in total
variation to this mixture, with probability-normalized total
variation at most \(q_{B,N}\).

At any fixed mesh the compactly supported raw stress is a
finite such polynomial, so HC20 applies with its actual
normalization and record. Its bound
\(M_{\mathcal P}\le C_{\beta_c}\mathcal A(E)\), with
\(\mathcal A(E)=O(a^{-3})\), remains. Taking \(N\to\infty\)
first at fixed mesh and fixed sources is legitimate; claiming
that this pays a joint \(N(a),a\to0\) limit would require a
separate uniform bound.

## 6. Fixed local coupling parameters and differentiated history tails

One useful consequence of the same local construction concerns
actual NN coupling variations. Fix a finite deterministic set
\(F\subset E(\mathbb Z^3)\) once and for all. For \(e\in F\)
replace \(\beta_c\) by \(\kappa_e>0\), leaving every other
original coupling at \(\beta_c\). Let
\(\kappa\) range in a fixed compact subset
\(\mathcal K\Subset(0,\infty)^F\).
The free parity law with the same fixed even \(B\) obeys
\[
 \frac{dP^B_\kappa}{dP^B_{\beta_c}}(\eta)
   =R_\kappa(\eta)
   :=\frac{L_\kappa(\eta)}
             {E_{P^B_{\beta_c}}L_\kappa},\qquad
 L_\kappa(\eta)=
      \prod_{e\in F}
         \left(\frac{\tanh\kappa_e}{\tanh\beta_c}\right)^{\eta_e}.
\tag{HC21}
\]
This is first the finite HT change of weights and then its
limit, since \(L_\kappa\) is a positive bounded cylinder.
The original critical baseline \(P^B_{\beta_c}\) in this
formula is the genuine probability law already constructed
in HC15. No signed spin insertion is used as a reference
probability.

For every multi-index \(\alpha\) with \(|\alpha|\le2\),
there is a finite constant \(C_{F,\mathcal K,\alpha}\) such that
\(\sup_{\kappa\in\mathcal K,\eta}
|\partial_\kappa^\alpha R_\kappa(\eta)|
\le C_{F,\mathcal K,\alpha}\).
Indeed, \(L_\kappa\) has only finitely many possible local
patterns, all its indicated derivatives are uniformly
bounded, and its expectation has a uniform positive lower
bound. The quotient rule proves the assertion also for
mixed second derivatives.

Use the same deterministic EX rule at every parameter; its
history events then do not depend on \(\kappa\). With
\(\pi_{B,\kappa}(h)=P^B_\kappa(H=h)\), HC1, dominated
differentiation and the preceding bound give
\[
 \begin{split}
 \sup_{\kappa\in\mathcal K}
       P^B_\kappa(\tau>N)
       &\le C_{F,\mathcal K,0}\,q_{B,N}\longrightarrow0,\\
 \sum_{|K_h|>N}
       \sup_{\kappa\in\mathcal K}
           |\partial_\kappa^\alpha\pi_{B,\kappa}(h)|
       &\le C_{F,\mathcal K,\alpha}\,q_{B,N}
                                      \longrightarrow0
                \qquad (|\alpha|\le2),\\
 \partial_\kappa^\alpha\sum_h\pi_{B,\kappa}(h)
       &=\sum_h\partial_\kappa^\alpha\pi_{B,\kappa}(h)
         =\partial_\kappa^\alpha1 .
 \end{split}
\tag{HC22}
\]
For the middle inequality, write each derivative as
\(E_{P^B_{\beta_c}}[
\partial^\alpha R_\kappa\,1_{\{H=h\}}]\), bound it before
the parameter supremum, and sum the disjoint history events.
This avoids an interchange of an uncontrolled supremum and
an expectation. Completion also holds under every
\(P^B_\kappa\) by its absolute continuity.

HC22 supplies a uniform tail justification for the first two
derivatives of the history normalizer, and for bounded
parameter-independent history observables, along a fixed
finite set of genuine local coupling directions. Together
with the exact finite formulas it removes an infinite-history
normalization issue in that local use of HS1--HS8. The local
means and signed contact terms of HS remain. For fixed
\(F,\mathcal K\), the constants
\(C_{F,\mathcal K,\alpha}\) can be chosen independently of
\(B\). The bound still contains \(q_{B,N}\), so it does not
prove uniform vanishing of \(q_{B_a,N(a)}\) for moving sources.
No uniform constant is provided for \(|F|\to\infty\), including
a deformation supported on \(O(a^{-3})\) bonds.

## 7. Source audit, limits, and nonclaims

The analytic input HC11 was checked directly in the versioned
primary manuscript:
Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius,
*Random Currents and Continuity of Ising Model's Spontaneous
Magnetization*, arXiv:1311.1937v3, **29 June 2014**,
published in *Communications in Mathematical Physics* **334**,
719--742 (**2015**),
[DOI 10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y).
The preprint version date and publication year are different.
No search crawl date is used as a mathematical version.

Actual primary reading covered Section 1.1, Theorem 1.2,
the complete Section 1.4, the infinite-current constructions
and proofs in Sections 2.2--2.3, the complete proofs in
Sections 3.1--3.3, and Appendix A. The end of the finite
switching proof and the statement of Appendix B.1 were also
read. No claim of a complete read of the whole paper is made,
and no result requiring an unread Appendix B proof is adopted.
The author's 20 February 2014 PDF at
[unige.ch](https://www.unige.ch/~duminil/publi/Ising3d.pdf)
was first used to inspect the setup and theorem statements;
the exact v3 HTML and its proof were then checked. The
versioned v3 PDF request failed, so it was not treated as a
successful full-paper read.

Owned-unit inputs actually read were the entire ENTRY.md,
input/problem.md and input/README.md; the entire EX and CF
manuscripts; DS lines 1--540 including the operative finite
FK/ES construction; and the entire already reviewed HS
manuscript. In this HC phase, EX lines 1--180 and 186--538
were read back for the definitions, actual query rule,
multilinear record and limit assertions. The ADS source entry in
input/batch02-source.json and the source ledger in
work/series-decoration.md lines 560--590 were read only as
source-discovery metadata. Exact blob versions and the
contribution roles are preserved in the companion
[handoff](../msg/source-completion-response.md).
Other units were not used as proof inputs here.

The finite cycle-space count, both finite parity/FK joint
laws, the boundary comparison, the source toggle, and the
local parameter-tail statements have been proved above;
their correctness is not delegated to a prior PASS label.
The only imported critical theorem is HC11 in its exact
original-model scope. The derivations do not use a
subcritical exponential-decay assertion at criticality.

The order used throughout is: fix the finite sources and
finite observations; take free boxes to infinity on
cylinders; then send the query cutoff or boundary radius
to infinity. The infinite source law and its countable
history mixture are now fully defined. A finite almost-sure
query count can still have infinite expectation. In
particular, HC1 does not license the mean-dose bound EX26
with an unverified infinite mean, a mesh-uniform annealed
stress estimate, a Ward normalization, or special conformal
covariance.
