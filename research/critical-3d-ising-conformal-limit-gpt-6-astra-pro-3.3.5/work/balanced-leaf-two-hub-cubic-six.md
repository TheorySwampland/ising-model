# BTH: all-rate cubic six for balanced, leaf-inhomogeneous two-hub graphs

**Unit:** Ising 3.3.5. **Natural-batch candidate:** 68.
**Mathematical coauthors:** `/root` and `/root/resume_cdf_reception`.
**Writing author:** `/root/resume_cdf_reception`.
**Status:** new author manuscript; **0 independent mathematical votes**.
A fresh complete nonauthor review and actual subsequent author acceptance are pending.
The original three-dimensional critical non-Gaussian conformal scaling-limit
problem remains **OPEN**.

THC66 proved the fixed-root retained cubic bound for uniform-coupling two-hub
graphs by paying a strictly negative fully distinct sector with repeated slots.
Here the two edges incident to each leaf still have equal coupling, but that
coupling may differ arbitrarily from leaf to leaf. The exact repeated-slot
coefficient is directed in its source and column indices. Keeping that direction
gives a weighted compensation inequality, with all original hub and leaf rates.

## 1. Precise finite statement and original objects

The graph is exactly \(K_{2,n}\), with hubs \(h_1,h_2\) and leaves
\(1,\ldots,n\), where \(n\ge2\). For leaf i the two edges
\(h_1i,h_2i\) have the same finite coupling \(J_i>0\). There are no other edges
or vertices. Different leaves may have different couplings. Use zero field
and free boundary. No equality of the two edges at different leaves is assumed.

Retain the full source \(w\ge0\), all finite original rates \(q\ge0\), and
\[
G_{ab}=E_0\sigma_a\sigma_b,\qquad F=Gw,\qquad
A=\sqrt{D_q}\,G\sqrt{D_q},\qquad qF\le w.
\tag{BH1}
\]
The inequality on q is needed only for the final root bound. All algebraic
matrix signs below hold for every nonnegative q without that adaptation.

For an original complete current component C define zero-extended deletion data
\[
T^C_{ab}=1_{\{a,b\notin C\}}G^{V\setminus C}_{ab},\quad
\beta^C=G-T^C,\quad B_C=\sqrt{D_q}\,\beta^C\sqrt{D_q},
\]
\[
M_C=\sum_{i\in C}q_i=\operatorname{tr}B_C,\quad
\tau_C=\operatorname{tr}(B_C^2),\quad
\mathcal J_C=\operatorname{tr}(AB_C^2).
\tag{BH2}
\]
The current law \(Q_{ab}\) is the original normalized pair with sources
\((\{a\}\triangle\{b\},\varnothing)\), retaining the complete positive support
and both physical marks. Its source component is D. Positive even counts are
retained, and a coincident source still marks its physical vertex.
The source-mixture root law \(Q_k\) is the original CDF/RSC2 law with full w.

Use the original ordered CDF matrix
\[
\mathcal K_{kx}
=\sum_{a,b,c\in V}q_aq_bq_cG_{ab}^2
\operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
\tag{BH3}
\]
All three slots are ordered, can coincide and include hubs. On the present
connected positive-coupling graph all G entries are positive. Any referenced
zero-channel boundary uses the old raw convention, never division by zero.

**Theorem.** On every stated balanced leaf-inhomogeneous graph,
\[
\mathcal K_{kx}\ge0\quad\text{for all }k,x\in V
\quad\text{and all finite }q\ge0.
\tag{BH4}
\]
Consequently, for every original full w satisfying BH1 and each \(F_k>0\),
including roots with \(q_k=0\),
\[
E_{Q_k}[M_C^3+3M_C\tau_C+2\mathcal J_C]\le6,
\qquad E_{Q_k}M_C^3\le6.
\tag{BH5}
\]
No optimality of the bare constant on this graph family is asserted.
For at least three positive leaf rates, the fully distinct sector alone has a
strictly negative hub-hub entry, even after all slot permutations are summed.
That statement does not contradict BH4 or covariance-matrix PSD.

## 2. The previously proved current interfaces

The exact CDF elimination identity, restated in accepted THC TH7, is
\[
F_kE_{Q_k}[M_C^3+3M_C\tau_C+2\mathcal J_C]
=6[(GD_q)^3F]_k-4(\mathcal K w)_k.
\tag{BH6}
\]
This is a fixed original root identity, not the double-source averaged bound.

For distinct leaves i,j, put \(g_{ij}=G_{ij}\). The general-graph RSC2 identity,
restated in THC TH8, gives for any physical roots k,x
\[
\begin{split}
(1-g_{ij}^2)\operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
&=g_{ij}^2\mu_k\mu_x+L_{ij}(k,x),\\
\mu_k&=G_{kj}-g_{ij}G_{ki},\\
L_{ij}(k,x)&=E^0_{kx}[(\beta^C_{ij})^2
                         1_{\{C\cap\{i,j\}=\varnothing\}}]\ge0.
\end{split}
\tag{BH7}
\]
Here \(E^0_{kx}=G_{kx}E_{Q_{kx}}\) is the original raw current expectation;
the old definition also covers zero raw channels. The same identity and its
proof apply when i or j is a hub. The quantities \(\mu_k\) are nonnegative
means of deletion correlations. Finite full spin support gives \(g_{ij}<1\)
when i and j differ. When i=j, the deleted column is zero and no denominator
\(1-g_{ii}^2\) is used. Thus every repeated-source slot contributes an
entrywise nonnegative covariance. This old conclusion is used at its original
general-graph scope, without assuming the entire component law is associated.

## 3. Spin parameters and exact original single-hub branches

For each leaf i define
\[
z_i=\cosh(2J_i)>1,\quad t_i=\tanh(2J_i),\quad u_i=\tanh J_i,\quad
h_i=\frac{\cosh^2J_i}{z_i}=\frac{z_i+1}{2z_i},\quad x_i=t_i^2.
\]
\[
P=\prod_{i=1}^nz_i,\quad d=P+1,\quad
\pi=P/d,\quad b=1/d,\quad p=2b,\quad
\mathfrak c=\pi^2b^2/4>0.
\tag{BH8}
\]
In particular \(0<x_i<1\), \(0<h_i<1\), \(0<p<1\),
\(u_ih_i=t_i/2\), and \(z_i^{-2}=1-x_i\).

For any retained leaf subset S and both hubs, let ZS denote the zero-field
partition normalized by \(2^{-|S|-2}\), and let GS denote correlations on that
graph. Direct summation over the four hub-spin assignments gives
\[
Z_S=\frac{P_S+1}{2},\qquad
Z_SG^{S}_{h_1h_2}=\frac{P_S-1}{2},\qquad P_S=\prod_{i\in S}z_i.
\tag{BH9}
\]
The empty product is one: with no leaf the hubs are disconnected and their
correlation is zero. On the full graph the hubs agree with probability pi.
Conditional on a fixed agreeing hub-spin configuration, leaf i has mean the
common hub spin times ti and the leaves are independent. On either fixed
disagreeing hub configuration, their means are zero and they are independent.
Therefore
\[
G_{h_1i}=G_{h_2i}=v_i=\pi t_i,\qquad
G_{ij}=g_{ij}=\pi t_it_j\quad(i\ne j).
\tag{BH10}
\]

Let \(B_s\) be the event that the source component contains exactly hub hs,
with the other hub absent. For two distinct leaf sources i,j, the two source
edges to hs have original odd-times-even weight
\((\sinh J_i\cosh J_i)(\sinh J_j\cosh J_j)\).
Every other leaf l has two alternatives. If included, its hs edge has two
even current counts with at least one positive, giving
\(\cosh^2J_l-1=\sinh^2J_l\). If retained, its edge to the other hub belongs
to the complementary vacuum pair and contributes \(\cosh^2J_l\).
All crossing-edge counts are zero. The sum of these two alternatives is zl.

This gives the raw branch mass
\[
\frac{(\sinh J_i\cosh J_i)(\sinh J_j\cosh J_j)
                 \prod_{l\ne i,j}z_l}{Z_V^2}
=\frac{P t_it_j}{d^2}.
\]
Divide by the original \(G_{ij}=Pt_it_j/d\) to obtain
\[
Q_{ij}(B_1)=Q_{ij}(B_2)=b.
\tag{BH11}
\]
Conditional on either branch, every other leaf l is independently retained
with probability hl. This independence follows from the displayed original
current product; it is not asserted unconditionally on the component law.

For hub hs and leaf i sources, only branch Bs is possible. Its raw mass is
\((\sinh J_i\cosh J_i)\prod_{l\ne i}z_l/Z_V^2=2Pt_i/d^2\).
Dividing by \(G_{h_si}=Pt_i/d\) gives branch probability p=2b, with the same
independent retained-leaf probabilities. Two-hub sources force both hubs into
the component. If both hubs are deleted the complement consists of isolated
leaves. If exactly one is retained, it is a star with hub-leaf correlation
ui and distinct-leaf correlation \(u_iu_j\). These are the original physical
couplings; no sampled path or finite list of current configurations replaces
the complete current sum.

## 4. Exhaustion of all distinct-slot covariance types

Take distinct source slots a,b and a column c different from them. If a root
is a source, its variable is zero. Equal roots give a variance. If one root
equals c, the column vanishes when c is deleted, so
\[
\operatorname{Cov}(T^D_{cc},T^D_{xc})
=P(c\in D)E T^D_{xc}\ge0.
\tag{BH12}
\]
It remains to take two different roots outside the source pair and column.
In the following table i,j,l,r,s denote different leaves whenever they occur.
The table gives the covariance before multiplication by the slot weight Gab².

| Sources | Column | Roots | Covariance |
|---|---|---|---:|
| i,j | l | h1,h2 | \(-u_l^2b^2h_l^2\) |
| i,j | l | one hub,r | \(u_ru_l^2b h_rh_l(1-2bh_l)\) |
| i,j | l | r,s | \(2u_ru_su_l^2b h_rh_sh_l(1-2bh_l)\) |
| i,j | h1 | r,s | \(u_ru_sb h_rh_s(1-b)\) |
| h1,i | l | h2,r | \(u_ru_l^2p h_rh_l(1-ph_l)\) |
| h1,i | l | r,s | \(u_ru_su_l^2p h_rh_sh_l(1-ph_l)\) |
| h1,i | h2 | r,s | \(u_ru_sp h_rh_s(1-p)\) |

To verify every row, write Rl for the retained indicator in a single-hub branch.
For two-leaf sources and leaf column l the random variables are
\[
T_{h_1l}=u_l1_{B_2}R_l,\quad T_{h_2l}=u_l1_{B_1}R_l,\quad
T_{rl}=u_ru_l1_{B_1\cup B_2}R_rR_l.
\tag{BH13}
\]
The first two branch events are disjoint, producing the single negative row.
For example, the hub/leaf product moment is \(u_ru_l^2b h_rh_l\), whereas
the product of its means is \(2u_ru_l^2b^2h_rh_l^2\). For two leaf roots,
these are \(2u_ru_su_l^2b h_rh_sh_l\) and
\(4u_ru_su_l^2b^2h_rh_sh_l^2\). The common column indicator is used once
in the product moment.

For hub column h1 under two-leaf sources,
\(T_{rh_1}=u_r1_{B_2}R_r\), while \(T_{h_2h_1}=0\).
This gives the fourth row. For hub h1 and leaf i sources, let B=B1 with
probability p. With leaf column l,
\(T_{h_2l}=u_l1_BR_l\) and \(T_{rl}=u_ru_l1_BR_rR_l\);
with column h2, \(T_{rh_2}=u_r1_BR_r\).
Joint moments minus mean products give the last three rows exactly.
With two-hub sources all remaining non-diagonal column variables are zero.
Hub exchange covers the other hub choices. A row needing more leaves than
the graph contains is simply absent.

The factors \(1-2bh_l=1-ph_l\), \(1-b\) and \(1-p\) are nonnegative.
Thus only the first row can be negative. When the column equals either
distinct source it is zero; when the source slots coincide, BH7 gives the
entrywise nonnegative term. These cases exhaust every ordered triple in BH3.

## 5. Exact directed repeated-slot compensation

For distinct leaf sources i,j and third leaf column l, the negative hub-hub
term after multiplication by \(G_{ij}^2\) is
\[
-G_{ij}^2u_l^2b^2h_l^2
=-\mathfrak c\,x_ix_jx_l.
\tag{BH14}
\]
This coefficient is symmetric in all three leaf slots even though the graph
is not invariant under exchanging leaves of different coupling.

For repeated source i and column j define
\[
R_{ij}=\operatorname{Cov}_{Q_{ii}}(T^D_{h_1j},T^D_{h_2j}),\qquad i\ne j.
\tag{BH15}
\]
This coefficient need not equal Rji. From BH10 its two BH7 means equal
\(\pi t_j(1-\pi x_i)\). In the raw two-hub source current pair, both hubs
belong to the same component. Avoiding leaves i,j forces all their incident
current counts to be zero. In the remaining complement those leaves are
isolated, so \(\beta_{ij}=g_{ij}\). The remaining original current pair
is exactly the two-hub source/vacuum pair with these two leaves removed.
BH9 therefore gives
\[
L_{ij}(h_1,h_2)
=g_{ij}^2\frac{(P/(z_iz_j))^2-1}{d^2}.
\tag{BH16}
\]
When n=2 the numerator is zero, matching the disconnected raw channel.

Substituting BH16 into BH7 yields the exact formula
\[
\boxed{R_{ij}=\pi^2b^2x_ix_j\left(\frac{P^2}{z_i^2}-1\right)
=4\mathfrak c\,x_ix_j\left(\prod_{l\ne i}(1-x_l)^{-1}-1\right).}
\tag{BH17}
\]
Here is a direct hand check of the cancellation. Write x=xi, y=xj and
\(B=P^2(1-x)-1\). After dividing BH7 by \(g_{ij}^2\) and multiplying
its numerator by \(b^{-2}=d^2\), that numerator becomes
\[
P^2y(1-\pi x)^2+P^2(1-x)(1-y)-1.
\]
Its difference from \(B(1-\pi^2xy)\) is exactly
\[
xy\,[P^2(1-\pi)^2-\pi^2]=0,
\tag{BH18}
\]
since \(1-\pi=b\) and \(Pb=\pi\). The denominator
\(1-g_{ij}^2=1-\pi^2xy\) is strictly positive. This proves BH17
without assuming xi=xj or exchanging its source and column indices.
For all Ji equal, BH17 reduces to THC's geometric compensation ratio.

## 6. Weighted three-slot compensation with all original rates

Define the ordered distinct-leaf sum
\[
S=\sum_{i,j,l\ \mathrm{all\ distinct}}x_ix_jx_lq_iq_jq_l\ge0.
\tag{BH19}
\]
For each fixed i the elementary product inequality gives
\[
\prod_{l\ne i}(1-x_l)^{-1}-1
\ge\sum_{l\ne i}x_l\ge\sum_{l\ne i,j}x_l.
\tag{BH20}
\]
Indeed each factor is \(1+x_l/(1-x_l)\ge1+x_l\); multiplying finite
nonnegative factors leaves the linear terms and only nonnegative additional
terms. Thus BH17 implies
\[
\sum_{i\ne j}q_i^2q_jR_{ij}
\ge4\mathfrak c\sum_{i,j,l\ \mathrm{all\ distinct}}
                         x_ix_jx_lq_i^2q_j
\ge4\mathfrak c S.
\tag{BH21}
\]
For the last inequality group by an unordered triple of leaves. Its common
positive coefficient is xi xj xl. The six ordered two-leaf monomials
\(q_i^2q_j\) have product \((q_iq_jq_l)^6\), so their sum is at least
\(6q_iq_jq_l\) by AM–GM. Nonnegative zero rates are included. With n=2,
both distinct-leaf sums are zero and BH21 remains valid.

For the two-hub root entry, a fully distinct triple containing a hub has
zero contribution: a hub in a source slot deletes one root; a hub in the
column slot leaves the other hub-to-column variable zero, since the two-leaf
source component necessarily deletes at least one hub. Among repeated leaf
triples only \((i,i,j)\) survives, with \(G_{ii}^2=1\); the two other
placements delete the column. Repeated triples involving a hub are
nonnegative by BH7. Hence the exact decomposition is
\[
\mathcal K_{h_1h_2}
=\sum_{i\ne j}q_i^2q_jR_{ij}-\mathfrak c S+E_{\rm hub}(q),
\qquad E_{\rm hub}(q)\ge0.
\tag{BH22}
\]
No hub rate has been suppressed. Combining BH21–22 gives
\[
\mathcal K_{h_1h_2}\ge3\mathfrak c S+E_{\rm hub}(q)\ge0.
\tag{BH23}
\]
The reverse hub order is the same covariance entry. Every other off-diagonal
entry is termwise nonnegative by the complete table and repeated-source
identity; diagonal entries are sums of variances. This proves BH4.

The complete fully distinct sector has hub-hub entry exactly
\(-\mathfrak c S\), which is strictly negative when at least three leaf rates
are positive. Taking w=1 and every rate equal to a sufficiently small positive
constant satisfies qF<=w on each fixed graph, so the negative-sector conclusion
also occurs with all original rates positive. It rules out an entrywise
nonnegative representation of that sector by itself. Each ordered-slot matrix
is still a nonnegative coefficient times a covariance matrix, so its PSD and
that of their sum are compatible with this negative off-diagonal entry.

## 7. Fixed original root, boundary and priority

Now impose the original adaptation BH1. Entrywise nonnegativity gives
\((\mathcal K w)_k\ge0\) for the full original source. Also
\(GD_qF=G(qF)\le Gw=F\), and GDq is nonnegative. Iterating three times
in BH6 and dividing only by \(F_k>0\) proves BH5's retained bound.
The bare bound follows because M and tau are nonnegative and
\(\mathcal J_C=\sum_{i,j,l}A_{ij}(B_C)_{jl}(B_C)_{li}\ge0\)
by the old zero-field entrywise signs. No PSD assertion about BC is needed.

Individual zero q, hub q and root q are all included. If every q is zero,
the retained quantities vanish. If w=0, no normalized original root law is
formed. On the stated connected graph, any nonzero w gives every Fk>0.
The cases n<=1 are already forests and have the old bound. The main theorem
requires every Ji>0; it makes no new zero-coupling-limit claim. Each finite Ji
has full spin support, with no uniform upper bound or positive correlation
gap across the family required.

The extension is balanced at each leaf. It does **not** treat different
couplings on h1i and h2i, an arbitrary two-hub graph with additional edges,
or a general finite graph. It gives an upper bound, not bare-six sharpness.
It does not pay the original once-Gram positive-time common-output exit,
moving Hessian or nonlinear remainder, and does not resolve the original
three-dimensional non-Gaussian conformal scaling-limit problem.

CDF retains priority for the original current elimination identities and
forest fixed-root bound; RSC2 for its general repeated-slot square identity;
THC66 for the uniform two-hub branch classification, exact geometric ratio,
full-rate aggregate and negative fully distinct sector. BTH's new extension
is the directed inhomogeneous coefficient BH17 and weighted compensation
BH20–23, together with the complete inhomogeneous branch/table verification.

Root proposed the balanced leaf-dependent family, its exact directed
coefficient, and the weighted compensation route and supplied their hand
derivation. The writing coauthor independently reconstructed that algebra,
the original current branch sums and all inhomogeneous covariance types,
and wrote the complete proof. Both are mathematical authors and supply zero
independent review votes. No old THC or other review vote is transferred.
All mathematical work is manual; uv Python is reserved for administrative
text/JSON/path/byte/hash operations. No simulation, mathematical program,
enumeration, CAS or old checker was used. Existing frozen inputs, other units
and repository navigation are unchanged; AGENTS2 was not read.
