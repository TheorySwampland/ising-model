# FK fourth defect and collision-free cluster mass

The [Ginibre cluster-deletion calculation](ginibre-cluster-deletion.md) identifies the exterior tilt and nonnegative boundary compensation after a complete active cluster is revealed. The [positive overlap-pin law](overlap-pin-current.md) gives a second exact information formulation of the two-color defect. Neither supplies a strict macroscopic gap.

Written 2026-10-02. The negative fourth Ising cumulant is the difference between twice the fourth FK cluster mass and three conditional-covariance fluctuations. For every susceptibility-normalized tangent, both contributions have ordinary densities: neither can carry a contact term. This gives bounds in terms of the regular covariance alone, even when the full covariance has a white-noise atom. A second exact representation expresses the fourth cumulant as eight times a nonpositive covariance between the two colors obtained by rotating independent spin replicas. Neither representation supplies the missing positive macroscopic fourth-defect lower bound.

## Setting and the exact fourth identity

Use the exact critical free Ising state and its Edwards–Sokal coupling, with the finite-free-box exhaustion convention of [FK boundary prediction](fk-boundary-prediction.md). Along a field-convergent sequence \(N_j\to\infty\), with all moments converging by [compactness](compactness-route.md), write

\[
b_j=(N_j^3\chi_{N_j})^{-1/2},\qquad
X_j(f)=b_j\sum_x f(x/N_j)\sigma_x,
\qquad m_{j,C}(f)=b_j\sum_{x\in C}f(x/N_j).
\tag{1}
\]

Conditional on FK geometry, the finite clusters have independent fair signs. For compact tests define

\[
Q_j(f,g)=\sum_Cm_{j,C}(f)m_{j,C}(g),\qquad
R_j(f_1,f_2,f_3,f_4)=\sum_C\prod_{i=1}^4m_{j,C}(f_i).
\tag{2}
\]

For \(h\ge0\), abbreviate \(R_j(h)=R_j(h,h,h,h)\). Conditional sign averaging gives

\[
\mathbb E\!\left[\prod_{i=1}^4X_j(f_i)\mid\omega\right]
=\sum_{\{ij\}\{kl\}}Q_j(f_i,f_j)Q_j(f_k,f_l)
-2R_j(f_1,f_2,f_3,f_4).
\tag{3}
\]

The sum runs over the three pairings. If all four labels belong to one cluster, the pairing sum counts that contribution three times, so the subtraction leaves its correct coefficient one. Two separate even clusters contribute once; every odd cluster partition contributes zero. This reasoning also covers repeated lattice labels.

Taking expectations and subtracting Wick products yields the exact identity

\[
\boxed{\quad
\kappa_4(X_j(f_1),\ldots,X_j(f_4))
=\sum_{\{ij\}\{kl\}}
\operatorname{Cov}_{\phi}\!\left(Q_j(f_i,f_j),Q_j(f_k,f_l)\right)
-2\mathbb E_{\phi}R_j(f_1,f_2,f_3,f_4).
\quad}
\tag{4}
\]

For a single nonnegative \(h\), this reads

\[
-\kappa_4(X_j(h))
=2\mathbb E_{\phi}R_j(h)
-3\operatorname{Var}_{\phi}Q_j(h,h).
\tag{5}
\]

In particular the Ising fourth-moment inequality gives

\[
0\le\operatorname{Var}_{\phi}Q_j(h,h)
\le\frac23\mathbb E_{\phi}R_j(h).
\tag{6}
\]

Large fourth cluster mass alone does not give a lower bound on the fourth defect: (5) retains a fluctuation term of the same sign and potentially the same order.

## Positive measure behind the identity

Let \(S_{n,j}\) denote the full atomic spin moment measures, and let

\[
\mathsf Q_j
=b_j^2\sum_{x,y}\mathbf1_{\{x\leftrightarrow y\}}
\delta_{x/N_j}\otimes\delta_{y/N_j}
\tag{7}
\]

be the random conditional-covariance measure. Define deterministic four-point measures

\[
\begin{aligned}
\mathsf T_j
&=b_j^4\sum_{x_1,\ldots,x_4}
\phi(x_1,x_2,x_3,x_4\text{ belong to one cluster})
\bigotimes_{i=1}^4\delta_{x_i/N_j},\\
\mathsf V_j^{12|34}
&=\mathbb E_{\phi}[\mathsf Q_j^{12}\otimes\mathsf Q_j^{34}]
-S_{2,j}^{12}\otimes S_{2,j}^{34}.
\end{aligned}
\tag{8}
\]

The other two \(\mathsf V_j\) are obtained by permuting labels. The ordinary FK FKG inequality makes every \(\mathsf V_j\) a nonnegative measure: at each labelled tuple its coefficient is the covariance of two increasing connectivity indicators. Also,

\[
0\le\mathsf T_j\le
\mathbb E_{\phi}[\mathsf Q_j^{ij}\otimes\mathsf Q_j^{kl}]
\le S_{4,j}
\quad\text{for each pairing},
\qquad
0\le\mathsf V_j^{ij|kl}\le S_{4,j}.
\tag{9}
\]

The last bound on the tensor product follows from the same even-cluster parity condition as (3). Thus (3) and (4) are measure identities on the whole product space:

\[
S_{4,j}
=\sum_{\{ij\}\{kl\}}
\mathbb E_{\phi}[\mathsf Q_j^{ij}\otimes\mathsf Q_j^{kl}]
-2\mathsf T_j,
\qquad
-U_{4,j}=2\mathsf T_j-\sum_{\{ij\}\{kl\}}\mathsf V_j^{ij|kl}.
\tag{10}
\]

## A diffuse-marginal consequence of deterministic contact

The [conditional-covariance theorem](fk-contact-splitting.md#deterministic-contact-in-the-conditional-covariance) supplies tightness of \(\mathsf Q_j\) as positive random Radon measures. Along an extracted subsequence, let its limit be \(\mathsf Q\). It is almost surely symmetric and positive semidefinite as a form on compact continuous tests. If the tangent covariance is \(C=c\delta_0+C_0\,dx\), that theorem proves the pathwise identity

\[
\mathsf Q\big|_{\{x_1=x_2\}}
=c\,dx_1\delta_{x_1}(dx_2)
\quad\text{almost surely}.
\tag{11}
\]

This identity has a useful additional consequence: **every local marginal of \(\mathsf Q\) is diffuse almost surely**.

Here is a deterministic proof that also addresses a possible random location of an atom. Fix a positive symmetric Radon measure \(q\) whose form is positive semidefinite on \(C_c\). Its form extends to bounded compactly supported Borel tests. To see this on a compact neighborhood \(L\), take the finite measure given by the sum of the two marginals of \(q|_{L\times L}\). Continuous approximation in its \(L^2\) norm passes every quadratic and bilinear integral to the limit, using Cauchy–Schwarz for integration against the positive measure \(q\). One may enlarge \(L\) slightly to choose the approximating functions with compact support. Positivity therefore gives, for every point \(x\) and compact \(K\),

\[
q(\{x\}\times K)^2
\le q(\{(x,x)\})q(K\times K).
\tag{12}
\]

For every fixed realization satisfying (11), its diagonal has no atoms. Hence the right side of (12) is zero for every \(x,K\). This is a deterministic implication for each realization; it takes no uncountable intersection of probability-one events.

Consequently \(q\otimes q\) gives zero mass to any equality between coordinates belonging to different factors. On a compact product set this follows by Fubini from the two diffuse local marginals, and a compact exhaustion removes the restriction. In particular,

\[
(\mathsf Q^{13}\otimes\mathsf Q^{24})(\{x_1=x_2\})=0
\quad\text{almost surely}.
\tag{13}
\]

## No contact in fourth cluster mass or covariance fluctuation

The local mass moment bounds in the conditional-covariance theorem give uniform integrability for the first and tensor-square expectations of \(\mathsf Q_j\). The map \(q\mapsto q\otimes q\) is continuous for positive Radon measures in the vague topology. Therefore along the same subsequence,

\[
\mathbb E_{\phi}[\mathsf Q_j^{ij}\otimes\mathsf Q_j^{kl}]
\longrightarrow
\mathbb E[\mathsf Q^{ij}\otimes\mathsf Q^{kl}].
\tag{14}
\]

Equation (10) already gives convergence of \(\mathsf T_j\), without a separate extraction. Denote its limit by \(\mathsf T\), and denote the corresponding fluctuation limits by \(\mathsf V^{ij|kl}\). Their positivity and all dominations in (9) pass to the limit.

For any collision set \(\{x_i=x_j\}\), choose a pairing putting labels \(i,j\) in different factors. Equations (9) and (13) then give

\[
\mathsf T(\{x_i=x_j\})=0.
\tag{15}
\]

Every fluctuation measure has the same property. For \(\mathsf V^{12|34}\), collisions across its two factors have zero mass both in the tensor-square expectation and in \(S_2^{12}\otimes S_2^{34}\), by diffuseness. On the remaining collision \(\{x_1=x_2\}\), (11) and Tonelli give

\[
\begin{aligned}
\left.\mathbb E[\mathsf Q^{12}\otimes\mathsf Q^{34}]\right|_{\{x_1=x_2\}}
&=c\,dx_1\delta_{x_1}(dx_2)\otimes S_2^{34}\\
&=\left.(S_2^{12}\otimes S_2^{34})\right|_{\{x_1=x_2\}}.
\end{aligned}
\tag{16}
\]

Their difference is zero there. The collision \(\{x_3=x_4\}\) is identical. Every restriction above occurs after the measure limit; none is passed through vague convergence.

The [contact moment theorem](contact-moment-decomposition.md) says that the restriction of \(S_4\) off the collision sets has density \(s_4\). Domination by \(S_4\), together with (15)–(16), therefore proves

\[
\mathsf T=t\,dx_1\cdots dx_4,
\qquad
\mathsf V^{ij|kl}=v^{ij|kl}\,dx_1\cdots dx_4,
\qquad
0\le t,\ v^{ij|kl}\le s_4
\quad\text{almost everywhere}.
\tag{17}
\]

Their densities need not be identified uniquely across different geometry subsequences; no continuity or analyticity of \(t,v\) is asserted. The spin cumulant itself is fixed by the field tangent, and (10) gives

\[
\boxed{\quad
-u_4=2t-v^{12|34}-v^{13|24}-v^{14|23}\ge0
\quad\text{almost everywhere}.
\quad}
\tag{18}
\]

Thus neither of the competing FK contributions to the fourth defect can hide at coincident points.

## A bound using only the regular covariance

For a nonnegative compact smooth \(h\), put

\[
V_0(h)=\iint h(x)C_0(x-y)h(y)\,dx\,dy.
\]

Equations (14) and (17), applied along every further extracted subsequence, imply

\[
\boxed{\quad
\limsup_j\mathbb E_{\phi}R_j(h)
\le s_4(h^{\otimes4})
\le3V_0(h)^2,
\qquad
\limsup_j\operatorname{Var}_{\phi}Q_j(h,h)
\le2V_0(h)^2.
\quad}
\tag{19}
\]

The middle inequality is the regular Wick upper bound; the variance estimate uses (6). In particular the contact variance \(c\int h^2\) does not appear in either right side. Under a pure-white covariance tangent \(C_0=0\), these estimates recover vanishing fourth cluster mass and conditional-covariance concentration. The already proved [conditional white-noise theorem](fk-conditional-white-noise.md) has the corresponding Gaussian conditional limit.

More generally, if \(\mathbb E R_j(h)\to0\) for every nonnegative compact smooth \(h\), then the entire tangent is Gaussian and its conditional finite-dimensional laws for compact probes given FK geometry converge in probability to that same Gaussian law. Indeed (6) gives deterministic limiting covariance for every nonnegative probe. Polarization using \(h\pm f\ge0\) handles signed probes. The fourth cluster mass bounds the largest cluster coefficient, and the conditional cosine product converges to the Gaussian characteristic function exactly as in the conditional-white proof. Compact probes determine the tempered-distribution law, so the identified tangent is a Gaussian random distribution. This implication does not require a white covariance. Its converse is not claimed: an annealed Gaussian fourth moment alone imposes the equality in (5), not the separate vanishing of its two terms.

For comparison, a strict fluctuation bound

\[
\operatorname{Var}_{\phi}Q_j(h,h)
\le\left(\frac23-\delta\right)\mathbb E_{\phi}R_j(h),
\qquad \delta>0,
\tag{20}
\]

together with \(\liminf_j\mathbb E R_j(h)>0\), gives a positive fourth-defect lower bound by (5). Neither ingredient has been proved here for the exact critical model. The nonstrict coefficient \(2/3\) in (6) supplies no such gap.

## A rotated-replica connection criterion

A different representation packages the same fourth defect into one cross-color covariance. Its construction is the Ising case of [van Engelenburg, Heeney, and Lis, *Double cluster swapping for spin models*, Sections 3.2–3.4](https://arxiv.org/html/2609.01362v1#S3), whose fixed-version [HTML](../input/arxiv/2609.01362v1/paper.html) and [metadata](../input/arxiv/2609.01362v1/metadata.json) are archived. The normalization and identities needed here are derived directly below. No planar scaling theorem from related work is used.

First work in a finite free graph. Take independent Ising configurations \(\sigma,\sigma'\) at the same inverse temperature and put

\[
a_x=\frac{\sigma_x+\sigma'_x}{2},\qquad
b_x=\frac{\sigma_x-\sigma'_x}{2},\qquad
\rho_x=\sigma_x\sigma'_x.
\tag{21}
\]

Exactly one of \(a_x,b_x\) is nonzero: \(a_x=\sigma_x\mathbf1_{\{\rho_x=+1\}}\), \(b_x=\sigma_x\mathbf1_{\{\rho_x=-1\}}\). The two-replica interaction is

\[
\beta\sum_{xy}(\sigma_x\sigma_y+\sigma'_x\sigma'_y)
=2\beta\sum_{xy}(a_xa_y+b_xb_y).
\tag{22}
\]

Conditional on \(\rho\), the nonzero \(a\)- and \(b\)-spins are independent free Ising systems on their respective induced subgraphs, each with coupling \(2\beta\). Give each color its ordinary conditional FK representation, with edge parameter \(1-e^{-4\beta}\). Let \(\Gamma\) consist of \(\rho\) and the two bond configurations. Given \(\Gamma\), all active clusters in both colors have independent fair signs. The two colors are vertex-disjoint, and their bond configurations are not independent after averaging over \(\rho\).

Write \(A_{ij}^+\) for the event that labels \(i,j\) belong to the same active plus cluster, and define \(A_{kl}^-\) similarly. Activity is part of the event, including when labels coincide. If \(G_{ij}=\mathbb E\sigma_i\sigma_j\), then

\[
\mathbb P_\Gamma(A_{ij}^{\pm})=\frac12G_{ij},
\qquad
\mathbb P_\Gamma(A_{12}^+\cap A_{34}^-)
=\mathbb E[a_1a_2b_3b_4].
\tag{23}
\]

The expansion in the two independent replicas gives

\[
\mathbb E[a_1a_2b_3b_4]
=\frac18\left(S_4+G_{12}G_{34}-G_{13}G_{24}-G_{14}G_{23}\right).
\tag{24}
\]

Consequently,

\[
\boxed{\quad
U_4(x_1,x_2,x_3,x_4)
=8\operatorname{Cov}_{\Gamma}
\bigl(\mathbf1_{A_{12}^+},\mathbf1_{A_{34}^-}\bigr).
\quad}
\tag{25}
\]

The familiar Ising sign \(U_4\le0\) is therefore negative correlation between these particular cross-color events. Proposition 6 of the cited source supplies negative association for the broader class of increasing cross-color observables, but the particular sign in (25) already follows from the retained Ising fourth inequality.

For four distinct vertices whose paired endpoints are connected by positive couplings, the two-point denominators are positive; this includes the connected free boxes of the target model. Combining (23)–(25) with the [original current identity](non-gaussian-route.md#exact-current-identity) gives the exact normalized relation

\[
\boxed{\quad
\frac{-U_4}{2G_{12}G_{34}}
=1-
\frac{\mathbb P_\Gamma(A_{12}^+\cap A_{34}^-)}
{\mathbb P_\Gamma(A_{12}^+)\mathbb P_\Gamma(A_{34}^-)}.
\quad}
\tag{26}
\]

The left side is the usual sourced-current connection probability. Thus a quantitative relative negative-association gap in this coupled representation is exactly the required current lower bound, with the same pairing normalization. The equality does not replace that gap by mere strict negativity at each finite mesh.

The same calculation integrates against arbitrary four compact lattice probes. Let \(Q_j^+(f,g)\) and \(Q_j^-(f,g)\) be the conditional covariance forms of \(b_j\sum_x a_xf(x/N_j)\) and \(b_j\sum_x b_xf(x/N_j)\), respectively, given \(\Gamma\). Then

\[
\kappa_4(X_j(f_1),\ldots,X_j(f_4))
=8\operatorname{Cov}_{\Gamma}
\bigl(Q_j^+(f_1,f_2),Q_j^-(f_3,f_4)\bigr),
\qquad
\mathbb E Q_j^{\pm}(f,g)=\tfrac12\mathbb E[X_j(f)X_j(g)].
\tag{27}
\]

All formulas in this section can be used for the prescribed infinite-volume state by first taking the finite free-box exhaustion. Their sides are finite sums of convergent spin correlations, so the limits of the specified marginal and joint connection probabilities exist. No identification of a limiting infinite-graph connectivity event, or of a continuum two-color FK geometry, is needed for these equalities.

## Remaining estimate and review

The ordinary FK identity separates cluster mass from geometry fluctuations, and (17) shows that both are regular rather than contact contributions. It supplies useful upper bounds and a conditional Gaussian criterion, but no positive macroscopic mass or strict fluctuation gap. The rotated representation offers the equivalent cross-color target (26), with the hard-core exclusion of the two colors visible. Its negative-association sign alone still gives no uniform relative gap on separated macroscopic configurations. These are exact formulations for the prescribed Ising model, not substitute model constructions or an endpoint exclusion.

The complete note passed independent written review. The collision-free measure argument also received a separate audit of the Borel extension and pathwise diffuseness implication. Two reviewers checked the rotated-replica factor \(8\), the normalization in (26), signed-probe integration, repeated-label conventions, finite-free-box exhaustion, and source provenance. The opening summary was corrected to identify the negative fourth cumulant; all displayed identities passed unchanged.
