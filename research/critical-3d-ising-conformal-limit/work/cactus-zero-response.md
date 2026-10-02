# Cactus first-zero response

Written 2026-10-02. The quantitative first-zero covariance cone extends from trees to every finite ferromagnetic Ising model on a cactus graph: each block may be an edge or a simple cycle of arbitrary length. The proof first controls an endpoint correlation at imaginary fields on an open path, then closes the path, and finally joins blocks at one vertex. It applies to cactus subgraphs of the nearest-neighbor lattice with its actual pairwise interaction. It does not apply to lattice boxes with overlapping cycles, and does not establish a macroscopic normalization estimate. No novelty claim is made.

## Theorem

Consider a finite connected zero-field Ising model with finite positive couplings on its edges and free boundary. For a nonzero nonnegative source \(w\), set

\[
F(\theta)=\mathbb E e^{i\theta\cdot\sigma},\qquad
\rho=\rho_1(w),\qquad \theta=\rho w,\qquad
b_x=-\partial_xF(\theta)>0,\qquad
G_{xy}=\mathbb E\sigma_x\sigma_y,\quad Q=G^{-1}.
\tag{1}
\]

Here \(\rho_1\) is the first positive radial Lee–Yang zero. The [local response theorem](local-lee-yang-response.md#simple-zero) gives simplicity and the common derivative sign. Its proof applies edgewise to unequal positive couplings. The [source comparison](source-weight-zero-comparison.md#ordered-zero) gives \(0\leq\theta_x\leq\pi/2\). The covariance matrix is positive definite because every spin configuration has positive probability.

If the graph is a cactus, meaning that each of its blocks is an edge or a simple cycle, then

\[
\boxed{(Qb)_x\geq b_x\sin^2\theta_x\geq0\qquad\text{for every vertex }x.}
\tag{2}
\]

Equivalently, a connected cactus has no two simple cycles sharing more than one vertex. A single vertex is allowed. The [tree proof](first-zero-covariance-cone.md#tree-theorem) already establishes (2) when every block is an edge. The additional arguments below prove (2) for each cycle and show that it is preserved by joining graphs at a single vertex.

## Path correlation

Let \(P\) be an open path with endpoints \(l,r\), and put

\[
g=G^P_{lr}=\prod_{e\in P}\tanh J_e,\qquad
F_P(\zeta)=\mathbb E_P e^{i\zeta\cdot\sigma},\qquad
H_P(\zeta)=\mathbb E_P[\sigma_l\sigma_r e^{i\zeta\cdot\sigma}].
\tag{3}
\]

Both functions are real on real phase vectors. For a nonnegative phase vector \(\zeta\) strictly before its first radial zero,

\[
\boxed{\frac{H_P(\zeta)}{F_P(\zeta)}\leq g.}
\tag{4}
\]

“Strictly before” means \(F_P(s\zeta)>0\) for \(0\leq s\leq1\). The zero vector is included. At the first-zero boundary, continuity gives the undivided inequality \(H_P\leq gF_P\).

Use the unwrapped positive tree cavity phases from the [tree theorem](first-zero-covariance-cone.md#tree-theorem). In this region, every root phase \(V_x\) belongs to \([0,\pi/2)\), so every individual phase does also. With imaginary-field expectations normalized by \(F_P\), write

\[
u_x=-i\mathbb E_{P,\zeta}\sigma_x=\tan V_x\geq0.
\tag{5}
\]

The root amplitude in the cavity factorization is independent of the root's own phase, which proves the equality. Each \(V_x\), and hence \(u_x\) within this region, increases when a nonnegative phase increases.

Prove (4) by induction on path length. For a one-vertex path, the endpoint product is one and the assertion is equality. Remove endpoint \(l\), whose neighbor is \(n\), and set

\[
t=\tanh J_{ln},\qquad s=\tan\zeta_l,\qquad q=\arctan(ts)\in[0,\pi/2).
\]

Summing over \(\sigma_l\) adds phase \(q\) at \(n\). The resulting path \(P'\) has source \(\zeta'_n=\zeta_n+q\), with all other phases unchanged. It remains strictly before its first zero: its cavity phase at root \(r\) equals the original \(V_r<\pi/2\). The exact conditional mean of the removed spin is

\[
\mathbb E_{P,\zeta}[\sigma_l\mid\sigma_n]
=A\sigma_n+iB,\qquad
A=\frac{t(1+s^2)}{1+t^2s^2},\quad
B=\frac{(1-t^2)s}{1+t^2s^2}\geq0.
\tag{6}
\]

This is an algebraic conditional expectation under the normalized complex weight; its denominator is nonzero. Consequently, writing \(g'=G^{P'}_{nr}\),

\[
\mathbb E_{P,\zeta}\sigma_l\sigma_r
=A\mathbb E_{P',\zeta'}\sigma_n\sigma_r-Bu_r.
\tag{7}
\]

The induction hypothesis bounds the first expectation by \(g'\). To bound the second term, decrease the reduced phases to the single phase \(q\) at \(n\). Monotonicity of tree cavity phases and direct evaluation for that one-site source give

\[
u_r\geq G^{P'}_{rn}\tan q=g'ts.
\tag{8}
\]

Since \(A-Bts=t\), equations (7)–(8) give \(H_P/F_P\leq g't=g\), proving (4). The argument also covers zero phase coordinates. Approaching a first zero from below proves the boundary version without dividing by a vanishing characteristic function.

## Closing a path

Add a coupling \(K\geq0\) between the endpoints of \(P\), and write \(\tau=\tanh K\). For a two-vertex path, this means increasing its existing edge coupling. The normalized characteristic function of the new model is exactly

\[
F_{\mathrm{cl}}(\zeta)
=\frac{F_P(\zeta)+\tau H_P(\zeta)}{1+\tau g}.
\tag{9}
\]

For any nonzero nonnegative source \(w\) on the path, evaluate (9) at its open-path first zero. The boundary form of (4) gives \(H_P\leq0\) there, and hence \(F_{\mathrm{cl}}\leq0\). Since \(F_{\mathrm{cl}}(0)=1\), the intermediate value theorem proves

\[
\boxed{\rho_1^{\mathrm{cl}}(w)\leq\rho_1^P(w).}
\tag{10}
\]

This is a proved comparison for closing an open path. It uses neither a general coupling-monotonicity theorem for zeros nor a coupling-monotonicity theorem for cumulants.

## Cycle defect

There is an exact identity at any degree-two vertex \(x\) of an arbitrary finite graph. Let its distinct neighbors be \(u,v\), and write

\[
m_x=\mathbb E[\sigma_x\mid\sigma_{\mathcal V\setminus\{x\}}]
=\alpha\sigma_u+\beta\sigma_v,
\]

\[
\alpha=\frac{\tanh(J_{xu}+J_{xv})+\tanh(J_{xu}-J_{xv})}{2},\qquad
\beta=\frac{\tanh(J_{xu}+J_{xv})-\tanh(J_{xu}-J_{xv})}{2}.
\tag{11}
\]

Both coefficients are positive. Put \(v_x=1-m_x^2\) and \(R_x=\mathbb E v_x>0\). The conditional residual \(\varepsilon_x=\sigma_x-m_x\) is orthogonal to every other spin, while \(\mathbb E\varepsilon_x\sigma_x=R_x\). Therefore the full covariance inverse has the exact row identity

\[
(Q\sigma)_x=\frac{\varepsilon_x}{R_x}.
\tag{12}
\]

At any real zero of \(F\), put \(S_{\mathrm{rest}}=\sum_{y\ne x}\theta_y\sigma_y\). Conditional expectation over \(\sigma_x\) gives

\[
(Qb)_x=\frac{\sin\theta_x}{R_x}\mathbb E[v_x\cos S_{\mathrm{rest}}],
\qquad
\sin\theta_x\,b_x=\mathbb E\cos S_{\mathrm{rest}}.
\tag{13}
\]

The second identity follows by combining \(F=0\) with the expression for \(b_x\); it involves no division by \(\sin\theta_x\). Since \(v_x=1-\alpha^2-\beta^2-2\alpha\beta\sigma_u\sigma_v\), subtraction yields

\[
\boxed{(Qb)_x-b_x\sin^2\theta_x
=-\frac{2\alpha\beta\sin\theta_x}{R_x}
\operatorname{Cov}_{\mathrm{rest}}(\sigma_u\sigma_v,\cos S_{\mathrm{rest}}).}
\tag{14}
\]

The covariance uses the real zero-field marginal law on all remaining spins. Equation (14) also holds when \(\theta_x=0\); both sides then vanish.

Now assume the graph is a simple cycle of length at least three. Deleting \(x\) leaves an open path \(P\) from \(u\) to \(v\). Marginalizing over \(\sigma_x\) changes its law by a positive endpoint coupling:

\[
d\mu_{\mathrm{rest}}\propto e^{K\sigma_u\sigma_v}d\mu_P,\qquad
K=\frac12\log\frac{\cosh(J_{xu}+J_{xv})}{\cosh(J_{xu}-J_{xv})}>0.
\tag{15}
\]

Let \(w^{(x)}\) be \(w\) with its \(x\)-coordinate set to zero. If this source is nonzero, source comparison in the fixed cycle, followed by (10) for the marginal path, gives

\[
\rho_1^{\mathrm{cycle}}(w)
\leq\rho_1^{\mathrm{cycle}}(w^{(x)})
=\rho_1^{\mathrm{rest}}(w|_{P})
\leq\rho_1^P(w|_{P}).
\tag{16}
\]

Thus at the cycle's first zero, its remaining phase vector is in the open path's first-zero region or its boundary. Equation (4) gives

\[
\operatorname{Cov}_P(\sigma_u\sigma_v,\cos S_{\mathrm{rest}})
=H_P-gF_P\leq0.
\tag{17}
\]

Tilting a real probability law by \(e^{KA}\), where \(A\in\{-1,1\}\), preserves the sign of its covariance with any real observable \(f\). More precisely,

\[
\operatorname{Cov}_{K}(A,f)
=\frac{1-\tanh^2K}{(1+\tanh K\,\mathbb EA)^2}
\operatorname{Cov}(A,f).
\tag{18}
\]

Apply (18) to (15) with \(A=\sigma_u\sigma_v\). Equations (17)–(18) make the covariance in (14) nonpositive. Because \(0\leq\theta_x\leq\pi/2\), (14) proves (2) at \(x\). If \(w^{(x)}=0\), then \(S_{\mathrm{rest}}=0\) and the covariance in (14) is zero directly. Since every cycle vertex has degree two, this proves (2) for every finite cycle and every nonnegative source.

## Vertex gluing

Suppose connected graphs \(B_1,\ldots,B_m\) meet only at one vertex \(v\), with no other edges between them, and each satisfies (2) for every nonnegative source. Their union also satisfies (2).

For each block, define the normalized pinned characteristic function

\[
C_i(\xi_i)=\mathbb E_{B_i}\!\left[
e^{i\sum_{x\in B_i\setminus\{v\}}\xi_x\sigma_x}\mid\sigma_v=+\right]
=|C_i(\xi_i)|e^{i\alpha_i(\xi_i)},\qquad \alpha_i(0)=0.
\tag{19}
\]

The [pinned-amplitude bound](local-lee-yang-response.md#pinned-amplitude) gives \(C_i\ne0\) at every real phase vector. Since the phase domain is Euclidean space, there is a global continuous real phase \(\alpha_i\), smooth locally and hence globally. Every coordinate derivative is strictly positive:

\[
\partial_{\xi_x}\alpha_i>0\qquad(x\in B_i\setminus\{v\}).
\tag{20}
\]

To see this, choose the phase at \(v\) to be \(\pi/2-\alpha_i\). The block characteristic function is then zero, its derivative at \(v\) is \(-|C_i|\), and its derivative at \(x\) is \(-|C_i|\partial_{\xi_x}\alpha_i\). The common nonzero derivative sign at every real zero proves (20).

Conditioned on \(\sigma_v\), the blocks are independent. Spin-flip symmetry gives

\[
F_{\mathrm{union}}(\theta)
=\prod_i|C_i(\theta|_{B_i\setminus\{v\}})|
\cos\!\left(\theta_v+\sum_i\alpha_i\right).
\tag{21}
\]

Along a nonzero nonnegative radial source, the phase in (21) increases strictly from zero. At its first zero,

\[
\theta_v+\sum_i\alpha_i=\frac\pi2,\qquad \alpha_i\geq0.
\tag{22}
\]

For block \(i\), replace its phase at \(v\) by

\[
\phi_i=\theta_v+\sum_{j\ne i}\alpha_j=\frac\pi2-\alpha_i\geq0,
\tag{23}
\]

and leave its other phases unchanged. This block phase vector is itself at its first radial zero: under multiplication by \(s\in[0,1]\), its total phase \(s\phi_i+\alpha_i(s\xi_i)\) increases from zero to \(\pi/2\). The gradient of the union restricted to \(B_i\) is a positive scalar multiple of the gradient at this effective block zero. Differentiating the positive amplitude factor contributes nothing at a zero; at \(v\), the effective phase has derivative one.

Write \(Q_i\) for the inverse covariance matrix of block \(i\), embedded in the union. Zero-field conditional independence gives \(G_{xy}=G_{xv}G_{vy}\) for vertices in different blocks, and hence

\[
Q_{\mathrm{union}}=\sum_i Q_i-(m-1)e_ve_v^{\mathsf T}.
\tag{24}
\]

One can verify (24) by multiplying by the covariance matrix; its diagonal correction uses \(G_{vv}=1\). It requires no sign assumption on the off-diagonal entries of any inverse.

At \(x\ne v\), the block inequality immediately gives (2). At the shared vertex, it gives

\[
\frac{(Q_{\mathrm{union}}b)_v}{b_v}
\geq\sum_i\sin^2\phi_i-(m-1)
=1-\sum_i\sin^2\alpha_i
\geq\sin^2\theta_v.
\tag{25}
\]

The last inequality uses \(\alpha_i\geq0\), \(\sum_i\alpha_i=\pi/2-\theta_v\), and \(\sum_i\sin^2\alpha_i\leq\sin^2(\sum_i\alpha_i)\), as in the tree proof. This proves closure under vertex gluing. A finite cactus is assembled from its edge and cycle blocks by these gluings, completing the theorem.

## Degree-three diagnostic

The first obstruction beyond the linear conditional mean can be stated exactly on an actual pairwise Ising graph. Let \(x\) have three neighbors \(n_1,n_2,n_3\), with positive couplings \(J_1,J_2,J_3\). Its conditional mean has the form

\[
m_x=\sum_{i=1}^3a_i\sigma_{n_i}-\gamma\sigma_{n_1}\sigma_{n_2}\sigma_{n_3},
\qquad \gamma>0,\quad a_i>\gamma.
\tag{26}
\]

These signs have an elementary verification. Put \(S=J_1+J_2+J_3\) and \(A_i=S-2J_i\). The Walsh coefficients give

\[
\gamma=\frac{\sum_i\tanh A_i-\tanh S}{4}
=\frac{\prod_i\sinh(2J_i)}{4\cosh S\prod_i\cosh A_i}>0,
\qquad a_i-\gamma=\frac{\tanh S-\tanh A_i}{2}>0.
\tag{27}
\]

Define the full one-leg fourth-cumulant vector and the conditional residual variance by

\[
T=-Q\,U_4(\mathord\cdot,n_1,n_2,n_3),\qquad
R=\mathbb E[1-m_x^2]>0.
\]

Conditional orthogonality and the definition of \(U_4\) in the [three-source equivalence](first-zero-covariance-cone.md#three-site-equivalence) give the exact row identity

\[
\boxed{R Q_{x\mathord\cdot}
=e_x^{\mathsf T}
-\sum_{i=1}^3\bigl(a_i-\gamma G_{n_jn_k}\bigr)e_{n_i}^{\mathsf T}
-\gamma T^{\mathsf T},\qquad \{j,k\}=\{1,2,3\}\setminus\{i\}.}
\tag{28}
\]

Indeed, multiply the conditional residual by every spin. Its covariance row is \(R e_x^{\mathsf T}\); multiply this identity by \(Q\), and expand the fourth moment into its fourth cumulant and three pairings. This yields (28).

Since \(a_i-\gamma G_{n_jn_k}\geq a_i-\gamma>0\), nonnegativity of this particular vector \(T\) would force every off-diagonal entry of the row \(Q_{x\mathord\cdot}\) to be nonpositive. Outside \(\{x,n_1,n_2,n_3\}\), the relation is exactly \(RQ_{xy}=-\gamma T_y\). This is an implication and an outside-neighborhood identity, not a converse for the whole row and not a proof of either general sign property. It explains why the proposed general one-leg inequality already entails nontrivial inverse-covariance information when the conditional mean ceases to be linear.

## Normalization scope

For every cactus model, the [covariance-mixture argument](first-zero-covariance-cone.md#zero-velocity) now applies to the first zero. With \(a=b/(w^{\mathsf T}b)\), \(\eta=Qa\geq0\), and \(\nu_x=(Gw)_x\eta_x\), one has

\[
\sum_x\nu_x=1,\qquad
-\frac{d}{dt}\log\rho_1(w(t))
=\sum_x\nu_x\frac{(G\dot w)_x}{(Gw)_x},\qquad
G_{xy}\leq\frac{b_x}{b_y}\leq G_{xy}^{-1}.
\tag{29}
\]

Thus the full two-point function replaces a single path product in the spatial comparison, even when the cactus contains long loops. The normalized first-zero drift is still the difference between this average and the variance average \(k=\dot w^{\mathsf T}Gw/(w^{\mathsf T}Gw)\). No estimate here makes that difference small or integrable on a geometric scale interval.

The proof has two precise boundaries. Deleting a vertex of a cycle leaves a path, where the positive cavity-phase induction proves (4). A general lattice neighborhood does not have that structure. Also, cactus blocks meet at only one vertex; when two cycles share an edge or a longer path, the scalar pinned-phase factorization (21) and inverse-covariance formula (24) no longer apply in this form. Finite three-dimensional boxes have such overlapping cycles and vertices with nonlinear conditional means. Taking larger cactus subgraphs therefore does not establish (2) for the specified critical lattice state.

The [later-zero counterexample](first-zero-covariance-cone.md#first-zero-restriction) remains valid already on a three-vertex path, so this cone cannot control all zero indices. The centered inverse-zero flux \(\sum_j\pi_j|\ell_j-k|\), convergence of the variance drift, and the finite amplitude integral required in [the scale-drift analysis](scale-drift.md#regular-variation-is-convergence-of-the-drift) remain unresolved. All results above use actual pairwise Ising measures and established source comparison; none uses the disputed auxiliary route to general coupling monotonicity discussed in the [cumulant audit](cumulant-monotonicity-audit.md).

Independent derivation reviews checked the path induction, its first-zero boundary and closing-edge comparison, the degree-two residual identity, zero source coordinates, the vertex-gluing proof, and the degree-three row identity. A separate path transfer calculation also verified the sign underlying (4). Two independent complete written reviews subsequently checked all 29 equations, the local source links, the single-vertex and two-vertex endpoint cases, source-free blocks, and the normalization scope. Both passed without a required mathematical correction; one typographic correction was incorporated.
