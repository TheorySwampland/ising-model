# Rooted parity corridors and the local-cycle background

Research date: 2026-10-04. Pinned main: `c5f5a1bbdbbd72bb07e620e0f8ff601186905777`. Original obligation: O3, a nonzero fourth defect for the specified critical nearest-neighbour lattice and fixed smooth source, not merely another conditional thermal-stability theorem. This batch rechecks the same-source odd-union comparison, rules out an unrooted contact statistic on actual cubic graphs, and gives a source-rooted finite-energy certificate. The required critical abundance of those rooted connectors is NOT proved. No CJN coupling-monotonicity assumption is used or restored.

## 1. Model and the comparison that survives the source audit

Use a finite free zero-field pair-ferromagnetic graph with finite K_e>0 (zero edges can be omitted). Let t_e=tanh K_e. A current n has weight prod_e K_e^(n_e)/n_e! and source set partial n. Its odd-edge set eta has law proportional to prod_(e in eta)t_e on the affine class partial eta=A. Repeated endpoint marks stay present even when their parity sources cancel.

Fix a nonzero nonnegative source M=sum_x w_x sigma_x, V=E M^2 and

\[
 \delta={3V^2-E M^4\over2V^2}.
 \tag{1}
\]

Draw two ordered endpoint pairs (a,b),(c,d), independently with probabilities w_a w_b G(a,b)/V, and then independent currents with those respective parity sources. This complete source-averaged law is denoted P_w. The ordinary finite switching identity gives

\[
 P_w(a\leftrightarrow c\text{ in supp}(n_1+n_2))=\delta.
 \tag{2}
\]

This is the finite identity recorded in Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11); no dimension-four scaling result enters. Let Omega=eta_1 union eta_2 and let A_0,C_0 be its components containing a,c. Put theta=P_w(A_0=C_0). The complete proof in [the preserved parity note](parity-core-source-comparison.md) has been rechecked, with the following essential steps reconstructed independently.

Fix a total current, distinguish its edge copies, and condition on all four marked occurrences being in one support component. Red link assignments in EACH of the three formal endpoint pairings have the same cardinality 2^(number of links - number of vertices + number of support components). This is the fiber cardinality of the incidence map over F_2, or follows by solving the parity on a spanning forest. A common total-current weight times the number of link colorings gives the correct factorial-weight sum. It is not an equality of three differently normalized conditional experiments.

The components of the total-odd graph xi=eta_1 triangle eta_2 contain either all four occurrences in one component, or two occurrences in each of two components. Components without marks are unrestricted. In the first case every allocation already joins the marks in Omega. In the second, two of the three pairings cross the two marked xi-components; the red odd path in each crossing channel, together with xi, joins all marks. At least two thirds of the equally sized fibers therefore meet in the odd UNION. Totals whose four marks are not support-connected contribute to neither side. Raw summation followed by the SAME nonnegative source contraction yields

\[
 \boxed{\tfrac23\delta\le\theta\le\delta.}
 \tag{3}
\]

This verifies only this comparison, not the entire separate optimal-cut-allocation theorem. It does not identify Omega with either individual marked odd component, the total-odd symmetric difference, or the two independent augmented source clusters. The lower bound needs the full same-source average (or the correctly weighted three-channel statement). For fixed aa|cc on a single edge, theta=0 but physical meeting has probability t^2>0.

## 2. Why counting all common odd edges is not a source-meeting witness

A local cycle can change odd-edge occupation without changing ANY parity source. This produces a uniform background in the statistic |eta_1 intersection eta_2|, including when the marked components are far apart.

**Cycle-orbit lemma.** Let C_1,...,C_m be edge-disjoint simple cycles and choose one distinguished edge e_j in each. For one sourced parity law, partition its affine configuration space into orbits under toggling the cycles. Every orbit has 2^m elements. Choose its unique representative with all e_j absent. Conditional on the orbit, the m toggle coordinates are independent, because their edge sets are disjoint and the graphical weights factor. If r_j is the ratio between the weights with e_j present and absent, then

\[
 r_j=\prod_{e\in C_j}t_e^{1-2\eta_0(e)},\qquad
 \prod_{e\in C_j}t_e\le r_j\le\left(\prod_{e\in C_j}t_e\right)^{-1}.
\]

Consequently the conditional probability that e_j is odd is at least

\[
 p_j={\prod_{e\in C_j}t_e\over1+\prod_{e\in C_j}t_e}.
 \tag{4}
\]

This is conditioning on the cycle ORBIT, not on the exterior of a single distinguished edge, which would usually fix its parity. The orbit operation remains admissible with sources on the cycle. Apply it independently to the two replicas and condition first on their endpoint pairs. The indicators of e_j belonging to BOTH odd sets are then independent within the conditional orbit, with success probabilities at least p_j^2. Thus their unconditional sum stochastically dominates a sum of independent Bernoulli(p_j^2) variables. Endpoint averaging does not change this uniform bound.

On the uniform cubic box {0,...,L-1}^3 choose the xy plaquettes based at (2i,2j,z). They have disjoint edges and their number is

\[
 m_L=L\lfloor L/2\rfloor^2.
\]

For fixed t=tanh K in (0,1), set pi=(t^4/(1+t^4))^2 and

\[
 Z_L=\sum_{j=1}^{m_L}1_{\{e_j\in\eta_1\cap\eta_2\}}.
\]

The standard exponential Markov bound for a binomial variable, or its elementary product moment generating function, gives

\[
 \boxed{P_w(Z_L<\tfrac12\pi m_L)\le e^{-\pi m_L/8}.}
 \tag{5}
\]

This holds for EVERY nonnegative source and all endpoint pairs with positive weight. The constant can be small; only positivity and independence of L matter. The statement applies at any fixed positive coupling, including critical coupling on finite outer boxes, without knowing its numerical value. It does NOT say these common edges belong to the marked components.

**A same-lattice asymptotic guard.** Keep the uniform cubic nearest-neighbour graph, zero field and free boundary, but take the explicit HIGH-TEMPERATURE coupling t=1/8. For all box sizes,

\[
 \max_x\sum_yG(x,y)\le1+{6t\over1-5t}=3.
 \tag{6}
\]

Indeed every parity graph with sources x,y contains a simple x-y path. Extract one path, sum its positive edge weight, and bound the remaining even-subgraph partition sum by the full sourceless partition sum. Summing the resulting self-avoiding-path bound uses at most 6*5^(ell-1) paths of length ell. This proves (6) directly, without a near-critical estimate.

For M=L^(-3/2)sum_x sigma_x put n=L^3. The standard finite tree-diagram inequality, (1.22) or (3.13)--(3.14) of the same ADC source, gives D4<=2 sum_z F_z^4, where F=Gw. This bound includes repeated labels. Here V>=1, ||w||_2=1, ||F||_infinity<=3/sqrt(n), and ||F||_2<=3, so

\[
 \boxed{\delta_L\le81/n.}
 \tag{7}
\]

For completeness the tree bound can be read from the finite current proof: physical meeting is bounded ABOVE by meeting of two independent source-plus-sourceless clusters; union bounding their intersection and using their one-visit switching identity gives the sum of fourth powers. This is the valid upper direction, not the reverse comparison previously excluded in this project.

Combining (5), theta<=delta and (7), with pi=1/16785409, gives

\[
 \boxed{P_w(Z_L\ge\pi m_L/2\ \text{AND}\ A_0\ne C_0)
 \ge1-e^{-\pi m_L/8}-81/L^3\longrightarrow1.}
 \tag{8}
\]

Thus two raw odd graphs have a volume-order common-edge background, while their marked sources almost surely do NOT meet. This is a uniform fixed-coupling, bounded-degree CUBIC family, not a growing-degree or disconnected gadget. It is NOT the critical family and is not a counterexample to the original conjecture.

The same distinction holds with one fixed nonzero smooth nonnegative f compactly supported in the unit box and w_x=L^(-3/2)f(x/L). The tree bound and (6) give delta<=81||w||_infinity^2/||w||_2^2=O_f(L^(-3)); ||w||_2^2 has a positive Riemann-sum limit. Equation (5) is uniform in these weights. Smooth macroscopic sources therefore do not remove the unrooted-loop problem. A positive lower bound on raw overlap, by itself, is an insufficient premise for O3.

## 3. A rooted finite-energy certificate with an explicit packing statistic

Condition on BOTH endpoint pairs and BOTH complete odd graphs. Summing the even current multiplicities analytically shows that each edge not in Omega independently appears in the total support with probability

\[
 p_e=1-\operatorname{sech}^2K_e=t_e^2.
 \tag{9}
\]

Forced edges in Omega are already present. Contract all components of Omega, not just the two marked ones, retaining distinct parallel optional edges. On A_0!=C_0 choose, using ONLY the conditioned data, a finite family P of A_0-C_0 paths in this contracted graph with disjoint optional-edge sets. Shared forced components are allowed. No optional occupation bit is examined when choosing the family. For a chosen path P put s_P=prod_(e in P)p_e and

\[
 \Psi=1_{\{A_0\ne C_0\}}
       \left[1-\prod_{P\in\mathcal P}(1-s_P)\right],
 \qquad \mathcal C=E_{P_w}\Psi.
 \tag{10}
\]

The product is one for an empty family. Conditional independence of disjoint edge sets makes the bracket the EXACT probability that at least one chosen path opens. That event implies physical source meeting. Hence

\[
 \mathcal C\le\delta-\theta.
\]

Together with (3), this gives the finite certificate

\[
 \boxed{\delta\ge\max\{\theta+\mathcal C,\ 3\mathcal C\}.}
 \tag{11}
\]

This is the original physical source-averaged law throughout, with no augmented currents, changed temperature, conditional reweighting by disconnection, or unknown denominator. A source-free loop by itself cannot count as a connector: the path must actually reach BOTH marked components. The factor three is special to the same-source average; the path-probability argument without that factor works for fixed endpoint pairs too. Basic independent-edge percolation is being used, not a new general percolation theorem or novelty claim.

There is a cheap exact choice using paths of at most two OPTIONAL edges. Let k1 be the number of optional edges joining A_0 directly to C_0. For every other mandatory component B, pair the incident A_0-B and B-C_0 edges in fixed order. This gives

\[
 k2=\sum_{B\ne A_0,C_0}\min\{|E(A_0,B)|,|E(B,C_0)|\}.
 \tag{12}
\]

All direct and paired paths use disjoint optional edges. This is the maximum possible number of paths of length at most two (any such nondirect path uses one edge from each of the two indicated lists). For uniform K their success functional is

\[
 \boxed{\Psi_2=1_{\{A_0\ne C_0\}}
          [1-(1-t^2)^{k1}(1-t^4)^{k2}].}
 \tag{13}
\]

A connected mandatory component can contain arbitrary loops and attached pieces; all are retained. For unequal K, the same canonical packing is valid, but no weighted optimality is asserted. For longer paths any explicitly edge-disjoint packing supplies a certificate, without solving a maximum-packing problem.

Two necessary guards are exact. On a square with a tail, take two three-edge paths that SHARE the tail and independent optional opening probability p. Their true union success probability is 2p^3-p^5, whereas multiplying their failure probabilities as if independent gives 2p^3-p^6. The error is p^5(1-p)>0 (3/4096 at p=1/4). Also in the fixed aa|bb single-edge channel, delta=p and C=p, so delta>=3C fails. Neither guard is a counterexample to (11), whose edge-disjointness and source averaging are explicit.

## 4. The exact remaining critical task, with outer-volume quantifiers

For the prescribed infinite critical free state, fix ONE smooth nonnegative nonzero source f and its dilates w_(N,x)=f(x/N); source probabilities and delta are unchanged by multiplying w_N by any scalar. Approximate that state by increasing outer free boxes Lambda_R containing the full source support. Let delta_(N,R) and C_(N,R) denote (1) and (10) in these genuine outer graphs. One may restrict optional connectors to a fixed observation region while retaining all outside couplings and source paths. For each fixed N, finite spin-moment convergence gives delta_(N,R)->delta_N. No occupation-limit or random-domain theorem is required for

\[
 \boxed{\delta_N\ge3\limsup_{R\to\infty}\mathcal C_{N,R}.}
 \tag{14}
\]

Thus a sufficient new lattice estimate is

\[
 \liminf_{N\to\infty}\limsup_{R\to\infty}\mathcal C_{N,R}>0
 \tag{15}
\]

for that fixed source (or explicitly along the selected sequence needed by a narrower candidate contradiction). This estimate is NOT proved. Uniform source moment limits are still separately required to transfer a positive fourth defect to a limiting random field. It would not by itself supply pure-power normalization, full-limit uniqueness or special conformal covariance.

A less rigid target allows growing microscopic distances. If p_e>=p_*>0 and, with probability at least r_*, the odd cores are distinct and there are k_N disjoint optional paths of length at most ell_N, then

\[
 \delta_{N,R}\ge3r_*[1-(1-p_*^{\ell_N})^{k_N}]
 \ge3r_*[1-e^{-k_Np_*^{\ell_N}}].
 \tag{16}
\]

For example k_N>=N^b and ell_N<=(b-zeta)log N/|log p_*|, with fixed 0<zeta<b, suffice on that event. The length counts OPTIONAL edges after mandatory-component contraction, not Euclidean length or an unproved Brownian path length. The positive probability and abundance are the difficult, unestablished Ising inputs; they are not consequences of (5).

This attempt does not complete (15). Its substantive route outcome is narrower: the tempting raw odd-overlap lower premise is rigorously falsified on the same local cubic geometry, the source-pairing dependency is now audited, and the finite test that WOULD imply O3 has no hidden change of measure. Do not count (11) or a successful small-cube evaluation as a critical bound. The next work must address marked-core geometry or reject a proposed sufficient abundance estimate, not merely refine a percolation constant.

## 5. Checks, provenance and self-review

The [standalone checker](../checks/check_rooted_parity_corridors.py) reconstructs full Ising moments and separately constructs the high-temperature parity law with the complete source endpoint average. Conditional even decorations are summed exactly over ALL optional edge configurations. It checks the physical-current identity, (3), the conditional reliability bound and (11), including a cubic cell. Source-normalizing partition functions are checked against independent direct-spin correlations. The current multiplicities are analytically summed, never truncated.

A separate link-color enumeration checks the raw equal-fiber argument, including the aligned repeated-mark obstruction. Cycle orbits are constructed across all affine source classes on tested graphs; their conditional product laws and binomial tail bounds are checked. Cubic plaquette counts and the constants in (6)--(8) are exact all-size algebra, not an infinite-volume simulation. The actual computation uses integers/Fractions; exploratory floating-point matrix experiments outside this route are not accepted evidence and do not enter any theorem.

The report records eight models, 1,983,725 source-parity pair states, 6,157 conditional reliability certificates, 8,496 orbit factorizations and 12 raw fiber channels. The same script is rerun, then replayed from the final saved bytes. General lemmas rely on the proofs above and the explicit finite-current source inputs, not on these counts. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.

Preserved historical proof/source/checker bytes are unchanged. The decision registry promotes ONLY the same-source odd-union comparison from its former bundled candidate; the old optimal-cut allocation remains not reaudited. CJN-dependent claims remain conditional. This is one integrated route note rather than a new ledger/review series. See [source locators](../input/sources/rooted-parity-corridors.json) and [exact report](../output/rooted-parity-corridor-checks.json).
