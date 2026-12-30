# Current occupation and the surviving complement response

Date: 2026-10-09, Asia/Shanghai. Unit **Ising 3.3.9**, batch 4.
Author branch: `deletion_geometry`. Read-only remote checkpoint:
`3a3508a4335e81173eb42b3517cce6b2e4fddad2`.

## Result and scope

The complete component of the original zero-field sourced-plus-vacuum current has an exact one-point occupation law. For every finite free pair-Ising graph, original nonnegative source \(w\), covariance potential \(F=Gw\), and variance \(V=w^TGw\),
\[
\boxed{Q(z\in K)=F_z^2/V.}
\tag{DG1}
\]
The marked component \(K\), the physical FK component in [magnetic-cluster.md](magnetic-cluster.md), and a component sampled under a changed source pairing are distinct objects.

For the actual three-dimensional critical source \(w_{N,x}=f(x/N)\), with fixed nonzero \(f\ge0\) smooth and compactly supported, DG1 has a useful consequence that holds on every sufficiently large real scale:
\[
\boxed{
E_Q\sum_{z\in K}\frac{w_zF_z}{V}
\asymp_f\frac{\chi_{\lceil N\rceil}}{N^3}
\le\frac{C_f}{N},
\qquad
E_Q\frac{\sum_{z\in K}w_z}{\sqrt V}
\asymp_f\sqrt{\frac{\chi_{\lceil N\rceil}}{N^3}}
\le\frac{C_f}{\sqrt N}.
}
\tag{DG2}
\]
The statements hold uniformly in genuine finite outer free graphs containing a sufficiently deep fixed-ratio source box, and then through the prescribed outer exhaustion. They need no infinite marked-component construction or assumed critical exponent.

In particular, a positive probability of capturing a fixed fraction of the original covariance-weighted source mass is **false for this complete-current experiment**. The same upper obstruction applies to its first-current subcomponent. A lattice tube of width \(r=o(\sqrt N)\) around the complete component also captures vanishing covariance-weighted mass. These are actual-model scale estimates, rather than another finite-graph counterfamily.

The variance and real-field deletion identities therefore have a more precise interpretation. Direct removal of source weights contributes only \(O_f(1/N)\) to the normalized variance loss, or \(O_{f,t}(1/N)\) to the fixed-field response loss. Any positive scale-independent loss must survive in the covariance/pressure change between **two models with the same restricted source on the complement**, one retaining the original graph and one deleting the component and its incident edges. Equations DG13 and DG21 make this statement quantitative.

No lower bound of positive constant order for that surviving complement response is proved here. The candidate Gaussian predictor/capacity comparison has the wrong inequality direction under the applicable covariance maximum theorem; its exact subtraction and a two-spin counterexample are recorded in Section 7. Thus neither this note nor its occupation estimate proves the non-Gaussian amplitude or the full conformal-limit problem.

## 1. Finite law and retained physical marks

Let \(H=(\mathcal V,\mathcal E)\) be a finite graph with finite pair couplings \(J_e\ge0\), zero external field and free boundary. Write
\[
G_{xy}=E_H\sigma_x\sigma_y,\qquad
M=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
W=\sum_xw_x>0,
\]
\[
F_z=\sum_xG_{zx}w_x,\qquad V=E_HM^2=\sum_xw_xF_x,
\qquad p_z=\frac{w_zF_z}{V}.
\tag{DG3}
\]
Thus \(p\) is a probability on the original source support. Let \(Q\) sample an ordered pair \((a,b)\) with law
\[
\pi(a,b)=w_aw_bG_{ab}/V,
\]
then independent integer currents \(n_1,n_2\) on the **same** graph \(H\) with sources \(a\triangle b\) and \(\varnothing\). Let \(K\) be the complete positive component of the retained vertex \(a\) in \(n_1+n_2\). The first-current component \(T\) satisfies \(T\subseteq K\) in this coupling. If \(a=b\), the first current is sourceless but the marked vertex is retained. The first mark has marginal \(p\).

Current weights are \(\prod_eJ_e^{n_e}/n_e!\). A zero source partition contributes zero before normalization. This convention covers disconnected graphs and all coincidences. The original complete-component deletion formula is the credited Ising 3.3.4 GG8, reconstructed as GR17--18 in [ghost-response.md](ghost-response.md):
\[
\frac{\operatorname{Var}_{h}(M)}V
=E_Q\left[\left(\frac{L_{H\setminus K}(h;w)}{L_H(h;w)}\right)^2\right],
\qquad
\frac{K_4}{2}=E_Q\frac{V-V_{H\setminus K}(w)}V,
\tag{DG4}
\]
where \(K_4=3-E_HM^4/V^2\). The source in a deleted graph is restricted with its original weights. Its pressure is normalized by that graph's own zero-field partition function. The square in DG4 is inside the expectation.

The current identity DG4 is an adopted result with a previously checked finite proof. The new occupation and source-erasure estimates below do not identify \(Q\) with a two-sourced-current experiment or a finite-field mark law.

## 2. Exact occupation, with a finite switching proof

For any retained vertices \(a,b,z\),
\[
G_{ab}\,P_H^{a\triangle b,\varnothing}(z\in K)
=G_{az}G_{bz}.
\tag{DG5}
\]
Here \(z\in K\) means connectivity in the **total** current. It is not a statement about the first current alone.

To prove DG5, fix the total integer current \(m=n_1+n_2\), replace each count \(m_e\) by \(m_e\) distinguishable edge copies, and color each copy according to its current. Give every distinguishable coloring of this fixed multigraph the common weight \(\mathsf w(m)=\prod_eJ_e^{m_e}/m_e!\). For fixed current counts \(n_1,n_2\), there are \(\prod_e\binom{m_e}{n_{1,e}}\) such colorings, whose total weight is \(\mathsf w(m)\prod_e\binom{m_e}{n_{1,e}}=\mathsf w(n_1)\mathsf w(n_2)\). On the event \(a\leftrightarrow z\), choose a path by a deterministic rule depending only on \(m\), and switch colors along that path. This is an involution from the source allocation
\[
(a\triangle b,\varnothing)
\quad\hbox{to}\quad
(b\triangle z,a\triangle z).
\]
In the second allocation the second current supplies an \(a\)-to-\(z\) path, so the connection event is automatic. Summing the weight-preserving fiber bijection and dividing by the two sourceless partitions proves DG5. If \(a=z\), the path is empty and the claim is immediate. If \(a=b\), it reduces to the standard squared-correlation connection identity for two vacuum currents. If \(G_{ab}=0\), the unnormalized identity remains valid.

Summation against \(w_aw_b/V\) proves DG1. More generally, for every deterministic nonnegative vertex weight \(q\),
\[
\boxed{
E_Q\sum_{z\in K}q_z=\frac1V\sum_zq_zF_z^2.
}
\tag{DG6}
\]
In particular, put
\[
J_H(w):=E_Qp(K)=\frac{\sum_zw_zF_z^3}{V^2},
\qquad
E_QW_K=\frac{\sum_zw_zF_z^2}{V},
\quad W_K=\sum_{z\in K}w_z.
\tag{DG7}
\]
Writing \(F_*:=\max_{z:w_z>0}F_z\), Jensen with probability weights \(w_z/W\) gives the entirely finite inequalities
\[
\boxed{
\frac{V}{W^2}\le J_H(w)\le\frac{F_*^2}{V},
\qquad
\frac{\sqrt V}{W}\le E_Q\frac{W_K}{\sqrt V}
\le\frac{F_*}{\sqrt V}.
}
\tag{DG8}
\]
The right side of the second estimate uses
\(\sum w_zF_z^2\le F_*\sum w_zF_z=F_*V\).
The upper estimates also hold for \(T\), since \(T\subseteq K\). Its lower estimates are not asserted.

These occupation identities use only the elementary finite switching lemma. For source provenance, Aizenman [arXiv:2112.04248v3](https://arxiv.org/pdf/2112.04248), Lemma 5.3 and equations (5.8)--(5.13), were reopened. The version supplied by the PDF is dated 3 October 2022. The particular switching maps needed here have been supplied in full rather than treating a new source pairing as a cost-free change of law.

## 3. The actual critical scale

Fix \(f\ge0\) nonzero in \(C_c^\infty(\mathbb R^3)\), with support in a fixed cube \([-s,s]^3\). Let \(w_{N,x}=f(x/N)\), \(N\ge1\) real, and \(n=\lceil N\rceil\). Let \(G_\infty\) be the two-point function in exactly the prescribed critical infinite free state, and
\[
\chi_n=\sum_{|x|_\infty\le n}G_\infty(x),\qquad
V_N=E_{\mu_{\beta_c}^{\mathrm f}}M_N^2.
\]
The already independently reviewed [boundary-scale.md](boundary-scale.md), BS16--18, gives
\[
V_N\asymp_f N^3\chi_n,\qquad W_N\asymp_f N^3,
\qquad \chi_n\le C n^2.
\tag{DG9}
\]
The last estimate follows directly by taking the smaller scale equal to one in the same sliding bound. Thus no assumed susceptibility exponent or lower bound \(\chi_n\gtrsim n^{3/2}\) enters this note.

In this section and every subsequent critical-scale statement, \(H\) is the free restriction of the original critical nearest-neighbor model on \(\mathbb Z^3\) to a finite vertex set. Every retained nearest-neighbor edge has coupling \(\beta_c\), and no additional or enhanced edge is present. Thus the general finite graph of Section 1 is now restricted to the prescribed lattice model.

For any fixed \(b<\infty\) and \(z\in\Lambda_{bN}\), GKS volume monotonicity and source support give
\[
F_{H,z}\le\sum_xw_{N,x}G_\infty(z-x)
\le\|f\|_\infty\chi_{\lceil(b+s)N\rceil}
\le C_{f,b}\chi_n.
\tag{DG10}
\]
The final inequality is only a fixed-ratio consequence of BS16. Choose a fixed \(L_0\) large enough that BS2 gives
\(v_{N,\lceil L_0N\rceil}\ge V_N/2\)
for every large real \(N\). For every genuine finite free graph \(H\) containing that cube and keeping the original internal nearest-neighbor couplings,
\[
V_N/2\le V_{N,H}\le V_N.
\tag{DG11}
\]
This supplies uniformity in the outer cutoff; no convergence rate for infinite current components is needed. Equations DG8--11 prove DG2 with \(Q=Q_{N,H}\). In particular,
\[
Q_{N,H}\{p_H(K)\ge\varepsilon\}
\le\frac{C_f}{\varepsilon N},
\qquad
Q_{N,H}\{W_K/\sqrt{V_{N,H}}\ge\varepsilon\}
\le\frac{C_f}{\varepsilon\sqrt N}.
\tag{DG12}
\]
These estimates are uniform over the stated outer graphs. They include all repeated original marks. They cannot be repaired by simply asking the same component to hold a positive normalized amount of the original source.

DG9 uses the exact Ising version of Aizenman--Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.1 and Theorem 5.6, inherited with the explicit proof reconstruction in [infrared-source-reconstruction.md](../msg/infrared-source-reconstruction.md). The current intake reopened Proposition 5.1, its implication (5.4), and the theorem's scope; it does not count as a second complete review of the earlier Fourier reconstruction. The finite variance comparison BS2 is likewise an adopted reviewed result, not reproved here.

## 4. Separating source erasure from graph deletion

For each deterministic \(A\subseteq\mathcal V\), let \(w^{A^c}=w\mathbf1_{A^c}\), and distinguish
\[
V_H(w^{A^c})=\sum_{x,y\notin A}w_xw_yG_H(x,y)
\]
from \(V_{H\setminus A}(w)\), which also removes vertices, all incident edges, and their effect on correlations between surviving vertices. Set
\[
\begin{aligned}
\operatorname{Dir}(A)&:=V-V_H(w^{A^c})
=2\sum_{z\in A}w_zF_z-\sum_{z,t\in A}w_zw_tG_{zt},\\
\operatorname{Rem}(A)&:=V_H(w^{A^c})-V_{H\setminus A}(w)\ge0.
\end{aligned}
\]
Nonnegative correlations imply
\(Vp(A)\le\operatorname{Dir}(A)\le2Vp(A)\).
Free-domain GKS gives the sign of \(\operatorname{Rem}\). Hence the exact deletion identity DG4 yields
\[
\boxed{
\frac{K_4}{2}
=E_Q\frac{\operatorname{Dir}(K)}V
+E_Q\frac{\operatorname{Rem}(K)}V,
\qquad
J_H(w)\le E_Q\frac{\operatorname{Dir}(K)}V\le2J_H(w).
}
\tag{DG13}
\]
In particular,
\[
2J_H(w)\le
K_4-2E_Q\frac{\operatorname{Rem}(K)}V
\le4J_H(w).
\tag{DG14}
\]
The finite lower estimate \(K_4\ge2J_H(w)\ge2V/W^2\) is a positive microscopic/source-removal contribution, but at the critical growing source its order is only \(\chi_n/N^3\to0\). It is not a positive limiting amplitude.

For the original scale family, DG13--14 say
\[
E_{Q_{N,H}}\frac{\operatorname{Rem}(K)}{V_{N,H}}
=\frac{K_{4,N,H}}2+O_f\!\left(\frac{\chi_n}{N^3}\right),
\tag{DG15}
\]
uniformly in the same genuine outer graphs. Thus a nonzero fourth deficit must arise almost entirely from the covariance response of surviving spins to removal of the component's couplings. Vanishing direct source mass does not imply that this indirect covariance response vanishes.

## 5. The corresponding real-field pressure split

Write
\[
L_H(h;u)=E_H\exp\!\left(h\sum_xu_x\sigma_x\right),\qquad h\ge0.
\]
For a deterministic \(A\), define two ratios
\[
u_A(h):=\frac{L_H(h;w^{A^c})}{L_H(h;w)},\qquad
r_A(h):=\frac{L_{H\setminus A}(h;w)}{L_H(h;w^{A^c})}.
\tag{DG16}
\]
Both lie in \((0,1]\). The first changes only the source weights in the original graph; the second keeps the restricted source fixed and changes the graph. Their product is the original deletion ratio. Neither denominator can be omitted or replaced by one.

There is a deterministic source-erasure bound
\[
\boxed{
0\le-\log u_A(h)
\le\frac{h^2}{2}\operatorname{Dir}(A).
}
\tag{DG17}
\]
Here is the finite proof. Interpolate the nonnegative weight vector as
\(w_s=w^{A^c}+s w\mathbf1_A\), \(0\le s\le1\).
The zero-field covariance maximum implies, on every nonnegative field ray,
\[
0\le E_{hg}\sigma_z
=\int_0^h\sum_xg_x\operatorname{Cov}_{tg}(\sigma_z,\sigma_x)\,dt
\le h(G_Hg)_z
\]
for nonnegative \(g\). Apply this with \(g=w_s\), differentiate \(\log L_H(h;w_s)\) in \(s\), and integrate:
\[
\begin{aligned}
0&\le\log L_H(h;w)-\log L_H(h;w^{A^c})\\
&\le h^2\int_0^1\sum_{z\in A}w_z(G_Hw_s)_z\,ds\\
&=h^2\left[\sum_{z\in A}w_zF_z
-\frac12\sum_{z,t\in A}w_zw_tG_{zt}\right].
\end{aligned}
\]
This proves DG17. The covariance input follows from GHS for the nonnegative rays used here; the already adopted DSS maximum gives the same bound. No inequality between real MGFs is differentiated to infer a moment comparison.

Put \(h=t/\sqrt V\), \(t\ge0\), and define the complementary-graph contribution
\[
\mathcal D_H(t):=E_Q[1-r_K(t/\sqrt V)^2].
\tag{DG18}
\]
DG4, followed by the factorization in DG16, gives the exact identity
\[
1-\frac{\operatorname{Var}_{t/\sqrt V}(M)}V
=\mathcal D_H(t)
+E_Q[r_K(h)^2(1-u_K(h)^2)].
\tag{DG19}
\]
Since \(1-e^{-x}\le x\) for \(x\ge0\), DG17 and DG13 imply
\[
0\le E_Q[r_K(h)^2(1-u_K(h)^2)]
\le h^2E_Q\operatorname{Dir}(K)
\le2t^2J_H(w).
\tag{DG20}
\]
Consequently,
\[
\boxed{
0\le
1-\frac{\operatorname{Var}_{t/\sqrt V}(M)}V-\mathcal D_H(t)
\le2t^2J_H(w)
\le C_f\frac{t^2}{N}
}
\tag{DG21}
\]
on the actual critical source family. The first difference in DG21 is nonnegative; it is not merely a signed error estimate. This is an actual real-field comparison at every fixed \(t\), not a claim of uniform complex-plane control for ratios whose denominators may have zeros.

For the first-current deletion term in GR2, retain its original law \(\nu_0\), its complete component \(T\), and define
\[
\mathcal D_{1,H}(t)=E_{\nu_0}[1-r_T(t/\sqrt V)].
\]
The same proof without the square gives
\[
\boxed{
0\le B_1(t/\sqrt V)/V-\mathcal D_{1,H}(t)
\le t^2J_H(w).
}
\tag{DG22}
\]
Indeed \(\operatorname{Dir}(T)\le2Vp(T)\), \(T\subseteq K\), and \(E_Qp(K)=J_H(w)\). Thus direct source erasure cannot furnish a scale-independent first-current loss either. A strict complement pressure cost remains unproved.

## 6. Connectedness controls a mesoscopic tube

Let \(K^{[r]}=\{z\in H:d_\infty(z,K)\le r\}\), for integer \(1\le r\le N\). This is a geometric tube around the **same** complete component sampled from \(Q_{N,H}\). Its field/source is not retitled, and the generating mark law is unchanged.

For each \(z\) in the source support, on the event \(K\cap B_r(z)\ne\varnothing\), either \(K\subseteq B_{2r}(z)\), or nearest-neighbor connectedness supplies a path through at least \(r\) distinct vertices of \(B_{2r}(z)\). In the first case the retained original mark \(a\) lies in \(B_{2r}(z)\). Therefore
\[
Q\{z\in K^{[r]}\}
\le\frac1rE_Q|K\cap B_{2r}(z)|
+Q\{a\in B_{2r}(z)\}.
\tag{DG23}
\]
The first expectation is computed by DG1; the second uses the true mark marginal \(p_H\). In the fixed expanded physical window, DG9--11 imply
\[
F_{H,y}^2/V_{N,H}\le C_f\chi_n/N^3,
\qquad p_{H,y}\le C_f/N^3.
\]
There are at most \(C r^3\) vertices in the ball. Summing DG23 against \(p_H(z)\) gives
\[
\boxed{
E_{Q_{N,H}}p_H(K^{[r]})
\le C_f\left(\frac{r^2\chi_n}{N^3}+\frac{r^3}{N^3}\right)
\le C_f\left(\frac{r^2}{N}+\frac{r^3}{N^3}\right).
}
\tag{DG24}
\]
For \(r=r_N=o(\sqrt N)\), this tends to zero uniformly in the genuine outer free graph. Markov's inequality gives vanishing probability of every fixed positive covariance-mass threshold. The same is true for \(T^{[r]}\), since it is contained in \(K^{[r]}\).

The connectedness argument improves a naive union bound, which would pay \(r^3\chi_n/N^3\). It needs nearest-neighbor geometry only at the path-length step; the exact occupation identity itself is valid on every finite ferromagnetic graph.

DG17 additionally implies that erasing only the source on \(K^{[r]}\) costs at most
\[
E_Q\log\frac{L_H(t/\sqrt V;w)}
{L_H(t/\sqrt V;w^{(K^{[r]})^c})}
\le t^2E_Qp_H(K^{[r]}),
\tag{DG25}
\]
which vanishes on that tube regime. This does **not** extend the exact complete-component pressure identity DG4 to a padded set: deleting the extra tube vertices would change that identity. The result only rules out direct source-mass gain from such local padding or surgery. Its possible nonlocal effect on surviving correlations is a separate issue.

## 7. The covariance predictor does not lower-bound free deletion

The natural Gaussian comparison must preserve an additional subtraction. Fix a deterministic \(A\subseteq H\), and condition the original zero-field spin law on all \(\sigma_A\). The conditional law on \(H\setminus A\) has the original internal couplings and a generally mixed-sign boundary field. Its random source contribution on \(A\) is constant after conditioning.

Ding--Song--Sun [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3, applies to every such real boundary field. With nonnegative surviving weights it gives
\[
E_H\operatorname{Var}_H(M\mid\sigma_A)
\le V_{H\setminus A}(w).
\tag{DG26}
\]
Define
\[
\mathcal P(A)=\operatorname{Var}_H(E_H[M\mid\sigma_A]),
\qquad
\mathcal A(A)=V_{H\setminus A}(w)
-E_H\operatorname{Var}_H(M\mid\sigma_A)\ge0.
\]
The law of total variance gives the exact balance
\[
\boxed{
V-V_{H\setminus A}(w)=\mathcal P(A)-\mathcal A(A)
\le\mathcal P(A).
}
\tag{DG27}
\]
For nonempty \(A\), the finite covariance matrix \(G_A=(G_{zt})_{z,t\in A}\) is strictly positive definite: the finite Gibbs law gives positive mass to every spin configuration, so a nonzero linear combination of its spins cannot have zero variance. Linear \(L^2\) projection therefore gives
\[
\mathcal P(A)\ge F_A^TG_A^{-1}F_A.
\tag{DG28}
\]
DG27 and DG28 point in opposite directions for the desired conclusion. A lower bound on DG28 supplies no lower bound on the deletion loss without control of \(\mathcal A(A)\). This remains true if the matrix expression is renamed a capacity.

An exact dimer demonstrates the issue with a strictly positive source. Let \(\tanh J=1/2\), \(w=(1,1)\), and delete one vertex. Then
\[
V=3,\quad V_{H\setminus A}=1,\quad
\mathcal P(A)=F_A^TG_A^{-1}F_A=(3/2)^2=9/4,
\]
\[
E\operatorname{Var}(M\mid\sigma_A)=3/4,
\quad \mathcal A(A)=1/4,
\quad V-V_{H\setminus A}=2<9/4.
\tag{DG29}
\]
If only the surviving vertex has source weight one, the deletion loss is exactly zero, whereas the same predictor expression is \(1/4\). Thus even a universal positive prefactor multiplying that predictor is unavailable for arbitrary nonnegative sources.

This is a finite calibration of a proposed comparison, not a counterexample to an independently established spatial estimate for the original critical source. The exact positivity of \(\mathcal A\) uses the arbitrary-field DSS result; GHS restricted to nonnegative fields would not justify the mixed-boundary conditioning. The DSS statement and full Corollary 1.3 deduction were reopened in this batch. The main Theorem 1.1 proof remains the previously completed unit audit, not a fresh independent full-paper audit.

## 8. Two-point occupation: the elementary residual

For potential further geometric work, there is an exact two-point identity retaining its changed-current indicator:
\[
\boxed{
Q(z,t\in K)=\frac1V\sum_{a,b}w_aw_bG_{az}G_{bz}
P_H^{a\triangle z,b\triangle z}(z\leftrightarrow t).
}
\tag{DG30}
\]
DG5's switching involution preserves the total current and hence the additional event \(t\in K\). In the changed allocation the two sourced currents meet at the retained physical vertex \(z\), so \(a,b,z\) are in its component, proving DG30.

On the event in DG30 all four physical occurrences are in one component. Switch along a deterministic \(b\)-to-\(t\) path. The allocation becomes
\((a\triangle b\triangle z\triangle t,z\triangle t)\), while the all-four-connected event is retained. Thus
\[
\begin{aligned}
VQ(z,t\in K)
=G_{zt}\sum_{a,b}w_aw_bG_{abzt}
P_H^{a\triangle b\triangle z\triangle t,z\triangle t}
(a,b,z,t\text{ all connected}).
\end{aligned}
\tag{DG31}
\]
The physical occurrences in this event remain meaningful when labels coincide; only the current source set uses symmetric difference. Empty paths and zero source partitions have the conventions of Section 2.

Dropping the last indicator, then using Lebowitz's four-point bound with the repeated labels included, gives
\[
\boxed{
Q(z,t\in K)
\le G_{zt}^2+\frac{2G_{zt}F_zF_t}{V},
\qquad
Q(z,t\in K)\le\frac{\min(F_z^2,F_t^2)}V.
}
\tag{DG32}
\]
The first term in DG32 cannot be silently discarded. This calculation does not prove a bound by a constant times \(G_{zt}F_zF_t/V\) alone. Nor does a bound on a Gaussian predictor's energy solve the subtraction in DG27. The root branch independently explores more precise occupation/capacity estimates; no such new bound is a premise of this manuscript.

## 9. Original-state passage and research consequence

For each fixed real \(N\) and field \(t\), first take genuine free outer boxes \(H\uparrow\mathbb Z^3\). The source has finite support. Its zero-field and tilted spin moments converge in the prescribed state, and \(V_{N,H}\to V_N\). One may use \(h_H=t/\sqrt{V_{N,H}}\), whose limit is the actual original field \(t/\sqrt{V_N}\); the magnetization has finitely many values at fixed \(N\), so the varying field causes no difficulty.

DG7's expectations reduce to finite source sums of convergent correlations, so their limits are exactly
\[
J_N=\frac{\sum_zw_{N,z}(G_\infty w_N)_z^3}{V_N^2}.
\]
All finite-box direct-source error bounds are uniform once DG11 holds. In DG13 and DG19 the total spin quantities have limits. Consequently the complement terms have the stated liminf/limsup bounds; no claim that a nonlocal random deleted graph itself converges is required. For example, if
\(d_N(t)=1-\operatorname{Var}_{t/\sqrt{V_N}}(M_N)/V_N\), then
\[
d_N(t)-2t^2J_N
\le\liminf_H\mathcal D_{N,H}(t)
\le\limsup_H\mathcal D_{N,H}(t)
\le d_N(t).
\tag{DG33}
\]
The negative possible left endpoint is only a weak bound. With \(N\to\infty\) afterwards, the width of this interval tends to zero. The corresponding statement for DG15 has width at most \(J_N\). No convergence of the complement term at a fixed \(N\) is asserted from this interval alone.

The useful new restriction is on where a three-dimensional amplitude can reside. Neither direct current-source mass nor any tube with \(r=o(\sqrt N)\) can provide it. A successful deletion mechanism must establish a strict effect of the removed component on correlations among surviving source sites, or another true response excess. The covariance predictor alone overestimates this effect by a nonnegative conditional-covariance suppression.

This leaves a concrete but unresolved task: find an original-law geometric estimate for \(\operatorname{Rem}(K)\) or \(r_K(h)\) that controls the induced complement, retaining all original weights and normalizers. The finite identities only identify that task; they are not independent positive-amplitude inputs. Fixed pure-power normalization, full real-mesh uniqueness, all Schwartz mixed moments, OS and clustering, separated smooth kernels and complete Möbius covariance remain open.

## 10. Intake and verification boundary

The repository AGENTS, this unit's ENTRY, full input problem and input README were read before the work. The complete own ghost-response and magnetic-cluster manuscripts were read; the finite identities above cite their exact source conventions. Boundary-scale Sections 1--4 were read for the already reviewed scale input; its unrelated later contour and fourth-moment refinements are not needed here.

The current peer intake read the complete Ising 3.3.4 [source-prior-localization-batch21.md](https://github.com/TheorySwampland/ising-model/blob/e8976f96589cc0e1b0c1a08493aaf17ca8022faf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md), Git blob `db2694e4501e952f2ca0040b5a9801267053cbd4`. Its four-mark localization has a specified H-envelope assumption and uses a full Gaussian source. Its later first-separation response kernel is not the \(Q\) occupation law here. No result from that manuscript or its unread ancestors is a proof premise of DG1--33. The newest Ising 3.3.6 sixth-order source-tensor work was not read or adopted by this branch.

The direct-current mass calculation was derived before root's independent confirmation. Root independently identified the same one-point formula. A proposed predictor lower bound from root was checked, its direction corrected, and the dimer calculation was sent back before any adoption; DG27--29 preserve the failure rather than using the rejected comparison. The two-point formula DG30--32 was sent to root for its separate capacity investigation.

No new executable test was necessary: the switching arguments, deterministic interpolation and dimer obstruction are finite analytic calculations, and the old 152-assertion ghost checker was not rerun. This is an author manuscript pending a nonauthor full review; a later review file should identify the frozen manuscript hash and actual proof scope. No whole-repository or literature priority claim is made for standard switching identities or source moment inequalities.
