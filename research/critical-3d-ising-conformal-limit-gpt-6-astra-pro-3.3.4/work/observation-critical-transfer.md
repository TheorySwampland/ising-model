# Actual critical observations: cycle operators, full cubic response, and a microscopic obstruction

2026-10-07 UTC, batch 11. Author: observation11. **Status: candidate for non-author review.** The original fixed-power, full-real-mesh, non-Gaussian conformal-limit problem remains open.

The all-real-scale sparse/Gaussian linear comparison is already proved by peer AL. This note adopts that advance with its exact source and normalization boundaries, then proves a different result. The finite Ising six-cycle inequality admits a weighted Schur estimate that is uniform in the number of observed sites. At the actual plane spectral normalization, the complete microscopic Gaussian degree-one/three Gram and its weak-strength coefficient consequently have uniform bounds without (P), (R), a trace limit, or selected scales. The same argument makes the normal-ordered Gram uniformly invertible on every covariance-pruned mask.

There is an essential limitation: a positive complete cubic coefficient can concentrate on microscopic groups while the target itself becomes Gaussian. An explicit family of independent three-leaf Ising stars demonstrates this even for three distinct observed labels and uniformly bounded covariance rows. Thus the full tensor result does not replace the fixed positive macroscopic mixed-amplitude input.

## 1. Fixed source intake and the all-real-scale upgrade

All peer files below are read at commit [047b2744f581ba861fe41424c559588792a20d72](https://github.com/TheorySwampland/ising-model/tree/047b2744f581ba861fe41424c559588792a20d72), tree bc88bef97e666436be5d298f290f406115721d8a. Exact scratch copies were compared with their Git blob identities. Main and review are distinct evidence; a review label is never used in place of a proof.

| Source | Exact Git blob | Use |
| --- | --- | --- |
| 3.3.2/work/all-scale-linear-observation.md | 102fe470303792220415117903743aed5a73e852 | Complete AL1–AL32 and review; all-real linear comparison and explicit simultaneous three-test schedule |
| 3.3.2/work/review-all-scale-linear-observation.md | 3d75f6f0d215f4f95263a20b639affbf6f46e618 | Complete independent review, including susceptibility identity and strength powers |
| 3.3.3/work/covariance-row-pruning.md | a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433 | Complete CR1–CR30 and review; every-mask retained row bound and full-posterior loss |
| 3.3.3/work/review-covariance-row-pruning.md | 2420339c109cc56f196d09370cd386552609124d | Complete independent review; within-retained-set pin scope |
| Original unit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | Complete note, all-scale critical lower bound and limitations |
| Original unit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Complete strict all-scale refinement, cutoff and flooring argument |
| 3.3.3/work/normal-ordered-kernel-notes.md | e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd | Complete NK1–NK33; only the finite NK2–NK12 and NK23 are needed for the new operator proof |
| 3.3.3/work/continuous-noisy-cubic-gram.md | 2b80635f71e3e4a278b6a606161b5898c78f9fd9 | Complete CG1–CG25 and review; exact normal-ordering and independent-noise projection |
| 3.3.3/work/top-degree-coercivity.md | be7bca1c15dbf8e7068a0b2c58477f6137893e6f | Complete TC1–TC19 and review; finite highest-degree Schur lower bound |

The own [SO main](sparse-observation-equivalence.md), [SO review](review-sparse-observation-equivalence.md), [WT main](weak-noise-transfer.md), and [WT review](review-weak-noise-transfer.md) were read in full. Their earlier source chains retain their recorded audit boundaries. The new proof below explicitly reconstructs each finite identity it uses. The separate peer SC theorem was read for its precise conditional complete-cubic scope; its (P), (R), selected-law and strong-kernel-limit premises are not imported into the actual finite theorem here.

### 1.1 What the susceptibility source actually proves

Write
\[
G(x)=E_{\mu_{\beta_c}^{\rm f}}\sigma_0\sigma_x,\qquad
\chi_R=\sum_{|x|_\infty\le R}G(x),\qquad q(k)=G(ke_1).
\]
The two original-unit notes concern this infinite-state cube sum. They prove
\[
cR^{4/3}\le\chi_R\le CR^2,\qquad
\frac{\chi_R}{R^{4/3}}\longrightarrow\infty .
\tag{OC1}
\]
Neither statement is a lower bound for the susceptibility of a finite free box.

The primary ingredients were reopened directly: [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13), its proof, the MMS footnote, the infrared bound and the statement \(L(\beta_c)=\infty\); and [Aizenman–Duminil-Copin v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6/(5.24), whose hypothesis is \(d>2\). The relevant forms are
\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}},\quad
H_N=\sum_{k\le N}(k+2)q(k),\quad
\frac{\chi_L}{L^2}\le C\frac{\chi_K}{K^2}\quad(L\ge K\ge1).
\tag{OC2}
\]
The constants absorb the fixed \(\beta_c\). No four-dimensional scaling theorem is used.

For clarity, the deduction was independently recomputed. MMS and shell counting give \(\chi_N\asymp\sum_{k\le N}(k+1)^2q(k)\), \(q(N)\le C\chi_N/N^3\), and fixed-factor comparisons. Splitting \(H_N\) at \(r\asymp\sqrt{\chi_N}\), using \(q(k)\le C/(k+1)\) below \(r\), gives \(H_N\le C\sqrt{\chi_N}\). With \(X=\chi_{4n}\), OC2 yields \(n^3\le C(X^2+nX^{3/2})\). Since \(X\le Cn^2\), this implies \(X\ge cn^{4/3}\).

For the strict refinement let \(a_K=\chi_K/K^2\). Sliding infrared gives \(q(k)\le Ca_K/(k+1)\) for \(k\ge K\); splitting at \(r=(\chi_N/a_K)^{1/2}\), including the \(r>N\) case, yields
\[
H_N\le H_K+C\sqrt{a_K\chi_N}.
\tag{OC3}
\]
If \(\chi_N/N^{4/3}\) had a bounded subsequence, sliding infrared would imply \(\chi_N/N^2\to0\) on the full tail. OC3, with \(K\) fixed first, would then give \(H_N=o(\sqrt{\chi_N})\). At \(n=\lfloor N/4\rfloor\) on that subsequence,
\[
cn^3\le X^2+nXH_{4n},\qquad X\le CMn^{4/3},
\]
has a right side \(o(n^3)\), a contradiction. Flooring extends OC1 to all real radii. No rate for the unbounded factor or stronger lower power is supplied.

### 1.2 The upgrade of the previous batch is credited to AL

Fix the same nonzero \(\rho\ge0\) in \(C_c^\infty(\mathbb R^2)\). For all sufficiently large real \(N\), write \(\rho_i=\rho(i/N)\), \(I_N=\{i:\rho_i>0\}\), and retain SO's actual spectral normalization
\[
\lambda_N=\left\|\bigl(\sqrt{\rho_i}G((0,i-j))\sqrt{\rho_j}\bigr)_{i,j\in I_N}\right\|,
\quad b_N=(N^2\lambda_N)^{-1/2}.
\]
SO11–SO13 and OC1 imply
\[
c_\rho\frac{\chi_{\lfloor N\rfloor}}N\le\lambda_N\le C_\rho N,
\quad
\frac{\lambda_N}{N^{1/3}}\to\infty,\quad
\varepsilon_N:=\frac{\log(2+N)}{\lambda_N}
=o(N^{-1/3}\log(2+N)).
\tag{OC4}
\]
The row estimate follows from a positive patch square, translation/Cauchy for that square and all its translates, and the positive overlap count. It concerns the original infinite covariance. Finite free covariances are used through an absolute coefficient envelope, never an entrywise-to-Loewner shortcut.

For the rational mask \(\pi_i=t_i/(1+t_i)\), \(t_i=\alpha\rho_i/\lambda_N\), SO's exact random-inverse inequality and \(q^G\le C\alpha\) give
\[
0\le Q^B_{N,H}-q^G_{N,H}\le C_\rho\alpha^2\varepsilon_N
\qquad(0<\alpha\le1).
\tag{OC5}
\]
AL already proves this full-tail consequence. Its sharper Bernoulli cumulant calculation also proves, for the specific covariance-generated three-test trial, with \(d_N^{\rm mesh}:=\lambda_N/N^2\),
\[
\left|\alpha^{-3}\mathfrak G^B_{N,H}
-\frac{[-\kappa_4(X_{N,H},T(h),T(h),T(h))]^2}
       {6\|h\|_N^6}\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
                    +\frac{d_N^{\rm mesh}}{\alpha^2}\right).
\tag{OC6}
\]
The same statement holds for the original Gaussian magnetic source normalized by \(\Gamma_{\lfloor N\rfloor}\), since its ratio to AL's infinite-state Gaussian standard deviation is bounded above and below uniformly and all scores are quadratic in the target. This changes constants; it does not identify the two denominators.

Thus the earlier selected-scale restriction in SO27–SO34 is closed. One actual all-real schedule is \(\alpha_N=N^{-1/6}\sqrt{\log(2+N)}\), with error \(O(N^{-1/6}\sqrt{\log(2+N)})\). This is an adopted peer result, not a new theorem of this note. The source remains \(w_N(x)=\exp(-|x|^2/(2N^2))\); the outer free-volume limit is taken first at fixed real \(N\). There is no claim about arbitrary fixed limiting smooth profiles or complete nonlinear posterior convergence.

## 2. A dimension-free cycle-operator estimate

Let \((I,\mu)\) be a finite positive weighted set and let \(k(x,y)=k(y,x)\ge0\) satisfy
\[
\sup_x\sum_y\mu_y k(x,y)\le R<\infty.
\tag{OC7}
\]
Its integral operator \(K\) on \(L^2(\mu)\) has norm at most \(R\). Positive semidefiniteness is not needed in this section. The diagonal is included. The proof also applies to measurable kernels by finite truncation whenever the displayed integrals and bounds hold, but only finite kernels are required for the actual-lattice applications.

We use the weighted Schur fact: let \(L(x,y)\ge0\), and let weights \(p,q\ge0\) satisfy the additional support condition that \(L(x,y)=0\) whenever \(p(x)=0\) or \(q(y)=0\). If
\[
\int L(x,y)q(y)\,d\nu(y)\le A p(x),\qquad
\int L(x,y)p(x)\,d\mu(x)\le B q(y),
\]
then \(\|L\|_{L^2(\nu)\to L^2(\mu)}\le\sqrt{AB}\). Cauchy–Schwarz proves this on the sets where the weights are positive. Zero-weight rows and columns vanish by the separate support condition and are omitted; the two displayed inequalities alone do not control the block where both weights vanish.

### 2.1 A four-point one-to-three operator

Put
\[
M(x;y_1,y_2,y_3)
=\min\{k(x,y_1)k(y_2,y_3),\
       k(x,y_2)k(y_1,y_3),\
       k(x,y_3)k(y_1,y_2)\},
\]
and \(q(\mathbf y)=\min\{k(y_1,y_2),k(y_1,y_3),k(y_2,y_3)\}\), \(p(x)=1\). If \(q(\mathbf y)=0\), one of the three products defining \(M\) is zero for every \(x\), so that entire column vanishes. Thus the Schur support condition holds. From OC7,
\[
\int M(x;\mathbf y)\,d\mu(x)\le Rq(\mathbf y).
\]
Also \(M\le k(x,y_1)k(y_2,y_3)\) and \(q\le k(y_1,y_2)\), whence
\[
\int M(x;\mathbf y)q(\mathbf y)\,d\mu^3(\mathbf y)
\le\int k(x,y_1)k(y_1,y_2)k(y_2,y_3)\,d\mu^3
\le R^3.
\]
Consequently
\[
\boxed{\|M\|_{L^2(\mu^3)\to L^2(\mu)}\le R^2.}
\tag{OC8}
\]
This estimate is for arbitrary signed input tensors by applying the positive majorant to their absolute value. It is not a Hilbert–Schmidt estimate.

### 2.2 Every six-cycle is bounded on a three-to-three split

For a labelled six-cycle \(\mathcal C\), divide its labels into \(\mathbf x=(x_1,x_2,x_3)\) and \(\mathbf y=(y_1,y_2,y_3)\), and define
\[
L_{\mathcal C}(\mathbf x,\mathbf y)
=\prod_{uv\in E(\mathcal C)} k(u,v)^{1/2}.
\]
There are exactly three types according to the number of edges crossing this division: two, four, or six. Permutations inside each triple act unitarily, so representatives suffice.

**Six crossing edges.** Take the alternating cycle
\(x_1y_1x_2y_2x_3y_3x_1\).
For each \(y_j\), Cauchy–Schwarz bounds the integral of its two square-root factors by \(R\). Hence both unweighted row and column integrals of \(L_{\mathcal C}\) are at most \(R^3\).

**Four crossing edges.** Take
\(x_1x_2y_1x_3y_2y_3x_1\), and weights
\(p(\mathbf x)=\sqrt{k(x_1,x_2)}\),
\(q(\mathbf y)=\sqrt{k(y_2,y_3)}\).
Integrating \(y_1\) gives at most \(R\). The other integral in the weighted row is
\[
\int k(y_2,y_3)\sqrt{k(x_3,y_2)k(x_1,y_3)}
\,d\mu(y_2)d\mu(y_3)\le R^2.
\]
Indeed this is \(\langle \sqrt{k(x_3,\cdot)},K\sqrt{k(x_1,\cdot)}\rangle\), each vector has squared norm at most \(R\), and \(\|K\|\le R\). The row bound is \(R^3p(\mathbf x)\); interchanging the triples gives the column bound \(R^3q(\mathbf y)\).

**Two crossing edges.** Take
\(x_1x_2x_3y_1y_2y_3x_1\), and weights
\[
p(\mathbf x)=\sqrt{k(x_1,x_2)k(x_2,x_3)},\quad
q(\mathbf y)=\sqrt{k(y_1,y_2)k(y_2,y_3)}.
\]
After integrating \(y_2\), the weighted row divided by \(p(\mathbf x)\) equals
\[
\left\langle \sqrt{k(x_3,\cdot)},K^2
                    \sqrt{k(x_1,\cdot)}\right\rangle\le R^3.
\]
The column has the same bound. This is exactly the case with only two cross lines; it is not discarded or replaced by three cross covariances.

In the two- and four-crossing cases, every internal factor appearing in \(p\) or \(q\) also appears in \(L_{\mathcal C}\), so zero-weight rows or columns vanish directly. The six-crossing case uses strictly positive constant weights. Weighted Schur in each case therefore proves
\[
\boxed{\|L_{\mathcal C}\|_{L^2(\mu^3)\to L^2(\mu^3)}
\le R^3\quad\text{for every labelled six-cycle}.}
\tag{OC9}
\]
No dimension, distance exponent or small-diagonal volume bound enters OC8–OC9.

## 3. Application to the actual finite Ising cumulants

For a finite zero-field ferromagnetic pair Ising law, allow repeated formal labels. The finite current inequalities give
\[
|U_4(1,2,3,4)|=-U_4(1,2,3,4)
\le2\min_{\rm pairings}G_{ij}G_{kl}.
\tag{OC10}
\]
The finite recursion used below is
\(0\le S_{1\cdots n}-G_{12}S_{3\cdots n}
\le\sum_{j\ge3}G_{1j}S_{\widehat{1j}}\).
Both are valid with repeated labels by attaching a distinct leaf to each label: conditional on the parent, the leaf has mean \(\tanh L\) times that parent; every homogeneous term acquires the same factor. Zero couplings follow by continuity. This is the finite mechanism in own contact-removal §1 and peer NK, not the withdrawn higher-cumulant spectator estimate.

For completeness, NK's sixth-cumulant inequality can be reconstructed in two steps. For a fixed label edge \(e\), let \(W^{\neg e}\) be the sum of the twelve perfect-matching products avoiding it. Taking \(e=12\), the cumulant expansion rearranges as
\[
U_6=D-A_1-A_2-C+2W^{\neg12},
\]
where \(0\le D\le A_1\), and each of \(A_1,A_2,C\) lies between zero and \(W^{\neg12}\) by the displayed recursion. Thus \(|U_6|\le2\min_eW^{\neg e}\). For arbitrary nonnegative weights on the fifteen matchings, put \(t=\min_e\max_{M:e\notin M}w_M\); then \(\min_eW^{\neg e}\le12t\). Every pairwise edge-intersecting family of six-label matchings has a common edge: two distinct members sharing \(12\), with complementary matchings \(34,56\) and \(35,46\), cannot both be met by a matching avoiding \(12\). Therefore the matchings of weight at least \(t\) contain two edge-disjoint members. Their union is a six-cycle, giving
\[
|U_6|^2\le576\sum_{\mathcal C\ {\rm a\ six\mbox{-}cycle}}
                         \prod_{ij\in E(\mathcal C)}G_{ij}.
\tag{OC11}
\]
There are sixty unoriented labelled six-cycles. No sign of \(U_6\) is used.

The inequalities are homogeneous in each labelled spin, so they apply to the density fields \(s_i\sigma_i\) with \(s_i\ge0\), with covariance kernel \(k(i,j)=s_iG_{ij}s_j\). Let \(u_4,u_6\) be their cumulant kernels, and form the split operators \(U_{1,3},U_{2,2},U_{3,3}\) using the measure \(\mu\). OC8–OC11 give
\[
\boxed{
\|U_{1,3}\|\le2R^2,\qquad
\|U_{2,2}\|\le2\|K\|^2\le2R^2,\qquad
\|U_{3,3}\|\le1440R^3.}
\tag{OC12}
\]
For \(U_{2,2}\), OC10 is at most the sum of the two cross-pair products, whose signed-tensor operator norm is at most \(2\|K\|^2\). For \(U_{3,3}\), OC11 implies \(|u_6|\le24\sum_{\mathcal C}L_{\mathcal C}\); apply OC9 and sum the sixty terms. Constants are deliberately non-sharp.

In the actual plane calibration use
\[
\mathscr H_N=\ell^2(I_N,N^{-2}\rho),\quad
s_i=N/\sqrt{\lambda_N},\quad
T_{N,H}(g)=b_N\sum_i\rho_i g_i\sigma_{(0,i)}.
\tag{OC13}
\]
Thus
\[
k_{N,H}(i,j)=\frac{N^2}{\lambda_N}G_H((0,i),(0,j)),
\quad
u_{4,N,H}=\frac{N^4}{\lambda_N^2}U_{4,H},\quad
u_{6,N,H}=\frac{N^6}{\lambda_N^3}U_{6,H}.
\tag{OC14}
\]
All labels, including exact repetitions, are present. SO's plane row bound gives OC7 with one constant \(R_\rho\ge1\), uniformly over every sufficiently large real \(N\) and every containing free box \(H\). The actual covariance operator \(C_{N,H}\) is positive and has norm at most one. Hence OC12 holds uniformly; in particular \(\|U_{2,2}\|\le2\).

This is an operator-norm result on the complete finite tensor spaces. It does not prove uniformly bounded Hilbert–Schmidt norms, small mass near geometric diagonals, a limit of the operators, or a trace field. Those are separate tasks in the conditional peer SC theorem.

There is also a conditional continuous consequence with a precise scope: if an already identified same-law trace has full fourth and sixth cumulant densities satisfying OC10–OC11 almost everywhere and its nonnegative covariance kernel has finite absolute row bound, the same weighted Schur proof constructs the three bounded cumulant operators. A local power bound \(|x-y|^{-p}\) on a bounded two-dimensional window supplies that row bound for every \(0<p<2\). This removes a Hilbert–Schmidt restriction from the operator construction itself; it supplies none of the separate actual-law, density-identification, microscopic quadrature or strong-kernel-limit premises.

## 4. The entire microscopic Gaussian cubic variational problem

Let \(X=X_{N,H}\) be any centered odd target with \(E_HX^2\le V_*\), independent of the added noise. The intended original source is
\[
X_{N,H}=\Gamma_{\lfloor N\rfloor}^{-1}
\sum_{x\in H}e^{-|x|^2/(2N^2)}\sigma_x,
\tag{OC15}
\]
for which \(V_*<\infty\) is the retained actual Gaussian/block comparison. A signed linear target is also allowed if its variance has the stated bound.

Let \(W_N\) be isonormal over \(\mathscr H_N\), independent of all spins, and set
\[
A_\alpha(g)=\alpha T_{N,H}(g)+\sqrt\alpha W_N(g),\quad
V_\alpha=\alpha I+\alpha^2C,\quad B_\alpha=I+\alpha C.
\tag{OC16}
\]
This is exactly the actual diagonal precision experiment of WT, multiplied by \(\alpha\). Its primitive rates are \(\rho_i/\lambda_N\); the likelihood adds fields and leaves the original couplings. Every observed microscopic coordinate is included.

Use the ordered-product norm on \(\mathscr H_{N,3}=\operatorname{Sym}^3\mathscr H_N\). Define
\[
\mathcal F_\alpha(g,h)
=A_\alpha(g)+\frac16:A_\alpha^{\otimes3}:_{V_\alpha}(h).
\tag{OC17}
\]
Normal ordering subtracts all three complete-covariance contractions. In finite dimension the feature image is exactly the full odd polynomial space of degrees at most three in all Gaussian record coordinates. Repeated coordinate labels are included; Gaussian observations do not obey \(\sigma_i^2=1\).

The exact CG algebra, here within the finite actual law, gives
\[
\Gamma_\alpha=\mathcal F_\alpha^*\mathcal F_\alpha
=\begin{pmatrix}V_\alpha&K_\alpha\\K_\alpha^*&D_\alpha\end{pmatrix},
\quad K_\alpha=\frac{\alpha^4}{6}U_{1,3},
\]
\[
D_\alpha=\frac16V_\alpha^{\otimes3}
+\frac{\alpha^4}{4}\mathsf S_3(V_\alpha\otimes U_{2,2})\mathsf S_3
+\frac{\alpha^6}{36}U_{3,3}.
\tag{OC18}
\]
The factors are six fully crossing pairings, nine cross covariance/fourth-cumulant terms and one sixth cumulant, divided by \(36\). The operators are restricted to the symmetric space where appropriate. The terms need not be positive separately.

Conditioning on the independent noise cancels the second-spin-moment terms in the full normal ordering:
\[
E[\mathcal F_\alpha(g,h)\mid W_N]
=\sqrt\alpha W_N(g)+\frac{\alpha^{3/2}}6I_3(h).
\]
The first and third Gaussian chaoses are orthogonal and \(E I_3(h)^2=6\|h\|^2\). Therefore
\[
\boxed{\Gamma_\alpha\succeq
M_\alpha:=\operatorname{diag}(\alpha I,\alpha^3I/6).}
\tag{OC19}
\]
This lower bound is the credited CG mechanism. OC12 now supplies a uniform upper bound in the same metric:
\[
\|M_\alpha^{-1/2}\Gamma_\alpha M_\alpha^{-1/2}-I\|
\le C_\rho\alpha,\qquad 0<\alpha\le1.
\tag{OC20}
\]
Indeed the diagonal linear block is \(I+\alpha C\); the normalized cross block is \(\alpha^2U_{1,3}/\sqrt6\); the normalized cubic block is
\[
B_\alpha^{\otimes3}
+\frac{3\alpha^2}{2}\mathsf S_3(B_\alpha\otimes U_{2,2})\mathsf S_3
+\frac{\alpha^3}{6}U_{3,3}.
\]
OC12 and \(\|C\|\le1\) bound their deviations as stated. This is uniform in dimension and scale, despite possible microscopic tensor concentration.

Define the actual source vector and tensor by
\[
\langle v,g\rangle=E_H[XT(g)],\quad
\langle d,h\rangle=\kappa_{4,H}(X,T^{\otimes3})(h).
\tag{OC21}
\]
In coordinates \(d(i,j,k)=(N/\sqrt{\lambda_N})^3
\kappa_{4,H}(X,\sigma_i,\sigma_j,\sigma_k)\). Their full feature source is exactly
\[
\mathcal F_\alpha^*X=(\alpha v,\alpha^3d/6).
\tag{OC22}
\]
The original target can be correlated with every spin; independence is needed only for the added Gaussian noise. Gaussian mixed cumulants vanish.

Covariance Cauchy–Schwarz gives \(\|v\|\le\sqrt{V_*}\). The tensor also has a uniform bound:
\[
\|d\|\le C_\rho\sqrt{V_*}.
\tag{OC23}
\]
For example take \(\alpha=1\) in OC18. The cubic feature map has squared norm at most
\[
\frac{2^3}{6}+\frac{2\cdot2}{4}+
\frac{1440R_\rho^3}{36}
=\frac73+40R_\rho^3.
\]
Since its adjoint applied to \(X\) is \(d/6\), Cauchy–Schwarz proves OC23. No bounded pointwise source profile or Hilbert–Schmidt cumulant norm is needed for this step.

Let \(Q^G_1(\alpha)\) and \(Q^G_3(\alpha)\) denote the complete Gaussian linear and degree-at-most-three explained variances. Put
\[
S_\alpha=D_\alpha-K_\alpha^*V_\alpha^{-1}K_\alpha,\quad
\widehat S_\alpha=6\alpha^{-3}S_\alpha,\quad
e_\alpha=d-\alpha U_{1,3}^*B_\alpha^{-1}v.
\]
Block elimination gives
\[
\boxed{Q^G_3(\alpha)-Q^G_1(\alpha)
=\frac{\alpha^3}{6}
\langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle.}
\tag{OC24}
\]
Moreover
\[
\widehat S_\alpha=
B_\alpha^{\otimes3}
+\frac{3\alpha^2}{2}\mathsf S_3(B_\alpha\otimes U_{2,2})\mathsf S_3
+\frac{\alpha^3}{6}U_{3,3}
-\frac{\alpha^4}{6}U_{1,3}^*B_\alpha^{-1}U_{1,3},
\quad \widehat S_\alpha\succeq I.
\]
Thus \(\|\widehat S_\alpha-I\|\le C_\rho\alpha\),
\(\|\widehat S_\alpha^{-1}\|\le1\), and
\(\|e_\alpha-d\|\le C_\rho\sqrt{V_*}\alpha\). Together with OC23,
\[
\boxed{\left|
\alpha^{-3}\{Q^G_{3,N,H}(\alpha)-Q^G_{1,N,H}(\alpha)\}
-\frac16\|d_{N,H}\|_{\mathscr H_{N,3}}^2
\right|\le C_\rho V_*\alpha.}
\tag{OC25}
\]

OC25 is a uniform theorem for every sufficiently large real \(N\), every containing free box, and every \(0<\alpha\le1\). It does not require the susceptibility refinement; the row normalization itself suffices. At fixed \(N\), the finite set of observations, Gaussian source's absolutely summable coefficients and free-volume moment limits pass every source, Gram and inverse to the prescribed infinite free state. Consequently any deterministic \(\alpha_N\to0\) gives
\[
\alpha_N^{-3}(Q^G_{3,N}-Q^G_{1,N})
-\frac16\|d_N\|_{\mathscr H_{N,3}}^2\longrightarrow0
\quad\text{through all real }N\to\infty.
\tag{OC26}
\]
The right-hand coefficient can itself oscillate; no limit for it has been proved. This is not a simultaneous statement for a fixed limiting continuum law, nor a comparison with the complete sparse-mask cubic optimum.

The signed posterior-response identity retains a useful lower certificate. With the original WT primitive fields \(Y(s)\), rates \(r_i=\rho_i/\lambda_N\), and full posterior \(m_\alpha\),
\[
\begin{split}
\int_0^\alpha\left\{
E\sum_i r_i\operatorname{Cov}_{Y(s)}(X,\sigma_i)^2
-\|(I+sC)^{-1}v\|^2\right\}\,ds
&=E|m_\alpha-\ell_\alpha|^2\\
&\ge\frac{\alpha^3}{6}\|d\|^2-C_\rho V_*\alpha^4.
\end{split}
\tag{OC27}
\]
The original couplings and signed integrand are retained. There is no pointwise sign or equality with the full cubic gain.

## 5. Every covariance-pruned mask has a stable complete normal-ordered Gram

Apply CR's rule to the independent original mask. Its deterministic majorant is the infinite critical covariance. Keep
\[
T(B)=\{i\in B:\sum_{j\in B,\ j\ne i}G_\infty((0,i-j))\le q\},
\qquad 0<q<1.
\]
On every mask, and for every containing free box, the actual retained covariance satisfies
\[
G_T(i,i)=1,\quad G_T(i,j)\ge0,\quad
\sum_{j\in T,\ j\ne i}G_T(i,j)\le q,\quad
(1-q)I\preceq G_T\preceq(1+q)I.
\tag{OC28}
\]
The last inequalities follow directly from the symmetric row bound; no effective pair Hamiltonian for the retained marginal is assumed.

For each unordered three-element subset \(S\subset T\), use
\[
\zeta_{ijk}=\sigma_i\sigma_j\sigma_k
-G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i.
\]
Let \(\Gamma_T^{\rm ord}\) be the complete Gram of every \(\sigma_i\) and every \(\zeta_S\), using the ordinary Euclidean coefficient norm for unordered triples. Applying OC12 with counting measure, \(k=G_T\), and \(R=1+q\), and restricting the ordered tensor operators to distinct symmetric triples gives uniform bounds on its cross and cubic blocks:
\[
\|K_T^{\rm ord}\|\le2(1+q)^2,\qquad
\|H_T^{\rm ord}\|\le1464(1+q)^3.
\tag{OC29}
\]
The stated constants are safe loose bounds: mapping an unordered coefficient \(b_S\) to the ordered symmetric array \(h_{ijk}=b_{\{i,j,k\}}/6\) has squared norm \(\sum_S b_S^2/6\). No missing factor of six can enlarge these constants. The exact ordered cubic covariance is the sum of six cross pairings, nine \(G U_4\) terms and \(U_6\), including repetitions between the two triples.

The credited finite TC theorem applies on the original nearest-neighbor graph, to this arbitrary observed subset. It gives the complete cubic Schur complement
\[
H_T^{\rm ord}-(K_T^{\rm ord})^TG_T^{-1}K_T^{\rm ord}
\succeq c_3 I,\qquad c_3=2^{-21}e^{-108\beta_c}>0.
\tag{OC30}
\]
Its proof uses conditional components of size at most three, uniform density relative to Walsh spins, and an independent block cover. In particular it applies despite the retained marginal not having a pair-only Hamiltonian. Normal ordering changes the cubic generators only by linear terms and preserves this Schur complement.

For any full residual \(r=(r_1,r_3)\), exact block elimination now gives
\[
r^T(\Gamma_T^{\rm ord})^{-1}r
\le (1-q)^{-1}\|r_1\|^2+
c_3^{-1}\left\|r_3-(K_T^{\rm ord})^TG_T^{-1}r_1\right\|^2
\le C_{q,\beta_c}(\|r_1\|^2+\|r_3\|^2).
\]
Hence
\[
\boxed{c_{q,\beta_c}I\preceq\Gamma_T^{\rm ord}
\preceq C_{q,\beta_c}I
\quad\text{on every retained mask}.}
\tag{OC31}
\]
Empty linear or cubic spaces use the zero-dimensional convention. This improves an exceptional-mask inverse bound to deterministic inverse control after CR pruning, without (P) or (R).

Here return to a spin-linear target \(X=\sum_x w_x\sigma_x\), with \(X_{\rm abs}=\sum_x|w_x|\sigma_x\); the next credited inequality is not asserted for an arbitrary odd \(L^2\) target. The displayed convergence applies to the original positive source OC15, for which \(X_{\rm abs}=X\) and its variance is uniformly bounded. A general signed family additionally needs \(\varepsilon_N\operatorname{Var}(X_{\rm abs})\to0\). At small fixed covariance-adapted intensity, the same retained experiment has the actual loss
\[
E|E[X\mid B,\sigma_B]-E[X\mid B,\sigma_T]|^2
\le C_\rho\alpha^2\varepsilon_N\operatorname{Var}(X_{\rm abs})\to0.
\tag{OC32}
\]
All fixed original-weight record moments survive as in CR. OC31 does not turn OC32 into a bound for the loss of a complete fixed-degree optimum. Such a transfer still needs normal-equation residual estimates for the full degree-three source and every overlap pattern. It also does not imply uniform coercivity in raw, unnormal-ordered coordinates: the triangular change of coordinates can have an unbounded norm as the observed set grows.

## 6. Failure record: a positive complete cubic coefficient with a Gaussian target limit

The following finite ferromagnetic family tests exactly what OC25 does and does not detect. Fix \(r=\tanh J\in(0,1)\), and take \(n\) independent three-leaf stars. In star \(a\), write its center as \(s_a\) and its three leaves as \(t_{a1},t_{a2},t_{a3}\); each edge has the same fixed coupling \(J\). These graphs have bounded degree and can be embedded as disjoint nearest-neighbor stars in \(\mathbb Z^3\), but they are not the full critical lattice state.

Let
\[
X_n=n^{-1/2}\sum_{a=1}^n s_a,\qquad
L=1+2r^2,\qquad T(g)=L^{-1/2}\sum_{a,j}g_{aj}t_{aj}
\]
on the counting-measure coefficient space. The observed covariance has block diagonal entries \(1/L\), off-diagonal entries \(r^2/L\) inside each star, and zero entries between stars. Every row sums to one, so \(C\succeq0\), \(\|C\|=1\), and OC7 holds with \(R=1\). Equivalently use the probability measure \(\mu_{aj}=1/(3n)\) and density \(\sqrt{3n/L}\,t_{aj}\); this is an isometric rewriting, so the tensor norms and variational energies below are unchanged.

The centers are independent fair spins. Therefore
\[
EX_n^2=1,\qquad -\kappa_4(X_n)=2/n,\qquad
X_n\Rightarrow N(0,1),
\tag{OC33}
\]
and all fixed scalar moments converge to the Gaussian moments by independence and moment partitions.

For the three different leaves in one star,
\[
E[s_at_{a1}]=r,\quad E[t_{a1}t_{a2}]=r^2,\quad
E[s_at_{a1}t_{a2}t_{a3}]=r^3.
\]
The three pairings thus give
\[
\kappa_4(s_a,t_{a1},t_{a2},t_{a3})=-2r^3.
\]
Consequently the actual source tensor \(d_n\), restricted to ordered triples of three distinct observed sites, has nonzero entries only for permutations of the three leaves of a common star, each equal to \(-2r^3/(\sqrt n L^{3/2})\). Thus
\[
\boxed{\|d_n^{\rm distinct}\|^2
=n\cdot6\cdot\frac{4r^6}{nL^3}
=\frac{24r^6}{L^3}>0.}
\tag{OC34}
\]
This is genuine distinct-label mass. Deleting repeated coordinate labels does not remove it.

OC25 applies with constants independent of \(n\), so
\[
\alpha^{-3}(Q^G_{3,n}-Q^G_{1,n})
\ge\frac{4r^6}{L^3}-C\alpha.
\tag{OC35}
\]
For a sufficiently small fixed \(\alpha\), there is a positive degree-three improvement uniform in \(n\), although OC33 gives a Gaussian target limit and a vanishing pure fourth deficit.

More explicitly, independence decomposes the normal-ordered cubic space according to which stars occur in a monomial. A cubic with two coordinates from one star and one from another is a centered quadratic in the first star times a centered linear variable in the second; a cubic using three stars is a product of three centered variables. Both are orthogonal to \(X_n\) and to each single-star odd degree-one/three space. Hence the complete optimal predictor is the normalized sum of the \(n\) identical single-star optimizers and its cubic improvement is exactly the single-star improvement. The full posterior residual has the same persistence. This explains the effect directly, without relying only on its small-\(\alpha\) expansion.

For every fixed list of profiles uniformly bounded in the probability-measure realization, the mixed rank-one amplitude is \(O(n^{-1})\). Each star contributes a coefficient product of size \(O(n^{-3/2})\), the target contributes \(n^{-1/2}\), and summing \(n\) stars gives that order. The full tensor instead uses kernels concentrated on same-star triples, whose pointwise values grow with \(n\). This concentration is the distinction.

For the actual original positive spin-linear magnetic source \(X\) and a nonnegative profile \(h\), the previous fixed-probe inequality remains valid:
\[
[-\kappa_4(X,T(h),T(h),T(h))]^4
\le[-\kappa_4(X)]\,[-\kappa_4(T(h))]^3,\qquad
-\kappa_4(T(h))\le2\|h\|^4.
\tag{OC36}
\]
A fixed positive macroscopic mixed amplitude therefore still forces the original magnetic deficit. OC34 shows why one cannot replace that input by positivity of the entire tensor norm using only the finite row and Gram bounds proved here. The example is not a counterexample to the target, to OC1, or to a future critical-lattice theorem excluding microscopic tensor concentration.

## 7. What is advanced and what remains

The new results are OC8–OC12, the uniform complete Gaussian cubic estimate OC20/OC25–OC27, the every-retained-mask normal-ordered inverse OC31, and the precise distinct-label obstruction OC33–OC35. The peer AL all-real and simultaneous three-test comparison, CR pruning, finite NK six-cycle bound, CG normal-ordering mechanism and TC highest-degree coercivity remain separately credited.

The resulting research questions are concrete. A full sparse-to-Gaussian cubic comparison now has a deterministic retained inverse available, but still needs actual residual control for all microscopic overlap patterns. For the magnetic target, any complete-tensor certificate must either exclude the concentration illustrated above or extract a bounded, positive macroscopic probe. Neither step follows from invertibility or from a positive complete posterior gain. The original actual nonvanishing fourth amplitude, fixed pure-power normalization, full-real-mesh unique field law and special conformal covariance remain unresolved.

## 8. Exact finite calibration and source-depth record

The new [checker](../check/observation_critical_transfer.py) and its [recorded result](../check/observation-critical-transfer-result.json) use rational arithmetic throughout. Four weighted three-site kernels test both Schur inequalities in OC8 and all two/four/six-crossing representatives in OC9. They include a diagonal kernel, zero entries and a kernel that is not positive semidefinite, since the cycle bound does not assume covariance positivity.

On three finite Ising graphs and three rational Gaussian strengths, every microscopic linear and symmetric cubic feature is expanded directly as a polynomial in the spin signs and independent Gaussian noises. Exact spin summation and exact Gaussian moments are compared with every block of OC18 and the source OC22. The lower Gram and Schur bounds are checked by rational elimination, with the repeated-coordinate multiplicity in the third-chaos metric retained. The complete projection and block-Schur gain are independently computed and compared. Four independent-star sizes check the unchanged distinct-label tensor mass while the target fourth deficit decreases.

The run passes **2,177 exact assertions: four weighted kernels, nine complete Gaussian Gram records, and four star sizes**. It is a finite normalization and algebra calibration, not a critical amplitude test. The first empty-edge graph implementation inadvertently used an integer empty-product identity and then Python floating division. Giving that product the explicit \(\operatorname{Fraction}(1)\) identity restored exact rational arithmetic; no mathematical formula or manuscript conclusion changed.

The branch source record contains sixteen fixed and byte-verified peer files. Twelve required main/review files were read completely: AL and review, CR and review, the two original susceptibility notes, NK and review, CG and review, TC and review. SC's §§1–7 and publication/scope were read only to delimit its separate conditional theorem; its review and the two bounded-Lipschitz pruning files were fetched but not adopted. All six own entry/problem/SO/WT main-review objects were read in full. The primary readings are the exact limited sections stated above, not a newly claimed full-paper audit. Exact bytes, SHA256 and Git blobs are retained for root integration. Non-author review of the present mathematical object remains pending.

