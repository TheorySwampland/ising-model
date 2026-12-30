# TIP: first-color tip priority, exact current stopping, and the remaining transverse budget

Authors: Ising 3.3.2 root and batch81_late_peer. Author manuscript prepared on 2026-10-09 UTC for a new complete independent review. This text is an author derivation, not an independent review or an addition to the frozen FBR manuscript. Its proposed own-unit path is work/tip-priority-current-transverse-budget.md. No repository path, tree, commit, ref, or Forum update is part of preparing this draft. The canonical links the [complete nonauthor review](review-tip-priority-current-transverse-budget.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 0. Result, precise change of law, and limits

A common predictable query policy can keep the nominal first-current source empty or a pair throughout the original sourced-plus-vacuum experiment. It must give the first color priority whenever that color is charged. This changes the map from a sampled pair of original currents to its exposed record. It does not change the original initial pair prior, either initial current law, the physical marks, the source coefficients, or the coupling.

This manuscript proves the factorization, two actual shifted stopped probability laws, ordinary loss bound, both source-extinction totals, and first-separation restrictions for this new record law. In particular, with the notation below,
\[
0\le l_\pi\le\delta,\qquad
m_\pi=2-2\delta+l_\pi,\qquad
K_{1,\pi}(1)=m_\pi,\qquad K_{2,\pi}(1)=l_\pi.
\tag{TIP1}
\]
The first-color shift is normalized by \(c=3-2\delta\); the second-color shift is a different genuine probability law with the unchanged two-pair prior. Their normal terminal masses prove both extinction identities directly, including at the actual critical infinite-volume state. No expected stopping-time bound or unproved response uniform integrability is inserted.

The pair invariant makes the P334 transverse residual an explicit three-site conditional residual. It does not make that residual vanish, does not guarantee balanced source odds, and does not pay its original-law occupation sum. For the source-target overlap pair, the remaining one-step cost is exactly an ordinary covariance drop multiplied by an inverse square of the remaining two-point correlation. A homogeneous even cycle gives a genuine finite-graph initial-prefix calibration in which this factor diverges while the source odds stay fixed and balanced.

The new result is a policy-transfer theorem and a precise reduction of the unpaid term. It gives no positive critical fourth-deficit floor, no positive spatial capture or plane/vacuum gap, and no completion of the original non-Gaussian conformal-limit obligations. Color-symmetric interleaving, detailed macroscopic capture, and full-history total-variation lower bounds from other record laws are not transferred. Every use of a peer result, and every limited reading scope, is recorded in Section 13.

## 1. Original finite model and the new nominal policy

### 1.1 Currents, sources, and the unchanged initial normalization

Initially let \(G=(\mathcal V,\mathcal E)\) be a finite connected simple graph with free zero-field Ising law and the same finite positive coupling \(J\) on each edge, and put \(t=\tanh J\in(0,1)\). The finite algebra applies to any such graph. The critical passage in Section 6 is only for the prescribed nearest-neighbor model on \(\mathbb Z^3\), with \(J=\beta_c\), through actual increasing free boxes.

For an even vertex set \(S\), let
\[
\mathcal Z_S(H)=\sum_{\substack{\eta\subset E(H)\\\partial\eta=S}}
                    t^{|\eta|},\qquad
g_H(S)=\frac{\mathcal Z_S(H)}{\mathcal Z_\emptyset(H)},\qquad
G_H(x,y)=g_H(xy).
\tag{TIP2}
\]
Here \(xy=\{x\}\triangle\{y\}\), and all repeated labels are handled by symmetric difference. The ordered physical labels remain in every record even when a pair repeats. All vertices are retained under edge deletion, so \(G_H(x,x)=1\) even at an isolated vertex. A vertex-deleted covariance, introduced separately below, is instead extended by zero on the deleted set.

A source is feasible precisely when it has even cardinality in each connected component of \(H\). In a finite graph it then has strictly positive \(\mathcal Z_S(H)\); an infeasible numerator is zero. The full integer-current law has weights \(\prod_e J^{n_e}/n_e!\) with boundary \(S\). Its parity law is the normalized summand in TIP2. Conditional on parities, the multiplicities are independent parity-conditioned Poisson variables. These are the genuine current laws, without a spin-source tilt being treated as a probability law.

Fix \(w\ge0\), \(w\not\equiv0\), on the initial vertex set. Define
\[
X_w=\sum_xw_x\sigma_x,\quad
V=\langle X_w^2\rangle_G,\quad
\delta=-\frac{\kappa_{4,G}(X_w)}{2V^2},\quad
c=\frac{\langle X_w^4\rangle_G}{V^2}=3-2\delta,\quad
\vartheta_{ab}=\frac{w_aw_bG_G(a,b)}{V}.
\tag{TIP3}
\]
Thus \(V\ge\sum_xw_x^2>0\), \(0\le\delta\le1\), and \(1\le c\le3\), by the ordinary Lebowitz bound and \(\langle X_w^4\rangle\ge V^2\). Zero coefficients have zero prior mass. Connectedness and \(J>0\) make every initial \(G_G(a,b)\) positive; no domination claim for a disconnected initial graph is needed.

Under the original physical law, sample ordered \((a_0,b_0)\) from \(\vartheta\), then independent full currents with boundaries \((a_0b_0,\emptyset)\). The word original below refers to precisely this physical law. The policy \(\pi\) only chooses what is exposed from these currents.

### 1.2 TIP policy

Fix a vertex order and an order of the incident edges at each vertex before sampling. In infinite volume use fixed ambient orders; the finite-box orders are their restrictions. Let \(F_k\) be the \(k\) already queried edges, \(H_k=G\setminus F_k\), and
\[
S_{1,0}=a_0b_0,\quad S_{2,0}=\emptyset,\qquad
S_{j,k+1}=S_{j,k}\triangle
               \bigl(\eta_{j,e_k}\,\partial e_k\bigr).
\tag{TIP4}
\]
At a live prefix:

1. If \(S_{1,k}\ne\emptyset\), choose its first vertex \(u_k\).
2. If \(S_{1,k}=\emptyset\) and \(S_{2,k}\ne\emptyset\), choose the first vertex of \(S_{2,k}\).
3. Query the first unread edge incident to \(u_k\), reveal both parity bits synchronously, delete that edge from the remaining graph, and update both nominal source sets by TIP4.
4. Stop normally exactly when both nominal sources are empty. Write \(\tau_\pi\) for the number of answered queries.

A feasible nonempty source containing \(u_k\) cannot leave \(u_k\) isolated in the remaining graph. Thus an unread incident edge exists at every original live prefix. The edge choice uses only the observed nominal prefix and fixed orders. It does not inspect an unseen parity, an actual shifted source under a comparison law, a future nonseparation event, or the target pair introduced later. It is also independent of the numerical source weights, a useful fact for the Gaussian cutoff passage.

The same cylinder factorization and mass accounting below hold for any common deterministic target-independent nominal policy which queries an unread edge from a charged vertex and stops exactly when both nominal sources vanish. First-color priority is needed for the following additional invariant. The critical consistency argument is given for the concrete ambient-order TIP policy.

**Pair invariant.** At every prefix,
\[
                         |S_{1,k}|\in\{0,2\}.
\tag{TIP5}
\]
Initially this is true, including \(a_0=b_0\). If \(S_{1,k}=\{u,z\}\), the next edge is incident to one of these endpoints, say \(u\). An even first-color answer leaves the pair unchanged; an odd answer moves \(u\) to the other edge endpoint, or annihilates the pair when that endpoint is \(z\). If \(S_{1,k}=\emptyset\), a query made for color 2 leaves it empty or creates exactly the queried endpoint pair. This proves TIP5 for every parity sequence for which the nominal rule is run. The second source may have many points. No first-color source-shift likelihood is charged directly to its unchanged parity kernel.

### 1.3 Why the old union-priority rule does not supply TIP5

The literal older NS rule chooses the first vertex in \(S_1\cup S_2\), without first-color priority. It can create four first-color charges. In a sufficiently large cubic free box choose an interior vertex \(u\) first in the vertex order, distinct neighbors \(v,w,x\) as its first three incident queries, and an initial source \(\{u,z\}\) with all displayed vertices distinct. The answers
\[
(\eta_1,\eta_2)=(0,1),\quad(1,0),\quad(1,0)
\]
give, successively,
\[
(S_1,S_2)
=(\{u,z\},\{u,v\}),\
 (\{w,z\},\{u,v\}),\
 (\{w,z,u,x\},\{u,v\}).
\tag{TIP6}
\]
The union-priority rule keeps querying at \(u\), because color 2 keeps it charged. Removing these three incident edges from an interior degree-six vertex leaves the chosen large box connected. Each displayed residual source is even, so both-color completion partition functions are positive. This is a feasible positive-probability finite prefix, not a parity sequence selected from an impossible sector.

TIP changes the second of those subsequent edge choices. Therefore \(\mu_\pi\), the original currents pushed forward by TIP, is a new record law. No equality \(\mu_\pi=\mu_{\rm old}\) is asserted. The initial physical law is nevertheless exactly the same.

## 2. Common-prefix factorization and the actual vacuum remainder

Let \(\beta_k\) be an admissible nominal prefix: its two original physical labels, the ordered queried edges, and both observed parity bits. Write
\[
T(\beta_k)=\prod_{e\in F_k}t^{\eta_{1,e}+\eta_{2,e}}.
\]
Every completion agreeing with this finite prefix makes the same policy choices until its end. The stopping condition and every previous edge choice depend only on the prefix. Consequently the unobserved parities factor into two independent source-constrained parity laws on \(H_k\), with sources \(S_{1,k},S_{2,k}\). Summing their completions and cancelling the original \(G_G(a_0,b_0)\) in the pair prior gives
\[
\boxed{\quad
\mu_\pi(\beta_k)
=\frac{w_{a_0}w_{b_0}}{V}\,
 T(\beta_k)\,
 \frac{\mathcal Z_{S_{1,k}}(H_k)
       \mathcal Z_{S_{2,k}}(H_k)}
      {\mathcal Z_\emptyset(G)^2}.
\quad}
\tag{TIP7}
\]
This is the probability of the prefix cylinder, including its physical labels, not a product of conditional probabilities guessed after conditioning on a future event.

There are at most \(|\mathcal E|\) queries in a finite graph. Original feasibility persists after every actual answer. If all edges have been exhausted, feasibility forces both nominal sources empty. Thus \(\tau_\pi\le|\mathcal E|\), and the policy ends normally. At a terminal original record,
\[
\boxed{\quad
\mu_\pi(\beta)
=\frac{w_{a_0}w_{b_0}}{V}\,
 T(\beta)\left[
       \frac{\mathcal Z_\emptyset(H_{\tau_\pi})}
            {\mathcal Z_\emptyset(G)}
          \right]^2 .
\quad}
\tag{TIP8}
\]
Conditional on this original terminal record, the unqueried full integer currents are two independent genuine vacuum currents on the same remaining edge-deleted graph. Queried multiplicities, if subsequently generated, have their independent parity-conditioned laws. This vacuum statement is under \(\mu_\pi\). At a normal stop under a shifted comparison law, the actual shifted remainder can still have source \(xy\); nominal emptiness must not be confused with an actual shifted vacuum.

The two facts needed in TIP7–8 are common predictable choices and stopping at nominal extinction. They do not require that the charged vertex be the first vertex of \(S_1\cup S_2\), or that the rule be invariant under exchanging the two colors.

## 3. Ordinary loss is still paid by the original fourth deficit

Let \(K\) be the complete positive-support component of the marked \(a_0\) in the original full union \(n_1+n_2\). A repeated source pair still retains this marked component. In the original finite experiment \(b_0\in K\): a component of a current with sources \(a_0b_0\) cannot contain exactly one of its two distinct sources.

Let \(O_k\) be the union of the revealed odd-edge components rooted at \(a_0,b_0\), with isolated marked roots retained. Inductively every nominal charge belongs to \(O_k\). A new odd answer can add only the other endpoint of an edge queried from an existing charged vertex, so it joins that endpoint to \(O_k\); an even answer adds no charge in that color. Every \(O_k\) is contained in the complete original component \(K\). Therefore every queried edge is incident to \(K\), even when both answers on that edge are zero. In particular,
\[
G\setminus K\ \subseteq\ H_{\tau_\pi}
\]
as a comparison of surviving edges, with the covariance on \(G\setminus K\) extended by zero on \(K\).

For a graph \(H\) retaining all vertices put
\[
V_H(w)=\sum_{x,y}w_xw_yG_H(x,y),\qquad
l_\pi=E_{\mu_\pi}\!\left[1-\frac{V_{H_{\tau_\pi}}(w)}{V}\right].
\tag{TIP9}
\]
Ferromagnetic correlation monotonicity gives
\[
0\le V-V_{H_{\tau_\pi}}(w)
 \le V-V_{G\setminus K}(w).
\tag{TIP10}
\]
The last variance uses restricted source coefficients and the zero extension on deleted vertices. No source is retuned.

Here is the precise standard complete-component input. Write
\(\mathcal U_4(a,b,x,y)=\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)\).
For each feasible original pair \(a,b\),
\[
G_G(x,y)-E^{ab,\emptyset}G_{G\setminus K}(x,y)
       =-\frac{\mathcal U_4(a,b,x,y)}{2G_G(a,b)}.
\tag{TIP11}
\]
For clarity about the component law, complete-component factorization first forces both crossing currents to vanish and sums exterior vacuum currents. Switching the exterior target source then gives
\[
G_G(a,b)E^{ab,\emptyset}G_{G\setminus K}(x,y)
=G_G(a,b)G_G(x,y)
  P^{ab,xy}(a\not\leftrightarrow x).
\]
The ordinary four-point switching identity is
\(\mathcal U_4=-2G_G(a,b)G_G(x,y)P^{ab,xy}(a\leftrightarrow x)\);
combining the two proves TIP11. These are the credited finite switching identities, including repeated labels and zero extension, not a new stochastic monotonicity theorem for current support.

Multiply TIP11 by the original prior \(\vartheta_{ab}\), then sum with \(w_xw_y/V\). The result is exactly
\[
E\left[1-\frac{V_{G\setminus K}(w)}{V}\right]=\delta,
\qquad\boxed{\,0\le l_\pi\le\delta\,}.
\tag{TIP12}
\]
Only the charged-origin property of the new policy was used in comparing the query graph with this original complete component. The old first-charged-vertex priority was not used. The critical and Gaussian passages for TIP11–12 are justified in Section 6.

## 4. Two normalized shifted laws on the new stopped-prefix space

### 4.1 Their actual initial current laws

Under \(P_\pi\), augment the original experiment with an independent ordered target pair \((x,y)\sim\vartheta\). Its initial four-mark law is
\(P_0=\vartheta_{a_0b_0}\vartheta_{xy}\).
Define two comparison experiments before imposing any stopping rule:

- \(Q_{1,\pi}\) samples the four marks with probability
\[
 \frac{w_{a_0}w_{b_0}w_xw_y
             g_G(a_0b_0xy)}{cV^2},
\]
  then independent genuine currents with actual boundaries
  \((a_0b_0xy,\emptyset)\).
- \(Q_{2,\pi}\) samples the same four-mark prior \(P_0\) as \(P_\pi\), then independent genuine currents with actual boundaries \((a_0b_0,xy)\).

The first prior sums to one because \(\langle X_w^4\rangle=cV^2\). The second is a product of two normalized original pair priors. Every source insertion is even, with repeated labels handled by symmetric difference. Both experiments run the same nominal TIP policy, initialized at \((a_0b_0,\emptyset)\). They do not initialize the nominal sets at their actual shifted boundaries.

At any observed nominal prefix define the following common stop \(\mathsf T\):

1. If both nominal sources are empty, stop normally.
2. Otherwise compute the next TIP edge \(e_k\). If deleting it would disconnect the target labels \(x,y\) in the actual remaining graph \(H_k\), stop before revealing either parity on that edge.
3. Otherwise reveal both parities and update the nominal sets.

Let \(E_{\rm sep}\) denote case 2. Deleting edges cannot reconnect a pair, and the initial graph is connected. Thus before and at this stopped prefix the target labels are in the same component. The test uses a deterministic remaining graph and the chosen next edge; it does not condition on future current answers or on future nonseparation. Under \(P_\pi\), the complete original TIP path is still defined, and \(\mathsf T\le\tau_\pi\). Under a shifted law no continuation after the pre-separation stop is identified with an original completed record.

### 4.2 Common support and exact finite-cylinder densities

Suppose a next edge will actually be answered before \(\mathsf T\). Its deletion leaves \(x,y\) in the same component. For every proposed parity answer, toggling \(xy\) consequently preserves the parity of the source count in every component of the new remaining graph. Original and shifted componentwise source feasibility agree on that branch. Inductively, the shifted experiment never observes an originally forbidden answer before this stop. This also ensures a nominal charged vertex has an unread incident edge.

Write, at an original feasible prefix,
\[
r_{j,k}^{xy}
   =\frac{g_{H_k}(S_{j,k}\triangle xy)}
          {g_{H_k}(S_{j,k})},
\qquad b^{xy}=G_G(x,y).
\tag{TIP13}
\]
At a live or terminal common stopped prefix these ratios are positive and finite. Elsewhere on the complete original path a target already disconnected in \(H_k\) has numerator zero, which is useful when summing occupations.

The finite-cylinder weight of \(Q_{1,\pi}\), through an admissible answered prefix before stopping, is
\[
 \frac{w_{a_0}w_{b_0}w_xw_y}{cV^2}
 T(\beta_k)
 \frac{\mathcal Z_{S_{1,k}\triangle xy}(H_k)
       \mathcal Z_{S_{2,k}}(H_k)}
      {\mathcal Z_\emptyset(G)^2}.
\]
For \(Q_{2,\pi}\) it is the same expression without \(c\), with the two residual numerators replaced by
\(\mathcal Z_{S_{1,k}}(H_k)\mathcal Z_{S_{2,k}\triangle xy}(H_k)\).
Compare with TIP7 times \(\vartheta_{xy}\). This proves
\[
\boxed{\quad
Z_{1,k\wedge\mathsf T}
=\frac{dQ_{1,\pi}}{dP_\pi}\Big|_{\mathcal F_{k\wedge\mathsf T}}
=\frac{r_{1,k\wedge\mathsf T}^{xy}}{c\,b^{xy}},
\qquad
Z_{2,k\wedge\mathsf T}
=\frac{r_{2,k\wedge\mathsf T}^{xy}}{b^{xy}}.
\quad}
\tag{TIP14}
\]
The filtration includes all four marks, the answered prefix, and the common stopping flag. Initially,
\[
 Z_{1,0}=\frac{g_G(a_0b_0xy)}
                   {cG_G(a_0,b_0)G_G(x,y)},\qquad Z_{2,0}=1.
\tag{TIP15}
\]
The first-color nominal source is empty or a pair, but its actual \(Q_1\) residual is \(S_1\triangle xy\), which can have four points. Using an actual \(Q_1\) charged vertex instead would define a different policy and would not be justified by these cancellations.

In a finite graph both stopped laws terminate within \(|\mathcal E|\) answered queries. Thus TIP14 also gives the terminal Radon–Nikodym derivatives. Section 6 proves the same assertion by countable finite terminal cylinders at criticality. Consequently, at every fixed source for which the laws below are defined,
\[
Z_{j,k\wedge\mathsf T}
   =E_{P_\pi}[Z_{j,\mathsf T}\mid\mathcal F_{k\wedge\mathsf T}],
\qquad
E_{P_\pi}Z_{j,\mathsf T}=1.
\tag{TIP16}
\]
This is a genuine terminal probability likelihood. Its fixed-source uniform integrability is a consequence of the terminal density, not an assumed terminal \(L^p\) estimate.

### 4.3 Normal mass and extinction mass

At a normal stop both nominal sources are empty, so
\(r_{1,\mathsf T}^{xy}=r_{2,\mathsf T}^{xy}
 =G_{H_{\tau_\pi}}(x,y)\).
An original terminal path contributes to the common normal stop precisely for targets that never separated. Targets already separated have zero terminal covariance, so they can be included in the covariance sum without altering it. TIP14 gives
\[
\boxed{\begin{aligned}
 Q_{1,\pi}(E_{\rm sep}^c)&=\frac{1-l_\pi}{c},&
 Q_{1,\pi}(E_{\rm sep})&=\frac{c-1+l_\pi}{c},\\
 Q_{2,\pi}(E_{\rm sep}^c)&=1-l_\pi,&
 Q_{2,\pi}(E_{\rm sep})&=l_\pi.
\end{aligned}}
\tag{TIP17}
\]
In contrast, \(P_\pi(E_{\rm sep})\) is the original cut mass defined next and need not equal \(l_\pi\). The two comparison laws are not interchangeable: \(Q_1\) has a changed four-mark prior and a first-color shift, whereas \(Q_2\) has the original two-pair prior and a second-color shift.

## 5. Both response telescopes and all first-separation restrictions

For a live original prefix let \(\mathscr S_k\) be the ordered target pairs which are connected in \(H_k\) and become disconnected when \(e_k\) is removed. This set is empty at a nonbridge. At a bridge it consists of pairs in the queried component whose two labels lie on opposite sides after deletion. Put
\[
R_{j,k}=\sum_{x,y}w_xw_y r_{j,k}^{xy},\qquad
d_{j,k}=\sum_{(x,y)\in\mathscr S_k}w_xw_y r_{j,k}^{xy}.
\tag{TIP18}
\]
At a fixed prefix every denominator is positive; all sums are finite in the finite model.

For any source \(S\) on \(H\), with \(D=H-e\), the parity recurrence is
\[
 \mathcal Z_S(H)=\mathcal Z_S(D)
                 +t\mathcal Z_{S\triangle\partial e}(D).
\tag{TIP19}
\]
At a nonbridge, both original parity branches are feasible, and TIP19 applied to the shifted numerator shows that the conditional mean of each target ratio is unchanged. At a bridge there is a unique feasible original bit. For a target on one side, the shifted source forces that same bit and the ratio is unchanged. For a target straddling the bridge, the shifted source forces the opposite bit; the actual original branch then has zero shifted numerator. The full pre-query ratio, rather than an undefined \(0/0\), is lost. Therefore
\[
\boxed{\quad
 E_{\mu_\pi}[R_{j,k+1}\mid\mathcal F_k]
            =R_{j,k}-d_{j,k}\quad(k<\tau_\pi).
\quad}
\tag{TIP20}
\]
The other color's independent conditional parity kernel sums to one in this computation. No color symmetry or fixed union-priority ordering is used.

A target pair can separate at most once. If \(s_\pi(x,y)\) is that first-separation index along the complete original path, with \(s_\pi=\infty\) when absent, the pathwise extinction sum is
\[
X_{j,\pi}:=\sum_{k<\tau_\pi}d_{j,k}
 =\sum_{s_\pi(x,y)<\infty}
       w_xw_y r_{j,s_\pi(x,y)}^{xy}.
\tag{TIP21}
\]
Initially \(E_{\mu_\pi}R_{1,0}=cV\) and \(R_{2,0}=V\). At original normal extinction \(R_{1,\tau_\pi}=R_{2,\tau_\pi}=V_{H_{\tau_\pi}}(w)\). Finite-graph telescoping in TIP20 consequently gives
\[
\boxed{\quad
\frac{E_{\mu_\pi}X_{1,\pi}}{V}
     =c-1+l_\pi=:m_\pi=2-2\delta+l_\pi,\qquad
\frac{E_{\mu_\pi}X_{2,\pi}}{V}=l_\pi.
\quad}
\tag{TIP22}
\]
At criticality these expectations are instead verified directly by TIP17 and countable stopped cylinders, as explained below; no optional limit of the unbounded \(R_{j,k}\) is presumed.

Define finite measures on the space of distinguished first-separation prefixes. For a nonnegative measurable function \(f\) of that prefix, its four marks, and its predictable next edge, set
\[
\begin{aligned}
L_\pi(f)
 &=\frac1V E_{\mu_\pi}
       \sum_{s_\pi(x,y)<\infty}w_xw_yG_G(x,y)\,f,\\
K_{j,\pi}(f)
 &=\frac1V E_{\mu_\pi}
       \sum_{s_\pi(x,y)<\infty}w_xw_y
                    r_{j,s_\pi(x,y)}^{xy}\,f.
\end{aligned}
\tag{TIP23}
\]
The density identities give all of the following on that same stopped-prefix space:
\[
\boxed{\begin{aligned}
L_\pi(f)&=E_{P_\pi}[1_{E_{\rm sep}}f],\\
K_{1,\pi}(f)&=cE_{Q_{1,\pi}}[1_{E_{\rm sep}}f],\\
K_{2,\pi}(f)&=E_{Q_{2,\pi}}[1_{E_{\rm sep}}f],\\
dK_{j,\pi}&=\frac{r_{j,s}^{xy}}{G_G(x,y)}\,dL_\pi,\\
K_{1,\pi}(1)&=m_\pi,\qquad K_{2,\pi}(1)=l_\pi.
\end{aligned}}
\tag{TIP24}
\]
For arbitrary signed tests these identities apply whenever the required integral is absolutely integrable. They are not identities between the shifted laws and functions of unobserved original future completions.

The cut measure uses the original \(G_G(x,y)\), not \(G_{H_s}(x,y)\). If a target separates, its terminal covariance is zero. Correlation monotonicity for the remaining targets gives the pathwise comparison
\[
\sum_{s_\pi(x,y)<\infty}w_xw_yG_G(x,y)
 \le V-V_{H_{\tau_\pi}}(w).
\]
Thus
\[
\boxed{\quad d_{{\rm cut},\pi}:=L_\pi(1)
       =P_\pi(E_{\rm sep})\le l_\pi\le\delta.\quad}
\tag{TIP25}
\]
It need not equal the total variance loss, since nonbridge deletions can decrease a surviving two-point correlation without separating its labels.

Finally, the ordinary edge losses telescope under the new policy:
\[
\Delta_k^{xy}=G_{H_k}(x,y)-G_{H_k-e_k}(x,y)\ge0,\qquad
\sum_{k<\tau_\pi}\sum_{x,y}w_xw_y\Delta_k^{xy}
                  =V-V_{H_{\tau_\pi}}(w).
\tag{TIP26}
\]
This is a pathwise finite sum and will remain a pathwise finite sum after critical finiteness is proved. It is the account used for the transverse payment in Section 8.

If \(m_\pi=0\), the first-color separation response has zero mass and is not normalized by dividing by \(m_\pi\). If \(m_\pi>0\), terminal absolute continuity in TIP14 implies \(d_{{\rm cut},\pi}>0\). If \(l_\pi=0\), then \(K_{2,\pi}=0\) and \(L_\pi=0\); absolute continuity in TIP24 also gives \(m_\pi=0\) and hence \(c=1\). No density with a zero cut measure is used to define a normalized response. All of these are consequences of the new stopped probability laws.

## 6. Actual critical currents, finite stopping, and the original Gaussian cutoff

The limits in this section are part of the policy-transfer theorem. They do not invoke an old-policy stopping theorem. The only nontrivial external critical input is the established no-infinite-component statement for two independent sourceless currents at the exact critical nearest-neighbor coupling in dimension three. Its source and the primary-reading boundary are specified below.

### 6.1 Fixed finite sources and the full current components

The ADS critical-continuity and current results, in the precise form reconstructed in the fully read CRE and KS sources, give the following input. At \(J=\beta_c\), the free and plus spin states agree, their local current laws agree, and the union of two independent free sourceless full currents has only finite components almost surely. The conversion matters: the displayed ADS nonpercolation theorem is for free times plus currents; critical continuity and equality of the local current laws are used before applying it to two free currents. This gives no quantitative radius tail.

The extension from sourceless currents to each fixed finite even source is elementary and is included here. Choose a finite edge set \(\gamma\) with \(\partial\gamma=S\), and for a sourceless parity \(\xi\) put
\[
R_\gamma(\xi)=\prod_{e\in\gamma}t^{\,1-2\xi_e}.
\]
The finite parity toggle is a bijection, and hence
\[
E_{\ell^\emptyset}R_\gamma=g_G(S),\qquad
E_{\ell^S}F(\eta)
 =\frac{E_{\ell^\emptyset}
       [R_\gamma(\xi)F(\xi\triangle\gamma)]}{g_G(S)}.
\tag{TIP27}
\]
The denominator is positive: paths pairing the fixed sources give a strictly positive finite-subgraph lower bound. The density in TIP27 is bounded above and below by positive constants for this fixed \(\gamma\). Passing first on finite cylinders gives the same infinite-source law, and equality of probability measures then extends it to bounded measurable functions.

Conditional on both parities, the full positive-support union is distributed as
\[
(\eta_1\cup\eta_2)\cup\zeta,
\qquad \zeta_e\ \hbox{independent Bernoulli}(t^2).
\tag{TIP28}
\]
When both currents are even on an edge, both vanish with probability
\(\operatorname{sech}^2J=1-t^2\); an odd edge is already forced open. This proves TIP28 directly from the genuine conditional multiplicities.

Tilt two sourceless parities by their two bounded fixed-source path densities, use the same independent decoration, and toggle the two finite path sets. Tilting preserves the almost-sure finiteness event. Changing finitely many edges in a locally finite graph all of whose components are finite can join only finitely many finite components, and cannot create an infinite one. Thus the complete union has only finite components under every fixed pair of finite source sets, including the actual sources of \(P_\pi,Q_{1,\pi},Q_{2,\pi}\). The constants in the path densities are not uniform in the lengths of those paths; no uniform source-scale tail is inferred.

### 6.2 Actual prefix laws from local spin limits

For a fixed even source \(S\), finite edge set \(F\), and \(T\subseteq F\), the exact parity character formula is
\[
E^S_G[(-1)^{|\eta\cap T|}]
 =\frac{\left\langle\sigma_S
       \exp\!\left(-2J\sum_{e=ij\in T}\sigma_i\sigma_j\right)
                    \right\rangle_G}{g_G(S)}.
\tag{TIP29}
\]
It follows by changing \(J\) to \(-J\) on \(T\) in the unnormalized current sum. No ferromagnetic inequality is applied to that auxiliary sign-flipped partition expression. The right side is a bounded local spin expectation divided by a fixed positive correlation. Free-box spin convergence and finite Fourier inversion therefore give convergence of every fixed sourced parity cylinder. Independent products and the finite independent decoration in TIP28 preserve that convergence.

For an actual finite deletion set \(F\), let
\[
M_F(\sigma)=\exp\!\left(-J\sum_{e=ij\in F}\sigma_i\sigma_j\right),
\qquad
B_F=(\cosh J)^{|F|}\langle M_F\rangle_G.
\]
The actual free state on \(H=G\setminus F\) is the bounded positive local tilt
\[
\langle f\rangle_H=\frac{\langle fM_F\rangle_G}{\langle M_F\rangle_G}.
\tag{TIP30}
\]
In finite volume
\(B_F=\mathcal Z_\emptyset(H)/\mathcal Z_\emptyset(G)\);
the spin partition and the removed cosh factors give exactly this relation. In infinite volume the formula defines a finite positive number without invoking an infinite partition sum.

Consequently TIP7 has the following literal infinite-volume cylinder meaning:
\[
\mu_\pi(\beta_k)
=\frac{w_{a_0}w_{b_0}}{V}\,
 T(\beta_k) B_{F_k}^2
 g_{H_k}(S_{1,k})g_{H_k}(S_{2,k}),
\tag{TIP31}
\]
first for finite support \(w\). The corresponding shifted formulas replace the same residual correlation factors as in Section 4. A feasible fixed residual source is positive by finite paths within each of its components; an odd component has zero correlation. These facts can also be read directly from the free limits in TIP30. Thus all feasibility comparisons and density cancellations continue to use the actual edge-deleted critical correlations.

### 6.3 Almost-sure finiteness under all three physical laws

Under the original law, the charged-origin argument of Section 3 puts every query origin in the complete component of \(a_0\), which is finite almost surely by Section 6.1. In a locally finite lattice there are only finitely many edges incident to that finite set. Each is queried at most once, so \(\tau_\pi<\infty\) almost surely.

Under either shifted law, \(a_0,b_0\) need not belong to the same complete component. Use the union of their two complete components instead. The algebraic induction that every nominal charge lies in an already revealed odd component rooted at \(a_0,b_0\) is independent of the actual source sets. Every query origin before the common stop is therefore in that finite union. Before the stop, common feasibility has already been proved in Section 4.2, so a live nominal charged vertex cannot run out of unread incident edges without triggering normal or pre-separation stopping. No edge is queried twice. Thus \(\mathsf T<\infty\) almost surely under both \(Q_1\) and \(Q_2\).

This argument is conditional on each fixed collection of physical marks. A countable probability mixture of those fixed-mark laws still has almost-sure finiteness. It does not require averaging the possibly large path-density constants, and it does not prove \(E\tau_\pi<\infty\) or \(E_{Q_j}\mathsf T<\infty\).

### 6.4 Countable terminal cylinders and exact critical identities

Use one common countable record space: the physical marks, the finite ordered list of answered edges and parity bits, and the normal/separation flag, with the predictable next edge retained at a separation stop. Do not append the outer box itself as a new record label. In each model the remaining graph is computed from its initial graph and that finite edge list.

For a fixed candidate record, all TIP decisions eventually agree along increasing free boxes. Its finitely many vertices and their incident edge orders stabilize. A connectivity test after finitely many deletions also stabilizes: an infinite-graph connection has a finite witnessing path contained in every sufficiently large box; a connection absent in the infinite graph is absent in every subgraph. Normal extinction is determined by the finite nominal parity record. Hence the record event is eventually the same finite parity cylinder, or is eventually inadmissible, and its probability converges by TIP29–31 and the finite-mark prior formulas.

The limiting laws are probability distributions on finite records, because Section 6.3 proved almost-sure termination independently under all three physical laws. Pointwise convergence of masses on a countable set to a distribution of total mass one implies total-variation convergence: first retain a finite set of limit atoms of mass at least \(1-\varepsilon\), sum convergence there, and bound both remaining tails. This proves the complete original-record and common stopped-record limits for each fixed finite source support. It uses no expected record length.

Sum the critical finite terminal cylinders directly. The ratios in TIP14 are their actual mass ratios, so \(dQ_{j,\pi}=Z_{j,\mathsf T}\,dP_\pi\) and TIP16 hold at this fixed source. The normal masses are exactly TIP17. On separation atoms the same mass cancellation gives TIP24. By Tonelli, their nonnegative sums equal the pathwise extinction sums TIP21. Thus TIP22 holds at criticality with finite expectations, without passing an unbounded response through optional stopping or assuming uniform integrability of \(R_{j,k}\).

The ordinary loss functional is bounded in \([0,1]\). For a fixed finite record its finite-box correlations converge by TIP30. Finite-atom truncation therefore also passes its expectation and TIP26. This is convergence of bounded functions that can depend on the initial box through their correlations; the remaining graph itself was not silently treated as a fixed record label.

For completeness, the complete-component identity TIP11 passes by the same finite-atom method. Record the finite complete decorated component rooted at \(a_0\), with the needed parity/decoration labels. Each fixed outcome is a finite cylinder: prescribe its internal support and the absence of support on its finite edge boundary. Section 6.1 gives total mass one on these finite outcomes, so their laws converge in total variation. For a fixed component \(K\), deleting all its incident edges is a finite local tilt. Its zero-extended covariance converges by TIP30 and is bounded by one. Finite source sums and finite-atom truncation now pass TIP11–12. This is the CRE fixed-root mechanism, reproduced here for the original single-pair experiment; it is not monotonicity of sourced odd-edge occupation under volume enlargement.

### 6.5 Restoring the full original Gaussian at a fixed real width

Let \(w\) now be any fixed nonzero nonnegative \(\ell^1(\mathbb Z^3)\) source; the prescribed full Gaussian at any fixed real width is included. Put \(W=\sum_xw_x<\infty\), \(w^{(M)}=w1_{B_M}\), \(W_M=\sum_{B_M}w_x\), and \(\alpha_M=W-W_M\downarrow0\). All spin moments and target sums use the original coefficients; truncation is only a limit device.

For a fixed current model, the one-pair prior for \(w^{(M)}\) is exactly the prior for \(w\) conditioned on both labels lying in \(B_M\). The \(P_0\) and \(Q_2\) four-mark priors are exactly conditioned on all four labels lying there. The \(Q_1\) prior has the same property, since its normalizer is
\[
c_MV_M^2=\left\langle X_{w^{(M)}}^4\right\rangle,
\]
the restricted sum of its original nonnegative four-mark weights. The conditional current kernels at fixed marks, the TIP choices, and the target-dependent stopping rule do not depend on the numerical coefficients \(w\). Thus each complete-record law for the truncated source is the corresponding full-mark law conditioned on retained marks. Its total-variation error is at most the discarded prior mass, regardless of the stopping time.

These tails are also uniform in the outer box once it contains a fixed \(z_0\) with \(w_{z_0}>0\). Set \(v_0=w_{z_0}^2\); then \(V\ge v_0\) and \(cV^2\ge v_0^2\) in every such box. Since every relevant spin correlation lies in \([0,1]\), the discarded masses are bounded by
\[
\begin{array}{c|c}
\text{prior} & \text{mass with a discarded label}\\ \hline
\text{one original pair} & 2W\alpha_M/v_0\\
P_0\text{ or }Q_2\text{ four marks} & 4W\alpha_M/v_0\\
Q_1\text{ four marks} & 4W^3\alpha_M/v_0^2 .
\end{array}
\tag{TIP32}
\]
Each bound can be clipped at one. For \(Q_1\), use
\(W^4-W_M^4\le4W^3\alpha_M\); for the product prior use the two-pair union bound. The bounds depend on the fixed source, not on a mean lifetime.

Moreover, uniformly over all edge-deleted graphs or zero-extended vertex-deleted graphs,
\[
|V_H(w)-V_H(w^{(M)})|
             \le W^2-W_M^2\le2W\alpha_M.
\tag{TIP33}
\]
The spin variables \(X_{w^{(M)}}\) converge uniformly to \(X_w\), with absolute value at most \(W\), so their second and fourth moments, \(V_M,\delta_M,c_M\), converge to the original \(V,\delta,c\).

One may therefore first fix \(M\), take actual free boxes to infinity by Section 6.4, and then let \(M\to\infty\). Alternatively, in an increasing free box retain \(w\) on that whole box: choose \(M\) so that the uniform tails TIP32–33 are small, then enlarge the outer box for this fixed \(M\). The triangle inequality gives the same complete-record limit for that actual increasing-box experiment. This justifies the diagonal volume/source cutoff at each fixed original Gaussian width. It does not justify a prescribed box size proportional to a simultaneously growing width.

The countable infinite-mark priors normalize by the actual second and fourth moments; conditional currents exist for each fixed finite set of marks. Their countable mixtures terminate almost surely by Section 6.3. Formula TIP31 and both shifted cylinder formulas remain valid. Summing their terminal atoms again proves TIP14–26 directly for the full source. No domination of unbounded response ratios through a source cutoff is needed. At a fixed prefix those ratios and all their target sums are finite because \(g_H(S_j)>0\) and \(W<\infty\); their time sums are evaluated through nonnegative terminal masses, not through an assumed uniform bound on the denominators.

All conclusions in this section are at the exact original critical coupling and at each fixed real source width. They give no rate uniform in width, no growing-scale rooted-radius estimate, and no transfer of a different policy's color-symmetric or macroscopic capture events.

## 7. Nonbridge information under the new law

The following is the proper stopped-source information mechanism of N22 and PPI, now applied only after the new-law proof above. It is not claimed as a new normalization or entropy-chain construction.

At a query answered before \(\mathsf T\), the second-color conditional law under \(Q_1\) is identical to that under \(P_\pi\); conditional independence of the two colors follows from the actual prefix factorization. If the edge is a bridge, it does not separate \(x,y\), by the stopping rule. Both first-color laws therefore force the same parity. Their full two-color conditional kernels agree and their likelihood does not change. The pre-separation bridge answer itself is never exposed.

At a nonbridge let \(H=H_k\), \(D=H-e\), \(e=uv\), and \(S=S_{1,k}\). Set
\[
\begin{gathered}
\gamma=G_D(u,v),\quad a=g_D(S),\quad b=g_D(S\triangle uv),
\quad N=a+tb,\\
a_{xy}=g_D(S\triangle xy),\quad
b_{xy}=g_D(S\triangle uv\triangle xy),\\
p=\frac{tb}{N},\qquad
q=\frac{tb_{xy}}{a_{xy}+tb_{xy}},\qquad
r=\frac{a_{xy}+tb_{xy}}{N}.
\end{gathered}
\tag{TIP34}
\]
Here \(a,b,N>0\) and \(0<\gamma<1\). At an active stopped-law target both shifted numerators are positive. When a target already lies in different components, both are zero; assign \(r=0\) and the weighted costs below zero, without defining a probability by \(0/0\).

The first-color answer laws are precisely \({\rm Ber}(p)\) and \({\rm Ber}(q)\), so their two-color conditional total variation is \(|q-p|\), and their conditional relative entropy is \(d_{\rm Ber}(q\Vert p)\). Queried integer multiplicities can be added using the same parity-conditioned kernel under both laws and add no entropy. Define the extended nonnegative costs
\[
\mathcal I_\pi
 =E_{Q_{1,\pi}}\sum_{\substack{k<\mathsf T\\e_k\ {\rm nonbridge}}}
                      d_{\rm Ber}(q_k\Vert p_k),
\qquad
\mathcal J_\pi
 =E_{Q_{1,\pi}}\sum_{\substack{k<\mathsf T\\e_k\ {\rm nonbridge}}}
                      |q_k-p_k|.
\tag{TIP35}
\]
The actual finite-history chain rule, followed by increasing finite-prefix sigma-fields, gives
\[
\boxed{\quad
D(Q_{1,\pi}^{\mathsf T}\Vert P_\pi^{\mathsf T})
       =D(Q_{1,0}\Vert P_0)+\mathcal I_\pi .
\quad}
\tag{TIP36}
\]
All terms are interpreted as nonnegative extended quantities; no subtraction of two infinities is used. The finite-prefix sigma-fields generate the countable terminal record. The relative entropy identity follows from finite-partition approximation, and the right-hand time sum passes by monotone convergence. It does not assert continuity of entropy in an outer-volume limit.

For a fixed original Gaussian, \(D(Q_{1,0}\Vert P_0)<\infty\). Indeed,
\(g_G(a_0b_0xy)\le1\), \(c\ge1\), and the original nearest-neighbor path bound gives
\[
\log^+ Z_{1,0}
 \le |\log t|\bigl(|a_0-b_0|_1+|x-y|_1\bigr).
\]
The four-mark \(Q_1\) weights are bounded by \(w_{a_0}w_{b_0}w_xw_y/V^2\), and a fixed Gaussian has finite first absolute moment. More general fixed \(\ell^1\) weights need not have that moment; TIP36 still holds in its extended form.

The coarse graining to \(E_{\rm sep}\), together with TIP17 and TIP25, gives for \(0<\delta\le1\)
\[
D(Q_{1,\pi}^{\mathsf T}\Vert P_\pi^{\mathsf T})
 \ge \frac{m_\pi}{c}\log\frac1\delta-\log2.
\tag{TIP37}
\]
This is the binary relative-entropy bound \(D\ge q\log(1/p)-h_2(q)\), with \(p=d_{{\rm cut},\pi}\le\delta\) and \(q=m_\pi/c\). The zero-mass case is handled without dividing by \(p\).

In particular, on any family of original models for which the already established initial estimate
\[
 E_{P_0}Z_{1,0}^{\,p}\le C_p,\qquad p>1,
\]
holds uniformly, TIP36–37 imply
\[
\mathcal I_\pi\ge
 \frac{m_\pi}{c}\log\frac1\delta-\log2
                 -\frac{\log C_p}{p-1}.
\tag{TIP38}
\]
The initial law is unchanged, so an actual proved bound of this form transfers literally. N22's stated example is its exact H-envelope family; this manuscript does not enlarge that family or intersect it without proof with a different small-deficit sequence. For \(\delta\to0\), \(l_\pi\le\delta\) implies \(m_\pi/c\to2/3\). A uniformly bounded initial entropy on that same family therefore forces the displayed nonbridge information to grow.

PPI also proves a finer additive comparison between success-conditioned response entropy and the original predictable cost, using \(r_{\mathsf T}\le G_G(x,y)\le r_0\) on normal completion. Its proper nominal-source stop and this credited normalization mechanism were personally read as specified in Section 13. The present theorem uses the unconditional \(Q_1\) chain TIP36 and does not import PPI's later H-family estimates, its full review, or another policy's response-capture statements. Nor does \(\mathcal J_\pi\) in TIP35 denote the total variation of full record laws; that requires a separate history argument.

## 8. Canonical and transverse local payment, with the correct determinant coefficient

The following local algebra is credited to P334 P and T-v2. It is rederived so the exact quantities under the new record law can be checked.

At the nonbridge setup TIP34, put
\[
g=G_D(x,y),\quad h=g_D(uv\triangle xy),\qquad
\Delta^{xy}=G_H(x,y)-G_D(x,y)
               =\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
\tag{TIP39}
\]
The identity follows by restoring the deleted edge in the spin partition; the sign is GKS. GKS also gives \(a\ge\gamma b\) and \(b\ge\gamma a\). Therefore
\[
A=\frac{a-\gamma b}{1-\gamma^2}\ge0,\qquad
B=\frac{b-\gamma a}{1-\gamma^2}\ge0,\qquad
a=A+B\gamma,\quad b=A\gamma+B.
\tag{TIP40}
\]
Define canonical target numerators, their errors, and the transverse combination by
\[
a^0_{xy}=Ag+Bh,\quad b^0_{xy}=Ah+Bg,\qquad
E_{xy}=a_{xy}-a^0_{xy},\quad
F_{xy}=b_{xy}-b^0_{xy},\quad
W_{xy}=aF_{xy}-bE_{xy}.
\tag{TIP41}
\]
An endpoint-only projection always gives TIP40. It does not imply \(E_{xy}=F_{xy}=0\) jointly with the retained target.

Let
\[
\mathsf D_{xy}=a b_{xy}-b a_{xy},\qquad
\mathsf D^0_{xy}=(A^2-B^2)(h-\gamma g),\qquad
J_{xy}=r|q-p|,\quad I_{xy}=r\,d_{\rm Ber}(q\Vert p).
\]
Direct algebra gives the undivided identities
\[
\boxed{\quad
\mathsf D_{xy}=\mathsf D^0_{xy}+W_{xy},\qquad
J_{xy}=\frac{t|\mathsf D_{xy}|}{N^2}.
\quad}
\tag{TIP42}
\]
Thus it is
\[
J^0_{xy}:=\frac{t|\mathsf D^0_{xy}|}{N^2}
       =\Lambda\,\Delta^{xy},\qquad
\Lambda=\frac{|A^2-B^2|(1+t\gamma)}{N^2}
       \le t^{-2}
\tag{TIP43}
\]
that is paid. A bare inequality \(|\mathsf D^0|\le t^{-2}\Delta\) would have the wrong normalization and is not used.

For completeness, if \(A\ge B\), then
\(N\ge A(1+t\gamma)\), so
\(\Lambda\le(1+t\gamma)^{-1}\le1\).
If \(B\ge A\), then \(N\ge B(\gamma+t)\), so
\[
\Lambda\le\frac{1+t\gamma}{(\gamma+t)^2}\le t^{-2},
\]
because
\((\gamma+t)^2-t^2(1+t\gamma)
 =\gamma(\gamma+2t-t^3)\ge0\).
The all-zero case \(A=B=0\) cannot occur since \(a>0\); \(A=B>0\) has zero canonical determinant. Pure \(A=0\) and pure \(B=0\) are included.

The triangle inequality in TIP42 now gives the anchor-free local-TV payment
\[
\boxed{\quad
J_{xy}\le t^{-2}\Delta^{xy}
                    +\frac{t|W_{xy}|}{N^2}.
\quad}
\tag{TIP44}
\]
It makes no claim that the transverse term is small.

For the entropy cost, convexity of Bernoulli relative entropy as a function of its first argument gives the two endpoint secants
\[
d_{\rm Ber}(q\Vert p)\le
\begin{cases}
 \dfrac{\log(1/(1-p))}{p}\,(p-q),&q\le p,\\[1ex]
 \dfrac{\log(1/p)}{1-p}\,(q-p),&q\ge p.
\end{cases}
\tag{TIP45}
\]
Use \(0\log0=0\) at an endpoint. Let
\[
\zeta=\min\{b/a,a/b\},\quad
\lambda_\eta=\frac{t\eta}{1+t\eta},\quad
C_\eta=\frac{\log(1/\lambda_\eta)}{1-\lambda_\eta}
          \quad(0<\eta\le1).
\tag{TIP46}
\]
If \(\zeta\ge\eta\), then \(p\in[\lambda_\eta,1-\lambda_\eta]\). The two secant coefficients in TIP45 are bounded by \(C_\eta\), by monotonicity of \(-\log p/(1-p)\) and symmetry. Therefore
\[
 I_{xy}\le C_\eta J_{xy}
 \le C_\eta\left(t^{-2}\Delta^{xy}
                      +\frac{t|W_{xy}|}{N^2}\right)
       \quad\hbox{on }\{\zeta\ge\eta\}.
\tag{TIP47}
\]
The odds condition is needed for this uniform entropy coefficient, but not for TIP44. No condition on the changed odd probability \(q\) is needed.

### 8.1 Exact cancellation into the new original-law occupation

Let \(C_k\) be the queried component of \(H_k\). For TIP, a nonempty \(S_{1,k}\) is contained in this component; when \(S_{1,k}\) is empty the same following conclusion holds. Targets in another component have unchanged query kernels, and targets already disconnected have zero shifted mass. Thus all nonzero \(I_{xy},J_{xy},W_{xy}\) costs may be summed over \(x,y\in C_k\). Put
\[
\mathcal A^\perp_k
=\frac{t}{N_k^2}
       \sum_{x,y\in C_k}w_xw_y|W_k^{xy}|.
\tag{TIP48}
\]
At each fixed prefix this is finite for a fixed \(\ell^1\) source, although its bound can depend on that prefix.

For a nonnegative pre-query score \(f_k\), defined as zero on zero shifted-mass targets, TIP14 and the original independent target prior give
\[
\boxed{\quad
E_{Q_{1,\pi}}\!
 \sum_{\substack{k<\mathsf T\\e_k\ {\rm nonbridge}}} f_k
=\frac1{cV}E_{\mu_\pi}\!
 \sum_{\substack{k<\tau_\pi\\e_k\ {\rm nonbridge}}}
          \sum_{x,y}w_xw_y r_{1,k}^{xy}f_k .
\quad}
\tag{TIP49}
\]
The \(G_G(x,y)\) in the target prior cancels the original \(G_G(x,y)\) in the density. A target separated earlier has \(r_{1,k}^{xy}=0\), so the full original path sum does not add a post-stop comparison cost. No target is resampled from a remaining-graph pair law.

Use \(f=|q-p|\) or \(d_{\rm Ber}(q\Vert p)\), then TIP26, TIP44 and TIP47. Tonelli gives the extended inequalities
\[
\boxed{\quad
\mathcal J_\pi\le
       \frac{l_\pi}{ct^2}
       +\frac1{cV}E_{\mu_\pi}
          \sum_{\substack{k<\tau_\pi\\e_k\ {\rm nonbridge}}}
                      \mathcal A^\perp_k ,
\quad}
\tag{TIP50}
\]
and
\[
\boxed{\quad
\mathcal I_{\pi,\ge\eta}\le
       \frac{C_\eta l_\pi}{ct^2}
       +\frac{C_\eta}{cV}E_{\mu_\pi}
          \sum_{\substack{k<\tau_\pi\\e_k\ {\rm nonbridge}}}
                1_{\{\zeta_k\ge\eta\}}\mathcal A^\perp_k .
\quad}
\tag{TIP51}
\]
An infinite occupation expectation is allowed. Almost-sure finite stopping and a finite spatial sum at each prefix do not imply that this expectation is finite.

On the exact sector \(W_k^{xy}=0\), its selected local-TV sum is at most \(l_\pi/(ct^2)\); its selected entropy sum with \(\zeta_k\ge\eta\) is at most \(C_\eta l_\pi/(ct^2)\). More generally, the undivided predictable condition
\[
\frac{t|W_k^{xy}|}{N_k^2}\le L\Delta_k^{xy},
                  \qquad 0\le L<\infty,
\tag{TIP52}
\]
pays that selected local-TV sum by \((t^{-2}+L)l_\pi/c\), and its balanced-odds entropy sum by \(C_\eta(t^{-2}+L)l_\pi/c\). Nonnegativity of \(L\) is essential when enlarging the selected ordinary-loss sum. This retains the sole T-v2 correction.

At criticality these are pointwise identities and inequalities in the actual finite-prefix correlations of Section 6, followed by nonnegative sums under the actual limiting laws. In particular no discontinuous indicator such as \(1_{\{\zeta\ge\eta\}}\) is passed through weak convergence; it is evaluated on the actual limiting prefix.

## 9. Every charged TIP prefix has the credited three-site interface

P334 batch24 C had been published before this manuscript was frozen and was then read in full, together with its complete review. Its C3–6 already give the conditional regression and transverse identities in the two-source incident-edge sector. The same identities were derived during our preceding author exploration, but no priority or novelty is claimed for that local algebra. The contribution here is the complete new-policy theorem making the sector available at every nonempty first-color TIP prefix, together with the overlap and calibration analysis below.

Suppose \(S_{1,k}=\{u,z\}\), \(u\ne z\), and \(e=uv\) is the next nonbridge. TIP selects an endpoint \(u\) of that source, so
\[
a=G_D(u,z),\qquad b=G_D(v,z).
\]
Global spin flip makes the conditional mean on the two endpoint spins an odd function of two signs. Its two coefficients are determined by its \(u\)- and \(v\)-moments. With \(A,B\) from TIP40,
\[
E_D[\sigma_z\mid\sigma_u,\sigma_v]
       =A\sigma_u+B\sigma_v,\qquad
\rho_z=\sigma_z-A\sigma_u-B\sigma_v,\qquad
E_D[\rho_z\mid\sigma_u,\sigma_v]=0.
\tag{TIP53}
\]
Here \(A,B\ge0\) and \(A+B\le1\). The latter follows by conditioning on the positive-probability \(++\) endpoint pin, or from
\(\sigma_u\sigma_z+\sigma_v\sigma_z\le1+\sigma_u\sigma_v\).
Root's additional variance computation is
\[
\boxed{\quad
E_D\rho_z^2
 =1-Aa-Bb
 =\frac{1-\gamma^2-a^2-b^2+2\gamma ab}{1-\gamma^2}.
\quad}
\tag{TIP54}
\]
It is the actual residual variance. It can be close to one when \(a,b\) are small.

Substitution into the actual four-point numerators gives exactly
\[
\boxed{\begin{aligned}
 E_{xy}&=E_D[\sigma_u\rho_z\sigma_x\sigma_y],\\
 F_{xy}&=E_D[\sigma_v\rho_z\sigma_x\sigma_y],\\
 W_{xy}&=E_D[(a\sigma_v-b\sigma_u)\rho_z\sigma_x\sigma_y].
\end{aligned}}
\tag{TIP55}
\]
Equivalently, conditional centering replaces \(\rho_z\sigma_x\sigma_y\) inside these expectations by
\(\operatorname{Cov}_D(\sigma_z,\sigma_x\sigma_y\mid\sigma_u,\sigma_v)\).
These are signed conditional-covariance functionals in the actual model \(D\). Conditioning only on \(u,v\) does not assert the joint source-target projection.

For reference, the following useful upper interface is also credited to C and is included with its short proof. Put
\[
K_{zx}
 :=E_D\operatorname{Cov}_D(\sigma_z,\sigma_x\mid\sigma_u,\sigma_v)
 =G_D(z,x)-A G_D(u,x)-B G_D(v,x)\ge0.
\]
After pinning \(u,v\), the remaining finite Ising model is ferromagnetic, possibly with mixed-sign fields; its FKG lattice condition still holds. Couple its laws with \(z=+\) and \(z=-\) in coordinatewise order by common monotone heat-bath updates. For ordered configurations,
\[
|\xi_x^+\xi_y^+-\xi_x^-\xi_y^-|
 \le(\xi_x^+-\xi_x^-)+(\xi_y^+-\xi_y^-).
\]
Multiplication by the binary covariance factor \(2p_z(1-p_z)\) proves
\[
|\operatorname{Cov}(\sigma_z,\sigma_x\sigma_y\mid uv)|
 \le\operatorname{Cov}(\sigma_z,\sigma_x\mid uv)
       +\operatorname{Cov}(\sigma_z,\sigma_y\mid uv).
\]
Pinned or repeated target coordinates satisfy the same inequality; if \(z\) is pinned every covariance is zero. Averaging and using TIP55 gives
\[
\boxed{\quad
|E_{xy}|,\ |F_{xy}|\le K_{zx}+K_{zy},\qquad
|W_{xy}|\le(a+b)(K_{zx}+K_{zy}).
\quad}
\tag{TIP56}
\]
Thus, writing \(W_C=\sum_{x\in C_k}w_x\) and
\(k_z=\sum_{x\in C_k}w_xK_{zx}\),
\[
\mathcal A^\perp_k
        \le\frac{2t(a+b)}{N^2}\,W_Ck_z.
\tag{TIP57}
\]
This is C17's conditional-covariance bound, now available at every charged TIP first-color prefix. The actual source-free first-color prefixes have \(\mathcal A^\perp_k=0\). No estimate for the mean of the time sum of TIP57 has been proved. This draft does not use C's additional DSS deleted-vertex domination, infrared estimate, or complementary Wick-product spatial majorant as premises.

### 9.1 A genuinely paid separator sector, without a frequency claim

Let \(D^-=D\setminus\{u,v\}\), with vertices and their incident edges removed, and assume \(z\notin\{u,v\}\). If both target coordinates are outside the component of \(z\) in \(D^-\), treating pinned endpoints as outside it, then
\[
                         E_{xy}=F_{xy}=W_{xy}=0.
\tag{TIP58}
\]
Indeed, after fixing \(\sigma_u,\sigma_v\), different components of \(D^-\) have independent spin laws with their induced fields. The target product is then independent of \(\sigma_z\), or includes only pinned constants and spins outside its component. Its conditional covariance with \(\sigma_z\) is zero, and TIP55 proves TIP58. This is the exact separator sector stated in C, proved here directly by conditional Markov independence without a new use of DSS.

The condition is determined by the actual remaining graph and current source endpoints, so it is a predictable sector for TIP49. It is paid by TIP50 on local TV, and by TIP51 on its balanced-odds entropy part. No probability of encountering it, no fraction of the first-separation response, and no macroscopic spatial capture is supplied.

Several zero sectors need no separator test. If \(S_1=\emptyset\), then \(a=1,b=\gamma,A=1,B=0\), so \(E=F=W=0\). If \(S_1=uv\), then \(a=\gamma,b=1,A=0,B=1\), so again all targets have zero transverse residual. Also the endpoint target \(xy=uv\) has
\[
a_{xy}=b,\quad b_{xy}=a,\quad g=\gamma,\quad h=1,
\]
so its joint projection is exact for every feasible \(S_1\), whether or not the source is a pair.

That last automatically paid target consists of the two endpoints of a queried lattice edge. Its separation is one lattice step, so it lies outside a macro-separated target support requiring \(\|x-y\|\ge\rho R>1\). It therefore cannot by itself provide the requested macro-separated response capture. A diagonal target \(x=y\) has no source shift and zero cost throughout.

## 10. Source-target overlap leaves an exact inverse-\(G^2\) weight

At the charged nonbridge setup \(S_1=\{u,z\}\), choose the retained target to be the same ordered pair \((u,z)\) or its reverse. Then
\[
a_{uz}=1,\qquad b_{uz}=\gamma,\qquad
p=\frac{tb}{N},\qquad
q^{\rm ov}=\frac{t\gamma}{1+t\gamma},\qquad
r^{\rm ov}=\frac{1+t\gamma}{N}
                  =\frac1{G_H(u,z)}.
\tag{TIP59}
\]
Since \(b\ge\gamma a\), \(p\ge q^{\rm ov}\). The ordinary overlap covariance drop and weighted local-TV cost are
\[
\Delta^{uz}=\frac{t(b-\gamma a)}{1+t\gamma},\qquad
\boxed{\quad
J_{uz}=\frac{t(b-\gamma a)}{N^2}
      =(1-q^{\rm ov})\,
                  \frac{\Delta^{uz}}{G_H(u,z)^2}.
\quad}
\tag{TIP60}
\]
The formula remains valid when \(b-\gamma a=0\); no division by the drop is made. Its inverse two-point denominator is positive because the nominal source pair is feasible.

This also has an exact weighted original-law meaning, rather than only a pointwise interpretation. At a charged TIP prefix write its chosen source endpoint as \(u_k\), its other source endpoint as \(z_k\), and let \(\mathcal O_k\) be the event that the retained ordered target is \((u_k,z_k)\) or \((z_k,u_k)\). This is a test on the observed prefix and the retained target, not a resampling of it. Applying TIP49 gives
\[
\boxed{\begin{aligned}
&E_{Q_{1,\pi}}
 \sum_{\substack{k<\mathsf T\\e_k\ {\rm nonbridge}}}
             1_{\mathcal O_k}|q_k-p_k|\\
&\quad=\frac{2}{cV}E_{\mu_\pi}
 \sum_{\substack{k<\tau_\pi,\ e_k\ {\rm nonbridge}\\
                  S_{1,k}=\{u_k,z_k\}\ne\emptyset}}
 w_{u_k}w_{z_k}(1-q_k^{\rm ov})
       \frac{\Delta_k^{u_kz_k}}{G_{H_k}(u_k,z_k)^2}.
\end{aligned}}
\tag{TIP61}
\]
The factor two is for the two ordered targets, since \(u_k\ne z_k\). All original physical source weights and the original \(cV\) normalization remain. The random tip endpoints are not new independently sampled marks. Zero coefficients simply remove a summand. The formula is an extended nonnegative identity and supplies no bound on this inverse-correlation occupation.

The same overlap exposes the exact transverse residual. Put
\[
C=A^2-B^2=\frac{a^2-b^2}{1-\gamma^2}.
\]
Then
\[
\boxed{\quad
\mathsf D_{uz}=-(b-\gamma a),\qquad
\mathsf D^0_{uz}=C(b-\gamma a),\qquad
W_{uz}=-(1+C)(b-\gamma a).
\quad}
\tag{TIP62}
\]
Because \(A,B\ge0\) and \(A+B\le1\), \(-1\le C\le1\). The two overlap targets contribute exactly
\(2w_uw_z|1+C|J_{uz}\) to \(\mathcal A^\perp\).
This is another form of the same remaining original-law geometry.

For \(z\notin\{u,v\}\) in a finite full-support model,
\[
 E_{uz}=E_D[\rho_z\sigma_z]=E_D\rho_z^2>0.
\tag{TIP63}
\]
The first equality follows from TIP55 and \(\sigma_u^2=1\), the second from conditional orthogonality. The strict sign follows because \(\sigma_z\) is not determined by the two endpoint pins in a finite full-support Gibbs measure. Thus even a genuine two-point source does not automatically have P's joint source-target projection. Nevertheless a positive \(E_{uz}\) alone does not imply nonzero \(W_{uz}\): if \(b=\gamma a\), TIP62 has \(W_{uz}=0\). The next calibration has \(b-\gamma a>0\) and displays the unpaid transverse term itself.

## 11. Finite initial-prefix calibrations

### 11.1 Balanced source odds do not pay the transverse term

Take an abstract homogeneous cycle of length \(2m\), \(m\ge2\), at a fixed \(t\in(0,1)\). Choose an edge \(e=uv\). In the alternate path \(D=H-e\), of length \(2m-1\), choose \(z\) at distance \(m-1\) from \(u\). Use the actual initial physical source pair \((a_0,b_0)=(u,z)\), an initially vacuum second current, and retained target \((x,y)=(u,z)\). Choose the fixed orders so that \(u\) is first in this source pair and \(e\) is its first query. Any source coefficients positive at \(u,z\) give this initial tuple positive original prior mass.

This is an actual initial prefix of the TIP experiment. The queried edge is a nonbridge, so no target-separation stop has occurred. Under \(Q_1\) the actual first source cancels to empty, while the nominal source remains \(uz\), exactly as prescribed in Section 4. No parity has been previewed and no future event conditioned upon.

The tree correlations in \(D\) are exactly
\[
a=t^{m-1},\qquad b=t^m=ta,\qquad
\gamma=t^{2m-1}=ta^2,\qquad
\zeta=t,\qquad N=a(1+t^2).
\tag{TIP64}
\]
Hence
\[
\begin{gathered}
p=\frac{t^2}{1+t^2},\qquad
q^{\rm ov}=\frac{t^2a^2}{1+t^2a^2},\qquad
r^{\rm ov}=\frac{1+t^2a^2}{a(1+t^2)},\\
\Delta^{uz}=\frac{t^2a(1-a^2)}{1+t^2a^2},\qquad
J_{uz}=\frac{t^2(1-a^2)}{a(1+t^2)^2},\\
\frac{J_{uz}}{\Delta^{uz}}
 =\frac{1+t^2a^2}{a^2(1+t^2)^2}\longrightarrow\infty
                       \quad(m\to\infty).
\end{gathered}
\tag{TIP65}
\]
The ordinary drop is strictly positive here. The original source odds stay at the fixed value \(\zeta=t\), and the original odd probability \(p\) stays bounded away from zero and one. Nevertheless
\[
 I_{uz}=r^{\rm ov}d_{\rm Ber}(q^{\rm ov}\Vert p)
 \sim\frac{\log(1+t^2)}{a(1+t^2)}.
\tag{TIP66}
\]
Indeed \(q^{\rm ov}\to0\), so the Bernoulli divergence tends to
\(\log(1/(1-p))=\log(1+t^2)\).

Using the correctly normalized canonical estimate TIP43,
\[
\frac{t|W_{uz}|}{N^2}
   \ge J_{uz}-J^0_{uz},\qquad
J^0_{uz}=\frac{t|\mathsf D^0_{uz}|}{N^2}
                \le t^{-2}\Delta^{uz}.
\tag{TIP67}
\]
It follows that no graph-uniform finite \(L\) can make TIP52 automatic from the pair-source incidence and balanced-odds conditions alone. The local inverse-\(G^2\) factor and the transverse residual are present at a genuine finite prefix.

This is a finite-graph calibration with a specified initial prefix. No induced nearest-neighbor cubic realization is claimed or needed. It is not an annealed counterexample at the fixed critical cubic model, not a small-deficit sequence there, and not a lower bound on the critical occupation mean. The original tuple probabilities can compensate a large pointwise ratio. TIP61 retains exactly those probabilities and weights, so this possibility is not discarded.

### 11.2 Pair incidence does not automatically balance the odds

For a separate short diagnostic, append a leaf \(z\) to \(u\) on a homogeneous cycle, and again query a cycle edge \(e=uv\) first from the initial source \(uz\). Let the alternate \(u\)-to-\(v\) path in \(D\) have length \(L\), so \(\gamma=t^L\). The leaf and path give
\[
a=G_D(u,z)=t,\qquad
b=G_D(v,z)=t\gamma,\qquad
\zeta=\gamma=t^L\longrightarrow0.
\tag{TIP68}
\]
All source and query choices are legitimate finite initial choices with positive original prior mass, and \(e\) is a nonbridge. Thus the pair invariant itself supplies no fixed positive odds threshold. This does not rule out a different policy with an additional proved selection guarantee; no such guarantee has been established here.

Together, TIP63, TIP65–67 and TIP68 answer the three local questions separately. Pair preservation does not force joint target projection; even balanced odds do not force transverse payment; and pair preservation does not itself force balanced odds.

## 12. Boundary cases, what is paid, and the remaining obligation

The source and time normalizations in this manuscript never use a zero denominator. The initial graph is connected with positive finite couplings; the source is nonzero and nonnegative; \(V>0\) and \(c\ge1\). At a feasible nonbridge \(a,b,N>0\) and \(0<\gamma<1\). In the critical lattice the last strict inequality follows also from finite energy at an endpoint, so an infinite-volume pin does not make \(\sigma_u=\sigma_v\) deterministic.

The relevant boundary conventions are as follows.

- If \(w_xw_y=0\), that target has zero prior mass and is omitted from density divisions. No positivity of every coefficient is assumed.
- If \(a_0=b_0\), both initial nominal sources are empty and \(\tau_\pi=\mathsf T=0\). Physical marks are retained. The shifted actual currents can still carry \(xy\), but the stop is nominal; TIP14 and the normal-mass formulas still apply.
- If \(x=y\), its source shift is empty, it never separates, \(r_{j,k}^{xx}=1\), and every local answer cost is zero. Its normal density is \(1/c\) under \(Q_1\) and \(1\) under \(Q_2\).
- If a target has already disconnected on the complete original path, its shifted numerator is zero. Set its weighted \(I,J\) scores to zero and do not assign a \(0/0\) odd probability. A live or terminal common stopped-law target has positive shifted mass.
- At a bridge answered before \(\mathsf T\), both laws have the same deterministic bit and cost zero. At a target-separating bridge there is no answer in the common stopped record. The nonbridge formulas are not applied to either forced-parity denominator.
- Source-free \(S_1\), source \(S_1=uv\), diagonal targets and endpoint targets have the zero residuals proved above. If the formal pair has \(z=u\), it is the canceled source-free case; if \(z=v\), it is the queried endpoint source. The residual regression is deterministic in both cases.
- \(A=0\), \(B=0\), and \(A=B\) are covered by TIP43 without division by either coefficient. At \(\Delta^{xy}=0\), the canonical determinant is zero and the actual cost is still controlled by the transverse term in TIP44. No quotient by that drop is taken.
- \(q=p\) makes \(I=J=0\), but may arise from cancellation between canonical and transverse determinants. Positive \(E\), \(F\), or \(K\) alone is not a lower bound on \(W\). The paid sector is defined by its actual \(W\), or by a proved sufficient projection condition.
- If \(m_\pi=0\), no \(K_1/m_\pi\) response probability is defined. If \(l_\pi=0\), TIP25 and absolute continuity in TIP24 force all three separation measures to vanish, hence \(m_\pi=0\) and \(c=1\). All divisions by separation masses are avoided.
- In the actual finite or summable nonnegative-source models, the coefficientwise Lebowitz sign also gives
\[
 \delta\ge\frac{\sum_xw_x^4}{V^2}>0.
\]
Thus an exact zero deficit does not occur for a fixed nonzero source here; only a sequence may tend to zero. The entropy logarithm is used only with positive \(\delta\). The case \(\delta=1\) gives a zero logarithmic lower term and no information obstruction.
- Entropies and nonnegative time occupations may be infinite. TIP36 is an extended additive identity, TIP49 an extended nonnegative identity, and TIP50–52 extended inequalities. A finite lifetime almost surely is not a finite-mean or finite-cost assertion.

The theorem separates the relevant policy properties.

| Property or identity | Condition actually used | Status for TIP |
| --- | --- | --- |
| Common current cylinder factorization and shifted-prefix density | Same predictable nominal choices, no unseen parity or future-success conditioning | Proved under the new record law |
| Genuine vacuum original remainder | Normal stop when both nominal sources vanish | Proved |
| \(l_\pi\le\delta\) and critical finite stopping | Every query starts at a nominal charged vertex; original complete-component switching and fixed-source critical finiteness | Proved |
| First-separation restrictions and both extinction masses | New terminal densities, normalized \(Q_1,Q_2\), and nominal normal completion | Proved |
| Empty-or-pair first source, with an incident query when charged | First-color priority | Proved |
| P334 pair regression and exact separator sector at every charged first-color prefix | Pair invariant plus the credited local conditional-spin identities | Available, with their local payment |
| Uniform source-odds bound | An additional edge-selection or occupation argument | Not proved |
| Mean transverse occupation bounded by \(l_\pi\), \(\delta\), or another useful uniform quantity | An actual inverse-source/covariance time estimate under \(\mu_\pi\) | Not proved |
| Color-symmetric interleaving, macro-separated capture, or a full-history TV lower theorem from another policy | Separate policy-specific proof | Not transferred |

The precise remaining original-law quantity is
\[
\frac1{cV}E_{\mu_\pi}
 \sum_{\substack{k<\tau_\pi\\e_k\ {\rm nonbridge}}}
        \frac{t}{N_k^2}
             \sum_{x,y\in C_k}w_xw_y|W_k^{xy}|.
\]
TIP57 offers a nonnegative conditional-covariance upper interface on all its charged first-color prefixes; TIP61–62 exhibit a specific inverse-\(G^2\) part of the same quantity. Neither is an ordinary-loss payment. Fixed-source critical finiteness, summable Gaussian weights, source-pair rank, endpoint distance, or the mere existence of a paid separator sector does not provide the missing mean estimate. A further useful policy or geometric argument must estimate this actual occupation, or prove that enough of the required response enters an already paid sector, with the original weights and law retained.

## 13. Sources, authorship, reading scopes, and verification status

### 13.1 Contribution and source-use ledger

The authors of this manuscript are root and batch81_late_peer of Ising 3.3.2. Root proposed testing common-policy invariance and first-color priority, required a complete new-record proof rather than a relabeling of old NS, and supplied the residual-variance identity TIP54. The agent reconstructed the finite and critical policy transfer, the second normalized shifted law used for the extinction accounting, the reduced overlap identities, and the exact finite calibrations during author collaboration. These are author contributions, not independent review.

The existing mechanisms retain their source credit. NS14 supplies the original synchronous parity-stopping construction and vacuum remainder; SE/KS supply the source-extinction and fixed-source critical framework; CRE supplies local current cylinders and finite-rooted-record convergence; TDS states the exact complete-component deletion identity used in TIP11. N22 and the later PPI already establish proper nominal-source pre-separation likelihoods, terminal normalization and entropy chains for the fixed old NS law. The new claim is their fully proved transfer to the first-color-priority record law, not invention of those probability constructions. P/T supply the canonical/transverse determinant payment and entropy secants. The already published C supplies the pair conditional regression, conditional-covariance bound, and exact separator sector. Those local C results are not claimed as new here.

T-v2's Section 8 already records native's separate charge-priority/full-history direction. C likewise expressly records that a different native charge-priority policy was under investigation and was not an input to its fixed-policy local theorem. We preserve that prior development credit. The complete native policy/full-history manuscript was not read or assumed in TIP. Our author derivations before C/PPI intake are not promoted to a literature-wide priority claim.

The finite switching, GKS/Lebowitz signs and the external ADS critical theorem are adopted mathematical inputs, not reproved foundational theorems. The relevant complete peer source bodies were personally read as recorded below. The primary ADS or switching papers were not freshly opened for this TIP task; their exact use is through the named, inspected interfaces. The ADS attribution is Aizenman–Duminil-Copin–Sidoravicius, Random Currents and Continuity of Ising Model's Spontaneous Magnetization, arXiv:1311.1937v3: critical continuity and the free/plus current construction/nonpercolation implications used in Section 6.1. CRE explicitly checks the conversion from free times plus to two free currents at criticality. No quantitative radius estimate is attributed to that input.

C's primary DSS/infrared reading and its reviewer's primary DSS reading are their recorded scopes, not ours. TIP uses C's elementary regression/coupling and the direct conditional-Markov separator proof, and does not import its DSS or infrared upper estimates. PPI's later H-family section, complete review and ancestor proofs were not personally read for TIP. The conditional estimate TIP38 is stated in terms of an explicit initial-moment premise, with N22's existing exact-family scope retained.

### 13.2 Exact objects and actual reading

The following base references are fixed; a full body was read only where expressly stated. UTF-8 byte counts, literal LF counts and SHA-256/Git identities below were computed from the actual fetched text with the authorized own-unit metadata helper. Whole-body hashing is an identity check, not a claim of whole-body mathematical reading. Every whole body listed has zero CR and a terminal LF. The selected SP excerpt is explicitly distinguished from its full-file connector SHA.

For the first source group, the fixed repository commit is 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde. Peer331 paths use the legacy directory research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/; P334 paths use research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/. Those exact prefixes are included in the links below.

- **NS14:** [native-two-parity-stopping-batch14.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md). Actual Git 752eb35dc455cb9465d91a05a6bc9d17e31bbd73; 29,286 UTF-8 bytes; 266 LF; SHA-256 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911. Complete actual canonical body, LF1–266. Original synchronous query, prefix factorization and vacuum remainder; its appended checker report was read as prose only, and no checker was run.

- **SE:** [ns-two-color-source-extinction.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md). Actual Git 856a4607086825f041d1aa055ded9d78caf8a3f5; 25,476 UTF-8 bytes; 475 LF; SHA-256 00037fab80f2b801e7df54305e346d9c0df03be53f3786bdf8050684da154c1a. Complete actual body, LF1–475. Source-response drift and two-color extinction mechanism. The new-policy proof above is supplied separately.

- **KS:** [killed-source-critical-passage.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md). Actual Git 4a6364627a0be2342d4c55373f211c8c0470926e; 17,637 UTF-8 bytes; 146 LF; SHA-256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb. Complete actual body, LF1–146. Fixed-source critical current, nominal killed/normal lifetime and finite-deletion interface; no scale-uniform tail is adopted.

- **CRE:** [critical-rooted-exhaustion.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-rooted-exhaustion.md). Actual Git 80f1efb1dfe6736699dc7748a88baeee593bdf58; 19,603 UTF-8 bytes; 188 LF; SHA-256 cb155da3998c6a3e50f5e17fbcbfa2f643a273e580240ce64a0e8b829ecbb8fe. Complete actual body, LF1–188. Local spin-to-parity cylinders, finite-path source tilt, complete rooted-geometry convergence and its fixed-source scope.

- **TDS:** [two-source-deletion-stability.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md). Actual Git 1359fc64341c374f7cca4f5a8858e208b87eabfa; 18,891 UTF-8 bytes; 226 LF; SHA-256 4fb3dc4fed3b746c427b00a365668e7b8e3b6c0e4522c8980f80f53a9e2e247c. Complete actual body, LF1–226. Section 3, especially its exact deletion identity (7), is the used interface. Its other transport and DSS deductions are not needed by TIP.

- **N22:** [stopped-nonbridge-information-batch22.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/stopped-nonbridge-information-batch22.md). Actual Git 9c0e770c037ee8761b78518038f82f69f725e84b; 26,982 UTF-8 bytes; 369 LF; SHA-256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8. Complete actual v2 body, LF1–369, read during the separate P334 intake; portions were reopened for TIP. Original proper P/Q stop, density, information and exact H-family initial-moment scope.

- **P:** [source-projected-nonbridge-payment-batch23.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-projected-nonbridge-payment-batch23.md). Actual Git cfec67389d8d896345837722f4c12851c8750f0d; 25,340 UTF-8 bytes; 425 LF; SHA-256 6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9. Complete actual body, LF1–425. Joint target projection, source odds, and remaining residual distinction.

- **T-v2:** [transverse-nonbridge-payment-batch23.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/transverse-nonbridge-payment-batch23.md). Actual Git de29179386c3c5e8e4a95217817c60acc0351d65; 18,649 UTF-8 bytes; 277 LF; SHA-256 febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9. Complete actual final v2 body, LF1–277. Determinant payment, entropy secants and original-law occupation; the local algebra is reapplied only after the new-policy proof.

- **P review:** [review-source-projected-nonbridge-payment-batch23.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-source-projected-nonbridge-payment-batch23.md). Actual Git 5f2be62d4721b267cec08e2abd8eda187b150392; 20,679 UTF-8 bytes; 232 LF; SHA-256 c38520560dbe153e6dfef4774e090561b71c0a4ce468b51a6e35a5d6563f266b. Complete actual review, LF1–232, read in the separate P334 source intake. Existing P PASS; no review vote for TIP.

- **T review:** [review-transverse-nonbridge-payment-batch23.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-transverse-nonbridge-payment-batch23.md). Actual Git c584bafb1c54fc4efee194efa9241aaada8e89fa; 16,322 UTF-8 bytes; 172 LF; SHA-256 da28302933f7e2c1108fe255cb65c824eec723adb104f48c8b836d13ea74b52e. Complete actual review, LF1–172, read in the separate P334 source intake. Existing final T-v2 PASS; no review vote for TIP.

- **NS sequential policy context:** [ns-sequential-stopping-retention.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-sequential-stopping-retention.md). Actual Git ecea14ace7b36ac56cc5f0fa2f58147839f3c5be; 25,461 UTF-8 bytes; 347 LF; SHA-256 34e90088be8bdf536d5dde0035ceddd0b5e8c7e2a840dbe1eb06d92c6d6c3064. Complete actual body, LF1–347. Used to distinguish the older color-symmetric/sequential record mechanism; those conclusions are not transferred.

- **SRB20 selected context:** [source-ratio-budget-batch20.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-ratio-budget-batch20.md). Actual Git be0db6d13c9b29e838c6ff83a3b2705187bcb5b6; 29,229 UTF-8 bytes; 347 LF; SHA-256 10b176a4038dd0bd489ce5354674aa338b29e440bf2b864a51200257d5f77523. Whole body fetched and hashed; mathematical reading LF1–220 only. Source projection and first-separation context; no blanket adoption of the unread remainder.

- **P17 selected context:** [ns-residual-covariance-budget.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-residual-covariance-budget.md). Actual Git adfb1e4d70d243e92cd681927f6a383081fc2add; 26,758 UTF-8 bytes; 396 LF; SHA-256 883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f. Whole body fetched and hashed; mathematical reading LF1–150, plus isolated NS/reference search hits used to locate sources. A per-hit line list was not preserved; no full later-section reading or adoption is claimed.

- **SP selected excerpt:** [single-stop-prediction-budget.md](https://github.com/TheorySwampland/ising-model/blob/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md). The connector reports full-file Git 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5. Only LF1–135 was returned and read. The returned excerpt is 7,942 UTF-8 bytes, 134 literal LF, zero CR, without a terminal LF; its own excerpt SHA-256 is a98d56a87b6e274815bf03685e9cfe6ea9424187f10822e24d7eb36194d9c90d and its computed excerpt Git is 7fd0cccd5178847eff472a6f62aff1f71e359f06. Those excerpt digests are not presented as the full manuscript identity. The complete-component interface used in TIP is instead covered by the fully read TDS and CRE bodies above.

### Later fixed sources read before the TIP freeze

- **P334 batch24 C:** [two-source-conditional-residual-batch24.md](https://github.com/TheorySwampland/ising-model/blob/f765fc2d8608ebb10daf02ee41620d5db431b3ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-source-conditional-residual-batch24.md). Actual Git 596220c7b7f9cabc6f5112bc63f3229833c217b6; 18,760 UTF-8 bytes; 253 LF; SHA-256 727a28b12ce35c98443efb7d5516b6b9fba8d3c0564eb10c6742bf94dc8d25d6. Complete actual body, LF1–253, including all C1–19, attribution, limits and primary-reading disclosures. TIP credits and uses the elementary conditional regression/coupling and direct separator sector; it does not adopt DSS/IR extensions or assert its own fresh primary review.

- **C complete review:** [review-two-source-conditional-residual-batch24.md](https://github.com/TheorySwampland/ising-model/blob/f765fc2d8608ebb10daf02ee41620d5db431b3ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-two-source-conditional-residual-batch24.md). Actual Git 01f2ca243794f5b1e6740359ada9a19c7d593c5d; 17,381 UTF-8 bytes; 164 LF; SHA-256 c12fbb86b37c6efde79146000683a6d802c46e0baae19edfe9d6b368d0920203. Complete actual body, LF1–164. audit_response PASS for the exact C1–19 manuscript, with no mathematical revision requested. This existing-source review is not a TIP review.

- **P334 batch24 ENTRY:** [ENTRY.md](https://github.com/TheorySwampland/ising-model/blob/f765fc2d8608ebb10daf02ee41620d5db431b3ac/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/ENTRY.md). Actual Git fea4a3d84f8421b5089ae7aa879546e4e9136656; 14,154 UTF-8 bytes; 89 LF; SHA-256 80f80a01b5daa28ba11acb7a2d68a5eaec69013d2ad348ce51130cc3c86c0a17. Complete actual body, LF1–89. This entry is context and source navigation, not proof of the TV/LB/forest claims it summarizes.

- **P331 P27 PPI:** [ns-predictable-prefix-information.md](https://github.com/TheorySwampland/ising-model/blob/a8597ad04857ea135b394d574afd3aea50d1b4d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-predictable-prefix-information.md). Actual Git 20a46f1520944cf769ff1b7f05be05c2660df841; 26,198 UTF-8 bytes; 420 LF; SHA-256 dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19. Whole body fetched and hashed; personally read LF1–335, covering IH1–29 and ending at the Section 7 heading. This includes the complete proper nominal changed-source probability construction, terminal-cylinder UI argument, predictable entropy chain, normal-completion entropy correction and its exact scope. The rest of Sections 7–9, the complete collective review and primary ancestry were not personally read in this TIP intake. Root separately reports a complete main-body reading; it is not substituted for this agent's stated selected reading or counted as an independent TIP review.

The actual batch24 research commit metadata was fetched at f765fc2d8608ebb10daf02ee41620d5db431b3ac, with parent 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c and recorded committer time 2026-10-09T00:22:06Z. That is a publication timestamp, not our reading time. The later receipt commit a1786bde87bec23b2e7f0458b58691ff934d54cb was reported by root but was not fetched in this TIP source intake. Batch24 TV/LB manuscripts and reviews, its magnetic-cavity forest and attribution supplement, and newly arriving peer work are not premises of TIP. Their commit/ENTRY summaries do not replace proof reading.

### Existing version and scope distinctions

P and T-v2 preserve historical author-stage headers saying review is pending. The separate actual reviews listed above record their PASS statuses. T-v2 differs from the preserved v1 only by making the approximate-payment constant explicitly nonnegative: “fixed finite L” becomes “fixed finite L≥0”. In the earlier source intake, actual v1 was compared exhaustively with the fully read v2; no second standalone full v1 rereading was claimed. The v1 actual Git is c025971dcb82f5e2f23ef312e7626c5b0af48eaf, 18,645 UTF-8 bytes / 277 LF; v2 has 18,649 bytes / 277 LF. TIP uses v2 and does not change either body.

C likewise retains its raw author-stage pending-review header, while its separate fully read review passes the exact actual body with zero requested mathematical changes. PPI's author-stage header is not relabeled by a review that was not personally read here. Existing source reviews establish their recorded statuses only. None is an independent review of this new policy theorem.

The completed earlier P334 source-intake JSON remains the separate immutable object 950f86f542d99f2a764c000fce827de8f91586af: 42,154 UTF-8 bytes / 548 LF, SHA-256 8b62758857cb27933bd560097d1fc6bf2942144d1840618e4c34433aaa44795b. It was frozen at the recorded clock time 2026-10-09 00:00:45 UTC and saved/read back under its separate consumed authorization. TIP, the later C/PPI intake and all P336 context remain outside that frozen object.

For clarity about entry reading, the earlier P334 ENTRY at 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde was read completely: actual Git 81742f5ebdc0d8cea931626d50f8cb8b79fe49fa, 13,183 UTF-8 bytes / 85 LF, SHA-256 44936fd9d34e06f042f371e677dd17a3ebe4af4896f3572eff272214b3a4a884. The own Ising 3.3.2 ENTRY at that ref was only selected-read at LF1–85 of its longer file; the connector's full-file Git was 8a2e67ecd393de4fb805f7673dbb99995b52ee64. No full own-ENTRY byte/LF/SHA-256 identity or complete reading was asserted. These two different entry scopes must not be merged.

Root AGENTS.md was read completely in the earlier intake: actual Git a25aef365903faa0f4faed1f8b6255385620b25d, 997 UTF-8 bytes / 30 LF, SHA-256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. AGENTS2 was not read, consistently with this exploration task. No all-unit complete audit is claimed.

Earlier complete selected P336 GO/HG/MC main/review readings are preserved separately and are not premises of TIP. In particular no relative-growth, observer optimization, source localization, forest or thermal theorem from that later context is used to pay the transverse time sum. Root's FBR and its independent reviews are separate frozen work; nothing here is added to their premises or vote count.

### 13.3 Verification and time records

All current-law, algebraic and calibration arguments in this manuscript are analytic author derivations or explicitly credited adopted inputs. No peer mathematical code, model checker, simulation, symbolic algebra program, old checker or source scan was executed. No automated numerical test is offered as proof.

The only executed helper used for these manuscript identities was the authorized own-unit metadata helper, fetched from published80 source-index object 3b242473b26d9dd882c771ed323bc1815b77449b. Its exact helper text is 2,951 UTF-8 bytes / 17 LF, Git e734ceb2f38786dacb508514a3b8440332026ba9, SHA-256 abeb1d2a9d7530a42e909c63d4a4e810c41900adcab31a2af5ee59c2e0bb7be1. It computes UTF-8 and SHA-256/Git-blob identities; it is not a mathematical model checker.

No per-source-read UTC clock timestamps were recorded. Peer author dates and commit publication dates are not converted into invented reading times. The actual whole-draft freeze time and identity are reported separately from this body after its final author check, so no self-referential digest is embedded.

At this author-draft stage TIP has no completed independent review and no formal certification. It is held as a complete memory text and exact backup for the requested new full review. No TIP object save, repository path/tree/commit/ref write, or Forum post is assumed. Any later authorization and actual immutable-object save/readback must be recorded separately without altering the frozen body or its source-reading scopes. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 03896a163864f691c931968755812f0c15dbca7a and fully read back at 2026-10-09 00:45:08 UTC. Its separately actual complete raw-review prefix is 01f9187f4c7b4bd1349f0f85c2a84c8afdeed60d, 44670 B /210 literal LF, SHA-256 951655edfc9e506702e1ac30d929806b28391232a12e84bdac6ca3cf828bfe7f, read back at 2026-10-09 01:17:31 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
