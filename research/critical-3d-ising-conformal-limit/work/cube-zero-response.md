# Cube zero response

Written 2026-10-02. On the free nearest-neighbor cube \(\{0,1\}^3\), with the same finite positive coupling on all twelve edges, the covariance precision has strictly negative off-diagonal entries. Every fourth cumulant with three distinct fixed sites has a strictly positive image after applying the negative covariance inverse. An exact polynomial certificate proves both assertions for every positive coupling. A separate identity, valid on any finite connected zero-field ferromagnetic graph, turns the second assertion into the quantitative first-zero cone bound for sources supported on at most three cube vertices.

This is a finite-cell result with overlapping cycles. It provides evidence for the general cone question identified in the [first-zero note](first-zero-covariance-cone.md), beyond the [cactus theorem](cactus-zero-response.md). It does not prove the cone for arbitrary sources even on the cube, for larger three-dimensional boxes, or for the infinite critical state. No novelty claim is made.

## Statement

Write \(\mathcal V=\{0,1\}^3\), and let

\[
\mu_J(\sigma)=\frac1{\mathcal Z_J}
\exp\!\left(J\sum_{\{x,y\}:|x-y|_1=1}\sigma_x\sigma_y\right),
\qquad J>0,
\qquad G_{xy}=\mathbb E_J\sigma_x\sigma_y,\quad Q=G^{-1}.
\tag{1}
\]

Every spin configuration has positive probability, so \(G\) is positive definite. Define

\[
U_4(x,a,b,c)=\mathbb E_J\sigma_x\sigma_a\sigma_b\sigma_c
-G_{xa}G_{bc}-G_{xb}G_{ac}-G_{xc}G_{ab},
\qquad T^{abc}=-Q U_4(\mathord\cdot,a,b,c).
\tag{2}
\]

The cube satisfies

\[
\boxed{Q_{xy}<0\quad(x\ne y),\qquad T^{abc}_x>0
\quad\text{for every }x\text{ and every three distinct }a,b,c.}
\tag{3}
\]

Repeated labels have the universal identity \(T^{aab}=2G_{ab}e_a\geq0\), including \(a=b\). In particular, (3) concerns the full eight-dimensional covariance inverse, even if the three source sites form a smaller subgraph.

For a nonzero source \(w\geq0\), let \(\rho_1(w)\) be the first positive zero of
\(r\mapsto F(rw)=\mathbb E_J e^{ir\sum_xw_x\sigma_x}\), and put
\(\theta=\rho_1(w)w\), \(b=-\nabla F(\theta)\). The [local response theorem](local-lee-yang-response.md#simple-zero) gives \(b_x>0\). For every such source supported on at most three vertices of the cube,

\[
\boxed{(Qb)_x\geq b_x\sin^2\theta_x\geq0.}
\tag{4}
\]

The first inequality is strict at every vertex for three positive source weights on distinct sites. It is an equality at every vertex for one or two positive source weights.

## Exact certificate

Identify the vertices with the integers \(0,\ldots,7\) through their binary coordinates. Write \(x\oplus y\) for bitwise addition modulo two, and \(|p|\) for the number of nonzero bits in \(p\). Set \(q=e^{-2J}\in(0,1)\). For a spin configuration, let \(c(\sigma)\) be the number of cube edges across which its spins disagree. For any even tuple of labels \(A\), including repetitions, define integer polynomials

\[
M_A(q)=\frac12\sum_{\sigma\in\{\pm1\}^8}
\left(\prod_{a\in A}\sigma_a\right)q^{c(\sigma)},
\qquad Z=M_\varnothing,\qquad g_x=M_{(0,x)}.
\tag{5}
\]

Global spin reversal pairs the equal summands, proving integrality. Factoring out the common weight \(e^{12J}\) shows that \(\mathbb E_J\sigma_A=M_A/Z\). Translation symmetry on the cube gives \(G_{xy}=g_{x\oplus y}/Z\).

The Walsh characters diagonalize this convolution matrix. Its unnormalized eigenvalues depend only on the Hamming weight of the character. With \(p_k\in\{0,1,3,7\}\) of weight \(k\), put

\[
\lambda_k=\sum_x(-1)^{p_k\cdot x}g_x,\qquad
E=\prod_{k=0}^3\lambda_k,\qquad
N_x=\frac18\sum_{p\in\mathcal V}(-1)^{p\cdot x}
\prod_{k\ne|p|}\lambda_k.
\tag{6}
\]

The dot product in the character is taken modulo two. Each \(\lambda_k/Z\) is an eigenvalue of \(G\), so \(E>0\) for \(0<q<1\). Fourier inversion gives

\[
Q_{xy}=\frac{Z N_{x\oplus y}}{E},\qquad
\sum_y g_yN_{x\oplus y}=E\mathbf1_{\{x=0\}}.
\tag{7}
\]

The supplied checker verifies the second identity coefficient by coefficient, as well as the integrality of every \(N_x\). For the fourth cumulant, define

\[
R_y^{abc}=g_{y\oplus a}g_{b\oplus c}
+g_{y\oplus b}g_{a\oplus c}
+g_{y\oplus c}g_{a\oplus b}-Z M_{(y,a,b,c)},
\qquad P_x^{abc}=\sum_yN_{x\oplus y}R_y^{abc}.
\]

Then the normalization is exactly

\[
-U_4(y,a,b,c)=\frac{R_y^{abc}}{Z^2},\qquad
T_x^{abc}=\frac{P_x^{abc}}{EZ}.
\tag{8}
\]

The [standalone checker](cube-zero-response-check.py) uses only integer arithmetic and the Python standard library. It enumerates all 256 configurations, constructs (5)–(8), and certifies polynomial positivity on the entire open interval \((0,1)\). For \(P(q)=\sum_{k=0}^d a_kq^k\), it computes

\[
(1+s)^dP\!\left(\frac{s}{1+s}\right)
=\sum_{i=0}^d c_i s^i,
\qquad c_i=\sum_{k=0}^i a_k\binom{d-k}{i-k}.
\tag{9}
\]

If every \(c_i\geq0\) and at least one is positive, then \(P(q)>0\) for every \(0<q<1\). This is an exact certificate, with no numerical temperature grid or rounding tolerance. It succeeds for all seven polynomials \(-N_x\), \(x\ne0\), and all 448 polynomials \(P_x^{abc}\) with \(a<b<c\). The latter comprise fifteen distinct degree-51 polynomials. It also verifies all 512 remaining rows for unordered triples with repetition against the exact repeated-label formula. These checks prove (3).

For a short example among the precision numerators, at Hamming distance two,

\[
-N_3=16q^6(1-q)^8(1+q)^{10}(1+q^2)
(q^4-2q^3+4q^2-2q+1)>0.
\tag{10}
\]

The last factor is \(q^2(z^2+2z+2)\) with \(z=q+q^{-1}-2\geq0\). The checker uses the uniform certificate (9) for every row, rather than relying on this example or on numerical eigenvalues.

Run it from the repository root with:

```sh
uv run research/critical-3d-ising-conformal-limit/work/cube-zero-response-check.py
```

## Three-source identity

This part applies to any finite connected zero-field ferromagnetic graph with finite positive edge couplings. Use its full covariance matrix \(G\), precision \(Q\), and first-zero response \(b\). Suppose exactly three source weights are positive, at distinct sites \(a,b,c\). Their first-zero phases lie in \((0,\pi/2)\). Write

\[
t_i=\tan\theta_i,\qquad C=\prod_{i\in\{a,b,c\}}\cos\theta_i,
\qquad A=Ct_at_bt_c>0,
\qquad v_x=\mathbb E\sigma_x\sigma_a\sigma_b\sigma_c.
\]

The three-site expansion and the first-zero equation are

\[
F=C\left(1-G_{ab}t_at_b-G_{ac}t_at_c-G_{bc}t_bt_c\right)=0,
\qquad b=C\sum_{i\in\{a,b,c\}}t_iG_{\mathord\cdot i}-Av.
\tag{11}
\]

For a source site \(i\), with the other two sites denoted by \(j,k\), use \(v_i=G_{jk}\) and (11) to obtain

\[
b_i=C(1+t_i^2)(G_{ij}t_j+G_{ik}t_k),\qquad
b_i\sin^2\theta_i=Ct_i-AG_{jk}.
\tag{12}
\]

Off the source support, \(\sin^2\theta_x=0\). Apply \(Q\) to the second identity in (11), subtract (12) at the three source sites, and use (2). This gives the exact vector identity

\[
\boxed{Qb-\operatorname{diag}(\sin^2\theta)b=A T^{abc}.}
\tag{13}
\]

For one source site, \(b=G_{\mathord\cdot a}\), \(\theta_a=\pi/2\), and the left side of (13) is zero. For two source sites, direct expansion gives \(G_{ab}t_at_b=1\) and \(b=C(t_aG_{\mathord\cdot a}+t_bG_{\mathord\cdot b})\), with \(C=\cos\theta_a\cos\theta_b\); again the left side is zero. Equations (3) and (13) therefore prove every case of (4). No sign of \(Q\)'s off-diagonal entries is used in deriving (13); the two assertions in (3) are separately certified.

## Normalization scope

For the sources covered by (4), the [covariance-mixture argument](first-zero-covariance-cone.md#zero-velocity) applies. In particular, with \(a=b/(w^{\mathsf T}b)\), \(\eta=Qa\), \(h=Gw\), and \(\nu_x=h_x\eta_x\), one has \(\eta\geq0\), \(\sum_x\nu_x=1\), and

\[
G_{xy}\leq\frac{b_x}{b_y}\leq G_{xy}^{-1},\qquad
-\frac{d}{dt}\log\rho_1(w(t))
=\sum_x\nu_x\frac{(G\dot w)_x}{(Gw)_x}.
\tag{14}
\]

The differential identity concerns a differentiable source path at a source where the cone holds. It supplies no smallness of the centered response relative to the variance drift. The first-zero cone also does not control later zeros, as the exact three-vertex example in the [first-zero restriction](first-zero-covariance-cone.md#first-zero-restriction) already shows.

The cube here is the actual free finite Ising graph (1); its law is not the marginal of eight spins in the infinite critical state. Its precision signs do not pass to larger boxes by entrywise correlation monotonicity, because matrix inversion does not preserve that order. Its three-source theorem does not cover the growing support of the geometric normalization source. Consequently neither an integrable centered zero flux nor convergence of the [pure-power amplitude integral](scale-drift.md#regular-variation-is-convergence-of-the-drift) follows.

An independent audit of the initial symbolic derivation enumerated all 256 configurations, checked the exact inverse identity, and verified strict positivity through the integer transformation (9), including all repeated-label rows. The standalone standard-library checker above reproduces those checks. Two independent complete written reviews checked all fourteen equations and the checker, including normalization, strictness, repeated labels, the three-source identity, and finite-cell scope. Both passed without a required correction. A separate lead review and execution of the checker also passed.
