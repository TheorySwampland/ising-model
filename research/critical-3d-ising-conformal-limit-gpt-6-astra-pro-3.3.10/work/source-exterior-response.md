# Source completion and the exact exterior record of the stress

**Unit:** Ising 3.3.10.  
**Batch:** 11, 2026-10-09.  
**Author:** /root/source_exterior.  
**Read baseline:** 3f4424e14234e47fa5fc8c49252d5959a7e515cd.  
**Status:** EX1--EX28 and the complete manuscript passed the
[full nonauthor review](source-exterior-response-review.md)
by /root (Lacia), with no mathematical revision. The reviewed proof
freeze is Git blob 047a5ca36107e37e58247c174918bc12354d7472,
664 lines. The author read the entire 276-line review,
Git blob 869f063e0776dd3d2f98564595e0a074a68bf30f, and accepted
its stated scope. Only this status changed after that review.

## 0. Result and its place in the Ward problem

The source-dependent exterior parity in [CF16](current-fusion-response.md)
admits a completely specified finite exploration. Its terminal history
does produce a vacuum high-temperature law on a genuinely deleted NN
graph. The deletion includes every queried zero edge. Before source
completion, the remaining law has exactly the residual sources displayed
below; it is generally not the vacuum law.

The main new identity transfers the **whole actual traceless stress**
through this exploration. Conditional on a complete history, each
unqueried edge is replaced by its original spin bond, whereas a queried
edge leaves the scalar \(\tanh\beta\) or \(\coth\beta\) determined by its
recorded parity. Thus
\[
 \mu_\Lambda[\sigma_B T_a^0(E)]
   =G_{B,\Lambda}\,
       \mathbb E_{\pi^\Lambda_B}
           \mu_{\Lambda\setminus K_h}[T_{a,h}(E)] .
\tag{EX1}
\]
The precise tensor \(T_{a,h}\) is given in Section 4. Its difference
from the original \(T_a^0\) is supported only at actual tensor centers
whose defining edges were queried, with coefficients bounded uniformly
in the history. This is a positive mixture with an explicit local
observable record. It is not a positive spin law realizing the signed
insertion \(\sigma_B\), and the record cannot be discarded using field
Wasserstein stability.

An exact plaquette table, a source-completion proof, all history
normalizers, a quantitative truncation remainder and the legitimate
DS field-mixture interface are supplied below. No bound on the actual
critical exploration length or its shear-hitting probability is assumed
proved. No Ward coefficient or SCT limit is obtained from these finite
identities alone.

## 1. High-temperature convention and a queried-edge conditional law

Work first in a finite connected free NN box \(\Lambda\), with edge
set \(E_\Lambda\), all present couplings \(\beta>0\), and
\[
 t=\tanh\beta\in(0,1),\qquad
 Z_A(F)=\sum_{\substack{\eta\subset F\\\partial\eta=A}}t^{|\eta|},
 \qquad
 P^A_F(\eta)=\frac{t^{|\eta|}1_{\{\partial\eta=A\}}}{Z_A(F)} .
\tag{EX2}
\]
Here \(F\subset E_\Lambda\) retains all vertices, including isolated
ones. Set \(Z_A(F)=0\) when no such parity graph exists. Every source
list is reduced to its parity set: repeated vertices cancel in pairs.
An odd source set has zero spin correlation and does not define a
current probability. For an even \(B\) in the connected original box,
\[
 G_{B,\Lambda}=\mu_\Lambda(\sigma_B)
                  =Z_B(E_\Lambda)/Z_\varnothing(E_\Lambda)>0 .
\]
The empty source set is allowed throughout.

Suppose a deterministic adaptive algorithm has queried distinct edges
in \(K\) and observed the parity pattern \(k\subset K\). The algorithm
is required to make every next query and stopping decision from its
already observed data. For any fixed possible history, its event is
the cylinder \(\eta|_K=k\). Put
\[
       R=B\triangle\partial k,\qquad F=E_\Lambda\setminus K .
\]
Factoring the HT weight gives the exact formulas
\[
 P^{B}_{E_\Lambda}(\hbox{this history})
      =\frac{t^{|k|}Z_R(F)}{Z_B(E_\Lambda)},\qquad
 \mathcal L(\eta|_F\mid\hbox{this history})=P^R_F .
\tag{EX3}
\]
There is no factor \((1-t)\) for a revealed zero edge. Such an edge
is absent from \(F\), and its probability is encoded by the partition
function ratio. Histories with zero numerator are excluded.

For example, querying \(e=\{u,v\}\in F\) has conditional probability
\[
 P(\eta_e=1\mid h)
 =\frac{tZ_{R\triangle\{u,v\}}(F\setminus\{e\})}
        {Z_R(F\setminus\{e\})
            +tZ_{R\triangle\{u,v\}}(F\setminus\{e\})}.
\tag{EX4}
\]
The denominator is exactly \(Z_R(F)\). The corresponding zero
probability has numerator \(Z_R(F\setminus\{e\})\).
This formula retains the residual source and the full denominator
even when one of its summands is zero. In general the residual
source \(R\) must not be set to \(\varnothing\).

The cylinder assertion in EX3 deserves explicit justification.
Run the deterministic rule on any two configurations with the recorded
values on \(K\). Induction over the queries shows that the query order,
observed bits and stopping decision agree. The rule has inspected no
edge outside \(K\). Hence fixing the history adds no constraint beyond
the displayed cylinder. A deterministic rule also prevents two
different histories from representing the same cylinder with the same
queried pattern.

## 2. The actual plaquette exterior law and its table

Label a coordinate plaquette exactly as in CF11:
\[
 0=x,\quad1=x+e_i,\quad2=x+e_j,\quad3=x+e_i+e_j,\qquad
 a=01,\quad b=02,\quad c=13,\quad d=23.
\]
Write \(P=\{a,b,c,d\}\), \(V_P=\{0,1,2,3\}\), and
\(F=E_\Lambda\setminus P\).
For a fixed exterior parity \(\zeta\subset F\), feasibility requires
\[
 \partial\zeta\setminus V_P=B\setminus V_P,\qquad
 S=(B\cap V_P)\triangle(\partial\zeta\cap V_P).
\]
The internal boundary is then precisely \(S\). Every feasible \(S\)
is even, and the two internal configurations differ by the full cycle.
Their total internal weight is
\[
\begin{array}{c|c|c}
 S & \hbox{number of boundary patterns of this kind} & z_S(t)\\ \hline
 \varnothing &1&1+t^4\\
 \hbox{an adjacent corner pair} &4&t+t^3\\
 \{1,2\}\ \hbox{or}\ \{0,3\}&2&2t^2\\
 V_P&1&2t^2
\end{array}
\tag{EX5}
\]
For the empty boundary, the allowed subgraphs are the empty graph and
the full cycle. For an adjacent pair, they are the length-one and
length-three paths. For an opposite pair, they are the two length-two
paths. For all four corners, they are the two perfect matchings.
This proves the table without a numerical enumeration.

In particular, summing over the exterior graph gives
\[
 \begin{split}
 Z_B(E_\Lambda)&=\sum_{S\subset V_P,\ |S|\ {\rm even}}
                         z_S(t)Z_{B\triangle S}(F),\\
 P^B_{E_\Lambda}(\partial(\eta|_P)=S)
       &=\frac{z_S(t)Z_{B\triangle S}(F)}
                   {\sum_Uz_U(t)Z_{B\triangle U}(F)},\\
 \mathcal L(\eta|_F\mid\partial(\eta|_P)=S)
       &=P^{B\triangle S}_F .
 \end{split}
\tag{EX6}
\]
The last line has a source-shifted law, not a vacuum law in general.
Corner sources are included by the same symmetric difference; no
external-label separation is needed.

The two shear-active patterns have equal internal weights. Therefore,
whenever their combined probability is positive, their conditional
signed bias is exactly
\[
 \mathbb E^B\!\left[
  1_{\{S=\{1,2\}\}}-1_{\{S=\{0,3\}\}}
       \,\middle|\,S\in\{\{1,2\},\{0,3\}\}\right]
 =\frac{Z_{B\triangle\{1,2\}}(F)-Z_{B\triangle\{0,3\}}(F)}
        {Z_{B\triangle\{1,2\}}(F)+Z_{B\triangle\{0,3\}}(F)}.
\tag{EX7}
\]
This conditional direction bias is independent of the common positive
coupling assigned to the four internal edges, when the exterior
couplings are held fixed. The probability of entering the shear-active
sector still changes with that coupling. At zero internal coupling
the sector has zero probability, so no conditional assertion at zero
is made.

With \(\kappa_\beta=\beta(\coth\beta-\tanh\beta)^2/4\), CF16 and
EX6 give
\[
 \mu_\Lambda[Q^0_{ij}\sigma_B]
  =\frac{2\kappa_\beta t^2}{Z_\varnothing(E_\Lambda)}
       \big[Z_{B\triangle\{1,2\}}(F)
                       -Z_{B\triangle\{0,3\}}(F)\big].
\tag{EX8}
\]
Converting the HT partition functions back to spin partition
functions reproduces CF21 with the exact factor
\(\beta/[2\mu_F(e^{\beta\sum_{e\in P}\sigma_e})]\).
The table and EX7 identify which source-shifted exterior weight
carries that scalar rule; they do not create a common tensor
renormalization coefficient.

## 3. A source-completing exploration on the actual NN graph

Fix an order of the six directed neighbors at every vertex and a
deterministic order on finite source sets. Initialize \(K=k=\varnothing\)
and \(R=B\).

If \(R\ne\varnothing\), choose one \(v\in R\). Query previously
unqueried incident edges at \(v\) in the fixed order until an odd edge
\(e=\{v,w\}\) is found. Add every queried edge to \(K\); add \(e\)
to \(k\); replace \(R\) by \(R\triangle\{v,w\}\).
If \(w\) was another member of the old \(R\), this trail has paired
two residual sources. Start another trail from the new \(R\), if it
is nonempty. Otherwise continue from the new active source \(w\).
Stop only when \(R=\varnothing\).

The invariant after every query is
\[
                  \partial(\eta|_{E_\Lambda\setminus K})=R .
\tag{EX9}
\]
A zero query does not change \(R\). An odd query changes its
boundary by exactly \(\{v,w\}\), proving the invariant.
At an active source \(v\in R\), the unqueried odd degree is odd;
hence the search for an odd incident edge cannot fail.
Every move consumes a new edge. On a finite graph infinitely many
moves are impossible; if the procedure had not completed, EX9
would force another move. It therefore terminates, having paired
all the sources.

For a terminal history \(h\), let \(K_h\) be all queried edges,
\(k_h\subset K_h\) the queried odd ones, and \(L_h=|k_h|\).
The trails may revisit vertices; no Euclidean length bound or
vertex-self-avoidance is asserted. Each move queries at most six
edges, so
\[
          \partial k_h=B,\qquad
             L_h\le |K_h|\le6L_h .
\tag{EX10}
\]
The number of zero queries is part of \(|K_h|\) and thus part of
the eventual deletion dose.

EX3 now becomes
\[
 \boxed{\quad
 \pi^\Lambda_B(h)=
   \frac{t^{L_h}Z_\varnothing(E_\Lambda\setminus K_h)}
        {Z_B(E_\Lambda)},\qquad
 \mathcal L(\eta|_{E_\Lambda\setminus K_h}\mid H=h)
       =P^\varnothing_{E_\Lambda\setminus K_h}.
 \quad}
\tag{EX11}
\]
All histories in this finite box are disjoint cylinders and exhaust
the source law. Consequently
\[
 Z_B(E_\Lambda)
   =\sum_h t^{L_h}Z_\varnothing(E_\Lambda\setminus K_h).
\tag{EX12}
\]
These are exact positive weights, including the choice of path,
the queried zero edges and the terminal partition function.
This is a concrete parity-trail version of the classical
backbone principle; no priority is claimed for decomposing
correlations into weighted paths.

One may lift the experiment back to actual integer currents.
Given the complete parity graph, sample each edge count independently
with weights \(\beta^n/n!\) restricted to that parity. Since the
algorithm queried only parity, conditional on \(h\) the unqueried
integer current is exactly the vacuum current on
\(E_\Lambda\setminus K_h\). The queried counts remain independent
parity-conditioned Poisson weights. Revealing more count information
would change this history and must be recorded separately.
A zero query means zero parity: its integer current may still be
\(2,4,\ldots\). The deletion removes every queried edge, including
these even occupied edges; it is not deletion of unoccupied edges only.

## 4. Carrying the full actual tensor through source completion

For a finite set \(S\) of distinct present edges, current factorial
insertion gives the elementary identity
\[
 \mathbb E^B_{\rm HT}\prod_{e\in S}t_{\eta_e}
       =\frac{\mu_\Lambda(\sigma_{B\triangle\partial S})}{G_{B,\Lambda}},
 \qquad t_0=\tanh\beta,\quad t_1=\coth\beta.
\tag{EX13}
\]
Indeed, conditional on all parities the current counts are independent
and \(E(n_e/\beta\mid\eta_e)=t_{\eta_e}\).
The change of variable \(n\mapsto n-1_S\), on \(n_e\ge1\) for
every \(e\in S\), obeys
\[
 w(n)\prod_{e\in S}(n_e/\beta)=w(n-1_S)
\]
and changes the source by \(\partial S\). Summing proves EX13,
including cycles, disconnected edge sets and all repeated spin labels.

Let \(\tau_e=\sigma_u\sigma_v\) for \(e=\{u,v\}\). For a terminal
history define the edge record
\[
 X_{h,e}(\sigma)=
 \begin{cases}
   \tau_e,&e\notin K_h,\\
   t_{1_{\{e\in k_h\}}},&e\in K_h.
 \end{cases}
\tag{EX14}
\]
For any fixed multilinear polynomial in distinct edge variables,
\(\mathcal P(z)=\sum_S c_S\prod_{e\in S}z_e\), EX13 and then
the vacuum conditional law EX11 imply
\[
 \boxed{\quad
 \frac{\mu_\Lambda[\sigma_B\mathcal P(\tau)]}{G_{B,\Lambda}}
      =\sum_h\pi^\Lambda_B(h)\,
              \mu_{\Lambda\setminus K_h}[\mathcal P(X_h)] .
 \quad}
\tag{EX15}
\]
The polynomial and its edge representation are fixed before the
history is observed. For each monomial, the factors on \(K_h\)
are constants; EX13 with empty source converts the remaining
distinct-edge factors into their ordinary bond-spin product.
Linearity proves EX15. No relation of the form
\(E[\tau_e\mid\eta]=t_{\eta_e}\) is asserted.

For shear use the physical plaquette center and put
\[
 Q^h_{ij}
   =\frac{\beta}{4}
       (X_{h,a}-X_{h,d})(X_{h,b}-X_{h,c}),\qquad i<j.
\tag{EX16}
\]
If no plaquette edge was queried, the product is exactly
\[
 \frac{\beta}{4}(\tau_a-\tau_d)(\tau_b-\tau_c)
       =\frac{\beta}{2}
                    (\sigma_1\sigma_2-\sigma_0\sigma_3)=Q^0_{ij}.
 \]
For the diagonal tracefree part at the actual vertex \(x\), put
\[
 Q^h_{ii}(x)
  =-\frac{\beta}{2}\left[
      X_{h,\{x-e_i,x\}}X_{h,\{x,x+e_i\}}
        -\frac13\sum_{j=1}^3
          X_{h,\{x-e_j,x\}}X_{h,\{x,x+e_j\}}\right].
\tag{EX17}
\]
When the six star edges are unqueried, this equals
\(Q^0_{ii}-\frac13\sum_jQ^0_{jj}\).
The pointwise trace remains zero for every history.

Contract EX16 and EX17 with the same deterministic array as WM10:
diagonal trace zero at each vertex, the factor two for \(i<j\),
actual vertex and plaquette grids, and **no extra \(a^3\)**.
This defines \(T_{a,h}(E)\).
EX15 proves EX1 for all even \(B\), including \(B=\varnothing\);
then the only history is empty and \(T_{a,h}=T_a^0\).
In particular, a pair of repeated external labels creates no
fictitious source or exploration.

The map in EX15 is not an algebra homomorphism on physical spin
observables. Distinct edge-polynomial representatives can agree on
all spin configurations because \(\prod_{e\in C}\tau_e=1\) on a cycle,
but fail to agree history by history after replacement by \(X_h\).
Their **averages in EX15** still agree. A useful exact check is
\[
       \sum_h\pi^\Lambda_B(h)
           \mu_{\Lambda\setminus K_h}\!\left[\prod_{e\in C}X_{h,e}\right]
                          =1
\tag{EX18}
\]
for every fixed cycle \(C\). Untouched histories contribute exactly
one; all the remaining deviations have total signed expectation zero.
This consistency identity does not make the two different physical
shear diagonals equal.

## 5. A quantitative local hitting error

Write \(p\) for a tensor component center, including its component
index, and let \(\nu_p=1\) for a diagonal component and \(2\) for
an off-diagonal one. Let \(N_p\) be its six star edges in EX17
or its four plaquette edges in EX16. Define
\[
 \mathcal A(E)=\sum_p\nu_p|E_p|,\qquad
 \mathcal B_E(K)=
       \sum_p\nu_p|E_p|1_{\{N_p\cap K\ne\varnothing\}} .
\tag{EX19}
\]
Since \(|X_{h,e}|\le\coth\beta\), the degree-two formulas give
with a constant depending only on \(\beta\),
\[
 |T_{a,h}(E)-T_a^0(E)|
       \le C_\beta\mathcal B_E(K_h),\qquad
 \mathcal B_E(K)\le C\|E\|_\infty|K|.
\tag{EX20}
\]
The first inequality is pointwise in the residual spins: untouched
terms agree exactly and each touched local polynomial has bounded
coefficients. For the second, an actual NN edge meets only finitely
many of these tensor neighborhoods. More explicitly, it belongs to
stars at its two endpoints, with three diagonal components per star,
and to four coordinate plaquettes, with weight two each. Thus
\(C=14\) is an available uniform count.

It follows, for example, that a single shear obeys
\[
 \left|
 \mu_\Lambda[Q^0_{ij,p}\sigma_B]
  -G_{B,\Lambda}\sum_h\pi^\Lambda_B(h)
                       \mu_{\Lambda\setminus K_h}[Q^0_{ij,p}]
 \right|
 \le C_\beta G_{B,\Lambda}\,
                   P^\Lambda_B(K_H\cap N_p\ne\varnothing).
\tag{EX21}
\]
This is an actual source-dependent hitting probability.
Replacing it by an unconditional vacuum probability would erase
part of the response. For the full tensor, EX20 supplies the exact
weighted analogue before any absolute value is taken.

## 6. Thermodynamic limit and an explicit incomplete-history remainder

Fix a finite even \(B\), a finite-support polynomial \(\mathcal P\),
and a finite history \(h\). Once a box contains this history, EX11
can be rewritten in the original spin measure as
\[
 \pi_B^\Lambda(h)=
 \frac{t^{L_h}(\cosh\beta)^{|K_h|}}{G_{B,\Lambda}}\,
    \mu_\Lambda\!\left[
           e^{-\beta\sum_{e\in K_h}\tau_e}\right].
\tag{EX22}
\]
The local exponential is positive and bounded. The free-box limit
of every displayed term exists. The source denominator has a
box-independent positive lower bound: toggling a fixed finite edge
set with boundary \(B\) in the HT expansion gives
\(G_{B,\Lambda}\ge t^{|S_B|}\).
Thus EX22 defines an unambiguous limiting mass \(\pi_B(h)\).
The deleted spin measure is likewise exactly
\[
 d\mu_{K_h}=
 \frac{e^{-\beta\sum_{e\in K_h}\tau_e}}
      {\mu(e^{-\beta\sum_{e\in K_h}\tau_e})}\,d\mu ,
\]
where all queried edges have coupling zero and every other
original NN edge has coupling \(\beta\).

For \(N\ge0\), let \(\mathcal H_N\) be the terminal histories
using at most \(N\) queries and set
\[
       q_{B,N}=1-\sum_{h\in\mathcal H_N}\pi_B(h)\in[0,1].
\tag{EX23}
\]
There are only finitely many such histories: every queried edge
lies within graph distance \(N\) of one of the original sources,
and the local degree is bounded. At \(B=\varnothing\) use the
single empty history and \(q_{B,N}=0\).
The quantities in EX23 are limits of finite-cylinder completion
probabilities, rather than a continuity assertion for an infinite
connection event.

Set \(M_\mathcal P=\sum_S|c_S|(\coth\beta)^{|S|}\). Separating
complete and incomplete histories in the finite-box expectation
in EX13, and then taking its free limit, gives
\[
 \left|
 \frac{\mu[\sigma_B\mathcal P(\tau)]}{G_B}
  -\sum_{h\in\mathcal H_N}\pi_B(h)
                    \mu_{K_h}[\mathcal P(X_h)]
 \right|
              \le M_\mathcal P q_{B,N}.
\tag{EX24}
\]
The remainder is the original parity observable on the incomplete
sector. It has not been relabeled as a vacuum spin expectation.
If \(q_{B,N}\to0\), the masses \(\pi_B\) sum to one and EX15
holds as a countable free-state mixture with its record.
No infinite-volume termination theorem is otherwise presumed.

A sufficient criterion is
\(\sup_\Lambda E_{\pi_B^\Lambda}|K_H|<\infty\).
Markov's inequality then gives \(q_{B,N}\le C_B/N\), and Fatou
gives the corresponding finite limiting mean dose. This is only
a sufficient criterion. The critical model's actual mean may be
infinite, and almost sure completion would not by itself bound it.
The deterministic inequality \(|K_h|\le6L_h\) is not an estimate
of either of these random quantities.

For the stress, \(M_\mathcal P\le C_\beta\mathcal A(E)\).
At any fixed mesh its compactly supported raw sum is finite, so
EX24 applies. For fixed smooth physical support,
\(\mathcal A(E)=O(a^{-3})\); a bare assertion \(q_{B,N}\to0\)
does not pay this volume factor in a scaling argument.
All outer limits here are taken at fixed mesh and fixed sources.

## 7. Exactly which field mixture DS now controls

The preceding proof constructs a positive mixture to which
[DS30](deletion-stability-response.md) really applies.
For every \(N\), define the probability law on fresh residual spins
\[
 \overline\mu_{B,N}
   =\sum_{h\in\mathcal H_N}\pi_B(h)\mu_{K_h}
                          +q_{B,N}\mu ,
 \qquad
 d_{B,N}=\sum_{h\in\mathcal H_N}\pi_B(h)|K_h|\le N.
\tag{EX25}
\]
This experiment first draws the recorded complete history, or the
explicit fallback outcome, then samples its displayed free Ising
state. The history distribution may depend on \(B\), \(\beta\) and
the mesh; the conditional spin law is exactly specified. It is
therefore an external mixture relative to this new spin sampling.

Assume precisely the original-mesh bump premise DS1 with constant
\(\mathfrak M\), and the same \(b_a\ne0\).
On the fixed Hilbert space \(H^*\) constructed in DS24--DS30,
averaging the DS coupling for each history gives
\[
 \begin{split}
 W_2\!\left(
  {\rm Law}_{\overline\mu_{B,N}}\Phi_a,
                  {\rm Law}_{\mu}\Phi_a;H^*\right)^2
  &\le2\beta\,\mathfrak M^2\mathcal W(\rho_H)^2
                      \frac{a^6}{b_a^2}d_{B,N}.
 \end{split}
\tag{EX26}
\]
For the fallback outcome couple the original field identically.
The second marginal is always the same original law, so averaging
the couplings retains it exactly. All fixed Schwartz mixed-moment
differences also have the DS23 bound with
\(\sqrt{\beta d_{B,N}}\), by Cauchy--Schwarz over the mixture;
the two-field difference has the stronger order
\(\beta d_{B,N}a^6/b_a^2\).
If complete histories exhaust the law and have finite mean,
the same conclusions hold with \(N=\infty\).

This is a rigorous application of the DS mixture interface to an
explicit source-derived experiment. It is not yet an estimate of
the source-inserted spin field. Indeed, if \(B\ne\varnothing\) and
\(0<G_B<1\), a positive spin law satisfying
\(\nu(F)=\mu(\sigma_BF)/G_B\) for all bounded \(F\) would have
\[
                    \nu(\sigma_B)=1/G_B>1,
\tag{EX27}
\]
which is impossible for \(|\sigma_B|=1\).
At finite positive temperature \(0<G_B<1\) for a nonempty even
set in a connected finite graph. In the original infinite model,
strict upper inequality follows by conditioning one site in \(B\):
its NN local field has magnitude at most \(6\beta\), so
\(|G_B|\le\tanh(6\beta)<1\).
The positive lower bound was already proved by the fixed-edge-set
toggle. The obstruction in EX27 is therefore concrete for the
actual source sets under discussion.

For clarity, combining the valid mixture EX25 with the stress
record and truncation gives the usable bound
\[
 \left|
    \frac{\mu[\sigma_BT_a^0(E)]}{G_B}
                   -\overline\mu_{B,N}[T_a^0(E)]
 \right|
 \le C_\beta\left[
    \sum_{h\in\mathcal H_N}\pi_B(h)\mathcal B_E(K_h)
                         +\mathcal A(E)q_{B,N}\right].
\tag{EX28}
\]
To see this, subtract EX25 from EX24 with the stress polynomial,
use EX20 on every complete history, and bound the fallback
\(q_{B,N}\mu(T_a^0(E))\) by \(C_\beta q_{B,N}\mathcal A(E)\).
In the original infinite cubic free state this last expectation
is actually zero by WM11, but that symmetry is not needed for
the bound. Formula EX28 keeps three separate budgets: the
response of a raw stress under a free deletion mixture, its local
query-hitting record, and the incomplete-history remainder.
EX26 alone controls none of the last two or the raw stress.

In the target normalization \(b_a=ca^{3-\Delta}\), EX26 tends to
zero if \(d_{B,N(a)}a^{2\Delta}\to0\).
For example \(N(a)=O(a^{-1})\) pays the auxiliary residual field
with rate \(O(a^{\Delta-1/2})\).
The theorem does not say that a source completion at macroscopic
source separation succeeds within that number of queries.
For two sources, its odd trail must at least connect them in
the actual NN graph, and may contain long excursions.

## 8. Failure record and the remaining signed estimate

The construction resolves the exact conditional-law question for
this particular parity exploration. Its unresolved quantitative
content is now more specific.

1. Stopping on an arbitrary path, before residual sources vanish,
   leaves \(P^R_F\) in EX3. Replacing its source ratio by
   \(Z_\varnothing(F)\) changes the law. EX4 is the precise
   stepwise weight, including revealed zero edges.
2. Source completion gives a vacuum residual law but also EX14.
   The fixed local tensor transforms without any growing coefficient,
   yet its touch record in EX20 has no signed macroscopic estimate.
   Local cycle mixing alone cannot change the exterior bias EX7.
3. Arbitrary later spin insertions require EX15 with their fixed
   edge representatives, or a new source experiment. If a monomial
   uses a long edge path \(S\), the elementary record bound grows
   as \((\coth\beta)^{|S|}\); this does not give a uniform
   Schwartz-field response bound. Choosing a new path after seeing
   the history is not licensed by the fixed-polynomial proof.
4. Expected query length and completed-sector tails are not
   consequences of geometric endpoint separation. Uniform finite
   mean, almost sure completion and the scaling budget
   \(d_{B,N}a^{2\Delta}\to0\) are distinct statements.
   The incomplete-sector error for a raw tensor contains the
   actual factor \(\mathcal A(E)=O(a^{-3})\).
5. The tensor in EX1 is the full insertion. Its connected
   four-point sector still requires the already proved Wick
   subtraction in WM17 and retains the same-block fusion problem.
   No nonzero \(Z_T\), canonical source contact, signed SCT shell
   disappearance, or fixed-power non-Gaussian field follows here.

For the next quantitative attempt, the correct objects are
source-weighted expectations of the signed local difference
\(\mu_{K_h}(T_{a,h}-T_a^0)\), the free-deletion stress itself,
and the explicit incomplete remainder in EX24. Keeping their
signs may be substantially stronger than the absolute hitting
bound EX28. Any argument importing DS must identify which of
these observables is continuous in the field topology, rather
than infer this from the existence of a free residual graph.

## 9. Source and collaboration record

The author read AGENTS.md, the owned ENTRY.md, input/problem.md
and input/README.md completely at the stated batch baseline.
AGENTS2.md was not read. No other unit was read or modified.

The complete [CF manuscript](current-fusion-response.md) and
complete [DS manuscript](deletion-stability-response.md) were read.
The adopted CF input is its finite HT/current factorization,
actual tensor CF16--CF18 and local parity free-limit argument.
The required distinct-edge insertion is proved again in EX13.
DS1, DS23 and DS24--DS30 are used with their original-mesh
hypotheses only. WM's opening status and §2 through the full
definition of its connected kernel were read to verify WM9--WM11;
no claim of a fresh full WM review is made.

For classical background the author searched for current/backbone
decompositions and read the title/version information and complete
backbone passage surrounding Lemma 5.3.5 on printed pages 80--81
of H. Duminil-Copin, *Geometric representations of lattice spin
models*, Cours Peccot, version **13 May 2015**:
https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf .
That passage explicitly includes the neighboring bonds whose states
are determined by a backbone. Its broader phase-transition and
infinite-current results are not used. Some such results appeared
in the retrieval's surrounding text; reading a displayed statement
was not treated as checking its proof or adopting it.
The source-completion algorithm, cylinder factorization, plaquette
table, tensor record and mixture/truncation estimates in this note
have complete proofs above. This work makes no novelty claim for
classical HT or backbone representations.

Root was informed during development of the proposed complete-source
exploration and then the explicit local tensor record. Root's warning
that a positive sourced graph experiment does not by itself realize
the signed \(\sigma_B\) spin insertion was incorporated before drafting;
EX15, EX26 and EX27 keep that distinction explicit. This coordination
is disclosed. The later full nonauthor review is a separate proof
reconstruction, not a blind review.

No old numerical checker was rerun. No numerical value of the critical
coupling, exponent, or path fractal dimension is used as evidence.
