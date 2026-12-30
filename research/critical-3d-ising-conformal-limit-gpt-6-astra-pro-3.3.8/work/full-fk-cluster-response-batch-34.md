# Full FK cluster bounds for the actual history loss and response

Unit **Ising 3.3.8**, batch **34**. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Complete nonauthor review is pending.
The original non-Gaussian conformal-limit problem remains open.

**Result.** BP33's positive parity sum can be integrated exactly:
a fixed retained bypass gives a lower bound on the actual response
using two retained-cluster source masses in one actual upper FK
sample. For the whole deleted set as one block, this is the original
full-lattice FK law. The actual normalizer is absorbed by that law.

A separate comparison controls the complete physical variance loss
from above. A cluster avoiding every deleted-edge endpoint becomes
no more likely after those edges are added. Therefore full FK
clusters that touch the deleted endpoints dominate the entire loss,
and hence the entire outside response. Averaging under the unchanged
original history law gives an explicit cluster-potential bound. For
the original variance-one Gaussian source, the contribution of full
FK clusters of size at most M to this dominating bound is at most
\(7M/(c_{\rm eff}N)\). The remaining source-square cluster tail is
not estimated here. No positive macroscopic response is proved.

## 1. Fixed graphs and the complete kernels

First use a finite free graph with the same coupling \(\beta>0\) on
each edge; parallel copies are allowed and all vertices are retained.
Write \(\varphi_J\) for its free \(q=2\) FK law on edge set J, and
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta},\qquad
 a_\beta=\min\{t,1-p\},\qquad
 c_\ell=t(1-p)a_\beta^{2\ell-2}>0\quad(\ell\ge1).
 \tag{FH1}
\]
No numerical critical-temperature bound enters these constants.

For a fixed nonnegative source w, put \(W=\sum_xw_x\). If
\(H\subseteq J\), connections in H use only the H bits of a
\(\varphi_J\) sample. Define
\[
 M_H(u)=\sum_xw_x1_{\{x\leftrightarrow u\text{ in }H\}},\qquad
 S^H(w)=\sum_{x,y}w_xw_y1_{\{x\leftrightarrow y\text{ in }H\}}.
 \tag{FH2}
\]
Both definitions include isolated vertices, and \(M_H\le W\),
\(0\le S^H\le W^2\). The sums over source pairs are ordered.

Fix \(K\subseteq E\), put \(H=E\setminus K\), and write
\(G_J(x,y)=\varphi_J(x\leftrightarrow y)\). The complete kernels are
\[
 \begin{split}
 \rho_K(x,y)&=E_{\varphi_E}1_{\{x\leftrightarrow y\text{ in }H\}}
                                      -G_H(x,y),\\
 \ell_K(x,y)&=G_E(x,y)-G_H(x,y),\\
 R_K(w)&=\sum_{x,y}w_xw_y\rho_K(x,y),\qquad
 L_K(w)=\sum_{x,y}w_xw_y\ell_K(x,y),\qquad
 V=E_{\varphi_E}S^E(w).
 \end{split}
 \tag{FH3}
\]
Thus \(L_K\) is the full variance loss called \(D_K\) in BP33;
\(R_K\) is its outside FK response. The clipping part is
\[
 A_K(w)=E_{\varphi_E}(S^E-S^H)=L_K-R_K,\qquad
 0\le\rho_K(x,y)\le\ell_K(x,y)\le G_E(x,y).
 \tag{FH4}
\]
The nonnegativity of \(\rho_K\) also follows from the positive
density below and FK association. Both kernels vanish for x=y.
In particular \(0\le R_K\le L_K\le V\). No positive-semidefinite
claim about either difference kernel is needed.

## 2. The complete parity sum becomes one upper connection event

Let \(H\subseteq J\), let a finite new block B be disjoint from J,
and keep the target \(S^H\) fixed. For an even vertex set A, let
\(I_A^J\) be the indicator that every J-open cluster has even
A-parity. It is increasing; \(I_\varnothing^J=1\). If C is an edge
subset, \(\partial C\) is its odd-degree vertex set. Define
\[
 \mathscr D_B^J=\sum_{C\subseteq B}t^{|C|}I_{\partial C}^J,
 \qquad Z_B^J=E_{\varphi_J}\mathscr D_B^J.
 \tag{FH5}
\]
The marginal of \(\varphi_{J\cup B}\) on the old J bits is
\(\mathscr D_B^J/Z_B^J\). This is the exact BP20/LP29 density:
conditional on J bits, average independent fair J-cluster signs in
\(\prod_{ab\in B}(1+t\sigma_a\sigma_b)\). Common coupling factors
cancel. Thus \(1\le Z_B^J\le(1+t)^{|B|}\), but no coarse upper
normalizer replaces \(Z_B^J\) below. In particular
\[
 E_{\varphi_{J\cup B}}S^H-E_{\varphi_J}S^H
 =\frac1{Z_B^J}\sum_{C\subseteq B}t^{|C|}
       \operatorname{Cov}_{\varphi_J}(S^H,I_{\partial C}^J).
 \tag{FH6}
\]
Each summand is nonnegative by association.

For fixed distinct u,v, let \(\Xi_{A;u,v}^J\) have exactly BP4's
meaning: the only odd A-clusters are the distinct J clusters
containing u and v. A configuration-by-configuration identity is
\[
 \Xi_{A;u,v}^J
  =(1-I_{\{u,v\}}^J)I_{A\triangle\{u,v\}}^J.
 \tag{FH7}
\]
If u,v are in the same cluster both sides are zero. Otherwise
toggling their two marks makes all clusters even exactly when
those two clusters were the only odd ones. This remains true when
u or v already belongs to A. For \(A=\varnothing\), the right
side is \((1-I_{\{u,v\}})I_{\{u,v\}}=0\). Empty and nonempty
cyclic edge subsets in FH5 therefore cause no exceptional term.

Put
\[
 \mathscr N_{B;u,v}^J
   =\sum_{C\subseteq B}t^{|C|}
                         I_{\partial C\triangle\{u,v\}}^J.
 \tag{FH8}
\]
The same cluster-sign expansion, now with the insertion
\(\sigma_u\sigma_v\), gives
\[
 \frac{\mathscr N_{B;u,v}^J}{\mathscr D_B^J}
  =\varphi_{J\cup B}(u\leftrightarrow v\mid\omega_J).
 \tag{FH9}
\]
Here the conditional FK law is the true law of the new B bits
after contracting J-open clusters and fixing all J-closed bits.
Its zero-field cluster colors give precisely this spin correlation.
Quotient loops and parallel edges are included in the product.
No source-conditioned spin law, independent replacement of that
conditional law, or additional mark in A is used.

Suppose a fixed simple path \(P\subseteq H\) joins u to v and has
length \(\ell\). BP5, used with these same endpoints and this
same path for every C in FH6, gives
\[
 \begin{split}
 E_{\varphi_{J\cup B}}S^H-E_{\varphi_J}S^H
 &\ge\frac{c_\ell}{Z_B^J}
 E_{\varphi_J}\!\left[
 M_H(u)M_H(v)(1-I_{\{u,v\}}^J)\mathscr N_{B;u,v}^J\right]\\
 &=c_\ell E_{\varphi_{J\cup B}}\!\left[
 M_H(u)M_H(v);
 u\leftrightarrow v\text{ in }J\cup B,
 u\nleftrightarrow v\text{ in }J\right].
 \end{split}
 \tag{FH10}
\]
The equality uses first the actual density FH5, then conditional
expectation FH9. The masses and the disconnection indicator are
J-measurable. This integrates the complete positive parity sum;
it does not discard four-or-more-mark boundaries, replace their
two-odd-cluster event, or drop the actual normalizer.
On the final event the two H clusters are disjoint, so the mass
product contains no diagonal source pair. Source indices may
equal u, v or existing marks; the same symmetric-difference rule
and BP33's anchor argument still apply. They add no new mark.

BP5 itself is the credited finite conditional-cube inequality,
not a new assertion of this batch. Its paid constant is FH1:
conditional single-edge probabilities lie in \([t,p]\), every
prescribed pattern of k remaining bits has probability at least
\(a_\beta^k\), and the two increasing events in BP9 have a shared
essential path coordinate on the cross-cluster witness. Conditional
association and the increasing outside conditional means give BP5.
The full BP33 proof and complete review are identified below.

## 3. Whole-set and restoration lower bounds

Apply FH10 once with \(J=H=E\setminus K\) and \(B=K\). For
every fixed retained path P from u to v,
\[
 \boxed{\quad
 R_K(w)\ge c_{|P|}E_{\varphi_E}\!\left[
 M_H(u)M_H(v);
 u\leftrightarrow v\text{ in }E,
 u\nleftrightarrow v\text{ in }H\right].
 \quad}
 \tag{FH11}
\]
All random quantities now belong to a single original full FK
sample. Its H-restriction is the actual upper restriction, not a
fresh \(\varphi_H\) sample. The product can contain source weight
far from both endpoints, with no isolated-leaf factor \(w_u\).

More generally, partition K into nonempty ordered blocks
\(B_1,\ldots,B_m\), put
\(J_i=H\cup B_1\cup\cdots\cup B_{i-1}\), and choose one fixed
retained path \(P_i:u_i\to v_i\) for each used block. The same
target telescopes to
\[
 R_K(w)\ge\sum_{\text{used }i}c_{|P_i|}
 E_{\varphi_{J_i\cup B_i}}\!\left[
 M_H(u_i)M_H(v_i);
 u_i\leftrightarrow v_i\text{ in }J_i\cup B_i,
 u_i\nleftrightarrow v_i\text{ in }J_i\right].
 \tag{FH12}
\]
The intermediate laws and disconnection events have not been
replaced by the full E law. An empty K gives zero. A block without
a selected path is simply omitted. Every choice is made before
its FK sample, although it may depend on K and the restoration
order. Supremums of the completed scalar lower bounds remain
valid; moving a supremum inside an expectation is not justified.

There is also an entrywise consequence when distinct x,y have
an H-path P. BP12, with the anchor indices u=x and v=y, gives
\(\operatorname{Cov}_{\varphi_H}(I_{\{x,y\}}^H,I_A^H)
 \ge c_{|P|}E_{\varphi_H}\Xi_{A;x,y}^H\).
The same collapse yields
\[
 \begin{split}
 \rho_K(x,y)&\ge c_{|P|}\,
  \varphi_E(x\leftrightarrow y\text{ in }E,
                         x\nleftrightarrow y\text{ in }H),\\
 \rho_K(x,y)&\ge\frac{c_{|P|}}{1+c_{|P|}}\ell_K(x,y).
 \end{split}
 \tag{FH13}
\]
For the second line, the probability in the first is exactly
\(\ell_K-\rho_K\). No pair comparison is asserted when no retained
path exists. The constant decays with path length. Neither FH12
nor FH13 asserts a uniform multi-edge comparison \(R_K\asymp L_K\);
BP33's finite series example remains an obstruction to that claim.

## 4. Clusters avoiding all deleted endpoints lose probability

Write \(T=V(K)\) for the set of all endpoints of K. For a vertex
set C, let \(H_{\neg C}\) retain only H edges with both endpoints
outside C, keeping vertices of C isolated. Suppose \(x\in C\)
and \(C\cap T=\varnothing\). In a full E configuration,
\[
 \{C_H(x)=C\}=\{C_E(x)=C\}.
 \tag{FH14}
\]
Indeed no edge of K is incident to C, so adding K cannot change
a cluster equal to C; conversely its H restriction is unchanged.

Conditional under \(\varphi_H\) on the exact cluster
\(C_H(x)=C\), every H-boundary edge of C is closed and all
vertices of C are connected internally. The remaining edges
outside C have their free law \(\varphi_{H_{\neg C}}\). This follows
directly from the FK weight: with the boundary closed its cluster
count is one for C plus the outside cluster count, while internal
connected configurations contribute a common separate factor.
Because T is outside C, every mark in the density
\(\mathscr D_K^H\) is outside C too. Thus FH5 and FH14 imply
\[
 \varphi_E(C_E(x)=C)
 =\varphi_H(C_H(x)=C)
       \frac{E_{\varphi_{H_{\neg C}}}\mathscr D_K^H}
            {E_{\varphi_H}\mathscr D_K^H}
 \le\varphi_H(C_H(x)=C).
 \tag{FH15}
\]
If the cluster event has probability zero the equality is read
as zero on both sides. For a possible event, the conditional
calculation above proves it. The inequality follows because
\(\mathscr D_K^H\) is increasing and
\(\varphi_{H_{\neg C}}\preceq\varphi_H\). This is ordinary
ferromagnetic FK comparison under edge deletion, with no mixed
spin pins. It does not require a coupling that keeps all remote
clusters identical simultaneously.

Summing FH15 over the disjoint cluster events containing x,y gives
\[
 a_E(x,y):=\varphi_E(x\leftrightarrow y, C_E(x)\cap T=\varnothing)
 \le a_H(x,y):=
       \varphi_H(x\leftrightarrow y, C_H(x)\cap T=\varnothing).
 \tag{FH16}
\]
Under the full law, the same avoiding event with H connections
has probability \(a_E\), by FH14. Define the three genuine hit
probabilities
\[
 \begin{split}
 b_E&=\varphi_E(x\leftrightarrow y\text{ in }E, C_E(x)\cap T\ne\varnothing),\\
 b_{H,+}&=\varphi_E(x\leftrightarrow y\text{ in }H, C_H(x)\cap T\ne\varnothing),\\
 b_{H,-}&=\varphi_H(x\leftrightarrow y, C_H(x)\cap T\ne\varnothing).
 \end{split}
 \tag{FH17}
\]
Writing \(\delta=a_H-a_E\ge0\) gives the exact decompositions
\[
 \rho_K=b_{H,+}-b_{H,-}-\delta,\qquad
 \ell_K=b_E-b_{H,-}-\delta.
 \tag{FH18}
\]
Consequently
\[
 0\le\rho_K(x,y)\le b_{H,+}-b_{H,-},\qquad
 0\le\ell_K(x,y)\le b_E-b_{H,-}\le b_E.
 \tag{FH19}
\]
This is a bound on the complete kernels. The nonnegative
\(\delta\) also shows why this proof is not a claim that loss
is supported by a prescribed common-sample disagreement coupling.

If \(M_w(C)=\sum_{x\in C}w_x\), summing the last inequality
over the ordered source pairs gives
\[
 \boxed{\quad
 0\le R_K(w)\le L_K(w)
 \le E_{\varphi_E}\sum_{C\in\mathcal C_E}
                     M_w(C)^2 1_{\{C\cap V(K)\ne\varnothing\}}.
 \quad}
 \tag{FH20}
\]
FH11 and FH20 are lower and upper bounds in the same full FK law.
The upper bound concerns the actual loss, and is not inferred
from smallness of any lower certificate. The stronger first
bound in FH19 instead involves true retained H clusters under
the upper law; those clusters depend on K and cannot be treated
as independent of a subsequently averaged history.

## 5. Infinite free states without a finite-cluster premise

For the cubic application fix finite K, blocks, endpoints, paths
and a summable source first. Exhaust the lattice by free boxes at
the original \(\beta_c\). The full law, its H restriction, and
each fixed intermediate graph admit their monotone free FK
coupling. Connections of each fixed pair converge: a connection
in the limit has a finite path, whose finitely many bits are
eventually open. Masses and source squares are bounded by W and
\(W^2\), respectively, so their sums and expectations pass by
domination. Differences of the two connection indicators in
FH10--13 converge as well, despite not being increasing events.
The finite parity polynomials also converge, since the partition
of their finitely many marked vertices stabilizes in this coupling;
their bounded densities and normalizers \(Z_B^J\ge1\) pass accordingly.

For FH19 it suffices to pass the finite inequalities involving
the three hit probabilities FH17. Each hit event is a union,
over the finite set T, of conjunctions of connections between
fixed vertices, and hence has the same finite-path passage.
The complete kernels converge too. Therefore FH19--20 hold in
the actual infinite free states. No claim about convergence of
an entire exact infinite cluster event in FH15 is needed.
The avoiding-event probabilities in FH16 are also the connection
probabilities minus the corresponding hit probabilities; this
passes FH16 and the exact decomposition FH18 by the same argument.

The infinite cluster sums in FH20 are well-defined nonnegative
sums, for example by taking the first vertex of each cluster in
a fixed enumeration. They are at most \(W^2\). Infinite clusters
are allowed; their source mass is still finite. Thus no absence
of infinite critical clusters is an additional premise here.
These steps keep K and the source scale fixed before the box
limit and do not exchange that limit with a growing scale.

## 6. The original history average and its paid cluster potential

Use exactly the original proper first-pair history kernel
\(\pi_{\xi\to\eta}\), including every zero query. For the fixed
nonzero nonnegative summable history source w, set
\[
 F(a)=\sum_xw_xG_E(a,x),\qquad F_* =\sup_aF(a),\qquad
 \nu(\xi,\eta,h)=\frac{w_\xi w_\eta G_E(\xi,\eta)}{V}
                                     \pi_{\xi\to\eta}(h).
 \tag{FH21}
\]
The source pair and completion weights are unchanged. The actual
visited set \(V_h\) contains the root and terminal vertex of a
nonempty odd trail. Diagonal pairs have the genuine empty history,
\(K_h=V_h=\varnothing\). The old SP/HS estimate, as used in MB4,
is
\[
 V(K_h)\subset V_h+B_1,\qquad
 \nu(a\in V_h)\le F(a)^2/V,
 \qquad B_1=\{z\in\mathbb Z^3:|z|_1\le1\},\quad |B_1|=7.
 \tag{FH22}
\]
The first inclusion uses the active visited endpoint of each query;
the other endpoint of a zero query need not be visited. The second
follows by summing the actual bound
\(G_E(\xi,\eta)\pi_{\xi\to\eta}(a\in V_h)
 \le G_E(\xi,a)G_E(a,\eta)\).
Its infinite completion passage is a prior SP/HS result, independent
of the optional M0 field normalization in SP16. No new source-hit
theorem or moment of \(|K_h|\) is asserted here.

For any deterministic vertex set C, finite or infinite, FH22 and
a countable union bound give
\[
 \nu(C\cap V(K_h)\ne\varnothing)\le q_w(C),\qquad
 q_w(C)=\min\left\{1,\frac1V\sum_{a\in C+B_1}F(a)^2\right\}.
 \tag{FH23}
\]
An infinite sum is allowed and has truncated value one. Now take
an auxiliary \(\varphi_E\) sample independently of the entire
original \((\xi,\eta,h)\). Its full clusters C are fixed when
FH23 is applied. Tonelli and FH20 yield
\[
 \boxed{\quad
 E_\nu R_{K_h}(w)\le E_\nu L_{K_h}(w)
 \le\mathcal Q_w:=
 E_{\varphi_E}\sum_{C\in\mathcal C_E}M_w(C)^2q_w(C)
 \le V .
 \quad}
 \tag{FH24}
\]
The last bound uses \(q_w\le1\) and
\(E_{\varphi_E}\sum_C M_w(C)^2=V\). This leaves both the original
history weights and the unconditioned full FK law intact. There
is no replacement of the random retained graph by an independent
fresh deletion state inside the history law.

For every real \(M\ge0\), define the full-FK source-square tail
\[
 \mathcal T_w(M)=E_{\varphi_E}\sum_C
                          M_w(C)^2 1_{\{|C|>M\}}.
 \tag{FH25}
\]
Here an infinite cluster has infinite size. Since
\(|C+B_1|\le7|C|\) for finite C, split the dominating quantity
\(\mathcal Q_w\), not the physical response itself, to get
\[
 \mathcal Q_w\le
 \min\{1,7MF_*^2/V\}\,[V-\mathcal T_w(M)]+\mathcal T_w(M)
 \le7MF_*^2+\mathcal T_w(M).
 \tag{FH26}
\]
The expected small-cluster square mass is exactly
\(V-\mathcal T_w(M)\), which is at most V. No cluster-size moment
is required.

For clarity the same statement can be written using the
probability measure on full FK configurations and one of their
clusters defined by
\[
 \widehat P_w(d\omega,C)
   =\frac{M_w(C)^2}{V}\,\varphi_E(d\omega),
 \qquad C\in\mathcal C_E(\omega).
 \tag{FH27}
\]
Then \(\mathcal Q_w/V=\widehat E_w q_w(C)\) and
\(\mathcal T_w(M)/V=\widehat P_w(|C|>M)\). This is only a way
to state the upper bound as a normalized source-square cluster
distribution. It is not a new history prior or an asserted
coupling to the pair that generated h.

## 7. All-real Gaussian scales and the remaining mass requirement

Use the original source and its original variance normalizer,
\[
 g_N(x)=e^{-|x|_2^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\qquad
 w_N=g_N/A_N,\qquad V_N=1,\qquad N\ge4\text{ real}.
 \tag{FH28}
\]
No pure-power normalization is assumed. PB25--31, already used
by MB32, prove
\[
 F_{*,N}^2\le\frac1{c_{\rm eff}N}
 \tag{FH29}
\]
with the same fixed \(c_{\rm eff}>0\). Its adopted spectral input
is the full critical covariance density
\(0\le\rho_c(k)\le C_{\rm IR}/[2\sum_j(1-\cos k_j)]\), with
no omitted zero-mode atom. With
\(\Gamma_N=\sum_xg_N(x)G_E(0,x)\), Gaussian convolution gives
\(F_{*,N}=\Gamma_N/A_N\), \(A_N^2\ge c_GN^3\Gamma_N\),
\(\Gamma_N\le C N^2\), where \(c_G=e^{-3/2}(3/4)^3\).
Only the already paid upper estimate FH29 is used here.

Consequently, for every real \(M\ge0\),
\[
 \boxed{\quad
 E_{\nu_N}R_{K_h}(w_N)\le E_{\nu_N}L_{K_h}(w_N)
 \le\mathcal Q_{w_N}
 \le\frac{7M}{c_{\rm eff}N}+\mathcal T_{w_N}(M).
 \quad}
 \tag{FH30}
\]
Also directly from FH23 and FH27,
\[
 \mathcal Q_{w_N}\le
 \widehat E_{w_N}\min\{1,7|C|/(c_{\rm eff}N)\}.
 \tag{FH31}
\]
The right side is one on infinite clusters. These are genuine
upper bounds for complete physical loss and response.

For example, along any unbounded real scale family, a positive
\(\liminf E_{\nu_N}R_{K_h}(w_N)\ge\delta>0\) would imply, for
every choice \(M_N\ge0\) with \(M_N/N\to0\),
\[
 \liminf_N\mathcal T_{w_N}(M_N)\ge\delta.
 \tag{FH32}
\]
The same necessary condition holds with the full loss in place
of the response. A positive cluster tail is not a sufficient
condition for either quantity. Neither its positive size nor its
vanishing has been paid here; FH30 does not decide the critical
model's macroscopic fourth defect.

Finally, FH11--12 can still test any \(0\le z_h\le w_N\) after
fixing the history, with FH21 unchanged. Their nonnegative scalar
lower quantities are dominated by \(R_{K_h}(z_h)\le R_{K_h}(w_N)\le1\),
so original averaging and countable supremums over prechosen
finite paths require no \(|K_h|\) moment. In particular the
choice \(z_h=w_N1_{(V_h+B_r)^c}\) tests exactly MB32's true far
response; it does not regenerate a history using the truncated
source. The full upper bound FH30 remains valid. This does not
show that the new lower quantity has positive original average.

## 8. Sources and formation boundary

- [BP33](retained-bypass-source-mass-batch-33.md), especially
  BP5/BP12 and BP20--23: the paid retained-cube covariance bound,
  complete positive parity expansion and fixed-target telescope.
  Its [complete root review](../msg/review-retained-bypass-source-mass-batch-33.md)
  has been fully read and accepted by this author. FH7--13 are
  subsequent deductions, not changes to BP33's frozen premises.
- [MB32](mesoscopic-history-buffer-batch-32.md), MB2--4: the actual
  source/history law, endpoint inclusion and prior hit bound.
  [SP](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md)
  gives the underlying proper-history conventions and actual
  SP/HS visit inequality before its optional M0-normalized use.
- [PB18](pinned-prefix-budget-batch-18.md), PB25--31: the same
  all-real Gaussian source, actual spectral input and FH29.
- The separately read
  [P67 collective boundary manuscript](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bounded-boundary-spin-probes-and-actual-hit-mass.md)
  concerns a lower boundary-probe certificate in its actual
  two-replica CFK completion and original cut experiment. Its
  law and selector are not substituted for the ordinary FK law
  or first-pair history used here. It is a scope comparison,
  not a premise of FH15 or FH24.

The author independently formed the parity-collapse identity,
avoiding-cluster comparison and complete original-average bounds.
Root received candidates, selected the combined batch and asked
for full scope; root supplied no proof step or repair. Source
identities, actual reading ranges, unused approaches and the
complete author self-read are recorded in the separate
[formation record](../msg/formation-full-fk-cluster-response-batch-34.md).
No mathematical program, simulation, enumeration, CAS, old diagnostic
rerun, remote write or publication was performed by this author.
No whole-repository or literature-wide priority claim is made.
The original fixed pure power, unique non-Gaussian scaling field,
required scalar OS/clustering properties and full conformal
covariance remain unresolved.
