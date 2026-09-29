# A current visitation identity for the fourth defect

Written 2026-09-29. The weighted conditional-mass inequality proved on trees in the [exploration note](current-exploration-likelihood.md#appendix-a-sharp-conditional-mass-bound-on-a-tree) holds on every finite free ferromagnetic Ising graph. An exact identity expresses its slack as a fourth power and a variance under two sourceless currents. This resolves the weighted cyclic extension left open in that note, without asserting a sign for a thermal derivative of the fourth cumulant.

The identity controls the expected source-component mass where the positive spin test is bounded below. It also gives a stronger lower bound on the probability of the weighted four-source connection event. It does not control the conditional exponential moment of the global covariance potential in the exploration likelihood.

## Finite-graph statement

Let \(\mathcal G=(V,E)\) be a finite graph, with zero field, free boundary, and couplings \(J_e\ge0\). Set

\[
w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z^A=\sum_{\partial n=A}w_J(n),\qquad Z=Z^\varnothing.
\]

All source sets are symmetric differences, so repeated labels are retained as indices while their parity sources cancel. Fix \(f_x\ge0\), \(f\not\equiv0\), and write

\[
\begin{gathered}
M=\sum_xf_x\sigma_x,\qquad
\chi=\mathbb E M^2,\qquad m_4=\mathbb E M^4,\qquad
U=-\kappa_4(M)=3\chi^2-m_4,\\
F_v=\mathbb E[M\sigma_v],\qquad
a_{3,v}=\mathbb E[M^3\sigma_v],\qquad
D_v=-\kappa_4(M,M,M,\sigma_v)=3\chi F_v-a_{3,v}.
\end{gathered}
\tag{1}
\]

Define the unnormalized visitation mass

\[
\begin{split}
\mu_v={}&\frac1{Z^2}
\sum_{x_1,x_2,x_3,x_4}\prod_{i=1}^4f_{x_i}
\sum_{\substack{\partial n=x_1x_2\\\partial m=x_3x_4}}
w_J(n)w_J(m)\\
&\hspace{15mm}\times
\mathbf1\{x_1\leftrightarrow x_3\text{ in }n+m\}
\mathbf1\{x_1\leftrightarrow v\text{ in }n+m\}.
\end{split}
\tag{2}
\]

Dropping the second indicator gives total mass \(U/2\). In particular, \(\mu_v\) is a positive mass, rather than a probability. The weighted source-current law conditioned on the first connection event is denoted by \(Q^{\mathcal E}\); under it, \(C\) denotes the common component of all four labels. Thus

\[
Q^{\mathcal E}(v\in C)=\frac{2\mu_v}{U}.
\tag{3}
\]

For a different pair of currents, now sampled under \(P^{\varnothing,\varnothing}\), let \(C_v^0\) be the entire component containing \(v\), and let \(R=V\setminus C_v^0\). Write

\[
M_R=\sum_{x\in R}f_x\sigma_x,\qquad
\chi_R=\mathbb E_{J,R}M_R^2,\qquad
m_{4,R}=\mathbb E_{J,R}M_R^4,\qquad
U_R=3\chi_R^2-m_{4,R},
\]

where these are free Ising moments on the induced graph \(R\). They are random variables of the sourceless component \(C_v^0\). Let \(E_0\) and \(\operatorname{Var}_0\) denote expectation and variance under this sourceless current law.

The exact identity is

\[
\boxed{
\mu_v=2F_vD_v-3F_v^4-3\operatorname{Var}_0(\chi_R).
}
\tag{4}
\]

Consequently,

\[
0\le\mu_v\le2F_vD_v-3F_v^4\le2F_vD_v.
\tag{5}
\]

The constant two in the last bound is sharp, already on a single edge. No assumption about fourth-cumulant monotonicity in a coupling enters the identity or its proof.

## Source-component factorization

Fix the component \(C_v^0=A\) and both currents inside it. Every current on a crossing edge is zero. Its complement contributes the sourceless factor \(Z_R^2\), with the common overall denominator \(Z^2\). Replacing this exterior factor by a sourced current sum gives the following exact relations:

\[
\boxed{
E_0\chi_R=\chi-F_v^2,\qquad
E_0 U_R=U-2\mu_v.
}
\tag{6}
\]

For the first relation, take a current with sources \(xy\) and a sourceless current. The current mass for which the component of \(v\) avoids both labels is

\[
E_0\left[\mathbf1_{\{x,y\in R\}}G_R(x,y)\right].
\]

The complementary mass is \(G(x,v)G(y,v)\), by switching the source pair \(xv\). Indeed, the component of \(v\) in the total current contains either zero or two of the label indices \(x,y\); the latter event is \(x\leftrightarrow v\). This remains true for \(x=y\), because both indices then belong to the same vertex. Summing with \(f_xf_y\) proves the first relation in (6).

For the second relation, start with the two sourced currents in (2), retaining only the event that all four labels belong to one component. This component either contains \(v\), contributing \(\mu_v\), or avoids \(v\). In the latter case the component of \(v\) is sourceless in each current, and all labels lie in its complement. Summing the exterior connected-current sector yields exactly \(E_0[U_R/2]\). Since the full connected mass is \(U/2\), the second relation follows.

These are identities of unnormalized current sums. They require no division by a source correlation that might vanish. They also retain the restriction of each label to \(R\), even if some repeated labels have canceled from the parity source set.

## Counting the four label indices

For fixed \(x_1,\ldots,x_4\), set \(T=\triangle_{i=1}^4\{x_i\}\), and introduce the finite current measure

\[
d\mathcal W_T(n,m)=
\frac{w_J(n)w_J(m)}{Z^2}
\mathbf1_{\{\partial n=T,\ \partial m=\varnothing\}}.
\]

Its total mass is \(\mathbb E\prod_i\sigma_{x_i}\). For these currents, let

\[
N_v=\sum_{i=1}^4\mathbf1_{\{x_i\in C_{n+m}(v)\}}.
\]

Every component of the total current contains an even number of its parity sources. Counting the four label indices, including their multiplicities, therefore gives

\[
N_v\in\{0,2,4\}.
\tag{7}
\]

For each index \(i\), switching the pair \(\{x_i\}\triangle\{v\}\) gives

\[
G(x_i,v)\,
\mathbb E\left[\sigma_v\prod_{j\ne i}\sigma_{x_j}\right]
=\int\mathbf1_{\{x_i\in C_{n+m}(v)\}}\,d\mathcal W_T.
\tag{8}
\]

If \(x_i=v\), the switched pair is empty and the indicator is identically one, so the formula includes that case. Summing (8) over the four indices and using (7) yields

\[
\sum_{i=1}^4
G(x_i,v)\,
\mathbb E\left[\sigma_v\prod_{j\ne i}\sigma_{x_j}\right]
=2\mathcal W_T(N_v\ge2)+2\mathcal W_T(N_v=4).
\tag{9}
\]

The \(N_v=0\) sector has a sourceless component at \(v\), and its exterior contribution is the four-spin moment on \(R\), with all labels restricted to \(R\). The \(N_v=4\) sector has all four labels and \(v\) in one component. Switching the pair \(x_3x_4\) between the two currents is then automatically feasible, and transforms this sector into the contribution to (2).

Multiply (9) by \(\prod_i f_{x_i}\) and sum. The four left-hand terms are identical after relabeling. The result is

\[
\boxed{
4F_va_{3,v}=2\bigl(m_4-E_0m_{4,R}\bigr)+2\mu_v.
}
\tag{10}
\]

This counting step is where the additional sourceless component removes the earlier cyclic difficulty. It requires no choice of a path whose removal preserves the other source connections.

## Elimination of the fourth moment

The second relation in (6) and (10) give, respectively,

\[
\begin{aligned}
2\mu_v
&=3\chi^2-m_4-3E_0\chi_R^2+E_0m_{4,R},\\
E_0m_{4,R}&=\mu_v-2F_va_{3,v}+m_4.
\end{aligned}
\]

Eliminating \(E_0m_{4,R}\), then using the first relation in (6), gives

\[
\begin{aligned}
\mu_v
&=3\bigl(\chi^2-E_0\chi_R^2\bigr)-2F_va_{3,v}\\
&=6\chi F_v^2-3F_v^4-3\operatorname{Var}_0(\chi_R)
-2F_va_{3,v}\\
&=2F_vD_v-3F_v^4-3\operatorname{Var}_0(\chi_R),
\end{aligned}
\]

which proves (4). The argument works directly for nonnegative couplings through current sums; it can also be proved first on positive connected graphs and extended by continuity.

## Conditional mass and event rarity

Equation (5) immediately gives the all-graph form of the tree appendix's conditional-mass bound:

\[
\boxed{
Q^{\mathcal E}(v\in C)\le\frac{4F_vD_v}{U},\qquad
E_{Q^{\mathcal E}}
\sum_{v:f_v>0}\frac{f_v}{F_v}\mathbf1_{\{v\in C\}}
\le4.
}
\tag{11}
\]

Here \(F_v\ge f_v>0\) wherever it appears in a denominator, and multilinearity gives \(\sum_vf_vD_v=U\). For any set \(B\subseteq\{f>0\}\), this implies

\[
E_{Q^{\mathcal E}}|C\cap B|
\le4\sup_{v\in B}\frac{F_v}{f_v}.
\tag{12}
\]

For example, suppose the graph is a free box in \(\mathbb Z^3\), \(G(x,y)\le C(1+|x-y|)^{-p}\) for \(0<p<3\), and \(f\le C_1b_N\) is supported in a box of side \(O(N)\). If \(f\ge c_1b_N\) on \(B_N\), then \(F_v\le C_2b_NN^{3-p}\) and

\[
E_{Q^{\mathcal E}}|C\cap B_N|\le C_3N^{3-p}.
\tag{13}
\]

The constant is independent of the exhaustion box. This controls the mass inside the region where the test has a positive lower bound. It does not control excursions outside its support.

Since \(\mu_v\ge0\), (4) also gives \(D_v\ge\tfrac32F_v^3\) when \(F_v>0\). The case \(F_v=0\) follows from \(D_v\ge0\). Therefore

\[
\boxed{
U\ge\frac32\sum_vf_vF_v^3
\ge\frac32\frac{\chi^3}{(\sum_vf_v)^2}.
}
\tag{14}
\]

The second inequality is weighted Jensen, using \(\sum_vf_vF_v=\chi\). Let \(m=|\{f>0\}|\), and let \(p_{\mathcal E}=U/(2\chi^2)\) be the weighted source-current connection probability. GKS and Cauchy–Schwarz give \(\chi\ge\sum_vf_v^2\ge(\sum_vf_v)^2/m\), hence

\[
\boxed{
p_{\mathcal E}\ge
\frac{3\chi}{4(\sum_vf_v)^2}\ge\frac{3}{4m},
\qquad
-\log p_{\mathcal E}\le\log\frac{4m}{3}.
}
\tag{15}
\]

For \(m\ge2\), this improves the elementary \(3\log m\) rarity bound used in the earlier full-current and parity budget arguments; the two bounds can always be combined by taking their minimum. Those obstruction conclusions remain valid with the stronger bound. For a broad positive smear satisfying \(\chi/(\sum f)^2\asymp N^{-p}\), as follows from a two-sided macroscopic power-law covariance, (15) gives \(p_{\mathcal E}\ge cN^{-p}\). It does not give a positive scale-independent lower bound.

The coefficient two in \(\mu_v\le2F_vD_v\) is sharp. The [one-edge calculation](current-exploration-likelihood.md#sharp-constant-and-unresolved-cyclic-extension) takes \(M=\tau^\gamma\sigma_1+\sigma_2\), \(v=1\), \(\tau=\tanh J\downarrow0\), and \(1/3<\gamma<1\). It has \(\mu_1\sim4\tau^{1+\gamma}\) and \(F_1D_1\sim2\tau^{1+\gamma}\).

## Volume limit and scope

Keep \(f\) finitely supported and first work in finite free boxes. The spin quantities \(U,F_v,D_v,\chi\) have limits in the prescribed free state. The spin-moment inequalities (14)–(15) therefore pass directly. The component quantities need not have proved limits: (5) and (11)–(13) give the corresponding bounds on their finite-box limsup, and on any subsequential limit. For example,

\[
\limsup_{V\uparrow\mathbb Z^3}\mu_v^V
\le2F_v^\infty D_v^\infty-3(F_v^\infty)^4.
\]

Convergence of \(U,F_v,D_v\) alone is not being used to assert convergence of a component expectation or of \(\operatorname{Var}_0(\chi_R)\).

No convergence of the complete sourceless component \(C_v^0\), or of the full conditioned component \(C\), is assumed. If one wants an identity involving an actual infinite-volume current component, its law and the passage of global connectivity must be justified separately. The exact finite-box identity (4) and uniform bounds suffice for the stated exhaustion conclusions; see the [exploration volume passage](current-exploration-likelihood.md#fixed-support-volume-passage). At a macroscopic scale, exhaust the graph with that test and scale fixed before sending the scale to infinity.

The theorem proves a weighted self-cumulant visitation bound. It does not by itself prove every coefficientwise four-label inequality suggested by finite checks: a variance of a quadratic polynomial in \(f\) is nonnegative without its individual quartic coefficients necessarily being nonnegative.

The first-moment control in (11)–(13) also does not supply the exponential moment of the covariance potential required by the exploration comparison. That potential includes possible visits outside the positive part of the test, and rare large components can matter even within it. No extension of the bounded thermal-window transfer to the variance-collapse schedule, no fourth-cumulant coupling monotonicity assertion, and no non-Gaussian scaling-limit theorem is claimed here.

## Review

The three factorization identities and their elimination were independently reconstructed by the root agent and both branch reviewers, with a further child review of the component conditioning. The [self-contained exact checker](current-visitation-check.py) on nonuniform four-vertex complete and seven-edge domino graphs verified all three intermediate identities and (4). The root agent and both branch reviewers then read the complete written note and passed equations (1)–(15), the repeated-label cases, sharpness, conditional-mass bound, and rarity constants. Their shared precision correction distinguishing component limsup bounds from spin-moment limits has been incorporated. A further child full read confirmed the mathematical claims and the same volume qualification. The previously committed exploration note was not edited.
