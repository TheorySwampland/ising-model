# The collision component is close to its odd graph

Research date: 2026-10-08. For the four original smooth nonnegative profiles with pairwise disjoint compact supports, every vertex of the actual critical collision component lies within \(A\log R\) of an odd-current edge in that same component, except on an event of probability \(O(R^{-1})\). The result reduces the remaining spatial problem to a chain of nearby odd components. It does not prove source-scale tightness or a nonzero continuum fourth deficit.

## Statement

Retain \(w_{i,R}(x)=b_Rf_i(x/R)\), with the fixed nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), \(f_i\ge0\), and arbitrary \(b_R>0\). Use the prescribed three-dimensional nearest-neighbor critical free state and the actual joint law of \(K\) and its internal total-current record from [four-charge-flow.md](four-charge-flow.md). Define
\[
B(k)=\{e:k_e\text{ is odd}\},\qquad
\mathcal B_K=\{v\in K:v\text{ is incident to an edge of }B(k)\}.
\tag{1}
\]
These are all vertices incident to odd-multiplicity edges within \(K\), including attached vacuum odd components. They are not merely the four vertices of odd degree.

Let
\[
\rho=5\tanh^2\beta_c<1,\qquad
A>\frac{19}{|\log\rho|},\qquad h_R=\lceil A\log R\rceil.
\]
The strict inequality for \(\rho\) is the [verified plane-comparison input](four-charge-flow.md#cycle-suppression). For all sufficiently large \(R\),
\[
\boxed{
\nu_{R,\mathrm{crit}}
\bigl(K\not\subseteq\mathcal N_{h_R}(\mathcal B_K)\bigr)
\le C/R,
\qquad
\mathcal N_h(S)=\{z:\operatorname{dist}_\infty(z,S)\le h\}.
}
\tag{2}
\]
The constant depends only on the fixed profiles and model. No source profile or joining normalizer changes.

The point estimate underlying (2) holds uniformly in every \(z\in\mathbb Z^3\) and integer \(h\ge1\):
\[
\boxed{
\begin{aligned}
&\nu_{R,\mathrm{crit}}
\bigl(z\in K,\operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)\\
&\qquad\le
\frac6{5(1-\rho)}\frac{2\mathcal M_{4,R}}{D_R}\rho^h
\le CR^3\rho^h,
\end{aligned}
}
\tag{3}
\]
where \(\mathcal M_{4,R}=\langle M_1M_2M_3M_4\rangle\) and \(D_R=-\kappa(M_1,M_2,M_3,M_4)>0\).

## Exact parity reduction

For a finite positive graph, write the residue flow as
\[
r=b+2a\pmod4,\qquad a_e,b_e\in\{0,1\},\qquad
p=\sum_{i=1}^4\mathbf1_{x_i}.
\]
Then
\[
\partial b=\{x_1,x_2,x_3,x_4\},\qquad
\partial a=(-p-\operatorname{div}b)/2\pmod2.
\tag{4}
\]
The conditional \(a\)-weight is one on odd edges \(B=\{b=1\}\) and \(u_e=t_e^2\) on their complement, where \(t_e=\tanh J_e\).

Contract the components of \(B\), including isolated vertices, to a multigraph \(H_B\). Every complement edge is retained; loops and parallel edges matter. Summing the internal bits on \(B\) gives exactly
\[
2^{|B|-|V|+c(B)}\mathcal H_{T_B}(H_B;t^2),
\quad
\mathcal H_T(H;u)=\sum_{\partial\eta=T}\prod_eu_e^{\eta_e},
\quad
T_B=\{C:|C\cap\{x_1,x_2,x_3,x_4\}|/2\text{ is odd}\}.
\tag{5}
\]
Thus \(T_B\) is empty when all marks lie in one odd component, or consists of the two odd components containing two marks each. A quotient loop contributes \(1+t_e^2\). These formulas retain the original independent endpoint weights and the exact charged partition normalization; the complete derivation is in [the companion note](../msg/residue-parity-response.md).

The quotient need not have bounded degree. Two long odd rails with \(N\) even rungs yield \(N\) parallel quotient edges and bridge correlation \(\tanh(N\operatorname{arctanh}u)\to1\). Therefore the small number \(5t_c^2\) cannot be applied directly as a uniform subcriticality bound on that quotient.

## Vacuum exploration and the joining cost

The proof of (3) uses an auxiliary law: choose endpoints with weight proportional to \(\prod_iw_i(x_i)\langle\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}\rangle\), then sample currents with sources \((S,\varnothing)\), where \(S\) is the four-point source set. Before joining is imposed, the support conditional on \(b\) has the exact weight
\[
2^{c(B\cup\omega)}
\prod_{e\in\omega}\bigl(\cosh(2J_e)-1\bigr),
\qquad \omega\subseteq E\setminus B.
\tag{6}
\]
This is vacuum FK-Ising with \(B\) forced open and complement coupling
\[
L_e=\tfrac12\log\cosh(2J_e),\qquad \tanh L_e=t_e^2.
\]
There is no remaining source condition in (6). Conditioning this auxiliary law on all four sources joining returns exactly the original endpoint-and-total-current law, with joining probability \(D_R/(2\mathcal M_{4,R})\).

Fix \(z,h\) and use the open cube \(\Lambda_h(z)=\{v:|v-z|_\infty<h\}\). Under (6), reveal the complete FK clusters of every odd-edge vertex in this cube. On the event in (3), the marked component \(K\) avoids the entire revealed union. The remaining cube has no forced odd edge and its deleted holes have free boundary. Since every source is incident to an odd edge, \(K\)'s connection from \(z\) to its sources must exit the cube.

Maximal wired outer boundary bounds this remaining crossing probability by plus-boundary Ising magnetization with \(\tanh L_c=t_c^2\). The fixed plus spins are the external neighbors at distance \(h\), with coupling \(L_c\) retained on crossing edges. Its positive high-temperature path expansion gives
\[
\mathbb P_{\rm aux}
\bigl(E_4,z\in K,\operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)
\le\sum_{n\ge h}6\cdot5^{n-1}t_c^{2n}
=\frac6{5(1-\rho)}\rho^h.
\tag{7}
\]
The estimate is uniform in the odd graph, the revealed clusters, and the endpoints. It is proved in the original cubic geometry after the local odd edges have been removed, rather than on the contracted graph.

Dividing by the exact joining probability produces the first bound in (3). To estimate its cost, retain one covariance in each source-star inequality. With \(W_i=\sum_xw_i(x)\), \(C_{ij}=\langle M_iM_j\rangle\), and \(m_R\) the minimum critical correlation over the source diameter,
\[
\mathcal M_{4,R}\le\sum_{ij\mid k\ell}C_{ij}C_{k\ell},\qquad
D_R\ge2m_R^2W_kW_\ell C_{ij},\qquad
C_{k\ell}\le C W_kW_\ell/R.
\]
The three pairingwise cancellations give
\[
\frac{2\mathcal M_{4,R}}{D_R}
\le\frac{C}{R m_R^2}\le CR^3.
\tag{8}
\]
The last step uses the established critical \(m_R\ge cR^{-2}\). Thus no positive continuum amplitude is assumed.

At fixed \(R\), the event depends only on \(K\) and its internal parity record. The established total-variation limit of that record and local spin-moment convergence pass (7)–(8) to the critical state. An infinite exterior odd-graph law is unnecessary.

Finally, the existing escape estimate gives \(\nu_R(K\not\subseteq\Lambda_{R^5})\le C/R\). There are \(O(R^{15})\) possible vertices in that cube. The union bound from (3) costs \(CR^{18}\rho^{h_R}\), which is \(O(R^{-1})\) for the displayed choice of \(A\). This proves (2).

## Geometric consequence

Because \(\mathcal B_K\subseteq K\), equation (2) is also a Hausdorff-distance estimate:
\[
\boxed{
\nu_R\left(
d_{\rm H}^{(\infty)}(R^{-1}K,R^{-1}\mathcal B_K)
>h_R/R\right)\le C/R,
\qquad h_R/R\longrightarrow0.
}
\tag{9}
\]
Consequently, any existing source-scale distributional subsequential limit in the compact-set Hausdorff topology is shared by these two random sets. Their distance functions also differ by at most \(h_R/R\) on the good event, giving the corresponding local closed-set statement. This conclusion supplies no tightness or existence theorem.

On the same good event, the odd components with vertex set \(\mathcal B_K\) form a connected proximity graph when two are linked at distance at most \(2h_R+1\). To see this, follow a nearest-neighbor path in \(K\) and choose a nearby odd-edge vertex at each step. Consecutive choices lie within \(2h_R+1\). The chain may pass through attached vacuum odd components; it need not be a single odd component or a short direct connection between the two source-bearing odd components.

For every \(L\ge0\), this also gives
\[
\nu_R(\operatorname{rad}K>L+h_R)
\le\nu_R(\operatorname{rad}\mathcal B_K>L)+C/R.
\tag{10}
\]
Thus a stronger source-scale escape theorem can now be sought on the odd-component chain, with the even layer contributing only the quantified logarithmic discrepancy.

## Occupation transfer

The good event in (2) gives, simultaneously for every finite vertex set \(V\),
\[
|K\cap V|\le(2h_R+1)^3
|\mathcal B_K\cap V^{+h_R}|.
\tag{11}
\]
Assign each filled vertex to a nearby odd-edge vertex; one such vertex receives at most the number of lattice sites in a cube of radius \(h_R\).

For the previously constructed compact source-excluding thermal shell \(V_R\), the [critical contact theorem](../msg/fourth-monotone-contact.md) consequently implies
\[
\nu_R\left(
|\mathcal B_K\cap V_R^{+h_R}|
\ge\frac{c}{\kappa_R(\log R)^2}
\right)\ge1-C/R.
\tag{12}
\]
The parameter \(\kappa_R\) is the existing thermal staircase parameter. Since \(h_R=o(R)\), the enlarged shell remains inside a fixed compact source-excluding physical region. No rate for \(\kappa_R\) or improvement over deterministic linear odd-path contact in a separating collar is asserted.

## Verification and scope

The exact parity law, conditional FK normalization, exploration with free holes, joining cost, critical record passage, and geometric consequences were independently reconstructed before canonical promotion. The research lead also read the complete companion proof and passed every step. The [independent actual-file review](../msg/residue-parity-response-review.md) passed the complete companion and this final canonical manuscript, including the Hausdorff statement and occupation transfer.

The result controls Euclidean distance to the odd graph, including attached vacuum odd components. It does not bound even-path arclength, give a smaller full-component radius exponent, estimate the probability of the long odd-component chain, or prove a non-Gaussian bulk limit. No numerical experiment, source retuning, navigation edit, or commit was used.
