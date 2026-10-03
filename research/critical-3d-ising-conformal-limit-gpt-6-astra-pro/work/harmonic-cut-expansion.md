# A positive harmonic-cut expansion for connection probability

Research date: 2026-10-04. Read baseline: `2b2f569b13b0a804ce06b4d50893c8fb9e0fb477`. The preceding even-bridge formula counts a connected configuration once for every pair-separating bridge. Here harmonic voltage allocates a total mass of one across its separating cuts. Single-edge cuts give resistance-normalized bridges; larger cuts account positively for cycles. The resulting finite identity is exact, not a Taylor expansion or a critical estimate. Its Ising application is in `electrical-source-contact.md`.

## 1. Finite network and the information retained

Fix a finite graph, a set B of forced open edges, and two marked vertices x,z. Conditional on this base, all other edges are independent Bernoulli variables with probabilities 0<=p_e<1. Edges with p_e=0 may be removed. The occupied support is Omega=B union omega. A further random base, including random marked vertices and probabilities, is allowed by conditioning first. The law of that base is held fixed in every insertion below.

Let A and D be the components of x,z in B. If A=D, connection is already certain; this event will contribute a separate probability theta_0 after averaging the base. Otherwise retain A and D as the two terminal cores. In all electrical computations contract EVERY connected component of B, not just A,D. Each remaining occupied edge e has a positive auxiliary resistance r_e. Parallel edges remain separate, and loops after contraction have zero voltage drop. The r_e may depend on the frozen base, but not on which optional edges are open. They are not the physical Ising couplings.

For a connected occupied component containing both cores, let v be the unique harmonic voltage with v(A)=0 and v(D)=1. Solve the finite Dirichlet linear system with edge conductances 1/r_e. Its coefficient matrix is positive definite after the terminal vertices are fixed: the energy is zero only for constants on a connected graph, and the zero terminal boundary removes that possibility. Extend v constantly over every contracted core. Components not containing the marked vertices are irrelevant to this voltage problem.

The maximum principle gives 0<=v<=1. For any level h in (0,1) not equal to a vertex voltage, the sublevel and superlevel parts of the common component are BOTH connected. To verify this, suppose a sublevel component omits A. It contains neither terminal. Summing the harmonic equations over it gives zero, whereas every edge leaving it carries a strictly negative outward voltage difference. There is at least one such edge by connectedness, a contradiction. The argument for the superlevel part is the same. This proof also covers plateaus, dangling branches and parallel edges; excluded levels form a finite set of zero Lebesgue measure.

Thus each such level defines exactly two connected sides S_h,T_h, and a nonempty cut F_h consisting of all occupied edges between them. No forced edge can lie in F_h, because v is constant on each forced component. Removing F_h separates exactly the two marked components S_h,T_h; unrelated components are unchanged.

## 2. The disconnected-side functional

Suppose instead that the sampled support Omega is disconnected between x,z. Write S=C_Omega(x), T=C_Omega(z), and I(S,T) for the ambient edges joining these two components with p_e>0. Every edge of I is currently absent and unforced.

For any nonempty subset F of I, insert precisely those edges. The new marked component is S union T. Compute its harmonic voltage v^F using the SAME forced components and auxiliary resistances. Define the voltage separation interval

\[
 d_F(Omega)=\left[\min_{j\in T}v_j^F-\max_{i\in S}v_i^F\right]_+\in[0,1].
 \tag{1}
\]

This is exactly the Lebesgue measure of levels whose cut sides are the original S,T and whose cut edges are F. Some F have d_F=0; they are not thrown away by an approximation, but have no associated level interval. Set

\[
 W_k(Omega)=\sum_{\substack{F\subset I(S,T)\\|F|=k}}
              d_F(Omega)\prod_{e\in F}{p_e\over1-p_e},\qquad
 W_{\le m}=\sum_{k=1}^m W_k.
 \tag{2}
\]

The sum is finite and nonnegative. It is potentially exponential in the number of interface edges. No efficient large-volume enumeration is asserted.

## 3. Exact expansion and every finite truncation

Let theta=P(x connected to z in Omega) and theta_0=P(A=D), where the probability includes any frozen-base mixture. Let E_dis denote the UNNORMALIZED expectation E[1_(x not connected to z) ...]. Then

\[
 \boxed{\theta-\theta_0=\sum_{k\ge1}E_{dis}W_k.}
 \tag{3}
\]

More specifically, for each k,

\[
 \boxed{E_{dis}W_k
 =E\left[1_{\{x\leftrightarrow z,\ A\ne D\}}
                 \int_0^1 1_{\{|F_h|=k\}}dh\right].}
 \tag{4}
\]

**Proof.** Work conditional on the base with A!=D. A connected support Omega^+ and a level h define connected sides S,T and a cut F as above. Delete all of F to get a disconnected support Omega^-. Conversely, a disconnected support, a nonempty interface subset F and a level in the interval (1) uniquely recover this connected support and this cut. All other edges are retained, including optional edges in unrelated components. The ratio of the two product probabilities is exactly

\[
 {P(Omega^+)\over P(Omega^-)}=\prod_{e\in F}{p_e\over1-p_e}.
 \tag{5}
\]

Integrating over the level and summing the finite configurations gives (4). For every connected support, the measures of all its level intervals sum to one. Sum (4) over k, then average the base. Bases with A=D contribute theta_0 and have no disconnected preimage. This proves (3). QED.

The proof uses only a finite Dirichlet problem, the maximum principle and a product-measure change of variables. It assumes neither curvature of a reliability polynomial nor an upper bound on pivotal multiplicity. The usual harmonic-voltage and effective-resistance conventions are those of Doyle--Snell, *Random Walks and Electric Networks* (arXiv:math/0001057); the needed finite facts are derived here. No literature-wide novelty for a general network identity is claimed.

For theta<1 let c_m=E[W_(<=m) | disconnection]. Rearranging the nonnegative truncation of (3) gives

\[
 \boxed{\theta\ge {\theta_0+c_m\over1+c_m},\qquad m\ge1.}
 \tag{6}
\]

For the full sum c_infinity, (6) is equality. If theta=1, conditional disconnection is not defined; (3)--(4), not (6), are the valid formulation. The whole expansion has a fixed value independent of r, while a truncation can depend on r. Any deterministic choice, or a choice fixed by the base, gives a valid lower bound. Arbitrary support-dependent changes of resistance during the insertion are NOT covered by the proof.

## 4. Single-edge term: effective resistance instead of bridge multiplicity

For F={e}, orient e={i,j} with i in S and j in T. In the separate components, with their forced subgraphs contracted, let R_S(A,i) and R_T(j,D) be effective resistances. Use value zero if the endpoint already belongs to its terminal core. They are finite because each component is connected. Inserting e puts the two access networks and its resistance in series, so

\[
 R_{eff}(Omega+e)=R_S(A,i)+r_e+R_T(j,D),
\]

\[
 \boxed{d_{\{e\}}(Omega)
 ={r_e\over R_S(A,i)+r_e+R_T(j,D)}.}
 \tag{7}
\]

To check the series assertion, a unit current from A to D must traverse e and has unit net flux through each access network. Minimizing its quadratic energy separately on the two sides gives the sum of their effective resistances and r_e. Under unit voltage the total current is 1/R_eff, and the drop on e is r_e/R_eff. The maximum principle on each side places its extreme voltage at the endpoint of e, so this drop equals (1).

Let B_sep(Omega) be the optional bridges which separate the terminal cores. Each such bridge carries the same total current. Their disjoint series energies sum to at most the whole effective resistance, giving

\[
 \boxed{E_{dis}W_1
 =E\left[1_{\{x\leftrightarrow z,\ A\ne D\}}
              {\sum_{e\in B_{sep}}r_e\over R_{eff}(Omega)}\right]
 \le\theta-\theta_0.}
 \tag{8}
\]

The numerator is a resistance sum, not merely the number of bridges. Formula (8) can also be read directly from (4): single-edge level intervals are exactly the voltage drops across those bridges. It automatically gives each connected configuration total single-edge weight at most one, even if it has arbitrarily many bridges.

If the graph is a forest, contracting its forced components preserves a forest. The terminal connection has a unique optional path; all of its resistance lies on separating bridges. Therefore W_1 alone is exact: theta=theta_0+E_dis W_1. More generally this holds whenever all the nonzero terminal voltage drops are on separating bridges. Cycles off the conducting path do not matter. On general graphs, all larger-cut terms remain nonnegative and supply the missing mass.

## 5. Exact examples and limitations

For a path of L edges, empty forced base and distinct terminal endpoints, all optional probabilities p, theta=p^L. A disconnected configuration with any interface has exactly one missing path edge. Its inserted bridge has separation interval 1/L for unit resistances. Consequently

\[
 E_{dis}W_1=L(1-p)p^{L-1}{p\over1-p}{1\over L}=p^L.
 \tag{9}
\]

The raw conditional bridge count is L, but the resistance-normalized expression loses no factor at all. This example is exact for every L, not a large-L extrapolation. It does not claim a uniform bound on the old bridge count.

For a square with empty forced base and opposite terminals, all optional probabilities p,

\[
 \theta=2p^2-p^4,\qquad E_{dis}W_1=2p^2-2p^4,\qquad
 E_{dis}W_2=p^4.
 \tag{10}
\]

The fully open square has no bridge. Its positive contribution is supplied by two-edge level cuts, not a sign-changing remainder. At p=1/4 these are 31/256, 30/256 and 1/256. This is a conditioned Bernoulli example, not the complete Ising source mixture.

A triangle with one terminal at vertex 0 and a tail from vertex 2 to the other terminal has a useful metric check. At optional probability 1/4 on all four edges, theta=19/256 for every resistance choice. With triangle resistances one and tail resistances 1/2,1,4, the single-edge masses are 129/1792,93/1280,33/448 respectively. The higher-cut masses change correspondingly. The auxiliary metric can improve a truncation without changing the physical probability. No scale-uniform optimal metric is identified.

The expansion is an exact accounting of connection, not a positive lower bound uniform in graph size. A critical application still needs a lower bound on one of the explicit disconnected-side functionals. Native adjacency alone does not bound (7) below: access resistance can be large. Weak occupation-measure convergence does not by itself control either access resistance or the voltage separation intervals of multi-edge cuts.

## 6. Evidence

The standalone checker obtains the connected-side level-cut masses and disconnected-side insertion masses independently. It solves Dirichlet systems and the two access problems with exact rational arithmetic, verifies each cut cardinality separately, and checks connectivity of both cut sides. Conditional bases include contracted cycles, parallel edges, hidden components and zero-probability edges. A cubic Bernoulli cell includes all 4,096 optional supports at p=1/9 and positive terms through cut order six; it is not an all-parity Ising calculation on that cube.

A separate physical-source calculation enumerates both original parity sets and their marks, averages these network identities, and compares the connection probability with direct Ising fourth moments. Direct spin partitions on every induced graph independently reconstruct the entire disjoint component-pair law. All multiplicity sums are analytical parity sums, never truncated currents. The report and script are linked from the application ledger. The all-size claims rely on the proof, not finite tests or an independent-agent/proof-assistant certification.
