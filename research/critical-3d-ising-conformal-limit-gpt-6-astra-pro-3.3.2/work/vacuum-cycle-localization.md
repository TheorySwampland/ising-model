# Quantitative vacuum-cycle localization under the complete selected law

Research date: 2026-10-06 UTC. Independent unit 3.3.2, interaction branch, batch 16. Repository source checkpoint: `ddff5bbf64b1068af6b1abfe727342a64bf02927`; own preceding publication: `bfe620bfd789c0d0b9aac7b5f316db4e8df96658`. This analytical manuscript is staged outside the repository for independent review. The original fixed-power, full-sequence, non-Gaussian conformal-limit proposition remains open.

## 1. Result and retained law

The complete surplus-selected law contains an original vacuum current and an original sourced current. Conditional on their actual integer total, the vacuum physical-edge parities are uniform on the simple positive support's cycle space. For a finite local edge set, projecting this cycle space gives a finite-dimensional comparison that can be averaged before removing any selection weight.

This yields a uniform native estimate: the averaged difference between the full conditional local-color law and a color law calculated from a radius \(R\) restriction of that same total is bounded, after multiplication by the native coefficient \(D_N(z)\), by
\[
C_Zz^4\eta_{E_*}(R).
\tag{VC1}
\]
Here \(\eta_{E_*}(R)\) is an odd-component escape probability under one fixed, sourceless, critical free current. It is independent of the source scale \(N\), of the selected root, and of the complete Taylor source list. Reflection switching for that single current, proved below in finite symmetric domains, gives
\[
\eta_{E_*}(R)\le \min\left\{1,\frac{C|E_*|}{1+R-r_*}\right\},\qquad R\ge r_*,
\]
when the template endpoints lie in \(\Lambda_{r_*}\). The sharper bound retains the axial two-point function at twice the escape distance. Every original exterior-total test remains in the same joint measure; all integer local counts, rather than only their parity, are covered. Source-order and radial weights have the same bound with a modified constant.

For a single edge, the previous selected bridge-detour probability is bounded by twice the same quantity. Thus the earlier fixed-law qualitative detour limit becomes an explicit power bound uniform in the changing selected law, in its native unnormalized coefficient. A power window \(R_N=N^\alpha\), \(\alpha>0\), makes the fixed-template error absolutely integrable in \(dN/N\). The result also covers growing templates with their edge-cardinality cost retained. Dependence between the remaining local total and its exterior, and the macroscopic source-position covariance, remain unestimated.

## 2. Original source normalization

First work on a finite free graph \(\Omega=(V,E)\), with positive finite couplings \(J_e\), and use
\[
w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w_J(n),\qquad g_A=Z_A/Z_0.
\]
Let \(f\ge0\), \(f\ne0\), and \(z>0\). Write
\[
Y_f=\sum_xf_x\sigma_x,\quad v_f=\langle Y_f^2\rangle,\quad
M_f(z)=\langle e^{zY_f}\rangle,
\]
\[
D_f(z)=z^2v_f-z\partial_z\log M_f(z),\qquad W_f=M_fD_f.
\tag{VC2}
\]
An even ordered occurrence list is \(P=(p_1,\ldots,p_m)\). Each index is retained even if positions coincide; its source set is \(A(P)=\triangle_j\{p_j\}\). Given \(P\), the two original colors have laws \(\mu_0\otimes\mu_{A(P)}\). Put \(T=n_0+n_1\), and let \(c_I(T)\) count all occurrences in the total component of the selected position \(p_I\). Component parity gives an even count \(c_I\ge2\). The actual selected law is
\[
d\mathscr R_{f,z}(P,I,n_0,n_1)
=\frac{z^m\prod_j f_{p_j}}{m!W_f}\,
g_{A(P)}\,[c_I(T)-2]\,
d(\mu_0\otimes\mu_{A(P)}),\qquad 1\le I\le m.
\tag{VC3}
\]
Only \(m\ge4\) has nonzero selected mass. In particular
\[
0\le c_I-2\le m-2,\qquad
0\le\sum_I(c_I-2)\le m(m-2).
\tag{VC4}
\]

For completeness, ordered-pair switching, including coincident positions, gives
\[
g_{A(P)}\Pr_{0,A(P)}(p_I\leftrightarrow p_J)
=G(p_I,p_J)g_{A(P)\triangle\{p_I\}\triangle\{p_J\}},\quad I\ne J.
\]
The identity \(\sum_I(c_I-2)=\sum_{I\ne J}1_{p_I\leftrightarrow p_J}-m\), followed by the complete Taylor sum, gives total raw mass \(z^2v_fM_f-zM_f'=W_f\). A list of four copies of one positive-source site has strictly positive mass. Hence \(W_f,D_f>0\) and (VC3) is a probability, with
\[
\frac{D_f}{W_f}=\frac1{M_f}.
\tag{VC5}
\]
No small surplus coefficient is inverted in the estimates below.

## 3. All-count conditional kernel from a physical cycle space

Fix a total \(T\) in a positive-mass record of (VC3). Let \(H(T)\) be its simple positive support graph, with physical edge set \(E^+(T)=\{e:T_e>0\}\). A vacuum split \(h=n_0\le T\) has conditional weight proportional to
\[
\prod_e\binom{T_e}{h_e}\,1_{\{\partial h=0\}}.
\tag{VC6}
\]
Indeed \(w_J(h)w_J(T-h)=w_J(T)\prod_e\binom{T_e}{h_e}\), and every factor involving the source record and the surplus in (VC3) depends only on \(P,I,T\). Those factors cancel upon conditioning. This cancellation uses the original vacuum color; it is not a statement for an arbitrary nonzero first-color source.

For every integer \(q\ge1\),
\[
\sum_{0\le h\le q,\ h\ {\rm even}}\binom qh
=\sum_{0\le h\le q,\ h\ {\rm odd}}\binom qh=2^{q-1}.
\tag{VC7}
\]
Thus the parity vector \(\omega_e=h_e\bmod2\) is uniform on
\[
\mathcal Z(T)=\ker\!\left(\partial:\mathbb F_2^{E^+(T)}\longrightarrow\mathbb F_2^V\right),
\tag{VC8}
\]
the physical cycle space. It is the simple support's cycle space, rather than the cycle space of the multigraph of individual strands. Conditional on this physical parity, the edge counts are independent, with kernels
\[
\kappa_{q,\epsilon}(h)=2^{1-q}\binom qh\,1_{\{0\le h\le q,\ h\equiv\epsilon\pmod2\}},\quad q\ge1;
\qquad\kappa_{0,0}=\delta_0.
\tag{VC9}
\]

Fix a finite set of physical edges \(E_*\), and a vertex window \(U_R\) containing all its endpoints. The total \(T_R\) keeps exactly the edges with both endpoints in \(U_R\). Let \(\pi_*\) be coordinate restriction to \(E_*\), with zeros at absent edges. Set
\[
\mathcal H_\infty(T)=\pi_*\mathcal Z(T),\qquad
\mathcal H_R(T)=\pi_*\mathcal Z(T_R).
\tag{VC10}
\]
Every cycle in the restricted support is a cycle in the full support, so
\(\mathcal H_R\subseteq\mathcal H_\infty\). These are finite-dimensional subspaces of \(\mathbb F_2^{E_*}\). Define
\[
d_R(T)=\dim\mathcal H_\infty(T)-\dim\mathcal H_R(T),\qquad 0\le d_R\le |E_*|.
\]

The full local count kernel \(K_{\infty,T}\) is obtained by drawing a uniform parity vector in \(\mathcal H_\infty(T)\), then applying the product kernel (VC9) on \(E_*\). This follows because a linear map from a finite vector space has equally sized fibers. Define \(K_{R,T}\) by the same construction with \(\mathcal H_R(T)\). This is precisely the local count marginal of a vacuum coloring of the restricted total \(T_R\). Its sourced local color is always \(T|_{E_*}-h\); no total count is changed.

The parity-conditioned kernels in these two laws coincide, and their supports for different parity vectors are disjoint. Therefore the complete count kernels satisfy the exact formula
\[
\boxed{\quad
\|K_{\infty,T}-K_{R,T}\|_{\rm TV}
=1-2^{-d_R(T)}=:\delta_R(T).
\quad}
\tag{VC11}
\]
The convention is total variation equal to half the \(\ell^1\) distance. The directed relative entropy is also exact:
\[
\operatorname{KL}(K_{R,T}\|K_{\infty,T})=d_R(T)\log2.
\tag{VC12}
\]
The reverse relative entropy is infinite whenever \(d_R>0\). This is a support fact and does not imply a failure of the bounded total-variation comparison.

## 4. A cycle deficit is witnessed by an escaping original vacuum component

For a vacuum current \(n_0\), let \(\omega(n_0)\) be its odd physical-edge graph. Define
\[
\mathcal A_{E_*,R}(n_0)=
\{\text{an odd component containing an odd edge of }E_*
\text{ has a vertex outside }U_R\}.
\tag{VC13}
\]
An empty odd-edge intersection gives a false event. This event is measurable from finitely many edge parities: a path is stopped at its first exit from the finite window. It does not require exploring its full exterior component.

Suppose \(\pi_*\omega(n_0)\notin\mathcal H_R(T)\). If every odd component meeting an odd edge of \(E_*\) stayed inside \(U_R\), the union of those components would be an even subgraph of \(T_R\), whose restriction to \(E_*\) equals \(\pi_*\omega(n_0)\). Each component has even degree at each vertex because \(\partial n_0=0\). That contradicts the assumed nonmembership. Consequently
\[
\{\pi_*\omega(n_0)\notin\mathcal H_R(T)\}\subseteq\mathcal A_{E_*,R}(n_0).
\]
The conditional probability of the event on the left equals
\(1-|\mathcal H_R|/|\mathcal H_\infty|=\delta_R(T)\). Thus
\[
\boxed{\quad
\delta_R(T)
\le \Pr(\mathcal A_{E_*,R}(n_0)\mid P,I,T).
\quad}
\tag{VC14}
\]
This is an inequality for the original coloring of the original total. Its proof does not add an independent vacuum to that total, change the exterior marginal, or invoke independence of a local color and the total.

## 5. Complete native averaging

Return to the prescribed infinite-volume critical free nearest-neighbor state on \(\mathbb Z^3\), with the fixed-source passage justified in section 9. Fix a finite edge template \(E_*\) with endpoints in \(\Lambda_{r_*}\). For each selected root \(u=p_I\), translate the template and use \(U_R=u+\Lambda_R\), \(R\ge r_*\). Let
\[
\eta_{E_*}(R)=\mu_0(\mathcal A_{E_*,R}).
\tag{VC15}
\]
The free vacuum current \(\mu_0\) is translation invariant, so the translated event has the same probability for every \(u\). If finitely many template orientations are allowed, replace \(\eta_{E_*}\) by their maximum. No averaging over the selected root is needed to establish this identity.

Multiply (VC14) by the actual selected measure and by \(D_f\). In the raw expression (VC3), apply \(c_I-2\le m-2\). The original vacuum and sourced currents are independent at each fixed list. After this upper bound, the event in (VC13) reads only the vacuum current, and its probability is (VC15), independent of the list. Therefore
\[
\begin{aligned}
D_fE_{\mathscr R_{f,z}}\delta_R(T)
&\le D_fE_{\mathscr R_{f,z}}1_{\mathcal A_{p_I+E_*,R}(n_0)}\\
&\le\frac{\eta_{E_*}(R)}{M_f(z)}
\sum_{\substack{m\ge4\\m\ {\rm even}}}
\frac{z^m}{m!}\,m(m-2)\langle Y_f^m\rangle.
\end{aligned}
\tag{VC16}
\]
There is no claim that the vacuum marginal under the selected law itself is unweighted. Independence is used only in the raw fixed-list law after retaining a pointwise majorant for the selection bias.

The complete pairing bound is
\(\langle Y_f^{2j}\rangle\le(2j-1)!!v_f^j\). It can be obtained by selecting a partner for one source occurrence in its even component, switching, and iterating over all distinct occurrence indices. Repeated positions cause no change. With \(x=z^2v_f/2\),
\[
\sum_{j\ge2}(2j)(2j-2)\frac{x^j}{j!}
=4x^2e^x=z^4v_f^2e^{z^2v_f/2}.
\]
Thus the finite complete series gives
\[
\boxed{\quad
D_fE_{\mathscr R_{f,z}}\delta_R(T)
\le
\eta_{E_*}(R)\frac{z^4v_f^2e^{z^2v_f/2}}{M_f(z)}.
\quad}
\tag{VC17}
\]
In the exact Gaussian normalization
\[
f_N(x)=V_N^{-1/2}e^{-|x|^2/(2N^2)},\qquad
V_N=\Big\langle\Big(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\Big)^2\Big\rangle,
\]
one has \(v_{f_N}=1\) and \(M_N\ge1\). Hence
\[
D_NE_{\mathscr R_{N,z}}\delta_R(T)
\le z^4e^{z^2/2}\eta_{E_*}(R),
\quad N\ge1,\quad z>0.
\tag{VC18}
\]
All real source scales \(N\) are allowed.

## 6. The actual joint law and every original exterior test

Keep the complete original occurrence record, selected index, and actual integer total as a base record \(\mathcal B=(P,I,T)\). Let \(\mathfrak Q\) be their original selected law together with the local color counts. Its local conditional kernel is \(K_{\infty,T}\). Define \(\mathfrak Q_R\) by keeping exactly the same base marginal \(\mathscr R^{\rm tot}\) and replacing only that conditional color kernel by \(K_{R,T}\). Then disintegration of total variation gives
\[
\|\mathfrak Q-\mathfrak Q_R\|_{\rm TV}
=E_{\mathscr R^{\rm tot}}\delta_R(T).
\tag{VC19}
\]
Pushing both laws to the original exterior total, the source record, and the local counts can only decrease this distance. Their exterior-total marginals agree exactly, before any estimate.

Let \(F(P,I,h,T|_{p_I+E_*}-h)\) be a measurable local color test with \(|F|\le a\). Dependence on the original source record is permitted as a parameter. Define its full and local conditional averages
\[
\overline F_\infty(\mathcal B)=K_{\infty,T}F,\qquad
\overline F_R(P,I,T_R)=K_{R,T}F.
\]
For every bounded original-total test \(J(\mathcal B)\), \(|J|\le b\), (VC11) gives pointwise
\[
|\overline F_\infty-\overline F_R|\,|J|
\le2ab\delta_R(T).
\]
Equations (VC17) and the tower property therefore prove
\[
\boxed{\quad
D_fE_{\mathscr R^{\rm tot}}
\bigl[|\overline F_\infty-\overline F_R|\,|J|\bigr]
\le2ab\eta_{E_*}(R)
\frac{z^4v_f^2e^{z^2v_f/2}}{M_f(z)}.
\quad}
\tag{VC20}
\]
In particular the same right side bounds
\[
D_f\left|E_{\mathscr R}[FJ]-E_{\mathscr R^{\rm tot}}[\overline F_RJ]\right|.
\tag{VC21}
\]
Here \(J\) can read all original exterior integer counts, every source occurrence, and the selected index. It may also contain an indicator restricting those records; no probability of that event is divided out. For covariances centered under the original selected law, apply the bound to \(J-E_{\mathscr R^{\rm tot}}J\), whose norm is at most \(2b\). This supplies the same inequality with \(4ab\) in place of \(2ab\).

There is also a controlled directed entropy for the joint laws:
\[
\operatorname{KL}(\mathfrak Q_R\|\mathfrak Q)
=(\log2)E_{\mathscr R^{\rm tot}}d_R(T)
\le2|E_*|(\log2)E_{\mathscr R^{\rm tot}}\delta_R(T).
\tag{VC22}
\]
The last inequality uses \(d_R\le |E_*|\) and \(\delta_R\ge\tfrac12\) on \(d_R>0\). Thus the same native prefactor makes this directed entropy vanish uniformly. The reference in (VC19) still contains the actual local total and its dependence on the exterior. These estimates do not make it a product measure.

## 7. Source-order weight, radial weight, and a single bridge

Put
\[
Q_N(P)=\sum_{j=1}^m|p_j|^2/N^2,\qquad
k_N=\tfrac12\partial_{\log N}\log V_N,\qquad
a_N(u)=|u|^2/N^2-k_N.
\]
For \(\theta\ge0\), multiplication of the complete raw coefficient by
\(e^{\theta m+Q_N/4}\) replaces \(z,f_N\) by
\[
\tau=e^\theta z,\qquad
g_N(x)=V_N^{-1/2}e^{-|x|^2/(4N^2)}.
\]
The denominator in (VC16) remains the original \(M_N(z)\). The pointwise cycle estimate is unchanged. Consequently
\[
\begin{aligned}
D_NE_{\mathscr R_{N,z}}
\bigl[e^{\theta m+Q_N/4}\delta_R(T)\bigr]
&\le\eta_{E_*}(R)
\frac{\tau^4v_{g_N}^2e^{\tau^2v_{g_N}/2}}{M_N(z)}\\
&\le C_{Z,\theta}z^4\eta_{E_*}(R),\quad0<z\le Z.
\end{aligned}
\tag{VC23}
\]
The native Gaussian bounds needed here are \(v_{g_N}\le8\) and \(0\le k_N\le3\). A short derivation retaining every lattice Fourier alias is as follows. Exact Poisson summation gives
\[
\widehat w_N(k)=(\sqrt{2\pi}N)^3\sum_{j\in\mathbb Z^3}e^{-N^2|k+2\pi j|^2/2}.
\]
Every term is nonnegative, so \(\widehat w_{\lambda N}\le\lambda^3\widehat w_N\) for \(\lambda\ge1\), and \(\partial_{\log N}\widehat w_N\le3\widehat w_N\). Integrate their squared consequences against the positive spectral measure of the stationary covariance to get \(V_{\lambda N}\le\lambda^6V_N\) and \(\partial_{\log N}V_N\le6V_N\). The real-space expression with nonnegative two-point correlations has nonnegative derivative. Set \(\lambda=\sqrt2\) to get the claimed bounds.

Since \(|a_N(p_I)|\le Q_N+3\le C e^{Q_N/4}\), (VC23) implies
\[
D_NE_{\mathscr R_{N,z}}
\bigl[(1+|a_N(p_I)|)\delta_R(T)\bigr]
\le C_Zz^4\eta_{E_*}(R).
\tag{VC24}
\]
Any fixed power of \(m\) and \(1+Q_N\) can likewise be included, using an exponential source-order weight and a smaller share of the cloud exponential. The bound in (VC20) therefore holds with such factors multiplying its integrand, when the corresponding right side is changed as in (VC23) or (VC24). No source-order cutoff, good-event normalizer, or inverse \(D_N\) occurs.

For the single-edge template \(E_* =\{e_*\}\), let \(e=p_I+e_*\). The projected cycle space is one-dimensional exactly when \(e\) is a nonbridge of the relevant simple positive support. Hence
\[
\delta_R(T)=\tfrac12 1_{\mathsf B_{e,R}},
\tag{VC25}
\]
where \(\mathsf B_{e,R}\) is the original detour event: \(T_e>0\), the endpoints connect in the full support without \(e\), and they do not connect in the restricted support without \(e\). Equations (VC18), (VC23), and (VC24) give
\[
\boxed{\quad
D_NE_{\mathscr R_{N,z}}
\bigl[e^{\theta m+Q_N/4}1_{\mathsf B_{e,R}}\bigr]
\le2C_{Z,\theta}z^4\eta_{\{e_*\}}(R).
\quad}
\tag{VC26}
\]
For the local sourced parity score \(q_e=t\) on even counts and \(q_e=t^{-1}\) on odd counts, \(t=\tanh\beta_c\), the full and restricted conditional means satisfy the earlier exact identity
\[
|\psi_e(T)-\psi_{e,R}(T_R)|
=\frac{t^{-1}-t}{2}1_{\mathsf B_{e,R}}.
\tag{VC27}
\]
Combining (VC26) and (VC27) gives a uniform, native weighted bound for this particular score with the same original exterior test retained.

## 8. A reflected single-current estimate gives a rate

### 8.1 A finite reflection identity, with all current counts retained

Let \(H=\{x_i=h\}\), with \(h\in\mathbb Z\), be a coordinate plane, and let \(\mathcal R_H\) be reflection in that plane. Take a finite free nearest-neighbor graph \(\Omega\subset\mathbb Z^d\) invariant under this reflection and use the same positive coupling on each mirrored edge pair. The homogeneous Ising coupling \(\beta>0\) is one such choice. Partition its edges into \(E_-\), \(E_+\), and \(E_0\): an edge belongs to \(E_-\) if at least one endpoint is strictly to the left of \(H\), to \(E_+\) if at least one endpoint is strictly to its right, and to \(E_0\) if both endpoints lie in the plane. These sets are disjoint and exhaustive. This uses that the plane passes through lattice vertices and the graph has nearest-neighbor edges; there is no edge joining a strict-left vertex directly to a strict-right vertex.

For one current \(n\), write its three restrictions as \(n_-,n_+,c\). Fold the first two restrictions into the left half-space including the plane:
\[
M_H(n)=n_-+\mathcal R_H(n_+).
\tag{VC33}
\]
The plane current \(c\) is retained separately and is not included in this folded multigraph. For a vertex \(x\) strictly left of the plane, the following is a finite, exact identity:
\[
\boxed{\quad
Z_{\Omega}^{\varnothing}
\bigl[x\longleftrightarrow H\text{ in }M_H(n)\bigr]
=Z_{\Omega}^{\{x,\mathcal R_Hx\}}.
\quad}
\tag{VC34}
\]

Here is a direct proof. Fix the plane counts \(c\) and all folded counts \(M\). Label the \(M_e\) strands at each folded edge. Assign each strand a left color or a reflected-right color. If the left count is \(a_e\), the number of assignments is \(\binom{M_e}{a_e}\), and the sum of their common weights reproduces the full original count weight, since
\[
\frac{J_e^{a_e}}{a_e!}\frac{J_e^{M_e-a_e}}{(M_e-a_e)!}
=\frac{J_e^{M_e}}{M_e!}\binom{M_e}{a_e}.
\]
Thus for fixed \(c,M\), each labeled assignment has exactly the common weight \(w(c)\prod_e J_e^{M_e}/M_e!\). This statement uses equality of mirrored couplings, and sums over every nonnegative integer count.

If \(M\) connects \(x\) to the plane, choose a deterministic simple strand path \(\Gamma\) from \(x\) to its first plane vertex. The choice reads only the folded labeled multigraph, never its colors. Reverse the left/right color of every strand on \(\Gamma\). At an off-plane internal path vertex, the parity of each color changes twice. At \(x\), each color's parity changes once; unfolding changes the original source parity at \(x\) and at \(\mathcal R_Hx\). At the plane endpoint, the recolored strand still contributes to the same original vertex, so its total parity does not change. The plane counts \(c\) also stay unchanged. This gives a weight-preserving involution between source-free assignments and assignments with exactly the two sources \(x,\mathcal R_Hx\), at each fixed \(c,M\) with the plane connection.

If \(M\) has no path from \(x\) to the plane, no assignment with those two original sources can exist. Indeed its left-color restriction to the finite folded component of \(x\), which has no plane vertex, would have exactly one odd-degree vertex. The finite handshake identity excludes that. Equivalently, an original current with two sources connects those sources in its positive support, and a path from \(x\) to \(\mathcal R_Hx\) must first reach the plane. Summing the involution over all \(c,M\) proves (VC34). There is no cutoff on strand counts and no independence assertion between the two halves of the original current.

Dividing (VC34) by the vacuum partition function gives
\[
\mu_{\Omega,0}
\bigl[x\longleftrightarrow H\text{ in }M_H(n)\bigr]
=G_\Omega(x,\mathcal R_Hx)
\le G(x,\mathcal R_Hx).
\tag{VC35}
\]
The last step is ferromagnetic monotonicity from a finite free domain to the prescribed full free state. Any original positive-support path from \(x\) to the plane, stopped at its first plane hit, lies in \(n_-\) and hence in \(M_H(n)\). This inclusion concerns the positive support of one original sourceless current.

### 8.2 Finite first-exit cylinders and the critical three-dimensional bound

Write \(\Lambda_r=\{x\in\mathbb Z^3:|x|_\infty\le r\}\), and let \(q(r)=G(0,re_1)\) for integer \(r\ge1\). Fix such an integer \(r\). If the positive component of the origin reaches \(\partial\Lambda_r\), a path stopped at its first cube-boundary hit ends on one of the six planes \(H_{i,\epsilon}=\{x_i=\epsilon r\}\). Each corresponding event can be defined by a path entirely inside the finite cube, stopped also at its first hit of that plane. It is a finite-edge cylinder event, and is contained in the folded plane-hit event for \(H_{i,\epsilon}\).

For one face, exhaust \(\mathbb Z^3\) by finite free domains symmetric about its plane and containing \(\Lambda_r\). Apply (VC35) in each domain. Pass only the fixed first-exit cylinder event to the free-current local limit; the two-point upper bound is already the full-state value \(q(2r)\). Repeat for the six faces and take a union bound. This proves
\[
\boxed{\quad
\mu_0\bigl(0\longleftrightarrow\partial\Lambda_r
\text{ in the positive support of }n_0\bigr)
\le\min\{1,6q(2r)\}\le\frac{C}{r}.
\quad}
\tag{VC36}
\]
The last inequality is the critical nearest-neighbor infrared upper bound \(G(0,x)\le C/(1+|x|)\) in \(d=3\). No convergence of an infinite folded-plane event is used, and no equality for such an event is asserted. The folding identity is finite combinatorics and has no dimension restriction; the infrared step here uses \(d=3\) and \(\beta=\beta_c\). The same argument in \(d\ge3\) gives \(2d\,q(2r)\le C r^{2-d}\) for \(\beta\le\beta_c\). Nothing here estimates an arm in the union of two sourceless currents.

Now suppose the finite template endpoints lie in \(\Lambda_{r_*}\), with \(r_*\) a nonnegative integer. Choose one endpoint \(a_e\) of each edge \(e\in E_*\). On the escape event for an odd component containing that edge, the positive component of \(a_e\) reaches distance at least \(\ell=\lfloor R-r_*\rfloor+1\) from \(a_e\). Translation invariance, (VC36), and a union bound over the template edges imply
\[
\boxed{\quad
\eta_{E_*}(R)
\le\min\{1,6|E_*|q(2\ell)\}
\le\min\left\{1,\frac{C|E_*|}{1+R-r_*}\right\},
\quad R\ge r_*,\quad\ell=\lfloor R-r_*\rfloor+1.
\quad}
\tag{VC37}
\]
For a unit edge with an endpoint at the selected root, an escaping component contains that root itself. Hence at integer \(R\ge1\) the simpler sharper expression \(\eta_{\{e_*\}}(R)\le\min\{1,6q(2R)\}\) is available directly. Odd connectivity is only a subset of the positive-support connection used in (VC36).

### 8.3 Native logarithmic integrability and growing templates

In particular
\[
\eta_{E_*}(R)\downarrow0.
\tag{VC28}
\]
Equations (VC18), (VC23), and (VC37) prove, with the actual selection and the full original exterior still retained,
\[
\sup_{\substack{N\ge1\\0<z\le Z}}
z^{-4}D_NE_{\mathscr R_{N,z}}
\bigl[e^{\theta m+Q_N/4}\delta_R(T)\bigr]
\le C_{Z,\theta}\min\left\{1,\frac{C|E_*|}{1+R-r_*}\right\}
\underset{R\to\infty}{\longrightarrow}0.
\tag{VC29}
\]
For a fixed template and every \(\alpha>0\), this gives an \(O(z^4N^{-\alpha})\) bound at \(R_N=\lfloor N^\alpha\rfloor\), for all sufficiently large \(N\). Its integral against \(dN/N\) is finite. Equations (VC20), (VC23), and (VC24) retain this rate with every bounded original-total test \(J\), the source-order weight, and the radial factor \(1+|a_N(p_I)|\). Equations (VC25)–(VC27) give the same rate for the selected single-edge detour and its local conditional score. The estimate concerns the native coefficient \(D_N\) times the selected expectation; it does not bound \(D_N^{-1}\).

The tail-moment interpretation can also be stated exactly. Let \(L_{E_*}(n_0)\) be the maximum \(\ell^\infty\) radius of the odd components containing odd template edges, with the empty maximum set to zero. For \(R\ge r_*\), \(\eta_{E_*}(R)=\Pr(L_{E_*}>R)\). Tonelli and (VC37) imply, whenever \(R_0\ge\max(1,2r_*)\),
\[
\int_{R_0}^{\infty}\eta_{E_*}(R)\frac{dR}{R}
=E_{\mu_0}\log^+(L_{E_*}/R_0)
\le\frac{C|E_*|}{R_0}<\infty.
\tag{VC30}
\]
Consequently, if \(N_0^\alpha\ge\max(1,2r_*)\),
\[
\int_{N_0}^{\infty}\eta_{E_*}(N^\alpha)\frac{dN}{N}
=\frac1\alpha E_{\mu_0}\log^+(L_{E_*}/N_0^\alpha)
\le\frac{C|E_*|}{\alpha N_0^\alpha}.
\tag{VC31}
\]
Taking integer floors changes only harmless radius comparisons and the lower finite interval. These moment bounds follow from the quantitative reflection estimate, not from almost-sure finiteness of the component alone.

For a template growing inside \(\Lambda_s\), its edge-cardinality cost remains explicit. Define \(\eta_1(r)=\max_{i=1,2,3}\mu_0(\mathcal A_{\{\{0,e_i\}\},r})\). The elementary translation union bound is
\[
\eta_{E_*}(R)\le\min\{1,\ |E_*|\eta_1(R-s-1)\},\qquad R>s+1.
\tag{VC32}
\]
More directly, (VC37) with \(r_*=\lceil s\rceil\) gives \(\eta_{E_*}(R)\le C|E_*|/R\) for \(R\ge2(s+1)\). A nearest-neighbor template contained in \(\Lambda_s\) has at most \(C(s+1)^3\) edges. Thus \(s_N\le CN^\gamma\) and \(R_N=\lfloor N^\alpha\rfloor\), with \(0\le3\gamma<\alpha\), give a native error of order \(z^4N^{3\gamma-\alpha}\), again integrable in \(dN/N\). The norms of any tests that themselves depend on a growing template must still be retained as in (VC20); no bound for arbitrary exponentially growing test norms is asserted.

Color localization leaves a local function of the actual total. That local total can remain dependent on the exterior and on the macroscopic source record. In particular the exact pair-Palm radial flow's first covariance factor is the source position, and its second factor is a connectivity observable of the actual total. Both are functions of the base record alone: their joint distribution and covariance are exactly unchanged when the conditional color kernel is replaced. Thus (VC20) closes the microscopic-color comparison while supplying no estimate of that total/source covariance. The fixed pure-power amplitude integral is also a separate unsolved condition.

## 9. Finite-source passage before the complete Taylor sum

All algebraic identities (VC6)–(VC14) are first finite-graph statements. There is no infinite product of strand factors, no infinite cycle-rank subtraction, and no newly postulated infinite-volume conditional density.

Fix \(N,z,R\), a finite spatial source cutoff with the original coefficient \(V_N^{-1/2}\), and then one finite occurrence list. Take free-box exhaustion. The published critical fixed-finite-source current passage provides local convergence and absence of infinite positive components in \(n_0+n_{A(P)}\). For each of the finitely many endpoints of the translated template and each source-occurrence location, record its full total component, its integer counts, and all zero crossing counts. Each fixed finite record is a cylinder event. The limiting component record has total mass one on a countable family of finite records. Finite-family truncation therefore passes bounded functions of the projected full cycle space and the surplus \(c_I-2\), as well as the local space \(\mathcal H_R\), to the limit.

For a bounded cylinder test of the original total and source record, this argument passes the conditional-kernel identity and (VC14). Equality of the resulting finite measures, extended from cylinders by the monotone-class theorem, gives the full local conditional kernel against every bounded original-total test. It does not claim direct weak convergence of an arbitrary nonlocal test in finite volume. Formula (VC19) can then be formed directly from the limiting base measure and its kernels, and its total-variation identity follows by disintegration on the countable local count space.

The escape event (VC13) is a finite-window parity event. Thus its finite-volume vacuum probability converges to (VC15) for every fixed selected root. At the finite source cutoff there are finitely many possible selected locations, so no uniform-in-location finite-volume claim is needed. In particular this passage does not assume that a finite-volume odd-component event is stochastically dominated by its infinite-volume counterpart.

Only after the fixed-list, fixed-window infinite-volume law has been constructed is the full Taylor sum and then the spatial source cutoff removed. Its nonnegative coefficients are bounded by the complete pairing majorant in (VC16)–(VC17). Every fixed power of the source order has a finite exponential-series majorant. The same source enlargement used in (VC23), with \(v_{g_N}\le8\), controls the radial weights and Gaussian spatial tails. Positive coefficient convergence and these majorants justify the passage, including signed bounded tests by absolute domination. The limiting source list is finite almost surely. There is no invocation of nonpercolation uniformly in a growing source cardinality.

All parameters remain fixed during these steps. Translation invariance of the final free vacuum law is used only after its construction. The uniform-in-\(N\) inequality follows from the final exact Gaussian bounds. The quantitative estimate in (VC29) is then a consequence of the single-current reflection bound (VC37). Its separate infinite-volume passage in section 8.2 uses only fixed first-exit cylinders, before choosing a growing radius.

## 10. Source and proof scope

The following own-unit files were read completely at the preceding publication and reconstructed for the statements used here:

* `work/total-fiber-capped-interaction.md`, 37,571 bytes, Git blob `7110980745bd65e1ec35e45b35b5dc6b9dcdc9c7`: original selected law, physical cycle-space coloring, Gaussian complete-source bound, and fixed-source passage. The required normalization, parity pushforward, Gaussian estimate, and source-order sum are independently derived above.
* `work/review-total-fiber-capped-interaction.md`: full independent review read; its verdict is not a proof premise.
* `work/review-interaction-source.md`: full source audit read for the distinct finite interaction and colored-separator limitations. No new theorem of a peer unit is adopted through that audit.
* `work/pair-palm-signed-flow.md`: full proof read to check that color localization does not estimate its remaining macroscopic position covariance. No new pair-Palm decay assertion is made here.
* `AGENTS.md`, own `ENTRY.md`, and own `input/problem.md`: read in full. `AGENTS2.md` was not read.

The primary material was freshly read in Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi4 models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the full definitions and switching discussion in section 3.1, equations (3.1)–(3.9), and section 3.2 through (3.14). In particular footnote 3 and the paragraph around (3.10) state the fixed-finite-source critical free-current passage and absence of infinite positive paths in a two-current union. Their underlying critical-continuity theorem is a retained deep published input, not reproved here. No four-dimensional mixing rate, bubble exponent, or limiting theorem is transported to three dimensions.

The quantitative input was read directly in Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). The precise read scope is the current definitions in section 2.1, the complete involution proof of Lemma 2.2, the folded-edge definitions at the beginning of section 2.2, all of Lemma 2.3 and its proof, and all of Lemma 2.4 and its proof, especially equations (2.12)–(2.14). Lemma 2.4 explicitly assumes \(d\ge3\) and \(\beta\le\beta_c\); its reflection argument therefore applies in the present dimension. The required vacuum specialization of Lemma 2.3 is independently reconstructed in (VC33)–(VC35), including plane geometry, source parity, and complete integer weights. The infrared bound recalled in that paper's equation (1.6) is retained as a published input. Section 8.2 supplies its own finite-cylinder passage and needs no infinite folded-event continuity claim.

The folding observation was first located through [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), whose relevant folded-current definitions and Lemma 5.16 relation were inspected. Its stated high-dimensional scope was not transferred to this problem; the original \(d\ge3\) argument above was then opened and checked. A bounded search also surfaced the 2025 general graphical-coupling paper and the March 2026 supercritical loop/current mixing paper. Their abstracts are discovery context only. No uninspected theorem from these papers is used, and no claim of a complete current literature survey is made.

The new contribution here is (VC14) averaged in the complete original selected law, with the exact quartic source-order cancellation in (VC16), all-count joint consequences (VC19)–(VC29), and the resulting native \(R^{-1}\) estimates after the reflected single-current bound is inserted. The uniform cycle-space mechanism itself is elementary and does not claim priority over the general theory of uniform even subgraphs or reflected currents. The theorem preserves the actual total and its entire exterior marginal; it proves no independence of the surviving local total from that exterior.

## 11. Execution and next estimate

The derivation is analytical. No mathematical executable, finite graph enumeration, current-count truncation, scaling fit, or simulation was run. Any byte hashes are source-identity metadata. All new artifacts are staged outside the repository; every other unit remains read-only and equal status.

The first frozen draft established only the fixed-vacuum modulus and identified a logarithmic radius moment as the missing quantitative input. Its SHA256 was `9047bc79a9f639a320b5a9dd7da8e7d6e58631f3bb7eabe6ff2a0bf4bedc02b3` (26,188 bytes; Git blob `c12ee80e629cba0504be8c9589b2eafa86431eb2`). The subsequent primary-source audit supplied the finite reflected-current argument. This revision closes that particular moment requirement by (VC36)–(VC37), rather than deriving a rate from qualitative nonpercolation.

The original problem remains open. The new estimate removes the changing selected source law from the localization error and gives a logarithmically integrable power rate while retaining every original exterior-total test. The surviving obstruction is an estimate of the actual local-total/exterior dependence or the macroscopic source-position covariance in the native flow. The fixed pure-power amplitude integral, full-sequence uniqueness, non-Gaussianity, and conformal covariance are not established by this localization theorem.
