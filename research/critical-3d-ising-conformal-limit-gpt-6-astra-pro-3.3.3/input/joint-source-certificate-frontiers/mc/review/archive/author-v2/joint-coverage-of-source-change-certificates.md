# Joint coverage of source-change certificates in the original query law

Author version MC-v2. Unit Ising 3.3.3. This is a finite-law refinement of peer334 SC's parity-decoration construction, followed by a direct application of RSO/CS. It neither changes the original proper-Q prior or policy nor closes the original non-Gaussian conformal-limit problem. The author is the old RM author and CS reviewer; those ancestor roles generate no new review vote. Root supplied the research question and coordination, not the proof below.

The new point is to retain the overlap of several certificate events. For a source-forcing anchor, their union is itself a valid connection certificate. For a general increasing union event, one must retain the anchor event in the insertion identity; the union probability alone is not a transferable constant. A homogeneous finite nearest-neighbor theta subgraph below strictly demonstrates this distinction.

## 1. Finite currents and the exact auxiliary event

Let B=(V,E) be a finite graph with finite J_e>0, t_e=tanh J_e in (0,1). Zero-coupling edges can first be omitted. All source sets below are physical sets modulo two, so coincident formal marks are retained by symmetric difference. Write

\[
z_B(C)=\sum_{\xi\subset E:\,\partial\xi=C}\prod_{e\in\xi}t_e,
\qquad g_B(C)=z_B(C)/z_B(\varnothing).
\tag{MC1}
\]

Assume L,A are feasible. Under the actual independent two-current law with sources (L,A), let xi_1,xi_2 be the odd-edge sets. They have independent normalized weights from MC1. Conditional on these parities, the positive union support has the following exact representation, already used by SC7:

\[
\Omega=\xi_1\cup\xi_2\cup\omega,
\qquad \omega_e\text{ independent Bernoulli}(t_e^2).
\tag{MC2}
\]

Indeed, an odd count forces support; if both counts are even, the probability that both are zero is sech squared J_e=1-t_e squared. On already forced edges one may add fresh unused Bernoulli variables. Thus MC2 is an auxiliary representation of the actual uncolored union; it does not identify omega with a current color, or with any prequery observable. Put eta=xi_2 union omega. In particular eta is not asserted to be the full positive support of the second integer current.

For any deterministic finite edge set H, write tau_H=product over H of t_e and E_H={H subset eta}. Flipping xi_2 on H gives the exact positive identity

\[
\mathbb P_A(E_H)=\tau_H\frac{g_B(A\mathbin\triangle\partial H)}{g_B(A)}.
\tag{MC3}
\]

Here P_A concerns xi_2 and omega; xi_1 is independent and integrates to one. For a fixed xi with boundary A, the numerator weight of E_H is t^xi times the product of t_e squared over H minus xi. This equals tau_H times t to the power xi symmetric-difference H, edge by edge. Summation proves MC3 without an inequality or an assumption of stochastic order. Both source partitions here are positive: toggling any feasible xi on H gives a feasible parity for the numerator.

Let D be another source and Gamma have boundary A triangle D. Then D is feasible by parity toggling and

\[
\kappa_\Gamma=\mathbb P_A(E_\Gamma)
=\tau_\Gamma g_B(D)/g_B(A)\le1.
\tag{MC4}
\]

There is also an exact insertion identity, stronger than retaining only SC's lower bound. For any bounded function Phi of the uncolored support,

\[
\mathbb E^{L,A}[\Phi(\Omega)1_{E_\Gamma}]
=\kappa_\Gamma\,\mathbb E^{L,D}[\Phi(\Omega\cup\Gamma)].
\tag{MC5}
\]

To prove it, start with the D parity xi_2. Toggle it on Gamma. Outside Gamma leave omega unchanged. On an edge of Gamma where the old xi_2 equals one, set the new omega to one; where the old xi_2 equals zero, resample the new omega as Bernoulli(t_e squared). The resulting union is exactly the old Omega union Gamma. The image law is the A law restricted to E_Gamma, divided by its mass MC4: for old parity zero the new odd weight gives the factor t_e, and for old parity one the new even weight times its required decoration gives t_e squared, again the factor t_e relative to the old weight. The discarded old decorations on Gamma have total mass one. First parity and all exterior variables retain their original distributions. This verifies the full push-forward, not only its normalization.

When Phi is nonnegative and increasing, MC5 gives SC6. Nothing here compares separately colored observations, integer counts, decreasing auxiliary filters or a changed future query event.

## 2. Joint coverage and a two-certificate improvement

Choose a finite family F of edge sets Gamma, each with boundary A triangle D, before sampling the unread currents. Its legitimate joint coverage coefficient is

\[
K_{A,D}(F)=\mathbb P_A\!\left(\bigcup_{\Gamma\in F}E_\Gamma\right)\in[0,1].
\tag{MC6}
\]

In particular K is at least every kappa_Gamma. This is an actual event probability, not a sum with unaccounted image multiplicity. An exact finite evaluation, with H_J the edge union of the certificates in a nonempty subfamily J, is

\[
K_{A,D}(F)=\frac1{g_B(A)}
\sum_{\varnothing\ne J\subset F}(-1)^{|J|+1}
\tau_{H_J}g_B(A\mathbin\triangle\partial H_J).
\tag{MC7}
\]

The intrinsic definition MC6 is positive even though its inclusion-exclusion evaluation has signs. Intersections require the edge union H_J, not symmetric difference. Overlapping paths cannot be treated as independent. In particular for two certificates with overlap I, boundary H_{12}=boundary I; this boundary and the weight of the edge union must be retained in MC7.

If Gamma_1,Gamma_2 are edge-disjoint, then boundary H_{12} is empty. With r=g_B(D)/g_B(A), tau_i=tau_Gamma_i, MC3 yields

\[
K_{A,D}(\{\Gamma_1,\Gamma_2\})
=r(\tau_1+\tau_2)-\tau_1\tau_2.
\tag{MC8}
\]

The improvement over r tau_1 is precisely P_A(E_2 minus E_1), not an independent-probability guess. For disjoint nonempty certificates it is strictly positive on a finite positive-coupling graph: every edge of their even-degree union belongs to a cycle; choose a parity configuration of source A omitting an edge of Gamma_1 by toggling such a cycle if necessary, close its decoration, and open the missing decorations on Gamma_2. This has positive probability and belongs to E_2 minus E_1. The same argument interchanges the indices. Empty certificates give K=1 and need no such strictness assertion.

For m edge-disjoint certificates put P_plus=product(1+tau_i), P_minus=product(1-tau_i). Each odd-cardinality intersection has source numerator g_B(D) and each even-cardinality intersection has numerator g_B(A). Consequently

\[
K_{A,D}(F)=1-\tfrac12(P_++P_-)+\tfrac r2(P_+-P_-).
\tag{MC9}
\]

No independence of the E_i was used. When A differs from D, the bound K at most one also gives the source-ratio lower bound g_B(A)/g_B(D) at least tanh(sum_i arctanh tau_i). This is a consequence about partition/source ratios; it does not replace tau_Gamma by that tanh quantity in SC6 for an arbitrary increasing Phi.

For a general event one has a different, useful two-certificate bound. If 0<=Phi<=1 is increasing and p=E^{L,D}Phi, then MC5, the union indicator and the bound Phi<=1 give

\[
\mathbb E^{L,A}\Phi\ \ge\
\max\{r\tau_1p,\ r\tau_2p,\ r(\tau_1+\tau_2)p-\tau_1\tau_2\}.
\tag{MC10}
\]

Indeed the two positive terms insert Gamma_1 and Gamma_2, and the subtracted intersection is at most its exact probability tau_1 tau_2. This proof keeps the same anchor law for p. It does not multiply p by MC8, which would replace the subtracted term by tau_1 tau_2 p without justification.

One can retain a fully positive version of that correlation information. For a nonempty family of m>=1 disjoint certificates let N=sum_i 1_{E_i} under the anchor D law. An empty family has K=0 and requires no multiplicity formula. The insertion for Gamma_i leaves every other E_j unchanged and sets E_i to true. Splitting the target union indicator by its multiplicity therefore gives exactly

\[
\mathbb E^{L,A}[\Phi(\Omega)1_{\{N\ge1\}}]
=r\sum_i\tau_i\,
\mathbb E^{L,D}\!\left[
\frac{\Phi(\Omega\cup\Gamma_i)}{1+N-1_{E_i}}
\right].
\tag{MC11}
\]

N on the left belongs to the A law and on the right to the D law. The insertion construction proves their stated relation, so these are not identified samples. If all tau_i=tau, increasing Phi gives a lower bound r tau E_D[Phi F_m(N)], where F_m(0)=m and F_m(n)=(m+1)/(n+1) for 1<=n<=m. Thus F_m>=1 and the excess over the single-certificate bound is nonnegative; strict positivity requires additional conditions and is not asserted for m=1 or Phi identically zero. For m=2 this factor is 2-N/2. The joint expectation, rather than a fictitious independent certificate probability, is what remains for a general anchor event.

## 3. Source-forcing anchors and the actual proper-Q prefix

Suppose D={x,y} modulo two. On E_Gamma, xi_2 triangle Gamma has source D and is contained in eta. On a finite graph it supplies an x-to-y path. Alternatively suppose L triangle D={x,y}; then the two-color multigraph with support xi_1 union (xi_2 triangle Gamma) has total odd boundary {x,y}, so the component containing x also contains y. Common edges count twice in this parity statement, while their uncolored support is unchanged. These paths are contained in the actual represented union Omega. When x=y connection is interpreted as true. In either case all the certificates force connection and

\[
\mathbb P^{L,A}(x\leftrightarrow y)\ge K_{A,D}(F).
\tag{MC12}
\]

This also follows from MC5 when the anchor connection probability is one, but the direct event inclusion explains why an entire union of certificates works. No auxiliary eta event is added to the algorithm or its revealed record.

Now use exactly the SC/RSO/CS original proper-Q history. The initial four-mark density is w_a w_b w_x w_y g_G(ab triangle xy)/(c V squared); actual currents start with sources (ab triangle xy,empty), while the nominal boundaries are kept separately. At a valid prequery, target-retaining CP core B, let the projected nominal boundaries be A1,A2. The actual unread core law is (L,A)=(A1 triangle xy,A2). Set s=g_B(A1), q_1=g_B(L)/s, g_2=g_B(A2), and G_B=g_B(x,y). Feasibility and the original stopping contract are the same as in those sources.

The vacuum anchor D=empty has

\[
p_0=\mathbb P^{L,\varnothing}(x\leftrightarrow y)=G_B/q_1.
\tag{MC13}
\]

Take two prequery edge-disjoint A2-joins of weights tau_1,tau_2 when they are available. MC10 gives the same-law improved vacuum certificate

\[
B_0=\max\left\{
\frac{\tau_1p_0}{g_2},\frac{\tau_2p_0}{g_2},
\frac{(\tau_1+\tau_2)p_0}{g_2}-\tau_1\tau_2
\right\}\ \le\ \zeta,
\tag{MC14}
\]

where zeta is the actual unread-core conditional connection probability. The first two entries recover SC. For two equal-weight joins and the original flags giving p_0>=eta, the first and third entries supply

\[
\widehat B_0=
\max\{\eta\tau/g_2,\ 2\eta\tau/g_2-\tau^2\}.
\tag{MC15}
\]

More precisely define widehat B0 by MC14 with p0 replaced by eta; it is at most B0 on the flags and at most zeta. MC15 states its equal-weight expression, not an additional inequality about an undefined observable. Here eta=min(1,rho/(cM)) on the old flags Z=q_1/(c G_initial(x,y))<=M and G_B>=rho G_initial(x,y). Improvement is strict when eta/g_2>tau; no claim that a second disjoint shortest join exists at every history is made.

For the source-forcing anchors use D_t=xy and D_m=A1, with arbitrary finite prequery families F_t,F_m having boundaries A2 triangle D_t and A2 triangle D_m. Put K_t=K_{A2,D_t}(F_t) and K_m=K_{A2,D_m}(F_m). Each is bounded by zeta by MC12. Thus on the same flags a valid improved coefficient is

\[
\gamma_{\rm cov}=\max\{\widehat B_0,K_t,K_m\}\le\zeta.
\tag{MC16}
\]

For comparison with the old SC coefficient, require that one of the two vacuum joins is the formerly chosen Gamma0. If no disjoint extension of that join is supplied, retain SC's old single vacuum term in place of widehat B0. With this retention and forcing families containing the formerly chosen certificates, MC16 is at least the corresponding old SC coefficient. Families and joins are functions only of the known remaining graph, marks and projected sources at the prequery record. A deterministic enumeration/tie-breaking rule on finite edge sets suffices; no unread parity, decoration, response or future query is inspected to choose them.

The original RSO13 consequence is therefore, for its original prequery mask d in [0,1], homogeneous t and n>=0,

\[
\mathbb E_Q\sum_{k<T}w(z_k)d_k1_{\rm flags}
\gamma_{{\rm cov},k}\,1_{\{s_k<t^n\}}
\le \Delta\,\mathbb E_Q[M_w1_{\{U>n\}}].
\tag{MC17}
\]

On the sector gamma_cov>=epsilon one may divide by epsilon, exactly as in RSO. This is a direct application of the old occupation theorem after improving its conditional coefficient. It keeps Q, the policy, the two nominal boundaries, all prequery costs allowed by T and any original bounded prequery response weight. The answer that separates the targets is excluded precisely as in the old T contract; other permitted terminal answers are not silently dropped. The auxiliary certificate representation does not supply a new physical odd response or turn an unsigned source ratio into such a response.

## 4. What the improvement pays, and what it cannot pay alone

For every family, K is at most the sum of its single-certificate probabilities. If the certificates are edge-disjoint and their common boundary is nonempty, each vertex in that boundary is incident to at least one edge of every certificate. On an actual cubic subgraph this implies

\[
m\le6,\qquad K\le m\max_i\kappa_i\le6\max_i\kappa_i.
\tag{MC18}
\]

The corresponding insertion bound MC11 is at most m times the best single-certificate lower-bound expression when its increasing insertion is replaced by Phi itself. More concretely F_m<=m in the equal-weight case. If the common boundary is empty the empty join is available and there is no single-join loss to repair in this fashion. Thus edge-disjoint coverage by itself yields a real but bounded multiplicative improvement on this bounded-degree graph; it does not cancel CS13's exponential t to the minus n loss. This observation concerns this certificate comparison, not an upper bound on the true connection probability.

Arbitrarily many overlapping certificates have the exact representation MC6–7, with all overlap boundaries retained. Bounding their original-Q contribution more efficiently than the old root-size budget is an additional task. Neither RM's mass second moment nor CS's h0+v2 identity currently controls that overlap probability at the needed scale. In particular the six-certificate observation does not bound an overlapping family and is not an averaged critical counterexample.

## 5. Two exact finite checks, without a mathematical program

First take a cycle formed by two internally disjoint, source-free paths from x to y with equal path weight tau. Both actual currents are sourceless, and use the forcing anchor D=xy. Degree-two parity propagation gives G_B(x,y)=2 tau/(1+tau squared). The exact actual connection probability is G_B squared by ordinary switching. A single path gives 2 tau squared/(1+tau squared); the two-certificate bound is

\[
K=\frac{\tau^2(3-\tau^2)}{1+\tau^2},\qquad
G_B(x,y)^2-K=
\frac{\tau^2(1-\tau^2)^2}{(1+\tau^2)^2}>0.
\tag{MC19}
\]

The improvement over a single certificate is tau squared(1-tau squared)/(1+tau squared)>0. This is compatible with an original finite proper-Q initial mark value a=x,b=y, for which nominal A1=xy while the first actual source ab triangle xy is empty. That repeated-physical-mark case has positive weight in the unmodified original finite source sum provided w_x w_y>0, as for the original strictly positive Gaussian weights. No conclusion about its macroscopic average is drawn.

Second, general vacuum-anchor stochastic domination is false even on a finite nearest-neighbor subgraph. In the unit cube take u=000,v=111 and just these three length-three paths:

- 000,100,110,111;
- 000,010,011,111;
- 000,001,101,111.

Use the nine path edges and uniform finite J>0, with no other edges. Set tau=(tanh J) cubed, j=arctanh tau and z=tau squared. The two internal vertices of each path have no sources and degree two, so each color's parity is constant along that path, with odd/even weight ratio tau. If neither color is odd, the entire path is present in Omega with probability tau squared. Hence the vector of three full-path indicators is exactly the union-support vector of three parallel effective edges with couplings j. This is a parity-and-decoration reduction of this fixed finite model, not a change of the model being tested.

Let Phi be the increasing event that at least two of the three entire paths occur in the actual union support. Compare sources (empty,empty) with (empty,{u,v}). In the effective description the event that two specified effective edges are absent leaves one coupling j out of total coupling 3j. Its probabilities are cosh squared j/cosh squared 3j and sinh(2j)/sinh(6j), respectively. The probabilities that all three are absent are 1/cosh squared 3j and zero. Inclusion-exclusion therefore gives

\[
P_{00}(\Phi)=1-\frac{3\cosh^2j-2}{\cosh^2(3j)}
=\frac{2z(3+6z-z^2)}{(1+3z)^2},
\qquad
P_{0,uv}(\Phi)=1-\frac{3\sinh(2j)}{\sinh(6j)}
=\frac{16z}{(3+z)(1+3z)}.
\tag{MC20}
\]

In particular

\[
P_{00}(\Phi)-P_{0,uv}(\Phi)
=\frac{2z(1-z)^3}{(1+3z)^2(3+z)}>0
\quad(0<z<1).
\tag{MC21}
\]

All calculations here are the displayed finite parity reduction, elementary hyperbolic identities and hand polynomial algebra; no enumeration, numerical scan or mathematical program was run. The formulas cover all finite J>0 for this fixed subgraph. In particular replacing SC's coefficient by one through a supposed general ordering of union supports would be wrong. Nor is the bound K times p available in general: for A=uv,D=empty take the three path certificates. Every A parity has an odd path, so their coverage K is one, while MC21 contradicts E_A Phi>=K E_D Phi. The first-source law is identical in the two sides. This is not a counterexample to MC10–12, to source-forcing coverage or to an actual infinite-volume cubic-Q average. It also does not assert reachability of this entire comparison as a selected later NS history.

For clarity, all-zero-edge events nevertheless have the opposite ordering in this same example. For any finite edge set F, the current partition identity and ordinary ferromagnetic monotonicity give

\[
\frac{\mathbb P^{\varnothing,A}(\Omega\cap F=\varnothing)}
{\mathbb P^{\varnothing,\varnothing}(\Omega\cap F=\varnothing)}
=\frac{g_{B\setminus F}(A)}{g_B(A)}\le1.
\tag{MC22}
\]

The vacuum denominator is positive on a finite graph; the numerator may be zero. Thus these ordered avoidance probabilities do not determine the stochastic order that MC21 disproves. MC22 uses the old partition/GKS contract, not a new comparison theorem.

## 6. Measurability, limits and the original frontier

For a finite graph every formula above is exact, with arbitrary physical source collisions and any finite preselected certificate family. At an original query prefix, apply it conditionally to the exact SC core law. It is not enough that some edge-zero probabilities be ordered, and no stochastic order of random supports was used. The theta example shows why that distinction matters.

For the original critical application use precisely the existing SC/RSO current-limit domain: fixed feasible finite sources, fixed finite query prefixes and genuine CP core restrictions. For a fixed finite family, MC3 involves only finitely many parity/decoration coordinates and positive fixed-source normalizers. It passes through the old free-box limits. The current/parity coupling MC2 is the old countable-consistency representation. The source-forcing component argument on the limiting graph uses the same finite-component input already required by SC; a finite total odd boundary does not by itself exclude separate infinite components. Thus this manuscript supplies no new finiteness theorem for arbitrary nonhomogeneous deleted graphs. Increasing connection witnesses or the old complete-component passage are used in their actual supplied scope, not as an unjustified uniform finite-box statement.

MC5–11 can likewise be passed for bounded finite-edge support tests and then increasing connection witnesses using that old passage. Families are first fixed at each prequery record. A history-dependent finite choice is handled by its countable decomposition into the possible finite edge families; it is not produced by taking a minimizer after a weak limit. Finite-history inequalities then sum by the original nonnegative Tonelli/occupation argument, including the old stopping convention. Fixed-R full Gaussian source sums are restored in the old order, followed only by any explicitly supplied delta-collapse scale family. RM's delta_R=3-c_R and PCC/RSO's half-sized convention are not identified. No new collapse family, all-scale rate or source-prior reweighting is introduced.

The paid result is a positive joint-coverage identity, exact overlap corrections, a strict same-law improvement of selected finite-prefix certificates, and a strict finite obstruction to erasing the anchor-event correlation. What remains unpaid is a sufficiently strong original-Q estimate for the overlapping-coverage/bad-certificate histories and the original signed odd/native positive response. The original non-Gaussian conformal scaling-limit target remains open.
