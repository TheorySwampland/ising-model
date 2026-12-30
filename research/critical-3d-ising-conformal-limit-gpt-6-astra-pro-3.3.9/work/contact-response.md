# Many two-contact channels and the actual complement response

Unit **Ising 3.3.9**, batch 06. Date: 2026-10-09, Asia/Shanghai.
Author branch: contact_response. Read-only repository checkpoint:
608d4b0c7548a225b38057faef6b4ed588ec7d8a.

## Result and scope

There are two unconditional outputs. First, any collection of internally
disjoint two-contact channels inside a deleted set gives a joint,
nonperturbative lower comparison with independent added bonds on the
**actual free FK law of the complement**. If \(m_C\) is that law's source
mass in cluster \(C\), and \(q_i\) is the transmission of channel \(i\),
then
\[
V_H(u)-V_{H\setminus A}(u)
\ge
2E_{\phi_{H\setminus A}}
\sum_{\{C,D\}}m_Cm_D
\left[1-\prod_{i:\,C\leftrightarrow D}(1-q_i)\right].
\tag{PC1}
\]
Here the unordered sum is over distinct complement clusters, and a
channel joins the clusters of its two surviving endpoints. This retains
the exact saturation within each cluster pair. A stronger form retains
all multistep connections in the added independent graph.

Second, for the original compact critical source and its unchanged
sourced-plus-vacuum current law \(Q_{N,H}\), a fixed coordinate direction
provides order \(\chi_{\lceil N\rceil}\) simultaneously usable singleton
channels, with a positive probability bounded away from zero. This is a
statement about the actual original law at every large real \(N\), uniform
in the prescribed genuine finite outer graphs. It does not assume that a
current component contains positive normalized source mass.

The real-magnetic version has an additive forest lower bound, but its
complement FK law carries the **actual magnetic tilt**. Replacing that
tilt by its zero-field law can make the proposed lower bound false, even
on an explicitly calculated three-spin graph.

The missing amplitude input is now a lower bound on the source-mass
merger score in PC1 averaged under the original \(Q\), or on its actual
magnetic analogue. A positive count of geometric channels does not prove
either lower bound. No non-Gaussian critical amplitude, fixed pure-power
normalizer, or complete conformal limit is claimed.

## 1. Exact simultaneous channel reduction

Let \(H\) be a finite free zero-field pair-Ising graph with finite
couplings \(J_e\ge0\). Let \(A\) be a deterministic vertex set and
\(B=H\setminus A\). Fix \(u\ge0\) supported on \(B\), and write
\[
M_u=\sum_{x\in B}u_x\sigma_x,\qquad
V_H(u)=E_HM_u^2,\qquad
L_H(h;u)=E_He^{hM_u},\quad h\ge0.
\]
The field coefficient in the Ising exponential is \(h u_x\); there is no
additional factor of inverse temperature.

Choose finitely many pairwise disjoint vertex sets \(A_i\subseteq A\).
Inside each \(A_i\), retain any prescribed pair-Ising subgraph with
couplings no larger than the original ones. Choose two actual crossing
edges
\[
(a_i,b_i),\quad (a_i',c_i),\qquad
a_i,a_i'\in A_i,\quad b_i,c_i\in B,\quad b_i\ne c_i.
\]
The two inside vertices may coincide. Different channels may have equal
surviving endpoints or the same pair of endpoints. Remove all other
crossing edges and all edges between distinct selected pieces or between
a selected piece and the unselected part of \(A\). The unselected
vertices can be left with any decoupled internal graph. Keep the original
graph on \(B\). This produces a weaker ferromagnetic graph.

Put
\[
q_i=\tanh J_{a_ib_i}\,\tanh J_{a_i'c_i}\,
G_{A_i}(a_i,a_i')\in[0,1),\qquad
\lambda_i=\operatorname{atanh}q_i.
\tag{PC2}
\]
The correlation in PC2 is in the chosen free internal graph of \(A_i\).
For a singleton piece it equals one, including the repeated retained
inside vertex.

The zero-field spin-flip symmetry inside each independent piece gives
\[
E_{A_i}e^{J_{a_ib_i}\sigma_{a_i}\sigma_{b_i}
          +J_{a_i'c_i}\sigma_{a_i'}\sigma_{c_i}}
=\cosh J_{a_ib_i}\cosh J_{a_i'c_i}
 (1+q_i\sigma_{b_i}\sigma_{c_i}).
\]
Thus integrating all pieces simultaneously gives exactly the Ising model
on \(B\) with additional pair couplings \(\lambda_i\). Denote this
multigraph by \(B^\lambda\); separate parallel edge labels are retained.
The multiplicative constants cancel in every normalized source MGF.
GKS for the nonnegative expansion of \(M_u^2\), and GKS on the
nonnegative field ray for the logarithmic MGF, imply
\[
\begin{split}
V_H(u)-V_B(u)&\ge V_{B^\lambda}(u)-V_B(u),\\
\log\frac{L_H(h;u)}{L_B(h;u)}
&\ge\log\frac{L_{B^\lambda}(h;u)}{L_B(h;u)}.
\end{split}
\tag{PC3}
\]
For the second line, the derivative of \(\log L\) in an increased edge
coupling is \(E_h\sigma_x\sigma_y-E_0\sigma_x\sigma_y\ge0\).
This uses the actual two normalized spin measures, and does not
differentiate an MGF inequality to infer a cumulant inequality.

## 2. A joint FK comparison, with all channels retained

Let \(\phi_B\) be the ordinary free \(q=2\) FK law of \(B\), with edge
parameter \(p_e=1-e^{-2J_e}\). Independently add each labelled channel
edge \(i\) with probability \(q_i\). The resulting product law on the
original and channel coordinates is
\[
\mu=\phi_B\otimes\bigotimes_i\operatorname{Bernoulli}(q_i).
\]
It is generally not itself an FK law. The joint domination that is
needed here is
\[
\boxed{\quad \mu\preceq\phi_{B^\lambda}.\quad}
\tag{PC4}
\]

### Complete heat-bath proof

For a free \(q=2\) FK edge of parameter \(p\), the conditional probability
of being open is
\[
p\quad\hbox{if its endpoints are connected without the edge},\qquad
\frac{p}{p+2(1-p)}\quad\hbox{otherwise}.
\tag{PC5}
\]
This follows by comparing the two FK weights: opening a joining edge
reduces the number of clusters by one; opening a redundant edge does not.
For channel \(i\), the second probability is exactly
\(\tanh\lambda_i=q_i\).

Run two random-scan single-coordinate heat baths, using the same updated
coordinate and the same uniform random number. The lower chain has
target \(\mu\); its original-edge conditional probabilities are those of
\(\phi_B\), ignoring every added channel, while its channel probabilities
are the constants \(q_i\). The upper chain has target
\(\phi_{B^\lambda}\). Start both chains with every edge closed.

If the coordinate order holds before an update, an original edge whose
endpoints are connected in the lower original graph is also connected in
the upper full graph. Its upper conditional probability is therefore at
least the lower one. At a channel coordinate the upper conditional
probability is either \(q_i\) or \(1-e^{-2\lambda_i}\), both at least
\(q_i\). The shared uniform update preserves the coordinate order.
Parallel edges cause no exception: connectivity in PC5 excludes the
particular updated edge and includes all other labelled parallel edges.
Channels with \(q_i=0\), and original zero-coupling edges, are
deterministically closed and can be omitted.

Each nontrivial finite marginal heat bath has its unique specified
stationary law. A stationary subsequential limit, or a Cesàro limit, of
the joint ordered chains gives an ordered coupling with marginals
\(\mu\) and \(\phi_{B^\lambda}\). This proves PC4 for the full joint law.
Separate lower bounds on channel-edge marginals would not have proved
this product-law comparison.

### Source variance and merger probability

Given a configuration \(\eta\) sampled from \(\phi_B\), let
\(\mathcal C(\eta)\) be its partition into clusters, including isolated
vertices, and let
\[
m_C=\sum_{x\in C}u_x\ge0.
\]
Independent fair coloring gives
\(V_B(u)=E_{\phi_B}\sum_Cm_C^2\). Merging two clusters increases this
sum by \(2m_Cm_D\), so it is increasing under addition of edges.

Contract the clusters of \(\eta\), and let \(\omega\) be the independent
channel graph on them. Loops are irrelevant; parallel channels remain
independent. Write \(C\leftrightarrow_\omega D\) for connectivity in this
contracted graph. The increase in the source-square sum is exactly
\[
2\sum_{\{C,D\}\subset\mathcal C(\eta)}
m_Cm_D\,\mathbf1_{\{C\leftrightarrow_\omega D\}}.
\]
Combining PC3 and PC4 yields the stronger finite theorem
\[
\boxed{
V_H(u)-V_B(u)\ge
2E_{\phi_B}
\sum_{\{C,D\}}m_Cm_D
P_\omega(C\leftrightarrow_\omega D\mid\eta).}
\tag{PC6}
\]

Let \(I_{CD}(\eta)\) contain the channel labels whose two endpoint
clusters are the distinct clusters \(C,D\), and set
\[
p_{CD}(\eta)=1-\prod_{i\in I_{CD}(\eta)}(1-q_i),\qquad
\tau_{CD}(\eta)=\sum_{i\in I_{CD}(\eta)}q_i.
\]
Different unordered cluster pairs use disjoint channel-label sets.
Their direct connection indicators are therefore independent,
conditional on \(\eta\), with parameters \(p_{CD}\).
Since a direct connection is sufficient for connectivity, PC6 proves
PC1. It also gives
\[
\boxed{
V_H(u)-V_B(u)\ge
2(1-e^{-1})E_{\phi_B}
\sum_{\{C,D\}}m_Cm_D\min\{\tau_{CD},1\}.}
\tag{PC7}
\]
Indeed \(p_{CD}\ge1-e^{-\tau_{CD}}\), and
\(1-e^{-x}\ge(1-e^{-1})\min\{x,1\}\) for \(x\ge0\).
If a specific family has \(\tau_{CD}\le L\) for all its cluster pairs,
then the coefficient \(1-e^{-1}\) can instead be replaced in the
uncapped sum by \((1-e^{-L})/L\).

No independence of the complement clusters, no fourth-cumulant
monotonicity, and no Loewner comparison of covariance differences enters
PC1 or PC6--PC7. Conditional on the record choosing \(A\) and its
channels, a new sample with fresh randomness has the actual law
\(\phi_B\); none of the generating current's edges is reused as that
FK sample.

## 3. Many available channels in the original current law

This section restricts \(H\) to a genuine finite free subgraph of the
original critical nearest-neighbor model on \(\mathbb Z^3\), keeping
every original internal edge of its vertex set at coupling \(\beta_c\).
It contains the fixed sufficiently deep source cube specified below.
There is no added coupling in \(H\).

Fix \(f\ge0\), nonzero and smooth with compact support, put
\[
w_{N,x}=f(x/N),\qquad n=\lceil N\rceil,\qquad
F_{H,z}=\sum_xG_H(z,x)w_{N,x},\qquad V_H=w_N^TG_Hw_N,
\]
and use exactly the original law \(Q_{N,H}\): ordered marks have
probability \(w_aw_bG_H(a,b)/V_H\); the two independent currents have
sources \(a\triangle b\) and \(\varnothing\); \(K\) is the complete
component of the retained mark in their union. Repeated marks are
retained even when their parity source vanishes.

### A finite two-hole comparison

For a lattice vertex \(z\), let
\[
D_z=\{z-e_1,z+e_1\},\qquad
\mathcal Q_z=z+\{-2,-1,0,1,2\}^3.
\]
Assume \(H\) contains \(\mathcal Q_z\). For every \(x\notin D_z\),
\[
\boxed{
G_{H\setminus D_z}(z,x)\ge a_\beta^{300}G_H(z,x),
\qquad
a_\beta=\min\{\tanh\beta_c,e^{-2\beta_c}\}>0.}
\tag{PC8}
\]

Here is a finite FK surgery proof, with a volume-independent constant.
There are \(3\cdot4\cdot5^2=300\) internal nearest-neighbor edges in
\(\mathcal Q_z\). Prescribe all edges incident to \(D_z\) closed and all
the other internal cube edges open. Every edge incident to \(D_z\)
belongs to this cube. By PC5, an edge has conditional open probability
at least \(\tanh\beta_c\) and conditional closed probability at least
\(e^{-2\beta_c}\). Sequential conditioning therefore gives conditional
probability at least \(a_\beta^{300}\) for the prescribed pattern,
uniformly in every exterior edge configuration.

The graph \(\mathcal Q_z\setminus D_z\) is connected. For example, after
translation by \(z\), a vertex can move toward the face \(x_2=2\) along
the second coordinate. If that line would meet one of the deleted
points, first move one step in the third coordinate while \(x_2<0\);
the new line avoids both points. The face itself is connected.

Any original connection from \(z\) to \(x\notin D_z\) can therefore be
preserved by the prescribed pattern. If \(x\) is inside the cube this is
immediate. Otherwise keep the part of an original path after its last
exit from the cube and connect \(z\) to that exit inside the punctured
cube. Conditioning on exterior edges shows
\[
\phi_H(z\leftrightarrow x,\hbox{ prescribed pattern})
\ge a_\beta^{300}G_H(z,x).
\]
The left side is at most
\(\phi_H(z\leftrightarrow x,\hbox{all edges incident to }D_z
\hbox{ closed})\). Conditional on the latter closed edges, the
remaining law is exactly free FK on \(H\setminus D_z\), with isolated
deleted vertices contributing only a constant cluster factor. Its
probability is at most one, proving PC8. This argument works for finite
free graphs containing the cube; no infinite FK coupling is assumed.

### The exact original-current probability

Write
\[
Z_H^0=\sum_{\partial n=\varnothing}\prod_e\frac{J_e^{n_e}}{n_e!}
=2^{-|\mathcal V(H)|}Z_H^{\rm spin}(0)
\]
for the sourceless integer-current partition, with no independent
spin-count factor, and let
\(E_z\) be the event that every current count on every edge incident to
\(D_z\) vanishes in both currents. Then
\[
\boxed{
Q_{N,H}(z\in K,E_z)
=\left(\frac{Z_{H\setminus D_z}^0}{Z_H^0}\right)^2
\frac{F_{H\setminus D_z,z}^{\,2}}{V_H}.}
\tag{PC9}
\]
The potential on the right uses the original weights restricted to the
punctured graph. The total unnormalized \(Q\) weight of a marked pair of
currents is
\(w_aw_b\,\mathsf w(n_1)\mathsf w(n_2)/(V_H(Z_H^0)^2)\).
On \(E_z\), marks outside \(D_z\) give currents in the punctured graph,
and the occupation switching identity DG5 sums their weight to
\(F_{H\setminus D_z,z}^2\). A single odd mark in \(D_z\) is incompatible
with \(E_z\). If both marks coincide there, their retained component is
the isolated marked vertex and cannot contain \(z\). Thus there is no
lost diagonal contribution in PC9. Zero source partitions have their
unnormalized zero interpretation.

At most twelve physical edges are incident to \(D_z\). Writing the spin
partition as the free punctured model times two independent fair spins
on \(D_z\) gives
\[
\frac{Z_H^0}{Z_{H\setminus D_z}^0}
=E\exp\left(\beta_c
\sum_{e\text{ incident to }D_z}\sigma_{e_-}\sigma_{e_+}\right)
\le e^{12\beta_c}.
\tag{PC10}
\]
Consequently, with \(b_f=2\|f\|_\infty\) and
\(c_\beta=e^{-24\beta_c}a_\beta^{600}>0\), PC8--PC10 imply
\[
\boxed{
Q_{N,H}\{z\in K,\ z-e_1,z+e_1\notin K\}
\ge
\frac{c_\beta}{V_H}(F_{H,z}-b_f)_+^2.}
\tag{PC11}
\]
Indeed \(E_z\) isolates both neighboring vertices, and
\(F_{H\setminus D_z,z}\ge
a_\beta^{300}(F_{H,z}-b_f)_+\).
The constants are intentionally crude, but fixed independently of
scale, source volume, and outer volume.

### The all-real critical count

Choose fixed \(s\ge1\) containing the support of \(f\), let
\(D_N^*=\Lambda_{\lceil sN\rceil}\), and define
\[
T_{N,H}(K)=
\#\{z\in K\cap D_N^*:z-e_1,z+e_1\notin K\}.
\]
Choose the fixed depth \(L_f>s+3\) large enough for the already proved
DG9--11 variance comparison, and suppose
\(H\supseteq\Lambda_{\lceil L_fN\rceil}\). Then every cube needed in
PC8 is present. The inherited all-real critical estimates are
\[
V_H\asymp_f N^3\chi_n,\quad
\max_{z\in D_N^*}F_{H,z}\le C_f\chi_n,\quad
\sum_{t\in D_N^*}G_H(z,t)\le C_f\chi_n,
\quad \chi_n\longrightarrow\infty.
\tag{PC12}
\]
Only divergence is used in the lower estimate below, not a proposed
power-law exponent or a bound \(\chi_n\gtrsim n^{3/2}\). This divergence
is already a consequence of the reviewed exact-model input in
[magnetic-scale](magnetic-scale.md), Section 2; its stronger quantitative
lower bound is not needed here.

Since \((x-b)_+^2\ge x^2/2-b^2\) for \(x,b\ge0\), summing PC11 and
using \(V_H=\sum_z w_{N,z}F_{H,z}\) gives
\[
\begin{split}
E_QT_{N,H}
&\ge\frac{c_\beta}{V_H}
 \left(\frac12\sum_{z\in D_N^*}F_{H,z}^2-b_f^2|D_N^*|\right)\\
&\ge c_f\chi_n-\frac{C_f}{\chi_n}.
\end{split}
\tag{PC13}
\]
For the second line use Cauchy--Schwarz,
\(\sum_{D_N^*}F_{H,z}^2\ge V_H^2/\sum_z w_{N,z}^2\), and
\(\sum_z w_{N,z}^2\le C_fN^3\). Thus \(E_QT_{N,H}\ge c_f\chi_n\)
for every sufficiently large real \(N\), uniformly in the stated \(H\).

For the matching upper moments use
\(T_{N,H}\le Y=\sum_{z\in D_N^*}\mathbf1_{\{z\in K\}}\).
The unchanged original occupation identity and CR1 give
\[
E_QY=\frac1{V_H}\sum_{z\in D_N^*}F_{H,z}^2\le C_f\chi_n,
\]
\[
E_QY^2\le\frac2{V_H}
\sum_{z,t\in D_N^*}G_H(z,t)F_{H,z}F_{H,t}
\le C_f\chi_n^2.
\]
Paley--Zygmund then proves
\[
\boxed{
E_QT_{N,H}\asymp_f\chi_n,\qquad
E_QT_{N,H}^2\asymp_f\chi_n^2,\qquad
Q_{N,H}(T_{N,H}\ge c_f\chi_n)\ge c_f>0.}
\tag{PC14}
\]
The lower second-moment bound follows from Jensen. No repeated
simulation or numerical estimate of the nearest-neighbor correlation is
needed.

Every counted \(z\) gives the valid singleton piece \(A_i=\{z\}\) with
two surviving endpoints \(z-e_1,z+e_1\), and
\[
q_i=q_0=\tanh^2\beta_c.
\tag{PC15}
\]
All these pieces are internally disjoint and can be used
simultaneously. Edges between their inside vertices are simply removed
in the weaker comparator. Shared surviving endpoints are allowed.
Before contracting complement FK clusters, the added edges lie along
coordinate lines and form subgraphs of one-dimensional chains. Their
contraction can still create loops and parallel edges, so the
saturation in PC1 remains necessary.

PC14 supplies many geometric opportunities for two-contact feedback.
It does not estimate the source masses in the two endpoint clusters of
the fresh complement law. In particular, both endpoints can already
belong to the same complement cluster, which gives zero merger score.

## 4. Averaging the response in the unchanged original law

For each original current realization \(K\), put \(B_K=H\setminus K\)
and choose the singleton channels of PC14, or any other admissible
family chosen measurably from \(K\). Sample a new FK configuration
\(\eta\) from \(\phi_{B_K}\), conditionally on \(K\). This new spin/FK
experiment uses fresh randomness; conditional on \(K\), its law does
not depend on the remaining details of the generating currents.

For a source \(u_K\ge0\) supported on \(B_K\), define
\[
\mathfrak M_H(K;u_K)=
\frac2{V_H(w)}E_{\phi_{B_K}}
\sum_{\{C,D\}}m_C(u_K)m_D(u_K)p_{CD}.
\tag{PC16}
\]
The denominator always remains the variance of the original full source
\(w\) in \(H\). PC1 gives the deterministic bound
\[
\frac{V_H(u_K)-V_{B_K}(u_K)}{V_H(w)}
\ge\mathfrak M_H(K;u_K).
\]
For \(u_K=w\mathbf1_{K^c}\), the left side is the original
\(\operatorname{Rem}(K)/V_H(w)\). Thus DG13 gives
\[
\boxed{
K_{4,H}(w)\ge
2E_Q\mathfrak M_H(K;w\mathbf1_{K^c})+2J_H(w),\qquad
J_H(w)=E_Qp_H(K).}
\tag{PC17}
\]
There is no change in the original ordered mark distribution.

The same channels may be observed using the far source
\(u_K=w\mathbf1_{(K^{[r]})^c}\). The graph removed remains \(K\);
the tube is only erased from the source. Equations PC1 and CR15 give
\[
K_{4,H}(w)\ge
2E_Q\mathfrak M_H(K;w\mathbf1_{(K^{[r]})^c})+2J_H(w).
\tag{PC18}
\]
For the original family, \(r_N=o(\sqrt N)\) makes the source-erasure
error in CR15 vanish. PC18 therefore leaves a nonlocal source-mass
merger target even though the chosen bridges are local.

For each fixed real \(N\), the original source has finite support and
its spin moments converge through genuine free outer exhaustion. All
count estimates above are uniform in those finite outer graphs.
No convergence of an infinite current component or of its random
complement FK law has been proved or used. A positive bound on
\[
\liminf_{N\to\infty}\liminf_{H\uparrow\mathbb Z^3}
E_{Q_{N,H}}\mathfrak M_H(K;w_N\mathbf1_{K^c})
\tag{PC19}
\]
would pass directly through PC17 to a positive original-state fourth
deficit. PC14 alone is not that bound.

## 5. A real-field forest bound with the actual tilt

Return to deterministic \(A,B,u\) and an admissible channel family.
For a complement FK configuration \(\eta\), put
\[
\Phi_h(\eta)=\prod_{C\in\mathcal C(\eta)}\cosh(hm_C),\qquad
\widehat\phi_{B,h}(d\eta)
=\frac{\Phi_h(\eta)}{L_B(h;u)}\,\phi_B(d\eta).
\tag{PC20}
\]
This is the exact marginal of the ordinary, nonghost FK edges under the
actual Ising field \(hu\). It follows by summing the original fair
cluster colors against \(e^{hM_u}\). Under this tilt their conditional
sign means are \(\tanh(hm_C)\).

For an added channel configuration, let \(\mathcal D(\eta,\omega)\)
be the partition of base clusters into connected components of the
contracted channel graph, and set
\[
R_h(\eta,\omega)=
\frac{\displaystyle
\prod_{\mathcal D}\cosh\!\left(h\sum_{C\in\mathcal D}m_C\right)}
{\displaystyle\prod_C\cosh(hm_C)}.
\]
Merging two nonnegative masses multiplies \(\Phi_h\) by
\(1+\tanh(hm_C)\tanh(hm_D)\ge1\). Therefore PC4 applies to
\(\Phi_h\), and after dividing by the exact \(L_B(h;u)\) it gives
\[
\boxed{
\frac{L_H(h;u)}{L_B(h;u)}
\ge E_{\widehat\phi_{B,h}}E_\omega R_h(\eta,\omega).}
\tag{PC21}
\]
Both zero-field normalizers are retained. The tilt in PC20 arises from
this division; it is not an optional change of presentation.

Let \(a_C=\tanh(hm_C)\). Expanding
\(\cosh(\sum_C hm_C)/\prod_C\cosh(hm_C)\) within each added connected
component gives the sum of all even products of the \(a_C\)'s. All terms
are nonnegative. Keeping the pair terms and then the direct added
connections proves
\[
\log\frac{L_H(h;u)}{L_B(h;u)}
\ge
\log\left[
1+E_{\widehat\phi_{B,h}}\sum_{\{C,D\}}p_{CD}a_Ca_D
\right].
\tag{PC22}
\]
The stronger version can retain
\(P_\omega(C\leftrightarrow_\omega D\mid\eta)\) in place of \(p_{CD}\).

There is also a genuinely additive version. For each \(\eta\), choose
any forest \(\mathcal F(\eta)\) in its simple cluster-pair graph. The
choice may depend measurably on \(\eta\), the masses, and the channel
parameters, with deterministic tie breaking. Conditional on \(\eta\),
different cluster-pair activation events are independent Bernoulli
variables of parameters \(p_{CD}\). Discard activations outside this
forest. Every retained open edge joins two still-distinct components,
in any processing order. Their current masses are at least the initial
endpoint masses, so its hyperbolic-cosine multiplier is at least
\(1+a_Ca_D\). Hence
\[
E_\omega R_h(\eta,\omega)
\ge\prod_{\{C,D\}\in\mathcal F(\eta)}(1+p_{CD}a_Ca_D).
\]
Jensen's inequality in PC21 now yields
\[
\boxed{
\log\frac{L_H(h;u)}{L_B(h;u)}
\ge
E_{\widehat\phi_{B,h}}
\sum_{\{C,D\}\in\mathcal F(\eta)}
\log[1+p_{CD}\tanh(hm_C)\tanh(hm_D)].}
\tag{PC23}
\]
The right side may be optimized over finite forests inside the
expectation. Neither such optimization nor the FK sampling changes the
channel selection from the original deleted set.

An explicitly capped magnetic-mass version follows from
\(\log(1+x)\ge(\log2)x\) on \(0\le x\le1\) and
\(\tanh y\ge(\tanh1)\min\{y,1\}\):
\[
\log\frac{L_H(h;u)}{L_B(h;u)}
\ge(\log2)(\tanh1)^2
E_{\widehat\phi_{B,h}}
\sum_{\{C,D\}\in\mathcal F(\eta)}
p_{CD}\min\{hm_C,1\}\min\{hm_D,1\}.
\tag{PC24}
\]
These inequalities remain exact finite statements for arbitrary
nonnegative fields \(h\), without a Taylor approximation or a bound on
the total number of channels.

For the original random \(K\), let \(\mathfrak P_H(K;h,u_K)\) denote
the right side of PC23 for the new actual complement law. At
\(h=t/\sqrt{V_H(w)}\), DG19, or CR16 with a far source, gives
\[
\boxed{
1-\frac{\operatorname{Var}_{t/\sqrt{V_H(w)}}(M_w)}{V_H(w)}
\ge
E_Q\left[1-e^{-2\mathfrak P_H(K;t/\sqrt{V_H(w)},u_K)}\right].}
\tag{PC25}
\]
Here \(u_K\) may be \(w\mathbf1_{K^c}\), or
\(w\mathbf1_{(K^{[r]})^c}\). For example, probability at least \(p>0\)
of a pressure score at least \(\varepsilon>0\) would give the genuine
normalized magnetic-response loss \(p(1-e^{-2\varepsilon})\).
Neither this probability nor the corresponding scale-independent score
is established by PC14.

## 6. Finite calibration and failed shortcuts

### Channel gains cannot be added without saturation

Let \(B\) consist of two isolated vertices \(b,c\), each with source
weight one. Add \(k\) internally disjoint singleton channels, each
joined to \(b,c\) by edges of coupling \(J\). With
\(q=\tanh^2J\) and \(\lambda=\operatorname{atanh}q\), exact integration
gives
\[
V_H(u)-V_B(u)=2\tanh(k\lambda),
\qquad
\sum_{i=1}^k\{\hbox{individual channel gain}\}=2kq.
\tag{PC26}
\]
Thus an unattenuated sum of all single-channel gains is false. PC1
instead gives the valid lower bound
\(2[1-(1-q)^k]\); its saturation has the right bounded scale.
This finite calibration is not the original cubic growing-source
model and does not negate an averaged spatial input for that model.

### Dropping the magnetic tilt can make the forest bound false

Take two surviving spins with base coupling \(\operatorname{atanh}(1/2)\),
source \(u_b=u_c=1\), and one singleton channel of transmission
\(q=1/2\). It can be realized by two equal finite physical channel
couplings whose hyperbolic tangents are \(1/\sqrt2\).
Write \(g=G_B(b,c)=1/2\) and choose the finite field with
\(\tanh^2h=3/4\). The exact base tilted correlation is
\[
E_{B,h}\sigma_b\sigma_c
=\frac{g+\tanh^2h}{1+g\tanh^2h}=\frac{10}{11}.
\]
The actual channel pressure is therefore
\[
\log\frac{L_H(h;u)}{L_B(h;u)}
=\log\frac{1+q(10/11)}{1+qg}
=\log(64/55).
\tag{PC27}
\]
The two base clusters are distinct with zero-field FK probability
\(1-g=1/2\). Replacing the actual tilt in PC23 by this zero-field law
would give the alleged lower bound
\(\tfrac12\log(11/8)\), which is strictly larger than PC27, since
\[
(64/55)^2=4096/3025<11/8.
\]
Under the correct tilted law the distinct-cluster probability is
\((1-g)/(1+g\tanh^2h)=4/11\), as required by PC20. This example
isolates the missing normalization in the false replacement.

### A positive expansion with a global denominator is weaker

The exact simultaneous spin reduction also gives
\[
V_{B^\lambda}(u)-V_B(u)=
\frac{\displaystyle
\sum_{\varnothing\ne I}q_I
\operatorname{Cov}_B(M_u^2,\sigma_{\partial I})}
{\displaystyle
D_B},\qquad
D_B=\sum_I q_I E_B\sigma_{\partial I}
=E_B\prod_i(1+q_i\sigma_{b_i}\sigma_{c_i}),
\tag{PC28}
\]
where \(q_I=\prod_{i\in I}q_i\), and \(\partial I\) retains endpoint
parities, including all coincidences. Every covariance in the numerator
is nonnegative by GKS and the nonnegative coefficient expansion of
\(M_u^2\). Keeping singleton \(I\)'s gives a valid bound with denominator
\(D_B\).

It is usually too costly to replace all higher numerator terms by zero
while retaining this global denominator. For \(k\) independent surviving
dimers of base correlation \(g>0\), each receiving one channel of
transmission \(q>0\), one has \(D_B=(1+qg)^k\), while the actual
variance gain for source one on every dimer is
\(2kq(1-g^2)/(1+qg)\). The singleton-only numerator bound instead
gives \(2kq(1-g^2)/(1+qg)^k\).
PC4--PC7 avoid that artificial exponential loss. Their remaining
saturation is attached only to actual complement cluster pairs.

The earlier CR21 finite-strength Taylor failure, CR22 non-PSD deletion
difference, and DG27 predictor subtraction remain in force. None has
been repaired by changing the name of the response score.

## 7. Source and continuation record

The repository AGENTS and this unit's ENTRY, complete problem and input
README were read in full. AGENTS2 was not read. The complete
[complement-response](complement-response.md) and
[deletion-geometry](deletion-geometry.md) manuscripts were read. The
actual edge-coupling and cumulant convention in
[magnetic-amplitude](magnetic-amplitude.md), including the local
thermal bound and its scope, was read together with its recorded
failures. The finite FK construction in
[boundary-scale](boundary-scale.md), Section 2 through its exact
Edwards--Sokal derivation, was reread for the joint heat-bath proof.
PC8--PC11 and the many-channel extension are proved here, rather than
imported from a source summary.
The exact-model input paragraph of magnetic-scale Section 2 and the
opening source/constant discussion of its existing independent review
were read for the already reviewed implication \(\chi_n\to\infty\).
This is reuse of a frozen input, not a new review of its primary proof.

The preserved local ancestors have Git blobs:

| Manuscript | Git blob | Use here |
| --- | --- | --- |
| complement-response | e2b41cef0960af10d93c5560c8de8d2f83509f8d | CR1 two-point occupation, CR15--16 far response, CR19--22 single-channel comparison and obstruction |
| deletion-geometry | 6588e76bc55a0061e3d1ac96c1085ee57b11a698 | Original \(Q\), occupation switching, variance scale, exact deletion and source-erasure identity |
| magnetic-amplitude | c65abcbe3b924c56fd3aaf15108b8d6e78120d76 | Actual coupling/field convention; no forest matrix theorem is applied to cubic graphs |
| boundary-scale | 8b43886278ba9d2129945e87e7a6e660b38796e9 | Finite free FK representation and complete edge heat-bath argument |

One new peer manuscript was read completely at the stated remote
checkpoint:
[Ising 3.3.5, finite-strength-deletion-energy](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/finite-strength-deletion-energy.md),
blob 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f. Its original current
law is the same type of sourced-plus-vacuum law, but its observed
quantity is an actual Gaussian-noise output likelihood, with pure
Gaussian noise at deleted observed coordinates. Its weighted
quadratic statistic gives a likelihood lower bound and a one-sided
cubic upper bound on posterior-minus-linear prediction. The full
Gaussian source, observation operator norm and output law are distinct
from PC1 and PC20. Neither its higher current identities nor its
all-real output construction is a premise of this manuscript. Its
review and earlier proof ancestors were not newly audited here. The
proposed Ising 3.3.6 thermal-forest manuscript was not needed or adopted.

A bounded literature check located the author-hosted
[Grimmett random-cluster book](https://www.statslab.cam.ac.uk/~grg1000/books/rcm1-1.pdf)
and [Chayes--Machta--Redner's graphical representation paper](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf).
The book PDF fetch failed with a 502 response. The latter PDF's
introductory discussion of zero-field and field cluster weights was
read in extracted text; its display equations were incompletely
extracted, and its duplicated red/blue theorem was not adopted.
No new external theorem is a premise of PC1--PC28: the precise
Edwards--Sokal weight and joint domination used here are derived above
from finite edge weights, with the already reviewed own-unit GKS
and current-switching inputs explicitly identified. No literature-wide
novelty or priority claim is made.

No executable mathematical checker was needed for this batch. The
joint coupling, fixed local surgery and rational counterexample are
finite analytic arguments. Metadata hashing is not mathematical
verification, and no old checker was rerun without a new issue.

The useful next input is quantitative mass on **different** fresh
complement clusters at these many original-current contacts, or a
positive actual tilted forest score. The ready-channel count PC14
does not supply this. The original fixed pure-power normalization,
whole real-mesh law and all Schwartz moments, positive non-Gaussian
amplitude, OS and clustering, smooth separated kernels, and full
finite-admissible Möbius covariance remain unresolved.

This author manuscript awaits the designated nonauthor proof review.
