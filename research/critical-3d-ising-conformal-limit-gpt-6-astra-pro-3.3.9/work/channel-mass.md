# Spatially separated usable contacts and their actual cluster-mass response

Unit **Ising 3.3.9**, batch 07. Date: 2026-10-09 UTC.
Author branch: `complement_mass`. Read-only repository checkpoint:
`c70b75741b7c07cd559acbfcfb434bf24c40c240`.

## Result and limits

The usable singleton contacts from [contact-response.md](contact-response.md)
can be retained inside the positive support of any fixed compact source.
They have a nondegenerate source-weighted occupation measure under the
**unchanged original** sourced-plus-vacuum current law. Three consequences
are proved here, uniformly over every sufficiently large real source scale
and every prescribed deep finite free outer graph.

* At an arbitrary integer distance scale \(1\le r\le\lceil N\rceil\), a
  positive-probability configuration has at least
  \(c_f\chi_{\lceil N\rceil}/\chi_r\) mutually separated usable contacts.
  A simultaneous statement for all these \(r\)'s has an explicit squared
  logarithm cost.
* The usable contact subset has positive-probability capacity lower bounds
  \(c_f\chi_{\lceil N\rceil}/B_N^f\) for the original finite two-point
  kernel, and \(c_f\chi_{\lceil N\rceil}^2/(N^3B_N^f)\) for its
  normalized source-potential kernel. Here \(B_N^f\) is a specified
  original-state bubble, not a deleted-domain bubble.
* The sum of the **full-graph** source-potential products offered at these
  contacts has first and second moments of orders \(\chi_n^3\) and
  \(\chi_n^6\). An exact finite cluster exploration then separates that
  paid scale from the still unpaid response in the actual complement.

The capacity argument uses the established occupation-measure/Rayleigh
method. The full-component version in Ising 3.3.5 is credited in Section 7.
The new object here is the smaller subset satisfying **both surviving
endpoint constraints**, and the scope is arbitrary fixed compact source,
all large real scales and uniform genuine finite outer graphs. A capacity
lower bound for the complete component would not by monotonicity give a
lower bound for this subset.

A source-weighted multiplicity identity gives a two-moment sufficient
condition for the actual merger amplitude. Neither its mass-retention
input nor its multiplicity bound is proved. A finite induced cubic graph
shows why positive source potentials at both endpoints do not supply
distinct-cluster mass: the failure persists with fixed finite couplings
and arbitrarily small positive endpoint source weights.

No positive original critical fourth-cumulant amplitude, uniformly bounded
normalized Lee--Yang zero, fixed pure-power normalization, or complete
conformal limit is claimed.

## 1. Fixed original law and inherited inputs

Let \(H\) be a genuine finite free induced subgraph of the original
nearest-neighbor cubic Ising model. Every retained nearest-neighbor edge
has coupling \(\beta_c\), and no enhanced or additional coupling is
present in this original graph. Fix a nonzero \(f\ge0\) in
\(C_c^\infty(\mathbb R^3)\), choose \(s\ge1\) with
\(\operatorname{supp}f\subset[-s,s]^3\), and put
\[
w_x=f(x/N),\qquad n=\lceil N\rceil,\qquad
F_x=\sum_yG_H(x,y)w_y,\qquad V=w^TG_Hw,\qquad W=\sum_xw_x.
\tag{CM1}
\]
Assume that \(H\) contains \(\Lambda_{\lceil L_fN\rceil}\), with the
fixed \(L_f\) large enough for DG11 and the local cubes of PC8. This is a
condition on a fixed-ratio deep box, not an outer threshold subsequently
chosen depending on a random component.

The original law \(Q=Q_{N,H}\) samples ordered marks with weights
\(w_aw_bG_H(a,b)/V\), then independent currents with sources
\(a\triangle b\) and \(\varnothing\). The set \(K\) is the complete
component of the retained first mark in their union. Repeated marks remain
physical marks even when their parity source cancels.

Write
\[
\chi_r=\sum_{|z|_\infty\le r}G_\infty(z),\quad r\in\mathbb N,
\qquad
B_N^f=\sum_{|z|_\infty\le\lceil2sN\rceil}G_\infty(z)^2.
\tag{CM2}
\]
All these functions use exactly the prescribed critical infinite free
state. The previously reviewed DG9--11, PC12 and CR1 give
\[
V\asymp_f N^3\chi_n,\quad W\asymp_f N^3,\quad
\max_{z\in\Lambda_{\lceil(s+1)N\rceil}}F_z\le C_f\chi_n,
\quad \chi_n\longrightarrow\infty,
\tag{CM3}
\]
\[
Q(z,t\in K)\le\frac{2G_H(z,t)F_zF_t}{V}.
\tag{CM4}
\]
Also \(G_H(z,t)\le G_\infty(z-t)\), and the reviewed sliding estimate
implies the fixed-ratio bound \(\chi_{2r}\le C\chi_r\) for integers
\(r\ge1\). No assumed critical exponent enters the new proof.

The contact set used throughout is
\[
\mathcal C=\{z:w_z>0,\ z\in K,\ z-e_1\notin K,\ z+e_1\notin K\}.
\tag{CM5}
\]
For each \(z\in\mathcal C\), its two surviving endpoints are
\(b_z=z-e_1\) and \(c_z=z+e_1\). PC8--11 gives, with fixed
\(b_f=2\|f\|_\infty\) and \(c_\beta>0\),
\[
Q(z\in\mathcal C)\ge
\frac{c_\beta}{V}(F_z-b_f)_+^2,\qquad w_z>0.
\tag{CM6}
\]
The local proof closes both currents on the edges incident to the two
neighboring holes. It includes the retained-mark diagonal cases. This
lower bound, rather than a monotonicity assertion about subsets of \(K\),
is what supplies mass on \(\mathcal C\).

Every contact is a valid internally disjoint singleton channel with the
same transmission
\[
q=\tanh^2\beta_c\in(0,1).
\tag{CM7}
\]
Different contacts can share surviving endpoints. All later multiplicities
are measured only after sampling the actual complement FK partition.

## 2. A contact occupation measure and a paid potential scale

Define the finite positive measure
\[
\mu_K(z)=\frac{w_z}{\chi_n}\mathbf1_{\{z\in\mathcal C\}},
\qquad m_K=\sum_z\mu_K(z).
\tag{CM8}
\]
There are constants \(a_f,p_f,C_f>0\), uniform in the stated \(N,H\),
such that
\[
E_Qm_K\asymp_f1,\qquad E_Qm_K^2\le C_f,
\qquad Q(m_K\ge a_f)\ge p_f>0.
\tag{CM9}
\]

Here is the lower-mass argument in full. The elementary inequality
\((x-b)_+^2\ge x^2/2-b^2\), followed by Cauchy--Schwarz with weights
\(w_z\), gives
\[
\begin{aligned}
E_Qm_K
&\ge\frac{c_\beta}{\chi_nV}
       \left(\frac12\sum_zw_zF_z^2-b_f^2W\right)\\
&\ge\frac{c_\beta V}{2\chi_nW}
       -\frac{c_\beta b_f^2W}{\chi_nV}
\ge c_f-C_f\chi_n^{-2}.
\end{aligned}
\tag{CM10}
\]
Thus all sufficiently large real \(N\) have the same positive lower
bound. For the upper moments, the contact measure is bounded by the
complete-component occupation measure. CM4, with
\(F_* =\max_{z:w_z>0}F_z\), gives
\[
E_Qm_K\le F_*/\chi_n,
\qquad
E_Qm_K^2
\le\frac2{\chi_n^2V}
\sum_{z,t}w_zw_tG_H(z,t)F_zF_t
\le2F_*^2/\chi_n^2.
\tag{CM11}
\]
Paley--Zygmund proves CM9. No source reweighting is made in \(Q\);
\(w/\chi_n\) is only a deterministic test measure on its contact set.

For later comparison define the full-graph potential sum
\[
\mathcal O(K)=\sum_{z\in\mathcal C}F_{b_z}F_{c_z}.
\tag{CM12}
\]
Then
\[
\boxed{
E_Q\mathcal O\asymp_f\chi_n^3,\qquad
E_Q\mathcal O^2\asymp_f\chi_n^6,\qquad
Q(\mathcal O\ge c_f\chi_n^3)\ge c_f>0.}
\tag{CM13}
\]
To check the lower bound, put \(t=\tanh\beta_c\). For neighboring
vertices, GKS and the retained single-edge correlation give
\[
G_H(b_z,x)\ge G_H(b_z,z)G_H(z,x)\ge tG_H(z,x).
\]
The reverse comparison with \(z,b_z\) interchanged is also valid. Thus
\(tF_z\le F_{b_z},F_{c_z}\le t^{-1}F_z\). Combining CM6 with the
first inequality yields
\[
E_Q\mathcal O\ge
\frac{c_\beta t^2}{V}
\left(\frac12\sum_{z:w_z>0}F_z^4
      -b_f^2\sum_{z:w_z>0}F_z^2\right).
\tag{CM14}
\]
Hölder applied to \(V=\sum w_zF_z\) gives
\[
\sum_{z:w_z>0}F_z^4
\ge\frac{V^4}{(\sum_zw_z^{4/3})^3}
\ge c_fN^3\chi_n^4.
\]
The second sum in CM14 is at most \(C_fN^3\chi_n^2\), by CM3 and
compact support. This proves the required \(c_f\chi_n^3\) lower
bound once \(\chi_n\) is large. For the upper bounds let
\(T=|\mathcal C|\). The same full-component comparison used in PC14
gives \(E_QT\le C_f\chi_n\) and
\(E_QT^2\le C_f\chi_n^2\). Since
\(\mathcal O\le C_f\chi_n^2T\), both upper bounds in CM13 follow.
Jensen and Paley--Zygmund finish the proof.

CM13 concerns the unchanged full graph. It has not yet replaced these
potentials by potentials, let alone by different-cluster masses, in
\(H\setminus K\).

## 3. Spatial packing of the usable subset

For an integer \(r\ge1\), define its local measure energy
\[
L_r(K)=\sum_{z,t:\ |z-t|_\infty\le2r}\mu_K(z)\mu_K(t).
\]
The diagonal is included. CM4 and CM3 imply, uniformly for the range
needed below,
\[
\boxed{\quad E_QL_r\le C_f\frac{\chi_r}{\chi_n}.\quad}
\tag{CM15}
\]
Indeed the expectation is at most
\[
\frac{2F_*^2}{\chi_n^2V}
\sum_{z,t:\ |z-t|_\infty\le2r}w_zw_tG_H(z,t)
\le\frac{C_fN^3\chi_{2r}}V
\le C_f\frac{\chi_r}{\chi_n}.
\]
Only a fixed-ratio susceptibility comparison is used. In particular this
estimate applies to all integer \(1\le r\le2\lceil N\rceil\).

Let \(\operatorname{Pack}_r(\mathcal C)\) be the largest cardinality
of a subset with mutual \(\ell^\infty\) distances greater than \(r\).
For every finite contact configuration with \(m_K>0\),
\[
\operatorname{Pack}_r(\mathcal C)\ge m_K^2/L_r(K).
\tag{CM16}
\]
Choose a maximal such subset by a fixed greedy order. Every contact is
within distance \(r\) of a selected contact; assign it to one such
contact using fixed tie breaking. Points assigned to the same contact
are at mutual distance at most \(2r\). If the assigned masses are
\(v_1,\ldots,v_\ell\), then
\(m_K^2\le\ell\sum_jv_j^2\le\ell L_r\). Since
\(\ell\le\operatorname{Pack}_r\), CM16 follows. These are actual
contact centers, so their two surviving-endpoint constraints are retained.

Intersect the mass event in CM9 with
\(L_r\le(2C_f/p_f)\chi_r/\chi_n\). Markov bounds the excluded
probability by \(p_f/2\), without an independence assumption. Hence
\[
\boxed{
Q\left(\operatorname{Pack}_r(\mathcal C)
       \ge c_f\frac{\chi_n}{\chi_r}\right)\ge p_f/2,
\qquad 1\le r\le n.}
\tag{CM17}
\]
The constants are independent of \(r,N,H\). Thus any deterministic
choice \(r=r_N\) in this range has the same probability bound, with no
logarithmic cost. CM17 alone is not a simultaneous event for all \(r\).

A simultaneous version can be stated explicitly. Apply CM15 at
\(r_j=2^j\), \(0\le j\le\lceil\log_2n\rceil\), giving the
\(j\)-th failure a Markov budget proportional to
\(p_f(j+1)^{-2}\), whose total is at most \(p_f/2\). On the remaining
mass event, which has probability at least \(p_f/2\), all corresponding
energies are at most
\(C_f(j+1)^2\chi_{2^j}/\chi_n\). For arbitrary \(1\le r\le n\)
round upward to \(2^j<2r\), use \(L_r\le L_{2^j}\) and
\(\chi_{2^j}\le C\chi_r\). This proves
\[
\boxed{
Q\left\{\forall r\in\{1,\ldots,n\}:
\operatorname{Pack}_r(\mathcal C)\ge
\frac{c_f\chi_n}{\chi_r[1+\log(2+r)]^2}\right\}
\ge p_f/2.}
\tag{CM18}
\]
This particular simultaneous bound does not remove its logarithm. No
dimension of an unconstructed continuum contact set is inferred.

## 4. Two explicit capacities, with their original kernels

For a nonempty finite set \(A\) in the positive source support define
\[
\operatorname{Cap}_{G_H}(A)=
\left[\inf_{\nu\in\mathcal P(A)}
       \sum_{z,t}\nu_z\nu_tG_H(z,t)\right]^{-1},
\]
\[
\mathcal K_H^F(z,t)=\frac{VG_H(z,t)}{F_zF_t},\qquad
\operatorname{Cap}_{H,w}^F(A)=
\left[\inf_{\nu\in\mathcal P(A)}
       \sum_{z,t}\nu_z\nu_t\mathcal K_H^F(z,t)\right]^{-1}.
\tag{CM19}
\]
Both capacities of the empty set are zero. The original finite covariance
is positive definite, all \(F_z\)'s in this region are positive, and the
diagonal terms are retained. Each variational denominator is positive on
the finite probability simplex. No continuum/Riesz/random-walk capacity
equivalence is being invoked.

The contact measure from CM8 has energy bounds
\[
E_Q\sum_{z,t}\mu_K(z)\mu_K(t)G_H(z,t)
\le C_f B_N^f/\chi_n,
\tag{CM20}
\]
\[
E_Q\sum_{z,t}\mu_K(z)\mu_K(t)\mathcal K_H^F(z,t)
\le\frac2{\chi_n^2}\sum_{z,t}w_zw_tG_H(z,t)^2
\le C_fN^3B_N^f/\chi_n^2.
\tag{CM21}
\]
For CM20, substitute CM4, bound \(F_zF_t\le F_*^2\), and use
\(\sum_{z,t}w_zw_tG_H(z,t)^2\le C_fN^3B_N^f\), followed by
CM3. For CM21, the factors \(F_zF_t\) and \(V\) cancel exactly
against the kernel. The remaining bubble is the ordinary original-state
one in CM2; no translation invariance or MMS statement is applied to the
random complement.

Assign at most \(p_f/4\) of Markov failure probability to each of CM20
and CM21, and intersect with \(m_K\ge a_f\). On an event of probability
at least \(p_f/2\), insert the single probability measure
\(\nu=\mu_K/m_K\) in both variational problems. It gives simultaneously
\[
\boxed{
\operatorname{Cap}_{G_H}(\mathcal C)\ge c_f\chi_n/B_N^f,
\qquad
\operatorname{Cap}_{H,w}^F(\mathcal C)
 \ge c_f\frac{\chi_n^2}{N^3B_N^f}.}
\tag{CM22}
\]
This is a positive-probability statement under the original \(Q_{N,H}\).
Its constants remain uniform in the same deep finite outer graphs.

For clarity, the second capacity has the finite Rayleigh interpretation
\[
\operatorname{Cap}_{H,w}^F(A)=
\sup_{\substack{b_z\ge0,\ \operatorname{supp}b\subset A\\b\ne0}}
\frac{(\sum_zb_zF_z)^2}{V\sum_{z,t}b_zb_tG_H(z,t)}
\le\frac{\operatorname{Var}_H(E_H[M_w\mid\sigma_A])}{V}\le1.
\tag{CM23}
\]
The equality follows by substituting
\(\nu_z=b_zF_z/(\sum_tb_tF_t)\). The inequality uses the optimality
of the conditional expectation among squared-error predictors, or its
finite covariance Cauchy--Schwarz form. For random \(A\), this is
interpreted after fixing \(A\) and drawing a fresh spin sample in the
original \(H\).

This is prediction in the full graph, not free-deletion energy. DG26--27
keeps the nonnegative conditional-variance subtraction between those
quantities. CM22 cannot reverse that subtraction and does not prove that
the complement response is positive. No infinite current/FK record
passage is asserted here: the finite estimates are uniform, and any later
spin-moment application must retain its already justified outer-limit
order.

## 5. Actual different-cluster mass and its multiplicities

Now fix a realized original \(K\). Set \(B=H\setminus K\), retain the
source \(u=w\mathbf1_{K^c}\), and use **fresh randomness conditional on
\(K\)** to sample ordinary free FK \(\eta\sim\phi_B\). Let \(C(x)\)
be its cluster containing \(x\), including singletons, and
\(m_C=\sum_{x\in C}u_x\). All quantities below refer to this actual
complement. The joint law of \(K,\eta\) is not a product law.

### An exact exploration bound

On any deterministic finite free ferromagnetic graph \(B\), for
nonnegative source \(u\) and two distinct vertices \(b,c\),
\[
\boxed{
E_{\phi_B}\left[m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}\right]
\le F_{B,b}(u)F_{B,c}(u).}
\tag{CM24}
\]
To prove it, reveal the full cluster \(A=C(b)\). Given its exact vertex
set and any of its internal edge details, all crossing edges are closed;
the unrevealed graph has exactly the free FK law on \(B\setminus A\).
This follows directly by factoring its finite FK weight, with the one
cluster containing \(b\) contributing a constant. Consequently
\[
E_{\phi_B}\left[m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}\right]
=E_{\phi_B}\left[m_A\mathbf1_{\{c\notin A\}}
                    F_{B\setminus A,c}(u)\right].
\tag{CM25}
\]
Free-domain monotonicity bounds the last potential by \(F_{B,c}(u)\).
Finally \(E_{\phi_B}m_A=F_{B,b}(u)\). This proves CM24, including
disconnected graphs and zero source on some components. It uses no FKG
claim for a current law and no independence between different FK clusters.
The upper direction is essential; Section 6 shows a failure of a uniform
positive lower direction.

For an unordered pair of distinct complement clusters set
\[
n_{CD}=\#\{z\in\mathcal C:
              \{C(b_z),C(c_z)\}=\{C,D\}\}.
\]
Discard pairs with \(n_{CD}=0\). Define the nonnegative finite variables
\[
\mathcal A(K,\eta)=\sum_{\{C,D\}}m_Cm_Dn_{CD},\qquad
\mathcal B(K,\eta)=\sum_{\{C,D\}}m_Cm_Dn_{CD}^2,
\]
\[
\mathcal S(K,\eta)=
\sum_{\{C,D\}}m_Cm_D[1-(1-q)^{n_{CD}}].
\tag{CM26}
\]
Thus the PC16 direct-connection score is
\(\mathfrak M_H(K;u)=2E_{\phi_B}\mathcal S/V\).
The first quantity sums actual endpoint cluster-mass products with all
parallel labels. The second records their source-product-weighted pair
multiplicity. Both use the same conditional complement sample.

Write bars for expectation under the full joint law \(Q(dK)\phi_{B_K}(d\eta)\).
CM24 and free-domain monotonicity imply
\[
0\le\overline{\mathcal A}\le E_Q\mathcal O\asymp_f\chi_n^3,
\qquad \overline{\mathcal B}\ge\overline{\mathcal A}.
\tag{CM27}
\]
This is where the paid potential scale CM13 meets the actual mass
experiment; it is presently an upper comparison.

There is a useful exact lower interface needing only these two moments:
\[
\boxed{
\frac{2q}{V}\,
\frac{\overline{\mathcal A}^{\,2}}
     {(1-q)\overline{\mathcal A}+q\overline{\mathcal B}}
\le E_Q\mathfrak M_H(K;u)
\le\frac{2q}{V}\overline{\mathcal A}.}
\tag{CM28}
\]
All-zero numerator and denominator are interpreted as zero. For the
lower inequality, the probability that at least one of \(n\) independent
Bernoulli \(q\) variables equals one is at least
\[
\frac{(nq)^2}{nq(1-q)+n^2q^2}
=\frac{nq}{1-q+nq}.
\]
This is Cauchy--Schwarz applied to their sum and its nonzero event; it
includes \(n=1\) with equality. Weighted Cauchy--Schwarz, first over
the finite cluster-pair set and then over \((K,\eta)\), or over their
single combined finite measure, gives
\[
\overline{\mathcal S}
\ge q\,
\frac{\overline{\mathcal A}^{\,2}}
     {(1-q)\overline{\mathcal A}+q\overline{\mathcal B}}.
\]
The upper bound uses \(1-(1-q)^n\le nq\). No unattenuated summation
of gains or replacement of a random denominator by its mean is made.

When \(\overline{\mathcal A}>0\), define the dimensionless quantities
\[
\varepsilon_{N,H}=
\frac{\overline{\mathcal A}}{E_Q\mathcal O}\in(0,1],
\qquad
D_{N,H}=\frac{\overline{\mathcal B}}
                 {\overline{\mathcal A}}\ge1.
\tag{CM29}
\]
They isolate two distinct costs: the surviving different-cluster source
mass relative to the original potential sum, and its average multiplicity.
CM3, CM13 and CM28 give constants depending only on the fixed source and
model such that
\[
\boxed{
c_f\frac{\chi_n^2}{N^3}
        \frac{\varepsilon_{N,H}}{D_{N,H}}
\le E_Q\mathfrak M_H(K;u)
\le C_f\frac{\chi_n^2}{N^3}\varepsilon_{N,H}.}
\tag{CM30}
\]
If \(\overline{\mathcal A}=0\), the merger score is zero; the displayed
lower term is then defined as zero without assigning a spurious value to
the ratio defining \(D\).

For example, it would suffice to prove a positive lower limit of
\(\chi_n^2\varepsilon_{N,H}/(N^3D_{N,H})\), with the prescribed
outer-then-scale limit order. PC17 would then yield a positive original
fourth deficit. No estimate of this kind is proved here.

There is also a limited obstruction: along any scale family with
\(\chi_n=o(N^{3/2})\), the **direct-connection** score tends to zero
uniformly in the specified outer graphs, by the upper half of CM30.
This does not prove Gaussianity, does not bound the complete covariance
response from above, and does not bound the stronger all-multistep score
PC6 from above. It specifies the resolution of this particular direct
channel certificate. No such susceptibility regime is asserted for the
original critical model.

## 6. Finite calibration: retained potentials can carry no different-cluster mass

The following example addresses CM24's direction and is separate from the
previous parallel-channel and magnetic-tilt calibrations. It needs no
numerical checker.

Take the induced six-vertex cubic graph with vertices
\[
a=(0,0,0),\quad b=(-1,0,0),\quad c=(1,0,0),\quad
d=(-1,1,0),\quad s=(0,1,0),\quad e=(1,1,0),
\]
and give every retained nearest-neighbor edge the same finite coupling
\(J>0\), in particular permitting \(J=\beta_c\). Delete the
deterministic set \(\{a\}\). The **actual** surviving graph is the
five-site path \(b-d-s-e-c\). The two axis crossings at \(a\) are an
admissible singleton channel. The induced original graph also contains
the edge \(a-s\); deleting it in the PC comparator is allowed and is
not confused with the actual complement.

Use source \(u_s=1\), \(u_b=u_c=\epsilon\ge0\), and
\(u_d=u_e=0\). Put \(t=\tanh J\), \(g=t^2\). On a finite free
forest, FK edges are independent with opening probabilities \(t\),
as follows directly by the cluster-count factor in the finite FK weight.
The two source-free length-two branches therefore connect their marked
ends independently with probability \(g\). The possible partition of
the three source vertices is the same as for a three-site path of
coupling \(\operatorname{atanh}g\). Hence
\[
F_{B,b}(u)=F_{B,c}(u)=g+\epsilon(1+g^2),
\]
\[
\begin{aligned}
E_{\phi_B}[m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}]
&=(1-g)^2\epsilon^2
  +2g(1-g)\epsilon(1+\epsilon)\\
&=2g(1-g)\epsilon+(1-g^2)\epsilon^2.
\end{aligned}
\tag{CM31}
\]
The first term of the first line corresponds to both branches failing to
connect the middle source; the two one-open-branch cases give the second
term. Both open branches put the endpoints in the same cluster and
contribute zero. Partial openings along the source-free branches carry no
additional mass and do not change this computation.

As \(\epsilon\downarrow0\), the potential product tends to
\(g^2>0\), while the different-cluster mass product tends to zero.
At \(\epsilon=0\) exactly one FK cluster can have positive source
mass, so every different-cluster merger score is zero. The source random
variable is then a single spin, whose variance cannot be changed by any
added zero-field coupling. Thus no positive constant depending only on
these finite couplings and degree can reverse CM24 uniformly over
nonnegative sources, even with strictly positive source at both contact
endpoints when \(\epsilon>0\).

This is a deterministic deleted-set diagnostic. It is not a counterexample
to a statement averaged under the growing-source original \(Q\), and
\(\{a\}\) has not been represented as a typical component in that law.
It shows specifically why controlling the loss of endpoint potentials,
even if that becomes possible, would still leave a genuine
different-cluster source-mass question.

## 7. Sources, checks, and continuation

The repository AGENTS and this unit's ENTRY, complete problem and input
README were read in full; AGENTS2 was not read. The complete PC manuscript
and its nonauthor review were read. The finite law, one/two-point
occupation, source scale and actual-deletion split in CR Sections 1--3
and DG Sections 1--6 were read for their stated uses; DG Section 7 was
read for the predictor/deletion subtraction. The existing
magnetic-scale exact-model input was checked for its \(\chi_n\to\infty\)
consequence. These are reuse of already reviewed source inputs, not new
independent reviews of all primary ancestors.

| Preserved own source | Git blob | Use here |
| --- | --- | --- |
| `contact-response.md` | `8add85cbd4e4e02822290c9968a331b2e09fa3ec` | PC8--15 contact lower probability and channel realization; PC16--17 actual merger score and its fourth-deficit implication |
| `complement-response.md` | `e2b41cef0960af10d93c5560c8de8d2f83509f8d` | CR1 two-point upper occupation and its finite scope |
| `deletion-geometry.md` | `6588e76bc55a0061e3d1ac96c1085ee57b11a698` | Original Q, DG9--11 all-real deep-box variance/potential estimates, and source/deletion distinction |

Two peer manuscripts were read completely at the displayed batch-07
checkpoint:

* [Ising 3.3.5, original-component-riesz-capacity](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md),
  blob `f69e616b5f9132d285a33df8bd3cc67958c647dd`. RC3--21 already uses
  occupation-measure energy, a positive mass event, Markov and a Rayleigh
  capacity. Its full-component source is Gaussian and its stated Riesz
  power conclusions use a selected SQ list; its fixed-source complete
  record passage uses explicitly cited finiteness ancestors. None of those
  unreviewed ancestors or SQ power inputs is adopted here. The general
  trial-measure mechanism and the source-potential cancellation are
  credited to that existing route. CM10 supplies the separate lower
  estimate needed for the usable contact subset; CM15--22 reconstruct all
  estimates with the current compact-source, all-real, uniform finite
  hypotheses. The peer's nonauthor review was identified but not read, so
  it is not counted as an additional review here.
* [Ising 3.3.8, pivotal-mass-response-batch-05](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pivotal-mass-response-batch-05.md),
  blob `d706856573b35920b91fa4e5f3200029b7fc634e`. Its PM1--30 concerns
  actual boundary-conditioned spin and hidden-FK covariance, including
  mixed boundary signs and carefully separately annealed inverse
  matrices. The precision/resolvent formulas give upper bounds on hidden
  covariance. They do not give a lower bound on CM26 in the original-Q
  random complement. No result or unchecked ancestor from that manuscript
  is a premise here.

The newly applied ingredients after the frozen own inputs are finite
Hölder/Cauchy--Schwarz, Paley--Zygmund, Markov, the explicit free-FK
cluster factorization CM25, and the analytic six-site calibration CM31.
No critical simulation, exponent fit, old mathematical checker, or
numerical nearest-neighbor correlation was used. The new theorem remains
subject to its designated nonauthor proof review.

For continuation, CM17--22 pay spatial dispersion of usable contacts and
CM13 pays the full-graph potential scale. CM29--30 leave a quantitative
joint target involving actual source mass on different complement
clusters and its pair multiplicity. These costs are not controlled by
spatial separation alone: one large complement FK cluster can meet many
distant contacts, and CM31 separates potential retention from distinct
mass. The full multi-step score PC6 may also deserve separate estimates;
CM30's upper bound was deliberately limited to the direct score.

The original fixed pure-power normalization, all-real-mesh field law and
all Schwartz mixed moments, positive non-Gaussian amplitude, complete OS
and clustering, smooth separated kernels, and finite-admissible Möbius
covariance remain open.
