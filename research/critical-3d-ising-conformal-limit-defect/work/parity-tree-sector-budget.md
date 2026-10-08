# Exact tree sector budget

Research date: 2026-10-08. Sum every exact two-hub response-tree sector, with arbitrary finite arm length and the full exterior partition-function ratio retained. The resulting positive certificate is at most \(Ce^{-cR}\) times the actual original collar response. Thus it remains exponentially small after critical normalization. This statement is stronger than the earlier [scalar isolation cap](../msg/parity-isolation-ensemble-cap.md): no replacement of the exact exterior ratio by \(e^{-4\sum_IJ_f}\), and no count of possible trees, enters the proof.

The argument adds quadratic Gram features on the boundary of each tree. A positive-matrix inequality gives an exponential gain. The component made of edges with feature label one still identifies the original tree, so the enlarged families for different trees remain disjoint. Averaging the actual finite parity coefficient law supplies uniformly many usable boundary edges.

The four original profiles, their independent weights, the collar \(W_R\), and the whole thermal path \(0\le s\le\beta_c/2\) remain unchanged. This is an obstruction for these exact isolated-tree sectors, not an upper bound of exponential order for the actual response or for arbitrary nonlocal Gram ensembles.

## Exact sector

First take a finite free cubic graph containing every incident edge of each tree under consideration. Assume
\[
0<J_-\le J_f\le J_+<\infty.
\tag{1}
\]
The original path uses \(J_-=\beta_c/2\) and \(J_+=\beta_c\).

For a fixed parity field \(\epsilon\), use the finite Gram expansion
\[
K_\epsilon(a,b)
=\sum_{\boldsymbol n}\kappa(\boldsymbol n)
\phi_{\boldsymbol n}(a)\phi_{\boldsymbol n}(b),
\qquad
\phi_{\boldsymbol n}(a)=\prod_f\chi_f(a)^{n_f},
\quad
\chi_f(a)=\cos\!\left(\frac{\pi d_f\cdot a}{4}\right),
\tag{2}
\]
with \(a\) uniform on \(X_\epsilon=\epsilon+2(\mathbb Z/4\mathbb Z)^V\). Its edge coefficients are
\[
\begin{array}{c|c}
\epsilon_{f_-}=\epsilon_{f_+}
&(\kappa_{f,0},\kappa_{f,1},\kappa_{f,2})
=(1,\sinh4J_f,\cosh4J_f-1)\\
\epsilon_{f_-}\ne\epsilon_{f_+}
&(\kappa_{f,0},\kappa_{f,1})
=(\cosh2J_f,2\sinh2J_f).
\end{array}
\tag{3}
\]
All coefficients are positive in their indicated label set. Write \(W_\epsilon=\mathbb E_{a,b}K_\epsilon(a,b)\), with independent uniform \(a,b\in X_\epsilon\).

Fix four distinct source marks with \(q=\sum_{i=1}^4\mathbf1_{x_i}\), and an oriented probe \(e=uv\) whose endpoints are outside the marked set. Let \(f_q(\theta)=\cos(q\cdot\theta)\) and \(g_e(\theta)=\cos(d_e\cdot\theta)\). Put
\[
S_{q,e}(a)=
\sin\!\left(\frac{\pi q\cdot a}{4}\right)
\sin\!\left(\frac{\pi d_e\cdot a}{4}\right),\qquad
\mathcal B_{q,e}(\epsilon)
=\sum_{\boldsymbol n}\kappa(\boldsymbol n)
\bigl(\mathbb E_\epsilon[S_{q,e}\phi_{\boldsymbol n}]\bigr)^2
=W_\epsilon R_{q,e}(\epsilon).
\tag{4}
\]
Write \(\mathscr R_{q,e}=\mathbb E_{\pi_J}R_{q,e}\), where \(\pi_J(\epsilon)=W_\epsilon/\sum_{\epsilon'}W_{\epsilon'}\).

Let \(T\) be a two-hub tree: its central edge is \(e\), two source arms leave each hub, the four arms meet only at their designated hubs and avoid the central edge otherwise, and its four leaves are the four marked sites. Trees are counted as edge sets, once each. The source-to-hub partition may vary. Set \(L=|E(T)|\), \(S=V(T)\), and \(I=I(S)\), the set of all lattice edges incident to \(S\). The exact tree overlap is
\[
\bigl(\mathbb E_\epsilon[S_{q,e}\phi_T]\bigr)^2
=4^{-L}\mathbf1_{\{\epsilon_u\ne\epsilon_v\}},
\qquad
\phi_T=\prod_{f\in E(T)}\chi_f.
\tag{5}
\]
This is the two-hub identity in [the response-tree proof](../msg/parity-tree-response-floor.md#two-hub-overlap).

Retain feature label one on \(T\), zero on \(I\setminus E(T)\), and arbitrary labels outside \(I\). Write \(W_{\epsilon,\mathrm{out}}\) for the vacuum Gram amplitude on the induced graph with vertex set \(V\setminus S\). Their exact contribution to (4) is
\[
\mathcal B_T(\epsilon)
=
4^{-L}
\left(\prod_{f\in E(T)}\kappa_{f,1}\right)
\left(\prod_{f\in I\setminus E(T)}\kappa_{f,0}\right)
W_{\epsilon,\mathrm{out}}\,
\mathbf1_{\{\epsilon_u\ne\epsilon_v\}}.
\]
Define its normalized vacuum average by
\[
b_T(J)=\frac{\sum_\epsilon\mathcal B_T(\epsilon)}
{\sum_\epsilon W_\epsilon}.
\tag{6}
\]
The exact \(W_{\epsilon,\mathrm{out}}/W_\epsilon\) is retained here. No scalar isolation estimate is applied.

## Complement-symmetric quadratic form

Let \(c>0\), let \(h=(h_x)_{x\in\{0,1\}^m}\) be a real vector with \(h_x=h_{\mathbf1-x}\), and set
\[
k=\begin{pmatrix}1&1\\1&1+c\end{pmatrix},
\qquad
j=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Then
\[
\boxed{
h^{\mathsf T}k^{\otimes m}h
\ge
\left(1+\frac c4\right)^{m/2}
\left(\sum_xh_x\right)^2.}
\tag{7}
\]
For \(m=0\) this is equality.

Here is a complete matrix proof for \(m\ge1\). For positive definite \(A,B\), define their geometric mean by
\[
A\#B=A^{1/2}
(A^{-1/2}BA^{-1/2})^{1/2}A^{1/2}.
\]
Conjugating the scalar functional-calculus identity
\((I+M)/2-M^{1/2}=(M^{1/2}-I)^2/2\ge0\) gives
\((A+B)/2\ge A\#B\). The geometric mean also satisfies \(XA^{-1}X=B\) and is its unique positive definite solution. This equation, or the displayed square-root formula, proves tensor multiplicativity.

Put \(K=k^{\otimes m}\) and \(J=j^{\otimes m}\). Since \(Jh=h\),
\[
h^{\mathsf T}Kh
=\frac12h^{\mathsf T}(K+JKJ)h
\ge h^{\mathsf T}(K\#JKJ)h,
\qquad
K\#JKJ=(k\#jkj)^{\otimes m}.
\]
Direct multiplication gives
\[
k\#jkj
=\frac1{\sqrt{4+c}}
\begin{pmatrix}2+c&2\\2&2+c\end{pmatrix}.
\tag{8}
\]
Its eigenvalues on the constant and antisymmetric vectors are respectively \(\sqrt{4+c}\) and \(c/\sqrt{4+c}>0\). The constant vector of the tensor product has squared norm \(2^m\) and eigenvalue \((\sqrt{4+c})^m\). Project \(h\) onto that vector and discard the nonnegative orthogonal contribution. The result is exactly (7). Signed entries of \(h\) cause no problem.

## Gain from boundary features

Choose any set \(D_T\) of boundary vertices in \(S\) such that no two are adjacent, excluding \(u,v\). For each \(v\in D_T\), choose one edge \(f_v=vw_v\) with \(w_v\notin S\). At fixed \(\epsilon\), let
\[
B_T(\epsilon)=
\{f_v:v\in D_T,\ \epsilon_v=\epsilon_{w_v}\},
\quad
c_0=\cosh(4J_-)-1>0,
\quad
r=\sqrt{1+c_0/4}>1.
\tag{9}
\]
Edges of \(B_T(\epsilon)\) permit feature label two and satisfy \(\kappa_{f,0}=1\), \(\kappa_{f,2}\ge c_0\).

Fix an outside feature configuration and put \(H(a)=S_{q,e}(a)\phi_T(a)\phi_{\mathrm{out}}(a)\). Rotating all fan angles by \(a_v\mapsto a_v+2\) for \(v\in S\) preserves \(X_\epsilon\) and \(H\). Indeed, all four sources lie in \(S\), their total charge is four, and the probe and tree edges have both endpoints in \(S\); all outside features remain untouched.

For \(f\in B_T(\epsilon)\), let \(X_f(a)=\chi_f(a)^2\in\{0,1\}\). The same rotation sends every \(X_f\) to \(1-X_f\). The signed vector
\[
h_x=\mathbb E_\epsilon[H(a)\mathbf1_{\{(X_f(a))_{f\in B_T}=x\}}]
\]
is therefore complement-symmetric. Applying (7) gives
\[
\begin{aligned}
\sum_{A\subseteq B_T(\epsilon)}
c_0^{|A|}
\left(\mathbb E_\epsilon
\left[H\prod_{f\in A}X_f\right]\right)^2
&=h^{\mathsf T}k^{\otimes |B_T|}h\\
&\ge r^{|B_T(\epsilon)|}
\bigl(\mathbb E_\epsilon H\bigr)^2.
\end{aligned}
\tag{10}
\]
The equality follows by expanding \(\prod_f(1+c_0x_fy_f)\).

Let \(\widetilde{\mathcal B}_T(\epsilon)\) be the actual Gram sum obtained by allowing labels zero or two on \(B_T(\epsilon)\), retaining label zero on every other edge in \(I\setminus E(T)\), label one on \(T\), and arbitrary outside labels. Its actual positive coefficients dominate those in (10). Summing the outside labels proves
\[
\widetilde{\mathcal B}_T(\epsilon)
\ge r^{|B_T(\epsilon)|}\mathcal B_T(\epsilon).
\tag{11}
\]

For a fixed \(\epsilon\), these expanded families for distinct trees are disjoint. In every expanded feature configuration, the component containing \(e\) in the graph of label-one edges is exactly \(T\). The added boundary labels are two, never one; every other incident edge outside \(T\) has label zero. Outside features may be arbitrary, but cannot enlarge this label-one component. Thus the feature configuration recovers \(T\) uniquely. For every finite collection \(\mathcal T\),
\[
\sum_{T\in\mathcal T}\widetilde{\mathcal B}_T(\epsilon)
\le\mathcal B_{q,e}(\epsilon).
\tag{12}
\]
These components refer only to the finite Gram labels, not to a physical current or FK cluster.

## Exact parity average

The baseline sector (6), conditional on \(\epsilon\) outside \(S\), has its \(\epsilon_S\) weight proportional to
\[
\left(\prod_{f\in E(T)}\kappa_{f,1}\right)
\left(\prod_{f\in I\setminus E(T)}\kappa_{f,0}\right)
\mathbf1_{\{\epsilon_u\ne\epsilon_v\}}.
\tag{13}
\]
The outside factor \(W_{\epsilon,\mathrm{out}}\) is independent of \(\epsilon_S\). From (3), the ratio between the same-parity and opposite-parity edge weights is \(\cosh(2J_f)\) for label one, and its reciprocal for label zero.

Condition also on every parity in \(S\setminus D_T\). The indicator in (13) is then fixed, because the two hubs were excluded. On a nonzero conditioning, the selected parities are independent: no physical edge joins two vertices in \(D_T\). Each one-site odds ratio lies between \(\cosh(2J_+)^{-6}\) and \(\cosh(2J_+)^6\). In particular, its chance to match the chosen outside neighbor is at least
\[
p_0=\frac1{1+\cosh(2J_+)^6}>0.
\]
It follows that
\[
\sum_\epsilon r^{|B_T(\epsilon)|}\mathcal B_T(\epsilon)
\ge
\gamma^{|D_T|}\sum_\epsilon\mathcal B_T(\epsilon),
\qquad
\gamma=1+p_0(r-1)>1.
\tag{14}
\]
This is an exact parity-coefficient average. It does not assert a nearest-neighbor Markov property for the vacuum parity marginal.

Sum (11)–(12) over \(\epsilon\), apply (14), and divide by the unchanged vacuum normalizer. For every finite collection,
\[
\boxed{
\sum_{T\in\mathcal T}\gamma^{|D_T|}b_T(J)
\le\mathscr R_{q,e}(J).}
\tag{15}
\]

## Boundary size for every tree

The usable boundary count does not require thin or short trees. Write
\[
D(S)=\max_{x,y\in S}\|x-y\|_\infty,
\]
and let \(\partial_E S\) denote boundary edges with one endpoint in \(S\), while \(\Gamma(S)\) denotes the vertices in \(S\) incident to such edges.

Choose a coordinate with span \(D(S)\). Since \(S\) is connected, each of the \(D(S)+1\) integer slices perpendicular to that coordinate is nonempty. A finite nonempty subset of the two-dimensional slice has at least four boundary edges inside that slice. These are distinct edges of \(\partial_E S\), so
\[
|\partial_E S|\ge4(D(S)+1),\qquad
|\Gamma(S)|\ge\frac{|\partial_E S|}{6}
\ge\frac23(D(S)+1).
\tag{16}
\]
Choose the larger cubic bipartite color class inside \(\Gamma(S)\), and remove \(u,v\) if present. This gives a set \(D_T\) of nonadjacent usable vertices with
\[
|D_T|\ge\frac{D(S)+1}{3}-2.
\tag{17}
\]
In particular this remains valid for densely folded or space-filling trees.

Let \(D_q=\max_{i,j}\|x_i-x_j\|_\infty\). Every response tree contains the four marks, so \(D(S)\ge D_q\). Equations (15)–(17) give
\[
\boxed{
\sum_{T\in\mathcal T}b_T(J)
\le
\gamma^{\,2-(D_q+1)/3}\mathscr R_{q,e}(J).}
\tag{18}
\]
No tree enumeration or arm-length truncation was used.

## Actual-state construction and exhaustion

The averaged exact sector has a bounded local spin representation, which fixes its meaning in the actual infinite-volume state. Write \(Z_G,\mu_G\) for the Ising partition function and vacuum law. Let \(H_T=G\setminus I(S)\) keep the same vertex set and delete only the incident edges. Its vertices in \(S\) are isolated. Define
\[
\mathcal K_T(\epsilon)=
\left(\prod_{f\in E(T)}\kappa_{f,1}\right)
\left(\prod_{f\in I\setminus E(T)}\kappa_{f,0}\right)
\mathbf1_{\{\epsilon_u\ne\epsilon_v\}},
\qquad
L_I=\exp\!\left(-\sum_{f\in I}J_f\sum_{j=1}^4\sigma_f^{(j)}\right).
\]
The finite partition-function identity is
\[
\boxed{
b_T(J)
=
4^{-L}\left(\frac{Z_{H_T}}{Z_G}\right)^4
\mathbb E_{\mu_{H_T}^{\otimes4}}\mathcal K_T(\epsilon)
=
4^{-L}\mathbb E_{\mu_G^{\otimes4}}
[L_I\mathcal K_T(\epsilon)].}
\tag{19}
\]
Both Ising partition functions use the same vertex set, so the ratio is independent of whether uniform or counting reference measure is chosen. The first equality follows by summing the exact \(W_{\epsilon,\mathrm{out}}\) in (6); the second is the ordinary four-replica finite deletion tilt. In particular no exterior normalizer has been bounded or discarded.

At fixed \(q,e,T,J\), the right side of (19) is a positive bounded local spin observable. It therefore defines \(b_T(J)\) in the actual critical state and its original finite-window cooling tilt. For a fixed finite collection of trees, take the outer graph large enough to contain all their incident edges. Local convergence passes (18) and (19), while
\[
\mathscr R_{q,e}
=\frac12\operatorname{Cov}^{\rm clk}_J(f_q,g_e)
\]
passes as a bounded local spin covariance. Only afterward exhaust the countable family of all finite two-hub trees by finite collections. Positivity gives monotone convergence, so (18) holds with the sum over every such tree in the full lattice. No infinite Gram-feature measure, infinite partition function, or simultaneous growing-scale limit is needed.

## Original mixed response

For the original source tuple law \(\omega_R\), all positive-weight tuples satisfy \(D_q\ge d_*R\) for some \(d_*>0\), because the fixed source supports are separated. The constants in \(\gamma>1\) are uniform on the original path by (1). Define the full exact-tree certificate
\[
\mathcal I_R^{\mathrm{tree}}(u)
=
\frac4{\bar c_R(u)}
\sum_{e\in W_R}a_e(u)
\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\sum_{T\ {\rm two\text{-}hub\ tree\ for}\ (q_{\boldsymbol x},e)}
b_T(J(u)).
\tag{20}
\]
The source mean \(\bar c_R=D_R/(2A_R)\) is the unchanged positive normalization. Each \(b_T\) is the exact retained sector, including its exterior ratio. For each fixed tuple and probe these sectors are disjoint already before their enlargement, so (20) is a valid nonnegative lower certificate for the actual response.

The exact derivative identity is
\[
\delta_R(u;W_R)
=\frac4{\bar c_R(u)}
\sum_{e\in W_R}a_e(u)
\sum_{\boldsymbol x}\omega_R(\boldsymbol x)\mathscr R_{q_{\boldsymbol x},e}(J(u)).
\]
Apply (18) term by term, retaining every original weight and the same positive denominator:
\[
\boxed{
0\le\mathcal I_R^{\mathrm{tree}}(u)
\le Ce^{-cR}\delta_R(u;W_R),
\qquad
0\le s\le\beta_c/2.}
\tag{21}
\]
This relative suppression does not use a lower bound for the cooled deficit.

The established [full-response upper bounds](parity-response-control.md#complete-response-and-entropy) give \(\delta_R(0;W_R)\le CR^2\log R\) and \(\delta_R(u;W_R)\le CR^3\) uniformly on this path; the latter follows there from the retained \(\eta_R(u)\le CR+12\log R+C\). Thus
\[
\mathcal I_R^{\mathrm{tree}}(0)\le CR^2\log R\,e^{-cR},
\qquad
\sup_{0\le s\le\beta_c/2}
\mathcal I_R^{\mathrm{tree}}(u(s))
\le CR^3e^{-cR}.
\tag{22}
\]
The physical normalized-response certificates satisfy the corresponding bounds, since \(a(s)\) is bounded above and away from zero.

## Source fan and scope

The same proof applies to the exact rooted three-arm source-fan sectors. Replace \(S_{q,e}\) by \(C_q\), use the source overlap \((\mathbb E_\epsilon[C_q\phi_T])^2=4^{-L}\), and omit the opposite-parity indicator. The component of label-one edges containing \(x_1\) recovers the fan. No hub exclusion is required in the parity average. Writing \(b_T^{\rm src}\) for (19) without that indicator gives
\[
\sum_{T\ {\rm source\ fan\ for}\ q}b_T^{\rm src}(J)
\le\gamma^{-(D_q+1)/3}\langle f_q\rangle_J^{\rm clk},
\qquad
\sum_{\boldsymbol x}\omega_R(\boldsymbol x)\sum_Tb_T^{\rm src}
\le Ce^{-cR}\bar c_R.
\tag{23}
\]
Thus the exact isolated fan ensemble captures only an exponentially small fraction of the actual source amplitude as well.

These conclusions concern the full exact sectors with label one on the selected tree, zero on all other incident edges, and arbitrary exterior features. Arbitrary fractional retention of these sectors cannot exceed their full sum. The result does not bound an ensemble with additional incident features included in its defining sector, a different connected feature geometry, or a nonlocal current construction that avoids isolation. Those are possible routes beyond this obstruction. No polynomial collar response lower bound, altered staircase, or continuum fourth-amplitude conclusion is claimed.

The [charged-leg response certificate](parity-charged-leg-response.md) uses three auxiliary charge shifts in the full Gram form, with every incident feature and the exact normalizer retained. On the unchanged staircase its explicit certificate \(z_R\le\delta_R\) satisfies \(\int_0^{\tau_R}z_R\,du\ge cR^{-6}\) and captures at least \(cR^{-7}\) of the integrated logarithmic response. This gives polynomial integrated capture by a nonisolated method; it does not give a polynomial critical-endpoint floor or a pointwise capture fraction along cooling.

## Review and provenance

The complete [proof source](../msg/parity-exact-tree-sector-cap.md) retains all twenty-three equations. The positive-matrix lemma and the exact-sector recovery mechanism were reconstructed during development by the bulk-bridge lead; the compact-contact lane also supplied an earlier matrix-lemma spot-check. Compact subsequently read and reconstructed the entire completed source in [the full-file review](../msg/parity-exact-tree-sector-review.md), with that prior contribution disclosed. The research lead separately read the complete source and review and independently reconstructed the matrix, parity weight, feature disjointness, same-vertex-set normalization, and limiting arguments, recording PASS without correction in [the root audit note](../msg/parity-exact-tree-sector-review.md#research-lead-audit).

The present consolidation retains the full proof and changes only its title, relative links, and review metadata. Its canonical transfer and both scoped pointers passed the [complete correspondence audit](../msg/parity-exact-tree-sector-review.md#canonical-transfer-addendum). The source profiles, normalization, collar, and staircase remain unchanged.
