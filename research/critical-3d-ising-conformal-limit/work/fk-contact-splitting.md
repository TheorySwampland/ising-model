# FK criterion for an independent contact component

The [Gibbs/FK allocation](gibbs-fk-allocation.md) now constructs a bounded random intensity \(A\le c\,dx\) removable from the joint FK covariance limit as a positive quadratic form. It leaves the possible remaining intensity \(c\,dx-A\), so the full-contact covariance and geometric questions below remain open.

Written 2026-10-02. The contact-moment identity alone does not prove that Gaussian white noise can be subtracted independently from an Ising tangent. This note gives a sufficient FK geometry estimate and proves the resulting decomposition. The estimate says that clusters whose physical diameter tends to zero carry the entire contact covariance. It is an additional input, not a consequence established here for the critical model. Unconditionally, every subsequential limit of the lattice FK conditional-covariance measures has deterministic diagonal part equal to the contact covariance; the final proof section establishes this weaker conclusion separately.

The separate [Gibbs cell theorem](gibbs-contact-splitting.md) now proves the independent white-noise law decomposition for every actual critical-model tangent, without the geometric hypothesis below. It uses conditional cell fluctuations and does not establish diameter capture or whole-FK-cluster extraction.

## Setting and criterion

Use the exact critical free nearest-neighbor Ising state on \(\mathbb Z^3\) and its free Edwards–Sokal coupling \((\omega,\sigma)\). Critical magnetization continuity excludes an infinite FK cluster, so conditional on \(\omega\), every cluster \(C\) has an independent fair sign \(\varepsilon_C\). The convention and its source are recorded in [FK boundary prediction](fk-boundary-prediction.md) and [conditional white noise](fk-conditional-white-noise.md).

Let \(N_j\to\infty\) be a sequence along which the susceptibility-normalized fields

\[
b_j=(N_j^3\chi_{N_j})^{-1/2},
\qquad X_j(f)=b_j\sum_x f(x/N_j)\sigma_x
\tag{1}
\]

converge to a field tangent \(X\), with all moments as in [compactness](compactness-route.md). Its covariance measure has the form

\[
C=c\delta_0+C_0(z)\,dz,
\qquad c\ge0,
\tag{2}
\]

and its moment measures satisfy the [Gaussian contact identity](contact-moment-decomposition.md). Write \(C(0)\) for the FK cluster of the origin and define

\[
\kappa_j(r)
=\frac{1}{\chi_{N_j}}
\mathbb E_\phi\left[|C(0)|\,
\mathbf1_{\{\operatorname{diam}_\infty C(0)\le rN_j\}}\right].
\tag{3}
\]

The sufficient hypothesis is

\[
\boxed{
\lim_{r\downarrow0}\liminf_{j\to\infty}\kappa_j(r)=c.
}
\tag{4}
\]

Under (4), there exists a random tempered distribution \(Y\), independent of Gaussian white noise \(W_c\) of covariance \(c\int fg\), such that

\[
X\overset{\mathrm{law}}=W_c+Y.
\tag{5}
\]

The covariance of \(Y\) is \(C_0\), and all of its moment measures are the regular measures \(s_n(x_1,\ldots,x_n)\,dx_1\cdots dx_n\) in the contact identity. In particular that regular hierarchy is ordinarily stochastically positive under (4).

The hypothesis is about diameter-weighted cluster susceptibility, not just the mass of each individual cluster. When \(c=0\), the asserted decomposition is trivial, and (4) holds automatically by the upper bound below.

When \(C_0=0\), the existing [pure-contact theorem](contact-white-noise-criterion.md) already identifies \(X\) as Gaussian white noise without (4). The new sufficient criterion is therefore principally useful when both the contact and regular covariance parts are nonzero.

## Meaning of covariance capture

Since a cluster of diameter at most \(rN_j\) containing the origin lies in \([-rN_j,rN_j]^3\),

\[
0\le\kappa_j(r)
\le\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}
\longrightarrow
c+\int_{[-r,r]^3}C_0(z)\,dz
\quad\text{for fixed }r>0.
\tag{6}
\]

The convergence on the right follows from covariance-measure convergence; the cube boundary carries no limiting mass. Thus the iterated lower limit in (4) exists by monotonicity in \(r\), and can never exceed \(c\).

More explicitly, the nonnegative deficit in (6) is

\[
\begin{aligned}
\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}-\kappa_j(r)
={}&\frac1{\chi_{N_j}}
\sum_{|z|_\infty\le rN_j}
\phi\left(0\leftrightarrow z,\;
\operatorname{diam}_\infty C(0)>rN_j\right).
\end{aligned}
\tag{7}
\]

Condition (4) is equivalent to the iterated \(\lim_{r\downarrow0}\limsup_j\) of (7) being zero. It says that the limiting contact mass is not carried by clusters that extend beyond the same shrinking physical scale. Covariance collapse controls \(\phi(0\leftrightarrow z)\), but it does not by itself control this diameter-marked event.

Choose a deterministic decreasing sequence of radii tending to zero and then choose a sufficiently slow diagonal sequence \(r_j\downarrow0\). Equations (4) and (6) allow this choice so that

\[
\kappa_j(r_j)\longrightarrow c.
\tag{8}
\]

For clarity, at a fixed sufficiently small radius the lower limit in (4) bounds \(\kappa_j\) eventually from below by \(c-o(1)\), and the convergent upper bound in (6) bounds it eventually from above by \(c+o(1)\). Use each radius only after both bounds hold. This is a deterministic diagonal choice along the given field sequence.

## Selected cluster covariance

Call a cluster selected when \(\operatorname{diam}_\infty C\le r_jN_j\), and put

\[
\begin{aligned}
m_{j,C}(f)&=b_j\sum_{x\in C}f(x/N_j),\\
A_j(f)&=\sum_{C\text{ selected}}\varepsilon_Cm_{j,C}(f),\\
B_j(f)&=\sum_{C\text{ unselected}}\varepsilon_Cm_{j,C}(f),\\
Q_j^{\mathrm s}(f,g)&=\sum_{C\text{ selected}}m_{j,C}(f)m_{j,C}(g),\\
R_j^{\mathrm s}(h)&=\sum_{C\text{ selected}}m_{j,C}(h)^4.
\end{aligned}
\tag{9}
\]

Thus \(X_j=A_j+B_j\). For compact tests the sums involve finitely many clusters; for Schwartz tests absolute summability of the lattice weights defines the fields directly.

Translation invariance and (3) give, for compact smooth \(f,g\),

\[
\begin{aligned}
\mathbb E Q_j^{\mathrm s}(f,g)
={}&\frac1{\chi_{N_j}}\sum_z
\phi\left(0\leftrightarrow z,\;
\operatorname{diam}_\infty C(0)\le r_jN_j\right)\\
&\hspace{12mm}\cdot
N_j^{-3}\sum_x f(x/N_j)g((x+z)/N_j).
\end{aligned}
\tag{10}
\]

Only \(|z|_\infty\le r_jN_j\) contributes. Uniform continuity of \(g\), followed by the Riemann-sum limit, makes the last line \(\int fg+o(1)\), uniformly in those \(z\). Since the sum of the normalized nonnegative coefficients is \(\kappa_j(r_j)\), (8) yields

\[
\mathbb E Q_j^{\mathrm s}(f,g)\longrightarrow c\int fg.
\tag{11}
\]

## A fourth-moment localization

Let \(S_{4,j}\) be the full positive atomic fourth-moment measure of \(X_j\). For a labelled four-tuple of lattice sites, conditional sign averaging says that its spin product has expectation one exactly when every FK cluster meets the tuple an even number of times, counting repeated labels. Otherwise its conditional expectation is zero.

The event that labels 1 and 2 lie in one selected cluster and labels 3 and 4 lie in one selected cluster implies this even-parity condition. The two clusters may coincide; the implication remains valid. It also implies that both corresponding pair distances are at most \(r_jN_j\). Consequently, for every nonnegative compact smooth \(h\),

\[
\mathbb E\bigl[Q_j^{\mathrm s}(h,h)^2\bigr]
\le
\int h(x_1)h(x_2)h(x_3)h(x_4)
\mathbf1_{F_{r_j}}(x)\,S_{4,j}(dx),
\tag{12}
\]

where

\[
F_r=\{x:|x_1-x_2|_\infty\le r,
\ |x_3-x_4|_\infty\le r\}.
\]

Similarly, the event that all four labels lie in one selected cluster implies even parity and tuple diameter at most \(r_jN_j\). Hence

\[
\mathbb E R_j^{\mathrm s}(h)
\le\int h(x_1)h(x_2)h(x_3)h(x_4)
\mathbf1_{H_{r_j}}(x)\,S_{4,j}(dx),
\tag{13}
\]

where \(H_r=\{x:\max_{p,q}|x_p-x_q|_\infty\le r\}\). These are direct FK inequalities for the selected clusters. They do not assume that the selected spin subsystem is itself an Ising model.

For any fixed \(r>0\), eventually \(F_{r_j}\subset F_r\) and \(H_{r_j}\subset H_r\). Vague convergence \(S_{4,j}\to S_4\), the compact support of \(h^{\otimes4}\), and the closed-set Portmanteau bound therefore give upper bounds by the corresponding limiting integrals at radius \(r\). Let \(r\downarrow0\) only after this step. The contact theorem gives

\[
S_4\big|_{F_0}
=c^2\,dx_1\delta_{x_1}(dx_2)
\,dx_3\delta_{x_3}(dx_4),
\qquad S_4(H_0)=0.
\tag{14}
\]

Indeed, the only contact matching charging \(F_0=\{x_1=x_2,\ x_3=x_4\}\) is \(\{\{1,2\},\{3,4\}\}\); the other matchings require their diffuse pair centers to coincide. The total coincidence set \(H_0\) has zero mass. Continuity from above of the compactly weighted limiting measure now proves

\[
\limsup_j\mathbb E\bigl[Q_j^{\mathrm s}(h,h)^2\bigr]
\le c^2\left(\int h^2\right)^2,
\qquad
\mathbb E R_j^{\mathrm s}(h)\longrightarrow0.
\tag{15}
\]

Together with (11), the first inequality is exactly the upper bound needed to conclude

\[
Q_j^{\mathrm s}(h,h)\longrightarrow c\int h^2
\quad\text{in }L^2(\phi).
\tag{16}
\]

For a signed compact smooth \(f\), choose a nonnegative compact smooth \(h\ge|f|\) and use

\[
Q_j^{\mathrm s}(f,f)
=\tfrac12Q_j^{\mathrm s}(h+f,h+f)
+\tfrac12Q_j^{\mathrm s}(h-f,h-f)
-Q_j^{\mathrm s}(h,h).
\tag{17}
\]

Polarization then proves \(L^2\) convergence to \(c\int fg\) for every pair of compact smooth tests.

## Conditional Gaussian limit and independence

Let \(\mathcal G_j\) contain the whole FK geometry and the signs of every unselected cluster. Conditional on \(\mathcal G_j\), the selected signs are still independent and fair. For a finite list of compact smooth tests \(f_1,\ldots,f_k\), choose a nonnegative compact smooth envelope \(h\ge\sum_i|f_i|\). Equation (15) implies

\[
\phi\left(\max_{C\text{ selected}}m_{j,C}(h)>\epsilon\right)
\le\epsilon^{-4}\mathbb E R_j^{\mathrm s}(h)
\longrightarrow0.
\tag{18}
\]

For fixed real \(t_1,\ldots,t_k\), put \(f_t=\sum_i t_if_i\). On the event that all selected \(|m_{j,C}(f_t)|\) are sufficiently small, the finite cosine product satisfies

\[
\begin{aligned}
\log\mathbb E[e^{iA_j(f_t)}\mid\mathcal G_j]
&=\sum_{C\text{ selected}}\log\cos m_{j,C}(f_t)\\
&=-\tfrac12Q_j^{\mathrm s}(f_t,f_t)
+O_t(R_j^{\mathrm s}(h)).
\end{aligned}
\tag{19}
\]

The exceptional event has vanishing probability by (18). Equations (15)–(17) show that the conditional characteristic function converges in probability, and hence in \(L^1\) by boundedness, to \(\exp(-c\int f_t^2/2)\). In particular,

\[
\sup_{\substack{Z_j\ \mathcal G_j\text{-measurable}\\|Z_j|\le1}}
\left|\mathbb E\left[Z_j
\left(e^{iA_j(f_t)}-e^{-c\int f_t^2/2}\right)\right]\right|
\longrightarrow0.
\tag{20}
\]

This includes \(Z_j=e^{iB_j(g)}\), or the characteristic function of any finite vector of unselected-cluster smears. It proves independence of the Gaussian limit from the remaining signed field, as well as from the FK geometry.

## Residual field and moment

Both \(A_j\) and \(B_j\) are random tempered distributions. Conditional on the geometry, they are independent and centered. Thus for either \(Z_j=A_j\) or \(Z_j=B_j\), conditional Jensen gives, for every real Schwartz test and integer \(m\ge1\),

\[
\mathbb E|Z_j(f)|^{2m}
\le\mathbb E|X_j(f)|^{2m}.
\tag{21}
\]

For example, condition first on the geometry and all unselected signs; averaging the selected signs sends \(X_j(f)\) to \(B_j(f)\), and convexity proves its inequality. The other case is identical. In particular each component inherits the covariance seminorm bounds and higher-moment bounds used in the [tempered-distribution compactness argument](compactness-route.md). The two components are therefore jointly tight in the same distribution topology; their mixed moments are uniformly integrable by (21) and Hölder's inequality.

Take any jointly convergent subsequence. The compact-test characteristic functions in (19) identify the first component as \(W_c\); (20) makes the second component \(Y\) independent of it. Compact smooth tests determine tempered distributions, and the inherited covariance bounds extend the identities to Schwartz tests. Since \(A_j+B_j=X_j\), their sum has the given law of \(X\), proving (5). Equivalently, the residual characteristic functional is necessarily

\[
\mathbb E e^{iY(f)}
=e^{c\int f^2/2}\,\mathbb E e^{iX(f)}.
\tag{22}
\]

Existence of the subsequential residual law proves the positive definiteness that a merely formal Gaussian deconvolution would leave open. Formula (22) also gives uniqueness of the residual law and hence convergence of the full selected decomposition along the chosen \(r_j\).

Moment convergence and independence give covariance \(C_0\) for \(Y\). At every higher order, expand the independent sum \(W_c+Y\). Its Gaussian terms are indexed by exactly the partial matchings in the contact theorem. The term with no Gaussian factor is the corresponding moment of \(Y\); all other terms contain a lower-order moment of \(Y\). Induction in the order, starting with the zeroth and second moments, therefore identifies its moment functional with the regular hierarchy \(s_n\,dx\). This finite-order comparison requires no convergence of an infinite power series. Odd moments vanish by the inherited simultaneous sign symmetry. In particular, for every polynomial \(P\) in compact smooth smears,

\[
L_0(P^*P)=\mathbb E|P(Y)|^2\ge0.
\tag{23}
\]

## Deterministic contact in the conditional covariance

This section does not assume (4). Along any of the field sequences above, define the positive random Radon measure

\[
\mathsf Q_j(dx_1,dx_2)
=b_j^2\sum_{x,y\in\mathbb Z^3}
\mathbf1_{\{x\leftrightarrow y\}}
\delta_{x/N_j}(dx_1)\delta_{y/N_j}(dx_2).
\tag{24}
\]

It is the lattice field's conditional covariance measure given the FK geometry: \(\mathsf Q_j(f\otimes g)=\mathbb E[X_j(f)X_j(g)\mid\omega]\). The following conclusion concerns random-measure limits of (24); it does not require constructing a continuum FK sigma-field.

For a nonnegative compact smooth \(h\), conditional Jensen gives, for every integer \(m\ge1\),

\[
\mathbb E\bigl[\mathsf Q_j(h\otimes h)^m\bigr]
\le\mathbb E|X_j(h)|^{2m}.
\tag{25}
\]

Indeed, \(\mathsf Q_j(h\otimes h)=\mathbb E[X_j(h)^2\mid\omega]\). The right side is uniformly bounded along the field sequence. Given a compact spatial set \(K\), choose \(h\ge1\) on \(K\). Then \(\mathsf Q_j(K\times K)\le\mathsf Q_j(h\otimes h)\), so (25) supplies uniform moments of every order for each local mass. A compact exhaustion of \(\mathbb R^6\), Markov's inequality, and the compactness criterion for positive Radon measures give tightness of the laws of \(\mathsf Q_j\) in the vague topology. Extract a subsequence with random-measure limit \(\mathsf Q\).

The same local bounds justify taking expectations through this limit. More explicitly, integration against a compact continuous test is continuous in the vague topology and is dominated by a constant times a local mass. Its uniform second moment gives uniform integrability. The map \(q\mapsto q\otimes q\) is continuous for positive Radon measures in the vague topology, by approximation on compact sets with finite sums of product tests. Integrals of compact tests against \(\mathsf Q_j\otimes\mathsf Q_j\) are bounded by a constant times a local mass squared; the uniform third moment in (25) gives their uniform integrability. Consequently first and tensor-square expectations converge along the extracted subsequence.

The exact FK parity identity used in (12), now without selecting clusters, gives the measure inequality

\[
\mathbb E\mathsf Q_j=S_{2,j},
\qquad
\mathbb E[\mathsf Q_j^{12}\otimes\mathsf Q_j^{34}]
\le S_{4,j}.
\tag{26}
\]

For the second inequality, simultaneous connectivity of labels 1 with 2 and 3 with 4 forces every cluster to contain an even number of the four labels. It remains true when the two connected pairs share a cluster or when lattice labels repeat. Passing against compact nonnegative continuous tests, using the just-proved uniform integrability and moment-measure convergence, yields

\[
\mathbb E\mathsf Q=S_2,
\qquad
\mathbb E[\mathsf Q^{12}\otimes\mathsf Q^{34}]\le S_4.
\tag{27}
\]

Each \(\mathsf Q_j\) is symmetric and positive semidefinite as a covariance form. These properties pass to \(\mathsf Q\) by testing on a countable dense family of compact continuous functions and then using local finiteness. They do not require an identification of \(\mathsf Q\) with a conditional covariance on the limiting field's probability space.

Define a random spatial measure \(D\) by restricting \(\mathsf Q\) to its diagonal and identifying that diagonal with \(\mathbb R^3\):

\[
D(A)=\mathsf Q\bigl(\{(x,x):x\in A\}\bigr)
\quad\text{for Borel }A\subset\mathbb R^3.
\]

Restrictions are taken only after obtaining (27). Tonelli's theorem commutes these restrictions with expectation. The two-point decomposition and the double-contact formula (14) therefore give

\[
\mathbb ED=c\,dx,
\qquad
\mathbb E[D\otimes D]\le c^2\,dx\,dy.
\tag{28}
\]

For every nonnegative compact continuous \(f\), (28) implies

\[
0\le\operatorname{Var}(D(f))
\le c^2\left(\int f\right)^2-
\left(c\int f\right)^2=0.
\]

A countable determining family of such tests gives, on one event of probability one, \(D=c\,dx\). Thus every extracted limit satisfies the unconditional identity

\[
\boxed{
\mathsf Q\big|_{\{x_1=x_2\}}
=c\,dx_1\delta_{x_1}(dx_2)
\quad\text{almost surely}.
}
\tag{29}
\]

The diagonal part is deterministic, even though the rest of \(\mathsf Q\) may remain random. This does not establish that \(\mathsf Q-c\delta\) is positive semidefinite as a covariance form. Removing the diagonal leaves a nonnegative measure, but nonnegativity of a measure on the product space is different from nonnegativity of its quadratic form on signed tests. Nor does (29) show that the limiting signed cluster contribution is Gaussian. Therefore (29) does not by itself prove the independent splitting (5); the diameter-capture argument supplies additional information.

## Scope and missing estimate

Condition (4) has not been proved for the exact critical model. A cluster may put substantial squared mass in a small region while reaching a large distance through a thin connection. The covariance sees the local mass; it does not separately record the cluster diameter. The same issue appears in the [mass-weighted radius criterion for boundary prediction](fk-boundary-prediction.md#closed-boundary-and-white-tangent).

Nor is (4) asserted necessary for stochastic positivity of the regular hierarchy. An independent Gaussian component could arise from clusters with vanishing normalized mass and macroscopic diameter; their signed sums can obey a conditional central limit theorem without satisfying the diameter selection used here. Ordinary positivity of \(L_0\) is a property of the limiting field law, whereas (4) constrains the joint lattice FK geometry along its realizing sequence. No converse passage from the former to the latter has been proved.

The unconditional contact theorem and its OS-space identification remain valid without (4). This result provides an explicit sufficient geometry input for the stronger independent decomposition, together with a direct fourth-moment proof that no additional conditional concentration assumption is needed once the contact covariance is captured.

## Review

An independent reviewer and the coordinating reviewer read the complete conditional splitting proof and passed the deficit equivalence, radius diagonal, FK parity estimates, fixed-tube limiting order, covariance concentration, conditional independence, signed Schwartz Jensen bound, distributional tightness, and residual-moment induction. Both then separately read and passed the complete deterministic conditional-covariance section, including random-measure tightness, tensor-square uniform integrability, the parity inequality, post-limit diagonal restriction, and the zero-variance conclusion. The new estimates are derived above from FK sign parity, limiting contact measures, and conditional Jensen; no additional lattice cluster estimate is invoked as an established theorem.
