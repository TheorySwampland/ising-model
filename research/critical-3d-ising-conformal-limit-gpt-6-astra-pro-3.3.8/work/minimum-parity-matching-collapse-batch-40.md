# The whole minimum parity-matching certificate vanishes

Unit **Ising 3.3.8**. Batch **40**, 2026-10-12 UTC.
Mathematical author: **/root/linear_response**.
Status: complete author candidate; nonauthor review pending.
The original non-Gaussian conformal-limit question remains **OPEN**.

## 1. Result and its precise object

For the original Gaussian source/history law, the complete minimum
matching certificate of PM36 tends to zero. This covers every actual
vacuum label, all its odd clusters, and history-dependent dominated
mixed probes. In fact the bound is uniform over every even marked
set in a growing neighborhood of the actual history, when that set
is selected before a fresh deleted-FK sample.

The mechanism is not a small-label estimate alone. Many marked
vertices can be isolated at a uniform finite-energy cost. Large
odd clusters can then be paired with distinct isolated ones; the
other odd clusters carry source mass inside a small history buffer.
The old original-history hit theorem pays that buffer mass.

This is an upper bound on a specific lower certificate. It is not
an upper bound on the complete outside response or Ising loss.
The positive matching-mean premises in PW38 and VI39 therefore
cannot hold for this minimum certificate in the original family.
Their proved conditional implications are unchanged.

Let E be the nearest-neighbor edge set of the cubic lattice.
All present edges have the original coupling beta_c. Write
phi_E for the prescribed critical free FK-Ising law and G_E for
its two-point function. Fix a nonzero nonnegative summable source w:

\[
 V=\sum_{x,y}w_xw_yG_E(x,y),\quad
 F(x)=\sum_yw_yG_E(x,y),\quad F_*=\sup_xF(x),\quad
 a_*=\sup_x w_xF(x),\quad n_{\rm eff}=V/F_*^2.
 \tag{MC1}
\]

The diagonal makes V positive. Let h have the original completed
source/history law nu_w. Its finite queried edge set K_h retains
every zero query. Its visited set V_h is the actual odd-trail
vertex set, with both K_h and V_h empty on the diagonal history.
Put

\[
 H_h=E\setminus K_h,\qquad
 D_{h,d}=V_h+B_d,\qquad
 B_d=\{z:|z|_1\le d\},\qquad \varnothing+B_d=\varnothing .
 \tag{MC2}
\]

All vertices remain in H_h. We use the original fact
V(K_h) subset D_{h,1}. Conditional on h, a fresh phi_{H_h}
sample is independent of all label or probe choices made below.

For a finite even set A, enumerate all its odd H-clusters
C_1,...,C_q, with q even. Include clusters of zero source mass.
Set M_i=sum_{x in C_i}w_x and define

\[
 m_A^H(w)=\min_{\mathcal P}
       \sum_{\{i,j\}\in\mathcal P}2M_iM_j,\qquad
 e_A^H(w)=E_{\varphi_H}m_A^H(w).
 \tag{MC3}
\]

The minimum is over perfect matchings; it is zero when q=0.
This is exactly PM10, without a factor involving g_A or a
replacement of the true vacuum normalizer. Define the finite maximum

\[
 \Xi_{d,w}(h)=\frac1V
   \max_{\substack{A\subset D_{h,d}\\|A|\ {\rm even}}}e_A^{H_h}(w),
 \qquad d\ge1 .
 \tag{MC4}
\]

It includes A empty and is zero for the empty history. It is a
maximum of fresh expectations, not an expectation of a maximum
chosen after looking at the FK configuration.

Let b_R=|B_R| and s_R=|B_R\setminus B_{R-1}|. For integers R>=1,
the adopted MB7 and MB8 quantities are

\[
 b_R=\frac{4R^3+6R^2+8R+3}{3},\qquad s_R=4R^2+2,\qquad
 \theta_R(w)=\min\left\{1,\frac{b_{R-1}a_*+s_RF_*^2}{V}\right\}.
 \tag{MC5}
\]

Use the original full FK cluster C_0 to define

\[
 p_r=\varphi_E\{\operatorname{diam}_1 C_0>r\},\qquad
 \tau=e^{-12\beta_c},\quad
 \zeta=\tau/4,\quad
 \kappa=\tau(1-\log2)/4,\quad C_0^{\rm lin}=2/\tau .
 \tag{MC6}
\]

Here C_0 in p_r is a cluster; C_0^{lin} is the PMB constant.
All four displayed constants are positive. Critical FK clusters
are finite almost surely, so p_r decreases to zero. The precise
external input and its normalization are explained in section 2.

**Theorem.** For every integer d,r,m>=1 and every source in MC1,

\[
 0\le E_{\nu_w}\Xi_{d,w}
 \le\min\left\{1,\
 \frac{C_0^{\rm lin}m}{n_{\rm eff}}
 +2\sqrt{\theta_{d+r}(w)}
 +\sqrt{3\left(e^{-\kappa m}+p_r/\zeta\right)}
 \right\}.
 \tag{MC7}
\]

No moment of |K_h|, |V_h|, |A| or the history lifetime is required.
In particular this is uniform in every history-dependent label law
on the even subsets of D_{h,d}, provided the added FK law remains
fresh conditional on h and that label.

For every real N>=4 use exactly the original source

\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=G_E(g_N,g_N),\qquad
 w_N=g_N/A_N,\qquad V_N=1,\qquad \nu_N=\nu_{w_N}.
 \tag{MC8}
\]

The already paid PB/MB constants c_G,c_eff>0 give the explicit bound

\[
 E_{\nu_N}\Xi_{d,w_N}\le
 \min\left\{1,\
 \frac{C_0^{\rm lin}m}{c_{\rm eff}N}
 +2\sqrt{\min\left\{1,\frac{b_{d+r-1}}{c_GN^3}
                          +\frac{s_{d+r}}{c_{\rm eff}N}\right\}}
 +\sqrt{3\left(e^{-\kappa m}+p_r/\zeta\right)}
 \right\}.
 \tag{MC9}
\]

Consequently, for every deterministic integer d_N>=1 with
d_N=o(sqrt(N)), one has

\[
 E_{\nu_N}\Xi_{d_N,w_N}\longrightarrow0.
 \tag{MC10}
\]

This uses all real N and the actual A_N. It asserts no pure-power
asymptotic, one-arm exponent, or quantitative rate for p_r.

## 2. Critical state and two uniform moment facts

The FK parameter is p=1-e^{-2 beta_c}, with cluster weight two.
The critical no-infinite-cluster input is stated explicitly in
[Panis, arXiv:2406.15243v2, section 1.1, (1.1)--(1.5)](https://arxiv.org/html/2406.15243v2#S1.SS1).
There the critical spontaneous magnetization is zero and equals
the wired probability of an infinite cluster. Free FK is dominated
by wired FK, so the original free critical cluster is finite almost
surely. Countability gives this for every vertex. No IIC or
high-dimensional susceptibility conclusion of that paper is used.
Our earlier block-mechanism section 2 already adopted this input.

Since deleting edges preserves FK stochastic domination, for any
fixed H subset E and any vertex a,

\[
 \varphi_H\{\operatorname{diam}_1 C_a>r\}\le p_r,\qquad p_r\downarrow0.
 \tag{MC11}
\]

The diameter event is increasing and is a union of finite path
witnesses. Translation invariance belongs to the full phi_E only;
no translation invariance of a deleted H is assumed.

Let

\[
 S=S_w^H=\sum_{C\in\mathcal C(H)}M_w(C)^2,\qquad V_H=E_{\varphi_H}S.
 \tag{MC12}
\]

AM--GM on every pair of any perfect matching gives, pointwise,

\[
 0\le m_A^H(w)\le\sum_{\text{A-odd }C}M_w(C)^2\le S,\qquad
 e_A^H(w)\le V_H\le V.
 \tag{MC13}
\]

Thus the cap one in MC7 holds already for each fresh label mean.
This follows directly from the actual minimum matching; it does
not place a pointwise cap one on its raw configuration cost.

We also need

\[
 E_{\varphi_H}S^2\le3V_H^2\le3V^2.
 \tag{MC14}
\]

Here is a finite-graph proof fixing the source and field scope.
For X=sum_x w_x sigma_x and f(s)=log E_mu exp(sX), the finite
nonnegative-field GHS inequality in PB6 gives f'''(s)<=0 for s>=0.
The coefficients w are nonnegative. At zero field f'''(0)=0
by spin reversal, hence f''''(0)<=0 by its right derivative.
Analyticity on a finite graph gives
E X^4-3(E X^2)^2=f''''(0)<=0.

Conditional on FK bonds, independent fair cluster signs have
E(X^2|omega)=S. Conditional Jensen therefore gives
S^2<=(E(X^4|omega)), and integration proves MC14. Equivalently,
the exact coloring identity is E(X^4|omega)=
3S^2-2 sum_C M_w(C)^4. Finite source cutoffs and free exhaustion
give the stated fixed-H inequality, as detailed in section 7.
No signed-source fourth-cumulant inequality is used.

## 3. Uniformly many isolated odd clusters

Fix H, A and k=|A|>0 before the fresh FK draw. Choose the larger
class A_0 of the inherited bipartition, so n=|A_0|>=k/2.
For each a in A_0 let E_a be the event that all present H-edges
incident to a are closed. Then C_a={a} and it is A-odd.
Different selected vertices have edge-disjoint incident stars.
They may share neighboring vertices; that causes no difficulty.

For a single FK edge the conditional open probability, with all
other bits fixed, is either p or p/(p+2(1-p)). Thus every closed
conditional probability is at least 1-p=e^{-2 beta_c}.
There are at most six present incident edges. Sequential revelation
of those edges, followed by conditional averaging, gives

\[
 \varphi_H(E_a\mid\text{any previously revealed other stars})
 \ge e^{-12\beta_c}=\tau .
 \tag{MC15}
\]

A star with no present edges succeeds with probability one.
No independence of FK stars is claimed. Order the n stars and
write Y=sum_{a in A_0}1_{E_a}. For lambda>=0, repeated conditioning
gives its actual probability-generating bound

\[
 E_H e^{-\lambda Y}
 \le(1-\tau+\tau e^{-\lambda})^n
 \le\exp[-\tau n(1-e^{-\lambda})].
 \tag{MC16}
\]

At lambda=log2, exponential Markov at zeta k yields

\[
 \varphi_H(Y<\zeta k)
 \le e^{(\log2)\zeta k-\tau k/4}
 =e^{-\kappa k}.
 \tag{MC17}
\]

This also covers nonintegral thresholds: the event keeps its
literal integer-valued meaning. Each successful star contributes
a different singleton odd cluster.

Let Z be the number of A-odd clusters of diameter greater than r.
Each such cluster contains at least one marked vertex. Hence

\[
 Z\le\sum_{a\in A}1_{\{\operatorname{diam}_1 C_a>r\}},\quad
 E_H Z\le kp_r,\quad
 \varphi_H(Z>\zeta k)\le p_r/\zeta .
 \tag{MC18}
\]

The final upper bound may exceed one; it is still a valid bound.
No independence of Y and Z or of the marked-cluster events is used.
Combining MC17 and MC18, the good event

\[
 \mathcal G=\{Y\ge\zeta k,\ Z\le\zeta k\}
 \quad\text{satisfies}\quad
 \varphi_H(\mathcal G^c)\le e^{-\kappa k}+p_r/\zeta .
 \tag{MC19}
\]

On this event Y>=Z as integers.

## 4. Pairing large clusters with singletons, using actual masses

Suppose now that A subset D_{h,d} and H=H_h. On the good event,
pair each of the Z large odd clusters with a distinct successful
singleton odd cluster. These sets are disjoint because r>=1.
After removing the resulting 2Z clusters, every remaining odd
cluster is small, and their number is even. Pair them arbitrarily.
This gives a perfect matching of every odd cluster, including
all clusters of zero mass.

Call an odd cluster small if its diameter is at most r, and set
S_sm=sum_{small odd C}M_w(C)^2. Every pair in this construction
has at least one small member. Choose one such member per pair.
The two lists of pair members have disjoint indices; Cauchy--Schwarz
and the minimality of m_A yield

\[
 m_A^H(w)\,1_{\mathcal G}
 \le2\sqrt{S_{\rm sm}S}\,1_{\mathcal G}.
 \tag{MC20}
\]

Each small odd cluster meets A and lies entirely in D_{h,d+r}.
All its source mass, not just its marked vertex, is therefore
contained in that buffer. Pointwise,

\[
 S_{\rm sm}\le
 \sum_{\substack{x\in D_{h,d+r}\\y\in\mathbb Z^3}}
 w_xw_y1_{\{x\leftrightarrow_H y\}}.
 \tag{MC21}
\]

For R>=1 introduce the deterministic-in-fresh-FK covariance mass

\[
 T_{h,R}(w)=\sum_{\substack{x\in D_{h,R}\\y\in\mathbb Z^3}}
                  w_xw_yG_E(x,y),\qquad 0\le T_{h,R}\le V.
 \tag{MC22}
\]

FK comparison gives E_H S_sm<=T_{h,d+r}. On the bad event use
the full pointwise bound m_A<=S in MC13. The two applications
of Cauchy--Schwarz, MC14 and MC19 prove

\[
 \begin{split}
 e_A^{H_h}(w)
 &\le 2\sqrt{E_HS_{\rm sm}\,E_HS}
       +\sqrt{E_HS^2\,\varphi_H(\mathcal G^c)}\\
 &\le 2\sqrt{V T_{h,d+r}(w)}
       +\sqrt3 V\sqrt{e^{-\kappa k}+p_r/\zeta}.
 \end{split}
 \tag{MC23}
\]

This pays the exceptional event with its actual fresh probability
and a uniform second moment. It does not replace an upper
conditional posterior or condition the original history favorably.

## 5. All label sizes and the original history average

For small k we adopt the already proved PMB4 bound on the same
fresh deleted law:

\[
 e_A^{H_h}(w)\le C_0^{\rm lin}kF_{*,H_h}^2
                       \le C_0^{\rm lin}kF_*^2 .
 \tag{MC24}
\]

This holds for every even A, including labels of zero vacuum
probability, with the empty case separately zero. The last
comparison is the ordinary full/deleted two-point comparison.
The count k is not the number of outside FK observations.

For k<=m use MC24. For k>m use MC23 and e^{-kappa k}<=e^{-kappa m}.
The following bound holds simultaneously for all admissible A:

\[
 \Xi_{d,w}(h)\le
 \min\left\{1,\
 \frac{C_0^{\rm lin}mF_*^2}{V}
 +2\sqrt{T_{h,d+r}(w)/V}
 +\sqrt{3(e^{-\kappa m}+p_r/\zeta)}
 \right\}.
 \tag{MC25}
\]

Only maxima of the already taken fresh expectations are used.
There is no union bound over the number of subsets of D_{h,d}.

The exact old MB7 source-hit bound is
nu_w(x in D_{h,R})<=theta_R(w), for every fixed x and R.
It includes the original root marginal and the empty diagonal
history. Positive Tonelli applied directly to MC22 gives

\[
 E_{\nu_w}T_{h,R}(w)
 =\sum_{x,y}w_xw_yG_E(x,y)\nu_w(x\in D_{h,R})
 \le V\theta_R(w).
 \tag{MC26}
\]

This is a base-covariance mass estimate. It is not obtained by
reversing MB's upper bound on near response. Jensen in the actual
nu_w average of MC25 now proves MC7, while MC13 gives its cap one.

For MC8, PB and MB18--MB19 give, for all real N>=4,

\[
 F_{*,N}^2\le(c_{\rm eff}N)^{-1},\qquad
 a_{*,N}\le(c_GN^3)^{-1},\qquad
 c_G=e^{-3/2}(3/4)^3 .
 \tag{MC27}
\]

Substitution proves MC9. For any d_N=o(sqrt(N)), choose integers
m_N tending to infinity with m_N=o(N), and r_N tending to
infinity with r_N=o(sqrt(N)). Then d_N+r_N=o(sqrt(N)), so
both displayed terms in theta tend to zero. Also p_{r_N} tends
to zero by MC11. This proves MC10 without any quantitative
critical one-arm input. For example m_N=floor(sqrt(N)) and
r_N=floor(N^{1/4}) work. For d=1 the explicit remaining bound is
O(N^{-1/4})+sqrt(3 exp(-kappa m_N))+
sqrt(3 p_{r_N}/zeta); the last term has no asserted power rate.

## 6. Actual vacuum labels and dominated mixed probes

Retain exactly PM's marginal

\[
 q_K(B)=
 \frac{t^{|B|}g_{\partial B}^{H}}
      {\sum_{B'\subset K}t^{|B'|}g_{\partial B'}^{H}},
 \quad t=\tanh\beta_c,\quad
 g_A^H=\varphi_H(I_A^H),\quad H=E\setminus K .
 \tag{MC28}
\]

It is the restriction of an independent original even vacuum
high-temperature configuration. For every subset B of K,
partial B is an even subset of V(K), so MC4 at d=1 covers it.
This uses no assertion about k under the vacuum beyond its
definition, and in particular no VI39 lower-tail theorem.

If 0<=f,g<=w are frozen with h and B before the fresh sample,
the mixed matching cost from PMB3 obeys
m_A^H(f,g)<=m_A^H(w). Indeed evaluate its cost on a minimizing
matching for w; every mixed pair cost is at most 2M_w(C_i)M_w(C_j).
This also permits an independent label/probe seed.

Consequently the actual complete mixed matching certificate satisfies

\[
 \begin{split}
 0\le\mathcal M_h(f,g)
 &=\sum_{B\subset K_h}q_{K_h}(B)
           E_{\varphi_{H_h}}m_{\partial B}^{H_h}(f,g)\\
 &\le V\Xi_{1,w}(h).
 \end{split}
 \tag{MC29}
\]

No g_A factor is lost or inserted. The fresh sample in this
formula is unconditioned phi_H; the conditioned law used to
prove PM's lower comparison remains its separate construction.

For the original Gaussian and arbitrary such dominated probe choices,

\[
 E_{\nu_N}\mathcal M_h(f,g)\longrightarrow0,\qquad
 \Xi_{d_N,w_N}\longrightarrow0
 \ \text{in }L^1(\nu_N)\text{ and in }\nu_N\text{-probability}.
 \tag{MC30}
\]

The raw mixed cost also tends to zero in probability under
the original joint law nu_N(dh)q_K(dB)phi_H(domega), by
its nonnegativity, MC29 and Markov. No configurationwise
uniform bound by one is needed for that assertion.

PM/PMB's separate lower comparison, for probes fixed with h
before the label, is
mathcal M_h(f,g)<=R_{K_h}(f,g)<=L_{K_h}(f,g)<=G_E(f,g).
Hence MC30 makes this particular minimum-matching lower witness
asymptotically insufficient to pay positive macroscopic response.
It gives no upper bound tending to zero for R or L. In particular
clusters carrying far source mass can still merge in the actual
parity-conditioned upper law at a cost larger than this minimum.
An after-FK choice of A, or an expectation of its pointwise
maximum, is not controlled by MC7.

## 7. Finite proof, canonical limits, sources and remaining task

MC13--MC24 can first be proved on finite free subgraphs of E,
with finite source support and fixed finite A. Their degree,
bipartition and finite-energy constants are independent of
the box or the deleted set. Each finite graph is dominated
by full critical phi_E, which supplies the same p_r.

MC15--MC17 only condition on finitely many earlier star bits.
Their finite-cylinder conditional inequalities pass to fixed-H
free limits; alternatively their integrated generating-function
inequalities pass directly. An infinite outside specification
or independence after adaptive cluster exploration is unnecessary.

For fixed finite K,A and source support, a monotone free-exhaustion
FK coupling makes the partition of the finitely many marked and
source vertices eventually agree with its limit: every pair
connected in the limit has a finite open path witness. All
finite minima in MC3 therefore converge. S and S squared
converge as well on finite support. The finite fourth-moment
bound, comparison and uniform inequalities pass to the exact
canonical phi_{E\setminus K}.

Next increase finite nonnegative source cutoffs to w. Each
cluster mass increases, and the minimum over the finitely many
matchings of its A-odd clusters converges to the full cost.
The fixed bound (sum_x w_x)^2 and the corresponding fourth
power are finite for each fixed w; the displayed uniform
moment bounds are stronger and remain valid. Tonelli or
dominated convergence pays all these fixed-source passages.
No uniform-in-N l1 source norm is assumed.

Only after those fixed-K statements are established is the
already completed infinite-history law nu_w averaged. Its
proper completion and original hit bound are the paid MB/SP
inputs, not conclusions of this argument. Its finite D_{h,d}
makes the maximum measurable. Choices growing with N are made
after the fixed-N, fixed-parameter inequality. The diagonal
empty history and every zero-mass or zero-label case remain.

| Source | Exact input and boundary |
|---|---|
| [PM36](parity-cluster-matching-response-batch-36.md) and [complete review](../msg/review-parity-cluster-matching-batch-36.md) | Full minimum over all odd clusters, actual vacuum marginal, full-H response target and canonical fixed-K/source passage. |
| [PMB37](linear-parity-matching-budget-candidate.md) and [complete review](../msg/review-linear-parity-matching-budget-candidate.md) | The uniform linear small-mark bound MC24, bipartite finite-energy scope, mixed definition. MC15--MC17 repeat the elementary closed-star mechanism explicitly. |
| [MB32](mesoscopic-history-buffer-batch-32.md) and [complete review](../msg/review-mesoscopic-history-buffer-batch-32.md) | Actual visited set, root/diagonal convention, original growing-buffer hit MC5/MC26, and all-real Gaussian MC27. The r=0 hit remains credited to SP. |
| [PB18](pinned-prefix-budget-batch-18.md) | Finite inhomogeneous nonnegative-field GHS PB6 and the adopted full spectral/Gaussian bounds. No new spectral-density or ancestor-primary audit is claimed. |
| [Block mechanism, section 2](block-mechanism.md) and the fixed Panis paper above | Earlier use of critical FK finiteness and conditional-color moment bounds. Only Panis section 1.1 is adopted here; the new matching proof does not use an IIC theorem. |
| [PW38](parity-window-matching-budget-batch-38.md) and [VI39](vacuum-parity-interface-batch-39.md) | Scope context only. Their window necessities remain valid. Neither their count-scale bounds nor VI's vacuum concentration is an MC premise. |

The new steps are the large/small odd-cluster matching with its
actual exceptional-event cost, its combination with the original
history covariance mass, and the maximum over every preselected
even marked set in a growing buffer. Detailed actual source
reads, unused navigation, proof formation and self-reception
are kept in the separate formation record. No numerical,
enumeration, symbolic or executable mathematical program was used.

This closes one collective certificate route, beyond the older
isolated-leaf and local-block obstructions. It does not resolve
the full original response, a fixed pure-power normalizer,
full-sequence continuum uniqueness, non-Gaussianity or complete
conformal covariance. Those remain the research task.
