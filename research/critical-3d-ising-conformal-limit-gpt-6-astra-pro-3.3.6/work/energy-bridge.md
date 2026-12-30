# Energy reconstruction and the physical fourth amplitude

Research date: 2026-10-09. Unit: Ising 3.3.6. This note gives two exact boundaries for using the frozen parity-plus-energy reconstruction theorem as a bridge to the original fourth amplitude.

First, conditioning the original clock insertion on complete parity and physical energy can make the insertion negative, even on a free induced cubic tree with four distinct sources and a cooling edge disjoint from every source. Its unnormalized source amplitude has strictly negative logarithmic curvature in the physical cooling coordinate. It therefore cannot be replaced by a positive physical-energy Laplace transform.

Second, a family of such actual finite ferromagnets has identical source parity laws, asymptotically identical full positive source lifts in both directed relative entropies, and exact energy-record reconstruction, while its fixed-normalization fourth deficit loses any prescribed power of the source separation. The usual dimensionless collision deficit has exactly the same relative loss because its two pair denominators do not change under this cooling.

These are finite-graph results and method boundaries. They are not counterexamples to the complete homogeneous critical infinite-lattice problem. In particular, their critical source entropy is of order the source separation, unlike the logarithmic ceiling already proved for the original four smooth sources on the full cubic lattice.

## Frozen input and selected question

The frozen predecessor is Defect Ultra at commit 11f4cb071a9f4fc96087f31676fd34b64c152979. The following complete main proofs were read for this investigation.

| Source | Adopted content and limit |
| --- | --- |
| [Positive parity construction](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/charged-cut-parity-response.md) | The original normalized clock insertion, positive Gram kernel, vacuum-conditional lift, and separate conditional-kernel contribution to the physical response. |
| [Source information theorem](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-source-information-transfer.md) | The actual source family and its common support; the source score is retained after parity projection. |
| [Energy-record theorem](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-energy-record-reconstruction.md) | Complete parity and total physical cooling energy admit an exact critical conditional decoder throughout the original prescribed cooling interval. |
| [Local score and compensation](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-local-score.md) | The original full thermal response remains a source energy shift minus the nonnegative pair-covariance term plus a smaller transported remainder. |
| [Retained-cost compensation](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/retained-cost-compensation.md) | The improved exact capped correction retains the actual entropy term; its useful upper fraction remains open. No new retained-cost bound is assumed here. |

The new question is whether the additional physical energy turns the *source amplitude*, as well as the conditional vacuum law, into a positive exponential family whose convexity could remove the remaining source score. The first theorem answers that question negatively in a source-excluding, critically bounded finite cubic example. The second theorem quantifies why normalized source-law reconstruction alone does not control the amplitude.

The proofs below are self-contained finite Ising calculations. The frozen reconstruction result supplies the research motivation and definitions, rather than an unproved premise of either counterexample.

## Exact tree and fixed normalization

Let \(G_{N,L}\) have the central path

\[
(0,0,0),(1,0,0),\ldots,(N,0,0),
\]

two left arms with vertices \((0,\pm r,0)\), \(1\le r\le L\), and two right arms with vertices \((N,0,\pm r)\), \(1\le r\le L\). Only nearest-neighbor edges joining these listed vertices occur. This is a finite induced subgraph of \(\mathbb Z^3\), is a tree, and has maximum degree three. It has \(N+4L\) edges.

The four source vertices are the ends of the four arms, ordered so that sources 1 and 2 lie on the left and sources 3 and 4 lie on the right. They are all distinct. When \(L=N\), their mutual Euclidean separations are between \(\sqrt3N\) and \(2N\). The central window \(W_N\) consists of its \(N\) central path edges, and its endpoint set is at distance at least \(L\) from every source.

Use the zero-field finite free-boundary Ising law. Give every arm edge a fixed coupling \(K>0\), and every central edge coupling

\[
j=J-u,\qquad 0\le u\le J/2.
\tag{1}
\]

The critical-bounded specialization is \(K=J=\beta_c\). The changed graph is still finite and has deleted ambient cubic bonds; this specialization does not make it the homogeneous infinite critical state.

Let \(M_i=w_i\sigma_{x_i}\), with arbitrary fixed \(w_i>0\), and put

\[
A=\prod_{i=1}^4w_i,\qquad
D_N(u)=-\operatorname{cum}(M_1,M_2,M_3,M_4),\qquad
C_{ij}(u)=\langle M_iM_j\rangle.
\]

All \(w_i\), source vertices, arms, and the window remain fixed during cooling. Write \(t_r=\tanh r\).

On a free tree, the change of variables from spins to one root spin and the edge products is bijective. The root is uniform and the edge products are independent, with

\[
\mathbb P_r(b)=\frac{1+t_rb}{2},\qquad b\in\{-1,1\}.
\tag{2}
\]

Consequently a spin product equals the product of \(t_r\) over edges with an odd number of its source insertions on either side. In particular,

\[
\begin{aligned}
C_{12}&=w_1w_2t_K^{2L},&
C_{34}&=w_3w_4t_K^{2L},\\
C_{13}C_{24}&=At_K^{4L}t_j^{2N},&
C_{14}C_{23}&=At_K^{4L}t_j^{2N},\\
\langle M_1M_2M_3M_4\rangle&=At_K^{4L}. &&
\end{aligned}
\]

The central edges separate two sources from two sources, so they do not occur in the last line. Therefore

\[
\boxed{
D_N(u)=2At_K^{4L}t_{J-u}^{2N},\qquad
c_N(u):=\frac{D_N(u)}{2A}=t_K^{4L}t_{J-u}^{2N}.
}
\tag{3}
\]

The dimensionless deficit with the fixed left/right pairing is

\[
\boxed{
\delta_N(u):=\frac{D_N(u)}{2C_{12}C_{34}}=t_{J-u}^{2N},\qquad
\frac{\delta_N(u)}{\delta_N(0)}
=\frac{D_N(u)}{D_N(0)}.
}
\tag{4}
\]

Thus the example retains both the physical fourth deficit and its standard pair normalization. Neither pair denominator is cooled, changed, or chosen after observing the answer.

## Original positive source law on the tree

Take four independent physical replicas. At each vertex define

\[
p_x=\prod_{r=1}^4\sigma_x^{(r)}.
\]

For an edge \(e=xy\), write \(b_e^{(r)}=\sigma_x^{(r)}\sigma_y^{(r)}\) and \(q_e=\prod_rb_e^{(r)}=p_xp_y\). Given a root parity, the edge parities and complete site parity determine one another. In the free-tree vacuum, the four root spins are uniform, the edge four-vectors are independent, and

\[
\rho_r(b)=\prod_{\alpha=1}^4\frac{1+t_rb^{(\alpha)}}2,\qquad
\pi_r(q)=\frac{1+qt_r^4}{2}.
\tag{5}
\]

Use exactly the two-clock insertion underlying the frozen source construction:

\[
z_x=\frac{e^{-i\pi/4}}{\sqrt2}
(\sigma_x^{(1)}+i\sigma_x^{(2)}),\qquad
z'_x=\frac{e^{-i\pi/4}}{\sqrt2}
(\sigma_x^{(3)}+i\sigma_x^{(4)}),
\]

\[
F=\operatorname{Re}\prod_{i=1}^4z_{x_i},\qquad
F'=\operatorname{Re}\prod_{i=1}^4z'_{x_i},\qquad
X=\frac{F+F'}2.
\tag{6}
\]

The four phases lie on the ordinary four-state clock. Expanding the product in one pair of independent replicas gives \(\mathbb E X=D_N/(2A)=c_N\). Let

\[
P_u(p)=\mathbb E_{\mathbb V_u}(X\mid p),\quad
\mu_u^{\rm src}(dp)=\frac{P_u(p)}{c_N(u)}\pi_u(dp),\quad
\nu_u(d\sigma)=\frac{P_u(p)}{c_N(u)}\mathbb V_u(d\sigma).
\tag{7}
\]

These are the original positive parity source and its vacuum-conditional lift, not independent replicas with inserted spin sources.

Two elementary conditional edge means suffice:

\[
g_r(q):=\mathbb E_{\rho_r}(b^{(1)}\mid q)
=\frac{t_r+qt_r^3}{1+qt_r^4}>0,
\]

\[
f_r(q):=\mathbb E_{\rho_r}(b^{(1)}b^{(2)}\mid q)
=\begin{cases}
2t_r^2/(1+t_r^4),&q=+1,\\
0,&q=-1.
\end{cases}
\tag{8}
\]

For the first identity, multiply \(b^{(1)}\) by \((1+q\prod_rb^{(r)})/2\) and use replica independence. The second uses the same calculation with \(b^{(1)}b^{(2)}\). These are exact conditional probabilities; no source FKG is assumed.

To propagate a single clock charge along an arm, fix the parent spins. Directly from (6),

\[
\frac{z_y}{z_x}
=\frac12\left[b^{(1)}+b^{(2)}
+i\sigma_x^{(1)}\sigma_x^{(2)}
(b^{(2)}-b^{(1)})\right].
\]

Replica permutation symmetry makes the imaginary conditional mean zero, and the real mean is \(g_r(q)\). Iterating the arm edges therefore multiplies a charge by their \(g_K(q_e)\), independently of the endpoint spins. After integrating the four arms, the first clock product is

\[
\left(\prod_{e\ {\rm in\ arms}}g_K(q_e)\right)z_a^2z_b^2,
\]

where \(a,b\) are the central endpoints. Since \(z_x^2=\sigma_x^{(1)}\sigma_x^{(2)}\), its remaining factor is the product of \(b_e^{(1)}b_e^{(2)}\) along the central path. The second clock gives the equal conditional mean with replicas 3 and 4. Independent edges, after fixing their parities, give the complete kernel

\[
\boxed{
P_u(p)=
\left(\prod_{e\ {\rm in\ arms}}g_K(q_e)\right)
f_{J-u}(+)^N
\mathbf1_{\{q_e=+\ {\rm for\ every}\ e\in W_N\}}.
}
\tag{9}
\]

In particular, the support is unchanged during cooling. To check the normalization directly, note that

\[
\sum_q\pi_r(q)g_r(q)=t_r,\qquad
\pi_r(+)f_r(+)=t_r^2.
\]

Averaging (9) proves exactly (3).

The full positive source law has the following independent bond representation:

\[
\boxed{
\nu_u=
{\rm Uniform}(\hbox{four root spins})
\prod_{e\ {\rm in\ arms}}
\left[\frac{g_K(q_e)}{t_K}\rho_K(db_e)\right]
\prod_{e\in W_N}
\left[\frac{\mathbf1_{\{q_e=+\}}}{\pi_{J-u}(+)}
\rho_{J-u}(db_e)\right].
}
\tag{10}
\]

Each factor is normalized. The amplitude factor \(f_{J-u}(+)^N\) has canceled from this probability law against its original normalization, but it has not disappeared from the physical deficit (3).

The source parity law consequently has deterministic \(q_e=+\) on the central path and fixed laws on every arm. Thus

\[
\boxed{\mu_u^{\rm src}=\mu_0^{\rm src}\quad(0\le u\le J/2).}
\tag{11}
\]

The source parity Fisher information is identically zero along this path. This statement concerns the source parity family (7), not the vacuum parity Fisher information.

## A negative physical-energy fiber

Set \(N=L=1\) for the six-vertex double star, and condition on complete parity \(p_x=+1\) at every vertex. This event has positive vacuum probability at every positive coupling. Let

\[
E=\sum_{\alpha=1}^4b_{ab}^{(\alpha)}\in\{-4,0,4\}
\]

be the physical four-replica energy of its one-edge source-excluding window. Set

\[
h_K=g_K(+)=\frac{\sinh(4K)}{\cosh(4K)+3}>0.
\]

After the leaf bonds are averaged, the source insertion is \(h_K^4\) times the average of the two central pair products. On parity \(+\), these pair products agree. At \(E=\pm4\) they are \(+1\). At \(E=0\), two of the six equally weighted bond four-vectors have pair product \(+1\), and four have pair product \(-1\). Hence

\[
\boxed{
\mathbb E_{\mathbb V_u}(X\mid p,E)
=h_K^4
\begin{cases}
1,&E=\pm4,\\
-1/3,&E=0.
\end{cases}
}
\tag{12}
\]

The conditional result is independent of \(u\), as required by the exact physical-energy reconstruction mechanism. It is nevertheless negative on the zero-energy fiber.

The ordinary positive kernel remains

\[
P_u(p)=h_K^4
\frac{\cosh(4(J-u))-1}{\cosh(4(J-u))+3}>0.
\tag{13}
\]

For the critical conditional reference at \(u=0\), define the same unnormalized source amplitude as in the frozen source-information construction,

\[
a_u(p)=\mathbb E_{\mathbb V_0}(Xe^{-uE}\mid p).
\]

The multiplicities of \(E=-4,0,4\) are \(1,6,1\). Substitution of (12) gives

\[
\boxed{
a_u(p)=h_K^4
\frac{\cosh(4(J-u))-1}{\cosh(4J)+3},\qquad
-\partial_u\log a_u=4\coth(2(J-u))>4,
}
\tag{14}
\]

\[
\boxed{\partial_u^2\log a_u=-8\operatorname{csch}^2(2(J-u))<0.}
\tag{15}
\]

The effective source energy in (14) lies above the maximum physical energy \(4\). The logarithm of a positive energy Laplace transform is convex, because its second derivative is the variance under the corresponding positive tilted measure. Equation (15) therefore excludes any parameter-independent positive measure whose Laplace transform agrees with this \(a_u(p)\) on an open cooling interval. The exclusion holds even if the proposed measure uses other real energy values, provided its Laplace transform is finite on that interval. Adding an affine function to the log amplitude, corresponding to a deterministic energy shift or multiplicative constant, cannot change the negative curvature.

The signed physical source measure and the positive reconstruction law are distinct. If

\[
h(p,E)=\mathbb E_{\mathbb V_0}(X\mid p,E),\qquad
\kappa_0(dE\mid p)=\mathbb V_0(E\in dE\mid p),
\]

then \(a_u(p)=\int h(p,E)e^{-uE}\kappa_0(dE\mid p)\). The density \(h\) is signed by (12). The observed law of \((p,E)\) under the positive lift is instead weighted by the positive scalar \(P_u(p)/c_N(u)\). It is this latter law, with its original \(u\)-dependent kernel factor and normalization, that the frozen energy-record theorem reconstructs exactly.

The example proves neither negativity of the full cubic source remainder nor failure of the reconstruction theorem. It disproves positivity of the finer source insertion and the resulting physical-energy log-convexity shortcut.

## Vanishing source-law distance with a polynomial amplitude loss

Return to arbitrary \(N,L\). On a central source edge, its energy \(e=\sum_\alpha b^{(\alpha)}\) has the positive conditional law

\[
\mathbb P_j^+(e)
=\frac{1}{Z_+(j)}
\begin{cases}
e^{-4j},&e=-4,\\
6,&e=0,\\
e^{4j},&e=4,
\end{cases}
\qquad Z_+(j)=2\cosh(4j)+6.
\tag{16}
\]

Its mean is \(4g_j(+)\) and its variance is at most \(16\), since \(e\in[-4,4]\). Equation (10) shows that only these \(N\) independent edge laws change with cooling. For the total window energy \(E_N=\sum_{e\in W_N}e\),

\[
\boxed{
\frac{d\nu_u}{d\nu_0}
=\frac{e^{-uE_N}}{\mathbb E_{\nu_0}e^{-uE_N}}.
}
\tag{17}
\]

This particular full positive source family really is a positive physical-energy exponential family. That fact is compatible with (15): the source amplitude \(a_u(p)\) and the normalized full source law \(\nu_u\) are different objects. Equation (17) loses the scalar source amplitude present in (14).

Let \(V_+(r)=\operatorname{Var}_{\mathbb P_r^+}e\le16\). Bounded-energy differentiation gives the two exact entropy identities

\[
\begin{aligned}
D_{\rm KL}(\nu_u\Vert\nu_0)
&=N\int_0^u v V_+(J-v)\,dv,\\
D_{\rm KL}(\nu_0\Vert\nu_u)
&=N\int_0^u (u-v)V_+(J-v)\,dv.
\end{aligned}
\]

Consequently

\[
\boxed{
D_{\rm KL}(\nu_u\Vert\nu_0),
D_{\rm KL}(\nu_0\Vert\nu_u)\le8Nu^2,\qquad
\operatorname{TV}(\nu_u,\nu_0)\le2u\sqrt N.
}
\tag{18}
\]

Here total variation is one half of the \(L^1\) distance. These are statements for the complete four-replica spin law, not only the energy marginal or a selected observable. Its physical-coordinate Fisher information is \(NV_+(J-u)\le16N\).

In contrast, the fixed physical amplitude obeys

\[
\frac{D_N(u)}{D_N(0)}
=\left[\frac{\tanh(J-u)}{\tanh J}\right]^{2N}.
\]

Since \(\partial_r\log\tanh r=2/\sinh(2r)\) decreases in \(r\),

\[
\boxed{
\frac{D_N(u)}{D_N(0)}
=\frac{\delta_N(u)}{\delta_N(0)}
\le\exp\left[-\frac{4Nu}{\sinh(2J)}\right].
}
\tag{19}
\]

For any fixed \(\lambda>0\), choose the deterministic physical cooling

\[
u_N=\lambda\frac{\log N}{N}.
\]

It belongs to \([0,J/2]\) for all sufficiently large \(N\). Equations (18) and (19) give

\[
\boxed{
\begin{gathered}
D_{\rm KL}(\nu_{u_N}\Vert\nu_0),
D_{\rm KL}(\nu_0\Vert\nu_{u_N})
\le8\lambda^2\frac{(\log N)^2}{N}\longrightarrow0,\\
\operatorname{TV}(\nu_{u_N},\nu_0)
\le2\lambda\frac{\log N}{\sqrt N}\longrightarrow0,\\
\mu_{u_N}^{\rm src}=\mu_0^{\rm src},\qquad
\frac{D_N(u_N)}{D_N(0)}
=\frac{\delta_N(u_N)}{\delta_N(0)}
=N^{-4\lambda/\sinh(2J)}(1+o(1)).
\end{gathered}
}
\tag{20}
\]

For the last equality, Taylor expansion of the fixed smooth function \(\log\tanh r\) on \([J/2,J]\) has total error \(O(Nu_N^2)=o(1)\). Any prescribed negative power \(N^{-\gamma}\) is obtained with \(\lambda=\gamma\sinh(2J)/4\).

Energy-record recovery stays exact. Indeed conditioning the original vacuum on \((p,E_N)\) makes the physical cooling factor constant on each fiber, so its conditional kernel is the \(u=0\) kernel. The source factor \(P_u(p)/c_N(u)\) is already constant on that fiber. Thus the original decoder reconstructs \(\nu_u\) exactly for every \(u\), while (20) still holds. Equation (17) gives an additional direct verification in this special family.

This proves that no relative-amplitude continuity theorem based only on the distances of these normalized source laws, or only on their exact energy-record sufficiency, can hold uniformly over this finite induced-cubic class. It does not exclude a theorem using further geometric and critical input specific to the original full lattice.

## The remaining physical score is explicit

The example also locates the physical source-score term without redefining it. At one central edge \(e\), take the local derivative in its coupling \(J_e\), keeping every other coupling fixed, and evaluate at the common central background \(J_e=j\). The logarithmic fourth-amplitude derivative, the centered full source energy mean, and their difference are

\[
\ell_e=\left.\partial_{J_e}\log D_N\right|_{J_{e'}=j\ (e'\in W_N)}=\frac4{\sinh(2j)},\qquad
v_e=\mathbb E_{\nu_u}\sum_\alpha
(b_e^{(\alpha)}-t_j)=4[g_j(+)-t_j],
\]

\[
\boxed{
k_e=\ell_e-v_e
=\partial_j\log f_j(+)
=4[\coth(2j)-g_j(+)]>0.
}
\tag{21}
\]

The identity uses \(\coth(2j)-\tanh j=1/\sinh(2j)\). Summing over the central path multiplies every quantity by \(N\). The observed source parity score is zero by (11), yet the separate scalar derivative \(\partial_j\log P_u\) is nonzero and supplies most of this finite-tree response. Its cancellation in the normalized parity score involves \(\partial_j\log c_N\) and the vacuum parity score. Recovering the latter two probability laws does not determine or bound the physical fourth amplitude without retaining that scalar information.

This is not a sign calibration for the original leading pair-covariance cancellation on the full lattice. It shows by an exact physical example why removing the source-score term from that problem is not justified by sufficiency or Fisher-loss identities.

## Critical scope and useful next input

The ambient critical value \(K=J=\beta_c\), the source-excluding window, four distinct sources, fixed positive weights, full physical source lift, and both physical and pair-normalized deficits are retained throughout the examples. Taking \(L=N\) also retains macroscopic separation of all four point sources.

The following original hypotheses are absent:

* The underlying graph is a finite induced tree rather than all of \(\mathbb Z^3\) with every nearest-neighbor coupling present.
* The sources are four fixed point insertions, not the original independently summed smooth profiles on the full cubic lattice.
* The window has \(N\) edges rather than the original \(O(R^3)\) collar.
* The central window separates sources \(\{1,2\}\) from \(\{3,4\}\). The original collar separates source 1 from the other three. The present two-versus-two cut is the reason for the doubled central clock charge and the factor \(f_j(+)\); no one-versus-three separation claim is made.
* At \(K=J=\beta_c\) and \(L=N\), the original normalization is \(c_N(0)=t_{\beta_c}^{6N}\), so its density ceiling is \(\eta_N=-6N\log t_{\beta_c}\). It does not obey the original \(\eta_R(0)\le6\log R+C\).

The last distinction is quantitative, not only a loose ceiling. By (10), the actual source relative entropy against the corresponding vacuum is at least

\[
D_{\rm KL}(\nu_0\Vert\mathbb V_0)
\ge N\log\frac{1}{\pi_J(+)}
=N\log\frac{2}{1+t_J^4}>0
\]

with a fixed positive coefficient. The equality contributions from the arm laws are nonnegative. The finite-tree family therefore cannot rule out a stronger bridge that simultaneously uses the original logarithmic source entropy, source diffuseness, and three-dimensional geometry.

For Ising 3.3.6, the concrete conclusion is to retain the exact energy reconstruction as an information result and seek a separate estimate on the physical scalar source kernel or its leading covariance compensation. Positive current-multiplicity or Gram-feature representations are not excluded by the negative physical-energy fiber, because their counting variables and coefficient measures are different. A useful new current estimate must keep its actual source normalizer and vacuum correction; a formal change of thermal coordinate or another sufficient statistic alone does not resolve the gap.

## Exact check and review status

The [dedicated check](../check/energy_bridge_exact.py) enumerates all \(16^5=1{,}048{,}576\) four-replica bond configurations of the six-vertex tree with the four root spins fixed. Individual global replica flips leave the four-source clock insertion invariant, so this fixes a redundant root factor without changing any conditional expectation. The insertion is evaluated directly from the physical source spins via (6), before applying any parity factorization.

The check uses five rational bond tangents and integer Gibbs weights to verify (9) in all 32 edge-parity sectors. In the all-plus sector it independently groups by the exact central energy and the leaf energy exponent, verifying every coefficient of (12) as a Laurent-polynomial identity for arbitrary common leaf coupling. A separate exact character transfer enumerates all 510 parity strings of central paths of lengths 1 through 8 and verifies the zero sectors and the nonzero central factor in (9). Only integer and rational arithmetic enter these comparisons.

Run from this unit with

    uv run --no-project python check/energy_bridge_exact.py

The mathematical inequalities (18)–(20) are proved from the full-law factorization and bounded energy above; they are not inferred from a numerical fit. The check is a development verification of the underlying raw-spin and transfer formulas, not an independent manuscript review. The completed [nonparticipating review](../msg/energy-bridge-review.md) independently reconstructs the frozen-law identification, source factorization, conditional sign, full-law KL estimate, fixed pair normalization, and scope. Its requested clarification of the local derivative in (21) and the two-versus-two cut restriction were incorporated, and the reviewer verified the actual revised text and passed the manuscript. This final review-link change is metadata only.

No previous unit was modified. No remote commit, forum message, or old verifier rerun was performed by the author of this note.

