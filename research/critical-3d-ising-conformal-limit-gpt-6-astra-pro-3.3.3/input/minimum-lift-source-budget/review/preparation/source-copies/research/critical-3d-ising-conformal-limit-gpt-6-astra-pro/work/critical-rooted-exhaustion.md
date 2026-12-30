# Critical rooted-current exhaustion and finite boundary certificates

Research date: 2026-10-04. The preceding numerical diagnostic has [unavailable source/data bytes](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/recovery/unavailable-rooted-contact.json). Original obligation: O3. This note removes a thermodynamic-definition and boundary-certification gap for that diagnostic, rather than claiming its finite-size signal proves a uniform critical lower bound. It proves an actual statement at the exact nearest-neighbour critical coupling on Z^3, with each finite source held fixed while the outer volume grows. The source-scale limit remains a separate, unsolved problem. No CJN coupling-monotonicity input is used.

## 1. Fixed finite sources and the established critical input

Write K=beta_c for unit nearest-neighbour couplings, t=tanh K in (0,1), and mu for the specified infinite-volume free critical state. The numerical K used in the previous simulation is NOT substituted for beta_c in this note. Let S be a fixed finite set and w_x>=0 be supported there, not identically zero. Put M=sum_x w_x sigma_x, W=sum_x w_x, V_R=E_R M^2, and V=E_mu M^2. Here E_R refers to the actual free Ising measure on an increasing finite outer box Lambda_R containing S. The source weights do not change with R. Always V_R>=sum_x w_x^2>0.

Let P_(w,R) be the original two-source experiment: draw ordered (a,b) with law w_a w_b G_R(a,b)/V_R, independently draw (c,d) with the same law, and draw independent currents with parity sources a triangle b and c triangle d. Marks do not disappear when a=b. Let eta_1,eta_2 be the complete odd-edge sets, Omega=eta_1 union eta_2, and A,C its marked components containing a,c. Fix a FINITE set E_* of nearest-neighbour edges on which optional connectors may be used. All mandatory connections outside E_* remain in the experiment. A fixed symmetric function J(a,b,c,d) in [0,1], including the all-six-distances separation mask, is allowed.

The external input is Aizenman--Duminil-Copin--Sidoravicius (ADS), *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3. Its Corollaries 1.4--1.5 establish critical continuity for the nearest-neighbour model in dimension three; hence m*(beta_c)=0 and the critical Gibbs state is unique. Theorem 2.3 constructs the infinite free and plus sourceless currents. Theorem 3.1 excludes an infinite component in their independent sum when the free long-range-order parameter vanishes. Its displayed measure is FREE times PLUS, not an arbitrary sourced-current law. Since m*=0, the LRO premise follows from Proposition 1.1. Since the two spin states agree, their local current laws agree as well: internal-edge parity Fourier transforms are local spin expectations as derived below (or use ADS (2.11)); conditional multiplicities are independent parity-conditioned Poisson variables. Thus the no-infinite-component conclusion applies to TWO FREE sourceless currents at beta_c. Countably many translated vertices show that all components are finite almost surely.

These are established critical inputs, not new critical-continuity theorems. They supply no quantitative radius tail at growing source scale. Alternating Ursell signs and the disputed CJN coupling-derivative theorem are not needed for this argument. Sources and precise locators are in `input/sources/critical-rooted-exhaustion.json`.

## 2. A local spin-to-parity identity and an explicit comparison cost

For a finite edge set F contained in the outer graph and T subset F, define the parity character chi_T(eta)=(-1)^{|eta intersection T|}. Direct expansion of the Ising partition function gives

\[
 E_{w,R}[1_{\{a,b\}}\chi_T(\eta)]
 =\frac{w_aw_b}{V_R}
 E_R\left[\sigma_a\sigma_b
       \exp\left(-2\sum_{e=ij\in T}K_e\sigma_i\sigma_j\right)\right].       \tag{1}
\]

This is the one-replica marked law. To verify (1), replace K_e by -K_e on T in the unnormalized current sum with sources a triangle b, then divide by the ORIGINAL sourceless partition sum and V_R. Each edge weight acquires (-1)^{n_e}, which is exactly chi_T. The normalizing factors 2^{|Lambda_R|} from the spin expansion cancel. Nothing requires the sign-flipped model to be ferromagnetic; no inequality is applied to that auxiliary signed partition sum. For a=b the spin insertion is one and the same derivation holds. Finite Fourier inversion on {0,1}^F recovers the entire joint law of (a,b,eta restricted to F).

Every expectation on the right is a bounded LOCAL spin test. Free-state convergence therefore proves, without selecting subsequences, convergence of every marked parity cylinder. The resulting infinite law is unique and independent of the chosen free exhaustion. Taking two independent copies gives the corresponding two-replica law. Optional Bernoulli decoration can be coupled identically on any finite edge set.

There is a finite error estimate. Let two zero-field spin models P_0,P_1 have the same couplings on F, the same source w, and source variances V_0,V_1>0. They can be a finite free model and the infinite state. Set

\[
 Q=S\cup\operatorname{endpoints}(F),\quad
 e_Q=\|P_0|_Q-P_1|_Q\|_{TV},\quad
 A_F=\prod_{e\in F}(1+e^{2K_e}).                           \tag{2}
\]

TV has the one-half L1 convention. Fourier inversion of (1) yields

\[
 \boxed{\|L_0^{(1)}-L_1^{(1)}\|_{TV}
       \le {W^2\over V_0}(A_F+1)e_Q,\qquad
 \|L_0^{(2)}-L_1^{(2)}\|_{TV}
       \le {2W^2\over V_0}(A_F+1)e_Q.}                   \tag{3}
\]

Superscripts mean one or two marked replicas restricted to F, not moments. Both right sides can be clipped at one. For clarity, before normalizing, summing the Fourier error over parity patterns and marks gives at most 2 W^2 A_F e_Q in L1. The normalization error is at most |V_1-V_0|<=2W^2 e_Q. Divide by V_0 and then by two to prove the first inequality. The second follows by the product-measure TV inequality. Any identical independent decoration is a Markov kernel and does not increase TV. There is no inversion of a rare endpoint probability in this source-averaged comparison.

For the actual free outer box and the critical infinite state, an additional finite Ising bound is

\[
 \boxed{e_Q\le\min\{1,\sum_{x\in Q}m_{\Lambda_R}^{+}(x)\}.}              \tag{4}
\]

Here m_Lambda^+ is the plus-boundary magnetization with every exterior nearest-neighbour spin set to plus one. To prove (4), condition an infinite Gibbs sample on its exterior spins. On Lambda_R, couple that conditional state and the free state between the same all-plus and all-minus states using the monotone heat-bath coupling. Missing exterior fields in the free state lie between the extreme fields. Whenever the extremes agree on Q, both middle samples agree there. For each x, the probability that the extreme spins differ is (E sigma_x^+ - E sigma_x^-)/2=m_Lambda^+(x). A union bound proves (4). Mixing over the exterior preserves the two required marginals. At criticality the right side tends to zero for FIXED Q, by the established continuity input.

The finite expectations in (4) can be computed or independently bounded, but a Monte Carlo standard error is not such a rigorous upper bound. Moreover A_F grows exponentially with |F|. Equations (3)--(4) are intentionally conservative, fixed-support bounds. They do NOT justify setting R equal to a fixed multiple of a growing source scale N, and are not claimed to certify the previous L=4N simulations.

## 3. Finite sources do not create an infinite current component

Let ell_0 be the limiting sourceless odd law. For fixed a,b choose any finite simple lattice path gamma from a to b, taking gamma empty for a=b, and define

\[
 R_\gamma(\xi)=\prod_{e\in\gamma}t_e^{1-2\xi_e}.
\]

On each finite graph containing gamma, toggling gamma is a bijection from sourceless parities to parities with boundary a triangle b. The graphical weights give

\[
 \boxed{E_{\ell_0}R_\gamma=G(a,b),\qquad
 E_{\ell^{ab}}H(\eta)
 =\frac{E_{\ell_0}[R_\gamma(\xi)H(\xi\triangle\gamma)]}{G(a,b)}.}       \tag{5}
\]

Pass to the infinite law first for cylinder H, using (1), then by equality of probability measures for any bounded measurable H. G(a,b)>0 by the positive path lower bound. The density is bounded for this fixed path, since prod_gamma t <=R_gamma<=prod_gamma t^(-1). Formula (5) is independent of the chosen path. Omitting R_gamma would give the wrong sourced law; an exact triangle guard is recorded below. Its constants are NOT uniform in a path length tending to infinity.

Given two odd configurations, total current support has the law

\[
 (\eta_1\cup\eta_2)\cup\zeta,
 \qquad \zeta_e\ \text{independent Bernoulli}(t_e^2).      \tag{6}
\]

The auxiliary zeta is generated on all edges; its values on forced odd edges have no effect. Indeed, an even-conditioned current vanishes on edge e with probability 1/cosh K_e, so two even currents vanish together with probability sech^2 K_e=1-t_e^2. This holds in the infinite law by the finite-dimensional conditional representation.

Start with two independent sourceless parities and the same zeta. ADS says their decorated graph has only finite components at criticality. Tilt by the two bounded path densities in (5), then toggle the two finite paths. Tilting preserves an almost-sure event. Changing finitely many edges in a locally finite graph whose components are all finite cannot produce an infinite component: the changed edges can join only finitely many of those finite components. This proves that (6) under each fixed pair of sources has only finite components. Averaging over finitely many endpoint pairs keeps that property. The odd union is a subgraph, so its components are finite too.

This argument includes the COMPLETE sourced graphs and their loops. It does not assert that the laws of the entire infinite graphs are close in TV, nor does it use an unproved monotone coupling of odd graphs under volume inclusion.

## 4. A full rooted-geometry limit, stronger than cylinder convergence

Let B=S union endpoints(E_*). Record the four marks and all coloured odd-union components touching B, retaining their vertex sets and the red/blue edge labels. Call this object X_R in a finite outer box and X_infinity in the preceding infinite source law. Components containing vertices of B with no incident odd edge are singleton components and are retained.

**Theorem 1.** At the exact three-dimensional critical coupling, for each FIXED finite source and connector set,

\[
 \boxed{\|\operatorname{Law}(X_R)-\operatorname{Law}(X_\infty)\|_{TV}
                \longrightarrow0\quad(R\to\infty).}      \tag{7}
\]

The same statement holds with the complete decorated components and their odd/optional labels included.

**Proof.** By Section 3 the limit object is finite almost surely. The space of finite labelled rooted graphs on the fixed countable lattice is countable. For any fixed possible outcome x, the event X=x is a cylinder: prescribe the marks, the internal coloured edges of its finite vertex sets, and absence of both odd colours on every edge leaving those sets. There are finitely many such boundary edges. The same description holds in every sufficiently large finite outer box. Equation (1) therefore gives P(X_R=x)->P(X_infinity=x). Pointwise convergence of probability masses to a distribution of total mass one on a countable space implies L1 convergence: choose a finite set of outcomes carrying all but epsilon of the limiting mass and sum there first. This proves (7). For the decorated version use (6) in the cylinder argument and finiteness of its components. QED.

In particular the prior quantities theta, C_(1,J), C_(2,J), and the source-separated direct-adjacency probability all have genuine thermodynamic limits, since they are bounded functions of X. For C_2 all third components touching a candidate optional edge are known, precisely because BOTH endpoints of every edge in E_* are seeds. Mandatory paths may leave the observation region and return; they are not truncated in X.

Combining this with the rechecked same-source corridor certificate gives

\[
 \delta_\infty\ge3 C_{k,J,\infty},\qquad
 C_{k,J,\infty}=\lim_{R\to\infty}C_{k,J,R}.               \tag{8}
\]

The fourth defect itself also converges directly by finite-source spin moments. Thus the earlier limsup_R in the sufficient O3 criterion can be replaced by an ACTUAL limit without a Gaussian or selected-scale premise. This theorem addresses the outer-volume limit only. A lower bound uniform in the independently growing source scale N remains unproved.

## 5. Monotone cylinder envelopes give finite boundary certificates

Raw odd-edge occupation need not increase with the outer domain. Instead use an event certifying that all needed connectivity has already been determined. Let Lambda_r contain B, with internal nearest-neighbour edges F_r and inner boundary partial_in Lambda_r. In the restriction of Omega to F_r let E_r be the event that NONE of the components touching B meets this inner boundary. It depends only on F_r. Define Psi_(k,J;r) by the old corridor rule using the restricted components, for k=1 or 2, still allowing only optional edges in E_*.

On E_r every relevant full component is confined to Lambda_r and the restricted value equals the true value Psi_(k,J). Moreover E_r increases with r, and tends to one almost surely, by Section 3. Accordingly

\[
 \Psi_r^-:=1_{E_r}\Psi_{k,J;r},\qquad
 \Psi_r^+:=\Psi_r^-+1_{E_r^c}
\]

satisfy the POINTWISE nested envelopes

\[
 \boxed{0\le\Psi_r^-\uparrow\Psi_{k,J},\qquad
             1\ge\Psi_r^+\downarrow\Psi_{k,J}.}           \tag{9}
\]

The monotonicity is of these trapping certificates under restriction of one configuration, not of the finite-volume probability measures. A restricted component cannot leave Lambda_r without reaching its inner boundary; once trapped it remains exactly that component at every larger r. This proves (9), including loops and paths outside the optional observation set.

For a finite outer box Lambda_R containing Lambda_r, compute

\[
 a_{R,r}=E_{w,R}\Psi_r^-,\qquad b_{R,r}=P_{w,R}(E_r^c).
\]

Let epsilon_(R,r) be the right side of the TWO-replica estimate (3), using F_r and either the exact local spin TV distance or its upper bound (4). Then

\[
 \boxed{\max(0,a_{R,r}-\epsilon_{R,r})
       \le C_{k,J,\infty}
       \le\min(1,a_{R,r}+b_{R,r}+\epsilon_{R,r}).}          \tag{10}
\]

Both envelopes are [0,1]-valued cylinder functions, so the same epsilon suffices for each expectation. For any requested fixed-source tolerance, first choose r with P_infinity(E_r^c) small, then choose R so that epsilon_(R,r) is small. This gives arbitrarily tight brackets in principle. No effective radius bound uniform in N is provided. The root radius can grow with the source separation, and the Fourier/plus-boundary cost can be very large.

A sufficient fully finite certificate for a positive infinite-volume defect at a given source is a_(R,r)>epsilon_(R,r), since (8) then implies delta_infinity>=3(a-epsilon). Proving such a gap uniformly for w_(N,x)=f(x/N), with controlled r_N and R_N, is a concrete remaining task. The previous Markov-chain samples give neither rigorous a lower intervals nor the error bound in (10), and are not retrospectively promoted to certificates.

## 6. A sharper separation budget controls the lost DEFECT, not the discarded samples

The previous diagnostic bounded the probability excluded by the all-six-distances mask J_r by 2 A_r+4 B_r, with A_r the within-source-pair close probability and B_r the close probability of two independent endpoint marginals. There is a smaller, direct defect estimate.

Let pi_x=w_x F_x/V, F_x=E(M sigma_x), and B_r=sum_(dist(x,y)<r) pi_x pi_y. The finite fourth-current identity implies for every four marked labels, including repetitions,

\[
 0\le-\tfrac12\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
       \le G(a,c)G(b,d),                                  \tag{11}
\]

and likewise for the other pairings. Define delta_(J_r) using the original denominator V^2 and the symmetric mark mask, as in the diagnostic. For the contribution with dist(a,b)<r, use the CROSS pairing on the right of (11). Sum over c,d to obtain at most B_r. There are six possible close marked pairs. Hence

\[
 \boxed{0\le\delta-\delta_{J_r}\le\min\{\delta,6B_r\}.}   \tag{12}
\]

The minimum with the previous 2A_r+4B_r bound may also be taken. Formula (12) does NOT bound P(J_r=0). For n=8 independent equal-weight spins and r smaller than a lattice spacing, each sourced pair repeats its endpoint, so P(J_r=0)=1, while 6B_r=3/4; the lost defect is only 1/8, consistent with (12). This guard prevents replacing a defect-weighted estimate by an endpoint-probability estimate.

If a separately established source/potential estimate gives max_x pi_(N,x)<=C N^(-3), lattice counting yields

\[
 \delta_N-\delta_{N,J_{\rho N}}
       \le C'(\rho+N^{-1})^3.                            \tag{13}
\]

For example bounded smooth w_N=f(x/N), V_N>=c N^3 chi_N and max F_(N,x)<=C chi_N on its support imply this endpoint bound. These growth/potential estimates are EXPLICIT additional premises, not new all-scale critical results. A hypothetical uniform positive delta would then survive a sufficiently small fixed separation fraction rho. This neither proves such a delta nor validates the specific rho=1/2 used in the finite diagnostic. The advantage is that no within-pair short-distance singularity is needed to bound the defect lost near colliding marks.

## 7. Guards, verification and route decision

A sourced odd graph is not a monotone percolation configuration under domain enlargement. On a single edge joining fixed source sites 0,1, the edge is odd with probability one. Embed it as one side of a square with every t_e=1/2. The sourced parity now chooses the direct edge with probability t/(t+t^3)=4/5. Both are induced subgraphs of the square. Therefore local edge occupation can DECREASE when a free domain grows. This does not disprove Theorem 1; it explains why its proof uses cylinders and no-infinite-component input instead of monotone odd-graph coupling.

Also on a triangle at t=1/2, sourceless parities are the empty graph and full triangle with probabilities 8/9 and 1/9. Toggling the direct source path without its likelihood would predict direct-edge probability 8/9, while the correct sourced law gives t/(t+t^2)=2/3. The exact finite checker verifies the path density, Fourier inversion, all repeated marks, full marked cylinder laws, explicit local-TV costs, trapping envelopes and the six-pair leakage estimate. It separately checks plus/free boundary comparison on finite ambient graphs. Those regressions do not prove the ADS theorem, do not simulate beta_c exactly, and do not supply a large-scale radius tail.

This is a route reassessment rather than another contact constant: the diagnosed outer-volume gap is now reduced to a finite trapping-probability and spin-boundary error certificate, and the infinite source-contact observable is defined with its genuine limit. It remains possible that these bounds are too expensive at growing source scale. Stop before extending this fixed-source theorem automatically into another family of auxiliary generalizations. The next substantive input must bound the marked radius/boundary budget at the scale needed for a positive contact estimate, or replace the adjacency premise by a demonstrably more tractable native mechanism. Pure-power normalization, full scaling-limit uniqueness, OS obligations and conformal covariance remain open. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
