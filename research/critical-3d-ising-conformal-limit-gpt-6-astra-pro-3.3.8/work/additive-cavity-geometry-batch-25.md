# An additive cavity lower bound for the actual outside response

Unit **Ising 3.3.8**. Batch **25**. Date **2026-10-12 UTC**.
Author: **/root/linear_response**.
Status: author manuscript; complete independent nonauthor review pending.
The original non-Gaussian conformal-limit problem remains open.

## 0. Result and its limits

For every finite deleted edge set K, restore its edges one at a time
while keeping the target observable equal to the same original
retained-edge cluster square S^K. The increments are nonnegative and
sum exactly to the outside response R_K. A conditional leaf argument
gives each increment a lower bound in terms of a genuinely K-deleted
cavity field and connection probability. Maximizing the local choice
and summing over K produces an additive lower bound with a fixed
constant, without a factor exponential in the size of K.

The resulting geometric sum is bounded by V divided by that constant
for every K. It can therefore be averaged under the unchanged original
source-pair/history law without assuming a moment of the history length.
Its positive macroscopic average has not been proved.

The restoration index is an auxiliary deterministic index. It is not
an actual FK query time and its increment is not a prefix drift q_j.
The total response is the same original outside response, so the final
average is compatible with the actual prefix experiment.

A genuine six-query original history also shows a limitation:
the geometric sum can vanish while its outside response is positive.
That example includes its true original history probability. It does
not assert typicality or a macroscopic amount of such histories.

## 1. Exact objects and statement

Start with a finite free subgraph (vertices, E) of the nearest-neighbor
cubic lattice, with all vertices retained upon edge deletion and the
same positive coupling beta on every present edge. Put

\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t}.
 \tag{AG1}
\]

For an edge set F contained in E, write phi_F for the free q=2 FK law
on F, and G_F(a,b) for its connection probability. The latter is also
the zero-field spin two-point function, including G_F(a,a)=1.
Fix w>=0 before all randomness, with W=sum w finite and
V=mu_E[X^2]>0 for X=sum_a w_a sigma_a. In finite volume these sums run over the
retained vertex set. For any full configuration eta and K contained
in E, let

\[
 S^K(\eta)=\sum_{a,b}w_aw_b
       1_{\{a\leftrightarrow b\ {\rm using}\ \eta\cap(E\setminus K)\}}.
 \tag{AG2}
\]

Thus S^K always ignores every edge of K, whether or not an auxiliary
sampling law has restored some of those edges. It includes every
diagonal source term and satisfies 0<=S^K<=W^2.
The clipped upper outside law is the marginal of phi_E on E minus K;
the lower law is the fresh FK law phi_(E minus K). Define

\[
 \begin{split}
 R_K&=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K,\\
 0&\le R_K\le V.
 \end{split}
 \tag{AG3}
\]

The lower sign follows from FK monotonicity. For the upper sign,
S^K<=S^empty pointwise by nonnegative source weights, and
E_phi_E S^empty=V. This is the outside response of [OF] and [MH].
It is not the full variance difference V minus V_K.

Let star_E(u) be the original present edges incident to u, and set

\[
 H_{K,u}=E\setminus(K\cup\operatorname{star}_E(u)),\qquad
 F_{H_{K,u}}(z;w)=\sum_a w_aG_{H_{K,u}}(z,a).
 \tag{AG4}
\]

The graph H_(K,u) keeps u as an isolated source vertex. It is a
genuine deletion graph, without any conditioning or changed source.
For e in K let C_K(e) contain every triple (u,v,z) such that
e={u,v}, the pair (u,v) is either orientation of e, and
f={u,z} belongs to E minus K. There are at most ten such triples.
Define the nonnegative numbers

\[
 T_K(e;u,v,z)=
 w_u F_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v),
 \qquad (u,v,z)\in\mathcal C_K(e),
 \tag{AG5}
\]

\[
 \begin{split}
 A_K(w)&=\sum_{e\in K}\max_{\mathcal C_K(e)}T_K(e;u,v,z),\\
 B_K(w)&=\sum_{e\in K}\sum_{\mathcal C_K(e)}T_K(e;u,v,z).
 \end{split}
 \tag{AG6}
\]

An empty maximum is zero. Each edge is counted once in A_K;
both orientations are alternatives in its maximum, not two copies
of that edge's response.

**Theorem.** For every such source and finite deleted set,

\[
 \boxed{\quad
 R_K\ge c_{\rm leaf}A_K(w)
      \ge\frac{c_{\rm leaf}}{10}B_K(w),\qquad
 c_{\rm leaf}=\frac{2t^2(1-t)(1-p)^4}{1+t}>0.
 \quad}
 \tag{AG7}
\]

The constant depends only on the fixed coupling and degree bound six.
It does not depend on K, the source scale, the volume or the order
used in the proof. It remains valid in the original critical infinite
free state for every fixed finite K and nonnegative summable w.
The passage is given in Section 5.

For a clean plaquette choice, the three edges
{u,z}, {z,z+v-u}, {z+v-u,v} all belong to E minus K.
The last two avoid u and remain in H_(K,u). Put A_K^clean equal to
the edge sum of the maximum of w_u F_(H_(K,u))(z;w) over these
choices, again with empty maximum zero. Finite energy gives

\[
 R_K\ge \kappa_\beta A_K^{\rm clean}(w),\qquad
 \kappa_\beta=t^2c_{\rm leaf}
             =\frac{2t^4(1-t)(1-p)^4}{1+t}.
 \tag{AG8}
\]

For K a single edge this contains the local geometry used in [CF].
The fields in AG7--AG8 are still those in the whole K-deleted
cavity. They have not been replaced by original critical fields.

## 2. Restore edges, but keep one target throughout

Choose any deterministic ordering K={e_1,...,e_r}. Let
E_i=(E minus K) union {e_1,...,e_i}, with E_0=E minus K.
The target in every expectation below is AG2:

\[
 R_K=\sum_{i=1}^r\Delta_i,\qquad
 \Delta_i=E_{\varphi_{E_i}}S^K-E_{\varphi_{E_{i-1}}}S^K.
 \tag{AG9}
\]

Fix i and e_i={u,v}. On the pre-restoration graph E_(i-1) put
I_i=1{u is connected to v}, g_i=E_phi_(E_(i-1)) I_i.
Color its FK clusters by independent fair signs. Restoring the
coupling of e_i inserts the spin factor
cosh(beta)(1+t sigma_u sigma_v). Averaging its nonconstant factor
over these colors gives 1+t I_i. Hence the marginal of phi_(E_i)
on the pre-restoration graph has exact density

\[
 \frac{1+tI_i}{1+tg_i}
 \quad\hbox{relative to }\varphi_{E_{i-1}}.
 \tag{AG10}
\]

This is also the direct finite FK one-edge calculation. Because
S^K ignores e_i, no target correction is needed. Therefore

\[
 \Delta_i=\frac{t}{1+tg_i}
        \operatorname{Cov}_{\varphi_{E_{i-1}}}(S^K,I_i)
        \ge0.
 \tag{AG11}
\]

Both functions are increasing in the pre-restoration bits;
S^K simply ignores any previously restored K bits. Association
gives the sign. Equations AG9--AG11 use a sequence of actual free
FK laws, not a false equality between clipping and fresh deletion.
They also do not equate these increments with actual observer
drifts at any query index.

## 3. Conditional covariance and a retained leaf

We first recall the precise conditional covariance fact from
[CF], CF6--CF9. If F and G are bounded increasing functions under
a finite FK law and D is a fixed finite set of observed edge bits,
then for every pattern a on D,

\[
 \operatorname{Cov}(F,G)
 \ge P(\eta_D=a)\operatorname{Cov}(F,G\mid\eta_D=a)
 \ge0.
 \tag{AG12}
\]

Here is the full reason needed for this use. Conditional on a
pattern, closed edges are deleted and open edges identified, so
the remaining law is an associated FK law. Its conditional
covariance is nonnegative for every pattern. If a<=a', a
common-uniform heat-bath coupling on the remaining edges preserves
order: more open observed edges give a coarser boundary partition,
and each conditional open probability is t or p, increasing with
the rest of the configuration and that partition. Choose every
remaining edge with positive update probability. The finite
positive-parameter chains are irreducible, and a stationary limit
of the ordered coupling compares their conditional laws.
Quotient loops have the constant conditional probability p.
Thus both conditional means E[F|a] and E[G|a] increase with a.
The D-marginal is associated, so their covariance is nonnegative.
The total covariance identity then permits keeping any one of the
nonnegative conditional covariance terms with its true probability.
Association without this conditional monotonicity would not suffice.

Return to a fixed i, and choose any (u,v,z) in C_K(e_i).
The edge f={u,z} is present at every restoration stage and is
counted by S^K. Let D_i be all edges of E_(i-1) incident to u
other than f. The edge e_i is still absent, so |D_i|<=4.
Let C_i be the event that every edge in D_i is closed. Actual
finite energy, including under previous observations, gives

\[
 P_{\varphi_{E_{i-1}}}(C_i)\ge
 (1-p)^{|D_i|}\ge(1-p)^4.
 \tag{AG13}
\]

Conditional on C_i, u is a leaf attached only by f. Define

\[
 L_i=E_{i-1}\setminus\operatorname{star}_E(u).
 \tag{AG14}
\]

This graph includes all H_(K,u) edges and may additionally include
previously restored K edges away from u. It retains u isolated.
The conditional law is obtained from phi_(L_i) by adding one
independent leaf bit:

\[
 B=\eta_f\sim\operatorname{Bernoulli}(t),\qquad
 B\ \hbox{independent of the configuration on }L_i.
 \tag{AG15}
\]

Indeed opening f merges the isolated u component with exactly one
other component, so its open/closed weight ratio is p/[2(1-p)].
This yields t=p/(2-p), independently of the exterior configuration.

On the L_i configuration define

\[
 \begin{split}
 M_z^K&=\sum_{a\ne u}w_a
      1_{\{z\leftrightarrow a\ {\rm using\ only}\ H_{K,u}\}},\\
 J_i&=1_{\{z\leftrightarrow v\ {\rm using}\ L_i\}},\\
 S_{\rm ext}^K&=\sum_{a,b\ne u}w_aw_b
      1_{\{a\leftrightarrow b\ {\rm using\ only}\ H_{K,u}\}}.
 \end{split}
 \tag{AG16}
\]

Previously restored K edges may affect the law of these functions,
but they are never used by M_z^K or S_ext^K. In contrast J_i is
the actual connection indicator in the current graph L_i and may
use those restored edges. This distinction is essential.
All three functions are increasing on the L_i configuration.
The exact conditional identities are

\[
 S^K=S_{\rm ext}^K+w_u^2+2w_uBM_z^K,\qquad I_i=BJ_i.
 \tag{AG17}
\]

Independence of B gives, with covariances and expectations on L_i,

\[
 \begin{split}
 \operatorname{Cov}(S^K,I_i\mid C_i)
  ={}&t\operatorname{Cov}(S_{\rm ext}^K,J_i)\\
     &+2w_u\{t(1-t)E(M_z^KJ_i)
                   +t^2\operatorname{Cov}(M_z^K,J_i)\}.
 \end{split}
 \tag{AG18}
\]

The two displayed covariances are nonnegative by association in
the same L_i law. Association also gives

\[
 E_{\varphi_{L_i}}(M_z^KJ_i)
 \ge E_{\varphi_{L_i}}M_z^K\,
       E_{\varphi_{L_i}}J_i.
 \tag{AG19}
\]

## 4. Compare to the true cavity and sum

The graph H_(K,u) is a subgraph of L_i. Couple their free FK laws
monotonically by adding the extra edges. The function M_z^K is
increasing in their common H_(K,u) bits and ignores the additions.
Its expectation in the lower law is exactly F_(H_(K,u))(z;w):
the excluded a=u term has zero connection since u is isolated.
A connection in H_(K,u) also implies the same connection in L_i.
Consequently

\[
 E_{\varphi_{L_i}}M_z^K\ge F_{H_{K,u}}(z;w),\qquad
 E_{\varphi_{L_i}}J_i\ge G_{H_{K,u}}(z,v).
 \tag{AG20}
\]

This comparison is made after paying the actual closing event.
It does not identify the current outside marginal with a fresh
K-deleted law. The direction is sufficient precisely because
both quantities are nonnegative.

Apply AG12 to S^K,I_i and the pattern C_i, then use
AG13, AG18--AG20 and t/(1+tg_i)>=t/(1+t) in AG11. The result is

\[
 \Delta_i\ge c_{\rm leaf}\,
       w_uF_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v)
       =c_{\rm leaf}T_K(e_i;u,v,z).
 \tag{AG21}
\]

It holds for every allowed triple at this same stage.
We may therefore take one maximum, without adding more copies
of Delta_i. Sum AG21 over i in the exact telescope:

\[
 R_K\ge c_{\rm leaf}\sum_{e\in K}\max_{\mathcal C_K(e)}T_K
      \ge\frac{c_{\rm leaf}}{10}
          \sum_{e\in K}\sum_{\mathcal C_K(e)}T_K.
 \tag{AG22}
\]

This proves AG7. For every clean plaquette, its two-edge path in
H_(K,u) is open with probability at least t^2, proving AG8.
The conditional events used for different increments need not
occur simultaneously. Each event pays one numerical covariance
bound in its own correctly normalized pre-restoration law.
No product of their probabilities is taken.

Combining the result with AG3 gives the deterministic bounds

\[
 0\le A_K(w)\le\frac{V}{c_{\rm leaf}},\qquad
 0\le B_K(w)\le\frac{10V}{c_{\rm leaf}}.
 \tag{AG23}
\]

In particular the sum over K is not integrated by assuming that
|K| has a finite mean. Its whole value is already bounded.

## 5. Critical limit and the original history average

Now fix beta=beta_c and the original infinite free zero-field,
unit nearest-neighbor model on the cubic lattice. Fix finite K
and a summable nonnegative source. First take finite source support
and free boxes containing K and all incident edges relevant to
the finite list of choices. Every graph E_i, L_i and H_(K,u)
is a fixed finite deletion of the original graph in this passage.

The fixed-deletion FK/spin limits and the outside marginal identity
are the adopted [MH], [PT] and [OF] inputs. They can also be passed
using their monotone free-box couplings for each of these fixed
deletion graphs. A connection of fixed vertices has a finite open
path witness; in such a monotone coupling the indicators converge.
The finite-energy conditioning events here retain a strictly
positive fixed lower probability. Thus every finite-source term
and inequality above passes through the fixed-graph free limit.

Only afterward remove source truncation. Connection probabilities
are bounded by one, the omitted field mass is at most the omitted
sum of weights, and the quadratic source tail is at most twice W
times that omitted sum. At fixed K there are finitely many terms
and choices, so the fields, maxima, S^K expectations and bounds
converge. No uniform bound on W over source scales is required.
This proves AG7--AG23 for the specified infinite state.

For the original completed source-pair histories, use exactly

\[
 \nu(x,y,h)=\frac{w_xw_yG_c(x,y)}V\,
                         \pi_{x\to y}(h),\qquad
 \mathcal R=E_\nu R_{K_h}.
 \tag{AG24}
\]

The ordered pair belongs to the record; every zero query is kept.
The diagonal pair has its genuine empty history. The kernel pi
uses the original directed-neighbor order and first-target stop.
Proper completion and finite K_h almost surely are the inherited
critical [SP]/[MH]/[PT] input, not a new exploration-tail estimate.
The independent original FK sample and, when needed, independent
seed law rho are unchanged. The restoration order is used only
inside the proof of each fixed-K inequality.

By AG23 these history integrands are bounded at each fixed source.
Taking the original average gives

\[
 \boxed{\quad
 \mathcal R\ge c_{\rm leaf}E_\nu A_{K_h}(w)
 \ge\frac{c_{\rm leaf}}{10}E_\nu B_{K_h}(w).
 \quad}
 \tag{AG25}
\]

Including rho leaves the same expressions since A_K and B_K do
not depend on the seed. In the actual prefix experiment of [PT],
the left side is E_(nu times rho times phi_c) sum_j q_j.
This is a total-budget identity; no assertion about a specific
early prefix, an individual q_j or the query count follows.

For the original variance-normalized Gaussian, at every fixed
real N>=4 put

\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=\mu_c\!\left[\left(\sum_xg_N(x)\sigma_x\right)^2\right],\qquad
 w_N=g_N/A_N,\quad V_N=1.
 \tag{AG26}
\]

Nonnegative correlations and summability make A_N positive and
finite. Equations AG23--AG25 apply on this full real domain without
an infrared estimate or a critical exponent. A positive lower
bound uniform in N on E_(nu_N) A_(K_h)(w_N) would suffice for
positive macroscopic total outside response. No such uniform
lower bound is proved here.

## 6. A true original history on which this geometry vanishes

The next example is within the original lattice and original
history rule. Fix x and let y be the last of its six neighbors
in the prescribed initial directed-neighbor order. Let h_star
have five zero queries followed by the odd query {x,y}:

\[
 K_{h_{\rm star}}=\operatorname{star}(x),\qquad
 L_{h_{\rm star}}=1,\quad N_{h_{\rm star}}=6.
 \tag{AG27}
\]

The trail immediately reaches y and stops. Thus this is an actual
admissible history, with the five zeros still present in K.
For a finite free box containing this neighborhood, let
Z_empty(F) be its even high-temperature partition sum. The fixed
history bijection removes its sole odd edge, leaving an arbitrary
even configuration on E minus K. Hence the exact pair kernel is
t Z_empty(E minus K)/Z_{x,y}(E).

In the true lower FK law let D_K be the restored-factor density.
The fixed-edge-set spin expansion gives

\[
 D_K=E_\epsilon\prod_{\{a,b\}\in K}
           (1+t\epsilon_{C(a)}\epsilon_{C(b)}),\qquad
 E_{\varphi_{E\setminus K}}D_K
                  =\frac{Z_\varnothing(E)}
                         {Z_\varnothing(E\setminus K)}
                  \le(1+t)^6.
 \tag{AG28}
\]

Multiplying the actual pair kernel by its original source weight
cancels its two-point denominator:

\[
 \nu(x,y,h_{\rm star})
   =\frac{t w_xw_y}{V E_{\varphi_{E\setminus K}}D_K}
   \ge\frac{t}{(1+t)^6}\frac{w_xw_y}V.
 \tag{AG29}
\]

The same fixed-history identity holds in the infinite critical
state by the bounded finite-K tilt in [SP]. The upper bound on
D_K and the positive normalizer are unchanged in that passage.
In particular the atom has positive mass for the full Gaussian.

For this K, an oriented edge starting at x has no retained
neighbor f. If its orientation starts at another endpoint u,
then v=x is isolated in H_(K,u), and every allowed z differs
from x. Thus G_(H_(K,u))(z,x)=0. It follows exactly that

\[
 A_K(w)=B_K(w)=0.
 \tag{AG30}
\]

Nevertheless its outside response is positive when source weights
at two perpendicular neighbors a,b of x are positive. To verify
this under the true laws, let Q=phi_(E minus star(x)).
The isolated center x has an independent fair color. Average its
color first in AG28. For a subset B of the six neighbors, let
I_B be the indicator that every outside cluster contains an even
number of vertices of B. Then

\[
 D_K=\sum_{\substack{B\subset\{v:v\sim x\}\\ |B|\ {\rm even}}}
                    t^{|B|}I_B,\qquad
 I_{\{a,b\}}=1_{\{a\leftrightarrow b\}}.
 \tag{AG31}
\]

Each I_B is increasing in the outside bits: joining blocks whose
B-parities are already all even preserves that property.
All coefficients are nonnegative. Association therefore allows
keeping the single pair term in Cov_Q(S^K,D_K).
The same two ordered source terms as in [OF] give
Cov_Q(S^K,1{a connected to b})>=2w_aw_b g(1-g),
where g=G_(E minus star(x))(a,b).

The two-edge path a to a+b-x to b avoids x, so g>=t^2.
Closing the remaining five edges at a isolates it, giving
1-g>=(1-p)^5. Using the exact outside density D_K/E_Q D_K,

\[
 R_K=\frac{\operatorname{Cov}_Q(S^K,D_K)}{E_QD_K}
 \ge\frac{2t^4(1-p)^5}{(1+t)^6}\,w_aw_b>0.
 \tag{AG32}
\]

All calculations first hold in a fixed sufficiently large free
box and pass to the original critical state as above.
Multiplication by AG29 yields an explicitly paid positive
contribution of this very history whenever its four displayed
source weights are positive:

\[
 \nu(x,y,h_{\rm star})R_K
 \ge\frac{2t^5(1-p)^5}{(1+t)^{12}V}
                    w_xw_yw_aw_b.
 \tag{AG33}
\]

This is not a counterexample to AG7. It shows that no positive
uniform reverse comparison A_K>=c R_K holds even on every
admissible original history with a full Gaussian source.
It also makes no assertion that these local atoms carry a
nonvanishing fraction of the original history average as N grows.

## 7. Sources, formation and what remains

The source and target definitions come from [OF], SP1--SP6 in [SP],
and the completed outside framework of [MH] and [PT].
The paid conditional covariance and leaf mechanism is the one
fully written in [CF], CF6--CF16. Here its proof is recalled and
its use is changed to a fixed S^K under successive restoration;
AG16--AG20 explicitly separate the retained-edge field from the
connection that may use earlier restored edges.

The sole new mathematical author is /root/linear_response.
The author formed this restoration/max-sum candidate and the
star-history limitation before writing the manuscript. Root
selected it as B25 and required its exact law, source and
integrability scope; root supplied no proof step or repair.
The exact source identities, personal reading and author
readback are in the
[separate formation record](../msg/formation-additive-cavity-geometry-batch-25.md).

Own work files were searched for successive restoration,
one-edge-at-a-time telescopes, fixed S^K, local additivity and
clean-plaquette forms. No identical earlier statement was found
by that search. This records a limited repository deduplication
check, not a literature-wide priority claim. The classical FK
association, finite energy, edge density and backbone identities
are credited as inherited inputs.

No numerical enumeration, simulation, symbolic algebra program,
mathematical diagnostic or formal prover was used. Python was
used only through uv for document identities, control bytes and
equation labels. The earlier B20 diagnostic was not rerun.

The geometric quantities are computed in genuine deleted
cavities, not replaced by fields from the original lattice.
Their actual source/history average has no proved positive
macroscopic lower bound. The star example prevents treating
this sufficient quantity as a complete response identity.
No early linear response budget, spatial tightness, fixed
pure-power normalization or same amplitude, all-real-mesh
unique field with all Schwartz mixed moments, non-Gaussian
limit, complete OS/clustering, smooth separated kernels or
finite-image Mobius/SCT covariance is proved by this batch.

[OF]: one-edge-response-floor-batch-21.md
[CF]: cavity-one-query-response-floor-batch-23.md
[PT]: prefix-variance-localization-batch-16.md
[SP]: https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md
[MH]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
