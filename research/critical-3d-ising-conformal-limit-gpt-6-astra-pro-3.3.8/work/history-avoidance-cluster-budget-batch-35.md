# History avoidance and independent FK source-cluster intersections

Unit **Ising 3.3.8**, batch **35**. Date: 2026-10-12 UTC.
Authors: **/root / Lacia** and **/root/linear_response**, with the
convergent-formation boundary stated in Section9.
Complete nonauthor review is pending. The original problem remains OPEN.

**Result.** The actual first-pair history that avoids a deleted vertex
set has an unnormalized weight dominated by the history on the isolated
graph. All extra zero queries are retained in the comparison. This gives
a lower bound on its original hit probability by the true spin variance
loss from isolating that set.

Averaging that inequality against the source-square masses of an
independent original FK sample produces an intersection budget involving
the fourth cluster mass, the variance of the FK source-square observable,
and an essential source-diagonal correction. This is a lower bound for
the actual history/FK intersection. It is not a lower bound for outside
response; a finite tree separates those two objects.

The same batch assesses FH34's cardinality relaxation. Its all-real
Gaussian cutoff at o(N) has a source-square tail tending to one under
already adopted original critical estimates. Even optimizing the coarse
N-based cutoff gives an upper certificate tending to one. The complete
spatial potential remains a different, unresolved quantity.

## 1. Exact finite histories and graph notation

First let E be a finite free nearest-neighbor graph, with all its vertices
retained under edge deletion and all present edges at the same beta>0.
For J subset E write
\[
 Z_A(J)=\sum_{\substack{\eta\subseteq J\\\partial\eta=A}}t^{|\eta|},
 \qquad t=\tanh\beta,\qquad
 G_J(x,y)=\frac{Z_{\{x,y\}}(J)}{Z_\varnothing(J)}\quad(x\ne y),
 \qquad G_J(x,x)=1 .
 \tag{HI1}
\]
A source set is reduced modulo two. All parity partition functions here
are finite, and the vacuum one is at least one.

Use the fixed directed-neighbor orders of the original SP first-pair
kernel, restricting the same orders whenever the graph is reduced.
Starting at x, query unqueried incident edges in order until an odd edge
is found, follow that edge, and stop immediately upon reaching y.
The history records all queried edges K_h and all their bits; its odd
trail k_h has L_h edges. It may revisit a vertex but not an edge.
The parity invariant ensures termination on a finite graph for x!=y
with feasible sources. Its unnormalized history measure is
\[
 \lambda_J(x,y;h):=G_J(x,y)\pi^J_{x\to y}(h)
       =t^{L_h}\frac{Z_\varnothing(J\setminus K_h)}
                         {Z_\varnothing(J)} .
 \tag{HI2}
\]
This is the credited SP3 cylinder identity. A parity-zero query deletes
its edge from the numerator; there is no independent factor 1-t.

For infeasible distinct sources, use the zero unnormalized measure and
do not divide by G_J=0. For x=y use exactly the original empty history,
with K_h=k_h=V_h=empty, lambda_J=1. This is not a completed exploration
of a sampled vacuum graph. Nonempty V_h contains the root, all odd-trail
vertices and the terminal vertex.

For nonzero w>=0, write W=sum_x w_x and put
\[
 V_J(w)=\sum_{x,y}w_xw_yG_J(x,y),\qquad V=V_E(w)>0,\qquad
 \nu_E(x,y,h)=\frac{w_xw_y}{V}\lambda_E(x,y;h).
 \tag{HI3}
\]
Thus the original source-pair, root, zero-query and diagonal conventions
are fixed before any later FK experiment.

## 2. Vacuum deletion ratios decrease when outside edges are added

For F subset E and A subset F,
\[
 \frac{Z_\varnothing(E\setminus A)}{Z_\varnothing(E)}
 \le
 \frac{Z_\varnothing(F\setminus A)}{Z_\varnothing(F)} .
 \tag{HI4}
\]
Here the edges of A are unchanged throughout the interpolation.
To prove it, write the physical spin partition function on the common
vertex set as
\[
 {\cal Z}(J)=2^{|{\cal V}|}\!
              \left(\prod_{e\in J}\cosh J_e\right)
              Z_\varnothing(J).
\]
In the ratio deleting A, the cosh factors outside A cancel, while
the product over A is fixed. Add an edge ab of E\F by increasing
its actual coupling s from zero to beta. Differentiating the log ratio
gives
\[
 \frac d{ds}\log
 \frac{Z_\varnothing(J_s\setminus A)}{Z_\varnothing(J_s)}
 =\mu_{J_s\setminus A}(\sigma_a\sigma_b)
                      -\mu_{J_s}(\sigma_a\sigma_b)\le0.
 \tag{HI5}
\]
The last sign is ordinary ferromagnetic two-point monotonicity, which
also follows directly from free q=2 FK comparison under edge deletion.
Integrating and adding the finitely many edges proves HI4. The proof
does not postulate a monotone coupling of the parity measures.

## 3. The zero-query skeleton map and actual avoidance

Fix F subset E and a distinct source pair. A terminal E-history whose
odd trail lies in F maps to an F-history by erasing every query in E\F.
Those erased queries all have bit zero. The queries of F remain in the
same order, with the same current active vertex after each odd step.
Conversely, given an F-history, insert the queries of E\F encountered
before each prescribed next odd step, with their bits zero.
This is a unique terminal E-history whose odd trail stays in F.

Previously queried edges are skipped in both procedures. The induction
over successive odd moves also handles vertex revisits and immediate
termination at y. Thus this is a bijection of the compatible terminal
histories, not a proposed identification of the two normalized laws.
Write h=ι(h_F) and K_h=K_{h_F} union Z, where Z subset E\F is the inserted
zero-query set. The odd length is unchanged. Positivity of the vacuum
polynomial, followed by HI4 with A=K_{h_F}, gives
\[
 \begin{split}
 \lambda_E(x,y;\iota(h_F))
 &=t^{L_{h_F}}\frac{Z_\varnothing(E\setminus(K_{h_F}\cup Z))}
                              {Z_\varnothing(E)}\\
 &\le t^{L_{h_F}}\frac{Z_\varnothing(E\setminus K_{h_F})}
                              {Z_\varnothing(E)}
 \le \lambda_F(x,y;h_F).
 \end{split}
 \tag{HI6}
\]
If F cannot join x,y both sets of such histories are empty. The diagonal
empty history has weight one under both laws and is handled separately.

Summing the actual terminal measures yields
\[
 G_E(x,y)\pi^E_{x\to y}(k_h\subseteq F)\le G_F(x,y),
 \qquad
 G_E(x,y)\pi^E_{x\to y}(k_h\nsubseteq F)
                          \ge G_E(x,y)-G_F(x,y).
 \tag{HI7}
\]
The diagonal formula has zero on both sides of the second inequality.
It is the unnormalized measure that is dominated; no statement that the
conditional avoiding law equals pi^F, or that normalized pi is monotone,
is made. With the unchanged source weights,
\[
 \nu_E(k_h\nsubseteq F)\ge\frac{V-V_F(w)}V .
 \tag{HI8}
\]

For a deterministic vertex set D, let F_D be E with every edge incident
to D deleted, keeping all vertices of D isolated. For a nonempty pair
history, an odd edge outside F_D occurs exactly when V_h meets D.
This includes a source starting or ending in D. For diagonal histories
both events are empty, regardless of the location of that source.
Consequently
\[
 \boxed{\quad
 \nu_E(V_h\cap D\ne\varnothing)\ge\frac{V-V_{F_D}(w)}V .
 \quad}
 \tag{HI9}
\]
All visits and all zero queries still come from the original E history.
In particular an isolated source diagonal is not charged as a visit.

## 4. Averaging over an independent original FK cluster

Let phi_E be the ordinary free q=2 FK law, independently of the entire
original (x,y,h). For a cluster C of this full FK sample define
\[
 M(C)=\sum_{x\in C}w_x,\qquad d(C)=\sum_{x\in C}w_x^2,\qquad
 S=\sum_C M(C)^2,\qquad d_w=\sum_xw_x^2 .
 \tag{HI10}
\]
Let
\[
 \begin{split}
 {\cal M}_4&=E_{\varphi_E}\sum_C M(C)^4,\qquad
 {\cal D}_{\rm diag}=E_{\varphi_E}\sum_C M(C)^2d(C),\\
 {\cal J}_w&=E_{\nu_E\otimes\varphi_E}
             \sum_C M(C)^2\,1_{\{C\cap V_h\ne\varnothing\}} .
 \end{split}
 \tag{HI11}
\]
The FK geometry is not sampled from its S-biased marginal; the two
experiments in this display are genuinely independent.

For every deterministic nonempty C, conditioning phi_E on C being an
exact open cluster closes its entire edge boundary. Its internal
connected configurations have a factor independent of the remaining
edges. The outside graph E\C consequently has its ordinary free FK law.
This is the same finite exact-cluster factorization used in FH15,
now without a change-of-measure numerator. Summing once over each
possible exact cluster gives
\[
 E_{\varphi_E}\sum_C M(C)^2 V_{E\setminus C}(w1_{C^c})
   =E_{\varphi_E}\sum_C M(C)^2\bigl(S-M(C)^2\bigr)
   =E_{\varphi_E}S^2-{\cal M}_4 .
 \tag{HI12}
\]
To make the first equality explicit, on the exact-C event M(C) is
deterministic, and the conditional mean of the source square outside
C is V_(E\C). Distinct exact clusters in one configuration each occur
once in both sums. There is no division by a randomly selected cluster
mass.

The isolated graph in HI9 has variance
\[
 V_{F_C}(w)=d(C)+V_{E\setminus C}(w1_{C^c}).
 \tag{HI13}
\]
Multiply HI9 by the deterministic M(C)^2 for each possible exact C
and then average in the independent phi_E law. Since E_phi S=V,
HI12–13 give
\[
 \boxed{\quad
 0\le\frac{{\cal M}_4-\operatorname{Var}_{\varphi_E}S
                       -{\cal D}_{\rm diag}}V
 \le {\cal J}_w\le V .
 \quad}
 \tag{HI14}
\]
The left numerator is nonnegative because it is exactly
E_phi sum_C M(C)^2[V-V_(F_C)], and every variance loss is nonnegative.
The upper bound is pointwise intersection<=S followed by E_phi S=V.
Also
\[
 0\le{\cal D}_{\rm diag}\le d_w V .
 \tag{HI15}
\]
These are bounds for the actual intersection quantity, not for a
selected or reweighted history/FK coupling.

## 5. Fourth cluster mass, spin deficit and the full spatial potential

For X=sum_x w_x sigma_x, independent fair FK coloring gives the
classical exact identity
\[
 \mu_E X^4=3E_{\varphi_E}S^2-2{\cal M}_4,\qquad
 {\cal W}_4:=3V^2-\mu_E X^4
            =2{\cal M}_4-3\operatorname{Var}_{\varphi_E}S\ge0 .
 \tag{HI16}
\]
The final sign is the ordinary ferromagnetic Ising Lebowitz inequality
for nonnegative source weights. Repeated source positions are included.
No Wick inequality for a selected or pinned posterior is used.

Combining HI14–16, without removing the diagonal correction before it
has been bounded, gives
\[
 \begin{split}
 {\cal J}_w
 &\ge\frac{{\cal M}_4+{\cal W}_4}{3V}
                         -\frac{{\cal D}_{\rm diag}}V\\
 &\ge\frac{{\cal M}_4+{\cal W}_4}{3V}-d_w
 \ge\frac{{\cal M}_4}{3V}-d_w,\qquad
 {\cal J}_w\ge\frac{{\cal W}_4}{2V}-d_w .
 \end{split}
 \tag{HI17}
\]
For the last bound use W_4<=2M_4, which follows from Var S>=0.
Equivalently,
\[
 {\cal M}_4+{\cal W}_4\le3V({\cal J}_w+d_w),\qquad
 \operatorname{Var}_{\varphi_E}S\le2V({\cal J}_w+d_w).
 \tag{HI18}
\]

For the cubic original model, every vertex of a nonempty odd trail is
incident to one of its queried odd edges. Thus V_h subset V(K_h);
both are empty on the diagonal. Define
\[
 \begin{split}
 {\cal I}_w&=E_{\nu_E\otimes\varphi_E}
          \sum_C M(C)^2\,1_{\{C\cap V(K_h)\ne\varnothing\}},\\
 F(a)&=\sum_xw_xG_E(a,x),\\
 q_w(C)&=\min\left\{1,V^{-1}\sum_{a\in C+B_1}F(a)^2\right\},\\
 {\cal Q}_w&=E_{\varphi_E}\sum_C M(C)^2 q_w(C),\qquad
 B_1=\{z:|z|_1\le1\}.
 \end{split}
 \tag{HI19}
\]
FH22–24 already prove the original hit bound I_w<=Q_w<=V, retaining
every zero query, the actual proper history and the independent full
FK law. This adopted bound, together with the new lower comparison,
gives the single-law chain
\[
 \frac{{\cal M}_4+{\cal W}_4}{3V}-d_w
 \le{\cal J}_w\le{\cal I}_w\le{\cal Q}_w\le V .
 \tag{HI20}
\]
The original completed-history response and complete loss satisfy
E_nu R_K<=E_nu L_K<=I_w by FH20, but there is no lower bound for
either of them in HI20.

This distinction already occurs on the finite graph consisting of
one edge, with w=1 at each endpoint. Free q=2 FK is one Bernoulli-t
edge. For each possible K its outside restriction has exactly the
free K-deleted law, so R_K=0. The nonempty history has original
nu probability t/(1+t), visits both endpoints, and its independent
FK source square has expectation V=2+2t. Hence J_w=2t>0 while the
entire outside response is zero. This is a finite NN scope example,
not a counterexample to the full critical cubic/Gaussian experiment.

## 6. Infinite critical free limit and scalar Gaussian consequence

The finite comparisons first pass to the original critical free
Z^3 state with a fixed nonnegative summable w and V>0.
For deterministic finite D, the incident deleted set is finite.
Its spin covariance has the actual finite-edge-deleted free-box limit.
The original pair histories have the proper HC/SP completion law;
no completion theorem for a different infinite deleted graph is needed.

Here is a precise common passage for HI9 and HI14–20. Restrict w to
increasing free boxes, with variance V_n. Nonnegative correlations and
summability give V_n->V. Each fixed finite terminal history eventually
has the same valid local queries and bits. Its cylinder weight HI2
converges to the original SP finite-history weight. HC completion for
each fixed pair makes the limiting pair law proper. After summing the
fixed source weights, the limiting joint (x,y,h) probabilities have
total mass one. On this countable terminal-history space, pointwise
probability convergence therefore gives total variation convergence.
This uses normalization and completion, not a mean history length.

Independently couple the increasing free FK boxes to the original full
free FK law. For a fixed finite h, membership of a full cluster of x
in the hit event is a finite union over V_h or V(K_h) of fixed-vertex
connection events. They converge by finite path witnesses. Summable
source weights and the W^2 bound pass the source-pair sums.
The history total variation convergence passes the subsequent average.

For the right side of HI14, expand M_4 as a sum over four source indices
with the event that all four are connected; expand S^2 as two connection
events; and expand D_diag as three connected indices with weights
w_x w_y w_z^2. Each has the same finite-connection passage, dominated by
W^4. Thus the finite exact-cluster identity passes through these
observables. One does not condition on an entire infinite exact cluster
or presume that every critical FK cluster is finite. The infinite
cluster sums are countable and their masses are finite because w is
summable. No growing N is exchanged with this fixed-source box limit.

A useful scalar consequence is quantitative. Put
epsilon_w=(Q_w+d_w)/V. HI18 and HI20 imply
M_4/V^2<=3epsilon_w and Var(S)/V^2<=2epsilon_w.
For every real s,
\[
 \left|\mu_E e^{isX/\sqrt V}-e^{-s^2/2}\right|
 \le \frac{s^4}{6V^2}{\cal M}_4
      +\frac{s^2}{2V}\sqrt{\operatorname{Var}_{\varphi_E}S}
 \le \frac{s^4}{2}\epsilon_w
                     +\frac{s^2}{\sqrt2}\sqrt{\epsilon_w}.
 \tag{HI21}
\]
For completeness, Taylor's formula gives
|cos u-(1-u^2/2)|<=u^4/24, while
0<=exp(-u^2/2)-1+u^2/2<=u^4/8. Their difference is at most u^4/6.
Conditional on FK, telescope the products of these characteristic
factors; all factors have absolute value at most one. This costs
s^4 sum_C M(C)^4/(6V^2). Comparing the remaining exp(-s^2 S/(2V))
to exp(-s^2/2) costs s^2 E|S-V|/(2V), proving HI21.
Countably many clusters follow by finite products and summability.

A family with epsilon_w->0 thus has this scalar Gaussian limit.
The required spatial-potential smallness is not proved here; no
joint field, mixed-moment, fixed-power or conformal conclusion is
inferred from this conditional scalar criterion.

## 7. Original Gaussian scales and the exact diagonal cost

Use precisely the existing variance-one source at every real N>=4:
\[
 g_N(x)=e^{-|x|_2^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
 w_N=g_N/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_E(0,x),\quad V_N=1 .
 \tag{HI22}
\]
The adopted PB29–31 and NG23/NG30 give
A_N^2>=c_G N^3 Gamma_N, F_(max,N)=Gamma_N/A_N and
Gamma_N>=c N^(4/3), with c_G=exp(-3/2)(3/4)^3 and fixed c>0.
The susceptibility lower bound concerns the original infinite critical
free covariance summed over boxes, not a finite-box susceptibility.
It is credited, not newly proved here.

Since x->exp(-2x^2/N^2) decreases on [0,infinity),
\[
 \sum_{k\in\mathbb Z}e^{-2k^2/N^2}\le1+N\sqrt{\pi/2}.
\]
Cubing this bound and using N>=4 gives, with
C_0=(1/4+sqrt(pi/2))^3 and C_d=C_0/c_G,
\[
 d_N:=\sum_xw_N(x)^2
       \le\frac{C_d}{\Gamma_N}\le C N^{-4/3}.
 \tag{HI23}
\]
This is an actual all-real diagonal cost. The original nu_N is not
regenerated from a truncated or cluster-selected source. In particular
HI17–21 now have vanishing diagonal error in that same original law,
but no positive lower bound for M_(4,N), W_(4,N), J_N or R_N is supplied.

## 8. What the cardinality cutoff can and cannot establish

Keep the full-FK tail from FH25:
T_N(M)=E_phi sum_C M_(w_N)(C)^2 1_(|C|>M), for real M>=0.
Cauchy–Schwarz on each finite cluster gives the deterministic inequality
\[
 \sum_{|C|\le M}M_{w_N}(C)^2
 \le M\sum_{|C|\le M}\sum_{x\in C}w_N(x)^2\le M d_N.
\]
Therefore
\[
 1-T_N(M)\le M d_N,\qquad
 T_N(M)\ge[1-C_d M/\Gamma_N]_+ .
 \tag{HI24}
\]
Infinite clusters belong to the tail and cause no exception.
For every M_N=o(Gamma_N), this tail tends to one. The already adopted
Gamma_N>=cN^(4/3) suffices for every M_N=o(N^(4/3)), including all
M_N=o(N) in the necessary condition FH32. Thus that particular necessary
tail condition is already met; it does not by itself restrict the
unresolved macroscopic response.

The issue persists even after optimizing the coarse N-based cutoff.
Let a=7/c_eff with FH29's fixed positive c_eff, and define
\[
 U_N^{\rm coarse}(M)
   =\min\{1,aM/N\}[1-T_N(M)]+T_N(M).
 \tag{HI25}
\]
FH26/FH29 give Q_(w_N)<=U_N^coarse(M)<=1. For M>=N/a this bound is
one. For 0<=M<=N/a, HI24 gives
\[
 0\le1-U_N^{\rm coarse}(M)
 \le M(1-aM/N)d_N\le\frac{N d_N}{4a}.
\]
Consequently
\[
 \boxed{\quad
 1-\frac{c_{\rm eff}N d_N}{28}
 \le\inf_{M\ge0}U_N^{\rm coarse}(M)\le1,\qquad
 \inf_{M\ge0}U_N^{\rm coarse}(M)\longrightarrow1 .
 \quad}
 \tag{HI26}
\]
The error is at most C N/Gamma_N=O(N^(-1/3)). The additive bound
min{1,aM/N+T_N(M)} is no smaller and has the same obstruction.
This rules out obtaining a useful fixed macroscopic improvement from
that coarse cardinality relaxation alone. It does not imply Q_N->1:
Q_N is bounded above by this certificate, not below by it.

One can retain the exact F_(max,N) instead. Define U_N^exact by replacing
aM/N in HI25 with 7M F_(max,N)^2. The same argument gives
\[
 1-\frac{d_N}{28F_{\max,N}^2}
 \le\inf_{M\ge0}U_N^{\rm exact}(M)\le1,\qquad
 \frac{d_N}{28F_{\max,N}^2}
   =\frac{\sum_x g_N(x)^2}{28\Gamma_N^2}
   \le\frac{C_0 N^3}{28\Gamma_N^2}.
 \tag{HI27}
\]
Only along a family on which Gamma_N/N^(3/2)->infinity does this show
the exact-cardinality certificate tends to one. That additional premise
has not been paid here; the adopted N^(4/3) lower bound does not pay it.
The complete q_w(C) retains the actual positions and F(a)^2 weights,
and neither HI26 nor HI27 is a lower bound for Q_w or R_K.

## 9. Sources, formation and remaining obligations

The exact finite history and diagonal convention are from
[SP at the fixed source pin](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
especially SP1–SP5 and its adopted HC proper completion. The manuscript
proves the required zero-query comparison explicitly. No literature-wide
priority for graph comparisons of Ising histories is claimed.

The root author formed the arbitrary-F skeleton proof and its
independent-FK cluster average before receiving linear_response's later
independent vertex-isolation candidate. That coauthor's convergent
formation contributes the vertex-isolation/SP3 comparison only; the
cluster fourth-moment calculation, Gaussian criterion and cutoff
diagnosis were first supplied by root. The exact actor-specific record
is separate. Neither author may supply this batch's independent vote.

The actual full-FK hit potential and its original averaging are credited
to [FH34](full-fk-cluster-response-batch-34.md), FH14–27.
[PB18](pinned-prefix-budget-batch-18.md), PB25–31, fixes the all-real
Gaussian normalization, and [NG24](native-gaussian-prefix-entropy-batch-24.md),
NG23/NG25–30, fixes the adopted original susceptibility input.
FK coloring, two-point comparison and the ordinary Lebowitz inequality
are standard original-law inputs, not new selected-law inequalities.
The actual full/partial source reads and predecessor review roles belong
to the [formation record](../msg/formation-history-avoidance-cluster-budget-batch-35.md).

The separate capped observer-cluster exploration and the peer current
third-moment intake are not premises of this proof. No conditional
independence between the original history and its own generated current
is used; independence is only for the explicitly fresh ordinary FK
sample in HI11.

No positive original-average response, non-Gaussian anchor, pure-power
normalizer or exponent has been established. In particular a large
J_N cannot replace a lower bound for R_N. The original fixed-c,
Delta_sigma in (1/2,1), all-positive-real-mesh field and mixed-moment
limits, non-Gaussianity, complete OS/clustering, smooth separated kernels
and finite-image Möbius/SCT covariance remain unresolved.
