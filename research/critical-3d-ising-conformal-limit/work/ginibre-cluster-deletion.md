# Ginibre cluster deletion and boundary compensation

Written 2026-10-02. Revealing a complete active plus cluster in the doubled Ising representation leaves a precise overlap field on the deleted graph. After flipping the second replica, the exterior is a ferromagnetic bilayer with attractive couplings between the layers along the exposed boundary. This gives exact connectivity comparisons without a cluster-volume prefactor. It also identifies why ordinary free-boundary deletion damage supplies an upper bound, rather than a lower bound, on the normalized fourth defect. A nearest-neighbor square calculation checks the boundary effect directly. No estimate controlling the boundary compensation at the critical scaling limit is proved.

## Finite-graph convention

Let \(G=(V,E)\) be a finite free graph, with finite couplings \(K_e\ge0\), no magnetic field, and partition function

\[
Z_G(K)=\sum_{\sigma\in\{-1,1\}^V}
\exp\!\left(\sum_{xy\in E}K_{xy}\sigma_x\sigma_y\right).
\tag{1}
\]

For the prescribed nearest-neighbor model, \(K_e=\beta_c\) on every box edge. The theorem first allows general finite nonnegative couplings. Write \(G^{\mathrm f}_{D,K}(u,v)\) for the free Ising two-point function on the induced graph \(G[D]\), with the inherited couplings; set this quantity to zero when either endpoint is outside \(D\).

Take independent replicas \(\sigma,\sigma'\), and define

\[
\rho_x=\sigma_x\sigma'_x,\qquad
a_x=\frac{\sigma_x+\sigma'_x}{2},\qquad
b_x=\frac{\sigma_x-\sigma'_x}{2}.
\tag{2}
\]

Conditional on \(\rho\), the nonzero \(a\)- and \(b\)-spins are independent free Ising systems at couplings \(2K_e\) on the induced plus and minus color domains. Give each system its Edwards–Sokal bonds, with edge probabilities \(1-e^{-4K_e}\). Let \(\Gamma=(\rho,\omega^+,\omega^-)\). An active color cluster includes isolated vertices of that color. The construction and the replica fourth-moment identity are recorded in the [rotated-replica section](fk-fourth-defect.md#a-rotated-replica-connection-criterion); the exterior law below is derived directly.

If \(k_+,k_-\) count the active clusters, the unnormalized weight of \(\Gamma\) is

\[
W_G(\Gamma)=
2^{k_++k_-}
\prod_{xy\in E:\rho_x=\rho_y}e^{-2K_{xy}}
\prod_{e\in\omega^+\cup\omega^-}(e^{4K_e}-1),
\qquad
\sum_\Gamma W_G(\Gamma)=Z_G(K)^2.
\tag{3}
\]

To check both the factor and the normalizer, write the doubled interaction as \(2\sum_eK_e(a_xa_y+b_xb_y)\). For each same-color edge and its active signs \(s_x,s_y\), expand
\(e^{2K_es_xs_y}=e^{-2K_e}[1+(e^{4K_e}-1)\mathbf1_{s_x=s_y}]\).
Every bond cluster has two sign choices. Opposite-color edges have interaction zero and contribute one. Summing the expansion therefore gives exactly the original doubled partition function, with no additional power of two.

## Conditional exterior law

Fix a deterministic anchor \(z\). For a possible set \(C\ni z\), let

\[
E_C=\{\rho_z=+1,\ C_z^+(\Gamma)=C\},\qquad
D=V\setminus C,\qquad
h_y=\sum_{x\in C:xy\in E}K_{xy},\qquad
H=\sum_{y\in D}h_y.
\tag{4}
\]

Only sets with \(\mathbb P(E_C)>0\) are considered. The event specifies the complete plus cluster of the fixed anchor, not merely an open path or a subset of that cluster. It forces \(\rho_x=+1\) on \(C\), a connected spanning plus bond configuration inside \(C\), and closure of every outgoing plus bond. It leaves all exterior colors unspecified.

**Conditional exterior identity.** Under \(E_C\), the exterior variable \(\Gamma_D\) has law

\[
\boxed{\quad
\mathbb P(\Gamma_D=\gamma\mid E_C)
=\frac{W_D(\gamma)\exp(-\sum_{y\in D}h_y\rho_y)}
{\mathcal Z_D(h)},
\quad}
\tag{5}
\]

where \(W_D\) is the weight (3) on \(G[D]\), and

\[
\mathcal Z_D(h)
=\sum_{\sigma,\sigma'\in\{-1,1\}^D}
\exp\!\left[
\sum_{xy\in E(D)}K_{xy}(\sigma_x\sigma_y+\sigma'_x\sigma'_y)
-\sum_{y\in D}h_y\sigma_y\sigma'_y
\right].
\tag{6}
\]

The same exterior law holds if one additionally reveals the exact connected internal bond configuration of \(C\), or the cluster's common active sign.

**Proof.** Fix a connected spanning bond set \(B\subseteq E(C)\) that has positive weight. Its internal factor in (3), including the cluster sign count, is

\[
\mathcal A_C(B)=
2\prod_{e\in E(C)}e^{-2K_e}
\prod_{e\in B}(e^{4K_e}-1).
\]

For a singleton, the empty bond set is connected and the factor is two. If an outgoing edge \(xy\), with \(x\in C,y\in D\), has \(\rho_y=-1\), it contributes one. If \(\rho_y=+1\), its forced closure contributes \(e^{-2K_{xy}}\). Thus the full boundary factor is

\[
\prod_{xy\in E:x\in C,y\in D}
e^{-2K_{xy}\mathbf1_{\rho_y=+1}}
=e^{-H}\exp\!\left(-\sum_{y\in D}h_y\rho_y\right).
\tag{7}
\]

The cluster count is one for \(C\), plus the exterior cluster count, so (3) factors as
\(\mathcal A_C(B)e^{-H}W_D(\Gamma_D)e^{-\sum_yh_y\rho_y}\).
The first two factors are independent of the exterior. Summing over exterior bond configurations and signs gives precisely (6), proving (5). Summing over \(B\), or fixing the internal cluster sign and removing its factor two, changes only the exterior-independent factor. In particular, the event probability itself is

\[
\mathbb P(E_C)
=\frac{\mathcal A_Ce^{-H}\mathcal Z_D(h)}{Z_G(K)^2},
\qquad
\mathcal A_C=\sum_{B\subseteq E(C):\,B\text{ connected spanning}}
\mathcal A_C(B).
\tag{8}
\]

This proves the claimed normalization as well. The statement concerns the fixed-anchor full-cluster event; a different cluster-selection rule or additional exterior information must be checked separately.

## Bilayer connectivity comparison

In (6), change variables to \(\tau=-\sigma'\). The exterior spin measure becomes the zero-field ferromagnetic Ising model on \(D\times\{1,2\}\), with horizontal coupling \(K_{xy}\) in each layer and vertical coupling \(h_y\) between \((y,1)\) and \((y,2)\):

\[
\mathcal Z_D(h)
=\sum_{\sigma,\tau}
\exp\!\left[
\sum_{xy\in E(D)}K_{xy}(\sigma_x\sigma_y+\tau_x\tau_y)
+\sum_{y\in D}h_y\sigma_y\tau_y
\right].
\tag{9}
\]

For \(u,v\in V\), let \(A^-_{uv}\) mean that both labels are active minus vertices belonging to the same minus cluster. Activity is required also when \(u=v\). Define

\[
H_C(u,v)=\mathbb P(A^-_{uv}\mid E_C).
\]

It is zero if either endpoint lies in \(C\). For \(u,v\in D\), exterior active-cluster signs remain independent and fair under (5), because its extra weight depends only on \(\rho\). Consequently,

\[
\boxed{\quad
H_C(u,v)
=\mathbb E[b_ub_v\mid E_C]
=\frac12\left(
\langle\sigma_u\sigma_v\rangle_{D,h}
+\langle\sigma_u\tau_v\rangle_{D,h}
\right).
\quad}
\tag{10}
\]

Indeed, \(b=(\sigma+\tau)/2\), and interchanging the two layers equates the two same-layer terms and the two cross-layer terms in its product expansion. At \(u=v\), (10) reads \(\tfrac12(1+\langle\sigma_u\tau_u\rangle)\), the probability of minus activity.

Every correlation on the right of (10) is nondecreasing in every \(h_y\) by the Griffiths inequalities. At \(h=0\), the two layers are independent and centered. If all vertical couplings tend to infinity, the layers coincide and the remaining horizontal coupling is \(2K\). Monotone comparison with these two choices proves

\[
\boxed{\qquad
\frac12G^{\mathrm f}_{D,K}(u,v)
\le H_C(u,v)
\le G^{\mathrm f}_{D,2K}(u,v).
\qquad}
\tag{11}
\]

These inequalities include deleted endpoints under the zero convention. In particular, there is no prefactor growing with the size or boundary of \(C\); the upper comparison doubles the couplings. At the target coupling this is \(2\beta_c\), not the critical free correlation.

A second upper comparison retains the horizontal couplings and freezes the exposed boundary. Set \(B_C=\{y\in D:h_y>0\}\), and write \(G^{+,B_C}_{D,K}\) and \(m^{+,B_C}_{D,K}\) for the two-point function and magnetization with every vertex of \(B_C\) fixed to \(+1\). These are frozen boundary vertices, not merely finite external fields. Then, for \(u,v\in D\),

\[
H_C(u,v)
\le\frac12\left[
G^{+,B_C}_{D,K}(u,v)
+m^{+,B_C}_{D,K}(u)m^{+,B_C}_{D,K}(v)
\right].
\tag{12}
\]

To prove this, add a free ghost spin and ferromagnetic couplings from it to every vertex of \(B_C\) in both layers, then send those couplings to infinity. GKS increases both correlations in (10). Condition the common ghost sign to be plus. The two layers are now independent copies with \(B_C\) frozen plus; the existing vertical couplings are constants. Same-layer correlations give the first term in (12), and cross-layer correlations factor into the magnetizations. Conditioning the ghost to minus gives the same even products. If \(B_C\) is empty, use the free measure and zero magnetizations in (12), which then holds with equality. As in (11), deleted-endpoint probabilities are simply zero.

## Exact current identity and compensation

Choose four distinct labels with \(G^{\mathrm f}_{V,K}(x_1,x_2)>0\) and \(G^{\mathrm f}_{V,K}(x_3,x_4)>0\). Abbreviate these correlations by \(G_{12}\) and \(G_{34}\). The replica identity gives \(\mathbb P(A^+_{12})=G_{12}/2\), \(\mathbb P(A^-_{34})=G_{34}/2\), and \(U_4=8\operatorname{Cov}(\mathbf1_{A^+_{12}},\mathbf1_{A^-_{34}})\). Combining this with the [current switching identity](non-gaussian-route.md#exact-current-identity), define

\[
p_G=\frac{-U_4}{2G_{12}G_{34}}
=1-\frac{\mathbb P(A^-_{34}\mid A^+_{12})}{G_{34}/2}.
\tag{13}
\]

This is the sourced-current connection probability and lies in \([0,1]\). Under \(A^+_{12}\), reveal the full plus cluster \(C=C^+_{x_1}\); it contains \(x_2\). The events \(E_C\) for sets containing both labels partition \(A^+_{12}\). Consequently,

\[
\boxed{\quad
p_G
=1-\frac{2\mathbb E[H_C(x_3,x_4)\mid A^+_{12}]}{G_{34}}.
\quad}
\tag{14}
\]

Define the nonnegative boundary compensation

\[
\Delta_C(u,v)
=H_C(u,v)-\frac12G^{\mathrm f}_{V\setminus C,K}(u,v)\ge0.
\]

It is zero when an endpoint is deleted. Equation (14) becomes

\[
\boxed{\quad
p_G=
\frac{G_{34}
-\mathbb E[G^{\mathrm f}_{V\setminus C,K}(x_3,x_4)\mid A^+_{12}]
-2\mathbb E[\Delta_C(x_3,x_4)\mid A^+_{12}]}
{G_{34}}.
\quad}
\tag{15}
\]

Ordinary GKS domain monotonicity makes \(G_{34}-G^{\mathrm f}_{V\setminus C,K}(x_3,x_4)\) nonnegative. Its conditional expectation measures the decrease from removing \(C\); the last term in (15) is the increase induced by the overlap boundary field. Dropping that nonnegative increase yields only

\[
0\le p_G\le
1-\frac{\mathbb E[G^{\mathrm f}_{V\setminus C,K}(x_3,x_4)\mid A^+_{12}]}{G_{34}}.
\tag{16}
\]

Thus deletion damage is an upper envelope for the normalized defect. A lower bound on that damage alone does not give a lower bound on \(p_G\). Any successful estimate using (15) must also control the boundary compensation. The nonnegativity of \(p_G\) controls compensation after the conditional average; it asserts no such domination separately for every possible cluster.

## Nearest-neighbor square check

The stronger proposed comparison \(H_C(u,v)\le G^{\mathrm f}_{D,K}(u,v)\) fails on a finite nearest-neighbor graph. This calculation is a diagnostic at an illustrative temperature, not a counterexample to the fixed critical-model problem.

Take a four-cycle \(0,1,2,3,0\), embedded as a unit lattice square, with uniform coupling \(\beta=\log2\). Condition the plus cluster of vertex \(0\) to be exactly \(C=\{0,1\}\). Its internal edge is necessarily open. The deleted graph is the single edge \(D=\{2,3\}\), and both exterior overlap fields are \(h=\beta\).

For general horizontal coupling \(\beta\) and equal fields \(h\) on this two-vertex exterior, summing active spin signs gives the following unnormalized overlap weights:

| \((\rho_2,\rho_3)\) | Weight |
| --- | --- |
| \((-1,-1)\) | \(4\cosh(2\beta)e^{2h}\) |
| \((+1,+1)\) | \(4\cosh(2\beta)e^{-2h}\) |
| \((+1,-1)\) | \(4\) |
| \((-1,+1)\) | \(4\) |

Given the minus-minus color pattern, the minus FK connection probability is \(\tanh(2\beta)\). Therefore

\[
H_C(2,3)
=\frac{e^{2h}\sinh(2\beta)}
{2[\cosh(2\beta)\cosh(2h)+1]}.
\tag{17}
\]

At \(\beta=h=\log2\), use \(e^{2h}=4\), \(\cosh(2\beta)=17/8\), and \(\sinh(2\beta)=15/8\). This gives the exact strict comparison

\[
H_C(2,3)=\frac{240}{353}
>\frac35
=G^{\mathrm f}_{D,\beta}(2,3).
\tag{18}
\]

An independent direct enumeration over all \(2^8\) doubled-spin configurations reproduces \(240/353\). It uses the original two-replica Boltzmann weight, multiplies by \(15/16\) for the required internal plus opening, by \(1/16\) for each outgoing edge that has equal active plus signs and is required closed, and by \(15/16\) for the minus connection when the two exterior signs are equal and active minus. Other outgoing edges are automatically unavailable or closed. Taking the ratio of the joint event weight to the plus-cluster event weight gives (18), without using the bilayer identity.

## Critical-model scope

Equations (3)–(16) apply in every finite free nearest-neighbor box at the actual coupling \(\beta_c\). The square check (18) uses \(\log2\) only to give a rational finite calculation. It neither identifies a critical infinite-volume exterior cluster law nor disproves a comparison requiring additional typical critical-cluster geometry.

For fixed source labels, \(p_G\) in (13) has the prescribed free-box limit because its numerator and positive denominator are finite spin correlations. The averaged expression in (14) therefore has the corresponding limit through that identity. No limit of the random deleted domain or its individual conditional exterior measures is needed or asserted. The exact decomposition (15) exposes the boundary estimate that a critical geometric argument would have to address. Neither that estimate nor a positive macroscopic fourth defect is established here.

An independent derivation and two complete written reviews passed all 18 equations. They checked the doubled partition-function normalization, the fixed-anchor full-cluster event and its exact probability, invariance under further revelation of internal bonds and cluster sign, the bilayer factor and both connectivity comparisons, the frozen-boundary ghost argument, the current normalization and compensation sign, the rational square example, and the restricted free-box limiting statement. Direct exact enumeration independently checked the square value without using the bilayer representation.
