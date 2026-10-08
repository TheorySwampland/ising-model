# Cut-interpolation and prefix-cancellation obstruction

Research date: 2026-10-08. Two precise limitations leave the macroscopic response problem open. In the original thermal collar, the lower certificates obtained from minimum joint Taylor degree and exact vacuum normalization remain at most \(CR e^{-\gamma R^2}\), even after arbitrary positive batching. Separately, a fixed-source, fixed-window family of homogeneous induced cubic graphs has a legal first-joining policy whose positive residual bonus is almost entirely canceled by its signed prefix cost.

The first statement limits a specified proof method, not the actual critical response. The second concerns the displayed policy on finite graphs, not an optimum over policies or the prescribed full infinite critical state. The existing positive endpoint floor remains valid.

## Joint degree with exact normalization

In a finite free zero-field ferromagnetic graph, take a feasible clock charge \(q\) and pairwise edge-disjoint complete cuts \(B_i=\partial_HU_i\), each with nonzero total charge \(Q_i\). Set
\(C=\bigcup_iB_i\) and \(\ell=\sum_i h(Q_i)\), where \(h(0)=0\), \(h(1)=h(3)=1\), \(h(2)=2\). Scale precisely the physical couplings in \(C\) by \(\lambda\in[0,1]\). Write \(c(\lambda)=c_q(H,J(\lambda))\), and let \(Z(\lambda)\) be the uniform-reference clock normalizer.

Conservation forces degree at least \(h(Q_i)\) on each cut, so the total changed-edge degree is at least \(\ell\). Since \(\tanh(\lambda J_e)=O(\lambda)\), the finite residue formula gives \(c(\lambda)=O(\lambda^\ell)\). The [coefficient-positive unnormalized covariance](stopping-residual-charge-bonus.md#charged-cut)

\[
N(\lambda)=\sum_{e\in C}J_eZ(\lambda)^2
\operatorname{Cov}_{J(\lambda)}(f_q,g_e)
=\tfrac12Z(\lambda)^2c'(\lambda)
\]

has nonnegative Taylor coefficients and no term below degree \(\ell-1\). Therefore \(N(\lambda)\le\lambda^{\ell-1}N(1)\). Integrating the character before division proves

\[
\boxed{
\sum_{e\in C}J_e\partial_{J_e}\log c_q(H)
\ge I_H(C,\ell)^{-1},\qquad
I_H(C,\ell)=\int_0^1\lambda^{\ell-1}
\left[\frac{Z(1)}{Z(\lambda)}\right]^2d\lambda.
}
\tag{1}
\]

The normalizer is retained exactly. Zero couplings do not affect the order argument; only positive-weight feasible flows contribute.

At uniform critical coupling on \(C\), let \(a_c=t_c/(1-t_c^2)\), \(t_c=\tanh\beta_c\), and \(\varkappa_c=a_c/\beta_c\). The corresponding tangent-response certificate is

\[
\mathfrak J_H(C,\ell)=\varkappa_c I_H(C,\ell)^{-1}
\le\delta_q(H;C).
\tag{2}
\]

For the original collar cuts below, \(\ell\) and the vacuum ratio do not depend on the endpoint tuple. Multiplying the undivided inequalities by the original nonnegative four-profile weights and summing therefore preserves their actual source law.

At each fixed \(R,C\), the ratio has the critical local-tilt limit

\[
\left[\frac{Z(1)}{Z(\lambda)}\right]^2
\longrightarrow
\left\langle e^{-(1-\lambda)\beta_c\sum_{e\in C}\sigma_e}
\right\rangle_c^{-4}.
\tag{3}
\]

The fourth power comes from two Ising replicas and the squared clock ratio. The finite local expectation is positive and bounded away from zero at fixed \(C\). It permits passage of the integral; source moments and derivatives pass before division by the positive original deficit. Denote the resulting actual critical certificate by \(\mathfrak J(C,\ell)\). No infinite partition function or simultaneous source/volume limit is used.

## Normalizer loss in the original collar

Let \(Z_{\rm I}(\lambda)\) be the single-Ising normalizer. GKS comparison with an isolated edge gives \(G_{J(s)}(e)\ge\tanh(s\beta_c)\) on every changed edge. Hence

\[
\log\frac{Z_{\rm I}(1)}{Z_{\rm I}(\lambda)}
\ge |C|\log\frac{\cosh\beta_c}{\cosh(\lambda\beta_c)}.
\]

Put \(d_c=\log[\cosh\beta_c/\cosh(3\beta_c/4)]>0\). Restricting (1) to \([1/2,3/4]\) gives

\[
I_H(C,\ell)\ge2^{-(\ell+1)}e^{4d_c|C|},\qquad
\boxed{\mathfrak J_H(C,\ell)
\le\varkappa_c2^{\ell+1}e^{-4d_c|C|}.}
\tag{4}
\]

These bounds pass to (3). Equation (4) bounds the numerical value of a valid lower certificate from above; it does not upper-bound \(\delta_q\).

Use the same \(P,\eta,W_R\) and distance layers as the [original endpoint construction](stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar):

\[
A_0=RP\cap\mathbb Z^3,\qquad A_i=\{x:\operatorname{dist}_1(x,A_0)\le i\},
\qquad B_i=\partial_{\mathbb Z^3}A_i,
\quad 0\le i\le K=\lfloor\eta R\rfloor.
\tag{5}
\]

There are \(M=K+1\asymp R\) complete, edge-disjoint cuts, all in the unchanged \(W_R\). Every original endpoint tuple has charge one in each layer.

Each cut also has at least \(b_*R^2\) edges, for a fixed \(b_*>0\). To see this, choose one positive-side cube already contained in \(P\). Its dilation supplies at least \(cR^2\) transverse coordinate pairs. Each corresponding full coordinate line meets the finite set \(A_i\), hence has a left and a right boundary edge in \(B_i\). Distinct lines give distinct edges. This argument does not require convexity or connectedness of the layer.

For every nonempty batch \(A\subseteq\{0,\ldots,K\}\), set \(C_A=\bigcup_{i\in A}B_i\) and \(\mathfrak J_A=\mathfrak J(C_A,|A|)\). Then

\[
\boxed{\mathfrak J_A\le2\varkappa_c\rho_R^{|A|},
\qquad \rho_R=2e^{-\gamma R^2},\quad\gamma=4d_cb_*>0.}
\tag{6}
\]

The all-cut batch has value at most \(Ce^{-cR^3}\). Higher vanishing order of order \(R\) does not offset this certificate's exact normalization cost on order \(R^3\) changed bonds.

Allow any nonnegative batch weights \(\lambda_A\) without edge overcount. Since the original cuts are disjoint and nonempty, this means \(\sum_{A\ni i}\lambda_A\le1\) for each \(i\), so \(\sum_A\lambda_A|A|\le M\). Each resulting sum is a valid lower bound on the original mixed response, but for large \(R\),

\[
\boxed{
0\le\sum_A\lambda_A\mathfrak J_A
\le2\varkappa_cM\rho_R
\le CR e^{-\gamma R^2}.
}
\tag{7}
\]

This includes the optimum over all batches and weights. It follows from \(\rho_R^{|A|}\le|A|\rho_R\) and the packing budget. The family is finite at every fixed scale, and all estimates are uniform in the weights.

Thus exact vacuum ratios and arbitrary positive batching do not upgrade these minimum-degree primitives to a polynomial endpoint certificate. Additional information about the covariance numerator, normalized response, or another representation remains possible.

Removing the explicit \(\cosh\) factors does not automatically preserve the proof. On one edge with residual dipole \((1,-1)\), \(c_q=\tanh J\), \(Z_{\rm clk}=\cosh^2J\), and

\[
N_e=Z_{\rm clk}^2\operatorname{Cov}(f_q,g_e)=\tfrac12\cosh^2J,
\qquad N_e/\cosh^4J=\tfrac12\operatorname{sech}^2J
=\tfrac12-\tfrac12J^2+O(J^4).
\tag{8}
\]

The stripped quantity loses the nonnegative coefficient property. This rejects that automatic substitution, not every possible normalization improvement.

## Cancellation in a source-bearing window

A separate exact family tests whether a positive residual bonus alone gives a useful response fraction. Retain four fixed source leaves

\[
(-1,0,0),\quad(0,0,-1),\quad(3,0,0),\quad(2,0,-1),
\]

two at \(u=(0,0,0)\) and two at \(v=(2,0,0)\). Include the baseline \(u-b-v\), \(b=(1,0,0)\), and the plaquette
\(u-a-c-d-u\), with \(a=(0,1,0)\), \(c=(0,1,1)\), \(d=(0,0,1)\). Its four edges are the fixed window \(W\).

For \(n\ge2\), join \(a\) to \(v\) by the path up the \(x=0\) column to height \(n\), across two top edges, and down the \(x=2\) column. This has \(2n+1\) edges. The listed vertices induce precisely this graph; every present edge has tangent \(t=t_c\). Its core is a theta graph between \(u,a\), containing both source hubs in one two-connected block. No neutral one-vertex articulation separates the plaquette from source transport. The four point weights are realized by four fixed disjoint smooth bumps at lattice scale one, independently of \(n\).

Put

\[
z=t^{2n+1},\quad b_0=t^2,\quad A=1+t^4,\quad B=t+t^3,\quad g=B/A.
\]

Orient the baseline from \(u\) to \(v\), the long path from \(a\) to \(v\), and the plaquette as \(u\to a\to c\to d\to u\). If the long residue is \(j\) and the direct residue is \(k\), the three-edge arc has residue \(k-j\) and the baseline has residue \(2-j\). After the common source-spoke factor, their weights are
\(b_0^{h(2-j)}z^{h(j)}t^{h(k)+3h(k-j)}\). Summing gives

\[
\Psi_q=(b_0A+zB)^2,\qquad \Psi_0=(A+b_0zB)^2,
\qquad
D_n=2t^4\left(\frac{b_0+gz}{1+b_0gz}\right)^2.
\tag{9}
\]

Cool only the plaquette tangents by \(t\mapsto te^{-s}\). With
\(G=-g'(0)=t(1-t^2)(1+4t^2+t^4)/(1+t^4)^2>0\),

\[
\boxed{
\delta_W=-\partial_s\log D_n(s)\big|_0
=\frac{2zG(1-b_0^2)}{(b_0+gz)(1+b_0gz)}>0,
\qquad \delta_W=O(z)\longrightarrow0.
}
\tag{10}
\]

Only path length changes in this family; no coupling tends to zero.

## One legal joining policy

Choose fixed vertex priorities: first the four source leaves, then all internal vertices of the long path, then \(a,b,u,v,c,d\). At \(u\), query \(ua\) before \(ub\) before \(ud\); at \(a\), query \(ac\) before the long-path edge; at \(v\), query \(vb\) before the long-path edge. Other orders are fixed arbitrarily. Let \(\sigma\) be first joining of the four marks under the ordinary charge-stopping rule.

After the four forced spokes, the hub charges are two. The next query is \(ua\). If \(k\ne0\), the priority at \(a\) makes the second plaquette query \(a\to c\). On the sector \(j=0\), this balances \(a\), after which the baseline joins the sources: from \(u\) for odd \(k\), from \(v\) for \(k=2\). The remaining charges are \(k\) at \(u\) and \(-k\) at \(c\). Their full remaining stars are the disjoint window edges \(ud,cd\), in a forest. Thus both exposed window degree and exact residual-star bonus are \(2h(k)\). For \(j=k=0\), both are zero.

The exact weight of this sector and its conditional law are

\[
P(j=0)=\left(\frac{b_0A}{b_0A+zB}\right)^2=1-O(z),
\qquad
P(k\mid j=0)=\frac{t^{4h(k)}}{(1+t^4)^2},
\quad\mu:=\mathbb E[h(k)\mid j=0]=\frac{2t^4}{1+t^4}.
\tag{11}
\]

The full vacuum window mean is \(4\mu+2b_0zG/(1+b_0gz)\). Since the joining remainder on this sector is a forest, the conditional signed prefix mean is \(-2\mu-2b_0zG/(1+b_0gz)\), while its conditional bonus mean is \(2\mu\).

For all other sectors, the fixed four-edge window bounds the exposed degree, signed prefix, and bonus in absolute value by eight. Their probability is \(O(z)\), regardless of the number of long-path queries. Consequently, for the exact \(\mathcal B_W\) of the [residual-bonus theorem](stopping-residual-charge-bonus.md),

\[
\boxed{
\mathbb E\mathcal B_W\longrightarrow2\mu>0,\qquad
\mathbb E S_\sigma\longrightarrow-2\mu,\qquad
-\frac{\mathbb E S_\sigma}{\mathbb E\mathcal B_W}\longrightarrow1,
\qquad
\frac{\delta_W}{\mathbb E\mathcal B_W}\longrightarrow0.
}
\tag{12}
\]

The full source proof checks all sixteen sectors, their exact eligibility, and the nonnegative missing-response remainder. No sign of \(\mathbb E[S_\sigma+\mathcal B_W]\) is needed for (12).

For every \(\theta<1\), this family eventually violates \(-\mathbb E S_\sigma\le\theta\mathbb E\mathcal B_W\). For every \(c>0\), it eventually violates \(\delta_W\ge c\mathbb E\mathcal B_W\). Source-bearing topology and nonzero residual charges alone therefore do not justify either uniform conclusion. Baseline-first orders avoid the dominant excursion, so this is not an optimized-policy obstruction.

## Scope

The batching theorem concerns the specified lower-certificate family in the actual original critical collar. It does not show that the physical endpoint response is exponentially small. The cancellation theorem concerns one explicit policy on finite homogeneous induced graphs with fixed sources and window. It does not assert this event's frequency in the full critical lattice or replace the original arbitrary smooth profiles by the calibration.

The [joint-cut derivation](../msg/joint-cut-interpolation-budget.md), [complete prefix calibration](../msg/source-bearing-prefix-cancellation.md), and [independent review](../msg/cut-prefix-obstruction-review.md) record the detailed arguments and audit scope. No stronger actual endpoint lower bound, optimized-policy obstruction, or continuum fourth-amplitude result is obtained here. No numerical scan, source retuning, shared-navigation edit, or commit was used.

The later [charged-cut and parity interface](charged-cut-parity-response.md#binary-cut-response) treats the actual normalized response in the same original collar. It identifies each cut response with a covariance of binary-orbit records up to \(CR^6e^{-cR^2}\), or \(CR^7e^{-cR^2}\) across the disjoint cut family. This controls the averaged conditional contribution rather than the minimum-degree certificate above; the retained between-orbit covariance still lacks a strictly positive source-scale lower bound.

The subsequent [local parity insertion](parity-response-control.md#local-gram-insertion) gives the actual response a stronger length-exponential floor and makes every original cut's normalized orbit covariance strictly positive for large \(R\). It retains a selected local tree in the positive Gram numerator while canceling the exterior vacuum factor. These are estimates of the actual response; the area-exponential cap in (7) concerns the specified minimum-degree certificate family. The new lower bound still vanishes with scale.
