# Exact history scores, source attachment, and local stress under deletion

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11.  
**Author:** /root/history_stress.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Status:** HS1--HS30 and the complete manuscript passed
[full nonauthor review](history-stress-response-review.md) by
/root/sct_annulus after the full-label containment correction.
The reviewed mathematical freeze is Git blob
b08be55edc29b20434f05d4d7bddc1b8bcefdd58, 34,758 bytes, 784 lines.
The author read back the entire independent review, Git blob
682f12cb3b564a0e9dc6d95c09866367a1ce94bf, 25,686 bytes, 536 lines.
This later update changes only status and provenance, not the
reviewed mathematical body. Author readback is not another
independent review.

## 0. Results and the remaining signed problem

This note studies the actual source-completing history of
[EX](source-exterior-response.md), including every queried zero-parity
edge and its local stress record. It obtains three kinds of information.

* The exact parameter score of the history is identified. Its zero mean
  retains a source derivative, and its second derivative retains negative
  queried-odd-edge contacts. A concrete original-model two-source example
  excludes treating that contact matrix as a positive residual covariance.
* Actual visited vertices and queried edges obey a two-attachment bound.
  Composing it with the genuine downward-coupling derivative gives a
  four-attachment bound for the influence of distant queries on a local
  free-deletion stress. The critical real-space infrared bound alone makes
  this latter tail summable. No mean exploration-length assumption enters.
* EX's infinite completion assumption can be discharged conditionally on
  the original-mesh bump premise and
  \(a^{5/2}/|b_a|\to0\). The mesh set may be arbitrarily sparse. Full-mesh
  pure powers yield a stronger, all-integer query-tail estimate, with a
  separate hypothesis and a different conclusion.

The same estimates give an explicit weighted-query budget usable in a
fresh-spin experiment after a history is drawn. For a two-source field
mixture and a squared one-spin attachment, its all-small-mesh pure-power
bound is \(O(a^{4\Delta-3})\). This does not tend to zero throughout the
target interval. No microscopic mean, raw tensor volume factor, or source
normalizer is discarded. The signed Ward response and SCT shell remain open.

## 1. The exact history score in actual coupling coordinates

First take a finite free NN graph, with strictly positive couplings
\(\kappa=(\kappa_e)\), and an even feasible source set \(B\). Every source
list is reduced by parity before defining a sourced probability. The
deterministic EX algorithm and the order of its queries are fixed
independently of \(\kappa\). Write \(K_h\) for all queried edges,
\(k_h\subset K_h\) for queried odd edges, and \(F_h=E\setminus K_h\).
The inhomogeneous form of EX11 is
\[
 \pi_{\kappa,B}(h)=
 \frac{\prod_{e\in k_h}\tanh\kappa_e\,
                  Z_\varnothing^{\rm HT}(F_h;\kappa)}
      {Z_B^{\rm HT}(E;\kappa)} .
 \tag{HS1}
\]
Feasible histories have the same support throughout the positive coupling
orthant: every feasible parity configuration has positive weight there.
Consequently differentiation of each term and of their finite sum is
legitimate. Deleted vertices remain in the graph.

Let \(\mu_\kappa\) be the original finite spin law, and set
\[
 G_B^\kappa=\mu_\kappa(\sigma_B),\qquad
 r_{B,e}=\frac{\mu_\kappa(\sigma_B\tau_e)}{G_B^\kappa},
 \qquad
 C^B_{ef}=
 \frac{\mu_\kappa(\sigma_B\tau_e\tau_f)}{G_B^\kappa}
                           -r_{B,e}r_{B,f}.
 \tag{HS2}
\]
Here \(\tau_{\{u,v\}}=\sigma_u\sigma_v\); in particular
\(\tau_e^2=1\). The matrix \(C^B\) is the coupling Hessian of the
logarithm of the unnormalized spin numerator. It is not asserted to be
a covariance matrix of a positive spin law.

With the EX record at the current couplings, define
\[
 X_{h,e}=
 \begin{cases}
 \tau_e,& e\notin K_h,\\
 \tanh\kappa_e,& e\in K_h\setminus k_h,\\
 \coth\kappa_e,& e\in k_h,
 \end{cases}
 \qquad
 m_{h,e}=\mu_{\kappa,F_h}(X_{h,e}).
 \tag{HS3}
\]
Distinct-edge factorial insertion gives
\(\mathbb E_{\pi_{\kappa,B}}m_{h,e}=r_{B,e}\), exactly as in EX13--EX15.
In fact, direct differentiation of HS1 gives the stronger identification
\[
 S_{h,e}:=\partial_{\kappa_e}\log\pi_{\kappa,B}(h)
                          =m_{h,e}-r_{B,e},\qquad
                         \mathbb E_\pi S_{h,e}=0.
 \tag{HS4}
\]
For a queried edge, its numerator derivative is
\(\eta_e(\log\tanh\kappa_e)'=t_{\eta_e}-\tanh\kappa_e\).
For an unqueried edge it is
\(\mu_{\kappa,F_h}(\tau_e)-\tanh\kappa_e\).
The denominator derivative is
\(r_{B,e}-\tanh\kappa_e\), in both cases. This proves HS4 while
retaining the zero queries.

The derivative \(J_{h,ef}:=\partial_{\kappa_f}m_{h,e}\) is
\[
 J_{h,ef}=
 \begin{cases}
 \operatorname{Cov}_{\mu_{\kappa,F_h}}(\tau_e,\tau_f),
                                      &e,f\notin K_h,\\
 \operatorname{sech}^2\kappa_e,
                                      &e=f\in K_h\setminus k_h,\\
 -\operatorname{csch}^2\kappa_e,       &e=f\in k_h,\\
 0,                                  &\text{otherwise}.
 \end{cases}
 \tag{HS5}
\]
The covariance line includes its ordinary diagonal. Queried record
values depend only on their own original coupling, and that coupling
has been deleted from the fresh spin law, proving the other lines.
Differentiating HS2 directly gives
\(\partial_{\kappa_f}r_{B,e}=C^B_{ef}\).
Differentiate \(\mathbb E_\pi S_{h,e}=0\) and use HS4 to obtain
\[
 \boxed{\qquad
 C^B_{ef}=\mathbb E_\pi J_{h,ef}
                  +\mathbb E_\pi[S_{h,e}S_{h,f}].
 \qquad}
 \tag{HS6}
\]
The second matrix is the Fisher information of the complete-history law
in the actual NN coupling coordinates. The first matrix has essential
negative diagonal entries. For \(e\ne f\),
\(J_{h,ef}=\mu_{\kappa,F_h}(X_{h,e}X_{h,f})-m_{h,e}m_{h,f}\);
for \(e=f\) this formula must not replace HS5. EX's factorial insertion
was a statement about distinct edges.

There is a strict witness in the exact original model. Choose an actual
NN edge \(e\) and the physical source set \(B=\partial e\). Then
\[
 r_{B,e}=\frac1{G(e)},\qquad
 C^B_{ee}=1-\frac1{G(e)^2}<0,\qquad
 \partial_{\kappa_e}\log G_B^\kappa\big|_{\kappa=\beta_c}
                                      =\frac1{G(e)}-G(e)>0.
 \tag{HS7}
\]
Here \(0<G(e)<1\): the HT path lower bound gives positivity and
conditioning one endpoint gives the strict finite-temperature upper
bound \(\tanh(6\beta_c)<1\). The same argument works in a containing
finite free box. Thus a positive residual covariance in place of HS5
would contradict HS6. This is a contact witness, not a counterexample
to the target field limit.

In particular, centering only by the original vacuum bond mean gives
\[
 m_{h,e}-\mu_\kappa(\tau_e)
       =S_{h,e}+\partial_{\kappa_e}\log G_B^\kappa.
 \tag{HS8}
\]
The mean-zero score removes no part of the last term. The second
response of the actual tensor uses precisely the distinct-edge
products in EX16--EX17 or the normalized Hessians in BW5--BW9.
HS6 therefore supplies their exact history decomposition, while HS7
rules out a proposed positivity shortcut.

All score identities above are finite-graph identities. Once completion
has been proved below, their fixed local entries also pass to the
specified infinite free state. To justify this without an unproved
derivative interchange, first use the finite-box identities. For any
fixed finite list of varied couplings in a compact positive interval,
HS3--HS5 and the distinct-edge insertion uniformly bound all entries
of \(m,r,S,J,C^B\). Finite history masses and fresh finite-deletion
expectations have the EX22 limits. The completion bound below is
uniform on such compact parameter sets: BW24 compares the finitely
perturbed two-point functions with the original \(G\) by a fixed
factor. Finite-history truncation followed by its uniform tail bound
therefore passes every expectation in HS4--HS6 to the free limit.
For a fixed history, the derivatives themselves are given by its
finite local RN formula. No dense coupling path is used here.

## 2. Two attachments control the actual queried history

Return first to a finite free box at the original coupling
\(\beta=\beta_c>0\). Couple its HT parity to an actual current \(n\)
with source \(B\), as in EX, and add an independent vacuum current
\(m\). Write \(V_H\) for the vertices visited by the odd trails,
including their initial and final vertices. Every visited vertex is
connected in \(n\) to a member of \(B\). A zero query's other
endpoint need not be visited; this distinction is retained below.

The finite switching identity needed here is
\[
 G_{B,\Lambda}\,
 \mathbb P^{B,\varnothing}_\Lambda(x\leftrightarrow y)
       =G_\Lambda(x,y)\,
                    G_{B\triangle\{x,y\},\Lambda}.
 \tag{HS9}
\]
When \(x=y\), this means the identity operation and a length-zero
connection. For distinct vertices, fix the total current, label
its edge copies, choose a path from \(x\) to \(y\) depending only on
the total graph, and swap the colors of its chosen copies.
This preserves its weight, changes both source sets by
\(\{x,y\}\), and is an involution. In the resulting pair of
source sets \((B\triangle\{x,y\},\{x,y\})\), the second current
already connects \(x,y\). Summing proves HS9. This is the classical
M11 argument, not a new switching lemma.

For two distinct physical sources \(B=\{y,z\}\), it follows immediately
that
\[
 \boxed{\quad
 G_\Lambda(y,z)\,
       \mathbb P^\Lambda_{\{y,z\}}(x\in V_H)
                   \le G_\Lambda(y,x)G_\Lambda(x,z).
 \quad}
 \tag{HS10}
\]
The event on the left concerns the original deterministic trail.
It is contained in the connection event after adding \(m\);
no independence of the trail and a spin law has been asserted.

For general nonempty even \(B\), a component of \(n+m\) contains an
even number of vertices of \(B\). If it contains any, it contains at
least two. Therefore
\[
 G_{B,\Lambda}\,
       \mathbb P^\Lambda_B(x\in V_H)
 \le \frac12\sum_{y\in B}
             G_\Lambda(x,y)G_{B\triangle\{x,y\},\Lambda}.
 \tag{HS11}
\]
Apply first-spin recursion M12 to the distinguished label \(x\)
in the second factor, and then pair the remaining labels. For any
even source list \(\mathbf y=(y_1,\ldots,y_n)\), define
\[
 \mathcal H^\Lambda_{\mathbf y}(x)=
 \sum_{i<j}G_\Lambda(x,y_i)G_\Lambda(x,y_j)
       \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                       \prod_{\{k,l\}\in P}G_\Lambda(y_k,y_l).
 \tag{HS12}
\]
The empty pairing product is one. Then HS11 is bounded by HS12.
The factor \(1/2\) cancels the two orders of \(i,j\); there is no
additional factor of two. Repeated labels are allowed. More explicitly,
first choose one representative in the list for each vertex of its
parity set \(B\), apply HS11 and M12 to the remaining labelled list,
and then enlarge the nonnegative sum to all \(i\). M12 already
allows a repeated distinguished label. If \(B=\varnothing\), the
history is empty and the claimed upper bound is trivially valid.

For arbitrary nonnegative vertex weights \(w\) and edge weights \(d\),
finite summation of the preceding estimate gives
\[
 \begin{split}
 G_{B,\Lambda}\,\mathbb E^\Lambda_B
                         \sum_{x\in V_H}w(x)
       &\le \sum_x\mathcal H^\Lambda_{\mathbf y}(x)w(x),\\
 G_{B,\Lambda}\,\mathbb E^\Lambda_B
                         \sum_{e\in K_H}d_e
       &\le \sum_{e=\{u,v\}}d_e
            [\mathcal H^\Lambda_{\mathbf y}(u)
                         +\mathcal H^\Lambda_{\mathbf y}(v)].
 \end{split}
 \tag{HS13}
\]
Every query is made at a visited endpoint, even when its parity is
zero, which proves the second line. In particular
\(\mathbb E|K_H|\le6\mathbb E|V_H|\).
For the set \(W(K_H)\) of all endpoints of queried edges,
replace \(w(x)\) in the first line by
\(w(x)+\sum_{u\sim x}w(u)\). This pays endpoints that were only
reached by a zero query and were never visited by an odd trail.

These inequalities are independent of the choice of deterministic
neighbor order and require no self-avoidance of vertices. An edge is
queried at most once, so repeated vertex visits cost at most its six
incident queries.

## 3. A four-attachment estimate for free-deletion stress

For original-lattice vertices \(r,s\) and an actual edge \(e=\{u,v\}\),
write
\[
 D_{r,s}(e)=G(r,u)G(s,v)+G(r,v)G(s,u),\qquad
 H_{\mathbf y}(e)=
       \mathcal H_{\mathbf y}(u)+\mathcal H_{\mathbf y}(v).
 \tag{HS14}
\]
Here and below the unadorned \(G\) is the specified infinite-volume
critical free-state correlation; the finite-box variants use their
own \(G_\Lambda\). All finite-box upper bounds may be enlarged to
the unadorned ones by ferromagnetic monotonicity.

For finite edge sets \(S\subset T\), let \(\mu_S,\mu_T\) denote exactly
the free finite-deletion states of EX22. Integrate the actual coupling
derivative from \(\mu_S\) to \(\mu_T\). BW26 gives
\[
 0\le\mu_S(\sigma_r\sigma_s)-\mu_T(\sigma_r\sigma_s)
                      \le\beta\sum_{e\in T\setminus S}D_{r,s}(e).
 \tag{HS15}
\]
Every intermediate coupling is nonnegative and at most \(\beta\).
Its two-point functions are dominated by the original \(G\).
The covariance lower bound and monotonicity follow from HS9/M11;
the upper bound follows from M13 for four labels after subtracting
the internal pairing. Thus zero couplings and all collisions are
allowed. This integrates real differences of expectations; it is
not a subtraction of two upper bounds.

Define the nonnegative four-attachment diagram on an edge region
\(\mathcal E\) by
\[
 \Xi_{\mathbf y}(r,s;\mathcal E)
          =\sum_{e\in\mathcal E}D_{r,s}(e)H_{\mathbf y}(e).
 \tag{HS16}
\]
For example, for the original pair source \(y,z\), each summand
has two legs from \(y,z\) and two from \(r,s\), at the two
endpoints of the queried edge. No source denominator remains.
Combining HS13 and HS15 proves, in any finite box,
\[
 \begin{split}
 0\le G_{B,\Lambda}\mathbb E^\Lambda_B
  [\mu_{K_H\cap\mathcal I}(\sigma_r\sigma_s)
                         -\mu_{K_H}(\sigma_r\sigma_s)]
 \le\beta\,\Xi_{\mathbf y}
                         (r,s;E_\Lambda\setminus\mathcal I)
 \end{split}
 \tag{HS17}
\]
for every deterministic retained edge set \(\mathcal I\).
The same estimate holds for the first \(N\) queries with the algorithm
stopped early if it completes. All distributions on the right remain
the actual source-dependent ones before the inequality is applied.

Take \(Q_R=[-R,R]^3\cap\mathbb Z^3\), and let \(\mathcal I_R\) contain
edges with both endpoints in \(Q_R\). Suppose every label \(y_i\) in
the full list \(\mathbf y\), and both \(r,s\), lie in \(Q_{R/2-2}\).
The actual infrared bound
\(G(u,v)\le C_{\rm IR}/(1+\|u-v\|_\infty)\) gives
\[
 \Xi_{\mathbf y}(r,s;E\setminus\mathcal I_R)
                             \le C_{\beta,n}R^{-1}.
 \tag{HS18}
\]
For an edge outside \(Q_R\), both its endpoints are at distance
comparable to its radius from the fixed sources and local vertices.
Each of the four displayed attachments is \(O(\text{radius}^{-1})\);
there are \(O(\text{radius}^2)\) edges in a unit shell. Summing
\(\sum_{j\ge R}j^{-2}\) proves HS18. The remaining pairing factors
in HS12 are at most one. No finiteness of \(\sum G^2\) or of
\(\mathbb E|K_H|\) is required.

This controls the actual complete recorded tensor as well. Suppose all
its defining edges lie in \(\mathcal I_{R/2-2}\). Keep precisely the
same local \(X_h\) in both expectations, changing only the fresh
spin law from \(\mu_{K_h}\) to \(\mu_{K_h\cap\mathcal I_R}\).
Each EX16--EX17 monomial, after its queried factors are replaced,
is a bounded constant or a single spin pair whose endpoints belong
to that actual plaquette or star. Let \(\mathcal L_p\) be all such
local endpoint pairs for component \(p\). HS15 and HS13 give
\[
 \begin{split}
 G_B\mathbb E_B\left|
 \mu_{K_H}[T_{a,H}(E)]
       -\mu_{K_H\cap\mathcal I_R}[T_{a,H}(E)]\right|
 &\le C_\beta\sum_p\nu_p|E_p|
            \sum_{(r,s)\in\mathcal L_p}
                \Xi_{\mathbf y}(r,s;E\setminus\mathcal I_R)\\
 &\le C_{\beta,n}\mathcal A(E)R^{-1}.
 \end{split}
 \tag{HS19}
\]
The last line assumes every label in the full list \(\mathbf y\)
and all local endpoint pairs lie in the displayed inner cube.
It holds first in finite boxes, and for finite
prefixes. After Section 4 proves completion, it holds for the full
infinite-state EX mixture by truncation and positivity. Recall
\(\nu_p=2\) off diagonal and \(1\) on diagonal, and
\(\mathcal A(E)=\sum_p\nu_p|E_p|\). No \(a^3\) is inserted.
For a physical compact raw tensor, \(\mathcal A(E)=O(a^{-3})\).
The radius here is a lattice radius. This is a local continuity
estimate, not an SCT limit with its natural order of limits.

There is also a useful control on the local history score. At
\(\kappa=\beta\), \(0\le m_{h,e}\le\coth\beta\). On an unqueried
edge, it is the true deleted-state bond mean. Therefore
\[
 \begin{split}
 G_B\,\mathbb E_\pi|m_{h,e}-G(e)|
 &\le C_\beta H_{\mathbf y}(e)
                   +\beta\Xi_{\mathbf y}(u,v;E),\\
 G_B\,\mathbb E_\pi S_{h,e}^2
 &\le C_\beta\left[
             H_{\mathbf y}(e)+\Xi_{\mathbf y}(u,v;E)\right],
                     \qquad e=\{u,v\}.
 \end{split}
 \tag{HS20}
\]
For the first line separate the queried-edge event and the
nonnegative bond deficit \(G(e)-\mu_{K_h}(\tau_e)\), then use
HS13 and HS15. For the second,
\(\operatorname{Var}(m_{h,e})\le
\mathbb E(m_{h,e}-G(e))^2\le
C_\beta\mathbb E|m_{h,e}-G(e)|\).
The full diagram is finite at fixed local sources by HS18 plus a
finite interior sum. This gives a finite local Fisher budget while
preserving the negative contacts of HS5. It supplies no uniform
raw-volume Fisher norm.

## 4. Infinite completion from the original sampled mesh set

The finite-prefix distribution has an unambiguous infinite free limit.
At any fixed number \(N\) of queries, every query lies within distance
\(N+1\) of \(B\). Every possible prefix is a finite parity cylinder;
its probability has the finite local RN limit proved in CF Section 6
and EX22. These cylinder laws are consistent. The limiting parity
configuration has boundary \(B\) at every vertex, so the EX procedure
continues whenever residual sources remain. If it never completes,
it must leave every finite cube: only finitely many incident edges
can be queried while all visited vertices stay in a fixed cube.
This argument does not identify a nonlocal current connection event
with an event under weak convergence.

Assume exactly the original-mesh premise
\[
 \mathfrak M=\sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]<\infty,\quad
 \rho\ge0,\quad \rho\ge1\text{ on }[-2,2]^3,\quad
 q_a=\frac{a^3}{|b_a|},\quad
 \frac{a^{5/2}}{|b_a|}\longrightarrow0
                  \quad(a\to0,\ a\in\mathcal A).
 \tag{HS21}
\]
The set \(\mathcal A\) need only accumulate at zero.
An arbitrary nonnegative nonzero original bump is accommodated on the
sufficiently small original meshes by M18. No input is transferred
to unsampled meshes.

Put \(L_a=\lfloor1/a\rfloor\), \(R_a=8L_a\).
WM5 bounds \(\chi(L_a)\le\mathfrak M a^3/b_a^2\).
MMS says that \(G(L_ae_1)\) is no larger than every \(G(u)\) for
\(\|u\|_\infty\le\lfloor L_a/3\rfloor\).
Consequently \(G(L_ae_1)\le C\mathfrak M a^6/b_a^2\).
For a fixed even \(B\subset Q_{R_a/2}\), use its distinct canonical
label list \(\mathbf y\), and let \(x\in\partial Q_{R_a}\).
Both distinguished attachments in HS12 obey this bound. The same
estimate holds for any full even list whose every label lies in
\(Q_{R_a/2}\). It follows that
\[
 G_B\,\mathbb P_B(V_H\not\subset Q_{R_a})
 \le \sum_{x\in\partial Q_{R_a}}\mathcal H_{\mathbf y}(x)
 \le C_n\mathfrak M^2\frac{a^{10}}{b_a^4}.
 \tag{HS22}
\]
One may first prove the inequality in finite free boxes and take each
fixed finite prefix to its limit, followed by increasing the prefix.
Its right side is independent of the outer box. This is only an
inequality of cylinder limits and nonnegative increasing events.
For the completion statement below, the distinct canonical list
is available for every fixed \(B\); canceling repeated labels
therefore does not restrict that statement.

Let \(\tau=|K_H|\) at completion, with \(\tau=\infty\) for a
noncompleting history, and let \(q_{B,N}\) be exactly EX23. With
\(N_a=6(2R_a+1)^3\), the deterministic degree bound and HS22 give
\[
 \boxed{\quad
 G_Bq_{B,N_a}\le C_n\mathfrak M^2\frac{a^{10}}{b_a^4},
 \qquad
 \mathbb P_B(\tau<\infty)=1,\qquad
                         \sum_h\pi_B(h)=1.
 \quad}
 \tag{HS23}
\]
Indeed \(\tau>N_a\) forces a visit to the boundary of \(Q_{R_a}\);
the right side tends to zero by HS21. Since \(q_{B,N}\) is decreasing,
this proves \(q_{B,N}\to0\). Every finite \(B\) has \(G_B>0\) by the
fixed-path HT bound, so its division here is legitimate. At
\(B=\varnothing\), completion is immediate and every \(q_{B,N}\) is
zero. This conditional statement concerns one fixed underlying Ising
model; it does not upgrade its field moment premise to all meshes.

Thus under HS21, EX15 is an exact countable mixture with its full
record, and EX25 with \(N=\infty\) is a genuine probability experiment.
HS23 proves no finite first moment of \(\tau\). For the target
\(b_a=ca^{3-\Delta}\), its sampled bound is
\(G_Bq_{B,Ca^{-3}}\le C a^{4\Delta-2}\).

### An all-integer tail under an additional full-mesh premise

Suppose separately that
\(G(u,v)\le C_G(1+\|u-v\|_\infty)^{-\alpha}\), \(1<\alpha<2\).
This power assumption itself proves completion by letting the radius
tend to infinity in the boundary hit bound; it does not require HS21
as a further premise.
Theorem 4.1 of the owned bubble note derives this with
\(\alpha=2\Delta\) from full-small-mesh M0, the target fixed pure
power, and MMS. It was read with its proof; the full-mesh qualification
is essential to that derivation.

Here the source radius means the maximum radius of every label in
the full list used in HS12. For fixed \(B\), one can again take
its distinct canonical list. For \(R\) at least twice that radius
plus a fixed constant, HS12--HS13 imply
\[
 \begin{split}
 G_B\mathbb P_B(\tau>N)
 &\le C_n R^{2-2\alpha}
                    +\frac6N\sum_{x\in Q_R}\mathcal H_{\mathbf y}(x),\\
 \sum_{x\in Q_R}\mathcal H_{\mathbf y}(x)
 &\le C_n L_\alpha(R),\qquad
 L_\alpha(R)=
 \begin{cases}
 R^{3-2\alpha},&1<\alpha<3/2,\\
 \log(2+R),&\alpha=3/2,\\
 1,&3/2<\alpha<2.
 \end{cases}
 \end{split}
 \tag{HS24}
\]
The first term is the boundary hit bound. On the complementary
event all queries are attributed to visited vertices in \(Q_R\),
so Markov's inequality gives the second term. The bound on its sum
uses Cauchy--Schwarz on the two distinguished attachments and
\(\sum_{\|u\|\le2R}G(u)^2\le C L_\alpha(R)\).
All other pairing factors are at most one. The constants are uniform
over full lists with every label in the inner cube, before dividing
by \(G_B\).
Taking \(R=N\) proves, for all sufficiently large integers \(N\),
\[
 \boxed{\quad
 G_Bq_{B,N}\le C_n
 \begin{cases}
 N^{-(2\alpha-2)},&1<\alpha<3/2,\\
 \log(2+N)/N,&\alpha=3/2,\\
 1/N,&3/2<\alpha<2.
 \end{cases}
 \quad}
 \tag{HS25}
\]
In the last formal regime, the global HS13 sum also directly proves
\(G_B\mathbb E\tau\le C_n<\infty\). No existence of that stronger
decay regime for the target model is asserted. In the first regime
one obtains \(\mathbb E\tau^s<\infty\) for
\(0<s<2\alpha-2\), and at \(\alpha=3/2\) for \(0<s<1\).
These follow by integrating the displayed tail. They do not prove
the first moment in either regime.

HS24 improves the coarser radius-to-volume substitution
\(N\asymp R^3\). Neither bound may be applied uniformly to
mesh-dependent macroscopic source locations without retaining
their containment condition and their source correlation.

## 5. Physical source sums and a weighted fresh-record budget

For any real or complex Schwartz test \(f_i\), put
\[
 h_i(x)=|b_a|\sum_yG(x,y)|f_i(ay)|,\qquad
 V_{ij}=b_a^2\sum_{y,z}G(y,z)|f_i(ay)||f_j(az)|.
 \qquad
 h_i(x)\le\mathfrak M q_a\mathcal W(f_i),\quad
 V_{ij}\le\mathfrak M\mathcal W(f_i)\mathcal W(f_j).
 \tag{HS26}
\]
The inequalities are WM5--WM7 and M9, on exactly the original
mesh set. Absolute values of tests need not be smooth; their
finite cube-majorant sums suffice.

In the following source sums, \(n\ge2\) is a fixed even integer.
For \(n=0\), the parity history is empty and every hitting or
record-correction expression is zero.
For each source tuple \(\mathbf y\), run its parity-reduced source
experiment independently of any later fresh spins. Multiplying
HS12 by \(|b_a|^n\prod_i|f_i(ay_i)|\) and summing gives
\[
 \begin{split}
 &|b_a|^n\sum_{\mathbf y}\prod_i|f_i(ay_i)|
       G_{\mathbf y}\,\mathbb P_{\mathbf y}(x\in V_H)\\
 &\hspace{5mm}\le
 \sum_{i<j}h_i(x)h_j(x)
       \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                                      \prod_{\{k,l\}\in P}V_{kl}.
 \end{split}
 \tag{HS27}
\]
At each fixed mesh the source sums are absolutely convergent.
One can first use finite source tuples in finite boxes; positivity,
fixed-prefix limits and then HS23 justify the displayed infinite
history law. The corresponding edge and queried-endpoint bounds
retain the fixed neighbor shifts from HS13.

For the local record difference in EX20 this immediately yields,
for every fixed even \(n\) and compact coefficient array,
\[
 \begin{split}
 &|b_a|^n\sum_{\mathbf y}\prod_i|f_i(ay_i)|G_{\mathbf y}
   \mathbb E_{\mathbf y}
       \left|\mu_{K_H}[T_{a,H}(E)-T_a^0(E)]\right|\\
 &\hspace{8mm}\le
 C_{\beta,n,\mathbf f,\mathfrak M}\,q_a^2\mathcal A(E).
 \end{split}
 \tag{HS28}
\]
Indeed each touched component is bounded by its finite edge-hit
sum in HS13, and each shifted \(h_i\) still has the uniform bound
HS26. For the target pure power the right side of a raw compact
tensor is \(O(a^{2\Delta-3})\); this is not a Ward error tending
to zero. It is an actual history-record estimate, independent of
the probability of any particular history and of its total mean
length. The free-deletion stress is controlled separately by
HS16--HS19; HS28 does not replace its actual mean by the original
vacuum mean.

There is a sharper useful weighting when a later experiment pays
one squared attachment at each queried vertex. Let \(h_\psi\) be
HS26 for a fixed Schwartz test \(\psi\). For two nonnegative
physical source tests \(f,g\), HS27 gives
\[
 \begin{split}
 &b_a^2\sum_{y,z}f(ay)g(az)G(y,z)\,
      \mathbb E_{y,z}\sum_{x\in V_H}h_\psi(x)^2
          \le \sum_x h_f(x)h_g(x)h_\psi(x)^2.
 \end{split}
 \tag{HS29}
\]
For all queried endpoints, replace \(h_\psi(x)^2\) by itself
plus its six neighbor translates on the right. No denominator
has been introduced. If the pair-source experiment is normalized
by \(V_a(f,g)=\mu[\Phi_a(f)\Phi_a(g)]>0\), its probability-budget
bound is the displayed right side divided by that exact \(V_a\).
No lower bound on \(V_a\) follows from M0. For zero total weight
the unnormalized experiment contributes zero.

This is a deterministic query-budget corollary. If an independently
proved spin-record theorem is applied after drawing the history, its
conditional spin law must be the fresh \(\mu_{K_h}\) in EX25.
HS29 makes no claim about the original spins conditional on a
current-selected event. In particular no undeclared conditional
spin law is used in its proof.

For completeness the scale of HS29 can be computed precisely.
Under the additional full-small-mesh pure-power premise used for
HS25, \(G\le C(1+|x|)^{-2\Delta}\), and for every Schwartz \(f\),
\[
 h_f(x)\le C_fa^\Delta(1+|ax|)^{-2\Delta},
 \qquad
 \sum_xh_f(x)h_g(x)h_\psi(x)^2
                        \le C_{f,g,\psi}a^{4\Delta-3}.
 \tag{HS30}
\]
To prove the first line, write the lattice convolution as
\(|b_a|a^{2\Delta-3}\) times
\(a^3\sum_y(a+|ax-ay|)^{-2\Delta}|f(ay)|\).
Because \(2\Delta<3\), the singular lattice shell sum is uniformly
integrable. Split at \(|ay|=|ax|/2\) and use a Schwartz decay
weight of order greater than \(3+2\Delta\) on the complementary
part. This bounds the last sum by \(C_f(1+|ax|)^{-2\Delta}\).
The second line follows because \(8\Delta>3\) makes the product
integrable and its lattice sum is \(O(a^{-3})\). Fixed neighbor
shifts change the constants only.
For a fixed mesh, the original IR bound and the same convolution
argument with exponent one already make HS29's far tail finite.
The all-small-mesh rate HS30 is a stronger statement with stronger
premises. It is not \(o(1)\) for \(\Delta\le3/4\).

## 6. Failure record and the next signed estimate

1. Centering the history score by its true mean leaves
   \(\partial_e\log G_B\) in HS8. Centering by a vacuum mean
   and declaring the result a martingale would remove this
   nonzero source response; HS7 gives an actual NN witness.
2. In coupling coordinates the queried odd-parity contact is
   negative. Neither Fisher positivity nor the ordinary spin
   covariance of the free remainder allows it to be omitted.
   Equal-index physical products and distinct-edge factorial
   insertions have different contact rules.
3. Zero queries do not lie on an occupied trail. Their queried
   endpoint is visited, while the other endpoint only has the
   fixed-neighbor bound in HS13. This is why no occupancy-only
   deletion rule is used.
4. The first candidate radius-to-query estimate used the deterministic
   bound \(O(R^3)\), giving only
   \(N^{-(2\alpha-2)/3}\) in the full-power case. HS24 improves it
   by the actual local query mean. The deterministic version is
   retained in HS23 because it requires only sampled scales.
5. Completion, finite fractional moments, finite mean dose, and
   a small mesh-scaled dose are distinct. HS23 proves the first;
   HS25 has its displayed additional consequences. The
   Wasserstein/MD budget cannot be assigned the value
   \(O(a^{-1})\) from endpoint distance or from completion alone.
6. Four attachments make distant queries locally summable, including
   for the recorded tensor, without finite mean length. The
   raw contraction still contains \(\mathcal A(E)\), and a
   mesh-dependent source mixture has its own source sums.
   The \(R^{-1}\) in HS19 uses a lattice radius and does not
   change the SCT order of limits.
7. Bounds on positive pair covariances cannot be angularly subtracted
   to manufacture a bound by the angular difference of their
   majorants. That would require new control of the actual
   connected fusion. HS15 uses absolute sums and displays this
   remaining loss.
8. The positive fresh-spin mixture is still not the signed
   \(\sigma_B\) spin insertion. EX27 applies unchanged:
   for nonempty even \(B\), evaluating that purported positive
   spin law on \(\sigma_B\) would give \(1/G_B>1\).
9. A new route now has a concrete quantitative interface: keep
   the signed local record together with the actual free-deletion
   stress, and estimate their source derivative/curvature before
   taking a raw absolute sum. HS4--HS8 specify the compensator;
   HS13 and HS16 specify source-controlled positive envelopes.
   Their cancellation and one common finite nonzero \(Z_T\)
   remain to be proved.

The original fixed pure power, full real-mesh field and all moments,
non-Gaussianity, complete scalar OS package, and every finite-admissible
Möbius transformation remain the joint target. No value of the critical
exponent and no Ward normalization is inferred here.

## 7. Sources, actual reading, and collaboration

The author read the exact current repository guide from the root-supplied
remote blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a in its complete
local checkpoint, and read the owned ENTRY.md, input/problem.md and
input/README.md completely at the stated baseline. The local shared
AGENTS.md was identified as an old copy and was not modified.
AGENTS2.md was not read. No other unit was read or modified.

The complete EX, BW and CF manuscripts were read. The first combined
BW/CF tool output was truncated; the affected ranges were explicitly
reread to the end before treating those manuscripts as read. Their
adopted inputs are EX's precise algorithm, record and finite-history RN,
BW26's real coupling derivative, and CF's finite-parity cylinder limit.
The graphical inequalities were reconstructed in HS9 and from the full
M10--M13 proof; they were not adopted from a PASS label.

Additional exact reading scopes:

* moment-transfer.md: lines 1--240, through M18 and its small-original-mesh
  qualification. The unrelated later virial discussion was not adopted.
* ward-matching-response.md: lines 1--240, including complete WM2--WM11,
  and the opening of its subsequent cumulant definition.
* sparse-upward-response.md: lines 420--597, including complete Section 7,
  its full-mesh/IR distinction, and its source record. No resolvent theorem
  from its earlier sections is a new premise of this note.
* bubble-from-spin-normalization.md: all 305 lines, returned by a read
  through line 310, including the proof of Theorem 4.1 and the same-subsequence
  qualification. Only the stated MMS derivation of a full-radius power
  and the original-radius susceptibility argument are used above.

Primary sources inspected on 2026-10-11:

* H. Duminil-Copin, Geometric representations of lattice spin models,
  Cours Peccot, version 13 May 2015,
  https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf .
  The title/version and complete finite switching/Simon and
  coupling-monotonicity passage from Lemma 5.2.1 through
  Corollaries 5.2.3--5.2.4 on printed pages 72--75 were read,
  including their recoloring and derivative proofs. Broader backbone search results
  were screening only. No infinite-current theorem or critical
  path dimension is imported.
* H. Duminil-Copin and R. Panis, New lower bounds for the (near) critical
  Ising and phi-four models' two-point functions,
  https://arxiv.org/html/2404.05700v2 , version 10 January 2025.
  The model/free-limit definitions (1.1)--(1.3), the infinity-norm
  convention, footnote 1's exact MMS comparison, and (1.6) with
  \(\beta\le\beta_c\) were read directly. Those are the external
  inequalities used here. Surrounding lower-bound and bubble-divergence
  statements were visible in retrieval but are not independently
  adopted without their proofs. The original MMS/IR papers were not
  freshly reread.

No novelty priority is claimed for classical switching, backbone
factorization, or correlation inequalities. The new work here is their
proved application to this exact EX query/record experiment, its score
contacts, and the quantitative completion and local-deletion interfaces.

The author proposed the history-score direction before receiving any
new branch theorem. Initial progress messages disclosed the direct
first-hit candidate, its simpler switching proof, and successive
improvements from a full-mesh completion condition to HS21's sampled
condition. Root later reported another branch's fresh-spin adaptive
record budget. At the HS proof freeze its proof had not been read
or used; HS29 is a standalone graph-budget inequality supplied for
that possible interface. The author subsequently read FT completely
as an operative input for the independent GR review, after both
proofs had been frozen. No FT premise was added to HS.
No member of that branch contributed a derivation to HS1--HS30.
The nonauthor review identified a full-list containment gap in the
pointwise tails and asked for a local fixed-even-degree declaration.
Its seven local corrections were applied once, preserving the first
freeze; the reviewer then checked the complete diff and closed both
items. The author has read that whole review. This ordinary review
correction is recorded separately from the earlier coordination.
No numerical experiment or old checker was run.
