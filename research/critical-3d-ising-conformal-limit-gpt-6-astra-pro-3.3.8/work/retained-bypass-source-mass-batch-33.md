# Retained bypasses pay a complete two-cluster source response

Unit **Ising 3.3.8**, batch **33**. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Complete nonauthor review is pending.
The original non-Gaussian conformal-limit problem remains open.

**Result.** A fixed retained path of length \(\ell\) pays a lower
bound on the covariance of the complete retained source square with
a cluster-parity event. The bound contains the product of two actual
retained-cluster source masses. No source endpoint is isolated or
required to carry its own positive point weight. For one deleted
edge, it makes the outside FK response a fixed fraction of the
complete Ising variance loss.

For several deleted edges, the valid sum uses one fixed retained
target and the actual intermediate laws and block normalizers.
It also covers parity sets with more than two marks when the current
configuration has exactly two odd marked clusters. All these bounds
can be averaged under the unchanged original history law, including
for test sources restricted outside MB32's growing history buffer.
No positive macroscopic average is proved. A finite series example
shows why the single-edge loss comparison cannot simply be asserted
for all deleted edges together.

## 1. Graphs, targets and the constants

Begin on a finite free graph, allowing parallel edge copies, with
the same coupling \(\beta>0\) on each edge. The cubic application
uses its ordinary nearest-neighbor edge set. All vertices survive
edge deletion. Write
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t},
 \qquad a_\beta=\min\{t,1-p\},\qquad
 c_\ell=t(1-p)a_\beta^{\,2\ell-2}\quad(\ell\ge1).
 \tag{BP1}
\]
These constants are positive, with no temperature threshold.

Fix edge sets \(H\subseteq J\), and a nonnegative source \(w\).
Let \(\varphi_J\) be the actual free \(q=2\) FK law on \(J\).
For its configuration \(\omega\), connections carrying a superscript
\(H\) use only \(\omega\cap H\), even when \(J\) contains other edges.
Set
\[
 M_H(u)=\sum_xw_x1_{\{x\leftrightarrow u\ {\rm in}\ H\}},
 \qquad
 S^H(w)=\sum_{x,y}w_xw_y1_{\{x\leftrightarrow y\ {\rm in}\ H\}}.
 \tag{BP2}
\]
Thus \(S^H\) is increasing in the \(J\)-edge bits and ignores
\(J\setminus H\). If \(W=\sum_xw_x\), then \(M_H\le W\) and
\(0\le S^H\le W^2\). Zero weights and the zero source are allowed.

For a finite even vertex set \(A\), let \(I_A^J\) indicate that
every \(J\)-open cluster contains an even number of vertices of \(A\).
It is increasing, since merging clusters preserves the condition
once it holds. In particular
\[
 I_\varnothing^J=1,\qquad
 I_{\{u,v\}}^J=1_{\{u\leftrightarrow v\ {\rm in}\ J\}}
 \quad(u\ne v).
 \tag{BP3}
\]
For distinct vertices \(u,v\), define
\[
 \begin{split}
 \mathcal O_A^J&=\{C\in\mathcal C_J:|C\cap A|\text{ is odd}\},\\
 \Xi_{A;u,v}^J
 &=1_{\{\mathcal O_A^J=\{C_J(u),C_J(v)\},\
                                      C_J(u)\ne C_J(v)\}}.
 \end{split}
 \tag{BP4}
\]
The vertices \(u,v\) need not themselves belong to \(A\). The event
requires their two clusters to have odd parity and every other
cluster to have even parity. It is not an increasing event.
For \(A=\varnothing\) it is zero; for \(A=\{u,v\}\) it is exactly
the indicator that \(u,v\) are disconnected in \(J\).

Here is the principal finite inequality. If a fixed simple path
\(P\subseteq H\) joins \(u\) to \(v\) and has \(\ell\) edges, then
\[
 \boxed{\quad
 \operatorname{Cov}_{\varphi_J}(S^H(w),I_A^J)
 \ge c_\ell E_{\varphi_J}
       [M_H(u)M_H(v)\Xi_{A;u,v}^J].
 \quad}
 \tag{BP5}
\]
The law on the right is \(\varphi_J\); its masses nevertheless use
the fixed graph \(H\). They have not been replaced by independent
fields, by a fresh \(H\) law, or by masses after a leaf isolation.
The path and its endpoints are chosen before this FK sample.

## 2. Quantitative association on the finite path cube

We first pay a finite probability bound that will apply after all
edges outside \(P\) have been fixed.

A fixed-edge-pattern conditional FK law is again FK, with closed
edges deleted and open edges contracted. Its full single-edge open
probability is \(t\) or \(p\), including probability \(p\) for a
quotient loop. Mixtures over unconditioned bits preserve the bounds
\([t,p]\). Thus prescribing any \(k\) other bits, also conditional
on a selected bit, has probability at least \(a_\beta^k\).

Such laws are associated. Increasing a fixed boundary pattern
stochastically increases the remaining bits: the two single-edge
probabilities are increasing under boundary coarsening and under
additional open edges. A common-uniform finite heat-bath coupling,
followed to equilibrium, proves the comparison. Consequently the
conditional expectations of increasing observables are increasing
functions of an observed edge pattern. These are the conditional
FK facts used in AG25 and LP29; the argument does not invoke FKG
for a mixed-sign spin-conditioned bond law.

Let \(f,g\) be increasing Boolean functions of \(m\ge1\) FK edge bits.
Suppose they both depend essentially on one edge \(e\), possibly
in different configurations of the other \(m-1\) bits: changing
that bit from zero to one changes each function from zero to one
in its own such configuration. Then
\[
 \operatorname{Cov}(f,g)\ge
               t(1-p)a_\beta^{\,2m-2}=c_m .
 \tag{BP6}
\]
To prove this, put \(r=P(\omega_e=1)\in[t,p]\). Conditional
association gives
\[
 \operatorname{Cov}(f,g)\ge
 r(1-r)\big(E[f\mid1]-E[f\mid0]\big)
          \big(E[g\mid1]-E[g\mid0]\big).
 \tag{BP7}
\]
The omitted term is \(E[\operatorname{Cov}(f,g\mid\omega_e)]\)
and is nonnegative. Stochastic order of the other bits gives
\[
 \begin{split}
 E[f\mid1]-E[f\mid0]
 &\ge E[f(1,\omega_{\ne e})-f(0,\omega_{\ne e})
                       \mid\omega_e=0]\\
 &\ge a_\beta^{\,m-1}.
 \end{split}
 \tag{BP8}
\]
The last step prescribes one configuration where \(e\) is essential
for \(f\). It has that lower probability under the actual conditional
law. The same argument uses a possibly different configuration for
\(g\). Since \(r(1-r)\ge t(1-p)\), BP7 proves BP6.
Requiring the two pivotal configurations to coincide would be an
unjustified stronger assertion and is not part of this proof.

We also need an elementary Boolean observation. On any subcube,
suppose increasing Boolean \(f,g\) satisfy \(f\le g\), take value
zero together at its bottom, and take value one together at its
top. Then their sets of essential coordinates intersect.
Otherwise, choose the coordinates essential for \(f\) from a state
where \(f=1\), and those essential for \(g\) from a state where
\(g=0\). The disjoint choices extend to one state of the subcube.
An inessential coordinate can be changed without changing the
function, so the resulting state would have \(f=1,g=0\), a
contradiction. An edge essential on the subcube is essential on
the full cube too.

## 3. A cross-cluster witness proves the covariance bound

Fix source indices \(x,y\) and put
\[
 f=1_{\{x\leftrightarrow y\ {\rm in}\ H\}},\quad
 g=I_A^J,\quad
 E_{x,y}=\{x\leftrightarrow u\ {\rm in}\ H,\
          y\leftrightarrow v\ {\rm in}\ H,\
          \Xi_{A;u,v}^J=1\}.
 \tag{BP9}
\]
Condition on the entire configuration outside the fixed path \(P\).
If \(E_{x,y}\) is possible on its remaining finite cube, choose one
witness \(\eta\). Retain all \(P\) bits already open in \(\eta\);
only its closed \(P\) bits are now free to increase. The two anchor
connections \(x\leftrightarrow u\), \(y\leftrightarrow v\) in \(H\)
survive throughout this subcube.

Initially the only odd \(A\)-clusters in \(J\) are its distinct
clusters containing \(u,v\). Every later cluster is a union of
these initial clusters. Therefore, throughout the subcube,
\[
 I_A^J=1
 \quad\Longleftrightarrow\quad
 \text{those two initial odd clusters have merged}.
 \tag{BP10}
\]
An \(H\)-connection from \(x\) to \(y\), together with the surviving
anchors and \(H\subseteq J\), forces this merger. Thus \(f\le g\)
there. At the bottom \(f=g=0\). At the top all of \(P\) is open,
so \(u,v\), and hence \(x,y\), are connected through \(H\);
both functions are one. The Boolean observation gives a common
essential path edge. BP6 on the full \(\ell\)-bit conditional FK
cube proves
\[
 \operatorname{Cov}(f,g\mid\omega_{J\setminus P})
 \ge c_\ell\,P(E_{x,y}\mid\omega_{J\setminus P}).
 \tag{BP11}
\]
Indeed, if the event is possible the covariance is at least
\(c_\ell\) and its probability is at most one. If it is impossible,
the right side is zero and conditional association gives the bound.
No probability is assigned to the choice of a witness; its separate
essential-edge environments have already been paid in BP8.

The conditional means of \(f,g\) are increasing in the outside
pattern, whose FK marginal is associated. The second term of total
covariance is therefore nonnegative. Averaging BP11 yields
\[
 \operatorname{Cov}_{\varphi_J}(f,g)
                  \ge c_\ell\varphi_J(E_{x,y}).
 \tag{BP12}
\]
Multiply by \(w_xw_y\), sum the ordered pair, and use BP2:
\[
 \sum_{x,y}w_xw_y1_{E_{x,y}}
          =M_H(u)M_H(v)\Xi_{A;u,v}^J.
 \tag{BP13}
\]
This proves BP5.

Every source-index coincidence is covered by this argument.
If \(x=y\), the cross-cluster event is impossible, while \(f=1\)
has zero covariance. If an index equals \(u\) or \(v\), a trivial
anchor is allowed; an anchor crossing the two distinct \(J\)-clusters
makes the event empty. Indices in \(A\) require no modification:
the fixed set \(A\) is not enlarged by inserting source indices.
The case \(A=\varnothing\) has both sides zero.

The restriction to exactly two odd clusters has content. On the
free three-edge tree \(H=J=(a-u-v-b)\), take \(A=\{a,u,v,b\}\)
and source weights one at \(u,v\), zero elsewhere. On a tree,
the cluster count is the number of vertices minus the number of
open edges, so the FK weight factors into Bernoulli \(t\) weights.
Consequently
\[
 I_A=\omega_{au}\omega_{vb},\qquad
 S^H=2+2\omega_{uv},\qquad \operatorname{Cov}(S^H,I_A)=0.
 \tag{BP14}
\]
Yet on the all-closed event, of probability \((1-t)^3>0\), all
four marked clusters are odd, and the two source masses at \(u,v\)
are one. This rejects replacement of BP4 by an unrestricted
four-or-more-odd-cluster event. It is a finite scope example,
not an assertion about the original critical history average.

## 4. One deleted edge: feedback controls the complete loss

Let \(e=\{u,v\}\notin H\), let the full graph be \(H+e\), and
suppose \(P\subseteq H\) is as above. Write
\[
 g_H=\varphi_H(u\leftrightarrow v),\quad
 \alpha_H=E_{\varphi_H}[M_H(u)M_H(v);
                                      u\nleftrightarrow v],\quad
 V_F=E_{\varphi_F}S^F(w).
 \tag{BP15}
\]
The exact one-edge marginal density on \(H\) is
\((1+t1_{\{u\leftrightarrow v\}})/(1+tg_H)\). Consequently
the actual outside response is
\[
 R_e=E_{\varphi_{H+e}}S^H-V_H
       =\frac{t}{1+tg_H}
          \operatorname{Cov}_{\varphi_H}
               (S^H,1_{\{u\leftrightarrow v\}}).
 \tag{BP16}
\]
The actual clipping loss is
\[
 A_e=E_{\varphi_{H+e}}(S^{H+e}-S^H)
                       =\frac{2t}{1+tg_H}\alpha_H .
 \tag{BP17}
\]
For the second identity, conditional on the \(H\)-configuration,
the new edge merges two distinct clusters with probability \(t\),
adding \(2M_H(u)M_H(v)\) to the source square. On their disconnection
event the outside density is \(1/(1+tg_H)\). When the clusters
already coincide the addition is zero.

The full Ising variance loss is \(D_e=V_{H+e}-V_H=A_e+R_e\).
Apply BP5 with \(J=H,A=\{u,v\}\). Keeping the same actual denominator
in BP16--17 gives
\[
 \boxed{\quad
 R_e\ge\frac{c_\ell}{2}A_e,\qquad
 R_e\ge\frac{c_\ell}{2+c_\ell}D_e,\qquad 0\le R_e\le D_e.
 \quad}
 \tag{BP18}
\]
The two retained clusters may carry their mass far from \(e\).
No pointwise lower weight at \(u\) or \(v\) was used. If a path
of length at most \(L\) exists, \(c_L\) can replace \(c_\ell\).
For a cubic single deleted edge any retained plaquette gives
\(\ell=3\); no numerical value of \(\beta_c\) is needed.

## 5. General deleted sets and the actual parity normalizer

Fix a finite deleted set \(K\subseteq E\) and now put \(H=E\setminus K\).
As in AG25 and LP29, the response is
\[
 R_K(w)=E_{\varphi_E}S^H(w)-E_{\varphi_H}S^H(w),
 \qquad 0\le R_K(w)\le V_E(w).
 \tag{BP19}
\]
Choose any ordered partition of \(K\) into nonempty blocks
\(B_1,\ldots,B_m\); an empty \(K\) has an empty partition.
Set \(J_i=H\cup B_1\cup\cdots\cup B_{i-1}\). Throughout, the
target is the same \(S^H\), which ignores every edge of \(K\).

For \(C\subseteq B_i\), let \(\partial C\) be its odd-degree vertex
set. Averaging independent fair \(J_i\)-cluster signs in the
new-edge product \(\prod_{\{a,b\}\in B_i}(1+t\sigma_a\sigma_b)\)
gives the exact density on the old edges:
\[
 \frac{D_i}{Z_i},\qquad
 D_i=\sum_{C\subseteq B_i}t^{|C|}I_{\partial C}^{J_i},
 \qquad Z_i=E_{\varphi_{J_i}}D_i .
 \tag{BP20}
\]
Common \(\cosh\beta\) factors cancel. This is the ordinary
Edwards--Sokal edge insertion, not a source tilt.
Although \(1\le Z_i\le(1+t)^{|B_i|}\), the following formulas
use the actual \(Z_i\). Thus
\[
 R_K=\sum_i\frac1{Z_i}\sum_{C\subseteq B_i}t^{|C|}
                  \operatorname{Cov}_{\varphi_{J_i}}
                       (S^H,I_{\partial C}^{J_i}).
 \tag{BP21}
\]
Every covariance is nonnegative. Terms with \(\partial C=\varnothing\)
have zero covariance, including nonempty cyclic subsets.

For each remaining term choose any fixed distinct \(u_{i,C},v_{i,C}\)
and an \(H\)-path \(P_{i,C}\) of finite length \(\ell_{i,C}\).
A term can instead be left unused and assigned zero. Define
\[
 \begin{split}
 \mathcal B(K;w)
 =\sum_i\frac1{Z_i}
   \sum_{\substack{C\subseteq B_i\\\partial C\ne\varnothing\\
                    \text{used}}}
 t^{|C|}c_{\ell_{i,C}}\,
 E_{\varphi_{J_i}}\!\left[
 M_H(u_{i,C})M_H(v_{i,C})
 \Xi_{\partial C;u_{i,C},v_{i,C}}^{J_i}\right].
 \end{split}
 \tag{BP22}
\]
BP5 applied separately inside the positive expansion proves
\[
 \boxed{\quad 0\le\mathcal B(K;w)\le R_K(w)\le V_E(w).\quad}
 \tag{BP23}
\]
In particular this includes arbitrarily large even boundaries
\(\partial C\), subject to their exact two-odd-cluster event.
It is a lower certificate for part of the covariance, not a
decomposition of its entire source or parity contribution.

For one-edge blocks \(B_i=\{e_i\}\), with endpoints \(u_i,v_i\),
the choice \(A=\{u_i,v_i\}\) reduces BP22 to
\[
 R_K\ge\sum_{\text{used }i}
       \frac{t c_{\ell_i}}{1+tG_{J_i}(u_i,v_i)}
 E_{\varphi_{J_i}}[M_H(u_i)M_H(v_i);
                              u_i\nleftrightarrow v_i\ {\rm in}\ J_i].
 \tag{BP24}
\]
The masses still use \(H\), while disconnection and expectation
use \(J_i\). Replacing these by full current-cluster masses
would alter the proved statement.

All choices in BP22 are made before the corresponding FK sample.
They may depend on \(K\), the source, the restored blocks and their
order. Taking the supremum of the completed scalar certificates
over such choices preserves BP23. This does not authorize moving
that supremum inside an FK expectation, or choosing the retained
path from the configuration on which its bound is evaluated.
The restoration index is auxiliary, not an actual observer query.

## 6. Why the single-edge comparison does not sum into \(R_K\asymp D_K\)

Write \(D_K=V_E(w)-V_{E\setminus K}(w)\) for the full variance loss.
Here is an exact finite example at the same arbitrary fixed \(\beta\).
Join \(n\) modules in series at articulation vertices
\(v_0,\ldots,v_n\). Module \(i\) consists of one edge \(e_i\), to
be deleted, and a retained path of the same fixed length
\(\ell\ge2\), internally disjoint from all other modules.
Let \(K=\{e_i\}\) and use source \(X=\sigma_{v_0}+\sigma_{v_n}\).
Each deleted edge has a retained \(\ell\)-step bypass.

Put \(q=t^\ell\). On a free Ising tree, the root spin and the edge
products are independent, with each edge product of mean \(t\).
Thus integrating a retained path gives endpoint correlation \(q\);
the new factor \(1+t\sigma_{v_{i-1}}\sigma_{v_i}\) gives
\[
 r=\frac{t+q}{1+tq},\qquad
 q'=\frac{q(1+t)}{1+tq},\qquad 0<q<q'<r<1 .
 \tag{BP25}
\]
Here \(q'\) is the probability that the retained path itself is
open under the full module's outside marginal. Indeed its fresh
tree FK probability is \(q\), and the exact marginal tilt is
\((1+tI_{\rm path})/(1+tq)\).

Free FK laws factor across articulation modules: the full number
of clusters is the sum of their cluster numbers minus \(n-1\),
so the difference in their \(2^{k}\) weights is a constant.
Equivalently the zero-field component endpoint correlations
multiply through the articulation chain. The full and fresh
source variances, and the clipped upper source square, therefore
give exactly
\[
 D_K=2(r^n-q^n),\qquad R_K=2((q')^n-q^n),\qquad
 \frac{R_K}{D_K}\longrightarrow0 .
 \tag{BP26}
\]
The last limit follows from \(q'<r\). For \(\ell=3\) these
four-cycle modules can be embedded as a finite cubic subgraph,
alternating their bypasses above and below a straight chain.
The example rejects a graph-uniform multi-edge conclusion based
only on fixed bypass length. It is not a full-lattice Gaussian
source or an original-history counterexample. BP22--24 retain
their actual scope in this example.

## 7. Infinite passage and the unchanged original history law

Use free cubic box exhaustion at the original \(\beta_c\), with
fixed finite \(K\), fixed blocks and fixed finite retained paths.
No critical point is asserted for any deletion graph. At each
fixed summable nonnegative source, restrict it to the box and
apply the finite inequalities.

Under the usual monotone free FK coupling, connections of each
fixed pair increase to their infinite free-state connection
event. The graph restriction to \(H\) is fixed in this coupling.
Since \(S^H\le W^2\) and \(M_H(u)M_H(v)\le W^2\), source sums
and expectations pass by domination. Each \(I_A\) depends only
on the partition of the finite set \(A\). The event \(\Xi_{A;u,v}\)
depends on the partition of \(A\cup\{u,v\}\). That finite
partition eventually stabilizes almost surely: every connection
which holds in the limit has a finite witnessing path.
Thus \(\Xi\), although not monotone, also converges under the
coupling, and bounded convergence pays its products with the masses.

There are finitely many terms in every chosen restoration and
parity expansion, with \(Z_i\ge1\). Their densities, covariances,
normalizers and both sides of BP18 pass in this order. This
proves BP5 and BP18--24 in the original critical infinite free
state and its fixed finite-deletion free states. It does not
exchange an infinite-source-scale limit with a box limit.

For the history average retain exactly MB32's original probability
\[
 \nu(\xi,\eta,h)=
 \frac{w_\xi w_\eta G_E(\xi,\eta)}{V}\,
                      \pi_{\xi\to\eta}(h),\qquad
 V=\sum_{x,y}w_xw_yG_E(x,y)>0.
 \tag{BP27}
\]
Its histories have their actual finite queried sets \(K_h\),
including every zero query; diagonal histories have \(K_h=\varnothing\).
Their completion law and source pair are unchanged. For each history
one may choose the blocks, order, endpoints and paths, or average an
independent choice seed after fixing it. These are choices of a lower
certificate and do not change the history law.

Let \(\mathfrak B_K(w)\) be the supremum in BP23. On the countable
cubic graph the available finite choices form a countable family,
so this is measurable. Pointwise domination, rather than a moment
of \(|K_h|\), gives
\[
 0\le E_\nu\mathfrak B_{K_h}(w)
       \le E_\nu R_{K_h}(w)\le V .
 \tag{BP28}
\]
In BP24, if every used path has length at most \(L\), it also
gives the corresponding unweighted mass sum a bound
\((1+t)V/(tc_L)\). No positive lower bound for its original
average follows merely from this integrability.

More generally, after fixing \(h\), use any test source
\(0\le z_h\le w\), keeping BP27 as it is. The entrywise response
kernel is nonnegative, so
\[
 0\le\mathfrak B_{K_h}(z_h)\le R_{K_h}(z_h)
                             \le R_{K_h}(w)\le V .
 \tag{BP29}
\]
The source has only changed in the tested observable. All FK
normalizers in BP20 remain independent of that source.

For the original Gaussian family
\(w_N(x)=e^{-|x|_2^2/N^2}/A_N\), with \(A_N\) the original critical
variance normalizer, \(V=1\). These statements hold for every
real \(N\ge4\), with the same \(c_\ell\). In particular take
\(z_h=w_N1_{D_{h,r}^{\,c}}\), where \(D_{h,r}=V_h+B_r\) is MB32's
actual history buffer. Then
\[
 E_{\nu_N}\mathfrak B_{K_h}(z_h)
 \le E_{\nu_N}R_{K_h}(z_h)
 =\overline R_{N,r}^{\,\rm far}\le1 .
 \tag{BP30}
\]
The equality uses the two test-index mask and the unchanged
history weights, not a history experiment regenerated from \(z_h\).
The prior MB1 estimate gives
\[
 0\le E_{\nu_N}R_{K_h}(w_N)-\overline R_{N,r}^{\,\rm far}
 \le 2\left\{\frac{|B_{r-1}|}{c_GN^3}
                    +\frac{4r^2+2}{c_{\rm eff}N}\right\},
 \quad r\ge1,\quad c_G=e^{-3/2}(3/4)^3.
 \tag{BP31}
\]
Here \(c_{\rm eff}>0\) is exactly MB32's previously paid spectral
constant. No new spectral assumption or numerical critical
temperature enters BP5. For integer \(r_N\ge1\) with
\(r_N=o(\sqrt N)\), MB's error vanishes;
the positive size of BP30's new far two-cluster certificate remains
unpaid. Its vanishing, if later proved, would not by itself bound
the full far response from above.

## 8. Sources, comparison and formation scope

The new proof consists of the shared-essential-edge cube argument,
its exact two-odd-cluster witness, the complete source-mass covariance
bound, the single-edge feedback/loss comparison and their applications
with actual restoration laws. The author is solely
/root/linear_response. Root selected the direction and requested
accurate scope after receiving the candidate; root supplied no
new proof step or repair. Full independent review remains pending.

- [AG25](additive-cavity-geometry-batch-25.md): the fixed retained
  target, exact one-edge marginal tilt and legitimate restoration
  telescope are earlier results, credited here rather than relabeled.
  Its leaf certificate has a different source-mass content.
- [LP29](full-parity-leaf-product-obstruction-batch-29.md): the
  complete positive parity expansion and actual block normalizer
  are earlier results. BP20--21 reproduce the identities; BP5
  supplies a different lower bound for each covariance.
- [LM31](source-insertion-leaf-contribution-batch-31.md): its
  full isolated-leaf point-source contribution and original-average
  upper bound remain unchanged. BP5 has no such isolated point
  weight and does not assert a bound on all remaining covariance.
- [MB32](mesoscopic-history-buffer-batch-32.md): the original
  history law, true response kernels, far mask and all-real Gaussian
  error used in BP27--31 are adopted with their stated premises.
- [MH](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md):
  its actual observer-prefix source masses and two-law certificates
  are prior material. BP22 is a restoration identity and is not
  identified with the old observer drifts.

The complete source identities and actual reading ranges are in the
separate [formation record](../msg/formation-retained-bypass-source-mass-batch-33.md).
Finite examples above are hand calculations,
not programs. No simulation, enumeration, symbolic engine, old
diagnostic rerun, remote write, forum post or publication was performed
by this author. Metadata and document checks are not mathematical
verification. No fixed pure-power scaling, positive macroscopic
non-Gaussian amplitude, full-sequence uniqueness, or conformal
covariance conclusion has been obtained.
