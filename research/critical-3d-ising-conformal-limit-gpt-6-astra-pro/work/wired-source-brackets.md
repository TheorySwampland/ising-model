# Finite wired-source brackets for the physical fourth defect

Research date: 2026-10-04. Live baseline: `1aac338635cddcd576b1459ffa459639dc9f71ad`. Original obligation: O3. The two earlier unpushed packages contain a marked-contact diagnostic and a fixed-source critical exhaustion proof. The latter certifies finite odd-graph observations through Fourier inversion with a potentially exponential edge-set cost. This note replaces that particular certification step by a positive FK submeasure. It gives lower and upper bounds computed in ONE finite wired box, valid for every larger free exterior, without a Fourier error or an unknown infinite-volume normalizer. It does not prove a source-scale-uniform positive lower bound. The parallel FK-overlap/cut-rank obstruction is retained: no support-uniform overlap-to-parity assumption is used.

## 1. Models and the quantity being bounded

Let H be a finite free, zero-field pair-ferromagnetic Ising graph. Let R be an induced inner graph, with a specified boundary B containing every vertex of R incident to an edge leaving R in H. Fix a nonzero nonnegative source w supported in R. Edges outside R and their couplings are arbitrary and remain in the target model. All original couplings are finite and nonnegative. Initially use strictly positive inner couplings; zero couplings follow by continuity or omission.

Write

\[
 M=\sum_xw_x\sigma_x,\quad V_H=E_HM^2,\quad
 \delta_H={3V_H^2-E_HM^4\over2V_H^2}.
 \tag{1}
\]

The source-averaged two-current experiment chooses ordered (a,b) with probability w_a w_b G_H(a,b)/V_H, independently chooses (c,d) the same way, and samples the two respective sourced currents. Its physical meeting probability is delta_H by finite switching [ADC (3.11)]. Repeated endpoints remain marked. This identity concerns the zero-field TARGET; no plus-boundary fourth cumulant is substituted.

For the AUXILIARY model, take FK-Ising on R, with ALL vertices of B identified (wired), edge probabilities p_e=1-exp(-2K_e), and cluster weight 2. Denote this ordinary probability law by phi_R^w. It is not initially source-tilted. Let C_B(omega) be the wired boundary component, including B even when it has no open incident edge. For any FK component C put W_C=sum_(x in C) w_x. Define

\[
 S_2(\omega)=\sum_C W_C^2,\quad
 S_2^\circ(\omega)=\sum_{C\ne C_B}W_C^2,
\]
\[
 V_R^w=E_{\phi_R^w}S_2,\qquad
 V_R^\circ=E_{\phi_R^w}S_2^\circ.
 \tag{2}
\]

V_R^w equals the EVEN spin second moment with the inner boundary spins fixed plus (or with their common sign chosen fairly). It is NOT the centered variance in the plus state, and it is not the earlier finite-exterior-field plus boundary convention. Both conventions have the same critical thermodynamic limit, but the finite certificate uses (2) exactly.

Standard FK monotonicity/spatial Markov properties and Edwards--Sokal give

\[
 0\le V_R^\circ\le V_H\le V_R^w,\qquad
 V_R^w-V_R^\circ=E_{\phi_R^w}W_{C_B}^2.
 \tag{3}
\]

The first lower comparison will also follow directly from the marked coupling below. No monotonicity of a fourth cumulant is used anywhere.

## 2. The common-complement coupling and its source mass

A standard finite FK exploration couples an arbitrary induced boundary partition on R below the fully wired partition. It has the additional property that EVERY wired FK component not meeting B is an entire, identical component of the lower/full-exterior configuration.

Here is the finite construction rather than an assumption of monotonicity for odd graphs. Expose the upper wired boundary component, examining edges incident to the part already reached. At each revealed edge use the ACTUAL Bernoulli conditional marginals given the exploration history, coupled by a common uniform variable; FK boundary monotonicity orders these marginals. The familiar values p_e and p_e/[p_e+2(1-p_e)] are the single-edge conditionals when ALL other edges have been fixed, according to whether the endpoints are already connected. A sequential exploration marginal instead integrates over the unexamined edges; it must not be replaced by one of those two values just from revealed connectivity. The conditional remaining FK boundary data are ordered throughout the exploration. At termination all edges from the exposed upper boundary component to its complement are closed in BOTH graphs. Conditional on the revealed information, both remaining laws on the unexamined complement are the SAME free FK law. Sample that complement identically. Conditioning on the actual exterior FK configuration of H first, then averaging, gives this coupling with the full target FK law. This is the usual boundary-cluster exploration, not a new spatial-mixing theorem; no critical decay estimate is needed for the finite construction.

On a fixed FK support, a feasible sourced odd graph is uniform on the affine class with the specified mod-2 boundary. Its dimension is |omega|-|vertices|+number of components, and it factors over full FK components [HJK Proposition B.2]. This lets the odd graphs on common interior components be coupled IDENTICALLY. On other components draw the lower/full graph's remaining parity variables with their correct conditional uniform law. There is no monotone coupling of the entire odd configurations.

The useful auxiliary marked object is an UNNORMALISED measure m_R of total mass V_R^circ. Sample omega by phi_R^w. Assign raw mark weight w_a w_b when a,b belong to one common component different from C_B, and zero otherwise. On EVERY component outside C_B sample an affine odd subgraph: sources a triangle b on the marked component, empty sources on all others. Let eta^circ be their union. Keep the open edges omega^B of the boundary component as additional data. There is no source mark left in that component. Thus

\[
 \mathfrak m_R(d\omega,a,b,d\eta^\circ)
 =\phi_R^w(d\omega)\,w_aw_b\,
 1_{\{a\leftrightarrow b,\ a,b\notin C_B\}}
 \operatorname{UG}_{\omega\setminus C_B}^{a\triangle b}(d\eta^\circ).
 \tag{4}
\]

When S2^circ=0 the sample contributes zero. A normalized implementation may tilt by S2^circ/V_R^circ and choose the marks with relative weights, but must retain the total mass V_R^circ. It cannot silently normalize this mass to the target V_H.

Under the preceding FK coupling, every pair allowed in (4) is also connected in the target FK support, and every component used in eta^circ agrees there. Multiplying the joint FK law by w_a w_b and the common-component indicator therefore constructs a SUBMEASURE of the target's unnormalised source law (which has total mass V_H). Conditional affine factorization couples eta^circ as a subgraph of the target odd graph. This proves (3) and avoids claiming stochastic domination AFTER a source tilt. The retained target-source mass is V_R^circ/V_H, not one. Two independent replicas retain its square.

## 3. Lower and upper reliability graphs

Take two independent samples from m_R, with marks (a,b),(c,d). Set Omega^circ=eta_1^circ union eta_2^circ and U=omega_1^B union omega_2^B. Independently put Bernoulli edges zeta on EVERY edge of R with probabilities

\[
 q_e=\tanh^2K_e.                                          \tag{5}
\]

These are not the FK probabilities p_e. Summing parity-conditioned even current multiplicities gives exactly this support decoration for a pair of currents: two even currents both vanish on e with probability sech^2 K_e=1-q_e. Bits on already odd edges do not change support. In comparing with the target, use the SAME zeta bits on R and independent target bits outside.

Define two conditional reliabilities:

\[
 h_-=P_\zeta(a\leftrightarrow c\text{ in }\Omega^\circ\cup\zeta
                         \text{ inside R}),
\]
\[
 h_+=P_\zeta(a\leftrightarrow c\text{ in }\Omega^\circ\cup U\cup\zeta
                         \text{ with B wired}).          \tag{6}
\]

All source-free interior components of both replicas remain present. In h_+, boundary-component edges are deliberately FORCED, and the whole exterior is replaced by identification of B. This is an upper graph only, not a claim that the target outside is actually wired or that its odd graph has that law.

Put

\[
 N_-=\int h_-\,d(\mathfrak m_R\otimes\mathfrak m_R),\qquad
 N_+=\int h_+\,d(\mathfrak m_R\otimes\mathfrak m_R).        \tag{7}
\]

**Finite exterior-uniform bracket.** For EVERY larger zero-field free graph H with the same induced inner couplings and the specified source,

\[
 \boxed{
 \frac{N_-}{V_H^2}\le\delta_H
 \le1-\frac{(V_R^\circ)^2-N_+}{V_H^2}.}
 \tag{8}
\]

In particular the completely finite, exterior-independent interval is

\[
 \boxed{
 L_R:=\frac{N_-}{(V_R^w)^2}\le\delta_H\le
 U_R:=1-\frac{(V_R^\circ)^2-N_+}{(V_R^w)^2}.}
 \tag{9}
\]

**Proof.** The product of the two common marked submeasures has mass (V_R^circ)^2 within target mass V_H^2. On it, Omega^circ union zeta is a subgraph of the target total-current support. Thus its connection event is a lower event. Conversely, every target odd edge in R outside the common components belongs to omega_1^B or omega_2^B by the FK inclusion. Every target path leaving R can be replaced by a connection through the identified B in (6). Consequently h_+ is an upper connection event on the same submeasure. Bound the entire unmatched mass V_H^2-(V_R^circ)^2 by probability one for the upper bound. This proves (8). Both N_- and (V_R^circ)^2-N_+ are nonnegative. Use V_H<=V_R^w in the appropriate denominators to obtain (9). QED.

The bracket width is explicit:

\[
 \boxed{U_R-L_R=
 1-\left(\frac{V_R^\circ}{V_R^w}\right)^2
 +\frac{N_+-N_-}{(V_R^w)^2}.}                            \tag{10}
\]

The first term is lost source mass at the wired boundary. The second is ambiguity of the interior connection after the unsafe boundary components are completed. Neither term is an exponentially amplified spin-cylinder error. All inputs are finite wired FK observables plus finite independent-edge reliability. Exact evaluation can still be expensive; a Monte Carlo estimate is NOT automatically a rigorous evaluation of (9).

## 4. Local contacts and separated marks without a false factor three

Full reliability can be replaced by any explicitly proved lower event. For example, if the marked components already meet in Omega^circ use value one. Otherwise let P be any family of paths between them in its contracted graph, chosen before looking at zeta, with pairwise disjoint optional-edge sets. Use

\[
 \underline h=1_{\{a\leftrightarrow c\text{ in }\Omega^\circ\}}
 +1_{\{a\not\leftrightarrow c\}}
 \left[1-\prod_{P\in\mathcal P}(1-\prod_{e\in P}q_e)\right]
 \le h_- .                                               \tag{11}
\]

The one-step choice has k direct edges between the marked components and, at uniform coupling, the second term is 1-(1-t^2)^k. It uses actual parity, not just overlapping FK vertex sets. The parallel opposite-comb obstruction therefore remains applicable to a proposed lower bound based on FK overlap alone, but does not invalidate (11).

For ANY deterministic mark mask 0<=J(a,b,c,d)<=1, including the all-six-distance separation mask, the source-weighted quantity

\[
 L_{R,J}^{\rm local}=
 \frac{\int J\,\underline h\,d(\mathfrak m_R\otimes\mathfrak m_R)}{(V_R^w)^2}
 \le\delta_H                                             \tag{12}
\]

is a valid lower bound. No renormalization by P(J) is made. The earlier factor 3 for an optional-corridor contribution used a COMPLETE common-source parity experiment. This boundary-restricted submeasure is different; no factor 3 is imported into (12).

A sampling implementation draws two ordinary wired FK configurations, computes S2^circ and S2, draws marks only from nonboundary components and resamples their complete interior affine graphs. Weight the resulting statistic by S2_1^circ S2_2^circ, and divide its expectation by (E S2)^2. The denominator is NOT E(S2^2), (E S2^circ)^2, or a plus-state centered variance. The ratio of empirical averages is a statistical estimator, not an exactly unbiased finite-sample certificate.

Writing alpha_R=V_R^circ/V_R^w and p_R=N_-/(V_R^circ)^2 when the latter is defined, equation (9) is L_R=alpha_R^2 p_R. This separates boundary loss from the unresolved actual meeting probability. Alpha_R near one alone says nothing about positive p_R.

## 5. Passage to the exact critical state and fixed-source completeness

Apply (9) inside increasing free outer boxes H, while holding R and w fixed. All target terms in delta_H are finite spin moments, so their limit is the specified infinite critical free state. Thus L_R<=delta_infinity<=U_R at the EXACT beta_c for every finite R containing the source. No numerical critical-temperature estimate, Gaussian branch, source-scale power law, or CJN coupling monotonicity is needed for this passage. It also works at other temperatures for the infinite free state, but fixed-source sharpness below uses critical inputs.

At beta_c in Z^3, ADS proves uniqueness/zero magnetization and absence of an infinite component in the sum of a free and plus sourceless current; uniqueness identifies their local laws. The previously reconstructed finite-path density for sourced parities transfers the almost-sure finite-component conclusion to any FIXED finite collection of source marks. These are the explicit ADS and fixed-source inputs; they do not supply a radius tail uniform in a growing source separation.

For a fixed w and boxes R exhausting the lattice,

\[
 \boxed{V_R^w\to V_\infty,\quad V_R^\circ\to V_\infty,
                 \qquad L_R\to\delta_\infty,\quad U_R\to\delta_\infty.}
 \tag{13}
\]

Here is why the bounds themselves become sharp. The first moment limit follows from uniqueness. With W=sum w, the missing mass is at most W sum_x w_x phi_R^w(x connected to B), which tends to zero for fixed source, since wired boundary magnetization tends to zero. Couple the finite wired envelope to any sufficiently large free exterior as above. On each fixed finite set Q, the probability of touching either wired boundary component is at most 2 sum_(x in Q) phi_R^w(x connected to B), tending to zero. On its complement the marked affine graphs and decoration bits agree there. Passing to the infinite target can be done on each finite cylinder or through a subsequential coupling. Source weighting multiplies such probabilities by at most a FIXED W^4/V_infinity^2, not a volume-uniform constant.

The actual target double-current components of the finite marks are almost surely finite. With arbitrarily high probability they and all incident edges fit within a deterministic finite Q. On this cylinder the target component is closed. If Q also avoids the two wired boundary components, both lower and completed upper graphs agree on that entire cylinder: neither an interior extra edge nor an exterior connection can alter marked meeting. The mass not retained in the source coupling tends to zero as already shown. This proves convergence of the two connection expectations and (13). It is the finite-component argument that excludes an undetected far-away return path, not just local edge convergence.

No direct monotonicity of the raw finite odd laws is asserted. If nested numerical bounds are wanted, use max_(r<=R)L_r and min_(r<=R)U_r, which are automatically valid monotone envelopes and converge by (13). No separate graph-order theorem is needed for these running envelopes.

For the scaled source w_(N,x)=f(x/N), a positive lower bound on (12) for SOME finite R_N, uniformly as N grows, would prove the required positive source defect. Unlike the previous Fourier/trapping bracket, (12) has no unknown exterior error to subtract. Nevertheless no such uniform lower estimate is proved or numerically certified in this batch. One must control both retained source mass AND genuine marked parity/current meeting under its actual weight. Full field normalization, moment limits, uniqueness and conformal covariance remain independent obligations.

## 6. Exact guards and checks

The retained-mass factor is essential. On the path 0-1-2-3, wire B={0,3}, take source w=(0,1,1,0) and tanh couplings (1/10,1/10,9/10). The target is the free path and has delta=13/22. Exact enumeration gives V_R^w=2398/1009 and V_R^circ=936/1009. Conditioning on the retained source mass would give p_R=33977/41600 > 13/22, which is NOT a lower bound. The valid value alpha_R^2 p_R is about 0.1244. All acceptance comparisons in the checker are rational, not based on this decimal.

Even complete retention does not force non-Gaussianity uniformly: n independent interior source spins with equal weights have alpha_R=1 and delta=1/n, and an all-distinct mark mask has zero meeting. This is a scope guard, not the critical cubic model. The rare conditioned-comb obstruction at the live remote baseline also remains preserved; this proof never promotes FK overlap to parity meeting for every support.

The standalone checker directly enumerates spin laws and ordinary wired FK laws, then the full source-marked affine distribution and ALL independent even decorations. It constructs boundary-exploration couplings recursively and checks BOTH full FK marginals, common whole components, and uniform affine restrictions on them. It checks (8)--(12) against actual larger zero-field free graphs, including nonuniform external attachments, source repetitions, loops, zero edges, exhausted source mass, and source-separation masks. Empty-boundary examples give L_R=U_R=delta exactly. It does not check only a two-point marginal or replace the target by a wired cumulant.

The report and script are rerun from saved bytes. General claims rely on the written coupling proof and explicitly located primary inputs, not on finite examples. No new Monte Carlo production, mixing-time certification, independent-agent review, proof-assistant certificate or literature-wide novelty is claimed.

## 7. Route review after the auxiliary batches

This is another auxiliary result, and the declared review trigger therefore applies. It removes a concrete certification cost in the earlier O3 diagnostic: a finite local experiment can now produce a genuine infinite-free-state lower bound with its boundary loss INSIDE the measured positive weight. It does not solve the critical abundance estimate and does not turn the earlier free-box Monte Carlo data into such a bound; those simulations did not record this wired experiment.

R2 remains useful only for a direct, source-scale lower estimate of (12), with separated marks if needed. Further generic boundary/cut variants or expanded unqualified sampling are not the next success criterion. As a materially different challenger, R3 should audit the inherited normalization/scale-flow dependency toward O1/O2/O5 before investing in another O3 auxiliary extension. That audit has not been performed by this note, and no inherited tangent theorem is promoted here. Thermal-window generalizations remain parked and the CJN source quarantine is unchanged.
