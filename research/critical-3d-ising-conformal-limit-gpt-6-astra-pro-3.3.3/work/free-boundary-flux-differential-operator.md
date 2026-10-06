# The finite differential operator for free-boundary flux

Written 2026-10-06. This note retains the boundary profile in the Lebowitz derivative calculation of [three-dimensional-flux-input-budget.md](three-dimensional-flux-input-budget.md). It gives the exact finite matrix identity, including its signed fourth-cumulant remainder, and checks what positive weighted operator bounds can establish. Optimizing such a weight does not improve the \(R^2\) scale of the Coulomb majorant. For the actual critical free cube, the estimates established below leave its relevant Perron eigenvalue between \(cR\) and \(CR^2\). No new quantitative flux decay follows from these calculations.

## 1. Finite model, boundary vector, and occurrence convention

Let \(S\subset\mathbb Z^3\) be finite, retain all nearest-neighbor edges with both endpoints in \(S\), and use the zero-field free Ising law

\[
\langle F\rangle_\beta^S
=
\frac{\sum_{\sigma\in\{-1,1\}^S}
F(\sigma)\exp\!\left(\beta\sum_{\{x,y\}\in E(S)}\sigma_x\sigma_y\right)}
{\sum_{\sigma\in\{-1,1\}^S}
\exp\!\left(\beta\sum_{\{x,y\}\in E(S)}\sigma_x\sigma_y\right)}.
\tag{1}
\]

Throughout the finite calculation \(0<\beta<\infty\). Define

\[
C_\beta(a,b)=\langle\sigma_a\sigma_b\rangle_\beta^S,\qquad
A_S(x,y)=\mathbf1_{\{x,y\}\in E(S)},\qquad
d_S(u)=|\{v\notin S:v\sim u\}|,
\]

\[
t_\beta=\tanh\beta,\qquad
\psi_\beta=C_\beta d_S,\qquad
\varphi_\beta=t_\beta\psi_\beta.
\tag{2}
\]

Thus \(\varphi_\beta(a)\) is exactly the cut flux with the \(t_\beta\)-prefactor. The vector \(d_S\) and adjacency matrix \(A_S\) do not depend on \(\beta\). Matrix products sum over vertices in \(S\); the adjacency matrix counts both orientations of every undirected internal edge.

The correlation matrix is symmetric, has diagonal one, and is entrywise nonnegative. It is positive definite because the finite spin law has full support and \(\langle(\sum_a v_a\sigma_a)^2\rangle_\beta^S>0\) for every nonzero real vector \(v\). No symmetry of \(C_\beta A_S\) is assumed. Every finite connected component of \(S\) has an outside neighbor, so \(\psi_\beta(a)>0\) and \(\varphi_\beta(a)>0\) for all \(a\in S\).

For four marked occurrences, define

\[
U_{4,\beta}(a,b,x,y)
=
\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle_\beta^S
-C_\beta(a,b)C_\beta(x,y)
-C_\beta(a,x)C_\beta(b,y)
-C_\beta(a,y)C_\beta(b,x).
\tag{3}
\]

Occurrences are retained in all three pairings even when physical labels coincide. In particular,

\[
U_{4,\beta}(a,a,x,y)=-2C_\beta(a,x)C_\beta(a,y),\qquad
U_{4,\beta}(a,b,a,b)=-2C_\beta(a,b)^2,
\]

\[
U_{4,\beta}(a,a,a,a)=-2.
\tag{4}
\]

The zero-field Lebowitz inequality gives \(U_{4,\beta}\le0\), with this occurrence convention. It is also the zero-field three-port case of the already proved Theorem 2 in [exact-singleton-product-transport.md](exact-singleton-product-transport.md). At zero field its left covariance is the four-occurrence moment and its right side is exactly the three pairings in (3), including collisions.

Define the matrix

\[
\mathcal R_\beta(a,b)
=-\sum_{\{x,y\}\in E(S)}
U_{4,\beta}(a,b,x,y).
\tag{5}
\]

It is symmetric and entrywise nonnegative. Only that entrywise sign is used below. No positive-semidefinite assertion about \(\mathcal R_\beta\) is needed or made in this note.

## 2. Exact derivative and positive comparison evolution

**Proposition 1.** In the finite model (1),

\[
\boxed{\quad
C_\beta'=C_\beta A_SC_\beta-\mathcal R_\beta,
\qquad
\varphi_\beta'
=\frac{t_\beta'}{t_\beta}\varphi_\beta
+C_\beta A_S\varphi_\beta
-t_\beta\mathcal R_\beta d_S.
\quad}
\tag{6}
\]

Equivalently,

\[
\psi_\beta'=T_\beta\psi_\beta-\mathcal R_\beta d_S,
\qquad T_\beta=C_\beta A_S.
\tag{7}
\]

**Proof.** Differentiating the finite spin sum gives

\[
C_\beta'(a,b)
=\sum_{\{x,y\}\in E(S)}
\left[
\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle_\beta^S
-C_\beta(a,b)C_\beta(x,y)
\right].
\]

For each undirected edge, (3) rewrites the bracket as
\[
C_\beta(a,x)C_\beta(y,b)
+C_\beta(a,y)C_\beta(x,b)
+U_{4,\beta}(a,b,x,y).
\]
The two product terms are exactly its two oriented contributions to \(C_\beta A_SC_\beta\). Their sum has no additional factor two. Summing the last term yields \(-\mathcal R_\beta\), proving the first identity. Differentiate (2), use that \(d_S\) is constant, and substitute the first identity to obtain the others.

Consequently,

\[
\boxed{\quad
\varphi_\beta'(a)
\le\frac{t_\beta'}{t_\beta}\varphi_\beta(a)
+\sum_{\substack{x,y\in S\\x\sim y}}
C_\beta(a,x)\varphi_\beta(y).
\quad}
\tag{8}
\]

The last sum is oriented. There is no extra \(t_\beta\) in that term: it is already included in \(\varphi_\beta(y)\). The nonnegative vector discarded in (8) is exactly \(t_\beta\mathcal R_\beta d_S\). For a diagonal entry, \(C_\beta'(a,a)=0\), and (6) gives the useful collision check \(\mathcal R_\beta(a,a)=(C_\beta A_SC_\beta)(a,a)\).

For completeness, (7) has an exact finite evolution formula. Let \(\mathcal U(\beta,s)\) solve

\[
\partial_\beta\mathcal U(\beta,s)=T_\beta\mathcal U(\beta,s),
\qquad \mathcal U(s,s)=I.
\]

The time-ordered integral expansion has entrywise nonnegative terms because \(T_\beta\ge0\) entrywise. Hence \(\mathcal U(\beta,s)\ge0\) for \(\beta\ge s\), and variation of constants gives

\[
\boxed{\quad
\psi_\beta
=\mathcal U(\beta,\beta_0)\psi_{\beta_0}
-\int_{\beta_0}^{\beta}
\mathcal U(\beta,s)\mathcal R_s d_S\,ds.
\quad}
\tag{9}
\]

Every subtracted vector in (9) is entrywise nonnegative. This is a precise signed remainder, rather than an assumed operator order on individual deleted domains. Estimating its size is an additional problem.

## 3. What a choice of positive weight does

### 3.1 A fixed weight

Fix \(w(a)>0\), independent of \(\beta\), and write

\[
\|f\|_{\infty,w}=\max_{a\in S}\frac{|f(a)|}{w(a)},\qquad
\Lambda_\beta(w)=
\max_{a\in S}\frac{(T_\beta w)(a)}{w(a)}.
\tag{10}
\]

For a nonnegative matrix \(T_\beta\), \(\Lambda_\beta(w)\) is its induced norm on this weighted maximum space. At a vertex attaining \(\|\psi_\beta\|_{\infty,w}\), the inequality in (7) gives the corresponding upper Dini derivative bound. Grönwall therefore yields

\[
\|\psi_\beta\|_{\infty,w}
\le
\exp\!\left(\int_{\beta_0}^{\beta}\Lambda_s(w)\,ds\right)
\|\psi_{\beta_0}\|_{\infty,w},
\]

\[
\boxed{\quad
\varphi_\beta(a)
\le
\frac{t_\beta}{t_{\beta_0}}\,
w(a)\|\varphi_{\beta_0}\|_{\infty,w}
\exp\!\left(\int_{\beta_0}^{\beta}\Lambda_s(w)\,ds\right).
\quad}
\tag{11}
\]

Both the initial weighted norm and the final factor \(w(a)\) must be retained. A constant weight controls the maximum of the entire boundary profile. It does not preserve an exponentially small value of that profile at one interior root.

For a connected domain with at least two vertices, \(T_\beta\) is strictly positive: \(C_\beta(a,x)>0\) for all \(a,x\), and every vertex has an internal neighbor. The elementary Perron–Frobenius characterization gives

\[
\inf_{w>0}\Lambda_\beta(w)=\rho(T_\beta).
\tag{12}
\]

Indeed \(T_\beta w\le\Lambda_\beta(w)w\) implies \(\rho(T_\beta)\le\Lambda_\beta(w)\); its positive Perron eigenvector attains equality. This statement is pointwise in \(\beta\). It does not say that the minimizing eigenvector is independent of \(\beta\).

### 3.2 A weight depending on the parameter

If \(w_\beta(a)>0\) is differentiable, applying the same argument to \(\psi_\beta(a)/w_\beta(a)\) gives instead

\[
D^+\|\psi_\beta\|_{\infty,w_\beta}
\le
\max_a\left[
\frac{(T_\beta w_\beta)(a)}{w_\beta(a)}
-\partial_\beta\log w_\beta(a)
\right]\|\psi_\beta\|_{\infty,w_\beta}.
\tag{13}
\]

The derivative of the weight cannot be omitted. Taking \(w_\beta=\psi_\beta\) makes the norm identically one and uses the unknown profile as the weight itself. Substitution of (7) into the bracket then gives \((\mathcal R_\beta d_S)(a)/\psi_\beta(a)\). It supplies no independent control of the endpoint profile. Instantaneous Perron weights likewise require the second term in (13).

### 3.3 Keeping an interior root's small initial value

There is a simple necessary budget when the fixed weight is chosen to be \(w=\varphi_{\beta_0}\). Equation (11) becomes

\[
\varphi_{\beta_c}(a)
\le
\frac{t_c}{t_{\beta_0}}\varphi_{\beta_0}(a)
\exp\!\left(\int_{\beta_0}^{\beta_c}
\Lambda_s(\varphi_{\beta_0})\,ds\right).
\tag{14}
\]

Consider the root 0 of \(S=\Lambda_R\), with \(\beta_0\in[\beta_c/2,\beta_c)\), and put \(s_0=R/L(\beta_0)\ge1\). The already checked Duminil-Copin–Panis estimate (1.11), with its \(\beta\)-prefactor sharp length, gives \(\varphi_{\beta_0}(0)\le CRs_0e^{-cs_0}\). The critical finite-domain inequality \(\varphi_{\beta_c}(0)\ge1\) therefore forces

\[
\int_{\beta_0}^{\beta_c}
\Lambda_s(\varphi_{\beta_0})\,ds
\ge cs_0-\log(CRs_0).
\tag{15}
\]

In particular, when \(s_0/\log R\to\infty\), that integrated norm cannot be \(o(s_0)\). This is a check on this fixed-weight certificate, not a lower bound on the actual derivative or an obstruction at every possible choice of scales. It explains why using a small root profile as a weight cannot be combined with an unrelated unweighted susceptibility estimate without checking the resulting weighted norm.

## 4. Positive weights do not improve the Coulomb majorant's scale

Let \(S=\Lambda_R\), \(R\ge1\), and define the deterministic matrix

\[
K_R(a,x)=\frac{1}{1+|a-x|_\infty}.
\tag{16}
\]

The critical infrared bound and domain monotonicity give \(C_{\beta_c}^S\le C_{\mathrm{IR}}K_R\) entrywise, with a fixed constant \(C_{\mathrm{IR}}\). Uniformly for \(a\in\Lambda_R\),

\[
cR^2\le\sum_{x\in\Lambda_R}K_R(a,x)\le CR^2.
\tag{17}
\]

For the lower bound, every denominator is at most \(1+2R\), and there are order \(R^3\) vertices. For the upper bound, translate the cube into \(\Lambda_{2R}\) and sum the shells \(O(r^2)/(1+r)\).

Every vertex of the cube has internal degree between three and six. Therefore

\[
(K_RA_S\mathbf1)(a)
=\sum_xK_R(a,x)\deg_S(x)
\in[cR^2,CR^2].
\]

The minimum and maximum row sums bound the Perron eigenvalue, so

\[
\boxed{\quad
\rho(K_RA_S)\asymp R^2,\qquad
\inf_{w>0}\max_a\frac{(K_RA_Sw)(a)}{w(a)}
\asymp R^2.
\quad}
\tag{18}
\]

Multiplication by \(C_{\mathrm{IR}}\) changes only constants. Thus replacing the free correlation matrix by this critical Coulomb majorant and optimizing a positive weight does not reduce its global \(R^2\) operator scale. This statement is about the majorant matrix. The inequality \(C^S\le C_{\mathrm{IR}}K_R\) does not give a matching lower bound for the actual free-domain matrix, and (18) must not be reported as one.

## 5. The actual critical free-cube operator: a proved interval

For \(S=\Lambda_R\), let \(C=C_{\beta_c}^{\Lambda_R}\), \(A=A_S\), and \(T=CA\). The inputs presently used give

\[
\boxed{\quad
cR\le\rho(T)\le CR^2.
\quad}
\tag{19}
\]

**Upper bound.** Domain monotonicity and translation invariance give
\[
\sum_xC(a,x)\le\sum_{z\in\Lambda_{2R}}G(z)\le CR^2
\]
for every \(a\in\Lambda_R\). Hence
\[
\rho(T)\le\max_a(T\mathbf1)(a)
\le6\max_a\sum_xC(a,x)\le CR^2.
\tag{20}
\]

**Entrywise comparison with \(C\).** If \(x\sim y\) inside \(S\), the single-edge comparison gives \(C(x,y)\ge t_c\). GKS, including coincident labels, gives
\[
C(a,x)\ge C(a,y)C(y,x)\ge t_cC(a,y).
\]
Sum over the at least three internal neighbors \(x\) of \(y\):
\[
T(a,y)=\sum_{x\sim y}C(a,x)\ge3t_cC(a,y).
\]
Monotonicity of the Perron eigenvalue for nonnegative matrices implies
\[
\rho(T)\ge3t_c\rho(C).
\tag{21}
\]

**Lower bound on the averaged free susceptibility.** Take \(a\in\Lambda_{\lfloor R/2\rfloor}\) and \(1\le r\le\lfloor R/2\rfloor\). The translated cube \(S_{a,r}=a+\Lambda_r\) lies in \(S\). By the critical finite-domain criterion already proved in the preceding budget note,
\[
1\le\varphi_a(S_{a,r})
=t_c\sum_{u\in\partial S_{a,r}}
d_{S_{a,r}}(u)G^{S_{a,r}}(a,u).
\]
Since \(d_{S_{a,r}}(u)\le6\), domain monotonicity yields
\[
\sum_{|u-a|_\infty=r}C(a,u)
\ge\sum_{u\in\partial S_{a,r}}G^{S_{a,r}}(a,u)
\ge\frac{1}{6t_c}.
\tag{22}
\]

These spheres are disjoint as \(r\) varies. Thus every such inner root has \(\sum_uC(a,u)\ge cR\). The inner roots form a fixed positive fraction of the cube, and the Rayleigh quotient of the symmetric matrix \(C\) at the constant vector gives

\[
\rho(C)\ge
\frac{\mathbf1^{\mathsf T}C\mathbf1}{|S|}
\ge cR.
\tag{23}
\]

Combining (21) and (23) proves the lower bound in (19). Small integer radii are absorbed in the constants. No bulk pointwise lower bound has been transferred to a free cube in this argument; its free-domain lower estimate comes from the nested cut criterion itself.

The interval (19) leaves room for an actual free-domain improvement below \(R^2\). It supplies no such improvement. Even an improved instantaneous eigenvalue would have to be used with the initial profile and, for moving weights, the derivative term in (13).

## 6. Relation to the preceding budget and the remaining signed input

The preceding note retains
\[
\partial_\beta C_\beta(a,u)\le6B_{2R},
\qquad
\frac{\varphi_{\beta_c}(0)-\varphi_{\beta_0}(0)}R
\le C(\beta_c-\beta_0)(1+RB_{2R}),
\]
for \(S=\Lambda_R\), \(\beta_0\ge\beta_c/2\), and the critical bulk bubble \(B_{2R}\). Equations (6)–(9) identify the boundary-profile expression before that Cauchy–Schwarz bound. They do not create a new decay factor.

A proof of improved flux could control the actual free-domain propagation in (9), or retain sufficient information about its explicit subtraction \(\int\mathcal U(\beta,s)\mathcal R_s d_S\,ds\). The available entrywise signs alone do not quantify that subtraction. A free-boundary profile assumed as a weight is likewise an input, rather than a proof of that profile. No surface exponent or unverified free-halfspace comparison is used here.

## 7. Prior-work check, inputs, and collaboration

The frozen input budget is [three-dimensional-flux-input-budget.md](three-dimensional-flux-input-budget.md), SHA-256 8f00c9fefd4a12eb659f5bd42bf782ca7ea85d23b4e868913739be11daa9d651. Its finite criterion (9), native derivative estimate (14)–(15), and sharp-length convention (16)–(20) are used at that pin.

A targeted search of this unit's work files for the matrix product, Perron or Collatz formulations, and correlation-matrix terminology did not locate the particular boundary evolution and norm calculation written here. The earlier [paired-defect-contraction.md](paired-defect-contraction.md) was then reread, including its finite fixed-pair fourth-cumulant matrix, collision identities, averaged deletion representation, and scope. Those fixed-pair matrix statements predate this note. The present derivative identity is a reorganization of the existing finite cumulant formula; no new general correlation inequality or literature priority is claimed.

The Lebowitz input with repeated labels is the fully audited zero-field occurrence-list result cited after (4). The critical infrared bound used in (17) and (20) is the already checked [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (5.36)–(5.37), in its applicable dimension-three nearest-neighbor specialization. The subcritical estimate used only for the diagnostic (15) is [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1 and (1.11), including its proof in footnote 3. Those precise primary portions were read directly for the preceding budget and remain the inputs here.

The parent agent proposed retaining the cut profile in the Lebowitz sum. This author derived the finite matrix identity, checked every edge orientation and prefactor, and supplied the weighted-norm and nested-shell arguments. The parent requested that only the required entrywise remainder sign be used. The resulting discussion is a method audit and a finite reformulation, not a completed quantitative improvement. No mathematical checker, finite-graph enumeration, or numerical experiment was run, and earlier files and indexes were not edited.
