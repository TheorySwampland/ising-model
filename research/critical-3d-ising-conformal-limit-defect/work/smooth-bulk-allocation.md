# Smooth bulk bridge through spatial allocation

Research date: 2026-10-08. This note uses the allocation mechanism developed for the twist fold to obtain a four-source lower certificate in the **ordinary, undefected, free-boundary Ising ferromagnet**. Every source leg is independently summed. Its right side contains only two-source FK connection events in random induced half-graphs, not a bulk fourth cumulant.

The finite theorem is unconditional. A positive critical-scale value of the geometric certificate has not been proved. Finite allocation strictness, twist-vector estimates, and microscopic repeated-site terms are not asserted to imply bulk non-Gaussianity.

## Ordinary bulk fold

Let a finite cubic box be symmetric about a bond plane, with free boundary, zero field, and coupling \(\beta>0\). Fold its halves into \(H=(W,E_H)\), with spins \(\sigma,\tau\). The weight is

\[
\exp\left[\beta\sum_{uv\in E_H}(\sigma_u\sigma_v+\tau_u\tau_v)
+\sum_{u\in W}h_u\sigma_u\tau_u\right],
\tag{1}
\]

where \(h_u=\beta\) on the folded boundary and zero elsewhere. This is the original ferromagnet, not a twisted state.

Set \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), and \(\mathcal A=\{u:s_u\ne0\}\). The allocation law is

\[
\pi(\mathcal A)\propto Z_{H[\mathcal A],2\beta}Z_{H[\mathcal A^c],2\beta}
\exp\left(2\sum_{u\in\mathcal A}h_u\right).
\tag{2}
\]

It is FKG by [the allocation theorem](replica-localization.md). Given \(\mathcal A\), the two colors are independent free zero-field ferromagnets on the induced graphs at coupling \(2\beta\).

Choose four nonnegative profiles \(f_1,\ldots,f_4\) on \(W\), and define

\[
A_i=\sum_uf_i(u)\sigma_u,\quad B_i=\sum_uf_i(u)\tau_u,\quad
S_i=(A_i+B_i)/2,\quad D_i=(A_i-B_i)/2.
\tag{3}
\]

The \(B_i\) are the spatial reflections of the \(A_i\), in the same original model. The profiles may have mutually disjoint supports. Put

\[
F_{ij}(\mathcal A)=\mathbb E[S_iS_j\mid\mathcal A]
=\sum_{x,y\in\mathcal A}f_i(x)f_j(y)G_{\mathcal A,2\beta}(x,y),
\qquad
G_{kl}(\mathcal A)=\mathbb E[D_kD_l\mid\mathcal A].
\tag{4}
\]

Ferromagnetic correlation monotonicity makes \(F_{ij}\) nonnegative and increasing, and \(G_{kl}\) nonnegative and decreasing.

## Connected identity

Define \(\mathfrak D_{ij|kl}=-\operatorname{Cov}_\pi(F_{ij},G_{kl})\ge0\). Conditional color independence and zero conditional means give

\[
\mathbb E[S_iD_j]=0,\qquad
\boxed{\mathfrak D_{ij|kl}=-\kappa(S_i,S_j,D_k,D_l).}
\tag{5}
\]

Both crossed mixed two-point factors vanish. This particular allocation covariance is already a connected four-linear-field quantity; it is not the full slack in the microscopic vector product bound.

Let \(K_I\) denote the original-model fourth cumulant with argument \(i\) equal to \(B_i\) if \(i\in I\), and \(A_i\) otherwise. Reflection gives \(K_I=K_{I^c}\). Multilinearity yields the identity retaining every reflected connected term,

\[
8\mathfrak D_{12|34}
=-K_\varnothing-K_{\{1\}}-K_{\{2\}}+K_{\{3\}}+K_{\{4\}}
-K_{\{1,2\}}+K_{\{1,3\}}+K_{\{1,4\}}.
\tag{6}
\]

Summing all six choices \(P\subset\{1,2,3,4\}\), \(|P|=2\), cancels the one-reflected terms:

\[
\boxed{4\sum_{|P|=2}\mathfrak D_{P|P^c}
=K_{\{1,2\}}+K_{\{1,3\}}+K_{\{1,4\}}-3K_\varnothing.}
\tag{7}
\]

One check is to write \(A_i=S_i+D_i\), \(B_i=S_i-D_i\). Odd numbers of \(D\)'s vanish by reflection. In the sum of the three two-reflected cumulants, terms with zero or four \(D\)'s have coefficient \(3\), and terms with two \(D\)'s have coefficient \(-1\). Subtracting \(3K_\varnothing\) proves (7).

The zero-field Lebowitz inequality gives \(K_I\le0\), since its arguments are nonnegative spin smears of the ordinary ferromagnet. Therefore

\[
\boxed{-\kappa(A_1,A_2,A_3,A_4)
\ge\frac43\sum_{|P|=2}\mathfrak D_{P|P^c}.}
\tag{8}
\]

For four identical profiles,

\[
\mathfrak D_f=
\frac{\kappa(A_f,A_f,B_f,B_f)-\kappa_4(A_f)}8,\qquad
-\kappa_4(A_f)\ge8\mathfrak D_f.
\tag{9}
\]

A repeated smear remains a fourfold source sum, not an unrenormalized local energy insertion.

The sign input is classical: [Lebowitz, “GHS and other Inequalities,” §2 and the remark on printed p. 91](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf) gives the zero-field fourth-Ursell sign using duplicated spins and allocation FKG. It is also the fourth-order case of [Lis, arXiv:2009.12131v2, §6, Proposition 20](https://arxiv.org/pdf/2009.12131). Both primary sources were inspected. No signed-model Ursell sign or coupling monotonicity of \(U_4\) is imported.

## Four-source FK certificate

Set

\[
t_\beta=\tanh(2\beta),\quad
q_6=\frac{(1+t_\beta)^6+(1-t_\beta)^6}{2},\quad
\kappa_\beta=\frac1{4\cosh^2(6\beta)},\quad
b_\beta=\frac{\kappa_\beta t_\beta^4}{q_6^2}.
\tag{10}
\]

For \(i\in W\), \(B\subset W\setminus\{i\}\), define

\[
\begin{aligned}
C_i(B;x,y)=
\mathbf1_{\{x,y\in B\}}
\sum_{\substack{u<v,\ u,v\in N_i\cap B\\x,y,u,v\ {\rm distinct}}}
\big[&
\phi_B(x\leftrightarrow u,\ y\leftrightarrow v,\ x\nleftrightarrow y)\\
&+\phi_B(x\leftrightarrow v,\ y\leftrightarrow u,\ x\nleftrightarrow y)
\big].
\end{aligned}
\tag{11}
\]

Here \(\phi_B\) is free \(q=2\) FK on \(H[B]\) at Ising coupling \(2\beta\); \(u<v\) uses a fixed ordering. Put

\[
\mathcal C_i^{ab}(B)=\sum_{x,y}f_a(x)f_b(y)C_i(B;x,y).
\tag{12}
\]

Choose any deterministic reveal order of the allocation bits, and let \(\mathcal F_i^-\) be the past before site \(i\). Define

\[
\begin{aligned}
\mathcal I_{ab|cd}=\sum_i\mathbb E_\pi\big[
&\mathbb E_\pi(\mathcal C_i^{ab}(\mathcal A\setminus\{i\})\mid\mathcal F_i^-)\\
{}\times&
\mathbb E_\pi(\mathcal C_i^{cd}(\mathcal A^c\setminus\{i\})\mid\mathcal F_i^-)
\big].
\end{aligned}
\tag{13}
\]

The order is part of the certificate. The two conditional expectations must retain their common past; replacing them by unconditional means is not justified.

**Finite bridge theorem.** In the same-volume free ferromagnet,

\[
\boxed{\mathfrak D_{ab|cd}\ge b_\beta\mathcal I_{ab|cd},\qquad
-\kappa(A_1,A_2,A_3,A_4)
\ge\frac{4b_\beta}{3}\sum_{|P|=2}\mathcal I_{P|P^c}.}
\tag{14}
\]

All four source coordinates in (12)–(13) are independently summed. The neighboring \(u,v\) are auxiliary connectors, not substituted source legs. The four profiles may occupy disjoint macroscopic regions away from the retained pivots.

## Reveal proof

For increasing allocation functions \(F,H\), Doob martingale orthogonality gives

\[
\operatorname{Cov}_\pi(F,H)
=\sum_i\mathbb E_\pi[p_i(1-p_i)\delta_iF\,\delta_iH],
\tag{15}
\]

where \(p_i=\pi(i\in\mathcal A\mid\mathcal F_i^-)\) and \(\delta_iF\) is the difference between conditional means after revealing bit \(i\). Conditional FKG stochastically orders the remaining bits given \(i=1\) above those given \(i=0\). If \(F_1,F_0\) are the corresponding fixed-bit functions, both are increasing. It follows that

\[
\delta_iF\ge\mathbb E_\pi[\partial_iF\mid\mathcal F_i^-],\quad
\partial_iF=F(\mathcal A\cup\{i\})-F(\mathcal A\setminus\{i\}).
\tag{16}
\]

Indeed the difference between these two quantities is
\(p_i(E_1F_0-E_0F_0)+(1-p_i)(E_1F_1-E_0F_1)\ge0\).
This uses no monotonicity assumption on \(\partial_iF\).

The ratio of allocation weights after adding \(i\) is a quotient of two single-spin partition insertions, times \(e^{2h_i}\). Their bounds give full conditional log odds of absolute value at most
\(2(|h_i|+\sum_{u\sim i}\beta)\le12\beta\).
At a folded boundary site the missing half-graph edge is replaced by the rung \(h_i=\beta\). The same probability interval survives conditioning on only the reveal past. Therefore

\[
p_i(1-p_i)\ge\kappa_\beta.
\tag{17}
\]

Apply (15)–(17) to \(F=F_{ab}\), \(H=-G_{cd}\).

## Addition of a pivot

For \(B\subset W\setminus\{i\}\), summing the added spin reweights the old spins by a positive multiple of

\[
Q_B=\sum_{\substack{T\subset N_i\cap B\\|T|\ {\rm even}}}
t_\beta^{|T|}\sigma_T,\qquad 1\le\mathbb E_BQ_B\le q_6.
\tag{18}
\]

With \(M_a=\sum_{x\in B}f_a(x)\sigma_x\), the exact bilinear increment is

\[
\begin{aligned}
F_{ab}(B+i)-F_{ab}(B)
={}&\frac{\operatorname{Cov}_B(M_aM_b,Q_B)}{\mathbb E_BQ_B}
+f_a(i)f_b(i)\\
&+f_a(i)\sum_{y\in B}f_b(y)G_{B+i}(i,y)
+f_b(i)\sum_{x\in B}f_a(x)G_{B+i}(x,i).
\end{aligned}
\tag{19}
\]

Every term is nonnegative by GKS. Retain only two-neighbor terms in \(Q_B\) and use the denominator bound:

\[
\partial_iF_{ab}\ge\frac{t_\beta^2}{q_6}
\sum_{u<v\in N_i\cap B}\sum_{x,y\in B}
f_a(x)f_b(y)\operatorname{Cov}_B(\sigma_x\sigma_y,\sigma_u\sigma_v).
\tag{20}
\]

For four distinct labels, Edwards–Sokal gives the exact cluster decomposition

\[
\begin{aligned}
\operatorname{Cov}_B(\sigma_x\sigma_y,\sigma_u\sigma_v)
={}&\phi_B(xu\mid yv)+\phi_B(xv\mid yu)\\
&+\operatorname{Cov}_{\phi_B}
(\mathbf1_{\{x\leftrightarrow y\}},\mathbf1_{\{u\leftrightarrow v\}}).
\end{aligned}
\tag{21}
\]

The first two terms are the separated connection events in (11). The even four-mark cluster event splits into the event \(x\leftrightarrow y,\ u\leftrightarrow v\) and those two alternative pairings. Subtracting the product of pair probabilities proves (21). The last covariance is nonnegative by FK association.

Discarding repeated-label terms and the last covariance, all nonnegative, yields

\[
\partial_iF_{ab}\ge\frac{t_\beta^2}{q_6}
\mathcal C_i^{ab}(\mathcal A\setminus\{i\}),\quad
\partial_i(-G_{cd})\ge\frac{t_\beta^2}{q_6}
\mathcal C_i^{cd}(\mathcal A^c\setminus\{i\}).
\tag{22}
\]

The source coordinates \(x,y\) are ordered, whereas \(u<v\) is unordered; no extra factor occurs. Combining (15)–(17), (22), and (8) proves (14).

## Geometric witness and its limitation

Fix a pivot \(i\), four distinct source sites \(x,y,z,w\) outside \(N_i\cup\{i\}\), and four mutually vertex-disjoint paths \(P_1,\ldots,P_4\), avoiding \(i\), joining those sites to four distinct neighbors of \(i\). Thus the four-label distinction required in (11) holds. Allocate the first two paths to \(\mathcal A\), the other two to \(\mathcal A^c\); call this cylinder event \(E\).

Within either color, open the two paths and close the edge boundary of the first path. This enforces the separated connections in (11). The uniform FK edge bounds are

\[
\phi_B(e\text{ open}\mid\text{others})\ge t_\beta,\qquad
\phi_B(e\text{ closed}\mid\text{others})\ge e^{-4\beta}.
\tag{23}
\]

Define deterministic constants

\[
\alpha_s=t_\beta^{|E(P_1)|+|E(P_2)|}
\exp[-4\beta|\partial_{H\setminus\{i\}}V(P_1)|],
\]

and define \(\alpha_d\) with \(P_3,P_4\) in place of \(P_1,P_2\). The boundary denotes edges with exactly one endpoint in the indicated path vertex set. Closing only those boundary edges present in the current induced color graph requires no more edges than this fixed count, so these constants bound the two connector probabilities uniformly on \(E\). Set \(C_i^s=C_i(\mathcal A\setminus\{i\};x,y)\) and \(C_i^d=C_i(\mathcal A^c\setminus\{i\};z,w)\). With \(p_*=(1+e^{12\beta})^{-1}\), if the cylinder specifies \(L\) allocation sites, then \(\pi(E)\ge p_*^L\). Conditional expectation gives the lower bound \(\alpha_s\alpha_d\pi(E\mid\mathcal F_i^-)^2\) for the conditional product. Jensen then gives

\[
\mathbb E[
\mathbb E(C_i^s\mid\mathcal F_i^-)
\mathbb E(C_i^d\mid\mathcal F_i^-)]
\ge\alpha_s\alpha_d\,\pi(E)^2
\ge\alpha_s\alpha_d p_*^{2L}.
\tag{24}
\]

One may retain selected pivots and ordered source quadruples, choosing at most one witness for each coefficient. This is explicit finite-volume positivity with four distinct source regions. Its elementary bound is exponential in path length, so paths of length \(O(a^{-1})\) do not provide a positive normalized critical limit. Improving the collective critical connection estimate is the unresolved geometric problem.

The diagonal increment in (19) gives only

\[
\mathfrak D_{ab|cd}\ge
\kappa_\beta\sum_i f_a(i)f_b(i)f_c(i)f_d(i).
\tag{25}
\]

At the requested smooth normalization it is \(O(a^{9-4\Delta_\sigma})\to0\) for \(\Delta_\sigma\in(1/2,1)\). It is zero for disjoint supports. This contact estimate cannot replace (14).

## Four fixed smooth tests

A fixed reflection can be retained exactly at a sequence of meshes. Choose
\(\theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\)
and nonnegative \(f_i\in C_c^\infty(\mathbb R^3)\) supported strictly in \(x_1<1/2\), optionally in four disjoint compact regions. At \(a_N=(2N+1)^{-1}\), the lattice reflection is \(x_1\mapsto2N+1-x_1\), midway between slices. Use source weights

\[
f_{i,N}(x)=c\,a_N^{3-\Delta_\sigma}f_i(a_Nx).
\tag{26}
\]

In the infinite-volume state, \(A_i=\Phi_{a_N}(f_i)\), \(B_i=\Phi_{a_N}(f_i\circ\theta)\), and \(S_i,D_i\) are the field at the fixed smooth tests \((f_i\pm f_i\circ\theta)/2\); finite boxes use their truncated sums. No moving-test or fused-energy assumption occurs.

At each fixed mesh, symmetric free boxes exhaust the lattice. The left side of (14) converges to the fourth cumulant in the exact critical free state. Hence (14) holds with the limsup of its nonnegative finite-volume certificate on the right. No infinite allocation conditional law or interchange of volume and mesh limits is needed.

A uniform positive lower bound for this normalized geometric certificate would give a nonzero limiting smooth bulk fourth cumulant whenever the moment convergence in the original problem is available. Polarization would then prove the requested non-Gaussianity. The remaining certificate is a two-color FK connection-overlap estimate, not a premise already asserting a bulk cumulant, critical exponent, or conformal covariance. Its critical-scale lower bound is not established here.

The [opposite-color cutset theorem](opposite-color-cutset-control.md) gives a different lower bound when disjoint connected blocks are compulsory for both source pairs: their strict factors multiply while retaining all four independent source sums. These are additional geometric conditions, and the explicit macroscopic cutset certificate decays exponentially in area. The same note gives exact path obstructions to replacing the deficit by independent source-conditioned colored-FK collision or an unconditional sum of single-pivot contributions.

The complementary [smooth response note](smooth-bulk-response.md) uses actual bond changes and dilution. Both approaches keep four smooth source legs, but the quantitative missing estimates concern different objects.

## Separation from the twist

The twist fold has a signed boundary rung field; (1) has the positive field of the ordinary bulk. Allocation FKG holds for both but does not give monotonicity of their covariance deficits as the field changes. No twist-vector bound is substituted for \(\mathfrak D\).

Likewise the slack in the vector product estimate includes discarded same-color products. Only the connected deficit (5), with all reflected terms retained in (6)–(7), is used here. A Gaussian Wick contribution is not counted as a bulk interaction witness.

## Dependency and review

The status, complete bridge note, and actual folding theorem were read at repository HEAD 3cb6c9de03bbbd7d2f3b84758303dd83332be461. The finite argument uses the reviewed allocation FKG theorem, ordinary GKS and FK association, and the primary-verified zero-field fourth-Ursell sign. No coupling monotonicity of \(-U_4\) is assumed.

Independent algebra review checked (5)–(9), including all six partitions, then passed the actual written equations and fixed-test construction. A separate allocation review checked the conditional reveal product, star insertion, Edwards–Sokal decomposition, bilinear-source extension, and constants. Its written-file audit passed the core certificate and clarified the path corollary: source sites avoid connector neighbors, and the closed-edge factors use a fixed half-graph boundary count. Those clarifications are included above. It explicitly rejected replacing the conditional product by unconditional influences. The research lead independently confirmed the six-partition cancellation. No numerical test or Gaussian calibration is needed for these identities.
