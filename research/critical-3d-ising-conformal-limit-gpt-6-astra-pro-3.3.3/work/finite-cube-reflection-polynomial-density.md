# Finite-cap reflection and a polynomial bound for the complete local source density

Written 2026-10-06. This note proves a finite-domain reflection comparison in which one reflected half is contained in the other. It applies to a free nearest-neighbor cube without assuming that the cube is symmetric about each plane used to move a source. At the critical point of the actual three-dimensional nearest-neighbor Ising model it gives

\[
G^{\Lambda_r}_{\beta_c}(0,re_1)
\ge \frac{t}{6(2r+1)^2},
\qquad r\ge1,\qquad t=\tanh\beta_c.
\tag{1}
\]

A fixed number of connections inside complete cubes then gives a polynomial lower bound between any two boundary sites in the graph obtained by deleting all internal bonds of \(\Lambda_R\). Replacing the path estimate in [radius-cost-local-source-density.md](radius-cost-local-source-density.md) consequently gives

\[
\boxed{
\left\|
\frac{d(\mu_{\{0\}\cup P}|_{E(\Lambda_R)})}
     {d(\mu_{0\infty}|_{E(\Lambda_R)})}
\right\|_\infty
\le C_k R^{20k+17}
}
\tag{2}
\]

for every fixed odd \(k\), every integer \(R\ge1\), and every \(k\)-element source set \(P\subset\Lambda_R^c\). All cube radii in this note are integers. The density concerns all internal integer current counts. Its value is determined by the boundary parity record. No separation among the ports, or between the ports and the cut, is required. The exponent in (2) is a deliberately coarse consequence of an explicit chain of thick cubes.

The argument gives a lower bound in a free cube and a uniform polynomial density upper bound. It does not give an upper bound for a critical one-arm probability, a growing-window source-mixing rate, or a mesh-first-order spatial estimate.

## 1. A finite reflection comparison with an unmatched left part

Let \(\Gamma=(V,E)\) be a finite graph, with zero external field and nonnegative pair couplings \(J_e\). All currents below have arbitrary nonnegative integer counts:

\[
w_\Gamma(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\quad
Z_A(\Gamma)=\sum_{\partial n=A}w_\Gamma(n),
\quad
g_A^\Gamma=\frac{Z_A(\Gamma)}{Z_\varnothing(\Gamma)}.
\tag{3}
\]

For \(Z_A(\Gamma)>0\), let \(\mu_A^\Gamma(n)=w_\Gamma(n)\mathbf1_{\{\partial n=A\}}/Z_A(\Gamma)\). Write \(G^\Gamma(a,b)=g_{\{a\}\triangle\{b\}}^\Gamma\), so that \(G^\Gamma(a,a)=1\). Source sets always use symmetric difference when vertices coincide.

Partition the vertices as

\[
V=V_-\mathbin{\dot\cup}P_0\mathbin{\dot\cup}V_+.
\]

Suppose a map \(\theta\) fixes \(P_0\) and bijects \(V_+\) with a subset \(V_+^*=\theta V_+\subset V_-\). Extend it by its inverse on \(V_+^*\). The assumptions on the edges are:

1. There are no edges directly joining \(V_+\) to \(V_-\).
2. If \(E_+\) is the set of all edges with at least one endpoint in \(V_+\), then \(\theta E_+\subset E\) and \(J_{\theta e}=J_e\) for every \(e\in E_+\).
3. The remaining edge set \(E_{\mathrm{ex}}=E\setminus(E_+\cup\theta E_+)\) is retained unchanged.

In particular, \(E_+\) includes the edges joining the right part to \(P_0\). Edges internal to \(P_0\), extra edges in the left part, and edges joining the paired left part to its unpaired surroundings all belong to \(E_{\mathrm{ex}}\). By the first assumption all these remaining edges have endpoints in \(V_-\cup P_0\). The complete graph need not admit \(\theta\) as a global automorphism.

For a current \(n\), form the folded paired total on the graph with edges \(\theta E_+\):

\[
N_{\theta e}=n_e+n_{\theta e},\qquad e\in E_+.
\]

For \(x\in V_+\), define the event

\[
\mathcal D_x=\{\theta x\longleftrightarrow P_0
\text{ in the positive support of }N\}.
\tag{4}
\]

Only the paired total appears in this event. The extra left edges are not included in the folded connectivity.

**Finite-cap identity.** For \(a\in V_-\cup P_0\) and \(x\in V_+\),

\[
\boxed{
Z_{\{a,x\}}(\Gamma)
=
\sum_{\partial n=\{a\}\triangle\{\theta x\}}
w_\Gamma(n)\,\mathbf1_{\mathcal D_x}.
}
\tag{5}
\]

Thus, whenever \(Z_{\{a\}\triangle\{\theta x\}}(\Gamma)>0\),

\[
\boxed{
G^\Gamma(a,x)
=G^\Gamma(a,\theta x)\,
\mu_{\{a\}\triangle\{\theta x\}}^\Gamma(\mathcal D_x)
\le G^\Gamma(a,\theta x).
}
\tag{6}
\]

The unnormalized identity (5) remains valid when that partition is zero; in that case both sides of the inequality in (6) are zero. No probability law with a zero normalizer is introduced.

### 1.1 Exact labeled-current proof

Fix the extra current \(m=n|_{E_{\mathrm{ex}}}\) and every paired total \(N_{\theta e}\). Label the \(N_{\theta e}\) strands on a paired edge by \(1,\ldots,N_{\theta e}\). Assign each strand either to the right edge \(e\) or to the left edge \(\theta e\). For fixed integer counts \(n_e,n_{\theta e}\), the number of such assignments is

\[
\binom{N_{\theta e}}{n_e}.
\]

Every complete assignment has the same weight

\[
W(N,m)=
w_{E_{\mathrm{ex}}}(m)
\prod_{e\in E_+}\frac{J_e^{N_{\theta e}}}{N_{\theta e}!}.
\tag{7}
\]

Summing this weight over the assignments producing given counts recovers exactly

\[
W(N,m)\prod_{e\in E_+}\binom{N_{\theta e}}{n_e}
=w_\Gamma(n).
\]

There is no count cutoff and no change to a source partition. If \(J_e=0\), only \(N_{\theta e}=0\) has positive weight, with the usual empty-factor convention.

Consider an assignment whose physical source set is \(\{a,x\}\). In the restriction to \(E_+\), the only odd vertex strictly inside \(V_+\) is \(x\). The component of \(x\) in the positive right support must therefore meet \(P_0\): otherwise that finite component would have exactly one odd-degree vertex. Reflecting a path to its first encounter with \(P_0\) proves \(\mathcal D_x\).

On every fiber \((N,m)\) for which \(\mathcal D_x\) holds, choose the first simple path from \(\theta x\) to \(P_0\), according to a fixed ordering of all possible simple paths. Stop it at its first vertex in \(P_0\). This choice depends on \(N\), not on the colors of the strands. On each edge of the chosen path select the lowest-labeled strand and exchange its right and left assignments.

This operation preserves \(N\) and \(m\), so it preserves the chosen path, the selected labels, and the weight (7). It is an involution. At an internal path vertex, each of the two physical reflected vertices has two incident strand assignments toggled, preserving its parity. At the starting point, the physical source parity is toggled at both \(x\) and \(\theta x\). At the endpoint in \(P_0\), the right and left endpoints are the same physical vertex, and the two toggles cancel. Consequently the total physical source set changes by exactly

\[
\{x,\theta x\}.
\]

The involution bijects all assignments with sources \(\{a,x\}\) and all assignments with sources \(\{a\}\triangle\{\theta x\}\) satisfying \(\mathcal D_x\). Summing the common weights over all fibers proves (5).

This proof also covers the source collisions and interfaces that matter here. If \(a=\theta x\), the output source set is empty. If \(a\in P_0\), including the case in which it is the path endpoint, its physical parity is unchanged. If \(a\) is an internal left path vertex, its parity is again unchanged. The extra current may impose any parity pattern on the paired left vertices; it is fixed throughout the involution, and no sign or source restriction on that pattern is imposed.

The condition that there is a unique strict-right source is essential to the assertion that \(\mathcal D_x\) is automatic on the input. Formula (5) is not being asserted for an arbitrary collection of right-side sources.

### 1.2 Site planes and bond planes

For a nearest-neighbor lattice and an integer coordinate plane \(P_0=\{z_i=L\}\), an edge cannot cross from \(z_i<L\) to \(z_i>L\) without encountering a vertex in the plane. These are precisely the site-plane assumptions used above.

A plane through bond midpoints has direct left-to-right edges and does not satisfy the first assumption of this lemma. We do not apply (5) to that geometry. All source moves below use integer planes. Odd transverse coordinates are left at distance one from the desired coordinate and then handled by an explicit nearest-neighbor GKS factor.

## 2. Moving boundary points inside the same free cube

Let \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\) have free nearest-neighbor couplings \(J_e=\beta>0\), and put \(t_\beta=\tanh\beta\).

For an integer \(L\ge0\), consider a coordinate plane \(z_i=L\). Its right cap in \(\Lambda_r\) reflects into the left part of the same cube: a coordinate \(z_i\in[L,r]\) is sent to \(2L-z_i\in[2L-r,L]\subset[-r,r]\). Every right edge, including each cap-to-plane edge, has a left reflected copy with the same coupling. The unmatched left region and all its interfaces are extra fixed edges in the preceding lemma.

If the origin is on the plane, as happens when \(L=0\), it is an allowed source \(a\in P_0\). If \(L>0\), it is on the left. Hence for \(x_i>L\),

\[
G^{\Lambda_r}_\beta(0,x)
\le G^{\Lambda_r}_\beta(0,\theta x).
\tag{8}
\]

This is a statement within the original cube on both sides of the inequality. It does not follow by replacing a finite-cube correlation with an infinite-volume one.

Take any \(x\in\partial\Lambda_r=\{x:|x|_\infty=r\}\). By a signed permutation of the coordinates, which is an actual symmetry of the cube, it is enough to treat \(x=(r,x_2,x_3)\) with \(x_2,x_3\ge0\). For a positive even transverse coordinate \(x_j\), use the integer plane \(L=x_j/2\) to replace it by zero. For a positive odd coordinate at least three, use \(L=(x_j+1)/2\) to replace it by one. Coordinates already zero or one need no move. Repeated applications of (8) give a point

\[
x'=(r,\varepsilon_2,\varepsilon_3),
\qquad \varepsilon_j\in\{0,1\},
\qquad
G^{\Lambda_r}_\beta(0,x)\le G^{\Lambda_r}_\beta(0,x').
\]

There is a path of length at most two within the face from \(x'\) to \(re_1\). A free simple path has two-point correlation \(t_\beta\) to the power of its length. Ferromagnetic domain monotonicity therefore gives \(G^{\Lambda_r}_\beta(x',re_1)\ge t_\beta^2\). GKS with the common intermediate spin \(x'\) yields

\[
\boxed{
\max_{x\in\partial\Lambda_r}
G^{\Lambda_r}_\beta(0,x)
\le t_\beta^{-2}G^{\Lambda_r}_\beta(0,re_1).
}
\tag{9}
\]

When the path is shorter than two, the displayed uniform lower bound remains valid since \(0<t_\beta<1\).

## 3. Critical non-summability supplies an axis lower bound

Now fix the actual critical free nearest-neighbor model on \(\mathbb Z^3\). Its finite-domain flux is

\[
\varphi_0(S)
=t\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
G^S_{\beta_c}(0,u),
\qquad t=\tanh\beta_c.
\tag{10}
\]

The critical finite-size criterion, in precisely this \(\tanh\) normalization, is

\[
\varphi_0(S)\ge1
\quad\text{for every finite }S\ni0.
\tag{11}
\]

For completeness, the two-point Simon–Lieb inequality gives

\[
G(0,z)
\le
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
t\,G^S_{\beta_c}(0,u)G(v,z),
\qquad z\notin S.
\]

If the sum of coefficients were \(\varphi_0(S)<1\), translation invariance and iteration outside successive balls of a radius containing \(S\) and its external boundary would force exponential decay of the full-space two-point function. This contradicts its established critical lower bound \(G(0,z)\ge c(1+|z|_\infty)^{-2}\). More explicitly, choose an integer \(D\ge1\) such that \(\Lambda_D\) contains \(S\) and every endpoint \(v\) of its cut. For \(F(s)=\sup_{|z|_\infty\ge s}G(0,z)\), translation invariance gives \(F(s)\le\varphi_0(S)F(s-D)\) for \(s>D\), which gives the contradiction by iteration. This is the same criterion and proof retained in [three-dimensional-flux-input-budget.md](three-dimensional-flux-input-budget.md), §3; no new sharpness theorem is used.

The cube \(\Lambda_r\) has exactly \(6(2r+1)^2\) cut edges, counting a boundary site once for each outward direction. Equations (9)–(11) imply

\[
1
\le \varphi_0(\Lambda_r)
\le
t\,6(2r+1)^2\,t^{-2}
G^{\Lambda_r}_{\beta_c}(0,re_1).
\]

This proves (1). By translation and signed coordinate permutations, it proves the same lower bound from the center of any translated free cube of radius \(r\) to any of its six axis face centers.

The lower bound (1) is compatible with smaller boundary correlations than in the bulk. No free-cube upper bound or surface critical exponent is inferred from it.

## 4. Thick cubes connect any two boundary sites outside the hole

For \(R\ge1\), let

\[
W=\Lambda_R,\qquad
H=(\mathbb Z^3,\mathbb E\setminus E(W)).
\tag{12}
\]

Thus every bond with both endpoints in \(W\) is deleted; the crossing and exterior bonds remain. Let \(B_R=\partial\Lambda_R\) be the inner vertex boundary. Define

\[
A_R=3R+3,\qquad
L_R=2R+2,\qquad
h_R=(A_R,A_R,A_R),
\]

\[
b_R^{\mathrm{axis}}
=\frac{t}{6(2L_R+1)^2}
=\frac{t}{6(4R+5)^2},
\qquad
\kappa_R=t^2\bigl(b_R^{\mathrm{axis}}\bigr)^{16}.
\tag{13}
\]

The notation \(b_R^{\mathrm{axis}}\) denotes only the explicit finite-cube lower bound in this section. It is not the near-pair domain deficit denoted \(b_R\) in other notes.

**Exterior-hole bound.** For all \(v,v'\in B_R\),

\[
\boxed{
G^H(v,v')\ge\kappa_R\ge c\,R^{-32}.
}
\tag{14}
\]

The same inequality holds in a finite free ambient graph \(\Gamma\supset\Lambda_{5R+5}\), after deleting \(E(W)\).

### 4.1 One boundary site to the common hub

Choose a coordinate \(i\) for which \(|v_i|=R\), and let \(e\) be the unit vector in its outward signed direction. The edge from \(v\) to \(v+e\) is retained in \(H\), so \(G^H(v,v+e)\ge t\).

Set

\[
z=v+(L_R+1)e.
\]

Its \(i\)-th coordinate is \(\pm A_R\). The full cube \(z+\Lambda_{L_R}\) has its \(i\)-th coordinate entirely outside \(W\): its absolute value is at least \(A_R-L_R=R+1\). The cube is therefore a subgraph of \(H\), and \(v+e=z-L_Re\) is an axis face center. By (1) and domain monotonicity,

\[
G^H(v+e,z)\ge b_R^{\mathrm{axis}}.
\tag{15}
\]

From \(z\), keep coordinate \(i\) fixed as an anchor. Choose a different coordinate \(j\) and change it to \(A_R\). The required displacement is at most \(A_R+R=4R+3\le2L_R\), so this takes at most two axis moves, each of a positive integer length at most \(L_R\).

Now keep the new coordinate \(j=A_R\) as the anchor. Change the original coordinate \(i\), if necessary, from \(-A_R\) to \(A_R\). Its displacement is at most \(2A_R=3L_R\), so this takes at most three moves. Finally change the remaining coordinate to \(A_R\), using at most two more moves because its displacement is at most \(4R+3\).

Every such move keeps one anchor of absolute value \(A_R\) unchanged. The free cube centered at the starting point of a move, with radius equal to its length, lies entirely in \(H\), since the anchor coordinate throughout that cube has absolute value at least \(A_R-L_R=R+1\). The target is an axis face center, so (1) gives a correlation at least \(b_R^{\mathrm{axis}}\) for each move.

There are at most seven moves after (15), hence at most eight axis connections in total after the first outward edge. Iterated GKS, with repeated intermediate spins cancelling by symmetric difference, gives

\[
G^H(v,h_R)\ge t\bigl(b_R^{\mathrm{axis}}\bigr)^8.
\tag{16}
\]

All the centers have coordinates of absolute value at most \(A_R\), and all radii are at most \(L_R\). The construction therefore uses only vertices in \(\Lambda_{A_R+L_R}=\Lambda_{5R+5}\). This proves the asserted finite-ambient version before taking any limit.

### 4.2 Joining two boundary sites

Apply (16) to \(v\) and \(v'\), and use GKS with the shared hub spin:

\[
G^H(v,v')
\ge G^H(v,h_R)G^H(h_R,v')
\ge t^2\bigl(b_R^{\mathrm{axis}}\bigr)^{16}
=\kappa_R.
\]

For \(v=v'\), the left side is one and the same bound holds. Since \(4R+5\le9R\),

\[
\kappa_R
=\frac{t^{18}}{6^{16}(4R+5)^{32}}
\ge \frac{t^{18}}{6^{16}9^{32}}R^{-32}.
\tag{17}
\]

This completes the proof of (14). The finite-volume inequality passes to the selected free state on \(H\) by ferromagnetic free exhaustion. The argument uses complete cubes outside the hole and single shared-spin GKS inequalities; it does not require an unproved position comparison in a free half-space or in \(H\).

## 5. Boundary responses retain their bulk normalization

The remaining step uses the already established exact local-density representation of [radius-cost-local-source-density.md](radius-cost-local-source-density.md), §§1–2 and 5. We recall its quantities and retain the factors that cancel.

Put \(u=0\), let \(P\subset W^c\) be an odd \(k\)-element set, and let \(f_u=g_{\{u\}\cup P}\). For the local spin defect

\[
F_W(\sigma)=
\exp\!\left(-\beta_c\sum_{e\in E(W)}
\sigma_{e^-}\sigma_{e^+}\right),
\qquad
a_W=\langle F_W\rangle>0,
\]

the selected spin state on \(H\) satisfies \(g_A^H=\langle F_W\sigma_A\rangle/a_W\).

For each fixed odd \(U\subset B_R\), define the boundary response

\[
\lambda_H(U)
=\lim_{p\to\infty}
\frac{g_{U\cup\{p\}}^H}{G(u,p)}
=\frac{\ell(F_W\sigma_U)}{a_W},
\qquad
c_H(v)=\lambda_H(\{v\}).
\tag{18}
\]

Here \(\ell\) is the established full-space odd response functional. The finite support of \(F_W\sigma_U\), at fixed \(R\), makes (18) an application of that full-space functional. No IIC or mixing theorem is assumed in the inhomogeneous graph \(H\).

The reverse Simon–Lieb argument in the preceding density note proves

\[
1\le
\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
G(u,v)c_H(v),
\qquad
\max_{v\in B_R}c_H(v)\ge c_0R^{-1}.
\tag{19}
\]

Its domain step is worth retaining: finite-volume Simon–Lieb on the exterior set gives \(tG^{\Gamma\setminus W}(z,p)\), which is at most \(G^{H_\Gamma}(v,p)\) by attaching the single retained leaf edge \(vz\). One first passes to free exhaustion at fixed \(p\), then divides by \(G(u,p)\), and then sends \(p\) to infinity. The \(O(R^2)\) cut and the full-space upper bound \(G(u,v)\le C/R\) give the second inequality in (19).

Combining (14) with GKS and (18) now gives the polynomial replacement for the earlier surface-path bound:

\[
\boxed{
\min_{v\in B_R}c_H(v)\ge c_0R^{-1}\kappa_R.
}
\tag{20}
\]

Indeed \(G^H(v,p)\ge G^H(v,v')G^H(v',p)\) for every boundary \(v'\); divide by \(G(u,p)\), take the limit, and choose a maximizer in (19).

For an odd \(U\subset B_R\) of cardinality \(j\), pair all but one of its vertices. Iterated GKS and (14), (20) give

\[
\boxed{
\lambda_H(U)
\ge c_0R^{-1}\kappa_R^{(j+1)/2}>0.
}
\tag{21}
\]

For odd \(U\subset T\subset B_R\), the same GKS product also gives

\[
\lambda_H(T)\ge g_{T\setminus U}^H\lambda_H(U).
\tag{22}
\]

All boundary vertices are in the connected exterior component. The moment \(g_{T\setminus U}^H\) is therefore positive, for example by restricting to a finite join of those vertices. No positivity is inferred by dividing by an IIC record of unknown mass.

## 6. Only the fixed number of ports pay the polynomial cost

Let \(T\subset B_R\) be an arbitrary odd boundary record, with \(s=|T|\). Apply the usual rooted Gaussian upper bound to \(g_{P\cup T}^H\), always selecting a remaining \(P\)-vertex and pairing it with another source. Stop as soon as all ports in \(P\) have been paired. Each term has the form

\[
\left(\prod_{(p,v)\in M_{PT}}G^H(p,v)\right)
\left(\prod_{(p,p')\in M_{PP}}G^H(p,p')\right)
g_{T\setminus U}^H,
\tag{23}
\]

where \(U\subset T\) contains the near endpoints of the cross pairs. Its cardinality \(j\) is odd and satisfies \(1\le j\le k\). For fixed \(j\), there are at most \(C_ks^j\) terms. The residual even moment on \(T\setminus U\) is not expanded.

This upper bound is the finite-current identity, with \(Q^{A,0}=\mu_A\otimes\mu_\varnothing\),

\[
g_AQ^{A,0}(p\leftrightarrow y)
=G(p,y)g_{A\setminus\{p,y\}}
\]

summed over \(y\in A\setminus\{p\}\), using that the source component of \(p\) contains another source. It passes to \(H\) by free exhaustion. Thus the pairing step has no lost source normalizer and introduces no hypothesis about the size of \(T\).

For every cross pair, full-space GKS and the actual full-space lower bound give

\[
G^H(p,v)\le G(p,v)
\le \frac{G(u,p)}{G(u,v)}
\le CR^2G(u,p).
\tag{24}
\]

For a port-port pair use \(G^H(p,p')\le G(p,p')\). The shared-root product satisfies

\[
\left(\prod_{p\in P_\times}G(u,p)\right)
\left(\prod_{(p,p')\in M_{PP}}G(p,p')\right)
\le f_u.
\tag{25}
\]

The root occurs \(j\) times in the spin monomials on the left. Since \(j\) is odd, their total symmetric-difference support is precisely \(\{u\}\cup P\), which proves (25) by iterated GKS.

Divide (23) by \(f_u\lambda_H(T)\), use (22), (24), (25), and then (21). Each term is at most

\[
\frac{(CR^2)^j}{\lambda_H(U)}
\le C_kR^{2j+1}\kappa_R^{-(j+1)/2}.
\]

Since \(s\le24R^2+2\le26R^2\), summing the at most \(C_ks^j\) terms over odd \(j\le k\) proves

\[
\boxed{
\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}
\le
C_kR^{4k+1}\kappa_R^{-(k+1)/2}
\le C_kR^{20k+17}.
}
\tag{26}
\]

The factor \(g_{T\setminus U}^H\) cancels before any estimate depending on \(s\) is paid. The potentially area-sized number of marks in \(T\) therefore contributes only to the \(s^j\) choice of the fixed number of cross-pair endpoints.

## 7. The complete internal density and the remaining spatial budget

For a current, write

\[
T_W=\partial(n|_{\mathbb E\setminus E(W)})\cap W.
\]

Finite partition factorization followed by fixed-source free exhaustion gives the two exact boundary masses

\[
q_W^P(T)
=Z_{\{u\}\triangle T}^{W}\,a_W
\frac{g_{P\cup T}^H}{f_u},
\qquad
\pi_W(T)
=Z_{\{u\}\triangle T}^{W}\,a_W\lambda_H(T).
\tag{27}
\]

The second law is the boundary record of the full-space root-current IIC \(\mu_{u\infty}\). Equation (21), and positivity of every even source partition in the connected cube \(W\), make every odd record \(T\subset B_R\) have positive mass. Dividing (27), and only then cancelling its common factors, gives

\[
L_P^W(T)=\frac{q_W^P(T)}{\pi_W(T)}
=\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}.
\tag{28}
\]

Under both laws, the conditional internal current given \(T\) is \(\mu_{\{u\}\triangle T}^{W}\). Moreover the complete internal counts recover the record as \(T=\{u\}\triangle\partial n_{\mathrm{in}}\). The conditional kernels therefore have disjoint parity supports, and the density on all internal counts is exactly \(L_P^W(T)\). This proves (2), using (26).

Set \(K_k^{\mathrm{poly}}(R)=C_kR^{20k+17}\), with the constant enlarged so that it is at least one. The mean-one property of the density yields the same two useful consequences as in the preceding note:

\[
\chi^2(q_W^P\Vert\pi_W)
\le K_k^{\mathrm{poly}}(R)-1,
\qquad
\chi^2(q_W^P\Vert\pi_W)
\le K_k^{\mathrm{poly}}(R)\operatorname{TV}(q_W^P,\pi_W).
\tag{29}
\]

Both distances equal the corresponding distances between the complete internal current laws. Let \(\eta_k(R,m)\) be their previously defined uniform source-IIC TV modulus for ports outside \(\Lambda_m\), and let

\[
d_{u,w}(W)=\operatorname{TV}
(\mu_{w\infty}|_{\mathcal F_W^{\mathrm{out}}},
 \mu_{u\infty}|_{\mathcal F_W^{\mathrm{out}}})
\]

for neighboring roots. Substitution in the established boundary-parity score bound gives

\[
\left|\frac{g_{\{w\}\cup P}}{g_{\{u\}\cup P}}-1\right|^2
\le
(t^{-1}-t)d_{u,w}(W)
\min\{K_k^{\mathrm{poly}}(R)-1,\,
K_k^{\mathrm{poly}}(R)\eta_k(R,m)\}.
\tag{30}
\]

The previous radius-independent obstruction still applies: one port immediately outside a face center gives density at least \(cR\) on a positive-mass record. It is consistent with (26).

The gain here is a polynomial cost for the density at every radius. The exponents in \(\kappa_R\) and \(K_k^{\mathrm{poly}}\) have not been optimized. Neither \(d_{u,w}(\Lambda_R)\) nor \(\eta_k(R,m)\) acquires a growing-window quantitative rate from this proof. Consequently (30) is not yet a mesh-first-order estimate. The lower bound (1) also supplies no upper bound of the form \(\varphi_0(\Lambda_R)=o(R)\).

## 8. Primary sources, proof scope, and attribution

The finite-cap proof was developed while checking the nearest-neighbor current reflection argument in [Aizenman–Duminil-Copin–Tassion–Warzel, Emergent Planarity, Appendix A](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), the 59-page author PDF dated March 5, 2018, PDF page indices 47–49 (zero-based), through (A.6). That appendix states a general-dimensional reflection result and proves its nearest-neighbor finite-graph case under reflection symmetry before exhaustion. Its proof uses a folded current and a first path to the site plane. The extra-left containment geometry of §1 is proved here with its own fixed-fiber count; it is not inserted into the primary theorem's stated symmetric-domain hypothesis. The paper's two-dimensional planarity and gluing conclusions are not used.

The initial candidate [Dario–Garban, Phase Transitions for the XY Model, Appendix A](https://link.springer.com/article/10.1007/s00220-025-05269-7) was read at Proposition A.2 and Remark 16, and through Propositions A.13–A.16. A.2 requires reflection-compatible domains and couplings. The radial comparison of Remark 16 is written for the infinite-volume measure. A.13 is a Nishimori-disorder long-range-order estimate; A.16, attributed there to Messager–Miracle-Solé–Pfister (1978), removes coupling phases. Those XY results are not a finite-cube Ising position theorem and are not used as such here. The original 1977 and 1978 publisher pages were accessible as previews, but their full proofs were not obtained in this investigation; no unread original theorem is imported.

The critical full-space inputs are the already used two-point lower bound and infrared upper bound; see [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), (1.6)–(1.7) and footnote 1, and the precise Simon–Lieb normalization in [source-normalized-return-flux.md](source-normalized-return-flux.md). All finite-cube lower bounds in this note are proved by §§1–3, independently of any unverified free-surface exponent.

The frozen radius-density author note was read in full at SHA256 178cd012803dac674c30259bbb8dee9975d896ac39da26aac68220db3baff952, Git blob f8353024ce6de28b683d16422696dc0a975d862f; the root investigator confirmed its publication at commit 489ce6e1328c602fc94a0fdf7f2eecde13359632. Its defect normalization, partial pairing recursion, and local-density representation are retained in §§5–7. Its old path estimate and its absence of a polynomial conclusion describe that earlier proof; the present note supplies the additional argument without modifying it.

The earlier budget note was read at SHA256 8f00c9fefd4a12eb659f5bd42bf782ca7ea85d23b4e868913739be11daa9d651, Git blob 08d00f899783503b3b47649dd83276124418fe71. A targeted search of this unit's existing notes for the finite-cap, finite-cube boundary-lower-bound, and paired-cap mechanisms found no earlier statement of the particular identity (5). This is a local provenance check, not a claim of priority in the literature.

The root investigator requested the finite-cube investigation and independently checked the invariant fiber, source-collision cases, and cube parity adjustment before this author draft was written. The source-multiplicity investigator independently checked the complete cap involution and is carrying out the separate full-document review. The reflected-multipoint investigator was also given the finite core for a targeted mathematical check. These exchanges are disclosed as collaboration; they are not presented as an already completed independent review of this document.

No mathematical checker, finite-graph enumeration, current truncation, or new broad numerical search was used. Existing frozen notes, their checkers, and their indices were not modified.
