# Exact entropy cancellation at a neutral articulation

Research date: 2026-10-08. A neutral graph attached at one vertex cancels from the compensated stopping-record entropy, even if the stopping core enters that graph. The cancellation holds for every deterministic charge-stopping query order and for the original four independently summed source weights. It is stronger than cancellation of a bridge-attached spectator from the raw deletion mean: the raw mean can be strictly positive here. An induced cubic plaquette gives equality between its expected exposed degree and deletion mean at any fixed coupling, including the cubic critical coupling. This precludes a uniform fractional discount of the raw cost. It does not rule out a spatial potential or capacity estimate.

## Fixed source law and notation

Work first on a finite free graph. Let
\[
G=S\vee_b N,\qquad
V(S)\cap V(N)=\{b\},\qquad
E(G)=E(S)\mathbin{\dot\cup}E(N).
\tag{1}
\]
Every source weight is supported in \(S\); \(N\) carries no source away from the shared vertex. A source may equal \(b\), and its charge is assigned to the \(S\) piece. All four weights remain fixed throughout the cooling. In particular, the statement applies to the original \(w_{i,R}(x)=b_Rf_i(x/R)\) whenever their supports lie in \(S\). No endpoint reweighting is performed.

Use the charged residue law and stopping algorithm of [charge-stopping-core.md](../work/charge-stopping-core.md). Thus \(\operatorname{div}r=-p\pmod4\), all four charges are \(+1\), and each edge has weight \(t_e^{h(r_e)}\), where \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). A finite window \(W\) cools by \(t_e(u)=t_e(0)e^{-u}\). Write \(W_S=W\cap E(S)\) and \(W_N=W\cap E(N)\).

Let \(\rho_{S,u}\) be the full charged law on \(S\), including the original ordered endpoint tuple, and let \(\nu_{X,u}^0\) be the vacuum law on a graph \(X\). For \(\tau\ge0\), put
\[
B_p^S=D_{\rm KL}(\rho_{S,0}\Vert\rho_{S,\tau}),
\qquad
B_0^X=D_{\rm KL}(\nu_{X,0}^0\Vert\nu_{X,\tau}^0).
\]
The window in \(B_0^X\) is \(W\cap E(X)\). All supports agree at finite \(\tau\).

Let \(\alpha=(\boldsymbol x,F,\eta)\) be the complete stopping record on \(G\), including queried zeros, and let \(\zeta_u\) be its law. Define
\[
F_S=F\cap E(S),\qquad F_N=F\cap E(N),\qquad
S_\alpha=S\setminus F_S,\quad N_\alpha=N\setminus F_N,
\]
where deletion removes edges and retains vertices. Write
\[
\mathcal K_G=D_{\rm KL}(\zeta_0\Vert\zeta_\tau),\qquad
\mathcal E_G(\alpha)=B_0^G-B_0^{G\setminus F}.
\tag{2}
\]
No terminal block core is used.

## Factorization before and after the query

Summing divergence over \(V(N)\setminus\{b\}\) shows that a full vacuum or charged residue flow has zero net divergence in the \(N\) piece at \(b\). Conversely, any vacuum flow on \(N\) and any admissible flow on \(S\) combine. The total original source charge is zero modulo four, so the source side has exactly its original divergence condition. Hence
\[
\Psi_{0,u}(G)=\Psi_{0,u}(S)\Psi_{0,u}(N),\qquad
\mathcal A_{G,u}=\mathcal A_{S,u}\Psi_{0,u}(N),
\]
\[
\boxed{
\nu_{G,u}^0=\nu_{S,u}^0\otimes\nu_{N,u}^0,\qquad
\rho_{G,u}=\rho_{S,u}\otimes\nu_{N,u}^0,\qquad
D_G(u)=D_S(u).
}
\tag{3}
\]
The endpoint tuple belongs entirely to the first factor.

At termination the exposed field satisfies \(\operatorname{div}\eta=-p\). Apply the same divergence sum to its restriction to \(N\). It gives \(\operatorname{div}\eta_N=0\) on \(N\), including at \(b\), and \(\operatorname{div}\eta_S=-p\) on \(S\). Thus the ordinary vacuum fiber of the stopping record splits:
\[
\boxed{
(r|_{S_\alpha},r|_{N_\alpha})\mid\alpha
\ \sim\
\nu_{S_\alpha,u}^0\otimes\nu_{N_\alpha,u}^0.
}
\tag{4}
\]
This remains true when the query order repeatedly alternates between the pieces. A complete record fixes every queried value and therefore reconstructs every query. Any pair of unqueried vacuum completions produces that same record; no completion is inspected to check the stop. Removing queried edges may disconnect either piece, which does not affect this argument.

Consequently the full entropy and conditional remainder entropy factor:
\[
B_p^G=B_p^S+B_0^N,\qquad
B_0^G=B_0^S+B_0^N,\qquad
B_0^{G\setminus F}=B_0^{S_\alpha}+B_0^{N_\alpha}.
\tag{5}
\]
The charged entropy chain rule and (5) prove
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal E_G(\alpha)-\mathcal K_G
=B_0^S-B_p^S.
}
\tag{6}
\]
Thus the compensated quantity is independent of the size and shape of \(N\), its cooling, and whether the stopping exploration enters it. It is also independent of the query order. Equation (6) is an identity for the averaged entropy cost; it does not identify either term separately with a source-only quantity.

## A nonnegative neutral contribution

There is a useful conditional interpretation of the neutral part. Let \(X\) denote the entire charged source-side datum, consisting of the endpoint tuple and residue field on \(S\). For a fixed admissible \(x\), let \(P_u(\,\cdot\mid x)\) be the law of the stopping record produced from this source-side field and an independent \(\nu_{N,u}^0\) field.

The conditional law of the unqueried neutral field given \(x,\alpha\) is still \(\nu_{N_\alpha,u}^0\). For fixed \(x\), the algorithm is simply a deterministic observation of the neutral field. Its entropy chain rule, then averaging \(x\) under \(\rho_{S,0}\), gives
\[
\boxed{
\mathcal R_N:=
B_0^N-\mathbb E_{\zeta_0}B_0^{N_\alpha}
=
\mathbb E_{X\sim\rho_{S,0}}
D_{\rm KL}\bigl(P_0(\,\cdot\mid X)\Vert P_\tau(\,\cdot\mid X)\bigr).
}
\tag{7}
\]
The source-side contribution has a symmetric interpretation. Let \(Y\) be the entire neutral residue field, and let \(Q_u(\,\cdot\mid y)\) be the record law generated from a fixed \(Y=y\) and an independent charged source-side datum with law \(\rho_{S,u}\). The record contains the ordered endpoint tuple. Given \(y,\alpha\), the tuple and exposed source-side residues are fixed, and every remaining source-side vacuum completion produces the same record. Thus the conditional source-side entropy is exactly \(B_0^{S_\alpha}\). The entropy chain rule at fixed \(y\) gives
\[
\boxed{
\mathcal R_S:=
B_p^S-\mathbb E_{\zeta_0}B_0^{S_\alpha}
=
\mathbb E_{Y\sim\nu_{N,0}^0}
D_{\rm KL}\bigl(Q_0(\,\cdot\mid Y)\Vert Q_\tau(\,\cdot\mid Y)\bigr).
}
\tag{7a}
\]
In particular,
\[
0\le\mathcal R_N\le B_0^N,\qquad
0\le\mathcal R_S\le B_p^S.
\tag{8}
\]
These statements hold even if both pieces cool. Conditional on \(X=x\), only the neutral input is sampled; conditional on \(Y=y\), only the source-side input is sampled. Both outer expectations stay at the original input laws. The complete record's vacuum completion fiber is a product in these two inputs, which is essential to both identities.

Combining (5) with the charged entropy chain rule yields the decomposition
\[
\boxed{
\mathcal K_G=\mathcal R_S+\mathcal R_N,\qquad
\mathbb E_{\zeta_0}\mathcal E_G
=B_0^S-B_p^S+\mathcal R_S+\mathcal R_N.
}
\tag{9}
\]
Thus both nonnegative record-information contributions cancel from the compensated expression, and the same neutral term appears in its two constituents. If only \(N\) cools, the source-side entropy terms vanish and (9) simplifies to
\[
\boxed{
\mathcal K_G
=\mathbb E_{\zeta_0}\mathcal E_G
=\mathcal R_N,\qquad
0\le\mathcal K_G\le B_0^N.
}
\tag{10}
\]
This is a genuine averaged nonnegativity statement for the deletion entropy under this particular stopping law. It does not assert that the deletion entropy is nonnegative for every fixed record.

## Exact compensation of the derivative cost

Let \(M_X(u)\) be the vacuum mean window degree on \(X\). For the stopping record put
\[
\mathcal M_G(u,F)=M_G(u)-M_{G\setminus F}(u),
\qquad
T_{F,W}=\sum_{e\in F\cap W}h(\eta_e).
\]
The exact stopping score identity is
\[
\delta_G(0):=-\partial_u\log D_G(u)\big|_{u=0}
=\mathbb E_{\zeta_0}\bigl[T_{F,W}-\mathcal M_G(0,F)\bigr].
\tag{11}
\]
Together with the vacuum exponential-family identity, (6) reads
\[
\boxed{
\tau\mathbb E_{\zeta_0}\mathcal M_G(0,F)
-\mathbb E_{\zeta_0}\int_0^\tau\mathcal M_G(u,F)\,du
-\mathcal K_G
=B_0^S-B_p^S.
}
\tag{12}
\]
The expectation of each \(u\)-cost in this display is under \(\zeta_0\), not under the cooled record law.

If only \(N\) cools, then \(\delta_G(0)=0\) and (11) gives the exact averaged cost
\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_G(0,F)
=\mathbb E_{\zeta_0}T_{F,W}.
}
\tag{13}
\]
Equation (12) becomes
\[
\tau\mathbb E_{\zeta_0}\mathcal M_G(0,F)
=\mathcal K_G+
\mathbb E_{\zeta_0}\int_0^\tau\mathcal M_G(u,F)\,du.
\tag{14}
\]
Both terms on the right are nonnegative. The endpoint certificate that retains \(\mathcal K_G\) but discards the integral loses precisely the last term of (14) in this neutral example. Keeping the full deletion entropy gives exact cancellation.

Equations (6)–(14) also apply to finitely many neutral pieces, each attached at a single vertex of \(S\), with pairwise disjoint edges and no shared vertices outside \(S\). Their vacuum laws and entropy terms factor separately. This removes arbitrary neutral articulation appendages from the compensated response expression without requiring their absence from the random stopping core.

## A strict cubic calibration

The following finite example has fixed source sites and a common initial coupling \(\beta>0\). Let the hub be \(o=(0,0,0)\), with four source leaves
\[
x_1=(-1,0,0),\quad x_2=(0,-1,0),\quad
x_3=(0,0,1),\quad x_4=(0,0,-1).
\]
Add \(a=(1,0,0)\), \(b=(1,1,0)\), and \(c=(0,1,0)\). The induced cubic graph consists of the four source-leaf edges and the plaquette \(oabc\,o\), with no extra edges. The hub has degree six. Use unit weights at these four leaves, fixed throughout the comparison. This calibration is separate from the original profiles; the theorem above retains those profiles without alteration.

Put \(t=\tanh\beta\), keep the four source-leaf tangents fixed, and cool only the plaquette \(W=E(oabc\,o)\). Define \(q=t^4\) and \(q_u=qe^{-4u}\). The source piece is a tree, while the plaquette's oriented flow is constant at a residue \(k\in\{0,1,2,3\}\). Therefore
\[
D_G(u)=2t^4,\qquad
\mathbb P_u(k)=\frac{q_u^{h(k)}}{(1+q_u)^2},
\qquad
M_N(u)=\frac{8q_u}{1+q_u}.
\tag{15}
\]

Choose the vertex order
\[
x_1<o<a<b<c<x_2<x_3<x_4,
\]
and at \(o\) place its two plaquette edges before its source-leaf edges. At every degree-two plaquette vertex the first unqueried incident edge is forced. The first query is the \(x_1o\) leaf edge, leaving nonzero residual charge at \(o\).

If \(k=0\), the algorithm queries both plaquette edges incident to \(o\) and then completes the source star; it never enters the other plaquette vertices. If \(k\ne0\), every plaquette edge is queried before the stop. Indeed, its two exposed boundary charges cannot disappear without exposing the remaining path. The possible temporary cancellation of the hub charge only changes whether this path is traversed before or after the remaining source-leaf queries. All four source-leaf edges are queried in every case.

Thus the record determines \(k\), and \(G\setminus F\) is a forest in every case. It has no nonzero vacuum residues. Consequently
\[
\boxed{
\mathcal M_G(u,F)=\frac{8q_u}{1+q_u}
\quad\hbox{for every record},\qquad
T_{F,W}=4h(k),\qquad
\mathbb E T_{F,W}=\frac{8q}{1+q}>0.
}
\tag{16}
\]
The record entropy is exactly the plaquette vacuum entropy:
\[
\boxed{
\mathcal K_G
=\frac{8\tau q}{1+q}
+2\log\frac{1+qe^{-4\tau}}{1+q}
=\mathbb E\mathcal E_G>0
\qquad(\tau>0).
}
\tag{17}
\]
Strictness follows because the nonconstant plaquette degree has a positive law and its distribution changes under cooling. Formula (17) verifies (12)–(14) explicitly.

This example works at the common initial coupling \(\beta_c(\mathbb Z^3)\). It has a strictly positive raw deletion cost in a source-free edge window, while the fourth deficit has exactly zero response in that window. In particular, an order-uniform estimate
\[
\mathbb E\mathcal M_G(0,F)\le\theta\,\mathbb E T_{F,W}
\qquad\text{with a fixed }\theta<1
\]
is false. Likewise, disjointness of \(W\) from a chosen deterministic source-transport tree does not make the raw cost vanish. Positivity off that tree alone says nothing against a spatial upper bound with a nonzero decay kernel or capacity term.

The query order matters for the raw cost. If the hub's remaining source-leaf edges are prioritized before its plaquette edges, the algorithm finishes the source star and stops without querying the plaquette. Then \(T_{F,W}=\mathcal M_G(u,F)=\mathcal K_G=0\). The compensated quantity in (6) agrees for both orders.

## Scope

The exact result is cancellation at the level of averaged deletion entropy minus record entropy. It removes neutral articulation appendages even when they enter the residue skeleton or the stopping core. The conditional identity (7) identifies their nonnegative information contribution, and the calibration shows that discarding it in a raw-cost estimate can lose all of the exposed-degree signal.

The argument does not control an attachment meeting the source region at two or more distinct vertices. A full cubic box generally has no useful deterministic articulation decomposition. No source-scale bound on \(|A|\), critical deletion susceptibility, continuum fourth deficit, or terminal-core observable follows. All statements above are finite-volume identities; no unbounded infinite-volume relative entropy is used.
