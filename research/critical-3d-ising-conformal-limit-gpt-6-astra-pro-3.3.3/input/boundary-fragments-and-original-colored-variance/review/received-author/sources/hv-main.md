# Actual history deletion, FK fragmentation, and the quadratic source bias

**Unit:** Ising 3.3.10.  
**Batch:** 14, 2026-10-12 UTC.  
**Author:** /root/variance_loss.  
**Read baseline:** 63a39a234d604e289221b6c7de66893e6e23f8b2.  
**Status:** HV1--HV32 and the complete mathematical freeze passed the
[full nonauthor review](history-variance-loss-review.md) by
/root/gram_response. The author read all 430 review lines; this version
changes review status and provenance only, with no mathematical edit.

## 0. Result and scope

The SP/PV quantity \(E_{\nu_a}[V_a-V_{a,K_H}]\) is the actual
source-pair-weighted variance lost on deleting every queried edge.
This paper obtains two positive lower certificates for that quantity:

1. Split the source masses of an independent, original, unweighted
   critical FK configuration by erasing the actual queried set.
   Its expected cluster-square loss is a lower bound, with coefficient
   one. A second nonnegative term accounts for the change in the
   outside-edge law.
2. Restore the queried edges one at a time in genuine free Ising
   graphs. Each variance increment has a positive two-cluster
   mass term and a positive FK covariance term. Their sums have a
   finite variance budget even when the expected query count is
   infinite.

There is also a different, exact FK completion of the history:
unqueried FK edges have the fresh deleted free law, queried odd
edges are forced open, and queried zero edges are independently
open with probability \(\tanh\beta_c\). The completed graph has
the original FK law biased by the source cluster-square observable.
It is not an unweighted original FK sample. The resulting bias
correction is explicitly calculated below.

All finite statements concern actual nearest-neighbor Ising bonds.
Their critical infinite versions use the specified free state,
the already proved HC fixed-source completion, and fixed-mesh
absolute source summability. No uniform moving-source history tail,
finite expected query count, critical exponent, normalization, or
positive macroscopic amplitude is assumed in these identities.
M0 is only used in the explicitly marked scaling consequences.
The full original non-Gaussian conformal-limit problem remains open.

## 1. The actual positive source experiment

Begin on a finite connected free NN graph \(G=(V,E)\) at a common
\(\beta>0\), and put
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta},\qquad
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 V_X=\mu X^2>0 .
 \tag{HV1}
\]
The weights are not all zero. Vertices remain when edges are deleted.
For each ordered pair \((x,y)\), use precisely the SP two-source
EX rule rooted at \(x\), its fixed neighbor order, and terminal
history law \(\pi_{xy}\). The diagonal pair has its single empty
history. Let \(K_h\) contain every queried edge, \(k_h\subset K_h\)
the odd answers, and \(V_h=\mu^{K_h}X^2\). Define
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)\pi_{xy}(h)}{V_X},\qquad
 \overline V=E_\nu V_h,\qquad
 \Lambda=V_X-\overline V .
 \tag{HV2}
\]
The symbol \(\Lambda\) here denotes the variance loss, not a box.
Pair monotonicity gives \(0\le\Lambda\le V_X\).
The source denominator \(V_X\) is part of the probability.
No signed spin-pair insertion is used as a positive posterior.

Write \(\varphi\) for the original free \(q=2\) FK law with edge
parameter \(p\). For a configuration \(\omega\), let
\[
 M(C)=\sum_{x\in C}w_x,\qquad
 S(\omega)=\sum_{C\in\mathcal P(\omega)}M(C)^2,\qquad
 T(\omega)=\sum_{C\in\mathcal P(\omega)}M(C)^4 .
 \tag{HV3}
\]
Conditional independent cluster coloring gives
\[
 V_X=\varphi S,\qquad
 \mu X^4=3\varphi S^2-2\varphi T .
 \tag{HV4}
\]
The fourth formula follows by expanding
\((\sum_C M(C)\epsilon_C)^4\): terms with four distinct signs or
an odd multiplicity vanish, and the surviving cross terms have
coefficient six. Thus the result is
\(\sum_CM(C)^4+6\sum_{C<D}M(C)^2M(D)^2=3S^2-2T\).
These are classical FK/Edwards--Sokal identities, included to fix
the exact observable and normalization.

For the original field, eventually take
\[
 w_x=|b_a|f(ax),\qquad f\in\mathcal S(\mathbb R^3),\quad
 f\ge0,\quad f\ne0,\qquad
 V_X=V_a=\mu[\Phi_a(f)^2] .
 \tag{HV5}
\]
Use meshes with some positive sampled weight; every sufficiently
small mesh has this property because \(f\) is nonzero and continuous.
Write \(q_a=a^3/|b_a|\) and
\(\mathcal W(g)=\sum_{z\in\mathbb Z^3}
\sup_{y\in z+[0,1)^3}|g(y)|\).
Whenever M0 is invoked below, it means only the bound
\(\sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M\)
on the same original mesh set, for a fixed nonnegative Schwartz
\(\rho\ge1\) on \([-2,2]^3\).
M9 then gives \(V_a\le\mathfrak M\mathcal W(f)^2\).
No unobserved meshes are added.
All constructions are invariant under multiplying every \(w_x\)
by the same positive constant, after division by \(V_X\).
In particular \(\nu\) does not depend on the magnitude or sign of
\(b_a\). This permits the normalized geometric quantities below
to be studied before a candidate pure-power normalization is proved.

## 2. Direct fragmentation of an independent original FK sample

Fix a deterministic finite \(K\subset E\). Let
\(\omega\setminus K\) mean closing those edges without resampling
any other edge. Let \(\varphi^K\) be the genuine free FK law on
the deleted graph. Define
\[
 \begin{aligned}
 F_K&=\varphi[S(\omega)-S(\omega\setminus K)],\\
 R_K&=\varphi S(\omega\setminus K)-\varphi^K S .
 \end{aligned}
 \tag{HV6}
\]
Both are nonnegative, and
\[
 \boxed{\quad V_X-\mu^KX^2=F_K+R_K,\qquad F_K,R_K\ge0.\quad}
 \tag{HV7}
\]

Here is the finite proof of the second sign, which distinguishes
clipping a configuration from changing its law. If
\(C_K=\{\omega_e=0\text{ for all }e\in K\}\), factorization of
the FK weight gives exactly
\(\varphi^K=\varphi(\,\cdot\,\mid C_K)\), with the edges of
\(K\) fixed closed. Conditional on an arbitrary pattern on \(K\),
the remaining FK model has the corresponding boundary
identifications created by the open edges in that pattern.
Those identifications are at least as strong as for the all-closed
pattern.

For completeness, the single-edge heat-bath open probabilities on
the remaining graph are \(p_e\) when the endpoints are already
connected, and \(p_e/(2-p_e)\) otherwise. Connections include the
prescribed identifications. On a common finite graph, common-edge
updates with a common uniform random variable preserve the order
of edge configurations and boundary partitions. The finite chains
converge to their respective FK laws on the active edges.
Consequently the outside-edge law conditional on any pattern on
\(K\) stochastically dominates the all-closed conditional law.
Its mixture, the original outside-edge marginal, does so as well.

The function \(S(\omega\setminus K)\) is increasing in the
outside edges: merging two clusters changes it by
\(2M(C)M(D)\ge0\). Therefore \(R_K\ge0\).
The sign of \(F_K\) holds pointwise because closing edges refines
the original partition. Adding the two definitions in HV6 and
using HV4 proves HV7. This proof makes no estimate with the
possibly very small number \(\varphi(C_K)\).

Now sample \(H\sim\nu\) and, independently, \(\omega\sim\varphi\).
The history's endpoints and all zero queries remain in \(\nu\).
Set
\[
 \mathcal F=E_{\nu\otimes\varphi}
       [S(\omega)-S(\omega\setminus K_H)],\qquad
 \mathcal R=E_\nu R_{K_H}.
 \tag{HV8}
\]
Averaging HV7 yields the exact positive decomposition
\[
 \boxed{\quad \Lambda=\mathcal F+\mathcal R,\qquad
             \mathcal F,\mathcal R\ge0.\quad}
 \tag{HV9}
\]
Thus the lower certificate \(\mathcal F\) involves only the
original unweighted FK law and the original actual history law,
sampled independently. It needs no residual-graph sampling.

### A normalized macroscopic fragmentation certificate

For an original cluster \(C\), let \(C_i\) be its components after
the deletion, and put \(m_i=M(C_i)\). Then
\[
 S(\omega)-S(\omega\setminus K)
   =\sum_C\left[M(C)^2-\sum_i m_i^2\right]
   =2\sum_C\sum_{i<j}m_im_j .
 \tag{HV10}
\]
If some cluster \(C\) satisfies
\[
 M(C)\ge s\sqrt{V_X},\qquad
 \max_i m_i\le(1-\eta)M(C),\qquad
                   s>0,\quad0<\eta<1,
 \tag{HV11}
\]
then its contribution to HV10 is at least
\(\eta M(C)^2\ge\eta s^2V_X\), since
\(\sum_i m_i^2\le(\max_i m_i)\sum_i m_i\).
Denote this event in the independent experiment of HV8 by
\(\mathcal A_{s,\eta}\). It follows that
\[
 \frac{\Lambda}{V_X}\ge
 \frac{\mathcal F}{V_X}\ge
 \eta s^2(\nu\otimes\varphi)(\mathcal A_{s,\eta}) .
 \tag{HV12}
\]
The event and the bound are independent of the overall
normalization of \(w\). A uniform positive probability for this
event on physical meshes would give a positive normalized variance
loss. This paper does not prove that probability. A large query
count alone says nothing about how the queried edges split source
mass in an independent original FK configuration.

## 3. Actual edge restoration and a finite source-mass budget

There is a second positive certificate, with a different sampling
law. Take any finite free ferromagnetic graph in which an actual
NN edge \(e=\{u,v\}\) currently has coupling zero. Let \(\mu_0\)
and \(\varphi_0\) denote its spin and FK laws, and restore coupling
\(\beta>0\) on just this edge. Other couplings are arbitrary and
nonnegative. In the absent-edge FK graph set
\[
 C_e=1_{\{u\leftrightarrow v\}},\qquad
 g_e=\varphi_0 C_e,\qquad
 A_e=(1-C_e)M(C(u))M(C(v)).
 \tag{HV13}
\]
On \(C_e=0\) the two clusters are distinct. Their masses are
computed in this actual absent-edge graph.
The exact one-edge spin tilt is
\[
 \mu_\beta(X^2)=
 \frac{\mu_0X^2+t\,\mu_0(X^2\sigma_u\sigma_v)}
                    {1+t\,\mu_0(\sigma_u\sigma_v)} .
 \tag{HV14}
\]
Conditional coloring gives
\(\mu_0(X^2\sigma_u\sigma_v)=\varphi_0(C_eS+2A_e)\).
Indeed, on \(C_e=1\) the bond spin product is one; on \(C_e=0\)
only the cross term between the two distinguished cluster signs
survives. Subtracting \(\varphi_0S\) in HV14 proves
\[
 \boxed{\quad
 \mu_\beta X^2-\mu_0X^2
 =\frac{t}{1+tg_e}
       \left[\operatorname{Cov}_{\varphi_0}(S,C_e)
                         +2\varphi_0 A_e\right].
 \quad}
 \tag{HV15}
\]
Both terms in brackets are nonnegative.

The covariance sign is the classical FK association property.
One finite proof from the preceding heat-bath comparison is useful
here. Induct on the number of nonfixed edges, allowing any fixed
boundary partition. After conditioning on one edge, the remaining
FK measure again has this form, so the conditional covariance of
two increasing functions is nonnegative by induction. Their two
conditional means are increasing in the conditioned edge by the
ordered heat-bath construction. The covariance of those two means,
as functions of one Bernoulli variable, is also nonnegative.
The law of total covariance completes the induction. Fixed
zero-parameter edges can simply be removed. Both \(S\) and \(C_e\)
are increasing, establishing the sign used in HV15. This short
argument claims no new correlation inequality.

For a fixed actual terminal history \(h\), enumerate all of \(K_h\)
in any prescribed order, for example its chronological query order,
as \(e_1,\ldots,e_N\). Let \(J_0\) be the graph with \(K_h\) deleted,
and \(J_j\) the graph after restoring \(e_1,\ldots,e_j\).
All restored edges have coupling \(\beta\).
For the absent edge \(e_j\) in \(J_{j-1}\), write
\[
 a_{h,j}=\varphi_{J_{j-1}}A_{e_j},\quad
 c_{h,j}=\operatorname{Cov}_{\varphi_{J_{j-1}}}(S,C_{e_j}),
 \quad g_{h,j}=\varphi_{J_{j-1}}C_{e_j}.
 \tag{HV16}
\]
The source weights stay fixed throughout. There is no adaptive
change of the source normalizer and no reinterpretation of
\(\varphi_{J_{j-1}}\) as a spin posterior given the history.
Telescoping HV15 yields
\[
 V_X-V_h=
 \sum_{j=1}^N\frac{t}{1+tg_{h,j}}
                       (c_{h,j}+2a_{h,j}).
 \tag{HV17}
\]
Every summand is nonnegative, and
\(t/(1+t)\le t/(1+tg_{h,j})\le t\).
Consequently, with nonnegative extended sums initially permitted,
\[
 \mathcal Q=E_\nu\sum_{j=1}^{|K_H|}(c_{H,j}+2a_{H,j}),\qquad
 \mathcal A=E_\nu\sum_{j=1}^{|K_H|}a_{H,j},
 \tag{HV18}
\]
one obtains
\[
 \boxed{\quad
 \frac{t}{1+t}\mathcal Q\le\Lambda\le t\mathcal Q,\qquad
 \Lambda\ge\frac{2t}{1+t}\mathcal A,\qquad
 \mathcal Q\le\frac{1+t}{t}V_X,\quad
 \mathcal A\le\frac{1+t}{2t}V_X .
 \quad}
 \tag{HV19}
\]
The bounds themselves prove finiteness of these response-weighted
sums. No estimate of \(E_\nu|K_H|\) occurs. Under M0 they give a
uniform, order-one source-variance budget for this actual
restoration experiment, despite potentially large or nonintegrable
query counts. No positive lower bound on \(\mathcal A/V_X\) is
proved. The covariance terms in \(\mathcal Q\) may carry part of
the loss and cannot be discarded in its upper comparison.

## 4. Exact FK completion of the history has a quadratic bias

The experiment in this section couples \(H\) to an upper FK
configuration. It is distinct from the independence in HV8.
There is a finite exact identity for every bounded FK observable
\(F\):
\[
 \boxed{\quad
 E_\nu E_{\omega^-\sim\varphi^{K_H}}
 E_{\zeta\sim\operatorname{Ber}(t)^{K_H\setminus k_H}}
 F(\omega^-\cup k_H\cup\zeta)
       =\frac{\varphi(SF)}{V_X}.
 \quad}
 \tag{HV20}
\]
The three variables on the left are sampled in the displayed
conditional order. Given \(H\), \(\omega^-\) and all zero-query
Bernoulli variables are independent. Odd-query edges are forced
open. The upper graph
\(\omega^+=\omega^-\cup k_H\cup\zeta\) contains \(\omega^-\)
and has marginal
\[
                         d\widehat\varphi=(S/V_X)\,d\varphi .
 \tag{HV21}
\]

Here is a direct finite derivation, including the normalization.
For a fixed FK configuration \(\omega\), the number of its
even parity subgraphs is
\(2^{|\omega|-|V|+k(\omega)}\).
The number with boundary \(\{x,y\}\) is the same if
\(x\leftrightarrow y\), and zero otherwise, with the empty
boundary convention for \(x=y\). This is the HC5 spanning-forest
count; toggling any source path is a bijection between the two
parity classes.

First sample \(\omega\) with law \(\widehat\varphi\).
Given \(\omega\), select an ordered pair with probability
\[
            \frac{w_xw_y1_{\{x\leftrightarrow y\}}}{S(\omega)}.
 \tag{HV22}
\]
The denominator is positive on this law's support. Then select
a parity subgraph of \(\omega\) with boundary \(\{x,y\}\)
uniformly. The factors \(S\) cancel, and the joint law of
\((x,y,\omega)\) is
\((w_xw_y/V_X)1_{\{x\leftrightarrow y\}}\varphi(d\omega)\).
Its pair marginal is \(w_xw_yG(x,y)/V_X\).
By HC6--HC8, its parity marginal given the pair is the actual
two-source high-temperature law.

To check the remaining conditional law explicitly, dividing the
FK weight by the parity-subgraph count makes the joint edge
weight proportional to
\[
 (p/2)^{|\omega|}(1-p)^{|E|-|\omega|}
          1_{\{\eta\subset\omega,\ \partial\eta=\{x,y\}\}} .
 \tag{HV23}
\]
Given \(\eta\), its occupied edges are forced in \(\omega\),
and every other edge is independently added with probability
\((p/2)/(1-p/2)=t\).
The terminal EX cylinder fixes \(\eta=1\) on \(k_h\),
\(\eta=0\) on \(K_h\setminus k_h\), and imposes no unseen-edge
constraint. On \(E\setminus K_h\), its parity remainder is
exactly vacuum, with weight \(t^{|\eta'|}/Z_\varnothing(E\setminus K_h)\).
The HC6 vacuum coupling therefore makes the unqueried
\(\omega^-\) exactly \(\varphi^{K_h}\).
The zero-query Bernoulli additions remain independent of that
remainder. The joint pair/history law is exactly HV2, proving
HV20. For a diagonal pair the history is empty and the same
argument leaves the entire original vacuum FK law unchanged.
No infinite uniform cycle-space distribution is invoked.

### The exact fluctuation correction

Let
\[
 \mathcal M=E[S(\omega^+)-S(\omega^-)]
 \tag{HV24}
\]
in the experiment HV20. The increment is pointwise nonnegative.
Taking \(F=S\) in HV20 and using
\(E S(\omega^-)=\overline V\), one obtains
\[
 \boxed{\quad
 \mathcal M=\Lambda+\frac{\operatorname{Var}_\varphi S}{V_X},
 \qquad
 \Lambda=\mathcal M-\frac{\operatorname{Var}_\varphi S}{V_X}.
 \quad}
 \tag{HV25}
\]
Thus the source-biased completion gain cannot be substituted for
the unweighted fresh variance loss. Even a large completion gain
may be offset by the original cluster-square fluctuation.

Combining HV4 with the exact SP remainder
\(\mathcal E=3V_X\overline V-\mu X^4\ge0\) also gives
\[
 \begin{aligned}
 3V_X^2-\mu X^4
      &=2\varphi T-3\operatorname{Var}_\varphi S,\\
 3V_X\mathcal M&=2\varphi T-\mathcal E .
 \end{aligned}
 \tag{HV26}
\]
The first identity is the classical cluster form of the fourth
deficit. The second ties it to this precise EX completion.
Under the original sampled M0, the SP bound is
\(\mathcal E=O(q_a^2+a^3)\) for fixed \(f\).
This controls the indicated difference; it does not prove that
the two terms in the first line have a strict macroscopic gap.

An actual two-vertex NN example shows the bias without any limit.
Let \(w_u=w_v=1\), and retain only the edge \(uv\) at coupling
\(\beta>0\). The original FK edge is open with probability \(t\).
Its \(S\) is two when closed and four when open, so
\[
 V_X=2+2t,\quad
 \widehat\varphi(\omega_e=1)=\frac{2t}{1+t},\quad
 \Lambda=\frac{2t^2}{1+t},\quad
 \mathcal M=\frac{2t}{1+t}.
 \tag{HV27}
\]
Indeed \(\nu\) chooses a nonempty pair history with probability
\(t/(1+t)\); it has one odd query, and its fresh variance is two.
All other pair histories are empty and retain variance \(V_X\).
The completion gain in a nonempty history is two.
The difference in HV27 is
\(\operatorname{Var}_\varphi S/V_X=2t(1-t)/(1+t)\), exactly as
in HV25. In the independent experiment HV8, the edge is instead
open with probability \(t\), and direct clipping gives
\(\mathcal F=2t^2/(1+t)=\Lambda\).
This is a finite NN identity, also valid on setting the coupling
to \(\beta_c(\mathbb Z^3)\); it is not a scaling-limit counterexample.

## 5. Passage to the specified infinite critical free state

Here take exactly \(\beta=\beta_c\) on \(\mathbb Z^3\), a fixed
mesh \(a\), and the nonnegative summable weights in HV5.
Let \(W=\sum_xw_x<\infty\). In every finite free box and in the
limiting cluster configuration,
\[
        0\le S\le W^2,\qquad 0\le T\le W^4,\qquad
        0\le A_e\le W^2 .
 \tag{HV28}
\]
The constant \(W\) can diverge as \(a\to0\); it is used only for
the fixed-mesh outer-box passage.

The owned HC10--HC12 argument constructs the original free FK
limit and proves that all its clusters are finite at this exact
critical point. It uses the previously audited zero critical
magnetization theorem, without a rate. Finite edge deletion, or
partial restoration with couplings in \([0,\beta_c]\), is
stochastically dominated by that original FK law using the same
finite heat-bath comparison. Its clusters are consequently finite
as well. Also, for each fixed finite \(K\), the all-closed event
has probability at least \((1-p)^{|K|}>0\), so finite cylinder
limits give the exact relation
\(\varphi^K=\varphi(\,\cdot\,\mid C_K)\).
The conditional-law comparison in Section 2 survives on
increasing cylinder functions.

To pass cluster observables, first restrict source sums to a
finite set \(U\). The error in \(S\) is bounded by
\(2W\sum_{x\notin U}w_x\), uniformly in every graph and edge
configuration. The analogous fourth-order errors are bounded by
a constant times \(W^3\sum_{x\notin U}w_x\).
For a fixed \(U\), every cluster relation needed in \(S\), \(T\),
\(S^2\), \(A_e\), or their bounded cylinder products is determined
inside a sufficiently large box unless one of finitely many
relevant vertices connects to its boundary. HC10 bounds that
exception, uniformly in the larger free outer box, by a finite
sum of plus-boundary magnetizations, tending to zero by HC11.
The same upper bound applies to each downward modified graph.
Taking the outer limit, then the auxiliary cluster box to
infinity, and then \(U\uparrow\mathbb Z^3\), proves all needed
cluster expectation limits. In particular HV4, HV7 and HV15
hold in the original infinite free state and its finite deletions.
The association sign follows by the same bounded approximation.

For each fixed ordered source pair, HC proves that the terminal
EX history law has total mass one, counting all zero queries.
Its finite terminal cylinders converge from free boxes.
On the countable space of finite histories these two facts give
total-variation convergence: keep any finite collection of
histories carrying all but \(\varepsilon\) of the limiting mass,
use pointwise convergence there, and then bound the remaining
mass by normalization. At fixed \(a\), the pair weights obey
\(w_xw_yG(x,y)\le w_xw_y\) and
\(\sum_{x,y}w_xw_y=W^2\).
Their normalized history mixture therefore has exactly the
infinite law HV2, again with total mass one.

For every fixed finite \(h\), the conditional FK completion
calculation of Section 4 passes through its fresh finite
deleted graph, with only finitely many Bernoulli additions.
First take \(F\) to be a bounded cylinder function, so that its
value after those fixed finite additions still depends on only
finitely many unqueried edges.
Truncate to finitely many endpoint/history triples before this
passage. Their limiting mass approaches one by the preceding
argument. The uniform bound on \(F\) removes that truncation.
The upper law in HV20 converges to \((S/V_X)\varphi\) by the
cluster-observable limit just proved; \(V_X>0\) at fixed mesh.
Equality on cylinder functions determines the probability law;
the monotone-class theorem extends HV20 to all bounded measurable
\(F\). HV28 and the proved cluster limits then give HV21--HV26
in the exact infinite state. HV27 remains the separate finite
two-vertex witness.

For HV9 and HV17--HV19 one can instead first apply the proved
infinite fixed-\(K_h\) identities to every finite terminal
history and then use Tonelli on nonnegative sums. HV19 proves
the required response-weighted summability itself. No finite
mean of \(|K_H|\) is needed.

These arguments are valid separately at every physical mesh.
They neither assert nor require that moving endpoints complete
within a common \(N(a)\), and do not exchange the \(a\to0\) limit
with a fixed-source completion tail. They also do not construct
the full field limit or its normalization.

## 6. A paid microscopic bridge certificate and its exact limitation

The fragmentation lower bound has an unconditional, explicit
finite-energy contribution. For a NN edge \(e=\{u,v\}\), let
\(\mathcal I_e\) be the event that \(e\) is open and every other
edge incident to \(u\) or \(v\) is closed. In \(\mathbb Z^3\)
there are ten such other edges. Each FK conditional open
probability is at least \(t\), and each conditional closed
probability at least \(1-p\). Successive conditioning therefore
gives, first in finite free boxes and then in the infinite state,
\[
                   \varphi(\mathcal I_e)\ge t(1-p)^{10}.
 \tag{HV29}
\]
At a finite boundary there are fewer constrained edges, so the
same lower constant remains valid. On \(\mathcal I_e\), the
original cluster is exactly \(\{u,v\}\). If \(e\in K\), closing
it loses exactly \(2w_uw_v\) from that cluster square. Events
\(\mathcal I_e\) for adjacent edges are incompatible; different
realized events describe different two-vertex clusters.
Consequently their contributions can be added pointwise:
\[
 \begin{split}
 F_K&\ge c_\beta\sum_{\{u,v\}\in K}w_uw_v,\qquad
                  c_\beta=2t(1-p)^{10}>0,\\
 \Lambda&\ge c_\beta E_\nu
                     \sum_{\{u,v\}\in K_H}w_uw_v .
 \end{split}
 \tag{HV30}
\]
This is a lower bound for the actual model and retains every
queried edge. It is not merely an assumed lower influence.

Its entire possible physical contribution is nevertheless
microscopic. Since every lattice vertex has degree six,
\[
 \sum_{\{u,v\}\in E(\mathbb Z^3)}w_uw_v
 \le3\sum_xw_x^2
 \le24b_a^2a^{-3}\mathcal W(f^2),
                 \qquad 0<a\le1 .
 \tag{HV31}
\]
The first step is \(2w_uw_v\le w_u^2+w_v^2\); the second uses
at most \((1+a^{-1})^3\le8a^{-3}\) points per unit source cube.
For the target normalization \(b_a=ca^{3-\Delta}\),
the last bound is \(Ca^{3-2\Delta}\to0\) throughout
\(\Delta\in(1/2,1)\). Under an additionally positive limiting
variance, the normalized contribution of this specific
microscopic certificate also vanishes.

This is a limitation of the proved certificate, not an upper
bound on \(\Lambda\). It shows that accumulating arbitrary
numbers of isolated two-vertex FK bridges cannot furnish a
positive physical variance loss in the target regime. A
successful geometric certificate must use clusters with
substantial source mass, or the collective outside-law response
in HV9/HV19. No finite-energy or query-count argument supplied
here establishes such a collective lower bound.

## 7. Consequence, remaining estimate, and provenance

In the original infinite model, the exact SP/PV one-sided
identity gives, at each fixed mesh,
\[
 B_a:=1-\frac{\mu[\Phi_a(f)^4]}{3V_a^2}
       \ \ge\ \frac{\Lambda_a}{V_a}
       \ \ge\ \frac{\mathcal F_a}{V_a},
 \qquad
 \frac{\Lambda_a}{V_a}\ge
                  \frac{2t}{1+t}\frac{\mathcal A_a}{V_a}.
 \tag{HV32}
\]
The first inequality requires neither M0 nor a vanishing error:
it uses the nonnegative exact first-pair remainder. M0 and
\(q_a\to0\), together with a lower variance, additionally make
\(B_a-\Lambda_a/V_a\to0\), as already proved in SP/PV.

The concrete remaining target is a uniform positive probability
for the normalized fragmentation event HV11 in the independent
original experiment, or a positive lower bound on the actual
two-cluster restoration mass in HV18. Both are invariant under
the overall field normalization. The proved local bound HV30
does not reach them, and the exact biased completion HV20 does
not remove its fluctuation subtraction HV25.

No new assertion is made about a Gaussian criterion beyond the
SP/PV input used here. A positive fourth deficit is a sufficient
non-Gaussian witness when the relevant moments converge. The
present work supplies no such positive limiting deficit, no
pure-power exponent, and no Ward, trace, OS, clustering or
Möbius conclusion. All those parts of the full original problem,
including special conformal transformations and all-real-mesh
convergence without subsequences, keep their original quantifiers.

### Actual source reading

The exact guide was read at
/workspace/scratch/85835e247d5d/batch14-remote-repository-guide.md.
The following owned files were read at the fixed baseline; all
other units and shared files were left unchanged.

| Input | Current Git blob | Actual reading and use |
|---|---|---|
| ENTRY.md | e7e8437f98526f76880c5cb1d008f9e3f08bbb8f | Complete 429 lines: original task and batch continuity. |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | Complete 18 lines: exact target and all quantifiers. |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | Complete 23 lines: source and peer policy. |
| [SP](source-pair-response.md) | eb56daf5ed8006712e83bbf71421c4c724e27535 | Complete 677 lines: actual first-pair rule, diagonal convention, all zero queries, positive remainder and fixed-mesh limit. |
| [PV](pair-variance-response.md) | 807e8fa8058b9da3152dc79d784a43db37d0f03b | Complete 524 lines: exact source denominator and fractional variance convention; no local response derivative is imported into HV. |
| [HC](source-completion-response.md) | de235532c1b5d48235e7fd14d65fe9a983cb76ff | Lines 55--249 and 332--544 continuously: finite FK/parity count and coupling, critical finite-cluster passage, completion and terminal normalization. HC21--22 were read but no differentiated-tail result is needed. |
| [DS](deletion-stability-response.md) | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Lines 97--330 continuously: actual downward graph, FK coloring and monotone heat-bath comparison. HV derives its lower estimate directly; it does not rerun DS's small-dose argument. |
| [M](moment-transfer.md) | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | Lines 1--110: original-mesh M0/M9 second-moment envelope and its complete box-cover proof. Used only for the conditional uniform-variance consequence of HV19. |
| [HS](history-stress-response.md) | 541a45753ca72db4e239b3e4250cdd1427b57f18 | Lines 187--285: complete HS9--13 visit/query attachment proof, screened for a possible direct lower bound. Its upper visit bound is not an input to HV1--32. |

Fresh primary context was read as follows:

- Fortuin--Kasteleyn--Ginibre, *Correlation inequalities on some
  partially ordered sets*, Commun. Math. Phys. 22 (1971),
  89--103, DOI 10.1007/BF01651330. The
  [original-paper PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf)
  extracted lines 0--249 were read, including Proposition 1 and
  its proof. This is attribution for classical association;
  Section 3 above gives the finite FK argument actually used.
- Edwards--Sokal, *Generalization of the Fortuin-Kasteleyn-Swendsen-Wang
  representation and Monte Carlo algorithm*, Phys. Rev. D 38
  (1988), 2009--2012, DOI 10.1103/PhysRevD.38.2009. The
  [publisher page](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.38.2009)
  was read, including its complete abstract and publication
  metadata. The article itself was behind the observed access
  wall and was not claimed read. It is priority context only;
  the edge and coloring identities used here are proved in
  HC/DS and explicitly reconstructed above.
- Duminil-Copin, *Random currents expansion of the Ising model*
  (2016),
  [author-hosted proceedings PDF](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf).
  Extracted lines 643--1060 were returned and read, including
  the full truncated four-point formula (24), the high-dimensional
  and planar discussion, and part of the historical open-question
  section. This was route screening and classical context.
  No new critical theorem, historical open status, or dimension-three
  nontriviality conclusion was adopted from those remarks.
- The ADCS critical zero-magnetization input is the fixed,
  previously audited source stated and proved through HC10--12.
  No fresh complete ADCS-paper read is claimed in this batch.

The initial broad literature search also returned numerical and
secondary material, which was not used as a theorem. In particular
no Monte Carlo estimate of a three-dimensional Binder amplitude
enters any displayed formula.

### Failure and review boundary

The first combined source read was truncated in its displayed
output. SP lines 351--677 and PV lines 1--290 were subsequently
read separately in full, recovering the missing portions.
No proof relies on the truncated display.

The tempting identification of the FK completion marginal with
the original unweighted FK law fails by HV21 and the exact NN
example HV27. Removing its variance correction would change the
quantity being bounded. HV9 and HV25 refer to different joint
experiments and must not be combined by identifying their upper
FK configurations.

The tentative plan to obtain a macroscopic lower loss only from
local finite-energy bridge events reaches the rigorous lower
bound HV30, but its entire certificate is at most HV31. This
failure has a proved scaling reason and should not be rerun
without a new collective cluster-mass mechanism.

No numerical simulation, exhaustive enumeration or old checker
was used. The proofs and the NN example are analytic. The root
was informed of the candidates and scope but supplied no HV
derivation; that communication is not a review.

The independent reviewer /root/gram_response subsequently read
the complete mathematical freeze, Git blob
99b0029106be4eb5947901f1f1bb2f0f85c8b51f,
31,513 UTF-8 bytes /719 LF /0 CR, and issued a full PASS without
requiring a mathematical or textual correction. The exact
[review](history-variance-loss-review.md) is Git blob
2fcc1b947198bea8b30471a98b8c763f1a782139,
18,407 bytes /430 LF /0 CR. The reviewer completed the separate
RG mathematical freeze before opening HV and supplied no HV
derivation. The HV author then read this review completely in
continuous ranges 1--235 and 236--430. This final status and
provenance update leaves all HV1--HV32 proofs, sources and failure
records unchanged. Author readback is not a second independent vote.
