# Odd-source annular insertion and a one-sided source-weight deficit

Written 2026-10-06. A direct annular insertion in the current sector with sources \(\{u\}\cup P\), where \(P\) is a fixed odd set of distant ports, gives a finite comparison with a mixture of pair-source local laws. The source current remains the first color. This comparison does not require the simultaneous inner/outer mixing term used in the earlier inverse-multiplicity argument. Its second moment instead contains an explicit one-sided deficit of the annular average of \(f_z=\langle\sigma_z\sigma_P\rangle\) relative to \(f_u\).

The pair-source two-hit inequality cannot be extended by simply replacing its far two-point function with \(f_z\). A three-arm tree disproves that finite-graph extension. A component-record calculation repairs it by adding a nonroot remote-source hit term, with its complete source normalization. In the actual critical three-dimensional model, that correction has a quantitative bound. The annular deficit itself has not been shown small. The principal result below is an unconditional local-TV budget containing this deficit, not a general odd-source convergence rate.

## 1. Inputs, versions, and scope

The model-specific statements concern only the prescribed zero-field critical free nearest-neighbor Ising state on \(\mathbb Z^3\). The finite identities hold on any finite connected graph with positive finite ferromagnetic edge couplings. All currents retain complete nonnegative integer counts.

The following input files are pinned at the published snapshot [ebfb540c78310f8b4ed4da2ea20fb96508fa8633](https://github.com/TheorySwampland/ising-model/commit/ebfb540c78310f8b4ed4da2ea20fb96508fa8633). Their local bytes were read and their SHA256 and Git-blob values were recomputed for this note.

| Input and precise use | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [local-odd-cluster-source-channel.md](local-odd-cluster-source-channel.md), §§1–6: source multiplicity, restricted colored switching, inverse exterior statistic, and the existing qualitative local odd-source limit | 31843 | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| [source-multiplicity-response.md](source-multiplicity-response.md), §§1–2, especially Theorem 1, (7)–(10): root-excluded source hit | 32428 | 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 | ed714c80d02efcaac1d3136261465a64e5869dd6 |
| [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), (1), (2), (10)–(11), and §5: actual two-point envelopes, relative transport, and the uniform bridge bound | 13741 | 3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d | 7680484a096691cdb42b0691ca1bca5cd16af385 |
| [growing-window-pair-source-iic.md](growing-window-pair-source-iic.md), §§2–7: inner-only annular comparison, full regular-annulus estimates, the finite-to-local full-count passage, and the published pair-local rate | 28986 | ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c | 506c1e26fec2d199b99808cc499b86ac24cca65e |
| [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md), §1: adoption and reconstruction of the original all-scale lower bound \(\chi_R\ge cR^{4/3}\) for the prescribed infinite critical state | 9079 | f402206c5d69162d104eb40242e3f39ac7826f40f72243b542ed34699ea21858 | 6aad6cd5c57294c671387475d03064ef6e244fff |
| [review-susceptibility-tangent-budget.md](review-susceptibility-tangent-budget.md), §§1–2: independent review of the same adopted susceptibility input and its primary hypotheses | 7608 | a69bd0242c04c36fc7da45b3057eca4e8f2a78211b875009704d003fad0d5c53 | 4741386420555a36f2e785249a745fd3cbe9d7e4 |

The current convention and ordinary switching are those of [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), §2.1, Lemma 2.3, (2.4)–(2.7). Its Definition 5.2 gives the regular-scale properties P1–P4, and Theorem 3.1 supplies the existing current IIC. These precise primary locations were reopened for this note. The finite-source local limits recalled immediately after (2.7) suffice here; no unrestricted infinite connection event is passed through weak convergence.

The pair-only two-hit precedent is [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.2, Proposition A.3, (A.10)–(A.16), whose finite proof was reread. Its original statement has one pair of sources. Section 5 below proves the needed corrected statement rather than extending that proposition without its source restriction.

The two complete susceptibility input files were reread for the regular-radius refinement below. Their source table pins the older original-unit [susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md), blob 4e52753101323f8d104c95965d2e9829aebdff97, and [susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md), blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b, both at commit 21bffd256553e5c1d07b0ba5a71c80418b238a84. Only \(\chi_R\ge cR^{4/3}\) is needed here. The stronger divergence proved there, and any newer count of regular scales, are not needed.

The source identities, nonroot estimate, qualitative odd projection, pair-local theorem, and susceptibility lower bound already belong to the preceding work and its stated prior provenance. They are not new conclusions of this note. The finite component correction and the resulting annular deficit account are the contribution isolated here. The direct multi-source insertion was discussed with the root agent; the source-multiplicity agent independently checked the correction and the ordered-scale bookkeeping before the manuscript was frozen. The root proposed using the older susceptibility input to improve the regular-radius correction from \(R_j^2\) to \(R_j^{5/3}\), and the source-multiplicity agent independently checked that substitution. This disclosed collaboration does not substitute for the subsequent full-file review.

## 2. Finite laws and exact source normalizations

Let \(\Gamma=(V,E)\) be finite and connected. For an even source set \(B\), write

\[
w_\Gamma(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_B(\Gamma)=\sum_{\partial n=B}w_\Gamma(n),
\qquad
g_B^\Gamma=\frac{Z_B(\Gamma)}{Z_0(\Gamma)},
\qquad
\mu_B^\Gamma(n)=\frac{w_\Gamma(n)\mathbf1_{\{\partial n=B\}}}{Z_B(\Gamma)}.
\tag{1}
\]

Write \(G_{xy}^\Gamma=g_{\{x\}\triangle\{y\}}^\Gamma\), so \(G_{xx}^\Gamma=1\), and \(Q_\Gamma^{B,D}=\mu_B^\Gamma\otimes\mu_D^\Gamma\). A connection always uses the positive support of the actual integer sum of the two indicated currents. Full-graph even source partitions in this section are positive. On a deleted, possibly disconnected graph, a source partition may be zero and is retained as zero.

Fix distinct ports \(P\), \(|P|=k\) odd, and a root \(u\notin P\). In the following definitions \(x\notin P\). Put

\[
A=\{u\}\cup P,\qquad T_z=\{z\}\cup P,\qquad
f_x=g_{\{x\}\cup P},\qquad Q_A=Q^{A,0},
\qquad I_z=\{u\leftrightarrow z\}.
\tag{2}
\]

Here and throughout the finite proof, graph superscripts may be suppressed, but every partition and correlation in an identity belongs to the same \(\Gamma\). Markers \(z\) lie outside \(\{u\}\cup P\). Under \(Q_A\), the current with source set \(A\) is the first color. Ordinary switching gives

\[
a_z:=Q_A(I_z)
=\frac{Z_{uz}Z_{T_z}}{Z_AZ_0}
=\frac{G_{uz}f_z}{f_u},
\qquad
Q_A(I_z H)=a_z\,Q^{uz,T_z}(H)
\tag{3}
\]

for every bounded total-current function \(H\). In the last law \(u\leftrightarrow z\) is forced by the first current.

We will also use the existing finite multiplicity identity

\[
S_x:=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}}
=f_x\Omega_x,\qquad 1\le\Omega_x\le k.
\tag{4}
\]

Indeed, under \(Q^{\{x\}\cup P,0}\), the number \(K_x=|P\cap C_x|\) is odd and belongs to \([1,k]\), and switching gives \(\Omega_x=E K_x=S_x/f_x\). After taking spin limits we use the ratio \(S_x/f_x\) and its inherited bounds, without needing a new infinite-volume connection identity.

## 3. A restricted insertion and its common submeasure

Let \(S\subset V\) contain \(u\), with \(S\cap P=\varnothing\), and place all markers outside \(S\). For the total \(\mathsf N=n_1+n_2\), define

\[
\mathcal E_z^S(\mathsf N)
=
\{\exists b\le\mathsf N:\ \partial b=T_z,\ b|_{E(S)}=0\},
\qquad
\gamma_z=Q^{uz,T_z}.
\tag{5}
\]

The observed variable is

\[
Y_S=(n_1|_{E(S)},\,n_2|_{E(S)},\,\mathsf N).
\]

For every bounded \(F(Y_S)\), the exact raw identity is

\[
Z_AZ_0\,E_{Q_A}[\mathbf1_{\mathcal E_z^S}F(Y_S)]
=Z_{uz}Z_{T_z}\,E_{\gamma_z}[\mathbf1_{\mathcal E_z^S}F(Y_S)].
\tag{6}
\]

To prove this, fix all total counts and label the strands on each edge. On the event in (5), select a feasible subset from the labeled total alone and exchange its colors. Its boundary \(T_z\) changes \((A,0)\) to \((uz,T_z)\) and conversely. Both internal color counts are fixed, as is the total everywhere. The same selected subset gives the inverse map. Every labeled coloring of the fixed total has common weight \(\prod_eJ_e^{\mathsf N_e}/\mathsf N_e!\); summing color choices recovers all factorials in (1).

The remaining current \(\mathsf N-b\) has source set \(uz\), so

\[
\mathcal E_z^S\subset I_z.
\tag{7}
\]

Under \(\gamma_z\), if all source-bearing components of the second, single \(T_z\)-current avoid \(S\), their union supplies the subcurrent in (5). Vacuum components of either color are unrestricted.

Take finite disjoint marker sets \(\mathcal A_1,\ldots,\mathcal A_L\), \(L\ge1\), and define

\[
A_j=\sum_{z\in\mathcal A_j}a_z,\qquad
U_j=\frac1{A_j}\sum_{z\in\mathcal A_j}\mathbf1_{I_z},\qquad
U=\frac1L\sum_{j=1}^L U_j,\qquad
w_z=\frac{a_z}{LA_j}\quad(z\in\mathcal A_j).
\tag{8}
\]

Every \(A_j>0\), and \(E_{Q_A}U_j=E_{Q_A}U=1\). On the \(Y_S\) observation space, the probability measures \(UQ_A\) and \(\lambda=\sum_z w_z\mathcal L_{\gamma_z}(Y_S)\) have the common submeasure

\[
\zeta(dY_S)
=\sum_j\sum_{z\in\mathcal A_j}
\frac{Q_A(\mathbf1_{\mathcal E_z^S}\,dY_S)}{LA_j}
=\sum_z w_z\,\gamma_z(\mathbf1_{\mathcal E_z^S}\,dY_S).
\tag{9}
\]

Its missing mass is exactly

\[
\rho^\Gamma=1-\zeta(1)
=\sum_z w_z\,\gamma_z((\mathcal E_z^S)^c)
\le
\sum_z w_z\,\mu_{T_z}^\Gamma
\{\text{a source-bearing component meets }S\}.
\tag{10}
\]

The two residual measures each have mass \(\rho^\Gamma\). For a first-color inner observable \(0\le F\le1\), independence of the two colors under \(\gamma_z\) gives \(\lambda(F)=\sum_z w_z\mu_{uz}^\Gamma(F)\), while Cauchy–Schwarz gives \(|E_Q[(U-1)F]|\le\frac12\sqrt{\operatorname{Var}_Q U}\). Thus

\[
\boxed{
\operatorname{TV}\!\left(
\mu_A^\Gamma|_{E(S)},\,
\sum_z w_z^\Gamma\mu_{uz}^\Gamma|_{E(S)}
\right)
\le
\tfrac12\sqrt{\operatorname{Var}_{Q_A^\Gamma}U^\Gamma}
+\rho^\Gamma.
}
\tag{11}
\]

This is a finite full-count comparison. It holds for the general odd source set without assuming any mixing theorem. All moments of \(U^\Gamma\) use one law \(Q_A^\Gamma\), and every normalizer in that law is the corresponding finite-graph normalizer.

## 4. The finite source-hit bounds used in the errors

For any even \(T\) and \(y\notin T\), define

\[
\omega_{st}(T)=\frac{G_{st}g_{T\setminus\{s,t\}}}{g_T}\le1,
\qquad
q_y^{st}=\frac{G_{ys}G_{yt}}{G_{st}},
\qquad \{s,t\}\subset T.
\tag{12}
\]

The GKS inequality gives the upper bound on \(\omega_{st}\). Source parity and switching give the already used source-hit bound

\[
Q^{T,0}(y\leftrightarrow T)
\le \sum_{\{s,t\}\subset T}\omega_{st}(T)q_y^{st}.
\tag{13}
\]

Here is a finite derivation to fix its factors. The component of \(y\), when it contains sources, contains at least two \(T\)-sources. Hence its hit probability is at most \(\frac12\sum_{s\in T}Q^{T,0}(y\leftrightarrow s)\). Each summand equals \(G_{ys}g_{\{y\}\cup(T\setminus s)}/g_T\). In a single current with the latter source set, the component of \(y\) contains another source \(t\in T\setminus s\). Bound this certain event by the sum over \(t\), add a fresh independent vacuum only for each resulting single-current connection upper bound, and switch again. This bounds that summand by \(\sum_{t\ne s}G_{ys}G_{yt}g_{T\setminus\{s,t\}}/g_T\). The factor \(1/2\) converts the ordered pairs into the unordered sum in (13).

For \(T_z=\{z\}\cup P\) and \(v\notin T_z\), the stronger root-excluded estimate of the pinned source-multiplicity note is

\[
e_z^\Gamma(v):=
Q_\Gamma^{T_z,0}(v\leftrightarrow P,\ v\nleftrightarrow z)
\le
\mathscr E_z^\Gamma(v):=
\sum_{\{s,t\}\subset P}
\frac{G_{vs}^\Gamma G_{vt}^\Gamma
g_{T_z\setminus\{s,t\}}^\Gamma}{f_z^\Gamma}.
\tag{14}
\]

Only port–port pairs appear. For completeness, switch \(v,s\) in \(Q^{T_z,0}(v\leftrightarrow s,v\nleftrightarrow z)\), retaining the no-\(z\) event. The residual sourced current after switching has sources \(z,v,P\setminus s\). Its \(v\)-component avoids \(z\) on that event and therefore contains some \(t\in P\setminus s\). The same single-current/fresh-vacuum upper bound as above gives the summand \(G_{vs}G_{vt}g_{T_z\setminus\{s,t\}}/f_z\). Sum over \(s\) and divide by two, since a nonroot component with ports contains at least two of them. This is exactly the root-excluding step of the earlier proof. Define \(e_z(z)=\mathscr E_z(z)=0\) separately for the repeated-marker case.

## 5. Corrected two-hit bound with complete component records

Fix \(z,v\notin\{u\}\cup P\), initially \(z\ne v\), and set \(T=T_z\). Compare the laws

\[
Q^{T,0}\quad\text{and}\quad Q^{T,uz}.
\]

For a record \(C_v=S\), with \(v\in S\) and \(z\notin S\), all crossing counts vanish. Define the internal raw weight

\[
\mathcal I_D(S)=
\sum_{\substack{\partial m_1=D,\ \partial m_2=0\\
\operatorname{supp}(m_1+m_2)\text{ connects all vertices of }S}}
w_{\Gamma[S]}(m_1)w_{\Gamma[S]}(m_2).
\tag{15}
\]

The condition is reflexive when \(S\) has one vertex. An impossible source parity gives \(\mathcal I_D(S)=0\). The base record probability is

\[
Q^{T,0}(C_v=S)
=
\frac{\mathcal I_{T\cap S}(S)\,
Z_{T\setminus S}(\Gamma\setminus S)Z_0(\Gamma\setminus S)}
{Z_T(\Gamma)Z_0(\Gamma)}.
\tag{16}
\]

If \(S\cap\{u,z\}=\varnothing\), its augmented counterpart is

\[
Q^{T,uz}(C_v=S)
=
\frac{\mathcal I_{T\cap S}(S)\,
Z_{T\setminus S}(\Gamma\setminus S)Z_{uz}(\Gamma\setminus S)}
{Z_T(\Gamma)Z_{uz}(\Gamma)}.
\tag{17}
\]

Thus the multiplicative relation, including zero record weights, is

\[
Q^{T,uz}(C_v=S)=Q^{T,0}(C_v=S)\,r_{uz}(S),
\qquad
r_{uz}(S)=\frac{G_{uz}^{\Gamma\setminus S}}{G_{uz}^{\Gamma}}.
\tag{18}
\]

There is no requirement that \(T\cap S\) be empty in (16)–(18). Those internal sources and the outside first-color partition are identical on the two sides and cancel. If \(u\in S\), the augmented record avoiding \(z\) is impossible, since the added pair forces \(u\leftrightarrow z\); set \(r_{uz}(S)=0\) for that case. Domain monotonicity gives \(0\le r_{uz}(S)\le1\). No ratio of two zero component probabilities is taken.

Subtracting the no-hit probabilities gives the exact gain

\[
\Delta_z(v):=
Q^{T,uz}(z\leftrightarrow v)-Q^{T,0}(z\leftrightarrow v)
=
\sum_{\substack{S\ni v\\z\notin S}}
Q^{T,0}(C_v=S)[1-r_{uz}(S)].
\tag{19}
\]

Now separate the records by their internal remote sources. On \(S\cap P=\varnothing\), both internal colors are vacuum and (16) gives

\[
Q^{T,0}(C_v=S)
=Q^{0,0}(C_v=S)\frac{g_T^{\Gamma\setminus S}}{g_T^\Gamma}
\le Q^{0,0}(C_v=S).
\tag{20}
\]

On the other records, \(S\cap P\) is nonempty and even. Their total probability is exactly \(e_z(v)\). Since the bracket in (19) is between zero and one, replace only the source-free records using (20), and extend that vacuum sum to every record avoiding \(z\). The result is

\[
0\le\Delta_z(v)
\le
Q^{uz,0}(z\leftrightarrow v)-Q^{0,0}(z\leftrightarrow v)
+e_z(v).
\tag{21}
\]

The same component-factorization argument under two vacuum colors identifies the full vacuum sum in this display. In particular it includes records containing \(u\), with their bracket equal to one.

The law \(\gamma_z\) in (5) has the opposite color order to the augmented law used in (19). Only total-current connection events occur in the following calculation, so their probabilities agree after exchanging the two independent colors. No equality of these ordered colored laws is asserted, and the local comparison (11) retains the order \((uz,T_z)\). First switching at \(z\), then using (21), gives the corrected two-hit inequality

\[
\boxed{
Q_A(I_zI_v)
\le B(z,v)-a_zG_{zv}^{\,2}+a_z e_z(v),
\qquad
B(z,v)=
\frac{G_{uz}G_{zv}f_v+G_{uv}G_{zv}f_z}{f_u}.
}
\tag{22}
\]

The identities used here are \(Q^{T,0}(z\leftrightarrow v)=G_{zv}f_v/f_z\), \(Q^{uz,0}(z\leftrightarrow v)=G_{uv}G_{zv}/G_{uz}\), and \(Q^{0,0}(z\leftrightarrow v)=G_{zv}^2\). Multiplication by \(a_z=G_{uz}f_z/f_u\) leaves exactly the factors in (22).

Exchanging \(z,v\) gives a second bound with \(a_ve_v(z)-a_vG_{zv}^2\). Consequently the following all-spin majorant is valid:

\[
Q_A(I_zI_v)
\le B(z,v)
+\min\{a_z\mathscr E_z(v),\,a_v\mathscr E_v(z)\}.
\tag{23}
\]

The negative terms have been dropped before taking this minimum. When \(z=v\), the one-hit identity gives \(Q_A(I_z^2)=a_z\), \(B(z,z)=2a_z\), and the signed expression in (22), with \(e_z(z)=0\), is exactly \(a_z\). Thus the repeated-marker terms are covered without applying (14) at its distinguished root.

### The three-arm obstruction to deleting the correction

Take a finite tree with center \(u\) and three arms of the same integer length \(\ell>r\), ending at \(P=\{a,b,c\}\). Every edge has \(\tanh J=t\in(0,1)\). Let \(z\) be at distance \(r\) from \(u\) on the \(a\)-arm and \(v\) at that distance on the \(b\)-arm.

Tree source parity fixes the current parity on each edge. For sources \(uabc\), every edge on all three arms is odd in the source current. Therefore \(I_zI_v=1\) under \(Q^{uabc,0}\). The exact tree spin values are

\[
f_u=t^{3\ell},\qquad f_z=f_v=t^{3\ell-r},
\qquad G_{uz}=G_{uv}=t^r,\qquad G_{zv}=t^{2r},
\qquad a_z=a_v=1.
\tag{24}
\]

Thus \(B(z,v)=2t^{2r}<1\) whenever \(r\) is large enough, disproving the uncorrected extension on a finite ferromagnetic graph. In \(Q^{zabc,0}\), the \(u\)-to-\(z\) segment has even counts in both colors. Each edge of this segment is open in their union with probability \(1-\operatorname{sech}^2J=t^2\), independently on this tree. The \(v\)-component is forced to contain the other two port arms. Hence

\[
e_z(v)=1-t^{2r}.
\tag{25}
\]

This exhibits the omitted source-bearing records directly. It is not a counterexample to a thick full-lattice critical assertion or to the corrected inequality.

## 6. Actual critical coefficients and the annular deficit

From here on, unmarked spin correlations are the actual infinite-volume critical free correlations. Set \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\) and fix the convention

\[
\operatorname{Ann}(R,2R)=\Lambda_{2R}\setminus\Lambda_R.
\]

Fix \(0<\kappa<1/3\). Let \(n,r,M,N\) be positive integer scales with

\[
u\in\Lambda_n,\qquad P\cap\Lambda_N=\varnothing,\qquad
r\ge6n,\qquad M\ge2r,\qquad N\ge C_0M,\qquad
\epsilon=C_\kappa MN^{-\kappa}\le\epsilon_0\le1.
\tag{26}
\]

The geometric constant \(C_0\) is fixed and sufficiently large. Constants below may depend on \(k,\kappa\), the fixed regularity constants, and the model, but not on source directions, mutual port distances, or the scales in (26).

The pinned two-point estimates give

\[
c(1+\|x\|_\infty)^{-2}\le G(x)\le C(1+\|x\|_\infty)^{-1},
\qquad
\left|\log\frac{G_{xp}}{G_{yp}}\right|
\le C_\kappa MN^{-\kappa}
\quad(x,y\in\Lambda_M,\ p\notin\Lambda_N),
\tag{27}
\]

and \(q_v^{st}\le C_\kappa\min(\|v-s\|_\infty,\|v-t\|_\infty)^{-\kappa}\). Since the spectator factors \(g_{P\setminus p}\) in \(S_x\) are nonnegative and common to all roots, (4) gives

\[
\frac{S_x}{S_u}=e^{O(\epsilon)},\qquad
\frac{f_x}{f_u}=\frac{S_x}{S_u}\frac{\Omega_u}{\Omega_x},
\qquad
\frac{e^{-C\epsilon}}{k}\le\frac{f_x}{f_u}\le k e^{C\epsilon}.
\tag{28}
\]

These are constant-factor bounds on \(f_x/f_u\), not a relative error tending to zero. In particular, \(a_x\asymp_kG_{ux}\). The pure-spin error in (14) satisfies

\[
\mathscr E_z(v)\le C_{k,\kappa}(N-M)^{-\kappa}
\le C'_{k,\kappa}N^{-\kappa}
\qquad (z,v\in\Lambda_M,\ z\ne v).
\tag{29}
\]

Choose \(L\ge1\) dyadic regular radii, with P1–P4 understood in Panis's Definition 5.2,

\[
r\le R_1<\cdots<R_L\le M/2,\qquad
R_{j+1}\ge C_{\rm sep}R_j,\qquad
\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j},\qquad
g_j=G(0,R_je_1).
\tag{30}
\]

The fixed \(C_{\rm sep}\) is large enough for P4 and all ordered-scale comparisons below. These are full annuli, not endpoint-dependent admissible subsets. The budget is stated for any such selection. It needs no proposed strengthening of the regular-scale count.

Write \(\chi_R=\sum_{x\in\Lambda_R}G(0,x)\), always in the prescribed infinite critical state. At a selected regular radius, P3 and P1 give

\[
\chi_{R_j}
\le C(\chi_{2R_j}-\chi_{R_j})
\le CR_j^3g_j.
\]

The adopted all-scale lower bound \(\chi_{R_j}\ge cR_j^{4/3}\) therefore gives \(g_j\ge cR_j^{-5/3}\). Together with P1 and (28), this proves, uniformly over \(u\in\Lambda_n\),

\[
a_z\asymp_kG_{uz}\asymp_k g_j\quad(z\in\mathcal A_j),
\qquad A_j\asymp_kR_j^3g_j,\qquad g_j\ge cR_j^{-5/3}.
\tag{31}
\]

The last estimate is used only at the selected regular radii. It is not a new all-scale pointwise lower bound and uses no improved abundance theorem for those radii.

Define the exact critical spin coefficients

\[
V_j=\sum_{z\in\mathcal A_j}G_{uz},
\qquad
d_j=\frac{V_j}{A_j}
=
\frac{f_u}{
\displaystyle
\frac{\sum_{z\in\mathcal A_j}G_{uz}f_z}
{\sum_{z\in\mathcal A_j}G_{uz}}
},
\qquad
\mathcal D_P=
\frac{2}{L^2}\sum_{j=1}^{L-1}(L-j)(d_j-1)_+.
\tag{32}
\]

For \(L=1\), this last sum is empty. The deficit records only an annular average of \(f_z\) below \(f_u\); an upper excess does not contribute. All its weights and the source denominator \(f_u\) are retained.

For the already constructed current IIC, write

\[
\eta_1(n,R)=
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_R}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right).
\tag{33}
\]

**Theorem.** Under (26)–(30), the complete local odd-source law satisfies

\[
\boxed{
\begin{aligned}
&\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{u\infty}|_{E(\Lambda_n)}
\right)\\
&\quad\le
C_{k,\kappa}\left[
L^{-1/2}+\mathcal D_P^{1/2}
+\frac{M^{5/6}N^{-\kappa/2}}{L}
+\frac{n^2}{r}+n^2N^{-\kappa}
\right]
+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
}
\tag{34}
\]

This estimate is unconditional: it holds with the actual value of \(\mathcal D_P\), which is not assumed small. It is uniform over the allowed port configurations. The following sections prove it by first bounding finite-graph quantities with pure spin expressions.

## 7. The second moment, including both kinds of diagonal

Use the finite variables in (8) with the marker sets (30). In each finite free box, all \(a_z^\Gamma,A_j^\Gamma,U_j^\Gamma\) use that box's own coefficients. Let

\[
\overline B^\Gamma(z,v)
=B^\Gamma(z,v)
+\min\{a_z^\Gamma\mathscr E_z^\Gamma(v),
        a_v^\Gamma\mathscr E_v^\Gamma(z)\},
\qquad
b_{j\ell}^\Gamma=
\frac{\sum_{z\in\mathcal A_j,v\in\mathcal A_\ell}
\overline B^\Gamma(z,v)}{A_j^\Gamma A_\ell^\Gamma}.
\tag{35}
\]

Equation (23) gives \(E_{Q_A^\Gamma}[U_j^\Gamma U_\ell^\Gamma]\le b_{j\ell}^\Gamma\). All quantities on the right are finite collections of spin correlations and positive full-box denominators. They converge to coefficients \(b_{j\ell}\). No regularity of a finite free box is presumed in the estimates of those limiting coefficients.

### 7.1 Ordered separated annuli

For \(j<\ell\), divide the main term in (22) by \(a_za_v\). The two resulting expressions are exactly

\[
\frac{G_{zv}}{G_{uv}}\frac{f_u}{f_z},
\qquad
\frac{G_{zv}}{G_{uz}}\frac{f_u}{f_v}.
\tag{36}
\]

On the outer regular annulus, \(v-z\) and \(v-u\) lie in its regularity interval. P2 gives \(G_{zv}/G_{uv}=1+O(R_j/R_\ell)\), uniformly over both markers. Weighted with \(a_z/A_j\) and \(a_v/A_\ell\), the first expression without that geometric error is exactly

\[
\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}\frac{f_u}{f_z}
=\frac{V_j}{A_j}=d_j.
\tag{37}
\]

By (28), \(d_j\) is bounded by a \(k\)-dependent constant, so the error in (37) is \(O_k(R_j/R_\ell)\). P1 and (28) bound the second expression in (36) by \(C_kg_\ell/g_j\).

For the correction use the other orientation in (23), namely \(a_v\mathscr E_v(z)\). Its normalized sum satisfies

\[
\begin{aligned}
&\frac1{A_jA_\ell}
\sum_{z\in\mathcal A_j,v\in\mathcal A_\ell}
a_v\mathscr E_v(z)\\
&\qquad\le
C_{k,\kappa}N^{-\kappa}\frac{|\mathcal A_j|}{A_j}
\le C_{k,\kappa}\frac{N^{-\kappa}}{g_j}
\le C_{k,\kappa}N^{-\kappa}R_j^{5/3}.
\end{aligned}
\tag{38}
\]

Thus

\[
b_{j\ell}
\le d_j+
C_k\left(\frac{R_j}{R_\ell}+\frac{g_\ell}{g_j}\right)
+C_{k,\kappa}N^{-\kappa}R_j^{5/3}
\qquad(j<\ell).
\tag{39}
\]

The \(R_j^{5/3}\) cost is from the inner annulus. Using only one orientation and then charging the outer annulus would lose the sharper summed bound below.

### 7.2 Same annulus and repeated markers

For \(z,v\in\mathcal A_j\), P1 and (28) give \(B(z,v)\le C_kG_{zv}a_v\). This also covers \(z=v\), where the exact one-hit value is \(a_z\), the main majorant is \(2a_z\), and the correction is zero.

The regular-scale P3/P1 estimate used in (31) also controls \(\chi_{4R_j}\): P1 bounds the annular sum \(\chi_{2R_j}-\chi_{R_j}\) and the added region up to \(4R_j\) by \(CR_j^3g_j\). Both regions lie within the regularity interval. Hence

\[
\sum_{z\in\mathcal A_j}G_{zv}
\le\chi_{4R_j}
\le CR_j^3g_j
\le C_k A_j.
\tag{40}
\]

The main same-annulus contribution to \(b_{jj}\) is therefore at most \(C_k\). The same calculation as (38) bounds its correction by \(C_{k,\kappa}N^{-\kappa}R_j^{5/3}\). Thus

\[
b_{jj}\le C_k+C_{k,\kappa}N^{-\kappa}R_j^{5/3}.
\tag{41}
\]

This accounts for all \(z=v\) terms separately from the distinction \(j=\ell\). No distinct-marker inequality has been applied at a source collision.

### 7.3 Summing in the selected order

P4 and the choice of \(C_{\rm sep}\) give \(g_{j+1}\le g_j/2\). Consequently

\[
\sum_{j<\ell}\frac{g_\ell}{g_j}\le L,\qquad
\sum_{j<\ell}\frac{R_j}{R_\ell}\le CL.
\tag{42}
\]

The geometry also gives

\[
\sum_jR_j^{5/3}+\sum_{j<\ell}R_j^{5/3}
=\sum_j[1+(L-j)]R_j^{5/3}
\le C R_L^{5/3}\le CM^{5/3}.
\tag{43}
\]

For the second sum, write \(h=L-j\) and use \(R_j^{5/3}\le R_L^{5/3}C_{\rm sep}^{-(5/3)h}\); the series \(\sum_{h\ge0}(1+h)C_{\rm sep}^{-(5/3)h}\) is finite.

Since \(E_{Q_A^\Gamma}U^\Gamma=1\) in every box, (35), (39), and (41) imply the more informative signed bound

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q_A^\Gamma}U^\Gamma
\le
\frac{2}{L^2}\sum_{j=1}^{L-1}(L-j)(d_j-1)
+\frac{C_k}{L}
+C_{k,\kappa}\frac{M^{5/3}N^{-\kappa}}{L^2}.
\tag{44}
\]

Indeed, the off-diagonal constant ones contribute \(L(L-1)/L^2\); the same-annulus terms and (42) cost \(C_k/L\), and (43) bounds the error. Taking positive parts only in the source-deficit term yields

\[
\boxed{
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q_A^\Gamma}U^\Gamma
\le
\mathcal D_P+\frac{C_k}{L}
+C_{k,\kappa}\frac{M^{5/3}N^{-\kappa}}{L^2}.
}
\tag{45}
\]

Equations (44)–(45) are bounds on finite-law moments after a pure-spin limsup. They do not define an infinite annular global connection variable by asserting continuity of its events.

## 8. The missing common-submeasure mass

Let \(S=\Lambda_n\) and \(B_n=\partial_{\rm in}\Lambda_n\). Since \(T_z\cap S=\varnothing\), first entrance and the auxiliary bound (13) give, in every finite box,

\[
\begin{aligned}
\rho^\Gamma
&\le
\sum_j\sum_{z\in\mathcal A_j}w_z^\Gamma
\sum_{y\in B_n}\sum_{\{s,t\}\subset T_z}
\frac{G_{ys}^\Gamma G_{yt}^\Gamma
g_{T_z\setminus\{s,t\}}^\Gamma}{f_z^\Gamma}.
\end{aligned}
\tag{46}
\]

The fresh vacuum used to obtain this spin bound is only an auxiliary upper-bound device. It is not added to the total in (5), (8), or (9).

For the critical limiting coefficients, separate pairs \(\{z,p\}\) from pairs contained in \(P\). The former have

\[
\sum_{p\in P}
\frac{G_{zp}g_{P\setminus p}}{f_z}
=\Omega_z\le k,
\qquad
\frac{G_{yz}G_{yp}}{G_{zp}}\le\frac{C}{r-n}\le\frac{C'}r.
\tag{47}
\]

The second bound uses (27) for the far ratio and the infrared upper bound for \(G_{yz}\). The port–port bridge terms are bounded by \(C_\kappa(N-n)^{-\kappa}\), with each \(\omega_{st}(T_z)\le1\). As \(|B_n|=24n^2+2\) and the \(w_z\)'s sum to one, the finite spin expression in (46) gives

\[
\boxed{
\limsup_{\Gamma\uparrow\mathbb Z^3}\rho^\Gamma
\le
C_\kappa k\,\frac{n^2}{r}
+C_\kappa\binom{k}{2}n^2N^{-\kappa}
\le C_{k,\kappa}\left(\frac{n^2}{r}+n^2N^{-\kappa}\right).
}
\tag{48}
\]

The near source \(z\) has not been dropped from the second color. Its contribution is the first term. The other source components give the second term. At \(k=1\) there are no port–port errors, as in the published pair proof.

## 9. Free-box exhaustion and the local IIC comparison

Fix \(n,r,M,N,u,P\) and every marker before exhausting by free boxes \(\Gamma\). The finite inequality (11) is valid in each box with its own \(a_z^\Gamma,A_j^\Gamma,w_z^\Gamma\). Every spin coefficient and positive denominator used in (35) and (46) converges. Apply the finite inequalities first, and only then the critical spin estimates, to obtain (45) and (48).

The left side also passes on complete internal counts. For a fixed finite edge set \(D\), condition a source current on its parity vector \(\eta\) on \(D\). The remaining source constraint depends on those counts only through \(\eta\). The conditional full-count kernel is

\[
\prod_{e\in D}
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{49}
\]

It is independent of the source set and volume, and its parity supports are disjoint. The existing local limits give convergence of the finite parity vector probabilities, hence TV convergence on \(D\) of the complete count laws. This also applies to the finite marker mixture, whose weights converge. No count truncation is performed.

Thus (11), (45), and (48) give

\[
\begin{aligned}
\operatorname{TV}\!\left(
\mu_A|_{E(\Lambda_n)},\,
\sum_z w_z\mu_{uz}|_{E(\Lambda_n)}
\right)
\le
C_{k,\kappa}\left[
L^{-1/2}+\mathcal D_P^{1/2}
+\frac{M^{5/6}N^{-\kappa/2}}L
+\frac{n^2}{r}+n^2N^{-\kappa}
\right].
\end{aligned}
\tag{50}
\]

The limiting mixture weights are exactly

\[
w_z=\frac{G_{uz}f_z}{L\sum_{v\in\mathcal A_j}G_{uv}f_v}
\quad(z\in\mathcal A_j).
\tag{51}
\]

They still depend on \(P\). There is no need to compare them with source-independent weights: every marker lies outside \(\Lambda_r\), and the same root \(u\) occurs in every pair branch. By convexity of total variation,

\[
\operatorname{TV}\!\left(
\sum_z w_z\mu_{uz}|_{E(\Lambda_n)},\,
\mu_{u\infty}|_{E(\Lambda_n)}
\right)
\le\eta_1(n,\lfloor r/2\rfloor).
\tag{52}
\]

The conservative \(r/2\) argument also avoids any integer-boundary convention issue. The triangle inequality proves (34). It introduces no joint inner/outer event and no external current observable into the pair-local estimate.

The published pair input at the pinned snapshot states that, for every fixed \(0<\delta_0<1/12\),

\[
\eta_1(n,R)\le C_{\delta_0}(\log R)^{-1/2}
\quad\text{when }1\le n\le\lfloor R^{\delta_0}\rfloor
\text{ and }R\text{ is sufficiently large}.
\tag{53}
\]

Only that published range is used here. No stronger regular-scale count or later proposed pair exponent is an input to this note. All intermediate parameters may be chosen afresh for each remote scale after the fixed-parameter exhaustion above.

## 10. What the deficit means, and the precise mixing scope

The two-point input controls \(S_z/S_u\), not \(f_z/f_u\). Equation (28) only places the latter between fixed \(k\)-dependent constants. Equivalently,

\[
d_j^{-1}
=
\sum_{z\in\mathcal A_j}\frac{G_{uz}}{V_j}
\frac{S_z}{S_u}\frac{\Omega_u}{\Omega_z}.
\tag{54}
\]

It follows that \(d_j\) is uniformly bounded, but not that its positive excess above one tends to zero. A sufficient input for concentration is the weighted one-sided condition \(\mathcal D_P=o(1)\). Uniform \(f_z/f_u=1+o(1)\) is stronger than needed; a lower bound on the annular \(G_{uz}\)-weighted mean of \(f_z\) suffices. Neither is proved here from the current two-point and nonroot-hit estimates. The subtracted vacuum term in (22) has a definite sign, but it was not shown to compensate this unknown deficit.

The earlier inverse exterior multiplicity has a finite sufficient statistic. Let \(W\) contain \(u\) and avoid \(P\). Delete \(E(W)\), identify all vertices of \(W\) as one target \(W^*\), and take the induced total-current partition of \(P\cup\{W^*\}\). Its \(W^*\)-block contains exactly \(\widehat K_W\) ports, so the inverse weight \(1/\widehat K_W\) reads only this integer. The port partition without the target information is insufficient. In the relevant total source sector, \(\widehat K_W\) is a positive odd integer at most \(k\).

The switch in (6) preserves the original two-color total and therefore that finite statistic. If one instead adds an auxiliary vacuum to a pair branch before switching, only the enlarged total is automatically invariant. The inverse weight reads the original pair-plus-spectator total, which need not be invariant under that operation. Even a source-free connection segment away from all marked vertices can merge two exterior port blocks after their adjacent paths are included. Protecting only visits of the near source component to the marked ports does not by itself protect this partition.

The present proof avoids needing such a protection statement by using \((uP,0)\) and \((uz,zP)\) throughout. The common-submeasure statement retains both local colors and the total, but the final reduction to a pair law uses only a first-color local observable and independence inside a branch. A total-dependent exterior observable would still depend on both colors of that branch and cannot be factored in the same way. Consequently (34) bypasses the old \(\mathfrak c_n(R)\) only for this local marginal budget; it is not a quantitative joint-mixing theorem or a proof that every finite port-partition statistic has become independent of the local law.

The finite tree example, corrected component inequality, normalized second moment, and local budget are proved statements. Smallness of \(\mathcal D_P\) at an explicit growing scale remains a research target. This note does not assert a general odd-source rate, a critical one-arm rate, a first-order mesh estimate, or a conformal-limit conclusion.

No mathematical checker, numerical current truncation, or finite-graph enumeration was used. The only file created for this result is this manuscript; preceding author notes, reviews, and indices were left unchanged.
