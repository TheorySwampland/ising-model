# Annular deficit: an exact deleted-domain recursion

Written 2026-10-06 by the source-multiplicity investigator. This note decomposes the compensated annular covariance into records of nonroot port components. After the augmentation compensation is subtracted, the pair-correlation domain loss cancels exactly. Each record outside the marker buffer contains an odd-source response in a deleted domain with at least two fewer ports. The remaining problem is an annealed comparison of those responses, with their actual domains and weights.

A separate calculation gives an explicit budget for genuine increments of nested wired port counts. Those increments account for newly encountered nonroot components. They do not include the root multiplicity already present at every scale, and have not been shown to dominate the compensated covariance. No new decay rate for the annular deficit is claimed.

## 1. Published inputs and finite conventions

The starting snapshot is [8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61](https://github.com/TheorySwampland/ising-model/commit/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61). The following files are read-only dependencies.

| Input | SHA256 | Git blob | Use |
| --- | --- | --- | --- |
| [odd-source-annular-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) | de51edc43e285131f0ef17a3171bae990b265d39d3459fee8855685f9b530aa1 | 562a9d97f36b97b6d8753088c266562f00927f38 | Finite annular normalization, corrected two-hit bound, regular-scale second moment |
| [source-multiplicity-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-multiplicity-response.md) | 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 | ed714c80d02efcaac1d3136261465a64e5869dd6 | Theorem 1 and (11)–(13): nonroot port counts and the window estimate |
| [exact-singleton-product-transport.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md) | 68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482 | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 | Pair-target augmentation with the first current's sources retained |

The compensated covariance identity was recorded in [status.md, OD7–OD12, at this same immutable snapshot](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/status.md), blob 97d669f2682513481d5f32e9c8a790a8be21fadd. Its source normalization and component comparison were checked independently before publication. The calculations below expose its remaining signed term. Ordinary switching and the nonroot estimate retain the primary-source attribution in these inputs; no literature priority is claimed for the underlying current identities.

Let \(\Gamma=(V,E)\) be a finite connected graph, with \(0<J_e<\infty\), zero field, and complete current weights
\[
w_\Gamma(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_T^\Gamma=\sum_{\partial n=T}w_\Gamma(n),
\qquad
g_T^\Gamma=Z_T^\Gamma/Z_0^\Gamma.
\tag{1}
\]
Set \(\mu_T^\Gamma(n)=w_\Gamma(n)\mathbf1_{\{\partial n=T\}}/Z_T^\Gamma\) and \(G_{xy}^\Gamma=g_{\{x,y\}}^\Gamma\) for distinct vertices. Every even source partition in \(\Gamma\) is positive. An induced deleted domain \(O\) may be disconnected and may have zero source partitions; those zeros will not be divided out.

Fix distinct ports \(P\), with \(|P|=k\) odd, and a root \(u\notin P\). Every marker \(z\) is outside \(\{u\}\cup P\). Unless a domain superscript is shown, all functions and laws refer to this one \(\Gamma\). Write
\[
f_x=g_{xP},\qquad Q_x=Q^{xP,0}=\mu_{xP}\otimes\mu_0,\qquad
K_x=|P\cap C_x|,\qquad K=K_u.
\]
Components are those of the actual total \(\mathsf N=n_1+n_2\). Set
\[
I_z=\mathbf1_{\{u\leftrightarrow z\}},\qquad
\gamma_z=Q^{uz,zP},\qquad
a_z=E_{Q_u}I_z=\frac{G_{uz}f_z}{f_u},\qquad
\Omega_x=E_{Q_x}K_x.
\tag{2}
\]
The first current in \(Q_x\) is sourced, and its total source set is \(xP\). Its \(x\)-component therefore contains an odd nonzero number of ports. In \(\gamma_z\), the first current has sources \(uz\), so \(u,z\) share a component and the total source set is \(uP\). Summing ordinary switching over the ports gives
\[
S_x:=\sum_{p\in P}G_{xp}g_{P\setminus p}=f_x\Omega_x,
\qquad 1\le\Omega_x\le k.
\tag{3}
\]

For nonempty finite marker sets \(\mathcal A_j\), use the annular normalization
\[
A_j=\sum_{z\in\mathcal A_j}a_z,\quad
V_j=\sum_{z\in\mathcal A_j}G_{uz},\quad
U_j=A_j^{-1}\sum_{z\in\mathcal A_j}I_z,\quad
d_j=V_j/A_j,\quad
t_j=\frac{\sum_{z\in\mathcal A_j}G_{uz}S_z}{V_jS_u}.
\tag{4}
\]
Thus \(E_{Q_u}U_j=1\). Define the pair-target gain and its average by
\[
\alpha_z=E_{\gamma_z}K_z-\Omega_z,\qquad
\overline\alpha_j=\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}\alpha_z.
\]
The nonnegativity of \(\alpha_z\) is proved again in §3. Ordinary switching, with a total-current observable, gives \(E_{Q_u}(KI_z)=a_zE_{\gamma_z}K_z\). Hence
\[
\boxed{
\operatorname{Cov}_{Q_u}(K,U_j)-\overline\alpha_j
=\Omega_u(d_jt_j-1).
}
\tag{5}
\]
This is the previously recorded compensated identity. In particular, a change of source law has not been replaced by a free change of root.

## 2. Complete component records and the conditional insertion

For \(p\in P\), consider a vertex set \(D\ni p\). Put \(P_D=P\cap D\), \(P'=P\setminus D\), and \(O=\Gamma[V\setminus D]\). Define the inside raw weight
\[
\mathcal I_D=
\sum_{\substack{\partial m_1=P_D,\ \partial m_2=\varnothing\\
m_1+m_2\text{ connects all vertices of }D}}
w_{\Gamma[D]}(m_1)w_{\Gamma[D]}(m_2).
\tag{6}
\]
When these constraints are impossible, \(\mathcal I_D=0\). In particular, a positive nonroot record has \(|P_D|\) positive and even. Every count is summed to infinity with its factorial weight.

For \(x\notin D\), the exact nonroot component probability is
\[
q_x(D):=Q_x(C_p=D)
=
\frac{\mathcal I_D\,Z_{xP'}^O Z_0^O}
{Z_{xP}^\Gamma Z_0^\Gamma}.
\tag{7}
\]
All crossing counts are zero on this record, with raw weight one. The denominator still contains the partition functions of the full graph, including its crossing couplings. The value of \(q_x(D)\) is the same for every \(p\in P_D\). Sums below run over \(p\) and \(D\), so a component contributes its number of ports, as required by \(K_x\).

If \(q_u(D)>0\), conditioning on \(C_p=D\) leaves exactly \(Q_O^{uP',0}\) outside \(D\). Internal connectedness and the outside currents factor in (7). Therefore, with \(a_z^D=E_{Q_u}[I_z\mid C_p=D]\),
\[
a_z^D=
\begin{cases}
0,&z\in D,\\[2mm]
\displaystyle
\frac{Z_{uz}^O Z_{zP'}^O}{Z_{uP'}^O Z_0^O}
=G_{uz}^O\frac{g_{zP'}^O}{g_{uP'}^O},&z\notin D.
\end{cases}
\tag{8}
\]
The denominator in the second case is positive by the condition \(q_u(D)>0\). If \(q_u(D)=0\), set \(a_z^D=0\); only its product with \(q_u(D)\) is used. For \(D\) avoiding \(u,z\), the division-free identity is
\[
q_u(D)a_z^D
=
\frac{\mathcal I_D\,Z_{uz}^O Z_{zP'}^O}
{Z_{uP}^\Gamma Z_0^\Gamma}.
\tag{9}
\]
It remains valid for zero records. Indeed, if \(Z_{uP'}^O=0\), GKS in the possibly disconnected domain gives \(Z_{uz}^O Z_{zP'}^O\le Z_{uP'}^OZ_0^O=0\). If \(\mathcal I_D=0\), both sides also vanish.

The identity \(K=k-\sum_{p\in P}\mathbf1_{\{u\notin C_p\}}\), followed by conditioning on the recorded component, yields
\[
\boxed{
\operatorname{Cov}_{Q_u}(K,I_z)
=\sum_{p\in P}\sum_{\substack{D\ni p\\u\notin D}}
q_u(D)\bigl(a_z-a_z^D\bigr).
}
\tag{10}
\]
Thus, on defining \(A_j^D=\sum_{z\in\mathcal A_j}a_z^D\),
\[
\boxed{
\operatorname{Cov}_{Q_u}(K,U_j)
=\sum_{p\in P}\sum_{\substack{D\ni p\\u\notin D}}
q_u(D)\left(1-\frac{A_j^D}{A_j}\right).
}
\tag{11}
\]
All terms in (10)–(11) belong to the single law \(Q_u\). On every positive record, \(2\le|P_D|\le k-1\), while \(P'\) is odd with \(1\le|P'|\le k-2\). This decreases the source count, but it also replaces the full graph by \(O\).

## 3. What subtracting the augmentation gain cancels

For the following total-component calculation only, swap the two colors of \(\gamma_z\) to write it as \(Q^{zP,uz}\). Its first inside source set on a record avoiding \(u,z\) is \(P_D\), and its second is empty, just as in (6). Equivalently, before the swap the inside source sets are \((0,P_D)\); summing the raw weight over both colors gives the same \(\mathcal I_D\). No equality of arbitrary colored observables is asserted.

For a nonroot record \(D\ni p\), \(z\notin D\), define
\[
r_z(D)=
\begin{cases}
0,&u\in D,\\[1mm]
G_{uz}^O/G_{uz}^\Gamma,&u\notin D.
\end{cases}
\tag{12}
\]
The augmented record has probability \(q_z(D)r_z(D)\). If \(u\in D\), the added pair cannot have a closed component containing just one of its sources. Otherwise the full first-current inside and outside partitions cancel, while the second outside partition changes from \(Z_0^O\) to \(Z_{uz}^O\). Domain monotonicity gives \(0\le r_z(D)\le1\). Consequently
\[
\boxed{
\alpha_z
=\sum_{p\in P}\sum_{\substack{D\ni p\\z\notin D}}
q_z(D)\bigl(1-r_z(D)\bigr)\ge0.
}
\tag{13}
\]
The first current can have nonempty sources in \(D\). Their raw weight is retained and canceled, not replaced by a vacuum partition.

For \(D\) avoiding both roots, complete normalization gives the key identity
\[
\boxed{
a_zq_z(D)r_z(D)
=q_u(D)a_z^D
=\frac{\mathcal I_D\,Z_{uz}^O Z_{zP'}^O}
{Z_{uP}^\Gamma Z_0^\Gamma}.
}
\tag{14}
\]
This identity includes the case \(q_u(D)=0<q_z(D)\), when the relevant product on the right is zero. A pointwise Radon–Nikodym ratio between the two record laws has not been assumed.

Subtract (13), multiplied by \(a_z\), from (10). Equation (14) cancels the two conditional pair insertions. Including records containing the other root, the exact result is
\[
\begin{aligned}
&\operatorname{Cov}_{Q_u}(K,I_z)-a_z\alpha_z\\
&=a_z\sum_{p\in P}
\left[
\sum_{\substack{D\ni p\\u,z\notin D}}\bigl(q_u(D)-q_z(D)\bigr)
+\sum_{\substack{D\ni p\\u\notin D,\ z\in D}}q_u(D)
-\sum_{\substack{D\ni p\\z\notin D,\ u\in D}}q_z(D)
\right].
\end{aligned}
\tag{15}
\]
In the second sum \(a_z^D=0\); in the third sum \(r_z(D)=0\). These records are not silently discarded. Summing nonroot port counts in (15) recovers \(a_z(\Omega_z-\Omega_u)\), as required by switching.

For \(D\) avoiding \(u,z\) with \(q_u(D),q_z(D)>0\), (7) also gives
\[
\frac{q_z(D)}{q_u(D)}
=\frac{f_u}{f_z}\frac{g_{zP'}^O}{g_{uP'}^O}.
\tag{16}
\]
On these common positive records,
\[
a_zq_z(D)(1-r_z(D))
=q_u(D)(G_{uz}^\Gamma-G_{uz}^O)
\frac{g_{zP'}^O}{g_{uP'}^O}.
\tag{17}
\]
Thus subtraction removes the pair-domain loss \(G_{uz}^\Gamma-G_{uz}^O\) exactly. Its surviving common-record term is
\[
G_{uz}^\Gamma q_u(D)
\left[
\frac{f_z}{f_u}-\frac{g_{zP'}^O}{g_{uP'}^O}
\right].
\tag{18}
\]
Equations (16)–(18) are not used on unmatched zero sectors. The next section supplies a connected buffer that guarantees the required common support.

## 4. A buffer decomposition with every bad record retained

Fix one marker set \(\mathcal A_j\), and take a vertex set \(B\) such that \(\Gamma[B]\) is connected, \(B\) contains \(u\) and all of \(\mathcal A_j\), and \(B\cap P=\varnothing\). It is enough to contain this marker set; different annuli may use different buffers.

Call \(D\) a good record when \(D\cap B=\varnothing\). Then \(O\) contains the connected graph \(\Gamma[B]\), so \(u,z\) are in the same component of \(O\). An even source partition on a disconnected graph is positive exactly when every graph component has an even number of its sources: necessity is the current parity constraint, and sufficiency follows by pairing sources within each connected graph component and taking the parity sum of the connecting paths. Toggling \(u,z\) preserves these parities. Therefore \(Z_{uP'}^O\) and \(Z_{zP'}^O\) are simultaneously positive or zero on every good record.

For a good record with \(q_u(D)>0\), define
\[
R_z(D)=\frac{g_{zP'}^O}{g_{uP'}^O},
\qquad
b_j(D)=\frac1{V_j}\sum_{z\in\mathcal A_j}G_{uz}^\Gamma R_z(D).
\tag{19}
\]
On zero records set \(R_z(D)=1\), solely to assign a value to a zero-weight term. Equation (16) now applies on all positive good records. The coefficients in \(b_j\) are the full-graph \(G_{uz}^\Gamma/V_j\), not deleted-domain coefficients.

Define the finite nonroot count
\[
M_B^{x,P}
=\sum_{p\in P}
\mathbf1_{\{x\notin C_p,\ C_p\cap B\ne\varnothing\}}
\qquad(x\in B).
\]
Deleting the edges wholly inside \(B\), retaining crossing edges, and wiring \(B\) gives
\[
\widehat K_B
=\sum_{p\in P}\mathbf1_{\{C_p\cap B\ne\varnothing\}}
=K_u+M_B^{u,P}
\quad\text{under }Q_u.
\tag{20}
\]
The first equality follows by taking a port-to-\(B\) path only up to its first entrance. The statistic is an exterior total-current function; its finite value range does not make it a finite-coordinate local event.

Put
\[
\beta_B=\sum_{p\in P}\sum_{\substack{D\ni p\\D\cap B=\varnothing}}q_u(D)
=k-E_{Q_u}\widehat K_B,
\qquad
\tau_j(B)=\sum_{p\in P}\sum_{\substack{D\ni p\\D\cap B=\varnothing}}
q_u(D)(1-b_j(D)).
\tag{21}
\]
Here \(0\le\beta_B\le k-1\), and \((\tau_j(B))_+\le\beta_B\). Every positive summand has \(|P'|\le k-2\).

The bad records in (15) are exactly those meeting \(B\). After averaging with \(a_z/A_j\), their signed contribution is
\[
\boxed{
\mathcal R_j(B)
=E_{Q_u}M_B^{u,P}
-\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}
E_{Q_z}M_B^{z,P}.
}
\tag{22}
\]
This includes records containing \(z\) or \(u\), and records with mismatched outside source support. It uses only the two indicated base laws. No maximum of \(U_j\) appears.

For a fixed good \(D\), averaging its contribution in (15) gives
\[
\frac1{A_j}\sum_{z\in\mathcal A_j}a_z(q_u(D)-q_z(D))
=q_u(D)\left[
1-\frac1{A_j}\sum_{z\in\mathcal A_j}G_{uz}^\Gamma R_z(D)
\right]
=q_u(D)(1-d_jb_j(D)).
\]
Consequently the compensated covariance has the exact decomposition
\[
\boxed{
\operatorname{Cov}_{Q_u}(K,U_j)-\overline\alpha_j
=\beta_B(1-d_j)+d_j\tau_j(B)+\mathcal R_j(B).
}
\tag{23}
\]
Combining (23) with (5) yields the finite deleted-domain recursion
\[
\boxed{
(\Omega_u+\beta_B)(d_j-1)
=d_j\tau_j(B)+\mathcal R_j(B)
-\Omega_u d_j(t_j-1),
\qquad
\Omega_u+\beta_B=k-E_{Q_u}M_B^{u,P}\in[1,k].
}
\tag{24}
\]
There is no lost source normalizer in this expression. In particular, the full-graph factor \(f_u/f_z\) from (16) cancels against the insertion weight \(a_z\); the remaining deleted-domain ratio is still present in (19).

## 5. Actual critical budget with one buffer for each annulus

Use the prescribed critical free nearest-neighbor model on \(\mathbb Z^3\), and the geometry of the published odd-source annular theorem. The radii are its retained full regular scales, with the same fixed P1–P4 parameters. Fix positive integer scales \(n,r,M,N\), the sources \(u,P\), and all \(L\ge1\) annuli before taking free-box exhaustion. Thus \(u\in\Lambda_n\), \(P\subset\Lambda_N^c\), \(r\ge6n\), and
\[
\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j},
\quad
r\le R_1<\cdots<R_L\le M/2,
\quad
R_{j+1}\ge C_{\rm sep}R_j,
\quad
N\ge C_0M,
\quad
\epsilon=C_\kappa MN^{-\kappa}\text{ is small},
\quad 0<\kappa<1/3.
\tag{25}
\]
Take \(C_0\) sufficiently large. The published pure-spin estimates give \(d_j\le C_k\) and \(t_j=1+O(\epsilon)\) after exhaustion.

For any finite \(\Gamma\), the previous nonroot window estimate gives
\[
E_{Q_x^\Gamma}M_B^{x,P}
\le
2\sum_{y\in\partial_{\rm in}B\setminus\{x\}}
\sum_{\{s,t\}\subset P}
\frac{G_{ys}^\Gamma G_{yt}^\Gamma
g_{xP\setminus\{s,t\}}^\Gamma}{f_x^\Gamma}.
\tag{26}
\]
The boundary root is omitted because it contributes zero. Each component contributes its port count once; multiple first-entrance choices can only increase the right side. In the limiting pure-spin coefficients, write each summand as
\[
\frac{G_{st}g_{xP\setminus\{s,t\}}}{f_x}
\frac{G_{ys}G_{yt}}{G_{st}}.
\]
The first factor is at most one by GKS, and the second obeys the already proved critical bridge bound. No mutual port separation is required.

For the \(j\)-th application of (24), choose
\[
B_j=\Lambda_{\lceil3R_j\rceil},\qquad
\beta_j^\Gamma=\beta_{B_j}^\Gamma,\quad
\tau_j^\Gamma=\tau_j^\Gamma(B_j),\quad
\mathcal R_j^\Gamma=\mathcal R_j^\Gamma(B_j).
\]
Each \(B_j\) contains \(u,\mathcal A_j\), and \(B_j\subset\Lambda_{2M}\). Equation (22), positivity of both of its expectations, normalization of \(a_z^\Gamma/A_j^\Gamma\), and (26) imply
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}|\mathcal R_j^\Gamma|
\le C_{k,\kappa}R_j^2(N-2M)^{-\kappa}
\le C'_{k,\kappa}R_j^2N^{-\kappa}.
\tag{27}
\]
This is the true buffer-area cost. It does not inherit the smaller cost of an unrelated fixed observation window.

Let
\[
w_j^{\rm sc}=\frac{2(L-j)}{L^2}\quad(1\le j<L),
\qquad
\mathcal D_P=\sum_{j<L}w_j^{\rm sc}(d_j-1)_+,
\qquad
\mathcal T_{P,\mathbf B}
=\limsup_{\Gamma\uparrow\mathbb Z^3}
\sum_{j<L}w_j^{\rm sc}(\tau_j^\Gamma)_+.
\tag{28}
\]
The nonlocal record sum in \(\mathcal T_{P,\mathbf B}\) is defined by this finite-box limsup. No infinite random-hole law, component convergence, or ordinary limit of \(\tau_j^\Gamma\) is assumed.

The denominator in (24) is at least one, and \(\Omega_u/(\Omega_u+\beta_j)\le1\). Thus the positive part of (24), followed by the pure-spin limits, gives
\[
(d_j-1)_+
\le C_k\limsup_\Gamma(\tau_j^\Gamma)_+
+C_{k,\kappa}R_j^2N^{-\kappa}+C_k\epsilon.
\]
To preserve the sharper annealed sum in (28), perform this estimate first for the finite weighted sum and only then take its limsup. Since the weights sum to at most one and
\[
\sum_{j<L}(L-j)R_j^2
\le R_L^2\sum_{h\ge1}hC_{\rm sep}^{-2h}
\le CM^2,
\tag{29}
\]
the resulting unconditional reduction is
\[
\boxed{
\mathcal D_P
\le C_{k,\kappa}\mathcal T_{P,\mathbf B}
+C_{k,\kappa}\epsilon
+C_{k,\kappa}\frac{M^2N^{-\kappa}}{L^2}.
}
\tag{30}
\]
A uniform buffer of radius comparable to \(M\) would give the weaker \(CM^2N^{-\kappa}\) bad-record cost. Using \(B_j\) only for its own annulus preserves the geometric end-of-sum factor in (29).

All terms that have ordinary limits in this argument are finite collections of pure-spin correlations. The nonlocal record quantities remain in (28). The positive part of each \(\tau_j^\Gamma\) is bounded by \(k-1\), so (28) is finite. Formula (30) does not prove that it is small.

For \(k=1\), there are no nonroot port records. Then \(\beta_j=\tau_j=\mathcal R_j=0\), \(K=1\), and \(\alpha_z=0\). Equations (5) and (24) reduce to \(d_jt_j=1\), consistent with the pair-source estimate.

## 6. A genuine finite-merger budget

There is a valid telescoping statistic on one total current. Let
\[
W_0\subset W_1\subset\cdots\subset W_L,
\qquad u\in W_0,\qquad W_L\cap P=\varnothing,
\]
and define \(H_j=\widehat K_{W_j}\) under the same \(Q_u\). In terms of the original full components,
\[
H_j=\sum_{p\in P}\mathbf1_{\{C_p\cap W_j\ne\varnothing\}},
\qquad
\Delta_j=H_j-H_{j-1}\ge0,\qquad
\sum_{j=1}^L\Delta_j=H_L-H_0\le k-1.
\tag{31}
\]
Each newly encountered nonroot component has an even number of ports. Thus positive increments occur at most \((k-1)/2\) times. These are nested wired-window statistics, not a claim that an unobserved infinite component has been locally explored.

The changing \(U_j\) weights prevent direct telescoping of their products, but Cauchy–Schwarz still supplies a useful bound. For arbitrary deterministic \(b_j\ge0\),
\[
\begin{aligned}
\sum_j b_j E_{Q_u}(\Delta_jU_j)
&\le E_{Q_u}\left[
\Bigl(\sum_j\Delta_j\Bigr)^{1/2}
\Bigl(\sum_j\Delta_jb_j^2U_j^2\Bigr)^{1/2}\right]\\
&\le (k-1)\left(\sum_jb_j^2E_{Q_u}U_j^2\right)^{1/2}.
\end{aligned}
\tag{32}
\]
This estimate uses neither independence nor adaptation of \(U_j\). It is a consequence of the deterministic total increment bound.

Choose, for example, \(W_0=\Lambda_n\) and \(W_j=\Lambda_{\lceil3R_j\rceil}\). The published same-scale bound, obtained in finite boxes and then bounded by its limiting pure-spin majorant, is
\[
\limsup_\Gamma E_{Q_u^\Gamma}[(U_j^\Gamma)^2]
\le C_k+C_{k,\kappa}R_j^{5/3}N^{-\kappa}.
\tag{33}
\]
The \(5/3\) power here has the older susceptibility provenance stated in the annular theorem. It is not used to replace the area cost \(R_j^2\) in (27).

With \(b_j=L-j\), geometric separation gives
\(\sum_{j<L}b_j^2=O(L^3)\) and
\(\sum_{j<L}b_j^2R_j^{5/3}=O(M^{5/3})\).
Consequently
\[
\limsup_\Gamma
\frac2{L^2}\sum_{j<L}(L-j)
E_{Q_u^\Gamma}(\Delta_j^\Gamma U_j^\Gamma)
\le C_{k,\kappa}
\left[L^{-1/2}
+\frac{M^{5/6}N^{-\kappa/2}}{L^2}\right].
\tag{34}
\]
The same upper bound, with another constant, holds with
\(|\operatorname{Cov}(\Delta_j^\Gamma,U_j^\Gamma)|\) in place of the expectation: use
\(|\operatorname{Cov}(\Delta_j,U_j)|\le E(\Delta_jU_j)+E\Delta_j\),
and charge the extra weighted sum by \(L(k-1)\). This contributes \(O_k(L^{-1})\), absorbed by the first term.

The estimate concerns genuine increments. Its deterministic telescoping relation is
\[
H_j=K+M_{W_j}^{u,P},
\qquad
\Delta_j=M_{W_j}^{u,P}-M_{W_{j-1}}^{u,P}.
\tag{35}
\]
Thus it accounts for newly encountered nonroot ports and leaves the original random \(K\) untouched. If every nonroot port component avoids \(W_L\), all these increments vanish, while \(K\) is still a terminal port statistic rather than a prescribed constant. No identity above makes
\(\operatorname{Cov}(K,U_j)-\overline\alpha_j\)
a covariance with \(\Delta_j\).

## 7. The exact remaining input

On each positive good record in (21), the remaining port set \(P'=P\setminus D\) is odd with at least two fewer ports, and the hole avoids the entire relevant buffer. Nevertheless, the ratio in (19) is
\[
\frac{g_{zP'}^{\,\Gamma\setminus D}}
     {g_{uP'}^{\,\Gamma\setminus D}},
\]
under the actual source partition in that deleted domain. Even for \(k=3\), when \(P'\) is a singleton, it is a deleted-domain two-point ratio. The full-lattice pair estimate and the full-lattice odd-source local theorem do not by their stated hypotheses give a uniform estimate over these random domains.

Moreover, the average \(b_j(D)\) uses full-graph weights \(G_{uz}^\Gamma/V_j\). Replacing either the domain, its source normalizer, or these weights would require another proof. Equations (7), (14), and (16) locate the exact cost of such a replacement.

The finite source count does give a recursion in the number of ports. It does not give a recursion on a fixed collection of current laws: both the domain and the remaining ports depend on the recorded component. A single component staying outside every \(W_j\) can contribute to \(\tau_j\) at every scale through these ratios, without causing any increment in (31).

The total-law change of measure is also explicit:
\[
\mathcal L_{\gamma_z}(\mathsf N)
=\frac{I_z}{a_z}\mathcal L_{Q_u}(\mathsf N),
\qquad
\mathcal L_{\sum_{z\in\mathcal A_j}(a_z/A_j)\gamma_z}(\mathsf N)
=U_j\,\mathcal L_{Q_u}(\mathsf N).
\tag{36}
\]
These are statements about the total only. The densities for different \(j\) are not known to satisfy a martingale consistency relation. A full connection \(u\leftrightarrow z\) can leave a ball and return, so \(U_j\) is not automatically measurable in the current counts explored inside that ball.

The proven conclusions are the exact finite compensation (14)–(24), the critical reduction (30) with its retained annealed term, and the genuine-increment budget (34). The unresolved input is uniform or annealed control of the smaller odd-source ratios in (19), sufficient to make \(\mathcal T_{P,\mathbf B}\) small. This note does not prove that input, quantitative general-odd local mixing, or a first-order conformal response.

## 8. Verification and collaboration

All component and conditioning identities above were derived with complete finite integer-current sums. No enumeration, sampling, truncated current computation, or mathematical checker was run. The finite-to-critical statements use pure-spin coefficient bounds and finite-box limsups; they do not introduce a new infinite-volume global connection limit.

The parent investigator suggested using the bounded number of port mergers as a possible annular mechanism and requested the record-level compensation calculation after the preliminary exact identities were reported. The source-multiplicity investigator derived the conditional component recursion, the cancellation, and the retained bad-record expression. The reflected investigator independently reconstructed their source normalizers, the zero-sector issue, and the good-buffer rearrangement before the author draft was frozen. The parent then proposed using a separate buffer \(B_j\) for each annulus; both investigators checked the geometric summation in (29). These contributions are disclosed separately from the subsequent full-document review.

Only this new author file was written. The cited published files, their reviews, and the unit indices were kept unchanged.
