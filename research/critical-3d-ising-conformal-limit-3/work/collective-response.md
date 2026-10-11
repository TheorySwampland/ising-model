# Cyclic restoration and the remaining collective response

Date: 2026-10-12. Continuation baseline: \(\texttt{ebec1985}\). The [entry](../ENTRY.md) was reread in full. The previous [connected edge-response allocation](collective-boundary.md) is used as established input.

Two new original-state conclusions sharpen the choice of restoration path. Every deterministic order assigns a fixed positive fraction of the final source-variance gain to edges that close cycles. One explicit spanning-tree-first order assigns \(1-o(1)\) of both the variance gain and the connected fourth-deficit response to those cyclic steps. Neither conclusion supplies the missing lower bound on their ratio \(C_e/(V_NA_e)\).

## Fixed source and terminology

Retain the prescribed critical infinite free state, a diffuse positive source, and its original normalization:

\[
 M_N=\sum_xw_{N,x}\sigma_x,\qquad
 0\le w_{N,x}\le a_0,\quad
 \operatorname{supp}w_N\subseteq\Lambda_N,\quad
 W_N\ge\kappa N^3,
 \qquad
 V_N=\mathbb EM_N^2,\quad K_N=2\delta_NV_N^2.
 \tag{1}
\]

Delete all nearest-neighbor edges incident to a containing lattice cube \(Q_N\), whose side is comparable to \(N\), and restore every deleted edge once to \(\beta_c\). Initially the source spins are independent, with

\[
 V_N^{(0)}=\sum_xw_{N,x}^2,\qquad
 K_N^{(0)}=2\sum_xw_{N,x}^4.
 \tag{2}
\]

A **bridge step** restores an edge whose endpoints belong to different components of the deterministic interaction graph immediately before restoration. A **cyclic step** has its endpoints already connected. These definitions concern edges with positive coupling, not a sampled FK graph or random-current support.

Write \(L_e=\Delta_e V\) for the variance gain. For the current background, retain the previous notation

\[
 A_e=\operatorname{Cov}(M_N^2,\sigma_u\sigma_v),\qquad
 C_e=\partial_{J_e}[-\kappa_4(M_N)]\ge0,\qquad
 \varepsilon_e=\frac{t}{1+tG_e(u,v)},\quad t=\tanh\beta_c.
 \tag{3}
\]

The inherited exact identity is

\[
 L_e=\varepsilon_eA_e,\qquad
 \Delta_eK=\varepsilon_eC_e+3L_e^2.
 \tag{4}
\]

Every intermediate law is the correctly normalized local zero-field reweighting of the original state. In particular all its pair couplings are nonnegative.

## Positive cyclic variance in every order

Define the nearest-neighbor correlation of the isolated plaquette at coupling \(\beta_c\),

\[
 g_\square=\frac{t+t^3}{1+t^4},\qquad
 q=\frac{t}{g_\square}=\frac{1+t^4}{1+t^2}<1.
 \tag{5}
\]

For every deterministic restoration order,

\[
 \boxed{\begin{aligned}
 \sum_{e\ {\rm bridge}}L_e
 &\le q\,[V_N-V_N^{(0)}],\\
 \sum_{e\ {\rm cyclic}}L_e
 &\ge(1-q)[V_N-V_N^{(0)}].
 \end{aligned}}
 \tag{6}
\]

The constant is strictly positive at the actual critical coupling:

\[
 1-q=\frac{t^2(1-t^2)}{1+t^2}>0.
 \tag{7}
\]

**Proof.** Each distinct pair of source sites \(x,y\) first becomes connected in the interaction graph at one unique bridge step, say \(e=uv\), connecting components \(C,D\) with \(x,u\in C\), \(v,y\in D\). Before this step, the two components are independent and spin-flip symmetric. Integrating the one connecting edge gives its newly born pair correlation exactly:

\[
 H_{xy}=tG_C(x,u)G_D(v,y).
 \tag{8}
\]

A bridge changes no within-component even correlation. Thus the sum of all bridge variance gains is exactly

\[
 \sum_{e\ {\rm bridge}}L_e
 =\sum_{x\ne y}w_{N,x}w_{N,y}H_{xy}.
 \tag{9}
\]

Repeated labels belong to the fixed diagonal variance and do not contribute here.

In the final critical model, twice applying GKS to overlapping spin pairs gives

\[
 G(x,y)\ge G(x,u)G(u,v)G(v,y).
 \tag{10}
\]

The two depleted component correlations in (8) are at most the corresponding final correlations. Every original lattice edge belongs to a plaquette, so GKS coupling comparison gives \(G(u,v)\ge g_\square\). Combining these facts yields \(H_{xy}\le qG(x,y)\). Summing proves the first line of (6); total variance telescoping proves the second. QED.

The argument includes bridges incident to the exterior component. It first applies in any outer free box containing the changed edges and one plaquette around each, then passes through fixed-\(N\) exhaustion.

Since \(V_N^{(0)}/V_N=O(\chi_N^{-1})\to0\), equation (6) places a fixed positive fraction of the **final critical variance** on cyclic steps, without a power-law premise or a special order. It does not lower-bound their connected response \(C_e\).

## A forest bound through fourth order

Let \(T\) be any finite nearest-neighbor forest in \(\mathbb Z^3\), with edge couplings at most \(\beta_c\). For \(0\le w_x\le a_0\), put \(M=\sum_xw_x\sigma_x\), \(W=\sum_xw_x\), and

\[
 Q(z)=\sum_{x\in\mathbb Z^3}z^{|x|_1}
     =\left(\frac{1+z}{1-z}\right)^3,\qquad 0<z<1.
 \tag{11}
\]

Then

\[
 \boxed{\quad
 \operatorname{Var}_T M\le a_0WQ(t),\qquad
 -\kappa_{4,T}(M)\le2a_0^3WQ(t^{1/3})^3.
 \quad}
 \tag{12}
\]

The variance mechanism is the inherited forest obstruction in [the cycle-budget note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-budget-variance-capture.md). The fourth-order bound below is included explicitly for its use in the present restoration path.

On a tree, choose a root spin and independent edge signs with means \(\tanh J_e\). This representation gives

\[
 G_T(x,y)=\prod_{e\in[x,y]}\tanh J_e
       \le t^{d_T(x,y)}\le t^{|x-y|_1}.
 \tag{13}
\]

Summing proves the first bound.

For four marked vertices in one tree, contract their connecting subtree into four outer arms and a possibly empty central segment. Direct cancellation of the three pairings in the edge-sign representation gives

\[
 -U_{4,T}
 =2\prod_{\text{outer arm }e}\tanh J_e
       \prod_{\text{central segment }e}(\tanh J_e)^2.
 \tag{14}
\]

Zero-length arms and coincident marks are allowed. For example, two coincident marks at each of two vertices give the square of every intervening edge factor. When the four marks lie in different tree components, their connected fourth cumulant is zero.

Let \(L\) be the number of distinct edges in the connecting subtree. With a fixed first mark \(x_1\),

\[
 L\ge\frac{
 d_T(x_1,x_2)+d_T(x_1,x_3)+d_T(x_1,x_4)}3,
 \tag{15}
\]

because each edge occurs in at most three of the displayed paths. Equations (14)–(15) give

\[
 -U_{4,T}(x_1,x_2,x_3,x_4)
 \le2\prod_{j=2}^4
       t^{d_T(x_1,x_j)/3}.
 \tag{16}
\]

Sum over \(x_2,x_3,x_4\), using \(w\le a_0\), \(d_T\ge|\cdot|_1\), and (11), then sum \(w_{x_1}\). This proves the second bound in (12), including every repeated-label contribution. No continuum tree approximation is being used.

## One order concentrating both allocations on cycles

Fix any deterministic internal spanning tree of \(Q_N\), and choose one original crossing edge from \(Q_N\) to its complement. Use this order:

* Restore every edge of the internal spanning tree.
* Restore the chosen crossing edge.
* Restore all remaining edges incident to \(Q_N\).

The first stage consists entirely of bridge steps. The first crossing edge is also a bridge, but changes no source marginal: the exterior carries no source and is spin-flip symmetric, so integrating it contributes only a constant to the tree source law. The complement of a cube is connected in dimension three. Therefore every remaining restoration is cyclic.

Let \(V_{T,N}\) and \(K_{T,N}\) denote the source variance and raw fourth deficit after the first stage. They are also the values after the chosen crossing edge. Equation (12) gives

\[
 V_{T,N}\le CN^3,\qquad K_{T,N}\le CN^3.
 \tag{17}
\]

For this concrete original-model order,

\[
 \boxed{\begin{aligned}
 \sum_{e\ {\rm bridge}}L_e&=V_{T,N}-V_N^{(0)}=O(N^3),\\
 \sum_{e\ {\rm cyclic}}L_e&=V_N-V_{T,N}
                         =[1-O(\chi_N^{-1})]V_N,\\
 \sum_{e\ {\rm cyclic}}\Delta_eK&=K_N-K_{T,N}
                               =[1-o(1)]K_N.
 \end{aligned}}
 \tag{18}
\]

For the last line, the previous unconditional amplification gives
\(K_N/N^3\to\infty\): indeed \(K_N=2\delta_NV_N^2\), \(V_N\asymp N^3\chi_N\), and \(\delta_NN^3/\chi_N\to\infty\).

The connected linear part also concentrates on the same cyclic steps. The exact restoration identity gives

\[
 K_N-\sum_{e\ {\rm cyclic}}\varepsilon_eC_e
 =K_{T,N}+3\sum_{e\ {\rm cyclic}}L_e^2.
 \tag{19}
\]

Use (17) and the previous order-uniform quadratic ceiling to obtain

\[
 \boxed{\displaystyle
 0\le1-\frac{\sum_{e\ {\rm cyclic}}\varepsilon_eC_e}{K_N}
 \le C\frac{\chi_N}{N^3\delta_N}\longrightarrow0.}
 \tag{20}
\]

Thus one fully specified deterministic path puts asymptotically all restored variance and all enhanced connected response on cyclic additions. This is a stronger chosen-order statement than the universal positive share in (6). It is not a lower bound on the quotient of those two allocations.

A fixed outer free box containing \(Q_N\) and its shell has a connected exterior annulus, so the same order and all identities are first finite. Fixed-\(N\) exhaustion preserves them with the original \(V_N\). No boundary edges are left unrestored.

## What bridge calibration can provide

For an absent bridge between independent zero-field components \(A,B\), define

\[
 a=\mathbb E_A(M_A\sigma_u),\quad
 b=\mathbb E_B(M_B\sigma_v),\quad
 H_A(u)=-\kappa_{4,A}(M_A,M_A,M_A,\sigma_u),
 \tag{21}
\]

and similarly \(H_B(v)\). Independence gives exactly

\[
 A_e=2ab,\qquad
 C_e=4[bH_A(u)+aH_B(v)],\qquad
 \frac{C_e}{A_e}
 =2\left[\frac{H_A(u)}a+\frac{H_B(v)}b\right]
 \tag{22}
\]

when \(a,b>0\). Other disconnected components do not enter these cumulants. Pinned GHS gives \(H_A(u)\ge2a^3\), but this only compares the response with endpoint source potentials.

There is also an exact source-average calibration. For a nonzero component source, define

\[
 \pi_A(u)=\frac{w_u a_A(u)}{V_A},\qquad
 R_A(u)=\frac{H_A(u)}{a_A(u)}.
 \tag{23}
\]

Zero-\(a_A\) sites have zero \(\pi_A\)-mass. Multilinearity of the cumulant gives

\[
 \mathbb E_{\pi_A}R_A=\frac{K_A}{V_A}=2\delta_AV_A,
 \qquad 0\le R_A(u)\le2V_A.
 \tag{24}
\]

For the upper bound, GKS gives
\(\mathbb E(M_A^3\sigma_u)\ge V_Aa_A(u)\), while
\(H_A(u)=3V_Aa_A(u)-\mathbb E(M_A^3\sigma_u)\).
Consequently the unconstrained product endpoint law satisfies

\[
 (\pi_A\otimes\pi_B)
 \left\{\frac{C_e}{A_e}\ge c(V_A+V_B)\right\}
 \le\frac{4(\delta_AV_A+\delta_BV_B)}
          {c(V_A+V_B)}.
 \tag{25}
\]

Thus source averaging reproduces the pre-existing block defect; it does not supply a defect-independent bridge amplification. This endpoint law ranges over all cross pairs. Restricting to actual neighboring interface vertices changes both its mass and normalization and requires a separate geometric estimate.

## The cyclic response still missing

In any zero-field current background, let

\[
 F_u=\mathbb E(M_N\sigma_u),\qquad
 H_u=-\kappa_4(M_N,M_N,M_N,\sigma_u).
 \tag{26}
\]

Differentiating a fourth source cumulant with respect to the edge \(uv\), or applying the cumulant formula for a product variable, gives

\[
 \boxed{\begin{aligned}
 A_e&=2F_uF_v+\kappa_4(M_N,M_N,\sigma_u,\sigma_v),\\
 C_e&=4(F_vH_u+F_uH_v)
       -\kappa_6(M_N,M_N,M_N,M_N,\sigma_u,\sigma_v).
 \end{aligned}}
 \tag{27}
\]

Only the partitions with one or three source legs attached to each endpoint survive spin flip, producing the factors four. Across independent components the mixed sixth cumulant vanishes, recovering (22). On cyclic backgrounds it need not vanish, and no independent sign or coercive bound for it is asserted.

The new results (6), (18) and (20) identify a genuine supply of variance-carrying cyclic steps. They do not establish that \(C_e\ge cV_NA_e\) on any fixed fraction of that supply. Proving such a lower bound now requires control of the cyclic mixed-sixth response in (27), or another current-geometric estimate that prevents cancellation at the original normalization.

In particular neither source averaging at a bridge nor multiscale relabeling of the old squared variance gains turns the already proved unbounded amplification into a positive defect floor. The original diffuse non-Gaussianity and complete conformal-limit target remain unresolved.
