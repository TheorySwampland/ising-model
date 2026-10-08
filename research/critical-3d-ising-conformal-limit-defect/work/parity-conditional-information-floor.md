# A conditional information floor for complete parity

Research date: 2026-10-08. Complete site parity leaves a uniformly positive amount of thermal information in four Ising replicas. A local two-vertex argument gives a conditional-variance lower bound at almost every parity configuration, before averaging under either the vacuum or the original positive four-source law. Its constant is independent of the source profiles, source normalization, window size, and outer volume.

The bound has a concrete consequence for the unchanged original cooling staircase. Reconstruction of its endpoint lift through the critical vacuum conditional kernel has total-variation error tending to one exponentially in \(R\), and both reconstruction relative entropies are at least of order \(R\). The two full-versus-parity source entropy gaps have the same lower order. This concerns reuse of a mismatched physical vacuum kernel; it is not an impossibility theorem for arbitrary reconstruction kernels.

## Conditional variance theorem

Let \(\mathbb V_J=\mu_J^{\otimes4}\) be four independent canonical zero-field cubic Ising replicas, with physical couplings satisfying \(|J_e|\le\beta_c\). The local argument also applies to a finite zero-field Ising model on a simple graph of maximum degree six. Put

\[
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad
\mathscr P=\sigma(p_x:x\in\mathbb Z^3),\qquad
\pi_J=\mathbb V_J|_p.
\]

For a finitely supported real edge field \(d\), define

\[
B_d=\sum_ed_e\sum_{j=1}^4Y_e^{(j)},\qquad
Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)},\qquad
U_J(d;p)=\operatorname{Var}_{\mathbb V_J}(B_d\mid\mathscr P).
\tag{1}
\]

Then

\[
\boxed{
U_J(d;p)\ge c_*\|d\|_2^2
\quad\text{for }\pi_J\text{-almost every }p,
\qquad c_*:=\frac{e^{-88\beta_c}}{18}>0.
}
\tag{2}
\]

The assertion is a lower bound for the vacuum conditional variance itself. It therefore survives every probability reweighting of parity that is absolutely continuous with respect to \(\pi_J\), including the actual source law. The field \(d\) remains finitely supported throughout; no infinite-support physical score is constructed.

### Separated edge selection

The case \(d=0\) is immediate. Otherwise, form a finite conflict graph on the edges in the support of \(d\). Two different edges conflict when they share an endpoint or some physical edge joins their endpoint sets.

For an edge \(e=xy\), every conflicting edge has an endpoint in \(N[x]\cup N[y]\), where \(N[x]\) is the closed physical neighborhood of \(x\). The degree-six assumption and the adjacency of \(x,y\) give \(|N[x]\cup N[y]|\le12\). At most \(6\cdot12=72\) physical edges have an endpoint in this set, with \(e\) itself included. Thus the conflict degree is at most 71. A greedy coloring uses at most 72 colors, so one color class \(\mathcal L\) satisfies

\[
\sum_{e\in\mathcal L}d_e^2\ge\frac1{72}\|d\|_2^2.
\tag{3}
\]

The two-vertex blocks \(V_e=\{e_-,e_+\}\), \(e\in\mathcal L\), are disjoint, and no physical edge joins different blocks. Set \(\Lambda=\bigcup_{e\in\mathcal L}V_e\).

### Conditional block law

Condition on

\[
\mathscr G=\mathscr P\vee
\sigma\bigl(\sigma_z^{(j)}:z\notin\Lambda,\ 1\le j\le4\bigr).
\]

The product DLR specification, together with the absence of physical edges between different blocks, makes the remaining block laws independent. Conditioning on parity preserves that factorization: the exterior parity is already determined by the exterior raw spins, and each remaining parity constraint is internal to one block. This uses all exterior raw spins as well as the complete parity field; it does not assume the parity marginal is Markov.

For one block \(e=xy\), fix its two parity values and write the first three spins at \(x,y\) as \(a_1,a_2,a_3,b_1,b_2,b_3\in\{\pm1\}\). The fourth spins are

\[
\sigma_x^{(4)}=p_xa_1a_2a_3,
\qquad
\sigma_y^{(4)}=p_yb_1b_2b_3.
\tag{4}
\]

This gives precisely \(2^6=64\) states in the block parity fiber. There are at most \(6+6-1=11\) physical edges incident to the block, including its internal edge. After fixing the exterior spins, the four-replica interaction energy \(h_e\) of these edges satisfies \(|h_e|\le44\beta_c\). If \(\lambda_e\) is uniform on the 64 states and \(q_e\) is the actual conditional block law, then

\[
\frac{dq_e}{d\lambda_e}
=\frac{e^{h_e}}{\mathbb E_{\lambda_e}e^{h_e}}
\ge e^{-88\beta_c}.
\tag{5}
\]

This estimate is uniform in the exterior raw spins and the prescribed parity values.

### Four internal characters

Because no edge connects different selected blocks, \(B_d\) is the sum of an exterior constant and one function \(B_e\) for each block. For fixed exterior spins, the block contribution has the form

\[
B_e(a,b)=d_e\left(
\sum_{j=1}^3a_jb_j
+p_xp_y\prod_{j=1}^3a_jb_j
\right)+F_x(a)+F_y(b).
\tag{6}
\]

The last two functions collect all boundary-edge terms of \(B_d\). Their coefficients may be arbitrary signed combinations of the other \(d_f\) and the fixed exterior spins.

Under the uniform six-bit law, the four internal characters

\[
a_1b_1,\qquad a_2b_2,\qquad a_3b_3,\qquad
a_1a_2a_3b_1b_2b_3
\]

are distinct, orthonormal Walsh characters. Each has mean zero, and each is orthogonal to every function of \(a\) alone or of \(b\) alone. Hence the boundary terms cannot cancel their contribution, and

\[
\operatorname{Var}_{\lambda_e}B_e\ge4d_e^2.
\tag{7}
\]

For any probability law \(q\ge a\lambda\) with \(a>0\), the variational formula for variance gives

\[
\operatorname{Var}_qF
=\inf_{z\in\mathbb R}\mathbb E_q(F-z)^2
\ge a\inf_{z\in\mathbb R}\mathbb E_\lambda(F-z)^2
=a\operatorname{Var}_\lambda F.
\]

Apply this with (5), then sum the independent block variances and use (3):

\[
\operatorname{Var}_{\mathbb V_J}(B_d\mid\mathscr G)
\ge4e^{-88\beta_c}\sum_{e\in\mathcal L}d_e^2
\ge c_*\|d\|_2^2.
\tag{8}
\]

Conditional total variance, since \(\mathscr P\subset\mathscr G\), now gives

\[
\operatorname{Var}_{\mathbb V_J}(B_d\mid\mathscr P)
\ge
\mathbb E_{\mathbb V_J}\!\left[
\operatorname{Var}_{\mathbb V_J}(B_d\mid\mathscr G)
\mid\mathscr P\right]
\ge c_*\|d\|_2^2.
\]

This proves (2). On the infinite lattice the conditioned set \(\Lambda\) is finite, so the same argument uses the actual DLR kernel directly. It requires neither a pointwise limit of finite-volume complete-parity conditionals nor a locality assertion for the parity marginal.

## Original source family along a finite change

Retain the original four nonnegative profiles, their four independent endpoint sums, the source normalization \(A_R\), and the positive Gram kernel. Consider

\[
J_u=J_0+ud,\qquad 0\le u\le1,\qquad
\beta_c/2\le J_{u,e}\le\beta_c.
\tag{9}
\]

Use exactly the source laws of [the actual-source information theorem](parity-source-information-transfer.md#original-source-family):

\[
\begin{gathered}
\mathbb V_u=\mu_{J_u}^{\otimes4},\qquad
\pi_u=\mathbb V_u|_p,\qquad
K_u=\mathbb V_u(\,\cdot\mid p),\qquad
c_u=\frac{D_R(J_u)}{2A_R}>0,\qquad 0\le P_u\le1,\\
\mu_u^{\rm src}(dp)=\frac{P_u(p)}{c_u}\pi_u(dp),\qquad
\nu_u=\mu_u^{\rm src}K_u.
\end{gathered}
\tag{10}
\]

The lift \(\nu_u\) keeps the matching vacuum conditional kernel. No source profile, physical coupling, or observation has been changed.

For \(B=B_d\), the common conditional versions from the accepted bounded-tilt construction satisfy

\[
K_u(d\sigma\mid p)
=\frac{e^{uB}}{\mathbb E_{K_0(\cdot\mid p)}e^{uB}}
K_0(d\sigma\mid p).
\tag{11}
\]

All \(\pi_u\) are equivalent to \(\pi_0\). Since \(|B|\le4\|d\|_1\), its conditional exponential moments and the resulting \(U_u(p)=\operatorname{Var}_{K_u}B\) have common continuous versions in \(u\). Apply (2) at rational parameters, discard their countable union of exceptional \(\pi_0\)-null sets, and extend by continuity. Thus

\[
U_u(p)\ge c_*\|d\|_2^2
\quad\text{simultaneously for }0\le u\le1
\text{ on one }\pi_0\text{-full set}.
\tag{12}
\]

Every endpoint source law is absolutely continuous with respect to \(\pi_0\), so this same set serves every source expectation below. The accepted common-support argument also makes the full and observed source relative entropies finite at fixed support.

## Source Fisher and entropy floor

Let \(\mathcal I_\nu(u)\) and \(\mathcal I_{\rm par}^{\rm src}(u)\) be the full and observed Fisher information with respect to the coordinate \(u\). The exact score-cancellation identity proved in [the source Fisher theorem](parity-source-information-transfer.md#actual-source-fisher-loss) and (12) give

\[
\boxed{
\mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
=\mathbb E_{\mu_u^{\rm src}}U_u
\ge c_*\|d\|_2^2.
}
\tag{13}
\]

For \(0\le s<t\le1\), put \(\ell=t-s\). Define the source information gaps

\[
\begin{aligned}
\mathcal G_{\rm src}(t,s)
&=D(\nu_t\Vert\nu_s)
-D(\mu_t^{\rm src}\Vert\mu_s^{\rm src}),\\
\mathcal G_{\rm src}(s,t)
&=D(\nu_s\Vert\nu_t)
-D(\mu_s^{\rm src}\Vert\mu_t^{\rm src}).
\end{aligned}
\]

The accepted [conditional entropy identities](parity-source-information-transfer.md#both-directed-source-entropy-gaps) retain their respective endpoint source laws:

\[
\boxed{
\begin{aligned}
\mathcal G_{\rm src}(t,s)
&=\int_s^t(u-s)\mathbb E_{\mu_t^{\rm src}}U_u\,du
\ge\frac{c_*}{2}\ell^2\|d\|_2^2,\\
\mathcal G_{\rm src}(s,t)
&=\int_s^t(t-u)\mathbb E_{\mu_s^{\rm src}}U_u\,du
\ge\frac{c_*}{2}\ell^2\|d\|_2^2.
\end{aligned}}
\tag{14}
\]

For comparison, the earlier [vacuum local-score bound](parity-local-score.md#local-parity-score-and-information-loss) supplies

\[
c_*\|d\|_2^2
\le\mathbb E_{\pi_u}U_u
\le C_H\tanh(\beta_c/2)^{-6}\|d\|_2^2.
\]

Thus the vacuum average has matching spatial \(\ell^2\) order. The present lower bound does not improve the separate source upper bound containing its logarithmic density ceiling.

## Reconstruction through a mismatched vacuum kernel

Reconstruct the endpoint source law using the vacuum kernel at \(s\):

\[
\widetilde\nu_{t;s}=\mu_t^{\rm src}K_s.
\]

Both \(\nu_t\) and \(\widetilde\nu_{t;s}\) have the same parity marginal \(\mu_t^{\rm src}\). Their two reconstruction entropies therefore satisfy

\[
\boxed{
\begin{aligned}
D(\nu_t\Vert\widetilde\nu_{t;s})
&=\int_s^t(u-s)\mathbb E_{\mu_t^{\rm src}}U_u\,du
\ge\frac{c_*}{2}\ell^2\|d\|_2^2,\\
D(\widetilde\nu_{t;s}\Vert\nu_t)
&=\int_s^t(t-u)\mathbb E_{\mu_t^{\rm src}}U_u\,du
\ge\frac{c_*}{2}\ell^2\|d\|_2^2.
\end{aligned}}
\tag{15}
\]

The first expression equals \(\mathcal G_{\rm src}(t,s)\). The second generally differs from \(\mathcal G_{\rm src}(s,t)\): both lines of (15) average under \(\mu_t^{\rm src}\), whereas the reverse source entropy gap in (14) uses \(\mu_s^{\rm src}\).

A relative-entropy lower bound alone would not imply a total-variation lower bound. For that conclusion, define the affinity of two probability measures by

\[
\operatorname{Aff}(P,Q)=\int\sqrt{dP\,dQ}.
\]

At a fixed parity configuration in the common full set, put

\[
A_p(u)=\log\mathbb E_{K_s(\cdot\mid p)}e^{(u-s)B}.
\]

Boundedness of \(B\) permits differentiation and gives \(A_p''(u)=U_u(p)\ge c_*\|d\|_2^2\). The conditional exponential-family formula and strong convexity yield

\[
\boxed{
\begin{aligned}
\operatorname{Aff}(K_t(\cdot\mid p),K_s(\cdot\mid p))
&=\exp\!\left[A_p\!\left(\frac{s+t}{2}\right)
-\frac{A_p(s)+A_p(t)}2\right]\\
&\le\exp\!\left[-\frac{c_*}{8}\ell^2\|d\|_2^2\right].
\end{aligned}}
\tag{16}
\]

Indeed \(A_p(u)-c_*\|d\|_2^2u^2/2\) is convex, whose midpoint inequality gives precisely the exponent in (16).

Disintegration over the common endpoint parity marginal gives the joint affinity exactly as its conditional average. Since \(\|P-Q\|_{\rm TV}=\tfrac12\|P-Q\|_1\ge1-\operatorname{Aff}(P,Q)\),

\[
\boxed{
\begin{aligned}
\operatorname{Aff}(\nu_t,\widetilde\nu_{t;s})
&=\mathbb E_{\mu_t^{\rm src}}
\operatorname{Aff}(K_t(\cdot\mid p),K_s(\cdot\mid p))
\le e^{-c_*\ell^2\|d\|_2^2/8},\\
\|\nu_t-\widetilde\nu_{t;s}\|_{\rm TV}
&\ge1-e^{-c_*\ell^2\|d\|_2^2/8}.
\end{aligned}}
\tag{17}
\]

The affinity estimate is uniform in the endpoint source parity law. In fact the same proof works for any common endpoint parity weight absolutely continuous with respect to \(\pi_0\); here the weight remains the original \(\mu_t^{\rm src}\). For a sequence of finite changes, vanishing total-variation error through these physical baseline kernels therefore requires \(\ell_R\|d^{(R)}\|_2\to0\). This is a necessary condition, not a sufficient one.

## Original cooling staircase

Keep the exact source-excluding geometry of [the original monotone-response theorem](fourth-monotone-response.md#fixed-source-excluding-geometry). In its notation,

\[
\Omega=\{x:\operatorname{dist}_\infty(x,\partial P)<3\eta\},\qquad
W_R=\{e:\operatorname{midpoint}(e)/R\in\Omega\}.
\]

Here \(P\) is the fixed nonempty finite cubical region separating the first support from the other three, and \(\eta>0\) is the original fixed geometric parameter. The set \(\Omega\) is bounded, nonempty, and open. It contains a physical cube of some fixed positive side length. Counting the midpoints of lattice edges of one fixed orientation in its dilate proves, for all sufficiently large \(R\),

\[
c_\Omega R^3\le |W_R|\le C_\Omega R^3
\tag{18}
\]

with fixed positive constants. The upper bound is the existing window bound; the lower bound uses only this same open collar.

The prescribed [deterministic staircase](fourth-monotone-response.md#a-deterministic-vanishing-weakening) is unchanged:

\[
n_R=\max\left\{1\le n\le\lfloor R\rfloor:
\mathfrak m\!\left(\frac{\beta_c}{2n}\right)
\ge\frac{12\log R}{\gamma R}\right\},\qquad
s_R=\frac{\beta_c}{2n_R}\ge\frac{\beta_c}{2R}.
\tag{19}
\]

The mass \(\mathfrak m\) and geometric constant \(\gamma\) are exactly those of that theorem. Its set is nonempty for all sufficiently large \(R\), and its already proved \(s_R\downarrow0\) is retained. This staircase is the prescribed scale-dependent endpoint \(R\mapsto s_R\); no new sequence of cooling steps at fixed \(R\) is introduced.

Parameterize the original continuous physical cooling interval by

\[
J_\theta=\beta_c-\theta s_R\mathbf1_{W_R},\qquad
0\le\theta\le1,\qquad
d^{(R)}=-s_R\mathbf1_{W_R}.
\]

It lies in the coupling range (9). Equations (18)–(19) give

\[
\|d^{(R)}\|_2^2=s_R^2|W_R|
\ge a_\Omega R,\qquad
a_\Omega:=\frac{\beta_c^2c_\Omega}{4}>0.
\tag{20}
\]

Let \(\nu_{R,\theta}\) and \(\mu_{R,\theta}^{\rm src}\) denote the original source lift and parity law along this parameterization, and let \(K_0\) be the critical vacuum conditional kernel. With \(\kappa_\Omega=c_*a_\Omega/8>0\), equations (14)–(17) imply

\[
\boxed{
\begin{gathered}
\mathcal G_{{\rm src},R}(1,0),\quad
\mathcal G_{{\rm src},R}(0,1)
\ \ge\ 4\kappa_\Omega R,\\
D(\nu_{R,1}\Vert\mu_{R,1}^{\rm src}K_0),\quad
D(\mu_{R,1}^{\rm src}K_0\Vert\nu_{R,1})
\ \ge\ 4\kappa_\Omega R,\\
\|\nu_{R,1}-\mu_{R,1}^{\rm src}K_0\|_{\rm TV}
\ge1-e^{-\kappa_\Omega R}\longrightarrow1.
\end{gathered}}
\tag{21}
\]

The normalized-coordinate source Fisher gap is at least \(c_*a_\Omega R\) throughout \(0\le\theta\le1\). In the original physical coordinate \(s\), the direction is \(-\mathbf1_{W_R}\), so (13) instead gives the lower bound \(c_*|W_R|\ge c_*c_\Omega R^3\) throughout \(0\le s\le s_R\). These statements use the same physical family with its two explicitly related coordinates.

The accepted weak initial segment \(s=\varepsilon R^{-2}\) has squared direction norm \(O(\varepsilon^2R^{-1})\), so this lower bound is consistent with its vanishing reconstruction errors. The conclusion (21) supplies the different behavior of the prescribed original endpoint, without an estimate on its source density ceiling.

The separate [physical energy record theorem](parity-energy-record-reconstruction.md) augments the unchanged original source observation by total cooling energy \(E\), or a quantization of its parity-centered residual, and reconstructs through the fixed critical vacuum kernel conditioned on \((p,Z)\). Exact energy gives exact reconstruction throughout the prescribed original interval; quantization gives uniform KL, total-variation, and normalized-coordinate Fisher bounds. For vanishing reconstruction error in this baseline-conditioned decoder class, the optimal retained conditional Shannon information has order \(\Theta(\log R)\), while deterministic local acquisition with uniformly bounded query support has optimal order \(\Theta(R^3)\). These bounds do not exclude arbitrary parameter-adapting reconstruction kernels.

## Scope and provenance

The new local statement is the almost-sure conditional lower bound (2), obtained from independent two-vertex blocks inside the complete four-spin parity fiber. The original positive source law enters only through its unchanged conditional lift and absolute continuity. The original collar and staircase then force the quantitative reconstruction separation (21).

The obstruction concerns reconstruction through a mismatched physical vacuum kernel \(K_s\), in particular the fixed critical \(K_0\). A kernel that depends on the observed parity in another way, including one that estimates the physical parameter, is not ruled out. No new sign statement for the original source remainder mean or the conditional-kernel response, stronger lower bound for the full thermal response, or continuum non-Gaussianity conclusion is inferred. The theorem does not replace the original source family or prove a sharper source-weighted conditional-variance upper bound.

The source Fisher identity, both directed entropy disintegrations, common conditional versions, and source support facts are accepted inputs from the twenty-five-equation actual-source theorem linked above. The vacuum upper comparison is credited to the earlier local-score theorem. Their proofs are not repeated or counted as new here.

The finite_audit coordinating branch proposed the local fiber, separated-edge coloring, and affinity composition. The slice_markov author independently reconstructed the coloring constant, block factorization, finite-energy density bound, four Walsh characters, conditional-variance passage, simultaneous parameter versions, endpoint weights, affinity sign and coefficient, and original staircase application before writing this note. The research lead also independently reconstructed the four-character orthogonality. These are development checks. The completed [nonparticipating actual-file review](../msg/parity-conditional-information-floor-review.md) passes all twenty-one equations and their stated scope.

The [complete source](../msg/parity-conditional-information-floor.md) and this canonical version retain all twenty-one equations, their full proofs, and the original-source and original-staircase scope. The completed [nonauthor correspondence and two-pointer audit](../msg/parity-conditional-information-floor-review.md#canonical-correspondence-and-pointer-audit) passes the canonical transfer and both scoped pointers. No existing proof body, shared-navigation file, verifier, numerical scan, or commit was changed by this promotion.
