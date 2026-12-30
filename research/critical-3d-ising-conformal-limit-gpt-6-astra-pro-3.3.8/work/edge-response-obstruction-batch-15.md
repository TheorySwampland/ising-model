# A leaf obstruction to full endpoint response bounds

Unit Ising 3.3.8, batch 15. Author: Lacia / `/root/audit_scale`.
Date: 2026-10-12 UTC. Status: completed author manuscript;
independent nonauthor review pending. The original non-Gaussian
conformal-limit problem remains open.

The exact history identity in [NI], NI58--60, makes the loss of the
original Gaussian source variance in a freshly bond-deleted free Ising
model a relevant observable. One possible next step would lower-bound
each edge-restoration response by the product of the two full source
fields at its endpoints. This note rules out a graph-uniform inequality
of that form. The counterexample uses the original critical coupling,
the original smooth positive Gaussian source, and only five fixed
deleted nearest-neighbor bonds. A fixed local FK comparison pays the
needed divergence after this local defect; no criticality assumption
for a modified model is made.

The exact bridge identity also identifies what the failed product loses:
the two source fields must be measured separately on the two sides of
the missing bridge. A finite-path calculation separately rules out a
lower bound based only on ordinary uniformly elliptic electrical
conductance. These are obstructions to proposed comparison lemmas.
They do not give a lower or upper macroscopic bound on the naturally
averaged history loss.

## 1. Definitions and precise assertion

On a finite graph with free boundary, zero magnetic field and
ferromagnetic Ising couplings, write
\[
 X(w)=\sum_xw_x\sigma_x,\qquad
 V_H(w)=E_H X(w)^2,\qquad
 F_H(z;w)=E_H[X(w)\sigma_z],\qquad w_x\ge0.
 \tag{ER1}
\]
An isolated vertex is retained, including its source weight. For a
present edge \(e=\{u,v\}\), set
\[
 D_{H,e}(w)=V_H(w)-V_{H\setminus e}(w)\ge0.
 \tag{ER2}
\]
The positivity is the ordinary GKS monotonicity for nonnegative source
weights. The same notation is used for the free infinite-volume limits
below, with a summable source at each fixed scale.

Fix the original cubic critical inverse temperature \(\beta_c\), and put
\[
 t=\tanh\beta_c\in(0,1),\qquad
 p=1-e^{-2\beta_c},\qquad t=p/(2-p).
 \tag{ER3}
\]
Let \(v=0\), \(u=e_1\), \(e=\{u,v\}\), and let \(K_6\) be all six
nearest-neighbor bonds incident to \(u\). Set
\(K_5=K_6\setminus\{e\}\). Denote by \(D\) the actual free model with
precisely \(K_6\) deleted, and by \(H\) the actual free model with
precisely \(K_5\) deleted. Thus \(u\) is isolated in \(D\) and is a leaf
in \(H\). Every retained bond has exactly coupling \(\beta_c\).

Use the unchanged full Gaussian source
\[
 w_N(x)=e^{-|x|_2^2/N^2},\qquad N\ge1.
 \tag{ER4}
\]
Then, through all real \(N\to\infty\),
\[
 \boxed{
 \frac{V_H(w_N)-V_D(w_N)}
      {F_H(u;w_N)F_H(v;w_N)}\longrightarrow0.}
 \tag{ER5}
\]
The analogous ratio for the derivative with respect to the coupling of
\(e\), evaluated at \(\beta_c\), also tends to zero:
\[
 \boxed{
 \frac{\partial_{J_e}V_H(w_N)}
      {F_H(u;w_N)F_H(v;w_N)}\longrightarrow0.}
 \tag{ER6}
\]
In this derivative all other couplings, the source and its scalar
normalizer are held fixed. The derivative is
\(\operatorname{Cov}_H(X(w_N)^2,\sigma_u\sigma_v)\).

Both conclusions also hold along a sequence of genuine finite cubic
free boxes with these same five or six bonds deleted. Consequently
there is no positive graph-uniform constant, even at the one fixed
coupling \(\beta_c\), in either proposed lower bound
\[
 D_{H,e}(w)\ge cF_H(u;w)F_H(v;w),\qquad
 \partial_{J_e}V_H(w)\ge cF_H(u;w)F_H(v;w).
 \tag{ER7}
\]
All ratios are unchanged if \(w_N\) is multiplied by any nonzero scalar
depending on \(N\). In particular the counterexample retains ER5--6
with NI's original critical Gaussian variance normalizer \(A_N^{-1}\),
or with variance normalization in \(H\).

## 2. Exact response across a bridge

Here is the general finite identity used in the construction. Suppose
deleting \(e=\{u,v\}\) separates its endpoints into distinct connected
components \(A,B\). Other components, if any, have no effect on this
response. Let
\[
 a=\sum_{x\in A}w_xG_A(u,x),\qquad
 b=\sum_{y\in B}w_yG_B(v,y),\qquad t_e=\tanh J_e.
 \tag{ER8}
\]
These are the source fields in the two disconnected, missing-edge
components. Their laws and their source weights do not depend on
\(J_e\). Then exactly
\[
 \begin{split}
 V_H-V_{H\setminus e}&=2t_eab,\\
 F_H(u)&=a+t_eb,\qquad F_H(v)=t_ea+b,\\
 \partial_{J_e}V_H&=2(1-t_e^2)ab.
 \end{split}
 \tag{ER9}
\]

**Proof.** Before adding \(e\), the component laws are independent and
spin-flip symmetric. The edge tilt is
\(\cosh J_e(1+t_e\sigma_u\sigma_v)\), with expectation \(\cosh J_e\)
in the disconnected model. Correlations within either component do
not change, since the odd expectation in the other component is zero.
For \(x\in A,y\in B\), the new correlation is
\(t_eG_A(x,u)G_B(v,y)\). Sum the two ordered cross terms of \(X^2\),
then compute the two endpoint fields. Differentiating the resulting
expression gives the last identity. This proof also establishes the
claimed covariance derivative directly. \(\square\)

For \(a,b>0\), the full-endpoint ratio is therefore
\[
 \frac{V_H-V_{H\setminus e}}{F_H(u)F_H(v)}
 =\frac{2t_eab}{(a+t_eb)(t_ea+b)}
 =\frac{2t_e}{t_e(a/b+b/a)+1+t_e^2}.
 \tag{ER10}
\]
It tends to zero when the cavity-side source fields become arbitrarily
imbalanced. Conversely, the explicit additional balance hypothesis
\(\kappa\le a/b\le\kappa^{-1}\), with fixed \(0<\kappa\le1\), gives
\[
 V_H-V_{H\setminus e}\ge
 \frac{2t_e}{t_e(\kappa+\kappa^{-1})+1+t_e^2}
 F_H(u)F_H(v).
 \tag{ER11}
\]
This last statement concerns a bridge with the stated two-side
hypothesis. No such hypothesis for the original history law is asserted.

## 3. A fixed local FK comparison after isolating one site

We pay the source-field growth in the defected model using only the
critical susceptibility divergence already adopted in [OE], OE1--4.
No lower critical exponent is needed.

Let \(B=\{-2,-1,0,1,2\}^3\). The induced graph on
\(B\setminus\{u\}\) is connected. For example, a point whose second
coordinate is zero can first move to the plane with second coordinate
one; within a plane with nonzero second coordinate it can move its
first and third coordinates to zero, and can then reach \(v\). All
these paths stay in \(B\setminus\{u\}\). Fix once and for all a
spanning tree \(T\) of that graph. It has
\(m=125-1-1=123\) edges and includes \(v\) and every boundary vertex
of \(B\). All six deleted bonds of \(K_6\) lie inside \(B\).

For a finite cubic box \(\Lambda\supset B\), let \(\varphi_\Lambda\)
be its original free FK law with \(q=2\), and let
\(\varphi^D_\Lambda\) be the law after deleting \(K_6\).
On every retained edge, the FK conditional open probability is either
\(t\) or \(p\), according as its endpoints are disconnected or
connected after conditioning the other edges. Sequential conditioning
therefore gives
\[
 \varphi^D_\Lambda(T\text{ all open})\ge t^m.
 \tag{ER12}
\]

Write \(E_{\rm out}=E(\Lambda)\setminus E(B)\). For
\(x\in\Lambda\setminus B\), let \(A_x\) be the event that an open
path using only \(E_{\rm out}\) joins some boundary vertex of \(B\)
to \(x\). This is an increasing event of the outside edges.

Conditional on any full internal configuration of the original box,
the outside FK law has the boundary partition induced by that internal
configuration. Conditional on \(T\) being open in the defected box,
all boundary vertices of \(B\) are instead in one class, connected to
\(v\). Every remaining internal configuration induces that same
maximal boundary partition. The outside conditional law thus has this
maximal wiring.

Coarsening an FK boundary partition stochastically increases its law.
For completeness, the two possible one-edge conditional probabilities
just described increase when the exterior or the boundary partition is
increased. Coupled finite-edge heat-bath updates with common uniforms
preserve this order; their strictly positive transition probabilities
give the finite equilibrium comparison. Applying it to \(A_x\) shows
\[
 \varphi^D_\Lambda(A_x\mid T\text{ all open})
       \ge\varphi_\Lambda(A_x)
       \ge\varphi_\Lambda(v\leftrightarrow x).
 \tag{ER13}
\]
The last implication uses the last exit from \(B\) of a full open
\(v\)-to-\(x\) path. Given \(T\) open, \(A_x\) is equivalent to
\(v\leftrightarrow x\) in the defected graph. The Edwards--Sokal
two-point identity and ER12--13 consequently give the uniform finite
comparison
\[
 \boxed{G^D_\Lambda(v,x)\ge
                    t^{123}G_\Lambda(v,x),\qquad x\notin B.}
 \tag{ER14}
\]
This comparison uses a fixed finite tree, with cost independent of the
source scale and outer box. No event involving all edges of a growing
deleted set is prescribed.

## 4. Gaussian source growth and the leaf limit

Take free-box limits in ER14 with \(x\) fixed. GKS monotonicity gives
the actual free correlations in the original and defected models.
For every fixed \(N\), the Gaussian source is summable and all
correlations are at most one, so summing is legitimate. With
\[
 B_N=\sum_{x\ne u}w_N(x)G^D(v,x),\qquad
 \lambda_N=\sum_xw_N(x)G_c(v,x),
 \tag{ER15}
\]
we obtain
\[
 B_N\ge t^{123}\sum_{x\notin B}w_N(x)G_c(v,x)
           \ge t^{123}(\lambda_N-125).
 \tag{ER16}
\]
The name \(B_N\) here is a scalar source field, unrelated to NI's
normalizer \(A_N\). Since \(w_N(x)\uparrow1\) through all real
\(N\to\infty\), the adopted original critical susceptibility
divergence gives \(\lambda_N\to\infty\) by monotone convergence.
Hence \(B_N\to\infty\). This proves the needed defect comparison
without assuming a critical point, translation invariance or a
susceptibility exponent for the modified graph.

In the leaf model the two quantities in ER8 are
\(a=w_N(u)=e^{-1/N^2}\) and \(b=B_N\). ER9 yields
\[
 \begin{split}
 V_H(w_N)-V_D(w_N)&=2tw_N(u)B_N,\\
 F_H(u;w_N)&=w_N(u)+tB_N,\\
 F_H(v;w_N)&=tw_N(u)+B_N,\\
 \partial_{J_e}V_H(w_N)&=2(1-t^2)w_N(u)B_N.
 \end{split}
 \tag{ER17}
\]
The same identities pass from finite graphs at each fixed \(N\):
source tails are bounded by their deterministic total mass, and the
edge tilt is bounded. Since \(w_N(u)\to1\) and \(B_N\to\infty\),
ER17 proves ER5--6. Every displayed numerator and denominator is
quadratic in the common source scalar, proving normalization invariance.

To obtain the asserted finite-graph sequence, take integer \(N\to\infty\)
and choose a finite box \(\Lambda_N\supset B\) sufficiently large that
its original Gaussian source field at \(v\), with the restricted
source \(w_N\), is at least \(\lambda_N/2\). Such a choice exists by
free-box monotonicity followed by the summable-source limit at this
fixed \(N\). Increase the boxes if necessary. ER14--16 in that finite
box imply that its defected field tends to infinity. The exact finite
ER17 then proves the same two vanishing ratios. No asserted rate for
\(\Lambda_N\), finite-size critical approximation or uniform exchange
of the scale and box limits enters this construction.

## 5. A finite-path check for ordinary conductance

Let \(P_n=\{0,e_1,\ldots,ne_1\}\) be the nearest-neighbor path with
all couplings \(\beta_c\), and take the endpoint source
\(Y_n=\sigma_0+\sigma_{ne_1}\). On a free Ising tree the edge products
are independent with mean \(t\); this follows directly by changing
variables to one root spin and the edge products. Thus
\[
 E_{P_n}Y_n^2=2+2t^n.
\]
Delete any one edge of the path. The endpoints lie in different
zero-field components, and their correlation becomes zero. With the
original variance normalization, the resulting loss is exactly
\[
 \ell_n=\frac{t^n}{1+t^n}.
 \tag{ER18}
\]
If each path edge has deterministic electrical conductance
\(c_\beta>0\), the effective endpoint conductance is
\(c_\beta/n\), and deleting that edge reduces it to zero. More
generally, for conductances \(c_i\in[c_-,c_+]\) with fixed
\(0<c_-\le c_+<\infty\),
\[
 {c_-\over n}\le
 C_{\rm eff}(0,ne_1)=\left(\sum_{i=1}^nc_i^{-1}\right)^{-1}
 \le {c_+\over n}.
 \tag{ER19}
\]
For every fixed \(\alpha>0\), ER18--19 imply
\(\ell_n/C_{\rm eff}^{\alpha}\to0\). Therefore neither ordinary
conductance, a fixed positive power of it, nor a uniformly elliptic
reweighting based only on these fixed local couplings can give a
graph-uniform positive lower bound for this source variance loss.

Strict positivity of every finite-graph source coefficient does not
repair this path example. Give every internal path vertex weight
\(\varepsilon_n=t^{2n}/n\), keeping the endpoint weights one. The
added source has absolute value at most \(t^{2n}\). Since
\(|Y_n|\le2\), its addition changes \(Y_n^2\) pointwise by at most
\(4t^{2n}+t^{4n}\), and changes the difference of the two model
expectations by at most twice that quantity. The variance normalizer
still tends to two, so ER18 remains of order \(t^n\). This particular
path source is not the Gaussian source of ER4; the Gaussian-source
assertion is proved separately in Sections 1--4.

This calculation concerns ordinary electrical conductance and the
specified bounded reweightings. It does not refute every quantity
called a capacity. A reliability bound with an exponential penalty
for shared missing edges is a different object: the already published
[MWA], MWA12--14, proves such an overlap-energy lower bound and a
disjoint-witness bound. On a single path its cost is precisely the
exponential path reliability. No new transfer of that result to the
NI history measure is proved here.

## 6. Implication and remaining original-law question

[HV], HV15--17, already gives an exact positive one-edge restoration
identity in terms of two distinct FK source-cluster masses in the
fresh missing-edge graph, together with an outside feedback term.
[MH], MH13 and MH18--21, keeps the actual conditional prefix laws
when summing the outside feedback. ER9 is consistent with those
identities and makes their two-side source requirement explicit on a
bridge. Replacing it by a product of full endpoint fields introduces
large contributions from the same side; ER5 rules out that step.

The models \(\mu_c^{K_5}\) and \(\mu_c^{K_6}\) above are actual
deterministic bond-deleted free models of exactly the type that can
appear in a graph-uniform restoration calculation. The construction
does **not** assert that these particular deletions or analogous
source imbalances occur with a macroscopic probability under NI's
original two-source exploration prior. It neither constructs nor
changes that prior. In particular it is not a counterexample to a
lower bound available only after the correct history average.

The remaining task is to control a sufficient amount of the actual
two-side response, or the actual outside feedback, with its original
history and source weights. Source-field divergence alone cannot pay
that task by ER7, and deterministic path conductance alone cannot pay
it by ER18. No positive \(L_N\) floor, limit of \(L_N\), non-Gaussian
amplitude, fixed pure power, full-sequence field law, OS clustering or
Möbius covariance follows from this obstruction note.

## 7. Direct sources and read scope

All peer reads below were read-only at the immutable audit checkpoint
`e2b23524f92a8807ac1993f75d6ca8f174e81fa8`. Other actors' review votes
are not inherited by this author.

| Source | Exact use and personal read scope |
| --- | --- |
| [OE](thermal-observation-escape-batch-14.md), OE1--4 | This unit's retained original critical susceptibility divergence is the sole non-elementary critical input used in ER16. The author read the state/input and OE1--5 scalar derivation, without claiming to re-certify their primary ancestors. No new exponent is imported. |
| [NI](information-response-batch-14.md), Section 8, NI55--60 | The exact original Gaussian source, deleted-edge free models and history-averaged variance loss motivate the question. Section 8 was personally read in full; the entropy analysis elsewhere is not a premise of this proof. |
| [HV] | Complete main personally read. The finite edge-restoration identity and distinction between unweighted FK deletion and source-biased completion are used for comparison. No positive event probability is imported. |
| [MH] | Complete main personally read. The actual prefix feedback sum and conditional source-mass/path certificates delimit what this obstruction does and does not address. |
| [MWA] | Complete main personally read. MWA12--14 and its explicit common-bottleneck examples are credited only for the distinction between ordinary conductance and overlap-sensitive reliability; none of its current kernels or paid-region results is a premise of ER5--19. |

The bridge, finite local-surgery comparison and finite-path statements
are proved above. No finite-model enumeration, simulation, formal
checker, new external theorem search, peer edit, forum post or commit
was performed by this author. Repository/text retrieval and writing
this manuscript are the only supporting computer operations. This
note has not yet received an independent nonauthor review.

[HV]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md
[MH]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
[MWA]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-multi-witness-reliability-budget.md
