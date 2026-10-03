# Exact even-bridge insertion and the source-packing boundary energy

Research date: 2026-10-04. Read baseline: `4762072426dc8b56d4044a2166da812ff9f02d77`. This returns from growing populations and weak limits to a local finite-energy operation. It identifies the adjacency of the ACTUAL accepted source-packing pair with pair-separating bridges of the physical TWO-sourced-current experiment. The coefficients, endpoint marks and normalization are exact. A positive critical defect bound is not obtained: native adjacency and conditional pivotal multiplicity still need estimates.

## 1. Three probability objects, kept distinct

Let H=(Vtx,E) be a finite simple graph, with free boundary, zero field and finite ferromagnetic pair couplings K_e>=0. Fix w>=0 nonzero. Write

\[
 M=\sum_xw_x\sigma_x,\quad V=E_H M^2>0,\quad
 D_4=3V^2-E_HM^4,\quad \delta=D_4/(2V^2).
 \tag{1}
\]

Z_H denotes the sourceless CURRENT partition sum, not the spin partition function. With W_K(n)=prod_e K_e^{n_e}/n_e!, define the physical marked two-current probability by

\[
 dP_w(x,y,z,t,n_1,n_2)
 ={w_xw_yw_zw_t\over V^2 Z_H^2}
 W_K(n_1)W_K(n_2)
 1_{\{\partial n_1=x\triangle y,\ \partial n_2=z\triangle t\}}.
 \tag{2}
\]

Equivalently, choose the two ordered endpoint pairs independently with probabilities w_xw_y G_xy/V and w_zw_t G_zt/V, then draw their two sourced currents. Repeated labels cancel in parity source sets but their endpoint marks are retained. Let Omega be the support of n_1+n_2 and let E_meet={x connected to z in Omega}. Each original pair is already internally connected. The standard fourth-Ursell switching identity gives

\[
 P_w(E_{meet})=\delta.
 \tag{3}
\]

The primary source is Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11), together with its finite current conventions (3.8)--(3.10) and Appendix A. Its four-dimensional limiting theorem is not used. The source-weighted version of (3) was already retained in this unit.

Separately, q_H is the marked component law formed from ONE sourced and ONE sourceless current, with the same endpoint mixture. If k_w(S) is its intrinsic connected source weight, current factorization gives

\[
 q_H(S)={k_w(S)Z_{H\setminus S}^2\over VZ_H^2}.
\]

The prior sequential theorem defines the symmetric subprobability

\[
 \nu_H(S,T)=q_H(S){V^S\over V}q_{H\setminus S}(T),
 \qquad S\cap T=\varnothing,
 \tag{4}
\]

of mass 1-delta. Here V^S is recomputed on the induced complement. Zero remaining variance contributes zero without a division by it. For delta<1 let Pi_H=nu_H/(1-delta).

There is a direct interpretation of (4) inside (2). On E_meet^c let S=C_Omega(x), T=C_Omega(z). Their joint SUBPROBABILITY is exactly nu_H. Indeed the internal currents on S have sources xy and empty; those on T have empty and zt; all crossing counts vanish; all other components contribute Z_(H minus (S union T))^2. The resulting weight is k_w(S)k_w(T)Z_(H minus (S union T))^2/(V^2 Z_H^2), precisely (4).

This statement concerns the disjoint sector only. The artificial diagonal-holding completion of nu_H in `sequential-source-packing.md` is NOT identified with the actual connected component law of (2). No independent augmented-cluster sampling is used below.

## 2. Local bridge identity

For e={i,j}, define on a disjoint pair

\[
 A_e(S,T)=1_{\{i\in S,j\in T\}}+1_{\{j\in S,i\in T\}}.
 \tag{5}
\]

The value is at most one. In the physical experiment, call e a PAIR-SEPARATING bridge if it is occupied, and deleting its entire current counts splits the common source component into two components containing {x,y} and {z,t}, respectively. Both marked indices of each pair must stay together. Bridges to sourceless appendages, or bridges which split one of the original source pairs, do not qualify. Let B_e denote this event.

**Theorem 1.** For every edge, including zero couplings by continuity,

\[
 \boxed{P_w(B_e)=\sinh^2 K_e\int A_e(S,T)\,d\nu_H(S,T).}
 \tag{6}
\]

**Proof.** Start from a disjoint configuration of (2) whose source components are S,T and for which A_e=1. Both current counts on e are zero. Keep every other count and all four labels fixed; assign EVEN nonnegative counts to e in both currents, not both zero. The sources of each current are unchanged. The edge is the only occupied edge between S and T and becomes a qualifying bridge. The sum of all insertion weights is

\[
 \left(\sum_{r\ge0}{K_e^{2r}\over(2r)!}\right)^2-1
 =\cosh^2K_e-1=\sinh^2K_e.
\]

Conversely, if B_e occurs, each side of its cut contains an even number of sources of EACH individual current: either its two marked indices or none. The cut-parity identity forces both current counts on e to be even. Removing them therefore preserves each current's sources and uniquely recovers its two separate marked components. This is a bijection after summing the inserted counts. The denominator V^2 Z_H^2 is the same on both sides, since the coupling of the original graph is never changed. This proves (6). QED.

The coefficient is sinh^2 K=tanh^2 K/(1-tanh^2 K), NOT tanh^2 K. The latter is an opening probability conditional on parity; (6) uses open-versus-closed odds. All counts are summed without a multiplicity cutoff. Repeated endpoints within a pair are allowed; if two pairs share a marked endpoint, both sides of (6) vanish for those labels.

For any deterministic real edge weights h_e, linearity gives a weighted identity by multiplying (6) by h_e and summing. Nonnegative h_e are required when interpreting the result as a positive response or a lower-bound mechanism.

## 3. Exact contact-to-defect ratio and what it requires

Put

\[
 B_{sep}=\sum_e1_{B_e},\qquad
 A_K(S,T)=\sum_e\sinh^2K_e\,A_e(S,T).
\]

Equation (6) gives

\[
 \boxed{E_{P_w}B_{sep}=\int A_K\,d\nu_H.}
 \tag{7}
\]

For 0<delta<1 set c_adj=E_(Pi_H) A_K and b_sep=E_(P_w)[B_sep|E_meet]. Then

\[
 \boxed{(1-\delta)c_{adj}=\delta b_{sep}.}
 \tag{8}
\]

If c_adj+b_sep>0, this is the exact ratio

\[
 \boxed{\delta={c_{adj}\over c_{adj}+b_{sep}}.}
 \tag{9}
\]

If both quantities vanish, (8) supplies no ratio: physical connection can already occur through the parity cores without such bridges. At delta=1 use (7), not the undefined accepted law.

In particular, uniform bounds c_adj>=c_0>0 and b_sep<=b_0<infinity on the actual critical source mixture would give delta>=c_0/(c_0+b_0). Neither estimate is proved here. Conversely, on any delta_N->0 sequence, a uniformly bounded b_sep,N forces c_adj,N->0; on a subsequence with c_adj,N bounded below, b_sep,N must diverge. This is a native CONTACT/PIVOTAL alternative, not a consequence of weak occupation convergence.

The previous positive fixed-smoothed contact limits do not give c_adj,N>=c_0. A nearest-neighbor contact sees the lattice scale, whereas those results control smoothing on a larger or fixed macroscopic scale. Also, b_sep is under the source-weighted PHYSICAL connected law, not the q_H law or the reversible holding chain. These qualifications are precisely the two estimates left for this approach.

## 4. Boundary energy of the true deleted source potential

Let

\[
 F_j^S=E_{H\setminus S}[M_{H\setminus S}\sigma_j],
\]

padded by zero on S. Conditional on the first component, the one-visit current identity in the induced complement gives

\[
 {V^S\over V}q_{H\setminus S}(j\in T)={(F_j^S)^2\over V}.
\tag{10}
\]

The cancellation remains valid when V^S=0 by assigning both sides zero. Integrating (5) in (4) proves

\[
 \boxed{\int A_e\,d\nu_H
 ={1\over V}E_{q_H}[1_{i\in S}(F_j^S)^2+1_{j\in S}(F_i^S)^2].}
 \tag{11}
\]

Combining (7) and (11),

\[
 \boxed{E_{P_w}B_{sep}
 ={1\over V}E_{q_H}\sum_{\{i,j\}\in E}\sinh^2K_{ij}
       [1_{i\in S}(F_j^S)^2+1_{j\in S}(F_i^S)^2].}
 \tag{12}
\]

The sum is exactly the edge-boundary contribution of the padded deleted potential to a weighted graph Dirichlet energy. It has zero contribution from edges fully inside or outside S. This identifies a concrete boundary observable using the ACTUAL deleted Ising model. It does not assert that this boundary energy is comparable to the total source-variance loss or to continuum capacity. No signed or Loewner covariance comparison is inserted.

## 5. Exact checks and scope

For one edge with tanh K=1/2 and w=(1,1), delta=5/6, nu assigns mass 1/12 to each ordered singleton pair, and sinh^2 K=1/3. Hence E B_sep=1/18, c_adj=1/3 and b_sep=1/15. Equation (9) gives exactly 5/6. The same example also has nonzero connection through its parity cores, treated in the companion note.

The checker constructs nu from independently enumerated spin partition sums and intrinsic connected-weight recursion on every induced graph. It constructs the physical law in TWO other ways: two separate parity subgraphs followed by independent Bernoulli decorations, and a total-2K-current allocation with zero/positive-even/odd edge classes. The three constructions agree on the entire disjoint component-pair probability table, not only its total mass. Every edge identity and the deleted-potential identity is checked exactly.

These all-finite-graph statements need no selected exponent, Gaussian candidate, or continuum boundary assumption. Their ingredients are standard current weights, the attributed physical fourth-Ursell identity and component factorization. The contribution is the explicit linkage of the accepted-packing contact, actual pair-separating bridges and deleted source-potential boundary energy. No literature-wide novelty or independent-agent/proof-assistant certification is claimed. The original conformal-limit conjunction remains unresolved.
