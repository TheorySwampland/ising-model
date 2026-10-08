# Sparse revelation on a forest with an edge-supported source

Ising 3.3.3; 2026-10-08 UTC. Author: foundation_audit. transport_review checked the final source-amplitude and 1/8 inequalities during development and is an author-side verifier, not a nonauthor reviewer of this manuscript. This finite-model result closes the sparse-revelation budget for a source supported on one edge of an arbitrary forest. It does not close that budget for the original three-dimensional critical model or its complete Gaussian source.

## 1. Model, observation and assertion

Let \(\mathcal T\) be a finite forest with zero-field Ising probability proportional to \(\exp(\sum_{e=xy}J_e\sigma_x\sigma_y)\), with finite \(J_e\ge0\) and free boundary. Let \(\sigma,\tau\) be independent original replicas, and set

\[
 G_{xy}=E(\sigma_x\sigma_y),\qquad q_x=\sigma_x\tau_x,
 \qquad c_{xy}=E(q_xq_y)=G_{xy}^2.
\tag{FSR1}
\]

Choose one edge \(e_0=ab\), with distinct endpoints, and nonnegative weights \(\alpha,\beta\), not both zero. The source and its even allocation density are

\[
 X=\alpha\sigma_a+\beta\sigma_b,\quad
 Y=\alpha\tau_a+\beta\tau_b,\quad V=EX^2>0,\quad
 m=E\left[\frac{X^2+Y^2}{2V}\middle|q\right].
\tag{FSR2}
\]

Write \(F_x=E(X\sigma_x)\). Let \(I\) be any finite subset of the vertices and \(u_i\ge0\), with

\[
 M=(u_i c_{ij}u_j)_{i,j\in I}\preceq\mathrm{Id},\qquad
 A=\sum_{i\in I}u_i^2\frac{F_i^4}{V^2}.
\tag{FSR3}
\]

In particular \(u_i\le1\). Independently of both original replicas, reveal each \(q_i\), \(i\in I\), with probability \(p_i=t u_i^2\), independently across sites, where \(0\le t\le1\). The observation contains both the reveal set \(J\) and the values \(q_J\).

**Theorem.** For every such forest, coupling family, source, window and strengths,

\[
 \mathcal E_m(t,u):=E_J\operatorname{Var}\bigl(E[m\mid q_J]\bigr)
 \le \frac{t^2}{8}A.
\tag{FSR4}
\]

The variance for fixed \(J\) and its subsequent average use the unchanged original allocation law. The bound has no dependence on vertex count, degree, distance of the observations from the source, or the largest finite coupling. It also bounds the actual explained variance of \(m\) for independent BSC outputs of squared reliability \(t u_i^2\), and for independent Gaussian outputs of signal-to-noise ratio \(t u_i^2\). Section 6 supplies the variance comparison used for this corollary.

This source restriction is substantial: its normalized fourth-cumulant defect is always at least \(1/2\), as proved in Section 7. No limit with defect tending to zero follows here.

## 2. The forest allocation and its edge source

On a tree, a fair root spin and the edge products \(\sigma_x\sigma_y\) parametrize the configuration bijectively. The edge products are independent with means \(g_e=\tanh J_e\). Applying this representation to both replicas shows that \(q\) is a symmetric binary broadcast on the same tree, with independent edge increments of means

\[
 r_e=g_e^2,\qquad
 c_{xy}=\prod_{e\in[x,y]}r_e.
\tag{FSR5}
\]

The roots of distinct components are independent and fair. Empty path products are one. Zero couplings are allowed.

Conditionally on \(q\), write \(\tau_x=q_x\sigma_x\). The conditional Ising weight of \(\sigma\) has coupling \(J_e(1+q_xq_y)\) on edge \(e=xy\). It is still a forest, so its adjacent-spin correlation is exactly \(\tanh(2J_e)\) when \(q_xq_y=1\), and zero otherwise. Put

\[
 g=g_{e_0},\quad r=g^2,\quad
 V=\alpha^2+\beta^2+2g\alpha\beta,\quad
 F_a=\alpha+g\beta,\quad F_b=\beta+g\alpha.
\]

The two terms in (FSR2) have the same conditional mean. Direct expansion gives

\[
 m-1=h(q_aq_b-r),\qquad
 h=\frac{2\alpha\beta g}{V(1+r)},\qquad
 \ell:=h(1-r^2)=\frac{2\alpha\beta g(1-g^2)}{V}.
\tag{FSR6}
\]

Other components do not affect this density. If \(g=0\) or one source weight is zero, \(m=1\) and (FSR4) is immediate. We may retain these cases throughout the formulas, since \(r<1\) for every finite coupling.

## 3. Exact two-half output law

Cut the edge \(ab\). Denote its two resulting components by \(L\), containing \(a\), and \(R\), containing \(b\). Under the product of the free allocation laws of the two halves, let \(\mathcal O_L,\mathcal O_R\) be their independent erasure observations, including their masks, and define the free-half posterior messages

\[
 U=E_L(q_a\mid\mathcal O_L),\qquad
 W=E_R(q_b\mid\mathcal O_R).
\]

Their marginal laws are symmetric about zero, and \(U,W\) are independent under this product reference law, denoted \(E_0\). Rejoining the edge changes the latent law by the density \(1+r q_aq_b\). Consequently its actual observation density and posterior root product are

\[
 \frac{dP_{\mathrm{actual\ output}}}{dP_{\mathrm{product\ output}}}
 =1+rUW,\qquad
 E(q_aq_b\mid\mathcal O_L,\mathcal O_R)=\frac{r+UW}{1+rUW}.
\tag{FSR7}
\]

Every denominator is positive since \(r<1\). Equations (FSR6)–(FSR7) imply

\[
 E(m\mid\mathcal O_L,\mathcal O_R)-1
 =\frac{\ell UW}{1+rUW}.
\]

The complete reveal pattern is independent of the source, so \(E(m\mid J)=1\). Observations in unrelated components are independent and irrelevant. Thus the averaged conditional variance in (FSR4) is exactly

\[
 \begin{aligned}
 \mathcal E_m(t,u)
 &=\ell^2 E_0\frac{U^2W^2}{1+rUW}\\
 &=\ell^2 E_0\frac{U^2W^2}{1-r^2U^2W^2}\\
 &\le\frac{\ell^2}{1-r^2}(E_0U^2)(E_0W^2).
 \end{aligned}
\tag{FSR8}
\]

The second equality averages the two signs of \(U\) in the product reference law. The actual normalizer was included in the first line; this is not a replacement of the actual output law by independent outputs. The last line uses \(|U|,|W|\le1\) and their reference independence.

## 4. A root reconstruction bound for independent erasures

We prove the finite broadcast estimate needed for (FSR8). Let a fair binary variable \(Q\) be observed through two channels which are independent conditionally on \(Q\). Suppose each channel is symmetric under simultaneous sign reversal of its input and output. Let its separate posterior message be \(B_1\) or \(B_2\). Under the product of the two marginal output laws, these messages are independent and symmetric, the true joint output density is \(1+B_1B_2\), and the combined posterior message is \((B_1+B_2)/(1+B_1B_2)\) wherever that density is nonzero.

Writing \(x=B_1^2\), \(y=B_2^2\), sign averaging shows that the combined mean-square posterior is the expectation of

\[
 \frac{x+y-2xy}{1-xy}\le x+y\quad(0\le x,y\le1,\ xy<1).
\tag{FSR9}
\]

Indeed the difference from \(x+y\) is \(xy(2-x-y)/(1-xy)\ge0\). If \(x=y=1\), the input is already determined and the true combined mean-square posterior is one, still at most two; conflicting deterministic messages have zero true joint mass. Combining channels preserves symmetry, so induction proves subadditivity for any finite number of conditionally independent symmetric channels.

Apply this at a tree vertex. A child subtree is such a channel for the child spin. If its root message is \(B\), its message for the parent is \(r_e B\); its mean-square contribution therefore contracts by \(r_e^2\). Conditional independence of child subtrees gives their subadditive sum. If the vertex itself is revealed, its squared posterior is one; if not, the child observations combine as just proved. If \(I_v\) denotes the squared posterior mean averaged over the actual observations below vertex \(v\), then

\[
 I_v\le p_v+\sum_{z:\ z\text{ child of }v}r_{vz}^2 I_z.
\]

Here an unobserved vertex has \(p_v=0\). Finite induction to the leaves proves, for any chosen root \(v\),

\[
 E\bigl[E(q_v\mid\hbox{erasures})^2\bigr]
 \le\sum_x p_x\prod_{e\in[v,x]}r_e^2
 =\sum_x p_x c_{vx}^2.
\tag{FSR10}
\]

This argument applies to arbitrary nonuniform reveal probabilities and tree couplings. In particular, for the two free halves,

\[
 E_0U^2\le tS_a,\quad E_0W^2\le tS_b,
 \qquad
 S_a=\sum_{x\in I\cap L}u_x^2c_{ax}^2,\quad
 S_b=\sum_{y\in I\cap R}u_y^2c_{by}^2.
\tag{FSR11}
\]

Notice the two squares: \(c_{ax}=G_{ax}^2\), so the summand in \(S_a\) contains \(G_{ax}^4\). No replacement by \(G_{ax}^2\) is made.

## 5. The operator budget and the source amplitude

The operator condition (FSR3) bounds \(S_a,S_b\) even if neither source endpoint is observed. For any real vector \(v\) indexed by \(I\cap L\), covariance Cauchy–Schwarz and the principal submatrix bound give

\[
 \left(\sum_xv_xu_xc_{ax}\right)^2
 =\operatorname{Cov}\left(q_a,\sum_xv_xu_xq_x\right)^2
 \le v^T M_Lv\le\|v\|_2^2.
\]

The allocation marginal in a half is its free law, and \(\operatorname{Var}(q_a)=1\). Taking the dual Euclidean norm yields

\[
 0\le S_a\le1,\qquad0\le S_b\le1.
\tag{FSR12}
\]

Tree correlation factorization also gives \(F_x=F_aG_{ax}\) for \(x\in L\), and \(F_y=F_bG_{by}\) for \(y\in R\). On any unrelated component \(F=0\). Therefore the source budget is exactly

\[
 A=A_L+A_R,\qquad
 A_L=\frac{F_a^4}{V^2}S_a,\qquad
 A_R=\frac{F_b^4}{V^2}S_b.
\tag{FSR13}
\]

Finally,

\[
 k:=\frac{\ell^2}{1-r^2}
 =\frac{4\alpha^2\beta^2g^2(1-g^2)}{V^2(1+g^2)}
 \le\frac{\min(F_a^4,F_b^4)}{4V^2}.
\tag{FSR14}
\]

For the last inequality, both \((\alpha+g\beta)^2\) and \((\beta+g\alpha)^2\) are at least \(4g\alpha\beta\); also \((1-g^2)/(1+g^2)\le1\). It follows from (FSR12)–(FSR14) that

\[
 kS_aS_b\le\frac14\min(A_L,A_R)
 \le\frac18(A_L+A_R)=\frac18 A.
\tag{FSR15}
\]

Combining (FSR8), (FSR11) and (FSR15) proves (FSR4). This includes zero weights, zero reveal strengths, empty halves of the observation window, zero couplings and disconnected auxiliary components.

## 6. Noisy-channel corollary and its attribution

For completeness, the quadratic comparison with independent erasures can be reconstructed without imposing a pair-Ising law on a conditioned allocation. Let \(H\) be all the other output coordinates, \(Q\in\{-1,1\}\) the coordinate being changed, and \(Z\) the target. Condition on \(H\), and put \(x=E(Q\mid H)\), \(v=1-x^2\), \(b=\operatorname{Cov}(Z,Q\mid H)\). If \(v=0\), the gain is zero. Otherwise binary regression is

\[
 E(Z\mid H,Q)=E(Z\mid H)+(b/v)(Q-x).
\]

A BSC of squared reliability \(s\in[0,1]\) has actual conditional explained variance \(s b^2/(1-sx^2)\), at most \(s b^2/v\), which is the gain from independent revelation of \(Q\) with probability \(s\). At \(s=1\) use complete revelation directly.

For a scalar Gaussian observation of signal-to-noise ratio \(s\), let \(R_z\) be the conditional variance of the binary input along the channel \(O(z)=zQ+B(z)\). The binary filtering identity gives \(dE(Q\mid H,O)=R_z\,dW_z\); hence \(g(z)=E(R_z\mid H)\) satisfies \(g'(z)=-E(R_z^2\mid H)\ge-g(z)\), because \(0\le R_z\le1\). Thus \(g(s)\ge ve^{-s}\), and binary regression bounds the target gain by \((1-e^{-s})b^2/v\). This is independent revelation with probability \(1-e^{-s}\le s\).

Replace coordinate channels one at a time, conditioning on their unchanged remaining outputs. Each replacement increases the unconditional explained variance by total variance; the latent coordinates may be dependent. Increasing the independent reveal probabilities also increases explained variance. For \(s_i=tu_i^2\), both noisy experiments therefore satisfy

\[
 \operatorname{Var}E[m\mid\hbox{noisy outputs}]
 \le \mathcal E_m(t,u)\le t^2A/8.
\tag{FSR16}
\]

This is a comparison of quadratic explained variances, not an assertion that an erasure channel simulates either noisy output. The target \(m\), its normalization, the original spin replicas and their allocation law remain unchanged.

The probabilistic reduction is the ER1–ER7 application recorded by transport_review. Its postfreeze attribution identifies the existing same-unit EG/LG binary regression, scalar Gaussian gain and coordinate replacement mechanisms; these are inherited mechanisms, not new channel-comparison claims here. The peer 3.3.6 WA/GA manuscripts provide the weak-allocation target and actual-output normalization. The self-contained reconstruction above does not require a new independent review of ER to make (FSR16) a logical consequence of the finite proof.

## 7. Source restriction, overlap and remaining gap

Set \(D=\alpha^2+\beta^2\), \(B=2\alpha\beta\le D\). Then \(V=D+gB\) and \(EX^4=D^2+B^2+2gDB\). Consequently

\[
 2V^2-EX^4=D^2-B^2+2gDB+2g^2B^2\ge0,
 \qquad
 \delta:=\frac{3V^2-EX^4}{2V^2}\ge\frac12.
\tag{FSR17}
\]

Thus even large or highly branching forests in this theorem do not supply a source with vanishing fourth-cumulant defect. The arbitrary observation window is useful because its information can travel through connected branches, but the theorem remains a special source calculation. It supplies neither the original full-source WA0 budget nor an original-law non-Gaussianity or conformal-limit conclusion.

The bounded deduplication input consists of peer 3.3.6 WS/WA/GA/DL/LB/AB and all six complete reviews at fixed commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`, plus the frozen ER application and its subsequent attribution note. Exact bodies and identities are in the adjacent ledger. LB8–LB11 already give the one-active-edge matching calculation with its true output denominator and irrelevant blocks. AB3–AB4/AB7–AB12 already give positive sources on many independent edge blocks and the actual BSC average, including the cancellation that would be lost by separating numerator from normalizer. Those block results retain their original attribution. The present proof adds connected forest branches, arbitrary observation locations, the broadcast estimate (FSR10), and its contraction to the source budget (FSR13)–(FSR15). This is a statement of the precise extension proved, not a claim of literature priority or exhaustive repository absence.

For sources at general pairs of vertices on a forest, the conditional density contains a product of agreement indicators along the entire source path. For a general nonnegative source, these path contributions then sum with the original source weights. They do not reduce to the single affine edge statistic (FSR6); the two-half factorization used in (FSR7)–(FSR8) no longer proves the required source-normalized bound by itself. Cycles additionally remove the independent-increment broadcast representation. These are the explicit unproved extensions, rather than an inference of failure for the prescribed critical model.

No mathematical program, finite graph scan or checker replay was used in this proof. File identity checks authenticate the source packet only and are not mathematical validation or an independent review.
