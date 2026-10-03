# Optimal positive cut allocation, exact first order, and conditional tail control

Research date: 2026-10-04. Read baseline: `8f945715910d29656dbd33a5b10218582fdba9b7`. The harmonic-cut expansion is one instance of a more general cut-allocation identity. The new version permits a rule based on the reconstructed CONNECTED support. Choosing only minimum cuts maximizes every finite-order truncation simultaneously. Its first term has an explicit bridge-tree formula without voltage or access-resistance loss. It remains a finite comparator; a critical positive lower expectation is not established.

## 1. A general cut rule and its surgery convention

Condition on any finite forced-edge base B, including all source labels. Every other edge is independently open with probability p_e in [0,1). Remove zero-probability optional edges. Contract EVERY component of B, retaining distinct parallel optional edges. Let A,D be the terminal cores. A=D is accounted for separately by theta_0; otherwise let theta_B be their conditional connection probability.

For every connected support Omega with A!=D, let Cuts(Omega) be its terminal BONDS: nonempty sets of occupied optional edges whose deletion splits the marked component into exactly two connected sides, one containing A and the other D. Unrelated components are left unchanged. Choose ANY probability kernel kappa_Omega on these bonds. The rule may use the complete support and the frozen base.

For a disconnected realization omega with marked components S,T, define

\[
 W_m^\kappa(\omega)=
 \sum_{\substack{\varnothing\ne F\subset E(S,T)\\|F|\le m}}
 \kappa_{\omega+F}(F)\prod_{e\in F}\frac{p_e}{1-p_e}.
 \tag{1}
\]

The rule is evaluated on the RECONSTRUCTED connected support omega+F, not independently chosen after looking only at omega. A proposed F is assigned zero if it is not among that connected support's chosen cuts. The interface contains only absent optional edges. This convention makes a support-dependent policy legitimate.

A connected support and a selected bond F have a unique disconnected preimage obtained by removing F. Conversely omega,F reconstruct that same support. Their product-probability ratio is the odds product in (1). Therefore

\[
 \boxed{E[1_{\rm dis}W_m^\kappa]
 =E[1_{\rm conn,\ A\ne D}\,
       \kappa_\Omega\{|F|\le m\}].}
 \tag{2}
\]

The full sum over all orders equals theta-theta_0. The harmonic rule chooses a uniform voltage threshold and its cut; it is a special case. In particular the fixed-resistance requirement in the previous proof can be relaxed if a new resistance rule is ALWAYS recomputed on omega+F as prescribed above. Treating a disconnected-state choice as though it had the same normalization on all reconstructions is not covered.

## 2. The simultaneously optimal finite-order policy

For a connected marked support define lambda(Omega) as the minimum number of OPTIONAL edges needed to disconnect A,D in the contracted graph. A minimum cut has two connected sides: if a side had a component not containing its own terminal, moving that component to the other side would strictly decrease the cut, since the original marked component is connected. Thus every minimum cut is among the bonds allowed above.

Choose kappa_star supported on the minimum cuts. For every m and every connected support,

\[
 \kappa_\Omega\{|F|\le m\}
 \le1_{\{\lambda(\Omega)\le m\}}
 =\kappa^*_\Omega\{|F|\le m\}.
\]

Consequently one policy simultaneously maximizes ALL truncations within the class of normalized terminal-bond allocations:

\[
 \boxed{E[1_{\rm dis}W_m^*]
 =P(A\ne D,\ 1\le\lambda(\Omega)\le m)
 \ge E[1_{\rm dis}W_m^\kappa].}
 \tag{3}
\]

The word optimal refers to this precisely defined class, not to all conceivable Ising inequalities. The omitted mass has an exact meaning,

\[
 \boxed{r_m=P(A\ne D,\lambda(\Omega)\ge m+1),\qquad
 \theta=\theta_0+(1-\theta)c_m^*+r_m,}
 \tag{4}
\]

where c_m^*=E[W_m^*|disconnection] when theta<1. Thus r_m is the mass of configurations with at least m+1 edge-disjoint optional connections, NOT a Taylor remainder. The unnormalized identity (2) remains valid when theta=1.

The maximum-flow characterization can be derived by integer augmenting paths: put capacity one on each undirected optional edge after forced contraction. Residual augmentation terminates at an integer flow; its reachable set gives a cut of the same capacity, and cancellation and path decomposition give that many edge-disjoint terminal paths. This supplies the min-cut/path-count equivalence used in the next section. Forced edges do not consume capacities; contracting only the terminal forced components would be incorrect.

## 3. First order: bridge-tree access, with no electrical resistance penalty

Whenever lambda=1, the minimum cuts are exactly the optional bridges separating the terminal cores. Fix positive weights a_e on optional edges and choose such a bridge with probability a_e divided by the sum over all separating bridges. For minimum cut order bigger than one, any fixed probability distribution on the minimum cuts completes the rule (the checker uses weights prod_(e in F) a_e).

For a disconnected pair S,T and one inserted edge e=ij, i in S,j in T, let b_S(A,i) be the sum of a_f over bridges of the separate occupied S which disconnect A from i after forced contraction; define b_T(j,D) similarly. All bridges separating the terminals in the joined graph consist EXACTLY of e and these two access lists. Hence

\[
 \boxed{W_1^*(\omega)=
 \sum_{e=ij\in E(S,T)}\frac{p_e}{1-p_e}
 \frac{a_e}{a_e+b_S(A,i)+b_T(j,D)}.}
 \tag{5}
\]

Its unnormalized expectation is the probability of a connected support having at least one optional terminal bridge. The bridge-block trees of S,T compute all access counts without a Dirichlet solve. At unit weights, b_S,b_T are integer distances in these trees, not optional-path length or effective resistance.

Taking a_e=r_e in the previous electrical metric gives pointwise domination of its single-edge term: a unit current must cross every access bridge, so R_S>=b_S and R_T>=b_T. Therefore the new denominator in (5) is no larger than the old R_S+r_e+R_T. Cyclic access regions contribute NOTHING to b unless they contain genuine terminal-separating bridges. The entire old first-order resistance loss can thus disappear.

This is exact whenever EVERY connected realization has a terminal bridge, for example an arbitrary network followed by one indispensable optional tail edge. The network before that edge can have arbitrarily many cycles. A harmonic voltage allocation need not be exact at first order in this situation.

## 4. A family where harmonic first order vanishes but optimized first order stays positive

Take L layers in series, each a bundle of n parallel optional edges, followed by one optional tail edge. Let every edge have the same probability p in (0,1), all auxiliary resistances one, and put q=1-p. Its connection probability is

\[
 \theta_L=p(1-q^n)^L.
 \tag{6}
\]

Every connected configuration contains the tail bridge. Thus the new first-order mass is EXACTLY theta_L. Let K_i be the number of open edges in bundle i. On connection,

\[
 R_{eff}=1+\sum_{i=1}^L K_i^{-1},\qquad
 \sum_{\rm separating\ bridges}r_e=1+\#\{i:K_i=1\}.
\]

On the event every K_i>=2, the harmonic first-order fraction is at most n/(L+n); elsewhere it is at most one. A union bound therefore gives

\[
 \boxed{H_{1,L}\le p\left[Lnpq^{n-1}+\frac n{L+n}\right].}
 \tag{7}
\]

Choose n=ceil(c log L) with c>2/(-log q). Then theta_L->p but H_(1,L)->0. The optimized conditional contact is theta_L/(1-theta_L)->p/(1-p), whereas the harmonic conditional contact tends to zero. This is a genuine asymptotic difference, not merely a constant improvement.

This quotient has a bounded-degree planar lattice realization with an admissible forced parity base. Replace each bundled vertex by a rectangular cycle with two vertical rails of n vertices; successive cycles have n optional rungs between facing rails, and add the terminal tail. The forced cycles are disjoint and even, so they can be the first current's parity set with repeated endpoint sources; the second parity set can be empty. Every microscopic vertex has degree at most three. It is a finite subgraph of Z^2 and hence of Z^3. Only the displayed boundary cycle edges and inter-cycle rungs are retained. Taking finite positive couplings makes this frozen base have positive probability. Its probability under a FULL broad source mixture has not been bounded below. This example does not establish the corresponding degeneration for the prescribed critical model.

## 5. Rigorous tail certificates, conditional on the frozen base

The additional published input is the BK inequality for increasing events in a Bernoulli product measure. See van den Berg--Kesten (1985), and the statement as Theorem 1.1 in van den Berg--Gandolfi, arXiv:1203.3665v1. The latter also states more general variants; only the ordinary PRODUCT inequality is used here. It is not applied to the random-current or source mixture itself.

After forced contraction, lambda>=m+1 means disjoint occurrence of m+1 terminal-connection events on the optional edge coordinates. Repeated BK therefore gives

\[
 \boxed{P(\lambda\ge m+1\mid B)\le\theta_B^{m+1}.}
 \tag{8}
\]

For a random base,

\[
 \boxed{r_m\le\eta_m:=E[1_{\{A\ne D\}}\theta_B^{m+1}].}
 \tag{9}
\]

This moment equals the probability that m+1 independent decoration experiments, SHARING the same base, all connect. It is a valid tail certificate and is not the power of the globally averaged meeting probability.

Equations (4) and (9) give a two-sided finite interval,

\[
 \frac{\theta_0+c_m^*}{1+c_m^*}\le\theta
 \le\min\left(1,\frac{\theta_0+c_m^*+\eta_m}{1+c_m^*}\right).
 \tag{10}
\]

If an additional uniform conditional estimate theta_B<=u<1 holds whenever A!=D, then eta_m<=u^m(theta-theta_0), and hence

\[
 \boxed{\theta\le
 \frac{c_m^*+(1-u^m)\theta_0}{1+c_m^*-u^m}.}
 \tag{11}
\]

For an individual finite base, isolating a terminal forced core gives one valid u_B=1-prod_(e incident to that core)(1-p_e)<1. Large contracted cores can make it approach one. No size-uniform u for the actual critical parity law is proved.

The conditional qualification is essential even after the correct Ising source average. For one homogeneous square with tanh K=1/3 and all source weights one, exact enumeration gives delta_0=503/800 and the physical two-optional-path sector r_(1,0)=99/102400. For n independent copies with the source summed over them, V=nV_0 and D_4=nD_(4,0), so delta=delta_0/n. The physical meeting and high-cut events require both source pairs to lie in the same copy, hence r_1=r_(1,0)/n. At n=409,

\[
 r_1=\frac{99}{41881600}
 >\left(\frac{503}{327200}\right)^2=\delta^2.
 \tag{12}
\]

Thus replacing the right side of (9) by delta^(m+1) is false even for a complete nonnegative-source Ising mixture with fixed finite couplings and bounded degree. This does not contradict the conditional BK theorem or refute a special critical connected-lattice estimate.

## 6. Physical source application and an improved comparator

In the physical two-sourced-current mixture of the companion `parity-core-source-comparison.md`, theta=delta, theta_0=theta_odd and p_e=tanh^2 K_e. The disconnected law retains endpoints, complete parity sets and internal support. Its set marginal is the earlier accepted source-packing law, but it must NOT be used without these retained marks to evaluate (5).

The new source-pairing theorem gives theta_odd>=2delta/3. Thus every optimized finite contact truncation satisfies

\[
 \boxed{\delta\ge\frac{3c_m^*}{1+3c_m^*}.}
 \tag{13}
\]

The optimality statement (3) means the same m retains at least the harmonic contribution before applying this sharper rearrangement. A lower bound c_m^*>=c>0 for one fixed m would give a positive critical defect. Alternatively theta_odd>=c alone would suffice. Neither is established in this batch. Tail certificates quantify truncation but do not supply missing positive contact.

A finite illustration uses a cubic Bernoulli cell with empty base, opposite corners, and p=1/9. The OLD harmonic expansion has positive orders through six. The minimum-cut expansion is exact through order THREE because either terminal has degree three. In common denominator 282429536481, its order masses are 2309016960, 4731312, and 1457, summing to the exact connection numerator 2313749729. This is a frozen Bernoulli calculation, not the entire physical Ising source mixture. In particular the source-only factor three in (13) must not be applied to this conditional example.

## Verification and scope

The checker independently enumerates connected cuts by vertex partitions and disconnected preimages by edge insertion. An integer augmenting-path calculation separately verifies every minimum cut. Rational harmonic solves check domination of the old allocation; explicit access-bridge enumeration checks (5). Nine physical models compare source-parity mixtures, total-current classes and direct spin cumulants, including the companion two-thirds bound and (13).

All arithmetic is exact. The BK theorem is a cited primary input, not certified by checking its finite instances. The general cut-policy identity and optimization are proved above; a critical infinite-volume or non-Gaussian result is not extrapolated from these tests. The missing parity/contact lower bound, pure-power normalization, unique complete spin-field limit and special conformal covariance are retained. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
