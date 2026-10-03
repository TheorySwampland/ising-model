# Physical fourth-defect lower bounds from electrical source contact

Research date: 2026-10-04. Baseline: `2b2f569b13b0a804ce06b4d50893c8fb9e0fb477`. This applies `harmonic-cut-expansion.md` to the physical two-sourced-current law, retaining its endpoint and parity marks. It replaces the need for a separate conditional bridge-count bound by a resistance-normalized contact functional, and includes all higher contact cuts with positive coefficients. No uniform critical contact estimate is proved.

## 1. Original current law and parity conditioning

Let H be a finite free zero-field ferromagnetic Ising graph with finite K_e>=0. Take a nonzero nonnegative source w, M=sum w_i sigma_i, V=E M^2, and

\[
 \delta={3V^2-E M^4\over2V^2}.
 \tag{1}
\]

Choose the two ordered endpoint pairs (x,y),(z,t) independently with weights w_x w_y G_xy/V, and then draw independent currents with those sources. Call the full probability P_w. Repeated endpoint labels remain marked even when their parity sources cancel. Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11), identifies

\[
 P_w(x\leftrightarrow z\text{ in the union support})=\delta.
 \tag{2}
\]

This is the finite four-Ursell identity already used in the unit; no four-dimensional limiting theorem is invoked. It is not the law of two independent augmented clusters or the artificial stationary holding law.

For a single current let xi be its odd-edge set. Summing the counts gives parity weight proportional to product_(e in xi) tanh K_e, with the prescribed source boundary. Given the parities of both currents, the edges in B=xi_1 union xi_2 are forced occupied. Every other edge has two even counts and is occupied with probability

\[
 p_e=1-\operatorname{sech}^2K_e=\tanh^2K_e,
 \qquad {p_e\over1-p_e}=\sinh^2K_e=:s_e.
 \tag{3}
\]

Those decorations are independent conditional on the complete base (endpoints and both parity sets). The base weight for one ordered pair and one parity set is w_xw_y product_(e in xi) tanh K_e divided by V Z_HT(empty). Thus freezing the base does not leave an unrecorded source-correlation factor. Each source pair is already connected in its own parity subgraph, with the repeated-pair case being a marked vertex.

Write theta_0=P_w(x connected to z in B). On disconnection of the full support, retain S=C_Omega(x), T=C_Omega(z) and the entire frozen base. Its conditional law will be denoted by tilde-Pi. Its unmarked (S,T) marginal is the previous accepted law Pi=nu/(1-delta); this follows by factoring the two currents inside S, inside T and in their induced complement. Crucially, the new electrical observable also needs the parity cores and internal occupied supports. It is not determined by the two vertex sets alone.

## 2. All contact orders and a lower bound at each truncation

Contract every component of B, choose positive auxiliary resistances r_e fixed by the base (r_e=1 is sufficient), and define d_F from the harmonic voltage as in (1) of the companion. For a disconnected realization put

\[
 W_k=\sum_{\substack{F\subset E(S,T)\\|F|=k}}
                  d_F\prod_{e\in F}s_e,\qquad
 c_m=E_{\widetilde\Pi}\sum_{k=1}^m W_k.
 \tag{4}
\]

All contact edges here are unforced and absent before insertion. Zero-coupling edges have s_e=0 and may be omitted. For delta<1, the companion theorem gives

\[
 \boxed{\delta=\theta_0+(1-\delta)E_{\widetilde\Pi}\sum_{k\ge1}W_k,}
 \tag{5}
\]

\[
 \boxed{\delta\ge{\theta_0+c_m\over1+c_m}\ge{c_m\over1+c_m}
                  \quad(m\ge1).}
 \tag{6}
\]

Every term is positive in its original finite probability space. This is not a Taylor series in K or in a spatial observation strength, and there is no alternating remainder to bound. At delta=1 use the unnormalized formula (3) in the companion, rather than conditioning on a null disconnection event.

In particular c_m>=c_0>0 along a critical sequence would immediately imply delta>=c_0/(1+c_0). No conditional bridge-count upper bound is needed in this implication. The remaining required estimate is genuinely new: a size-uniform lower bound on this electrical contact, not on an arbitrary coarse-grained intersection observable. For the full sum, (5) is an identity; the potentially useful content is that small cut orders already give rigorously valid lower comparators.

## 3. A single-edge comparator and finite-decoration neighborhoods

For a crossing edge e={i,j}, i in S and j in T, let A,D be the two terminal parity cores, and let R_S(A,i),R_T(j,D) be the access resistances in their separate occupied components, after contraction of all forced components. Then

\[
 \boxed{c_1=E_{\widetilde\Pi}
 \sum_{e\in E(S,T)}s_e
 {r_e\over R_S(A,i)+r_e+R_T(j,D)}.}
 \tag{7}
\]

The denominator is not a spin covariance inverse or the Newtonian capacity of the continuum cluster. It is an auxiliary finite electrical resistance in the actual parity/decorated support. The factors r_e are resistance weights, not Ising energy factors.

With r_e=1, define C_0=E_tildePi sum_cross s_e, and C_R=E_tildePi sum_cross s_e[R_S+R_T]. If C_0>0, Cauchy--Schwarz on the joint configuration/edge measure gives

\[
 \boxed{c_1\ge {C_0^2\over C_0+C_R}.}
 \tag{8}
\]

C_0 is exactly the previous accepted mean weighted adjacency. Formula (8) preserves the contact-weighted access cost instead of inserting a worst connected-sector bridge count. It does not prove C_R/C_0 is bounded on critical boxes.

There is also a purely combinatorial lower estimate. In the occupied quotient by B let d_S(A,i), d_T(j,D) be shortest-path lengths, counting only optional edges. Sending unit current along such a path proves R_S<=d_S and R_T<=d_T. For any L>=0 put

\[
 a_L=E_{\widetilde\Pi}\sum_{e\in E(S,T)}s_e
                      1_{\{d_S(A,i)+d_T(j,D)\le L\}}.
\]

Consequently

\[
 \boxed{\delta\ge
 {(1+L)\theta_0+a_L\over1+L+a_L}\ge{a_L\over1+L+a_L}.}
 \tag{9}
\]

This is a concrete finite-parity-neighborhood contact criterion. It is valid even for fixed endpoints and arbitrarily long graphs. On any delta_N->0 sequence, (5) implies, for every fixed L,

\[
 0\le a_{L,N}\le(1+L){\delta_N-\theta_{0,N}\over1-\delta_N}
                  \longrightarrow0.
 \tag{10}
\]

Thus a vanishing-defect candidate must suppress contacts that can be reached from both parity cores using boundedly many extra edges. Large raw adjacency, if it exists, would have to be carried at larger decoration/access scales or by voltage intervals whose weights vanish. Neither the needed positive lower bound for a_L nor a critical resistance estimate is supplied here. The existing Brownian occupation law describes augmented occupation measures and does not already determine these marked parity-core observables.

## 4. Relation to the bridge and frozen-parity response formulas

The old quantity E_Pw B_sep counts every separating bridge. In contrast, the single-edge mass before normalization is exactly

\[
 \boxed{(1-\delta)c_1
 =E_{P_w}\left[1_{\{\text{meeting but not core meeting}\}}
                 {\sum_{e\in B_{sep}}r_e\over R_{eff}(Omega)}\right].}
 \tag{11}
\]

Each connected configuration has normalized bridge contribution at most one. On forests it equals one whenever decoration is needed for the connection, so the single-edge term is exact even if the old conditional bridge count is unbounded. On a path of length L with fixed repeated pairs at opposite ends, it reproduces (tanh^2 K)^L rather than L times that probability. This removes the multiplicity loss in that example; it does not establish a previously unknown uniform bound on B_sep itself.

For cyclic supports the remaining positive cut orders are essential. The opposite-corner square with a fixed empty parity base has a strictly positive two-edge term p^4. This base is allowed by repeated source pairs, but the example is conditional on the base, not the complete nonnegative source mixture. The checker also averages the whole source law on square, shared-square and other graphs, and finds positive multiedge masses there.

Everything also holds in the earlier frozen-parity interpolation p_e=lambda tanh^2 K_e, with odds lambda tanh^2 K_e/[1-lambda tanh^2 K_e] and the actual disconnected law at that lambda. At lambda=1 it is physical. No thermal derivative, curvature assumption for Theta(lambda), or derivative/volume-limit interchange is used.

## 5. Limits, proof scope, and next task

This batch does not prove critical non-Gaussianity. It provides a positive native-scale truncation hierarchy that avoids a separate pivotal-multiplicity hypothesis. Establishing c_1>=c>0, a finite-order c_m bound, or a_L>=c for a fixed L on the prescribed critical source mixture would produce a positive fourth defect. Such estimates are not consequences of the previously established weak occupation refresh or finite spatial smoothing bounds.

Auxiliary resistance choices can improve a truncation; choosing them after seeing the entire optional support would need a new surgery-invariant proof. Contracting all forced components is essential to the present all-cut identity. Without that contraction, harmonic cuts can cross odd edges, and inserting them would change the parity law rather than preserve the original experiment. The voltage is a finite network construction, not an assumption that Ising deletion is Gaussian Dirichlet conditioning.

The inherited source-current laws, finite outer free boxes, nonnegative source weights and repeated marks are retained. No original critical exponent, pure-power normalization, full-limit uniqueness or special conformal Ward identity is proved. Other routes and their hypotheses remain in the historical ledgers.

## Verification

The new standalone checker compares connected-side voltage-level cuts against disconnected-side subset insertion order by order. It independently solves the access-resistance problems, reconstructs physical source probabilities by parity summation, computes fourth moments by direct spins, and obtains the complete disconnected component-pair table from induced spin partition sums and intrinsic-component recursion. Nine physical models include hidden source sites, loops, shared edges, zero couplings and source exhaustion. Additional pure Bernoulli tests include all supports on a cubic cell, unequal resistances, forced-core contractions and a cyclic metric optimization check. The cubic cell check does NOT enumerate all physical Ising parities there.

The report records 174 complete reliability identities, 11,857 connected harmonic cuts, 16,610 disconnected cut insertions, 10,579 exact voltage solves, 4,679 source-parity pairs and 210 coarse packing atoms. These counts describe finite regression; the proofs establish the all-graph statements. All arithmetic is integer/Fraction. Final scripts are rerun and reports byte-compared. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
