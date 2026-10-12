# Outside FK feedback and the actual history variance loss

**Unit:** Ising 3.3.10.  
**Batch:** 15, 2026-10-12.  
**Author:** /root/variance_loss.  
**Read baseline:** 130f3e61688ddd472afa8d188106836ecd306800.  
**Status:** complete nonauthor review **PASS** for MH1--MH34 and all
prose/source statements; no correction requested. Section 11 records
the mathematical freeze, independent review and author readback.

## 0. Result and scope

The positive outside-law response left by HV7 has an exact
decomposition over successive observations of an independent original
FK configuration. Each term is a conditional nearest-neighbor
correlation increase multiplied by an actual one-edge source-variance
loss. Its coefficient lies between two fixed positive constants.
Consequently the entire response has a finite positive budget with
no factor involving the size of the original queried set.

There is also a lower certificate involving two fresh conditional
FK samples: a connection supplied by the deleted edges in the first
sample, and two cluster source masses in the second. A path using
at most \(L\) deleted edges costs only \(t^L\), rather than an
estimate exponential in the whole history. None of these identities
proves positive macroscopic mass for the certificate.

The conditional graphs and their probabilities are essential.
An explicit family of finite NN cycles has uniformly bounded
original source variance, while a rare open-edge prefix makes a
conditional one-edge loss grow linearly in the cycle length.
Its actual prefix probability remains in every formula. This rules
out transferring an original-state variance bound to every prefix
graph without paying for the conditioning.

The finite statements below hold at every fixed \(\beta>0\).
Their infinite versions concern exactly the critical zero-field
free unit-NN state on \(\mathbb Z^3\), at each fixed mesh.
No temperature shift, normalization, critical exponent, positive
limiting deficit, field limit, Ward identity, trace identity, or
special conformal covariance is proved here. The full quantifiers
of input/problem.md are retained.

## 1. The original experiment and the response being decomposed

First work on a finite connected free NN graph \((V,E)\). Set
\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t},\qquad
 X=\sum_{x\in V}w_x\sigma_x,\qquad
 V_X=\mu X^2>0,\qquad w_x\ge0 .
 \tag{MH1}
\]
At least one weight is positive. All vertices are retained under
edge deletion. Let \(\varphi\) be the original free FK law with
cluster weight two. For an FK configuration, write
\[
 M(C)=\sum_{x\in C}w_x,\qquad S(\omega)=\sum_{C\in\mathcal C(\omega)}M(C)^2 .
\]
Independent symmetric coloring of its clusters gives
\(\varphi S=V_X\). The same notation is used on deleted graphs,
with their actual clusters and the unchanged source weights.

The source/history law is exactly the ordered-pair law of SP/HV:
\[
 \nu(x,y,h)=
       \frac{w_xw_yG(x,y)}{V_X}\,\pi_{x\to y}(h),\qquad
 G(x,y)=\mu(\sigma_x\sigma_y).
 \tag{MH2}
\]
For \(x\ne y\), \(\pi_{x\to y}\) is the complete EX parity
exploration rooted at \(x\), with the fixed directed-neighbor order,
stopping at \(y\). Its entire queried set is \(K_h\); its odd subset
has size \(L_h\). On a compatible terminal history,
\[
 \pi_{x\to y}(h)=
 \frac{t^{L_h}(\cosh\beta)^{|K_h|}}{G(x,y)}
 \,\mu\!\left[\exp\!\left(-\beta\sum_{e\in K_h}
                              \sigma_{e^-}\sigma_{e^+}\right)\right].
 \tag{MH3}
\]
This is SP3/SP5, or EX11/HC19, with every zero query retained.
There is no extra independent factor \(1-t\) for a parity-zero
query. For \(x=y\), use the single empty history, including its
empty visited and queried sets. The source denominator in MH2
and the pair denominator in MH3 are unchanged.

For the moment fix a deterministic finite \(K\subset E\), and put
\(F=E\setminus K\). There are two different laws on outside edges:
\[
 \varphi^-=\varphi^K
       \quad\hbox{on }F,\qquad
 \psi=\operatorname{Law}_{\varphi}(\omega|_F).
 \tag{MH4}
\]
The first is the fresh free FK law with all \(K\)-edges deleted;
the second is the outside marginal of the original law.
In particular, clipping a sample from \(\varphi\) gives \(\psi\),
not \(\varphi^-\).

We use the already independently reviewed HV6--HV9 decomposition:
\[
 \begin{split}
 F_K&=\varphi[S(\omega)-S(\omega|_F)],\\
 R_K&=\psi S-\varphi^-S,\\
 V_X-\mu^KX^2&=F_K+R_K,\qquad F_K,R_K\ge0,\\
 \Lambda:=E_\nu[V_X-\mu^{K_H}X^2]
       &=\mathcal F+\mathcal R,\qquad
 \mathcal F=E_\nu F_{K_H},\quad \mathcal R=E_\nu R_{K_H}.
 \end{split}
 \tag{MH5}
\]
Here and throughout the FK sample producing outside observations
is independent of \(H\). The quadratic bias of the different
FK-completion experiment in HV20--HV25 is not used or removed.
The present new calculation concerns \(R_K\).
In that completion experiment the exact formula remains
\[
 \Lambda=E_{\rm comp}[S(\omega^+)-S(\omega^-)]
                      -\frac{\operatorname{Var}_\varphi(S)}{V_X}.
\]
The completed upper marginal is \((S/V_X)\varphi\). Neither
this biased marginal nor the increment without its negative
variance correction replaces the independent original law here.

## 2. The exact density on outside cluster partitions

For a configuration on \(F\), give its clusters independent
symmetric signs \(\epsilon_C\), and define
\[
 \begin{split}
 D_K(\omega)
 &=E_\epsilon\prod_{\{u,v\}\in K}
             (1+t\epsilon_{C(u)}\epsilon_{C(v)})\\
 &=\sum_{A\subset K}t^{|A|}
       1_{\{\text{every outside cluster meets }\partial A
                                                  \text{ evenly}\}} .
 \end{split}
 \tag{MH6}
\]
The second equality expands the product and then averages every
cluster sign. The parity is that of the original endpoints of
the edges in \(A\). In the quotient graph of outside clusters,
loops impose no parity constraint.

For completeness, sum the FK weight over the edges in \(K\),
with the outside configuration fixed. Relative to its deleted
FK weight, the sum is
\[
 \begin{split}
 &\sum_{\zeta\subset K}p^{|\zeta|}(1-p)^{|K|-|\zeta|}
                       2^{k(\omega\cup\zeta)-k(\omega)}\\
 &\quad=E_\epsilon\prod_{\{u,v\}\in K}
              [(1-p)+p\,1_{\{\epsilon_{C(u)}=\epsilon_{C(v)}\}}]
       =(1+t)^{-|K|}D_K(\omega).
 \end{split}
\]
Indeed the power of two is the probability that the independent
outside cluster signs satisfy all equalities imposed by \(\zeta\).
The last equality uses \(p/(2-p)=t\). Normalizing proves
\[
 \boxed{\quad
       d\psi=\frac{D_K}{\varphi^-D_K}\,d\varphi^-,
       \qquad
       R_K=\frac{\operatorname{Cov}_{\varphi^-}(S,D_K)}
                         {\varphi^-D_K}.
       \quad}
 \tag{MH7}
\]
This density uses all of \(K\), not only the odd trail.

Every indicator in MH6 increases when outside clusters merge:
even parity on every old cluster implies even parity on each
union. Thus \(D_K\) is increasing, as is \(S\), and
\[
                 1\le D_K\le(1+t)^{|K|}.
 \tag{MH8}
\]
FK association gives the sign in MH7. We use MH8 for the
fixed-\(K\) identification of infinite laws below, never as a
history-averaged estimate. The bound exponential in \(|K|\) is
not the response estimate obtained in the next section.

## 3. Physical meaning of each outside prefix

Choose a deterministic order \(e_1,\ldots,e_m\) of \(F\).
For a random outside configuration let
\(\mathscr F_j=\sigma(\omega_{e_1},\ldots,\omega_{e_j})\).
Write \(\xi\) for a realized prefix of length \(j-1\).
For each fixed history this order may be prescribed from that
history, for example by restricting one ambient edge enumeration
to \(E\setminus K_h\). It does not depend on unseen FK edges.

The upper conditional model is the original FK law given \(\xi\);
the lower conditional model is the \(K\)-deleted FK law given the
same \(\xi\). Their physical graph construction is exact:

1. Delete the already observed closed edges.
2. Identify the endpoints joined by already observed open edges.
3. Remove these observed edges from the active edge set.
4. Retain every other actual edge copy at coupling \(\beta\);
   delete \(K\) only in the lower model.
5. Add source weights at identified vertices.

The resulting quotient can have parallel edges and loops.
A spin loop contributes a constant; its FK bit is still Bernoulli
with parameter \(p\), and it cannot change cluster source mass.
No fixed spin sign or external magnetic field is imposed.
Cluster coloring on this quotient is the zero-field Ising
representation of the actual FK conditional law. It is not a
spin posterior under the original parity history.

Let \(\mu_{j,\xi}^\pm\) denote these two spin laws, with the
current edge \(e_j=\{u_j,v_j\}\) still present, and set
\[
 \begin{split}
 G_j^\pm(\xi)&=\mu_{j,\xi}^\pm(\sigma_{u_j}\sigma_{v_j}),\\
 r_j(\xi)&=\varphi^-(\omega_{e_j}=1\mid\xi)
                  =\frac p2(1+G_j^-(\xi)),\\
 s_j(\xi)&=\psi(\omega_{e_j}=1\mid\xi)
                  =\frac p2(1+G_j^+(\xi)).
 \end{split}
 \tag{MH9}
\]
The identities follow by first sampling quotient spins and then
opening the actual \(e_j\)-copy with probability \(p\) when its
endpoint spins agree. The same identities hold for a loop.

All finite prefixes have positive probability under both laws.
The usual FK heat-bath probabilities are \(t\) or \(p\),
according to whether the endpoints are already connected.
The ordered heat-bath comparison with the same prefix wiring,
as explicitly proved in HV Section 2 and HC Section 2, gives
\[
     t\le r_j\le s_j\le p<1,\qquad
     t\le G_j^-\le G_j^+\le1 .
 \tag{MH10}
\]
In particular the \(t\) lower bound on \(G_j^-\) concerns the
model with \(e_j\) present. It can also be seen from the
one-edge formula \((g_0+t)/(1+tg_0)\) with \(g_0\ge0\).

Put
\[
 \begin{split}
 U_{j,b}(\xi)&=\varphi^-[S\mid\xi,\omega_{e_j}=b],
                          \qquad b=0,1,\\
 V_j^-(\xi)&=\varphi^-[S\mid\xi]=\mu_{j,\xi}^-X^2,\\
 d_j(\xi)&=V_j^-(\xi)-U_{j,0}(\xi)
          =r_j(\xi)[U_{j,1}(\xi)-U_{j,0}(\xi)]\ge0 .
 \end{split}
 \tag{MH11}
\]
Here \(U_{j,0}\) is the source variance after additionally
deleting the current edge from this lower quotient graph.
Opening versus closing one FK edge orders the remaining
conditional laws, and \(S\) is increasing, which proves the sign.
If the prefix has already identified the endpoints, then
\(d_j=0\) and \(G_j^+-G_j^-=0\).

## 4. A positive Doob/Bayes decomposition

Take the martingale
\[
                M_j=\varphi^-[S\mid\mathscr F_j]
\]
under the lower law, but evaluate its increments under \(\psi\).
For a fixed prefix, \(M_j\) takes the values \(U_{j,1}\) and
\(U_{j,0}\), while \(M_{j-1}=r_jU_{j,1}+(1-r_j)U_{j,0}\).
Therefore
\[
 \begin{split}
 E_\psi[M_j-M_{j-1}\mid\xi]
   &=(s_j-r_j)(U_{j,1}-U_{j,0})\\
   &=\frac{s_j-r_j}{r_j}\,d_j
    =\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\ge0 .
 \end{split}
 \tag{MH12}
\]
It is this conditional expected increment that is nonnegative.
The realized martingale increment need not be nonnegative.
At the last edge \(M_m=S\), and \(M_0=\varphi^-S\), so
\[
 \boxed{\quad
 R_K=\sum_{j=1}^m E_\psi
       \left[\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\right].
 \quad}
 \tag{MH13}
\]
In each summand the prefix has its actual upper marginal law.
No conditional probability of a rare prefix has been dropped.

Here is also the full density/Bayes form of the calculation.
Let \(D_j=\varphi^-[D_K\mid\mathscr F_j]\), and, at a prefix,
let \(\ell_b=\varphi^-[D_K\mid\xi,\omega_{e_j}=b]\).
Then
\[
 \begin{split}
 D_{j-1}&=r_j\ell_1+(1-r_j)\ell_0,\\
 s_j&=\frac{r_j\ell_1}{D_{j-1}},\qquad
 s_j-r_j=\frac{r_j(1-r_j)(\ell_1-\ell_0)}{D_{j-1}},\\
 \frac{d\operatorname{Law}_\psi(\xi)}
      {d\operatorname{Law}_{\varphi^-}(\xi)}
   &=\frac{D_{j-1}}{\varphi^-D_K}.
 \end{split}
 \tag{MH14}
\]
These are direct consequences of MH7. In the usual Doob
covariance decomposition, different-time martingale increments
are orthogonal under \(\varphi^-\), and the same-time conditional
product is
\[
 \varphi^-[(M_j-M_{j-1})(D_j-D_{j-1})\mid\xi]
       =r_j(1-r_j)(U_{j,1}-U_{j,0})(\ell_1-\ell_0).
\]
Taking lower-law expectations and summing these products gives
\(\operatorname{Cov}_{\varphi^-}(S,D_K)\).
Dividing by \(\varphi^-D_K\) and applying MH14 gives exactly
MH12--MH13. This also displays why estimating the global
density crudely would lose information that the prefix formula
retains.

Define the positive outside response budget
\[
 Q_K^{\rm out}=\sum_{j=1}^m
                  E_\psi[(G_j^+-G_j^-)\,d_j].
\]
The denominator in MH13 lies in \([1+t,2]\). Consequently
\[
 \boxed{\quad
 \frac12 Q_K^{\rm out}\le R_K\le\frac1{1+t}Q_K^{\rm out},
 \qquad (1+t)R_K\le Q_K^{\rm out}\le2R_K\le2V_X .
 \quad}
 \tag{MH15}
\]
For the partial sums through \(n\), write \(R_K^{(n)}\) for
the right side of MH13 and \(Q_K^{{\rm out},(n)}\) for the
corresponding budget. Then
\[
 \tfrac12 Q_K^{{\rm out},(n)}
       \le R_K^{(n)}
       \le Q_K^{{\rm out},(n)}/(1+t),\qquad
 0\le R_K^{(n)}\le R_K,\quad Q_K^{{\rm out},(n)}\le2R_K.
\]
The constants are independent of the graph,
the source weights, \(K\), its order, and the prefix length.
Individual terms and \(Q_K^{\rm out}\) may depend on the order;
their weighted sum MH13 always equals the same \(R_K\).

In particular, choose any specified \(e\notin K\) as the first
edge. Its prefix is empty, so MH13 gives the unconditioned bound
\[
 R_K\ge
 \frac{G(e)-G^K(e)}{1+G^K(e)}
       [\,\mu^KX^2-\mu^{K\cup\{e\}}X^2\,] .
 \tag{MH16}
\]
One cannot sum MH16 over many choices of the first edge.
The valid multi-edge sum is MH13 with its successive
conditional models and its actual prefix probabilities.

The phrase “no \(|K|\) loss” refers exactly to MH15 and its
response-weighted summability. It is not a uniform estimate on
prefix probabilities, a bound on the number of observations,
a comparison with unconditioned correlations, or a lower
macroscopic amplitude.

## 5. A conditional FK source-mass certificate

Use the lower prefix graph with \(e_j\) additionally removed;
denote its FK law by \(\varphi_{j,\xi}^{-,0}\). In that graph set
\[
 \begin{split}
 C_j&=1_{\{u_j\leftrightarrow v_j\}},\qquad
 g_{j,0}=\varphi_{j,\xi}^{-,0}C_j,\\
 A_j&=(1-C_j)M(C(u_j))M(C(v_j)),\qquad
 \alpha_j(\xi)=\varphi_{j,\xi}^{-,0}A_j .
 \end{split}
 \tag{MH17}
\]
The two masses are taken in the fresh, further-deleted
conditional graph. They are not original-cluster masses
evaluated after an unweighted completion of the history.

The exact audited one-edge restoration identity HV15 applies:
\[
 d_j=\frac{t}{1+tg_{j,0}}
       \left[\operatorname{Cov}_{\varphi_{j,\xi}^{-,0}}(S,C_j)
                              +2\alpha_j\right]
                \ge\frac{2t}{1+t}\alpha_j .
 \tag{MH18}
\]
Its three ingredients are a one-edge spin tilt, independent
cluster coloring, and FK association allowing a fixed vertex
partition. Each remains valid on the prefix quotient, with
parallel edge copies and aggregated nonnegative weights.
For a loop both terms are zero. Thus no translation invariance,
unconditioned source estimate, or new correlation inequality
has been assumed in this use of HV15.

In a separate upper prefix FK sample define
\[
 b_j(\xi)=\varphi_{j,\xi}^+
   \{u_j\leftrightarrow v_j,\quad
     u_j\nleftrightarrow v_j\text{ after closing every edge of }K\}.
 \tag{MH19}
\]
All prefix identifications remain when \(K\) is clipped.
The connection difference \(G_j^+-G_j^-\) splits into this
probability and the nonnegative difference between the clipped
upper marginal and the fresh deleted law. This is the same
conditional-law comparison proved in HV7, now for the increasing
two-vertex connection indicator. Hence
\(G_j^+-G_j^-\ge b_j\). Combining this with MH13 and MH18 gives
\[
 \boxed{\quad
 R_K\ge\frac{t}{1+t}J_K,\qquad
 J_K:=\sum_jE_\psi[b_j\alpha_j],\qquad
 J_K\le\frac{1+t}{t}R_K\le\frac{1+t}{t}V_X .
 \quad}
 \tag{MH20}
\]
The product means two independent conditional FK samples given
the prefix: the original upper one for \(b_j\), and the fresh
\(K\)-and-\(e_j\)-deleted lower one for \(\alpha_j\).
They have not been coupled by a source-conditioned completion.

There is an explicit short-path lower certificate for \(b_j\).
For an outside configuration, form the finite multigraph whose
vertices are its clusters meeting endpoints of \(K\), together
with \(C(u_j)\) and \(C(v_j)\), and whose edge copies are \(K\).
For an integer \(L\ge1\), let \(\mathscr B_{j,L}\) be the event
that \(C(u_j)\ne C(v_j)\) and this multigraph has a path of at
most \(L\) edges between these two classes. Put
\[
                    \chi_{j,L}(\xi)=\psi(\mathscr B_{j,L}\mid\xi).
\]
Conditional on all outside edges, the remaining \(K\)-edge
law is the FK law on this quotient. On \(\mathscr B_{j,L}\),
choose a deterministic shortest simple path. Its edge copies
are distinct. Successive conditioning and the FK lower open
probability \(t\) give probability at least \(t^\ell\ge t^L\)
that its \(\ell\le L\) edges are all open. That event connects
the two classes in the full sample, while they remain separate
after clipping \(K\). Thus
\[
 \begin{split}
 b_j&\ge t^L\chi_{j,L},\\
 R_K&\ge\frac{t^{L+1}}{1+t}J_{K,L},\qquad
 J_{K,L}:=\sum_jE_\psi[\chi_{j,L}\alpha_j]
                     \le\frac{1+t}{t^{L+1}}V_X .
 \end{split}
 \tag{MH21}
\]
The outside law in \(\chi_{j,L}\) is still \(\psi\). Replacing
it by a freshly deleted law would change this certificate.
Only the selected path length incurs the finite-energy cost;
there is no requirement to prescribe all of \(K\).

## 6. Passage to the original infinite critical free state

Set \(\beta=\beta_c\) on \(\mathbb Z^3\), fix a real physical
mesh \(a>0\), and take
\[
       w_x=|b_a|f(ax),\qquad f\ge0\text{ Schwartz},\qquad
       W=\sum_xw_x<\infty,\qquad V_X>0 .
 \tag{MH22}
\]
The choice of \(b_a\ne0\) is arbitrary in the fixed-mesh
identities. For a nonzero nonnegative Schwartz function,
the positivity condition holds on all sufficiently small meshes.
In every configuration \(0\le S\le W^2\) and
\(0\le A_j\le W^2\). This \(W\) is not a mesh-uniform bound.

The existing HC10--HC12 proof constructs the original free FK
limit and proves that all its clusters are finite at this exact
critical point. Its only critical input is the already audited
zero critical magnetization theorem, without a rate. Finite
deletions are dominated by this original law. For fixed \(K\),
the event of all \(K\)-edges being closed has positive
probability, and the finite cylinder limits give
\(\varphi^K=\varphi(\,\cdot\,\mid K\text{ all closed})\).

Here are the allowed limits for the new observables.
First fix \(K\), a finite outside prefix, and a finite set of
source vertices. Every prefix pattern has a probability bounded
below by
\(t^{n_1}(1-p)^{n_0}>0\), where \(n_1,n_0\) are its numbers
of open and closed observations. The same bound applies in
the deleted law. Conditional cylinder expectations therefore
converge from free boxes by division by these fixed positive
probabilities.

For the nonlocal cluster observables, fix an auxiliary large
box containing those source vertices and every relevant
endpoint of \(K\), the prefix, and \(e_j\). The required cluster
relations are determined in that box unless one of these
finitely many vertices connects to its boundary. HC10 bounds
the unconditioned probability uniformly in the larger outer
free box by a finite sum of plus-boundary magnetizations,
which tends to zero by HC11. Downward deletion preserves
this bound. Conditioning on the fixed prefix divides it by
a fixed positive probability; it still tends to zero.
This justifies limits for the endpoint partition in \(D_K\),
for \(S,A_j,C_j\), for the clipping event in \(b_j\), and for
the quotient-path event in \(\chi_{j,L}\).

Finally remove the finite source truncation. If its omitted
source mass is \(W_{\rm tail}\), the error in \(S\) is at most
\(2WW_{\rm tail}\), and the corresponding product-of-two-masses
error is at most \(2WW_{\rm tail}\), uniformly over configurations
and all the fixed conditional graphs. Thus every fixed-prefix
identity and summand inequality in MH9--MH21 passes to these
precisely specified infinite-state conditionals. The full-series
identities are established next.

In particular MH7 passes first against bounded cylinder
functions, using the bounded finite-\(K\) function \(D_K\) and
the just-proved endpoint-partition limit. Equality on cylinders
determines the outside probability law; the monotone-class
theorem gives the density for all bounded measurable functions.
Its density remains between fixed positive finite constants
for this \(K\). This step uses MH8 only before any history
average.

To complete the outside-edge series, enumerate the countable
set \(E(\mathbb Z^3)\setminus K\). Under \(\varphi^-\),
\[
       M_n=\varphi^-[S\mid\mathscr F_n]\longrightarrow S
                         \quad\text{in }L^1(\varphi^-).
 \tag{MH23}
\]
This is bounded conditional-expectation martingale convergence,
since the union of the prefix sigma-fields generates the outside
edge sigma-field and \(S\) is a bounded measurable function
there. The bounded density MH7 also gives
\[
 E_\psi|M_n-S|
       \le\left\|D_K/(\varphi^-D_K)\right\|_\infty
                                      \varphi^-|M_n-S|\longrightarrow0 .
\]
Apply MH12 at every finite prefix and telescope up to \(n\).
The resulting nonnegative partial sums increase to
\(\psi S-\varphi^-S=R_K\). Thus MH13--MH15 hold as exact
countable sums in the original infinite state. MH20--MH21
follow by monotone summation and are finite by their displayed
budgets.

This proof first passes each fixed finite prefix and then
completes the series inside the infinite state. It does not
claim convergence of the entire finite-box response budget
by exchanging its outside-edge sum with the box limit.
No prefix probability lower bound uniform in its length,
in \(K\), or in a moving mesh is used.

For each fixed ordered pair, HC17/HC19 gives a proper
countable terminal law, including all zero queries. At fixed
\(a\), the pair weight is at most \(w_xw_y\), whose sum is
\(W^2\); the normalizer in MH2 is exactly \(V_X>0\).
Consequently the infinite \(\nu\) is the same original
source-pair law. One may first retain finitely many endpoint
pairs and terminal histories when taking outer-box limits,
then remove these truncations using their total mass one
and the fixed-mesh bounds. Alternatively, and sufficiently
for the new budgets, apply the proved infinite fixed-\(K_h\)
identities to every finite terminal \(h\), then use Tonelli.
Neither argument needs \(E_\nu|K_H|<\infty\).

All constructions precede the limit \(a\to0\). No tail estimate
for fixed sources has been asserted uniformly for sources
or histories that move with the mesh.

## 7. Actual history averages and the unproved macroscopic estimate

For the original \(\nu\) of MH2 define
\[
 \mathcal Q^{\rm out}=E_\nu Q_{K_H}^{\rm out},\qquad
 \mathcal J=E_\nu J_{K_H},\qquad
 \mathcal J_L=E_\nu J_{K_H,L}.
 \tag{MH24}
\]
Each average includes a fresh independent original FK sample
to generate the outside prefixes. Averaging MH15 and MH20--MH21
gives the paid finite budgets
\[
 \begin{split}
 &\frac12\mathcal Q^{\rm out}\le\mathcal R
               \le\frac1{1+t}\mathcal Q^{\rm out},\qquad
                 \mathcal Q^{\rm out}\le2V_X,\\
 &\mathcal R\ge\frac{t}{1+t}\mathcal J,\qquad
                 \mathcal J\le\frac{1+t}{t}V_X,\\
 &\mathcal R\ge\frac{t^{L+1}}{1+t}\mathcal J_L,\qquad
                 \mathcal J_L\le\frac{1+t}{t^{L+1}}V_X .
 \end{split}
 \tag{MH25}
\]
No \(|K_H|\) moment or number of outside observations appears.

The exact positive first-pair remainder SP9/SP11/SP21,
already used in HV32, yields
\[
 \begin{split}
 B_a:=1-\frac{\mu X^4}{3V_X^2}
 &\ge\frac{\Lambda}{V_X}
   =\frac{\mathcal F+\mathcal R}{V_X}\\
 &\ge\frac{\mathcal F}{V_X}
                  +\frac{\mathcal Q^{\rm out}}{2V_X},\\
 B_a&\ge\frac{\mathcal F}{V_X}
                  +\frac{t^{L+1}}{1+t}\frac{\mathcal J_L}{V_X}.
 \end{split}
 \tag{MH26}
\]
The one-sided inequalities require neither M0 nor a vanishing
four-point remainder. Their source sums include coincident
labels; SP11 supplies their separate nonnegative remainder.
No statement about the complete limiting field follows without
the required moment convergence and a positive limiting witness.

A more literal source-mass event locates the remaining gap.
For fixed \(s>0\), use the original unconditioned \(V_X\) in
the threshold and put
\[
 \theta_{j,s}(\xi)=\varphi_{j,\xi}^{-,0}
 \{C(u_j)\ne C(v_j),\quad
          M(C(u_j))\ge s\sqrt{V_X},\quad
          M(C(v_j))\ge s\sqrt{V_X}\}.
 \tag{MH27}
\]
Then \(\alpha_j\ge s^2V_X\theta_{j,s}\). Therefore the sum
of products of conditional probabilities
\[
 \begin{split}
 \mathcal T_{L,s}
   &:=E_\nu\sum_jE_\psi[\chi_{j,L}\theta_{j,s}],\\
 \frac{\mathcal R}{V_X}
   &\ge\frac{t^{L+1}s^2}{1+t}\mathcal T_{L,s},\qquad
 0\le\mathcal T_{L,s}\le\frac{1+t}{t^{L+1}s^2}
 \end{split}
 \tag{MH28}
\]
is well-defined and finite. It is a sum over observation
times, not a single event probability. The two probabilities
inside each product refer to the distinct conditional
experiments specified above.

For fixed \(L,s\), a positive lower limit of
\(\mathcal T_{L,s}\), or of \(\mathcal J_L/V_X\), would give
a positive normalized fourth deficit by MH26.
No such lower limit is proved. Even a positive lower limit
of \(\mathcal Q^{\rm out}/V_X\) is unknown here. Establishing
one requires actual macroscopic source mass in these
conditionals under their original upper prefix probabilities,
or another proved comparison controlling that same average.

All quantities in MH26 and MH28 are invariant under multiplying
every \(w_x\) by one positive constant. This does not select the
single exponent or normalization demanded by the problem.
Bounds at another temperature, or in freely chosen wired
graphs, would require a new transfer argument to these
original critical experiments.

## 8. Exact calibrations and a new conditioning obstruction

### 8.1 A four-cycle has a nonzero outside response

Take an NN plaquette with vertices in cyclic order \(u,x,y,v\),
delete \(K=\{\{v,u\}\}\), and put \(w_x=w_y=1\), with the other
weights zero. The outside graph is the path \(u-x-y-v\).
Its three FK edges are independent Bernoulli variables of
parameter \(t\). Write them as \(I_{ux},I_{xy},I_{yv}\).
Then
\[
 S=2+2I_{xy},\qquad
 D_K=1+tI_{ux}I_{xy}I_{yv},\qquad
 \varphi^-D_K=1+t^4 .
\]
The two possible HT paths on the cycle give
\[
 G^K(x,y)=t,\qquad G(x,y)=\frac{t+t^3}{1+t^4}.
\]
Using MH7 for the outside expectation and subtracting gives
\[
 \begin{split}
 V_X-\mu^KX^2&=\frac{2t^3(1-t^2)}{1+t^4},\\
 F_K&=\frac{2t^3(1-t)}{1+t^4},\qquad
 R_K=\frac{2t^4(1-t)}{1+t^4}=tF_K .
 \end{split}
 \tag{MH29}
\]
If \(xy\) is observed first, \(d_1=2t\), and after this
observation \(S\) is already measurable. Thus every later
term in MH13 is zero, while its first term is
\[
        \frac{G(x,y)-t}{1+t}\,2t
                    =\frac{2t^4(1-t)}{1+t^4}=R_K .
\]
This checks the retained denominator and the distinction
between clipping loss and outside-law response. It neither
refutes nor proves a general comparison \(R_K\le C F_K\).

### 8.2 Rare prefix wiring can make a conditional loss large

For \(N\ge4\), embed a cycle \(C_{2N}\) as the perimeter of
an integer rectangle of side lengths \(2\) and \(N-2\) in
\(\mathbb Z^2\subset\mathbb Z^3\). The graph consists of its
perimeter vertices and their NN edges. Choose opposite edge
copies \(k,e\), let \(K=\{k\}\), and set \(w_x=N^{-1/2}\)
at every one of the \(2N\) vertices.

For cyclic distance \(r=0,\ldots,2N-1\), the HT expansion gives
\[
 G(r)=\frac{t^r+t^{2N-r}}{1+t^{2N}},\qquad
 V_X=2\,\frac{(1+t)(1-t^{2N})}{(1-t)(1+t^{2N})}
                  \le\frac{2(1+t)}{1-t}.
 \tag{MH30}
\]
Deleting \(k\) makes a path. Deleting its central edge \(e\)
separates two \(N\)-vertex paths, so the unconditioned
one-edge loss is exactly
\[
       \mu^KX^2-\mu^{K\cup\{e\}}X^2
            =\frac{2t(1-t^N)^2}{N(1-t)^2}=O_\beta(N^{-1}).
 \tag{MH31}
\]
Indeed cross-pair correlations factor into \(t\) times the
two geometric sums of distances from the endpoints of \(e\).

Now observe all \(2N-2\) internal edges of these two paths
before observing \(e\), and take the prefix in which they are
all open. It has positive probability. It identifies each
path to one vertex of source weight \(\sqrt N\). The lower
quotient has only \(e\) between these vertices; the upper has
the two actual parallel copies \(e,k\). Consequently
\[
 G_j^-=t,\qquad G_j^+=\frac{2t}{1+t^2},\qquad
 d_j=2tN,\qquad
 \frac{G_j^+-G_j^-}{1+G_j^-}d_j
                =\frac{2t^2(1-t)}{1+t^2}\,N .
 \tag{MH32}
\]
Both the original variance bound and the original small
one-edge loss fail as statewise bounds on this conditional
quantity. No change of the physical coupling on an active
edge has been made.

The prefix probability has not disappeared. In the lower
outside path law it is \(t^{2N-2}\). Its conditional density
factor in MH7 is \(1+t^2\), whereas
\(\varphi^-D_K=1+t^{2N}\). Hence its original upper probability
and its contribution at the observation of \(e\) are
\[
 \psi(\xi_{\rm open})=
       \frac{t^{2N-2}(1+t^2)}{1+t^{2N}},\qquad
 \psi(\xi_{\rm open})
      \frac{G_j^+-G_j^-}{1+G_j^-}d_j
       =\frac{2N t^{2N}(1-t)}{1+t^{2N}}\longrightarrow0 .
 \tag{MH33}
\]
This is a finite NN conditional-state obstruction at every
fixed \(\beta>0\). It is not a counterexample in the original
infinite three-dimensional critical state, does not use a fixed
Schwartz source family, and supplies no positive \(\nu\)-mass
on the prefixes in question.

## 9. What the original unconditioned estimate does and does not pay

For comparison, under the owned M0 premise at the original
mesh set, write
\[
 \sup_a\mu[\Phi_a(\rho)^2]\le\mathfrak M,\qquad
 q_a=\frac{a^3}{|b_a|},\qquad
 \mathcal W(f)=\sum_{z\in\mathbb Z^3}\sup_{z+[0,1)^3}f .
\]
Here \(\rho\ge0\) is the fixed Schwartz bump at least one
on \([-2,2]^3\). The same-mesh convolution proof WM1--WM8
and the actual downward interpolation DS9 imply, for every
finite \(K\) and an unconditioned \(e\notin K\),
\[
 0\le\mu^KX^2-\mu^{K\cup\{e\}}X^2
                  \le2\beta_c\mathfrak M^2q_a^2\mathcal W(f)^2 .
 \tag{MH34}
\]
Both comparison graphs only decrease original couplings.
There is no upward comparison cost in this application.
Thus each empty-prefix certificate MH16 is at most the
right side of MH34, and is small if M0 and \(q_a\to0\) hold.

The full series MH13 conditions on open edges as well as
closed ones. Its graph class includes the actual identifications
in Section 3, to which the premise used for MH34 does not
automatically apply. MH30--MH33 give an explicit reason.
A successful bound on this series must control its weighted
conditional quantities, not assert a statewise transfer of M0.

Two other attempted shortcuts remain unpaid. First, the sign
of \(R_K\), or its density MH7, does not furnish a comparison
of \(R_K\) with \(F_K\) by a fixed constant. No such theorem
for the present three-dimensional source experiment was
established in this batch. Second, adding independent vacuum
currents to enlarge a sourced-current cluster does not by
itself yield a lower bound on the original four-point deficit.
The screened primary current formula cited below uses that
enlargement in the upper-bound direction. No reverse transfer
from an augmented intersection was found or assumed.

The positive estimates MH13, MH20, and MH21 are the new
usable results of this branch. The macroscopic lower bounds
identified in Section 7 remain open; the already reviewed
small-query-budget obstruction was not rerun.

## 10. Sources, actual coverage, and review boundary

All owned source identities listed in the table were read.
Other units remain read-only; no peer result is a mathematical
input to MH1--MH34. The fixed owned tree for this batch is
693ed8d0d70b38c687e1b3cd7775e3e4810446ca.

| Source | Exact Git blob | Actual reading and use |
|---|---|---|
| ENTRY.md | 8633b7b257526c0bf5c3981cff29df5024cd8a23 | All 472 lines. A clipped combined display was recovered separately at lines 190--350 before use. |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | All 18 lines; the exact model, pure-power normalization and full field/conformal target. |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | All 23 lines; research and source requirements. |
| Repository Guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | All 30 lines at batch15-remote-repository-guide.md; root AGENTS.md also read in full. AGENTS2 was not read. |
| [HV](history-variance-loss.md) | 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54 | Lines 1--430 and 459--646 continuously this batch; Sections 2--3 reread to check fixed-prefix application of HV7/HV15. Its complete mathematical freeze was authored/read back in batch 14 and independently reviewed, with only status/provenance changes afterward. |
| [HV review](history-variance-loss-review.md) | 2fcc1b947198bea8b30471a98b8c763f1a782139 | Full 430-line nonauthor review by /root/gram_response read back in batch 14. Its unchanged identity was rechecked here. The reviewed math freeze is 99b0029106be4eb5947901f1f1bb2f0f85c8b51f. |
| [EX](source-exterior-response.md) | 47926f3cab0b801b346a5d53af03e1f469566a99 | Lines 1--300 continuously: source-cylinder weights, actual zero-query rule, terminal deletion law. A first filename guess was absent; the correct file was located before any adoption. |
| [SP](source-pair-response.md) | eb56daf5ed8006712e83bbf71421c4c724e27535 | Lines 1--250, 287--420, and 460--507 continuously: full rooted first-pair recursion and its infinite passage, positive distinct/collision remainders, original positive source sum and SP21. Only the nonnegative remainder is used in MH26. |
| [HC](source-completion-response.md) | de235532c1b5d48235e7fd14d65fe9a983cb76ff | Lines 55--425 continuously: finite FK/parity coupling, actual critical finite-cluster proof, source toggle, full zero-query completion and normalized terminal law. No differentiated-tail conclusion is needed. |
| [DS](deletion-stability-response.md) | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Lines 1--195 continuously, including the complete operative response/convolution comparison through DS9; DS9 reread for MH34. |
| [WM](ward-matching-response.md) | e1ae97ef5265ca174a2da040232b3f767c233050 | Lines 1--170 continuously, including the full original-mesh box-cover convolution proof WM1--WM8. Used only to audit the unconditioned M0 scope, not to bound a wired prefix. |

The batch-14 output was consulted through line 220 for orientation,
not treated as a proof or claimed to have been read in full.
The finite algebra, prefix construction, Doob/Bayes calculation,
mass certificate, and cycle computations in this manuscript were
derived independently by this branch. Root discussed the scope
and priority of completing the outside response, and supplied no
derivation of these formulas.

The only critical analytic input is the one already audited
in HC10--HC12: Aizenman--Duminil-Copin--Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
Corollaries 1.4--1.5 and the critical criterion/proof identified
there. Its use is exactly zero critical magnetization for the
original zero-field, translation-invariant, reflection-positive
unit NN three-dimensional model, without a decay rate. This
batch checked HC's explicit hypotheses and passage; it does
not claim a new full read of that external paper.

Two additional primary papers were screened, without importing
any new estimate:

- Aizenman--Duminil-Copin,
  [Marginal triviality of the scaling limits of critical 4D Ising
  and phi-four models](https://www.ihes.fr/~duminil/publi/20194dising.pdf),
  author PDF dated 2020-06-18. The displayed switching/current
  formulas around (2.7)--(2.14), including the augmented
  intersection inequality (2.13), were read, together with
  bounded neighboring excerpts and the title/abstract.
  Only the direction of the proposed augmented-current
  shortcut was screened. Its dimension-four scaling theorem
  is not an input, and the entire paper was not read.
- Duminil-Copin--Manolescu,
  [Planar random-cluster model: scaling relations](https://www.ihes.fr/~duminil/publi/2020scalingrelations.pdf),
  author PDF dated 2020-11-30. The title/abstract and retrieved
  introduction/property statements distinguishing edge influence
  and pivotality were read. The full mixing proof was not read
  or adopted. In particular no planar exponent or comparison is
  asserted for the three-dimensional source observable \(S\).

No positive macroscopic-loss estimate for this experiment was
obtained from the screened excerpts. The finite open-prefix example is a
new obstruction to an incorrect conditional-state transfer;
it is not evidence against the original Ising scaling-limit
problem. No new independent review is represented by the
author's calculation checks. A full nonauthor review must
cover MH1--MH34, the actual sampling laws, both infinite
limits, both finite examples, and every scope statement.

## 11. Complete independent review and unchanged mathematical freeze

The full nonauthor review is
[macroscopic-history-loss-review.md](macroscopic-history-loss-review.md),
by /root/gram_response, with verdict **PASS** and no mathematical
or textual correction request. It covers every MH1--MH34 statement
and all 876 LF of the frozen main, including the actual source laws,
finite identities, fixed-mesh infinite passage, both finite examples,
source/failure records, and the complete 188-LF handoff.

| Review object | Exact identity |
|---|---|
| Main mathematical freeze | 1a9826ab4e4e3b6176db88bfb4d6853696000e15; 36,990 B / 876 LF / 0 CR |
| Main freeze SHA-256 | 1d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294 |
| Nonauthor review | 50d392284cd4d9df9b257c3a17f9844662a659a0; 29,918 B / 709 LF / 0 CR |
| Review SHA-256 | 84365f582abea49537cf8af343f127c3e135272075bc95da6f322a6e8e8def4d |
| Reviewed handoff freeze | c17a72a17ed1b348d3d422ebae57bdda9a80c5dd; 7,673 B / 188 LF / 0 CR |

The reviewer had frozen its own CS mathematical branch before first
opening MH. This author had frozen MH before first opening CS.
Neither branch supplied the other's derivation. Root supplied scope
but no proof. The author's independent CS review is a separate
review of a separate frozen manuscript.

After receiving the final MH review, this author read all 709 LF
continuously in ranges 1--250, 251--500 and 501--709, with no clipped
display, and checked its exact identity. No issue in that review
required a correction. This author readback is not a second
independent vote.

Only the opening status and this review-provenance section differ
from the mathematical freeze. Sections 0--10, including every
formula, proof, source scope and failure record, remain byte-for-byte
unchanged. The review certifies their stated finite and conditional
conclusions; the positive macroscopic lower estimate and the complete
original Ising 3.3.10 target remain open.
