# Quantitative mesoscopic fusion and the actual fourth remainder

Date: 2026-10-12. Batch baseline: **5bde89b9**. The complete [entry](../ENTRY.md) was reread. This note makes the two fusion regimes in [local even fusion](local-even-fusion.md) explicit in one original critical fourth deficit. It keeps the prescribed Ising law, its lattice covariance, every repeated spin label, and the same block-square normalization.

The new local comparison uses a deterministic connected tube of volume \(O(R)\), instead of a filled box of volume \(O(R^3)\). It gives an exponential cost \(e^{CR}\). Together with the [homogeneous energy estimate](native-energy-spectrum.md), it pays a logarithmic block width whose centered square vanishes in \(L^2\). A separate positive Wick-remainder estimate pays all fixed moments at an explicit width \(N\exp[-\sqrt{\log(1/d_N)}]\). Its limit is the Wick square of the classical field. No rate of covariance convergence, scale-dependent source envelope, or diagonal subsequence is used.

On \(A_c>0\), these two regimes also identify a nonzero *weighted, fused* fourth remainder of the actual spins. That is not a lower floor for the original variance-normalized scalar fourth deficit. Neither the sign of \(A_c\) nor the requested non-Gaussian conformal limit is established.

## Original observable and one fixed deficit

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the actual critical state, and \(G(u-v)=E_\mu\sigma_u\sigma_v\). Fix

\[
\rho\in C_c^\infty(\mathbb R^3),\qquad
\rho\ge0,\quad\int\rho=1,\quad
\operatorname{supp}\rho\subset B(0,L_\rho),
\]

and a nonzero nonnegative \(h\in C_c^\infty(\mathbb R^3)\). Choose one fixed nonnegative compact smooth envelope \(g\), with a sufficiently wide plateau on which \(g\ge1\). The plateau contains \(\operatorname{supp}h+\overline B(0,L_\rho)\) and the fixed larger cubes needed for the energy estimate below. It is chosen once, independently of \(N\) and \(R\).

Put

\[
\Phi_N(g)=N^{-5/2}\sum_u g(u/N)\sigma_u,\qquad
v_N=E_\mu\Phi_N(g)^2,\qquad
d_N=-\kappa_{4,\mu}(\Phi_N(g)).
\tag{1}
\]

The [classical field theorem](classical-field-limit.md) and repeated-label contact contribution give

\[
\sup_{N\ge1}v_N<\infty,\qquad
d_N\longrightarrow0,\qquad
d_N\ge c_gN^{-7}>0
\tag{2}
\]

for sufficiently large real \(N\). The lower bound follows directly from
\(-U_4(u,u,u,u)=2\), entrywise \(-U_4\ge0\), and
\(2N^{-10}\sum_u g(u/N)^4\ge c_gN^{-7}\). Thus (1) is the unchanged raw fourth deficit at the classical normalization, rather than a temperature-dependent or width-dependent variance normalization.

For every positive real \(R\), define

\[
m_R(x)=R^{-3}\sum_u\rho((u-x)/R)\sigma_u,
\]

\[
Q_{N,R}=N^{-2}\sum_xh(x/N)m_R(x)^2,\qquad
W_{N,R}=Q_{N,R}-E_\mu Q_{N,R}.
\tag{3}
\]

These are the same actual observables as in the preceding fusion note. All their sums are finite at fixed \(N,R\).

There are constants \(C,C_0>0\), depending only on the fixed model and tests, such that, for all sufficiently large real \(N\),

\[
\boxed{
E_\mu W_{N,R}^2
\le C\left[
\frac RN+e^{C_0R}\left(N^{-1}+d_N^{1/7}\right)
\right],
\qquad 1\le R\le N.
}
\tag{4}
\]

Write \(L_N=\log(1/d_N)\), for all sufficiently large \(N\). One explicit choice is

\[
R_N^-=\frac{L_N}{14C_0}.
\tag{5}
\]

It tends to infinity, is \(o(N)\), and satisfies

\[
\boxed{
E_\mu W_{N,R_N^-}^2
\le C\left[\frac{L_N}{N}+d_N^{1/14}\right]\longrightarrow0.
}
\tag{6}
\]

The second explicit width is

\[
R_N^+=N e^{-\sqrt{L_N}}.
\tag{7}
\]

It also tends to infinity and is \(o(N)\). At this width,

\[
\boxed{
W_{N,R_N^+}\Longrightarrow
W(h):=\langle:\!\mathsf G_{A_c}^{\,2}\!:,h\rangle,
\qquad
E_\mu W_{N,R_N^+}^{\,p}\longrightarrow E W(h)^p
\quad(p=0,1,2,\ldots).
}
\tag{8}
\]

The limit is zero when \(A_c=0\). On \(A_c>0\), its variance is

\[
V_h:=E W(h)^2
=2A_c^2\iint\frac{h(z)h(w)}{|z-w|^2}\,dz\,dw>0.
\tag{9}
\]

Equations (5) and (7) are explicit functions of the single deficit (1), not selected diagonals.

## A deterministic thin region for a pair response

The input probability representation is the exact duplicated-spin Edwards–Sokal law from [the two-region comparison](crossover-negative-response.md#two-region-local-even-covariance-comparison). The improvement here concerns the region on which a completion is paid.

Work first in a finite free nearest-neighbor graph containing all the local regions below and all their incident edges. Assume \(0<j_-\le J_e\le j_+<\infty\) on those edges. Let \(R\ge1\), and take

\[
a,b\in x+[-cR,cR]^3,\qquad
c',d\in y+[-cR,cR]^3,
\qquad |x-y|_\infty>C_cR.
\]

Let \(e_x=\{x,x+e_1\}\) and \(e_y=\{y,y+e_1\}\). If a source pair has a repeated endpoint, its covariance is zero. For distinct endpoints,

\[
\boxed{
0\le\operatorname{Cov}_J(\sigma_a\sigma_b,\sigma_{c'}\sigma_d)
\le e^{C_c'R}\operatorname{Cov}_J(\sigma_{e_x},\sigma_{e_y}).
}
\tag{10}
\]

The constants are independent of \(R\), source positions within the two displayed boxes, separation, and outer volume.

### Deterministic geometry

Visit \(x,x+e_1,a,b\), in that fixed order, connecting each successive pair by a nearest-neighbor path which changes coordinates \(1,2,3\) in order. The resulting walk \(\gamma_x\) has length \(O_c(R)\), allows repeated vertices, and stays inside the coordinate bounding box of its four designated points. Define

\[
D_x=\bigcup_{z\in\gamma_x}\left(z+\{-1,0,1\}^3\right).
\tag{11}
\]

Then

\[
|D_x|\le C_cR,\qquad |I(D_x)|\le6|D_x|\le C_cR,
\qquad
D_x\subset x+[-(c+2)R,(c+2)R]^3,
\tag{12}
\]

where \(I(D_x)\) is the set of all edges incident to \(D_x\).

The induced nearest-neighbor graph of \(D_x\) is 2-vertex-connected. A \(3^3\) lattice cube remains connected after deletion of any single vertex: two of its three parallel \(3\times3\) layers remain complete, and the remaining vertices in the damaged layer retain a vertical neighbor in a complete layer. If the damaged layer is the middle one, the two complete outer layers are still connected through any of the eight undeleted middle vertices. Consecutive cubes centered along the walk intersect in at least 18 vertices. A union of two 2-vertex-connected graphs with at least two shared vertices remains 2-vertex-connected, since deleting one vertex leaves each graph connected and leaves a common vertex. Induction along the walk proves the claim; adding further induced edges preserves it.

Construct \(D_y\) in the same way from \(y,y+e_1,c',d\). Taking the separation constant sufficiently large makes \(D_x,D_y\) disjoint and nonadjacent. The two regions are deterministic functions of the marked pairs. They do not depend on an observed cluster or a random path.

### Exact completion payment

For two independent Ising replicas \(\sigma,\tau\), set \(\eta_u=\sigma_u\tau_u\). Conditional on \(\eta\), let \(\omega\) be the Edwards–Sokal bond configuration with coupling \(2J_e\) on equal-\(\eta\) edges. Its exact joint law is

\[
\mathbb P_J(\eta,\omega)
=\frac{2^{k(\omega)}}{Z_J^2}
\prod_{e=uv}
\left[
e^{-2J_e\mathbf1\{\eta_u=\eta_v\}}
(e^{4J_e}-1)^{\omega_e}
\mathbf1\{\omega_e=0\text{ or }\eta_u=\eta_v\}
\right].
\tag{13}
\]

The source-pair covariance in (10) is twice the probability that the two source pairs are connected with the appropriate matching by two open clusters of opposite \(\eta\)-colours. This is the specialization of the companion exact event formula to two pairs. The clusters are vertex-disjoint.

Condition on \(\eta\) off \(D=D_x\cup D_y\), and on \(\omega\) off \(I(D)\). Whenever a source-event completion is possible, choose one path in each opposite-colour crossing cluster. In each path retain the portion after its last exit from \(D_x\) before its first entrance into \(D_y\). Its middle lies outside both regions. The two paths have distinct entry and exit vertices because their colours differ.

The entry and exit locations may be arbitrary vertices of the respective regions. In each 2-vertex-connected \(D_i\), Menger's theorem supplies two vertex-disjoint paths from its two retained ports to the unordered endpoints of \(e_i\). Common endpoints allow a length-zero path. Open these local paths and retain the incoming and outgoing edges. Close every other edge incident to \(D\). Give each local path its exterior colour and assign arbitrary colours to the unused vertices. This realizes the target bond-pair covariance event.

The whole deterministic region and every incident edge are resampled. No assumption that the incoming paths already follow the coordinate walk is made. That walk only constructs a region with a linear size and the required connectivity.

Put \(n=|D|\) and \(\ell=|I(D)|\). There are at most \(2^{n+\ell}\) completions. The exact weight ratio between any two admissible completions of (13) is at most

\[
2^\ell e^{2j_+\ell}
\max\{1,e^{4j_+}-1,(e^{4j_-}-1)^{-1}\}^{\ell}.
\tag{14}
\]

The cluster-count factor is included: changing \(\ell\) edge variables changes \(k(\omega)\) by at most \(\ell\). Equations (12) and (14) show that every admissible completion has conditional probability at least \(e^{-C R}\). The target event therefore has that probability whenever the source event is possible. Integration proves (10), with the same \(Z_J^2\) throughout.

For the critical state, first take finite free boxes containing the two padding boxes and one additional lattice layer. Apply (10), then exhaust the outer volume at each fixed \(R,x,y,a,b,c',d\). Every observable is a fixed bounded spin polynomial, so the covariance comparison passes to \(\mu\). The scale limit is taken afterward.

The bound is a pair-pair statement. A full arbitrary even set occupying a radius-\(R\) block has not been assigned the same cost.

## Quantitative vanishing at the logarithmic width

Set \(b_R(u)=R^{-3}\rho(u/R)\). For \(R\ge1\),

\[
b_R\ge0,\qquad \sum_ub_R(u)\le C_\rho,
\qquad
E_\mu m_R(x)^2\le C_\rho/R.
\tag{15}
\]

The final inequality follows by summing the Coulomb upper bound over a radius-\(O(R)\) block. The Ising pairing inequality gives

\[
\operatorname{Var}_\mu(m_R(x)^2)
\le2\bigl(E_\mu m_R(x)^2\bigr)^2\le C_\rho/R^2.
\tag{16}
\]

There are \(O_h(N^3R^3)\) pairs of centers in the support of \(h(\cdot/N)\) with separation at most a fixed multiple of \(R\). Cauchy–Schwarz and (16) bound their contribution to \(E_\mu W_{N,R}^2\) by \(CR/N\).

For the remaining center pairs, expand each \(m_R(x)^2\) as a quadratic spin polynomial. All its coefficients are nonnegative, and their sum is at most \(C_\rho\), by (15). Apply (10) separately to each two-pair term. The deterministic thin regions may depend on the particular marked pairs; the comparison constant is uniform, and summing the coefficients incurs no pair-count factor. Thus

\[
0\le\operatorname{Cov}_\mu(m_R(x)^2,m_R(y)^2)
\le Ce^{C_0R}\operatorname{Cov}_\mu(\sigma_{e_x},\sigma_{e_y})
\tag{17}
\]

for the distant centers.

The actual critical energy row estimate in [native energy spectrum, (U19)–(U21)](native-energy-spectrum.md#a-rate-at-one-critical-source-scale) gives

\[
\sum_{|z|_\infty\le C_hN}
\operatorname{Cov}_\mu(\sigma_{e_0},\sigma_{e_z})
\le C[1+N d_N^{1/7}].
\tag{18}
\]

Indeed a bond covariance is a nonnegative term in the local energy-star covariance; the energy overlap count bounds its row sum by the genuine box-energy variance. If a fixed larger spatial cutoff is needed, the integer-translation source cover
\(d_M\le C_g(M/N)^2d_N\), \(M\ge N\), pays it using the same envelope (1). No monotonicity of a normalized deficit is used.

There are \(O_h(N^3)\) first centers. Summing (17), then multiplying by \(N^{-4}\), gives the second term of (4). This proves (4).

By (2), \(N^{-1}\le C d_N^{1/7}\) and \(L_N\le7\log N+O(1)\). Substituting (5) in (4) therefore proves (6). In particular \(R_N^-\to\infty\) and \(R_N^-/N\to0\), along all sufficiently large real \(N\).

## All fixed moments against the exact lattice Gaussian

Let \((Z_u)\) be a centered Gaussian lattice field whose covariance is exactly

\[
E Z_uZ_v=G(u-v).
\tag{19}
\]

Define \(Q_{N,R}^{\mathrm G},W_{N,R}^{\mathrm G}\) by (3), replacing the spins with \(Z\) and centering under this Gaussian law. The two centering constants agree exactly. This is a comparison of moments, not a replacement of the original spin law in a conditional or tilted experiment.

Write \(R=N\epsilon\), with \(R\ge1\) and \(0<\epsilon\le1\). The exact quadratic coefficients are

\[
Q_{N,R}=\sum_{u,v}a_{uv}\sigma_u\sigma_v,\qquad
a_{uv}=N^{-2}R^{-6}\sum_x
h(x/N)\rho((u-x)/R)\rho((v-x)/R).
\tag{20}
\]

For each \(u,v\), at most \(C_\rho R^3\) centers contribute. If \(a_{uv}\ne0\), both endpoints lie in the fixed plateau of \(g\). Hence

\[
0\le a_{uv}\le K\epsilon^{-3}N^{-5}g(u/N)g(v/N).
\tag{21}
\]

The inherited [corrected Lee–Yang source estimate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), with its repeated-label scope, states that for \(j\ge2\),

\[
0\le (2j-1)!!v_N^j-E_\mu\Phi_N(g)^{2j}
\le b_jd_Nv_N^{j-2},
\qquad
b_j=\binom{2j}{4}(2j-5)!!.
\tag{22}
\]

The coefficientwise Wick remainder for each labeled \(2j\)-tuple is nonnegative. Expanding \(Q^j\) and using (21) therefore gives

\[
\left|E(Q_{N,R}^{\mathrm G})^j-E_\mu Q_{N,R}^j\right|
\le (K\epsilon^{-3})^j b_jd_Nv_N^{j-2}.
\tag{23}
\]

The differences for \(j=0,1\) are zero. Repeated physical labels have not been deleted from either side.

For the common mean \(c_{N,R}\), (21) gives
\(|c_{N,R}|\le K\epsilon^{-3}v_N\). Expanding the actual centering subtraction in \((Q-c)^p\) and applying (23) yields

\[
\boxed{
\begin{aligned}
\left|E_\mu W_{N,R}^p-E(W_{N,R}^{\mathrm G})^p\right|
&\le K^p\left[\sum_{j=2}^{p}\binom pj b_j\right]
v_N^{p-2}d_N\epsilon^{-3p}\\
&\le C_p d_N\epsilon^{-3p},\qquad p\ge2.
\end{aligned}}
\tag{24}
\]

At orders zero and one the moments agree exactly. No inequality for an already centered polynomial, and no uniform bound on its large uncentered mean, has been assumed. The exact common mean and the powers it contributes are paid by the binomial expansion.

The same coefficient argument gives mixed versions for finitely many square tests and fixed compact linear spin probes dominated by this same envelope. It is not needed to change \(g\) as \(N\), \(\epsilon\), or the fixed moment order varies.

## The Gaussian comparison at every mesoscopic width

Here the Gaussian comparator can be treated at any widths

\[
R_N\longrightarrow\infty,\qquad R_N/N\longrightarrow0.
\tag{25}
\]

No covariance convergence rate is needed.

For the Gaussian block average \(m_R^{\mathrm G}\), define

\[
C_{N,R}(x,y)=N E[m_R^{\mathrm G}(x)m_R^{\mathrm G}(y)].
\]

The lattice convolution of the two block weights has support of radius \(O(R)\), supremum \(O(R^{-3})\), and bounded total mass. Splitting its Coulomb convolution according to whether \(|x-y|\) exceeds twice that support radius gives

\[
0\le C_{N,R}(x,y)\le \frac{CN}{R+|x-y|},
\qquad R\ge1.
\tag{26}
\]

For example, in the near region the sum of \((1+|z|)^{-1}\) over a radius-\(O(R)\) ball is \(O(R^2)\), which gives \(O(R^{-1})\) before multiplication by \(N\).

To retain exact lattice normalization at real \(N\), partition space into cells

\[
I_{N,x}=x/N+[0,1/N)^3.
\]

Let \(x_N(z)\) denote the index of the cell containing \(z\), and set

\[
h_N(z)=h(x_N(z)/N),\qquad
\widetilde C_N(z,w)
=C_{N,R_N}(x_N(z),x_N(w)).
\tag{27}
\]

All the supports of \(h_N\), \(N\ge1\), lie in one fixed compact set \(K\). The cell displacement error is \(O(N^{-1})\), which is at most a constant times \(R_N/N\). Equation (26) therefore gives

\[
0\le\widetilde C_N(z,w)
\le\frac{C}{|z-w|+R_N/N}
\le\frac{C}{|z-w|},\qquad z\ne w,
\tag{28}
\]

for large \(N\).

For \(z\ne w\), the uniform native limit
\(|u|G(u)\to A_c\), the relation \(R_N=o(N)\), and
\(R_N^{-3}\sum_u\rho(u/R_N)\to1\) imply

\[
\widetilde C_N(z,w)\longrightarrow A_c/|z-w|.
\tag{29}
\]

The deterministic mollifier normalization has error \(O_\rho(R_N^{-1})\), by the ordinary cellwise Riemann estimate for the fixed smooth \(\rho\). All sampled spin displacements are a distance \(N|z-w|+o(N)\) apart, so only the already established off-diagonal native two-point limit is used. The convolution bound (28) pays the diagonal region independently.

Let \(A_N\) be the covariance operator on \(L^2(K)\) with kernel

\[
A_N(z,w)=\sqrt{h_N(z)}\,\widetilde C_N(z,w)\sqrt{h_N(w)}.
\]

Dominated convergence, using the integrability of \(|z-w|^{-2}\) in three dimensions, proves Hilbert–Schmidt convergence

\[
\boxed{
\|A_N-A\|_{\mathrm{HS}}\longrightarrow0,\qquad
A(z,w)=\sqrt{h(z)}\,\frac{A_c}{|z-w|}\sqrt{h(w)}.
}
\tag{30}
\]

There is no changing-width Riemann error hidden here. With
\(U_N(z)=\sqrt{h_N(z)}\,N^{1/2}m_{R_N}^{\mathrm G}(x_N(z))\), the exact cell volume gives

\[
\|U_N\|_{L^2(K)}^2-E\|U_N\|_{L^2(K)}^2
=N^{-2}\sum_xh(x/N)
\left[(m_{R_N}^{\mathrm G}(x))^2-E(m_{R_N}^{\mathrm G}(x))^2\right]
=W_{N,R_N}^{\mathrm G}.
\tag{31}
\]

The finite-rank positive covariance operator \(A_N\) diagonalizes this centered quadratic Gaussian variable. Consequently,

\[
\kappa_p(W_{N,R_N}^{\mathrm G})
=2^{p-1}(p-1)!\operatorname{Tr}(A_N^p),\qquad p\ge2,
\qquad \kappa_1=0.
\tag{32}
\]

Hilbert–Schmidt convergence implies convergence of these traces for each \(p\ge2\), by telescoping the powers and applying the Hilbert–Schmidt product bound. The operator norms and Hilbert–Schmidt norms are uniformly bounded. Thus the centered quadratic moment-generating series

\[
\log E e^{tW_{N,R_N}^{\mathrm G}}
=\sum_{p\ge2}\frac{2^{p-1}}p\,t^p\operatorname{Tr}(A_N^p)
\tag{33}
\]

converges uniformly on a common neighborhood of zero. The limiting centered quadratic law is precisely \(W(h)\): smoothing the continuum Gaussian field first gives the same operator limit \(A\), and [the preceding Wick-square construction](local-even-fusion.md#the-nonzero-gaussian-wick-square) gives its \(L^2\) limit. The limiting operator need not be trace class; its Hilbert–Schmidt property is exactly what is needed after centering.

It follows that

\[
W_{N,R_N}^{\mathrm G}\Longrightarrow W(h)
\quad\text{with every fixed moment, for every sequence in (25).}
\tag{34}
\]

This is a statement about the matched Gaussian comparator. It is not a uniform fusion assertion for the Ising spins.

## One explicit positive width for every fixed order

For (7), put \(\epsilon_N=e^{-\sqrt{L_N}}\). Equation (2) gives

\[
\log R_N^+=\log N-\sqrt{L_N}
\ge\log N-\sqrt{7\log N+O(1)}
\longrightarrow\infty.
\tag{35}
\]

Thus this width satisfies (25). For every fixed \(p\),

\[
d_N\epsilon_N^{-3p}
=\exp[-L_N+3p\sqrt{L_N}]\longrightarrow0.
\tag{36}
\]

Combine (24), (34), and (36). Every fixed Ising moment converges to the corresponding moment of \(W(h)\). The second moments give tightness, higher even moments give uniform integrability for each fixed moment, and the moment-generating function of the limiting quadratic Gaussian law exists near zero by (33). The method of moments therefore proves (8). One width works for all fixed orders; the width is not chosen again for each \(p\).

More generally, this argument works whenever \(\epsilon_N\to0\) and
\(\log(1/\epsilon_N)=o(\log(1/d_N))\). The contact floor in (2) again forces \(N\epsilon_N\to\infty\).

## The original weighted fourth cancellation

Keep the exact coefficients \(a_{uv}\) in (20), and let \(U_4\) be the actual critical spin fourth cumulant with formal labels retained. Define

\[
\mathcal H_{N,R}
=-\sum_{u,v,s,t}a_{uv}a_{st}\,U_4(u,v,s,t)\ge0.
\tag{37}
\]

The same covariance and identical centering of the two laws give the exact identity

\[
\boxed{
\mathcal H_{N,R}
=\operatorname{Var}(W_{N,R}^{\mathrm G})
-\operatorname{Var}_\mu(W_{N,R}).
}
\tag{38}
\]

This is the covariance Wick remainder, contracted with the two actual block-pair kernels. No term with repeated physical labels is omitted.

Both explicit widths satisfy (25), so their Gaussian variances tend to \(V_h\). Equations (6), (24), and (36) therefore yield, on \(A_c>0\),

\[
\boxed{
\mathcal H_{N,R_N^-}\longrightarrow V_h>0,
\qquad
\mathcal H_{N,R_N^+}\longrightarrow0.
}
\tag{39}
\]

The logarithmic-width Ising fourth remainder cancels the full leading Gaussian quadratic variance. At the larger explicit width, that same weighted remainder disappears. This supplies a concrete original-law fusion response, while the scalar raw deficit \(d_N\) still tends to zero.

The weights in (37) concentrate pairs within \(O(R)\) of one another. They are not the fourth tensor product of the original smooth source \(g(\cdot/N)\). Consequently (39) must not be relabeled as a nonzero lower limit for the original normalized fourth deficit. The inherited [native path-capacity estimate](native-adaptive-loop.md) already gives a stronger scalar lower bound than any polynomial floor extracted from (24). On \(A_c>0\), its \(\delta_N\gtrsim1/\log(2+N)\), together with \(v_N\) tending to a positive constant, implies \(L_N\le\log\log(2+N)+O(1)\). This only locates the guaranteed logarithmic-radius regime more sharply; it is not a new deficit lower bound.

## Remaining amplitude bridge

The thin comparison pays a specified range of microscopic widths, and the positive Wick-remainder estimate pays a specified range of nearly macroscopic widths. Their separation is compatible with \(A_c>0\). No estimate here fills the intervening width range or bounds the same fusion remainder uniformly across it.

A selection of \(A_c\) would require an additional actual-model constraint that forbids the transition in (39), or an independent positive floor for the original smooth-source deficit. Neither static Gaussianity, local Gibbs conditioning, nor the matched Gaussian comparison in this note supplies that constraint. The exact Ising law and its normalizers are preserved, but the full research target remains unresolved.
