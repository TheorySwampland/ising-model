# Exact edge-deletion response through a dipole

Research date: 2026-10-08. A finite deterministic edge deletion admits an exact sum of auxiliary two-point responses. Each summand vanishes for a bridge deletion. The integrated deletion mean is bounded by the number of ambient cycles destroyed. These identities may be applied to each charge-stopping record, but they do not control the averaged critical cost or the size of the stopping core.

## Finite deletion identity

Let \(G=(V,E)\) be a finite free Ising graph with \(0<t_e=\tanh J_e<1\). Let \(W\subseteq E\) be a fixed cooling window and enumerate a deterministic set \(F=\{e_1,\ldots,e_m\}\). All deletions retain vertices. Put
\[
H_0=G,\qquad H_j=G\setminus\{e_1,\ldots,e_j\},\qquad
e_j=\{u_j,v_j\},\qquad g_j=G_{H_j}(u_j,v_j).
\]
Write \(\Psi_0(H)\) for the vacuum residue partition function with edge degree \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). Define
\[
D_W^H=\sum_{f\in W\cap E(H)}t_f\partial_{t_f},\qquad
M_H=D_W^H\log\Psi_0(H),\qquad
\lambda_j=\frac{2t_{e_j}g_j}{1+t_{e_j}g_j}.
\]
The normalized Ising high-temperature polynomial \(P_0\) satisfies \(\Psi_0=P_0^2\). Adding one edge gives
\[
P_0(H_{j-1})=P_0(H_j)(1+t_{e_j}g_j),
\qquad
\frac{\Psi_0(H_{j-1})}{\Psi_0(H_j)}=(1+t_{e_j}g_j)^2.
\tag{1}
\]
Differentiating and telescoping therefore proves
\[
\boxed{
\mathcal M_W(F):=M_G-M_{G\setminus F}
=\sum_{j=1}^m\lambda_j
\left[\mathbf1_{\{e_j\in W\}}+D_W^{H_j}\log g_j\right].
}
\tag{2}
\]
If \(g_j=0\), the corresponding summand is defined as zero. The endpoints are then disconnected in \(H_j\), and their correlation remains identically zero under changes of its positive couplings. Equivalently, \(e_j\) is a bridge of \(H_{j-1}\). Each nonzero summand is nonnegative by ordinary GKS, and
\[
0\le\lambda_j\le\frac{2t_{e_j}}{1+t_{e_j}}<1.
\tag{3}
\]
The strict local coefficient in (3) does not discount the entire cost: the bracket in (2) contains a possibly large two-point response on the remaining graph.

## Auxiliary source interpretation

For \(g_j>0\), introduce only for this calculation the clock dipole \(p_j=\mathbf1_{u_j}-\mathbf1_{v_j}\) on \(H_j\). Its normalized character is \(c_{p_j}=g_j\). Let \(\pi_f^{(j)}\) be the probability that \(f\) carries nonzero residue in its source-flow component, and let
\[
a_f^{(j)}=\mathbb E_{\nu_{H_j}^0}h(r_f)
=\frac{2t_f}{1-t_f^2}\bigl[G_{H_j}(f)-t_f\bigr].
\]
The [spatial clock derivative theorem](clock-flow-screening.md#spatial-derivative-theorem), converted to tangent coordinates, gives
\[
0\le D_W^{H_j}\log g_j
\le\sum_{f\in W\cap E(H_j)}(2-a_f^{(j)})\pi_f^{(j)}
\le2\sum_{f\in W\cap E(H_j)}\pi_f^{(j)}.
\tag{4}
\]
Thus (2) expresses deletion response through auxiliary source transport between the endpoints of the deleted edges. No original source coefficient is changed. When \(F\) is the queried set of a record from the [charge-stopping law](../work/charge-stopping-core.md), (2) and (4) apply with that record held fixed. They introduce no terminal-core conditioning and no assertion about the averaged auxiliary transport.

## Integrated bound

For \(u\ge0\), cool \(t_e(u)=t_e(0)e^{-u\mathbf1_{\{e\in W\}}}\), with \(F\) fixed, and set
\[
C_F(u)=\log\frac{\Psi_{0,u}(G)}{\Psi_{0,u}(G\setminus F)}.
\]
Then
\[
-C_F'(u)=\mathcal M_W(u,F)\ge0.
\tag{5}
\]
Let \(c(H)\) count all connected components, including isolated vertices, and let \(b_1(H)=|E(H)|-|V(H)|+c(H)\). The number of nonbridge deletions in any ordering of \(F\) is
\[
r_F=b_1(G)-b_1(G\setminus F)
=|F|+c(G)-c(G\setminus F).
\]
Bridge factors in (1) equal one. Since every remaining factor is at most \((1+t_{e_j}(u))^2\), for every \(\tau\ge0\), nonempty \(F\), and \(t_* =\max_{e\in F}t_e(0)\),
\[
\boxed{
0\le\int_0^\tau\mathcal M_W(u,F)\,du
=C_F(0)-C_F(\tau)
\le C_F(0)\le2r_F\log(1+t_*).
}
\tag{6}
\]
For \(F=\varnothing\), every quantity is zero. The rank \(r_F\) counts cycles of the ambient graph destroyed by deletion; it does not count cycles contained in the queried edge set. In particular, \(r_F\) can equal \(|F|\) even when \(F\) itself is a tree, if deleting \(F\) leaves the ambient graph connected.

The bound is integrated and gives no endpoint estimate by itself. For a cycle of length \(n\), a single deleted edge, a common tangent \(t\), and cooling of the whole cycle,
\[
C_F(0)=2\log(1+t^n),\qquad
\mathcal M_W(0,F)=\frac{2n t^n}{1+t^n}.
\tag{7}
\]
Taking \(t=e^{-a/n}\) with fixed \(a>0\) keeps the first quantity fixed while the second grows linearly in \(n\). This varying-coupling example only distinguishes an integrated bound from an endpoint bound; it is not a critical-cubic obstruction.

## Scope

All statements concern finite graphs and deterministic edge deletions. A stopping record supplies such a deletion atom by atom. The original four source profiles and their normalization remain fixed, and stopping records remain distinct from terminal cores. No source-scale estimate follows without additional control of the auxiliary dipole responses in (2) or (4). No numerical scan, navigation edit, or commit is used.
