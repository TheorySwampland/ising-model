# Cluster zero bias, Gaussian cancellation, and the Maxwell radius

Ising 3.3.7, batch 003. Research date: 2026-10-08 UTC. Read-only repository baseline: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. The full unit entry and both input documents were read earlier. This manuscript concerns the ordinary one-replica Edwards–Sokal coupling, not the two-replica colored agreement-graph construction.

## Result and disposition

The original positive linear spin source has two exact zero-bias constructions. The retained heat-bath construction interpolates one spin; the construction below selects an FK cluster with the square of its source mass and interpolates its entire sign. Their interpolated scalar laws agree. Their source endpoint laws generally differ.

This distinction is decisive. On finite complete-graph ferromagnets with pair coupling
\[
J_n=\frac{1-n^{-\alpha}}n,\qquad \frac13<\alpha<\frac12,
\tag{C1}
\]
the normalized original magnetization tends to a standard Gaussian with all moments, but the ordinary FK statistics satisfy
\[
\mathbb ES_4\longrightarrow3,\qquad
\operatorname{Var}S_2\longrightarrow2,\qquad
D_n=2\mathbb ES_4-3\operatorname{Var}S_2\longrightarrow0.
\tag{C2}
\]
Consequently no constant \(c>0\) makes \(D\ge c\,\mathbb ES_4\) valid for every finite zero-field pair ferromagnet and every nonnegative source. Equivalently, the general coefficient \(2/3\) in
\(\operatorname{Var}S_2\le(2/3)\mathbb ES_4\) cannot be improved.

The selected cluster has a nonvanishing limiting mass. Under the cluster source law its radius converges to \(\chi_3\), and its uniform sign interpolation converges to
\[
U R\sim N(0,1),\qquad
U\sim\operatorname{Unif}[-1,1],\quad R\sim\chi_3,\quad U\perp R.
\tag{C3}
\]
Thus a macroscopic cluster flip and a Gaussian scalar zero-bias law coexist in an actual finite Ising family. The FK endpoint law converges to \(x^2\varphi(x)\,dx\), while the heat-bath endpoint law converges to \(\varphi(x)\,dx\). The cluster Palm reweighting is exactly what compensates the long interpolation.

This is a scoped obstruction to a proposed universal comparison, not a counterexample to the specified critical nearest-neighbor model on \(\mathbb Z^3\). The finite complete graphs have increasing degree and vanishing individual couplings. A new estimate specific to the original geometry could exclude this mechanism there; none is proved here.

## 1. Exact finite Ising and Edwards–Sokal laws

Let \(G=(V,E)\) be finite, with finite nonnegative pair couplings \(J_e\), zero field and free boundary. Let
\[
Y=\sum_i a_i\sigma_i,\qquad a_i\ge0,\qquad
\mathbb E_\mu Y^2=1.
\]
Write \(\phi\) for ordinary FK with cluster weight two and edge parameters
\(p_e=1-e^{-2J_e}\). The joint Edwards–Sokal weight is proportional to
\[
\prod_{e=ij}\left[
(1-p_e)\mathbf1_{\{\omega_e=0\}}
+p_e\mathbf1_{\{\omega_e=1\}}\mathbf1_{\{\sigma_i=\sigma_j\}}
\right].
\tag{C4}
\]
Summing an edge bit gives \(1\) on an agreeing spin edge and \(e^{-2J_e}\) on a disagreeing one, which is the original Ising weight up to a constant. Given \(\omega\), the cluster signs are independent fair signs. Given \(\sigma\), agreeing edges are independent Bernoulli \(p_e\), and disagreeing edges are closed.

For each FK cluster \(C\), define
\[
W_C=\sum_{i\in C}a_i,\qquad
S_2=\sum_CW_C^2,\qquad S_4=\sum_CW_C^4.
\tag{C5}
\]
Conditionally,
\[
Y=\sum_CW_C\varepsilon_C,\quad
\mathbb E(Y^2\mid\omega)=S_2,\quad
\mathbb E(Y^4\mid\omega)=3S_2^2-2S_4.
\tag{C6}
\]
In particular \(\mathbb ES_2=1\) and
\[
D:=3-\mathbb EY^4=2\mathbb ES_4-3\operatorname{Var}S_2.
\tag{C7}
\]
This is the elementary conditional-sign identity, not a new scale estimate.

Useful uniform moment control is also elementary. For every integer \(k\ge1\), conditional Jensen gives
\[
S_2^k\le\mathbb E(|Y|^{2k}\mid\omega).
\tag{C8}
\]
Together with the positive-source Ising Gaussian moment bound, this implies
\(\mathbb ES_2^k\le(2k-1)!!\). Also \(0\le S_4\le S_2^2\). These inequalities will supply the entire uniform-integrability argument below.

## 2. Cluster source marks and zero bias

Let \(\mathbb P_{\rm ES}\) denote the joint law (C4). Define the probability law with ordered source marks by
\[
\mathbb Q_{\rm FK}(d\omega,d\sigma,I=i,J=j)
=a_i a_j\mathbf1_{\{i\leftrightarrow j\}}\,
\mathbb P_{\rm ES}(d\omega,d\sigma).
\tag{C9}
\]
Its total mass is \(\mathbb ES_2=1\), and its mark marginal is
\[
\mathbb Q_{\rm FK}(I=i,J=j)=a_i a_jG(i,j).
\tag{C10}
\]
Repeated marks are included. Hiding both marks tilts the FK law by \(S_2\). The selected cluster \(C_*\), conditional on this tilted FK configuration, has probability \(W_C^2/S_2\). Cluster signs remain independent and fair.

Set
\[
R=W_{C_*},\qquad
A=\sum_{C\ne C_*}W_C\varepsilon_C.
\]
Independently take \(U\) uniform on \([-1,1]\), and define
\[
Y_{\rm FK}^\star=A+UR.
\tag{C11}
\]
This is uniform interpolation between the two configurations obtained by changing the sign of the entire selected cluster.

**Finite zero-bias identity.** For every continuously differentiable \(g\),
\[
\mathbb E_{\mathbb Q_{\rm FK},U}g'(Y_{\rm FK}^\star)
=\mathbb E_\mu[Yg(Y)].
\tag{C12}
\]
Only values on a fixed compact interval occur. For the proof condition on all cluster signs except one. If its mass is \(w>0\), then
\[
\mathbb E_{\varepsilon}[w\varepsilon\,g(A+w\varepsilon)]
=\frac w2[g(A+w)-g(A-w)]
=w^2\mathbb E_Ug'(A+wU).
\]
Sum over clusters and average. Zero-mass clusters contribute zero. This proves both the necessary \(S_2\) tilt and the square-mass choice; choosing a cluster under the unmodified FK law with probabilities \(W_C^2/S_2\) alone would omit that tilt.

The classical zero-bias law is unique. Therefore (C11) has exactly the same scalar law as the retained single-spin interpolation in [semigroup-stein.md](semigroup-stein.md), (S17)–(S18). Equality of (C10) with that construction's ordered-mark marginal does not identify their configuration laws or their marked records.

## 3. The two endpoint laws and their variance gap

Let \(\nu_{\rm FK}\) be the law of the first source endpoint \(Y\) under \(\mathbb Q_{\rm FK}\). Its spin density against \(\mu\) is
\[
\Theta(\sigma)=\mathbb E_{\rm ES}[S_2\mid\sigma],
\qquad \mathbb E_\mu\Theta=1.
\]
Consequently
\[
\mathbb E_{\nu_{\rm FK}}Y^2=\mathbb ES_2^2
=1+\operatorname{Var}S_2,
\quad
\operatorname{Cov}_\mu(\Theta,Y^2)=\operatorname{Var}S_2\ge0.
\tag{C13}
\]
The cluster interpolation gives
\[
\mathbb E(Y^\star)^2
=\mathbb ES_2^2-\frac23\mathbb ES_4
=1-\frac D3.
\tag{C14}
\]

For comparison, denote the retained heat-bath endpoint law by \(\nu_{\rm HB}\), and its density by \(T_f\). Equations (S19)–(S22) there give
\[
B=\sum_i a_i^3(Ga)_i\le\|a\|_\infty^2,\qquad
\mathbb E_{\nu_{\rm HB}}Y^2=1-\frac D3+\frac23B.
\tag{C15}
\]
Thus the same scalar zero-bias law has two different interpolation payments:
\[
\boxed{\quad
\mathbb E_{\nu_{\rm FK}}Y^2-
\mathbb E_{\nu_{\rm HB}}Y^2
=\frac23(\mathbb ES_4-B)\ge0.
\quad}
\tag{C16}
\]
To check the sign without assuming a comparison theorem,
\[
B=\mathbb E_\phi\sum_C W_C\sum_{i\in C}a_i^3
\le\mathbb E_\phi\sum_CW_C^4.
\]
The last inequality follows from \(a_i\ge0\) and
\(\sum_{i\in C}a_i^3\le W_C^3\). This is a second-moment comparison, not a claim of stochastic or convex ordering of the two endpoint laws.

There is an exact two-site illustration. Take one cubic nearest-neighbor edge with \(\tanh J=1/2\) and source \(M=\sigma_1+\sigma_2\), of variance \(3\). For its unnormalized endpoint values,

| \(M\) | \(-2\) | \(0\) | \(2\) |
| --- | ---: | ---: | ---: |
| FK endpoint law | \(5/12\) | \(1/6\) | \(5/12\) |
| Heat-bath endpoint law | \(1/4\) | \(1/2\) | \(1/4\) |

Both interpolated laws are uniform on \([-2,2]\). The normalized endpoint second moments are \(10/9\) and \(2/3\). For the second row, the exact Poisson solution is \(F_Y=Y/(1-\tanh J)\), so
\(T_f=(1-(\tanh J)\sigma_1\sigma_2)/(1-\tanh^2J)\). This verifies the distinction directly in the original pair model.

The initially tested strengthening
\(\operatorname{Var}S_2\le\frac13\mathbb ES_4\), or \(D\ge\mathbb ES_4\), survived several small graphs. Such checks do not establish a theorem. The complete-graph sequence below decisively rejects this strengthening and every fixed improvement of the coefficient \(2/3\).

## 4. A precise Gaussian regime with a large ordinary FK component

Take the complete graph on \(n\) vertices and use (C1). Let
\[
\delta_n=n^{-\alpha},\quad \beta_n=1-\delta_n,\quad
M_n=\sum_{i=1}^n\sigma_i,\quad V_n=\mathbb EM_n^2,\quad
X_n=M_n/\sqrt{V_n}.
\]
Its actual spin law is proportional to
\(\exp(\beta_n M_n^2/(2n))\); the omitted diagonal term is constant. The companion [mean-field-cancellation.md](mean-field-cancellation.md) proves independently, by binomial estimates,
\[
V_n\sim n/\delta_n,\qquad
X_n\Longrightarrow Z\sim N(0,1)
\quad\text{with every fixed absolute moment}.
\tag{C17}
\]
It also proves \(D_n\sim2/(n\delta_n^2)\). Only (C17), including the moment bounds, is required for the FK argument.

In the standard coupling the FK edge probability is exactly
\[
p_n=1-e^{-2\beta_n/n}.
\tag{C18}
\]
Conditional on the spin configuration, the two sign classes carry independent Erdős–Rényi graphs. Conditional on \(M_n=m\), their size laws are those of
\(G((n+m)/2,p_n)\) and \(G((n-m)/2,p_n)\). The random labels have no effect on component sizes.

Let \(L_n^+\) be the size of the largest component of the majority sign class, choosing either sign if \(m=0\). Fix \(0<a<b<\infty\) and consider
\[
a\sqrt{V_n}\le |m|\le b\sqrt{V_n}.
\tag{C19}
\]
The majority graph has \(N=(n+|m|)/2\) vertices. Write \(p_n=(1+\epsilon)/N\). Uniformly in (C19),
\[
\epsilon=Np_n-1
=\frac{|m|}{n}-\delta_n-\delta_n\frac{|m|}{n}+O(n^{-1})
\sim\frac{|m|}{n}.
\tag{C20}
\]
The comparison \(\delta_n=o(|m|/n)\) is exactly where \(\alpha>1/3\) is used. Moreover,
\[
\epsilon^3N\asymp n^{(3\alpha-1)/2}\longrightarrow\infty,
\qquad
\epsilon N^{1/4}=O(n^{(2\alpha-1)/4})\longrightarrow0,
\qquad
2\epsilon N\sim |m|.
\tag{C21}
\]

### The primary Erdős–Rényi input and its size consequence

Ding–Kim–Lubetzky–Peres, [arXiv:0906.1839v2](https://arxiv.org/pdf/0906.1839), Theorem 1, assumes precisely \(\epsilon^3N\to\infty\) and \(\epsilon=o(N^{-1/4})\). Its comparison model has a cubic kernel on \(2\lfloor Z_0\rfloor\) vertices, with
\[
Z_0\sim N\!\left(\frac23\epsilon^3N,\epsilon^3N\right).
\]
Each kernel edge is stretched to independent \(\operatorname{Geom}(\epsilon)\) length; each resulting core vertex receives an independent \(\operatorname{PGW}(1-\epsilon)\) tree. An event with probability tending to one in that model also holds for the actual largest ER component. This direction of contiguity is the one used here.

Here is the required size consequence, rather than an unjustified moment transfer through contiguity. The kernel vertex count \(K\) satisfies
\(K/(\epsilon^3N)\to4/3\) in probability. Its edge count is \(3K/2\). If \(H\) is the stretched-core size,
\[
H=K+\sum_{e=1}^{3K/2}(G_e-1),\quad
\mathbb E(H\mid K)=\frac{3K}{2\epsilon}-\frac K2,\quad
\operatorname{Var}(H\mid K)=\frac{3K(1-\epsilon)}{2\epsilon^2}.
\]
Chebyshev, first on a fixed high-probability band for \(K\), gives
\(H/(2\epsilon^2N)\to1\). A PGW tree's total progeny \(T\), including its root, has
\[
\mathbb ET=\epsilon^{-1},\qquad
\operatorname{Var}T=(1-\epsilon)\epsilon^{-3}.
\]
These follow directly from the branching recursion. Conditional on \(H\), the total size is a sum of \(H\) such progenies. A second Chebyshev calculation has relative variance \(O((\epsilon^3N)^{-1})\). It proves size \(2\epsilon N(1+o_{\mathbb P}(1))\) in the comparison model. Contiguity transfers this high-probability size statement to the actual ER giant.

The theorem's statement and its early-giant reduction in Section 6, including the required \(o(N^{-1/4})\) condition and the contiguity direction, were read in the primary paper. The deeper contiguity theorem remains an imported theorem. No ER moment estimate is imported or inferred from contiguity.

Uniform application to (C19) is legitimate: if the conditional failure probabilities did not converge uniformly to zero, choose a sequence of magnetizations witnessing this failure. Its deterministic parameters still satisfy all of (C21), contradicting the deterministic-sequence theorem just used. Therefore
\[
\sup_{m\ {\rm in}\ (C19)}
\mathbb P\!\left(\left|\frac{L_n^+}{|m|}-1\right|>\eta
\ \middle|\ M_n=m\right)\longrightarrow0
\tag{C22}
\]
for every \(\eta>0\). Finally use the Gaussian limit in (C17), first with fixed \(a,b\), then \(a\downarrow0\), \(b\uparrow\infty\). This gives
\[
\frac{L_n^+}{\sqrt{V_n}}-|X_n|\longrightarrow0
\quad\text{in probability}.
\tag{C23}
\]
No estimate on the minority ER graph was required.

## 5. Uniform integrability pays for every remaining cluster

In this section use the normalized source \(a_i=V_n^{-1/2}\) in (C5). Set
\(W_n^+=L_n^+/\sqrt{V_n}\). Although the majority choice uses the spins, it still chooses an actual component, so
\((W_n^+)^2\le S_{2,n}\) pointwise.

By (C8) and (C17), \(S_{2,n}\) has uniformly bounded moments of every fixed order. The same is true of \(X_n\). Thus (C23) upgrades to
\[
(W_n^+)^2-X_n^2\longrightarrow0
\quad\text{in every fixed }L^r,\quad 1\le r<\infty.
\tag{C24}
\]
In particular \(\mathbb E(W_n^+)^2\to1\). Since \(\mathbb ES_{2,n}=1\), the nonnegative remainder
\[
R_n^{(2)}=S_{2,n}-(W_n^+)^2
\]
has expectation tending to zero. Higher moment bounds from (C8) make this convergence hold in every fixed \(L^r\). Also,
\[
0\le S_{4,n}-(W_n^+)^4
\le \left[S_{2,n}-(W_n^+)^2\right]^2.
\]
Consequently
\[
\boxed{\quad
S_{2,n}-X_n^2\longrightarrow0,\qquad
S_{4,n}-X_n^4\longrightarrow0
\quad\text{in every fixed }L^r.
\quad}
\tag{C25}
\]
This proves (C2), including all the necessary uniform integrability. It also proves that the squared and fourth masses of all components other than the chosen majority component vanish after normalization. These are consequences of exact Edwards–Sokal coloring and moment control; they do not require an additional ER susceptibility theorem.

Let \(W_{\max,n}\) be the largest component mass, with a deterministic tie convention depending only on \(\omega\). Pointwise,
\[
0\le W_{\max,n}^2-(W_n^+)^2
\le S_{2,n}-(W_n^+)^2.
\]
Thus \(W_{\max,n}-|X_n|\to0\) in probability and in every fixed moment distance, and
\(\mathbb EW_{\max,n}^2\to1\).

The usual positive-source fourth-deficit sign gives
\[
\operatorname{Var}S_2\le\frac23\mathbb ES_4.
\tag{C26}
\]
Our actual finite ferromagnetic family has ratio tending to \(2/3\). Hence this coefficient is sharp even along sources with \(\|a\|_\infty\to0\) and Gaussian limiting spin laws. The elementary absolute ceilings
\(\mathbb ES_4\le3\) and \(\operatorname{Var}S_2\le2\) are simultaneously attained in the limit. None of these sharpness statements fixes the graph to the original cubic lattice.

## 6. The marked Palm limit is a Maxwell radius

Return to (C9). Under its law, the probability of selecting the largest cluster is
\[
\mathbb Q_{\rm FK}(C_*=C_{\max})
=\mathbb EW_{\max,n}^2\longrightarrow1.
\tag{C27}
\]
For bounded continuous \(h\),
\[
\begin{aligned}
\mathbb E_{\mathbb Q_{\rm FK}}h(W_{C_*})
&=\mathbb E_\phi\sum_CW_C^2h(W_C)\\
&\longrightarrow\mathbb E[Z^2h(|Z|)].
\end{aligned}
\tag{C28}
\]
The discarded component mass has expectation tending to zero by (C27), and the largest-cluster term passes by the moment control in Section 5. The limit in (C28) is a probability measure with density
\[
f_R(r)=2r^2\varphi(r)
=\sqrt{\frac2\pi}\,r^2e^{-r^2/2},\qquad r>0.
\tag{C29}
\]
This is the radius of a three-dimensional standard Gaussian, conventionally denoted \(\chi_3\). All fixed radius moments converge, since
\(\mathbb E_{\mathbb Q_{\rm FK}}W_{C_*}^s
=\mathbb E\sum_CW_C^{s+2}
\le\mathbb ES_2^{(s+2)/2}\).

The unselected colored contribution \(A_n\) in (C11) disappears. Conditional sign independence gives exactly
\[
\mathbb E_{\mathbb Q_{\rm FK}}A_n^2
=\mathbb E_\phi\sum_CW_C^2(S_2-W_C^2)
=\mathbb ES_2^2-\mathbb ES_4\longrightarrow0.
\tag{C30}
\]
The selected sign is still an independent fair sign. Its uniform interpolation variable is independent of everything. Therefore
\[
Y_{\rm FK}^\star=A_n+UW_{C_*}
\Longrightarrow UR.
\]
The density of this product is explicitly
\[
\int_{|x|}^{\infty}\frac{f_R(r)}{2r}\,dr
=\frac1{\sqrt{2\pi}}\int_{|x|}^{\infty}r e^{-r^2/2}\,dr
=\varphi(x).
\tag{C31}
\]
This proves (C3). The calculation is a Gaussian radial identity, not a new Gaussian characterization. Its realization by the specified finite FK Palm experiment is the mechanism retained here.

For the FK endpoint law, (C25) gives, for bounded continuous \(f\),
\[
\mathbb E_{\nu_{{\rm FK},n}}f(X_n)
=\mathbb E[S_{2,n}f(X_n)]
\longrightarrow\mathbb E[Z^2f(Z)].
\tag{C32}
\]
Its second moment tends to \(3\) by (C13), so this is convergence in \(W_2\).

For the heat-bath endpoint law, use the already proved batch-002 equivalence (S42): here \(D_n\to0\) and \(\|a_n\|_\infty=V_n^{-1/2}\to0\), so
\[
W_2(\mathcal L(X_n),\nu_{{\rm HB},n})\longrightarrow0.
\]
Equation (C17) yields \(\mathcal L(X_n)\to N(0,1)\) in \(W_2\). Thus
\[
\nu_{{\rm HB},n}\xrightarrow{W_2}N(0,1),\qquad
\liminf_nW_2(\nu_{{\rm FK},n},\nu_{{\rm HB},n})
\ge\sqrt3-1.
\tag{C33}
\]
Their uniformly interpolated zero-bias scalar laws are nevertheless equal for each finite \(n\). Large FK interpolation steps, shared source marks, and a shared zero-bias output do not furnish a comparison of the endpoint laws.

## 7. Original critical-state interface and remaining input

The finite formulas apply to every original finite free cubic box at \(\beta_c\). They also have the usual fixed-source interpretation in the prescribed infinite critical free state. Here are the assumptions and order of passage.

Use the ordinary infinite Edwards–Sokal joint law obtained by taking the original critical spin state and independent agreeing-edge coins with probability \(1-e^{-2\beta_c}\). Critical uniqueness and vanishing spontaneous magnetization are the established Aizenman–Duminil-Copin–Sidoravicius result. The wired FK connection-to-boundary identity for the plus magnetization, obtained by fixing the boundary cluster's sign in the same finite expansion (C4), then gives no infinite wired cluster; free FK is dominated by wired FK. Hence source-root FK components are finite almost surely.

For a fixed finite source, complete components of its finitely many roots are determined, with probability tending to one, inside a sufficiently large box. A prescribed finite component together with its closed edge boundary is a local event. The finite conditional fair-color identities therefore pass against bounded cylinder tests, and identify the corresponding infinite conditional moments. This passage keeps the free-boundary history and does not assume that conditioning commutes automatically with weak convergence.

For a fixed nonnegative summable source, truncate its support. Write \(A_0=\sum_i a_i\), \(A_K=\sum_{i\in K}a_i\). On every cluster partition,
\[
0\le S_r(a)-S_r(a\mathbf1_K)\le A_0^r-A_K^r,\qquad r=2,4.
\]
Spin sums converge uniformly as well. Thus all fixed-source quantities above pass by bounded convergence, including the selected-cluster experiment through its explicit ordered-mark weights. The outer-volume limit is taken first, the fixed summable source is restored second, and the physical scale varies only afterward. In particular the Gaussian Schwartz sources used in the retained heat-bath note are admissible at each fixed scale.

For that original family, a possible sufficient input remains
\[
\inf_N\mathbb ES_{4,N}>0,\qquad
\limsup_N
\frac{3\operatorname{Var}S_{2,N}}{2\mathbb ES_{4,N}}<1.
\tag{C34}
\]
The first condition alone is insufficient as a graph-independent principle, by (C2). The second is a genuine compensation estimate which this construction does not prove. The source-pair marginal and zero-bias identity do not supply it. Establishing it from original cubic geometry would be a new model estimate, not a corollary of the identities here.

## 8. Sources, peer distinctions, and exact checks

1. **Edwards–Sokal**, *Generalization of the Fortuin–Kasteleyn–Swendsen–Wang representation and Monte Carlo algorithm*, Phys. Rev. D 38 (1988), 2009–2012, [DOI](https://doi.org/10.1103/PhysRevD.38.2009). This is the provenance of the joint representation and conditional coloring. Formula (C4) and the finite deductions have a complete direct proof here.
2. **Goldstein–Reinert**, *Stein's method and the zero bias transformation with application to simple random sampling*, Ann. Appl. Probab. 7 (1997), 935–952, [author PDF](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/zertr.pdf). Definition 1.1 and the uniqueness construction were inspected. The zero-bias transform and conditional independent-summand replacement are classical; (C12) explicitly pays for the random conditional variance.
3. **Ding–Kim–Lubetzky–Peres**, *Anatomy of a young giant component in the random graph*, Random Structures & Algorithms 39 (2011), 139–178, [arXiv:0906.1839v2](https://arxiv.org/pdf/0906.1839). Theorem 1 and Section 6 were inspected. The exact ER hypotheses, contiguity direction, and elementary size consequence used here are stated in Section 4. No new ER theorem is claimed.
4. **Aizenman–Duminil-Copin–Sidoravicius**, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Theorem 1.2 and Corollaries 1.4–1.5, supply the critical-state input in Section 7. No quantitative critical exponent is imported.
5. The own-unit [semigroup-stein.md](semigroup-stein.md) supplies the single-spin law, its original source marks, and (S19)–(S23), (S42). It was read in full for this comparison. The root's companion [mean-field-cancellation.md](mean-field-cancellation.md) supplies (C17), independently of the FK argument.
6. Pinned Ising 3.3.6 [fk-fourth-geometry.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-fourth-geometry.md), blob ba88f645fb378c56c22c4420c8fd65858e53e2f3, already retains the same elementary conditional fourth-moment correction and its variance cost, with its factor-two deficit convention. Its Sections 1–3 and marked-component formula (FG10) were checked. Those identities are not claimed anew. Its base is the two-replica colored agreement-graph FK law at conditional couplings \(2J\), not ordinary one-replica FK at \(J\).
7. That distinction matters for the companion [fk-source-information-sharpening.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-source-information-sharpening.md), blob 5e7f1f8cc27d64d44dc77b23969946532a8b8308. Its checked proof uses projection of the average of **two independent squared spin fields** to obtain a variance ceiling \(1-\delta\) and entropy ceiling \(\log2\). Ordinary FK only gives \(S_2=\mathbb E(Y^2\mid\omega)\); our variance tends to \(2\). Equal ordered-mark marginals do not permit importing their stronger ceiling or identifying the observations.
8. Pinned Ising 3.3.9 [conditional-response.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/conditional-response.md), blob 5eacf6575c55c01304e6e275d8c1cab02b07b778, (5.4) already exhibits the raw conditional fourth-moment variance subtraction. Its Sections 5–8 also show that a reweighting cost can coexist with Gaussianity in a dimer family. These are relevant earlier obstruction mechanisms, not premises for the ER proof.
9. Pinned Ising 3.3.5 [mean-field-native-mass-gap.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mean-field-native-mass-gap.md), blob 256e5d1b548e9b562d443330f314ee0646072369, was read at its model, mass theorem and complete Gaussian derivation in Section 4. Its native and current-completion masses have an exponential source law, and its whole-time process bound assumes \(n\delta_n^3\to\infty\). Its Gaussian method is prior work. The present ordinary-FK cancellation uses \(n\delta_n^3\to0\), with \(\alpha>1/3\), and a different component law. No literature-wide priority claim is made.

The dependency-free [exact checker](../check/cluster_stein.py) separately enumerates original spin weights and ordinary FK weights on an edge, a three-site path, a square and a cube, all induced cubic graphs. It verifies all pair correlations, original source normalization, the conditional fourth identity, cluster zero-bias moments of orders \(0,2,4,6\), (C16), and the explicit two-site endpoint laws, using only integer and rational arithmetic. The [stored result](../check/cluster_stein.json) passed. These finite checks validate the dictionaries; the asymptotic counterexample is proved by Sections 4–6 and the companion Gaussian lemma.

This batch retains a precise failure mechanism and a tested original-source interface. It does not establish the non-Gaussian conformal scaling limit, and it stops the attempted universal lower comparison pending a genuinely spatial input.
