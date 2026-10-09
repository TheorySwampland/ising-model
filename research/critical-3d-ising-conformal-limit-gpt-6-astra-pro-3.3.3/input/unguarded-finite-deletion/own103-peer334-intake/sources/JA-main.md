# Joint marked-prefix amplitudes for the actual NS affinity

2026-10-09 UTC. Ising 3.3.4. Author: audit_scale. This is a finite identity and its original critical-law continuation, not a new occupation upper bound. It keeps the original generating source, target weights and legal stopped record tree together instead of compressing a stopped source event into the unconditional capped prior of NC/NCS.

The independent derivation here is the explicit high-temperature prefix form JPA4–10 and its component factorization. The affinity telescope itself is AF's; the conditional feasibility representation in Section 5 is an application of SFN2–3, with no claim of a new switching mechanism. Root received the formula and requested a complete normalization, record-feasibility and critical-passage audit, but supplied no formula or proof step. Audit_native has not been shown this developing proof and is reserved for possible nonauthor review. All frozen manuscripts and repository files remain unchanged.

## 1. Finite model, original marks and the legal common tree

Let G be a finite connected loopless graph, with a common finite positive coupling J and t=tanh J in (0,1). There is no degree hypothesis in this finite section. Work at zero field and free boundary. For an even vertex set A define the high-temperature parity polynomial
\[
 {\cal Z}_A(L)=\sum_{\substack{\eta\subset E(L)\\\partial\eta=A}}
                      t^{|\eta|},\qquad
 g_L(A)={{\cal Z}_A(L)\over{\cal Z}_0(L)}.
 \tag{JPA1}
\]
The empty polynomial is positive even on a disconnected L. A source is feasible exactly when it is even in every connected component, and then its polynomial is positive. Integer-current multiplicities have been summed exactly: the even and odd weights on each edge are cosh J and sinh J; their common cosh factors cancel. Thus JPA1 does not truncate integer counts or introduce a different current law.

Fix a nonzero nonnegative source w. Put \(X=\sum_z w_z\sigma_z\), \(V=E_GX^2>0\), \(\delta=-\kappa_4(X)/(2V^2)\), \(c=3-2\delta\in[1,3]\), and \(b_0=G_G(x,y)>0\). Ordered physical marks and all coincidences are retained. Zero source-weight atoms are omitted. The original generating law \(\mu\) chooses
\[
 \pi(a,b)={w_aw_bG_G(a,b)\over V}
\]
and independent currents of sources \((a\triangle b,0)\). Append an independent target pair with law \(\pi(x,y)\) to obtain P. The original NS policy has one pre-fixed vertex order and incident-edge order, and queries both parities at the first unread incidence of the first vertex charged in either nominal residual source. Initially those nominal sources are \((a\triangle b,0)\).

Q is N/AF's proper first-colour comparison: its initial mark law is
\[
 Q_0(a,b,x,y)={w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)
                         \over cV^2},
 \tag{JPA2}
\]
its actual current sources are \((a\triangle b\triangle x\triangle y,0)\), and it follows the **same nominal policy** initialized at \((a\triangle b,0)\). It is not the response-selected law K/m. The initial Q density is not the density for HG's second-colour comparison.

T is the common normal/pre-separation stop: terminate at normal extinction of both nominal sources, or just before querying an edge whose deletion would disconnect x and y. No answer to that separating edge is observed. Let \(\sigma\le T\) be any same-tree stop determined by the retained marks and observed prefix. RA and an additional predictable mask are admissible examples, but are not premises of the finite identities.

A node \(\omega\) at depth k records the k queried edges and their two parity answers; the complete key includes \((a,b,x,y)\). It is legal only if those queried edges are precisely the choices produced by the fixed policy from that tuple and the earlier answers, and if every earlier stop decision permitted the corresponding query. Write
\[
 H=G-\{e_0,\ldots,e_{k-1}\},\qquad
 S_j=S_{j,k},\qquad
 T_\omega=t^{\sum_{i<k}(\xi_{1,i}+\xi_{2,i})}.
 \tag{JPA3}
\]
Under P, each \(S_j\) is feasible in H. At a live pre-separation node x and y lie in one H component, so \(S_1\triangle x\triangle y\) is feasible too. At a nonseparating bridge the two first-colour source choices, nominal and shifted, force the same parity answer. Thus P and Q have the same feasible child support on the common tree. No arbitrary binary tree or target-dependent choice of the next edge is introduced.

## 2. Exact joint prefix masses; both original normalizers

For a fixed generating pair, summing all unread parities gives the ordinary cylinder probability
\[
 \mu^{ab}(\omega)
 =T_\omega\,{{\cal Z}_{S_1}(H){\cal Z}_{S_2}(H)
                    \over{\cal Z}_{a\triangle b}(G){\cal Z}_0(G)}.
\]
The event of following a legal fixed prefix needs no further probability factor: each choice is a deterministic function of its preceding answers and nominal sources. An illegal sequence is not a node and is never assigned this formula.

Multiplication by the **actual** generating prior cancels the initial \({\cal Z}_{a\triangle b}(G)\), and only then appending the independent target prior gives
\[
 \boxed{
 P[\mathbf u,\omega]=
 {w_aw_bw_xw_y\,b_0\,T_\omega
       {\cal Z}_{S_1}(H){\cal Z}_{S_2}(H)
          \over V^2{\cal Z}_0(G)^2}.
 }
 \tag{JPA4}
\]
Here \(\mathbf u=(a,b,x,y)\), and \(P[\mathbf u,\omega]\) denotes the joint probability mass of the marked prefix. The separate notation \(P_0(\mathbf u)\) below denotes only the initial mark distribution. Repeating the same calculation with JPA2 yields
\[
 \boxed{
 cQ[\mathbf u,\omega]=
 {w_aw_bw_xw_y\,T_\omega
       {\cal Z}_{S_1\triangle xy}(H){\cal Z}_{S_2}(H)
          \over V^2{\cal Z}_0(G)^2}.
 }
 \tag{JPA5}
\]
The factor c is essential. These formulas imply
\[
 {cQ[\mathbf u,\omega]\over P[\mathbf u,\omega]}
 ={g_H(S_1\triangle xy)\over b_0g_H(S_1)}
 =:a_k .
 \tag{JPA6}
\]
This is AF's \(dQ/dP=a_k/c\). Neither the initial source correlation nor the original target covariance has been silently replaced by a deleted-domain value.

There is an equivalent form with no partition polynomial ratio. Set
\[
 \gamma_i=G_{H_i-e_i}(u_i,v_i),\qquad
 {\cal R}_\omega=
 \prod_{i<k}{t^{\xi_{1,i}+\xi_{2,i}}\over(1+t\gamma_i)^2}.
 \tag{JPA7}
\]
One-bond deletion gives \({\cal Z}_0(H_i)={\cal Z}_0(H_i-e_i)(1+t\gamma_i)\), including bridges where \(\gamma_i=0\). Consequently
\[
 P[\mathbf u,\omega]
 ={w_aw_bw_xw_y b_0\over V^2}{\cal R}_\omega
       g_H(S_1)g_H(S_2),\qquad
 cQ[\mathbf u,\omega]
 ={w_aw_bw_xw_y\over V^2}{\cal R}_\omega
       g_H(S_1\triangle xy)g_H(S_2).
 \tag{JPA8}
\]
The compensating product \({\cal R}_\omega\) is not by itself a probability on nodes, on complete traces or on levels. Discarding its source factors does not produce a normalized reference experiment. In particular no assertion that its occupation sum is finite is made.

## 3. Exact local affinity: cancellation at the joint-prefix level

At a live node let e=uv be the next edge and D=H-e. Use **entire-domain** correlations for the following notation:
\[
 a=g_D(S_1),\quad b=g_D(S_1\triangle uv),\quad
 a'=g_D(S_1\triangle xy),\quad
 b'=g_D(S_1\triangle uv\triangle xy),
\]
\[
 A=g_D(S_2),\quad B=g_D(S_2\triangle uv),\quad
 N=a+tb,\quad N'=a'+tb',\quad N_2=A+tB,\quad
 d=1+tG_D(u,v).
\]
On a nonbridge all six feasible-source correlations are positive. The one-bond formulas give \(g_H(S_1)=N/d\), \(g_H(S_1\triangle xy)=N'/d\), \(g_H(S_2)=N_2/d\), and first-colour odd probabilities \(p=tb/N\), \(q=tb'/N'\). Define the unhalved squared Hellinger distance
\[
 h_1^2=(\sqrt p-\sqrt q)^2+
                  (\sqrt{1-p}-\sqrt{1-q})^2 .
\]
The common second-colour kernel has affinity one. Direct multiplication therefore gives
\[
 \sqrt{NN'}\,h_1^2
 =2\{\sqrt{NN'}-\sqrt{aa'}-t\sqrt{bb'}\}
 =:2{\cal F}.
 \tag{JPA9}
\]
Cauchy–Schwarz makes \({\cal F}\ge0\). Combining JPA8 and JPA9 proves the exact **marked original-law node contribution**
\[
 \boxed{
 P[\mathbf u,\omega]\sqrt{a_k}\,h_1^2
 ={2w_aw_bw_xw_y\sqrt{b_0}\over V^2}
       {{\cal R}_\omega N_2\over d^2}\,
       {\cal F}.
 }
 \tag{JPA10}
\]
Equivalently \({\cal R}_\omega/d^2=
T_\omega{\cal Z}_0(D)^2/{\cal Z}_0(G)^2\), so the right side is
\[
 {2w_aw_bw_xw_y\sqrt{b_0}\,T_\omega{\cal Z}_0(D)^2
       \over V^2{\cal Z}_0(G)^2}
 N_2\{\sqrt{NN'}-\sqrt{aa'}-t\sqrt{bb'}\}.
 \tag{JPA10a}
\]
This checks all G/H/D partition normalizations directly. The true original target weight is \(w_xw_y\sqrt{G_G(x,y)}\) at this affinity stage; it is not replaced by \(w_xw_y\), by a current-domain covariance, or by the weight appropriate to a linear TV sum.

The first-colour source denominator has disappeared from the **whole joint marked-prefix contribution**. This statement differs from claiming that \(h_1^2\), the likelihood \(a_k\), or their conditionally normalized costs lack source denominators. It also does not yet improve a summed budget.

For comparison, the true original linear variation \(J=r|q-p|\), with \(r=N'/N\), is \(t|ab'-ba'|/N^2\). Multiplying its cylinder by the original first source factor cancels only one N and leaves \(N_2/N\), precisely NC14's residual ratio. JPA10 uses affinity and must not be read as a linear bound for J or the transverse excess U.

The exact rationalized form is
\[
 {\cal F}
 ={t(\sqrt{ab'}-\sqrt{ba'})^2
       \over\sqrt{NN'}+\sqrt{aa'}+t\sqrt{bb'}}.
 \tag{JPA11}
\]
Indeed \(NN'-(\sqrt{aa'}+t\sqrt{bb'})^2
=t(\sqrt{ab'}-\sqrt{ba'})^2\). If \(ab'=ba'\), then \({\cal F}=0\). This includes the target-independent child kernel, not just zero ordinary drop.

A retained nonseparating bridge has a,b and a',b' on the same forced branch, so JPA9–10 give zero by direct evaluation. If deletion would separate the targets, no child is observed and this is a terminal node excluded from the sum. If x=y, then N'=N and \({\cal F}=0\). Targets in a component different from the query component multiply a',b' by the same target factor and also give zero. These cases do not require division by an impossible source polynomial.

## 4. Component factorization and finite stopped sums

Suppose x,y and e lie in the same queried component \({\mathscr C}\) of H. Let \(D_{\mathscr C}={\mathscr C}-e\). Write \(a_{\mathscr C},b_{\mathscr C},a'_{\mathscr C},b'_{\mathscr C},A_{\mathscr C},B_{\mathscr C}\) for the corresponding local correlations. All other components are unchanged by this query and target toggle. With
\[
 u_j=\prod_{{\mathscr K}\ne{\mathscr C}}
          g_{H|{\mathscr K}}(S_j\cap{\mathscr K})\in(0,1],
\]
factorization gives \(a=u_1a_{\mathscr C}\), \(b=u_1b_{\mathscr C}\), and the same u₁ factor in a',b'; A,B have factor u₂. Therefore
\[
 {\cal F}=u_1{\cal F}_{\mathscr C},\qquad
 N_2=u_2N_{2,{\mathscr C}}.
 \tag{JPA12}
\]
The external factor \(u_1u_2\) is retained with the original prefix weight; no global source is substituted for SFN's component-local source. A query whose targets are elsewhere contributes zero as already stated.

For a predictable mask \(m_k(\mathbf u,\omega)\in[0,1]\) at legal live nodes, and a deterministic n, define
\[
 {\cal H}_{m,n}^{\sigma}
 =E_P\sum_{k<\sigma\wedge n}m_k\sqrt{a_k}\,h_{1,k}^2 .
\]
Summing JPA10 on the very same marked nodes gives
\[
 \boxed{
 {\cal H}_{m,n}^{\sigma}
 ={2\over V^2}
 \sum_{\mathbf u}w_aw_bw_xw_y\sqrt{G_G(x,y)}
 \sum_{\substack{\omega\ {\rm legal}\\|\omega|<n,\ |\omega|<\sigma}}
 m(\mathbf u,\omega)\,
 {{\cal R}_\omega N_2\over d^2}{\cal F}.
 }
 \tag{JPA13}
\]
On a finite graph this is a finite identity and the horizon can be removed because the policy consumes a distinct edge at each query. A mask can include complements of earlier paid sectors. It is not permitted to select an unread answer, a future successful continuation, or an off-tree source state.

For the unmasked stopped process, AF's exact chain rule supplies
\[
 {\cal H}_{1,n}^{\sigma}
 =2\{E_P\sqrt{a_0}-E_P\sqrt{a_{\sigma\wedge n}}\}
 \le2E_P\sqrt{a_0}\le2\sqrt c.
 \tag{JPA14}
\]
For clarity this is the weighted affinity chain, not a bound for a sum of local TV increments. In a finite model it follows by conditioning once on the common child kernel, whose affinity is \(1-h_1^2/2\), and telescoping. This credited chain rule proves finiteness of JPA13; it does not make its right side small with δ.

## 5. The auxiliary source-target feasibility bias that SFN discards

The following representation explains which joint dependence a coarse SFN application loses. It concerns a nonbridge and targets in its queried component. Use local notation from Section 4 on the connected finite graph \(D_{\mathscr C}\). Put
\[
 \gamma=g_{D_{\mathscr C}}(uv),\quad
 g=g_{D_{\mathscr C}}(xy),\quad
 h=g_{D_{\mathscr C}}(uv\triangle xy),\quad
 C=h-\gamma g\ge0.
\]
Let \(\mathbb P^{uv\triangle xy,0}_{D_{\mathscr C}}\) be the **auxiliary** two-current law used by SFN2. For its total current, \(F_L\) denotes feasibility of an even source L in every positive-support component, including isolated vertices. Set \(S=S_1\cap{\mathscr C}\) and \(E=F_{uv}^{\,c}\).

SFN2–3 give, with their exact labelled-colour count and arbitrary overlapping marks,
\[
 h\mathbb P(E)=C,\qquad
 a_{\mathscr C}b'_{\mathscr C}
       -b_{\mathscr C}a'_{\mathscr C}
 =hE[1_{F_S}-1_{F_{S\triangle uv}}].
 \tag{JPA15}
\]
On \(F_{uv}\) the two feasibility indicators agree. On E they cannot both equal one: simultaneous feasibility would imply feasibility of their symmetric difference uv. Thus, when C>0, define
\[
 \vartheta_+=\mathbb P(F_S\mid E),\qquad
 \vartheta_-=\mathbb P(F_{S\triangle uv}\mid E),
 \quad
 0\le\vartheta_\pm,\quad
 \vartheta_++\vartheta_-\le1.
\]
Then the exact signed minor is
\[
 a_{\mathscr C}b'_{\mathscr C}
       -b_{\mathscr C}a'_{\mathscr C}
 =C(\vartheta_+-\vartheta_-).
 \tag{JPA16}
\]
If C=0, the minor is zero by SFN1 and the affinity contribution is zero; no conditional probability on a null event is assigned.

Combining this identity with JPA11, where all local correlations are strictly positive, yields
\[
 {\cal F}_{\mathscr C}
 ={tC^2(\vartheta_+-\vartheta_-)^2
   \over
   (\sqrt{a_{\mathscr C}b'_{\mathscr C}}
        +\sqrt{b_{\mathscr C}a'_{\mathscr C}})^2
   (\sqrt{N_{\mathscr C}N'_{\mathscr C}}
        +\sqrt{a_{\mathscr C}a'_{\mathscr C}}
        +t\sqrt{b_{\mathscr C}b'_{\mathscr C}})}.
 \tag{JPA17}
\]
In particular it retains the **difference** of two disjoint source-feasibility alternatives, not merely their total possible mass. SFN8 bounds its absolute minor by C, using only \(|\vartheta_+-\vartheta_-|\le1\). JPA17 is a description of the extra dependence, not a proof that its annealed value is small.

Two harmless pointwise bounds are
\[
 0\le{\cal F}_{\mathscr C}
 \le\min\{\sqrt{N_{\mathscr C}N'_{\mathscr C}},
                \sqrt{tC|\vartheta_+-\vartheta_-|}\}.
 \tag{JPA18}
\]
For the second, use \(\sqrt{x^2+y^2}-x\le y\) with
\(x=\sqrt{a_{\mathscr C}a'_{\mathscr C}}
+t\sqrt{b_{\mathscr C}b'_{\mathscr C}}\) and
\(y=\sqrt t|\sqrt{a_{\mathscr C}b'_{\mathscr C}}
-\sqrt{b_{\mathscr C}a'_{\mathscr C}}|\), followed by
\((\sqrt v-\sqrt u)^2\le|v-u|\).
They do not constitute a summed payment.

This auxiliary law is separately rebuilt on each actual deleted component. It is not the conditional law of the original two NS currents and cannot replace P, Q or μ. In the critical state the polynomial identity and the nonnegative finite-correlation inequalities pass by fixed-source limits; defining infinite auxiliary connectivity probabilities is unnecessary for JPA10–14. JPA15–17 are claimed directly as finite-current event identities, with their limiting spin-polynomial consequences available without a new global-current construction.

## 6. What is still unpaid; relation to SFN, IF and NC/NCS

The ordinary deletion budget remains
\[
 {1\over V}E_\mu\sum_{k<\tau}
       \{V_{H_k}(w)-V_{H_k-e_k}(w)\}=l\le\delta.
 \tag{JPA19}
\]
SFN gives \(s_k^2J_{xy,k}\le\Delta_{xy,k}\) for the actual component-local source. IF22–23 normalize this weighted information-cost measure to a probability, obtaining an exact inverse-weight expectation. That identity has not itself bounded the expectation under the cost-biased history law. Initial inverse moments under IF's ν do not supply this missing later estimate.

NC establishes a genuine stopped likelihood compensation and event bound; NCS shows why its scalar cutoff composition fails for nonnegative compensator thresholds on the same H family. JPA13 does not invoke that capped prior, any deterministic source threshold κ, or a replacement of later source variables by initial source variables. Nevertheless it is not an automatic cure. The exact unsigned node sum on its right is still the same actual affinity cost.

To obtain a new payment one would need an estimate for that **joint marked-prefix amplitude sum**, or for a genuinely smaller explicitly identified sector, in terms of l, δ or a vanishing original spatial quantity. For example an asserted bound
\[
 \sum_{\mathbf u}w_aw_bw_xw_y\sqrt{G_G(x,y)}
 \sum_{\omega\ {\rm counted}}
 {{\cal R}_\omega N_2\over d^2}{\cal F}
 \le \tfrac12 C V^2 l
 \tag{JPA20}
\]
would pay the unmasked affinity by Cl. This displayed inequality is a precise missing estimate, **not a theorem or a renamed proved bound**. With a general small-error right side it states the corresponding missing estimate; merely restating JPA13 does not establish it.

Taking the supremum of the conditional feasibility bias, bounding individual source inverses before summing, or treating \({\cal R}_\omega\) as a probability reintroduces the unpaid normalizer/history account. In particular a Cauchy–Schwarz argument involving a sum of square-root ordinary drops requires a separately bounded reference exposure or lifetime; no such bound follows from JPA19 alone. A finite expected number of queries is not assumed.

JPA17 is useful for identifying what a further current-geometric lemma would have to retain: feasibility asymmetry conditional on a query/target connection failure, at the actual residual source and actual record weight. Whether this asymmetry is controlled on a new nonempty retained critical subclass remains open. This note supplies no critical counterexample and no source/target-separation lemma. Its finite identities hold independently of an H envelope; any later invocation of AF/RA's positive same-H lower requirement must retain that exact family's quantifiers.

## 7. Critical finite prefixes, fixed-R Gaussian mixing and horizons

Now take the prescribed critical nearest-neighbour cubic free state, its fixed microscopic t, one fixed ambient-compatible NS order, and the full \(w_R(z)=e^{-|z|_2^2/(2R^2)}\) at a fixed real \(R\ge1\). The initial variance and all mark priors are the original ones. The NS/KS/N/AF construction supplies proper P and Q on the common stopped tree, and both actual experiments terminate at an almost surely finite nominal prefix. No claim about the new auxiliary Bernoulli reference of NC is needed here.

For a fixed finite physical tuple and fixed finite feasible prefix, there are finitely many deleted edges and residual source sites. Its correlations are limits of genuine free outer boxes. Every required source connection or target connection has a finite path witness when it exists; a nonbridge has a finite alternate-path witness. A disconnected target pair cannot become connected in a subgraph. These observations make the finite support, the required forced-bridge choices, the original deterministic policy and the normal/pre-separation T decisions eventually stable along boxes containing the witnesses. The source correlations at legal live nodes have positive limits.

JPA7 is a finite product of these limiting edge-deleted vacuum correlations. Thus JPA8, JPA9 and JPA10 pass prefix by prefix directly, with no infinite partition function and no summation over the whole infinite current. There are finitely many possible answer prefixes at each fixed depth for fixed marks. Source factorization across the actual disconnected free graph remains valid, so JPA12 retains its component-local meaning. Additional stops \(\sigma\) and predictable masks are then applied to these actual limiting prefix quantities. No convergence of a discontinuous threshold indicator from outer boxes is asserted; one may first pass the unmasked common tree and then keep its prescribed critical-state prefix subset.

To restore the full Gaussian at fixed R, first restrict its physical marks to a finite set and then exhaust that set. The original source is summable, \(V_R>0\), and all initial correlations are at most one. For fixed horizon n, an explicit tail domination can be checked on the mark space: the sum of \(\sqrt{P[\mathbf u,\omega]Q[\mathbf u,\omega]}\) over all nodes at a padded level and marks in a set A is at most \(\sqrt{P_0(A)Q_0(A)}\), by Cauchy–Schwarz. Since \(h_1^2\le2\), the contribution from A to the first n levels is at most
\[
 2n\sqrt c\,\sqrt{P_0(A)Q_0(A)}.
\]
For mark tails these initial probabilities go to zero under Gaussian summability. The same bound is uniform along large free boxes because their variances stay bounded below by the fixed nonzero source contribution, their c lies in [1,3], and their initial four-mark masses are bounded by constants times \(w_aw_bw_xw_y\). This justifies the fixed-horizon Gaussian limit of the affinity sum, rather than relying on an unbounded occupation dominated-convergence assertion.

For arbitrary already constructed infinite-state nodes, JPA13 is also directly a nonnegative sum and follows by Tonelli. Increase n only afterward. AF's proper stopped likelihood has \(E_Pa_{\sigma\wedge n}=c\); its square roots have the uniform tail bound
\[
 E_P[\sqrt{a_{\sigma\wedge n}};\sqrt{a_{\sigma\wedge n}}>K]
 \le c/K .
\]
The almost surely finite stop and this square-root uniform integrability yield the same full affinity telescope. Alternatively, monotone convergence and the finite-horizon upper bound \(2\sqrt c\) already establish finiteness of every masked sum. Neither argument asserts finite expected lifetime or interchanges infinite horizon with free-box convergence.

Thus the exact joint-prefix formula holds for the actual complete fixed-R Gaussian experiment at every real R. Varying R does not by itself make it small. No all-scale exponent, pure-power normalization, unique field limit, OS reconstruction or Möbius/SCT covariance has been proved.

## 8. Source reading and execution record

The separate source ledger binds exact identities and actual scopes. For this continuation SFN's full 206-LF main was freshly read; its complete 117-LF review had been freshly read in the immediately preceding NC audit and is reused without a new review vote. The BP report was freshly read in full in a dedicated display after an aggregate output was truncated. Its relevant source-history item is IF v2; both that complete 281-LF main and complete 149-LF review were fetched by exact blob from the 7f26c865 pinned tree and read fully before the present derivation. PB's spatial-plane manuscript and BQ's quotient manuscript were not fetched or adopted: the BP report's uses of them are frontier context, not premises here.

The actual NS/N/AF law, proper common stopping and source passage retain the preceding full/bounded reading scopes documented in the NC review. NC main, ledger and NCS supplement had just received my complete nonauthor review; that review is not an independent review of the present successor, which I authored. The initial identity cancellation follows directly from the exact current parity expansion, with every cosh factor accounted for in Section 1. No new primary-paper theorem is imported by this algebra.

No mathematical program, symbolic computation package, simulation, graph enumeration or checker was run. Programs only read/copy immutable source text, verify hashes/tree membership and write this new scratch candidate and ledger. Copying the IF source texts through a patch initially added one final LF; that LF was removed after exact blob verification, before use as an exact cached source. This was a text-copy correction, not an edit to any source repository.

This manuscript is an author-frozen candidate for a separate full nonauthor review. It must not be reported as a new O(δ) history payment merely because a denominator cancels in its raw prefix expression.

