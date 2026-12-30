# Boundary prediction from a current hitting event

Written 2026-10-02. On every finite zero-field ferromagnetic Ising graph, the prediction of a spin from an arbitrary observed set is bounded by the probability that its double-current component hits that set. There is a sourced-pair version, so the result also bounds every nonnegative linear spin target. An exact identity expresses the excess of the current bound over the actual prediction as a sum of partition-ratio variances. A stronger single-spin estimate places the Hellinger affinity between the conditional variance and the current avoidance probability.

The result gives an Ising-specific upper bound for prediction from a union of observed sets. By itself, it leaves a comparison between a half-space current hitting mass and the reflected covariance. The separate reflected-current screen supplies that comparison for a reflected separator, and combines it with this theorem to obtain prediction from a whole cube boundary along a hypothetical white tangent. A converse for an arbitrary observed set is not asserted here.

The model and ultimate objective remain those of [the entry](../../../../../../author/source/ENTRY.md) and [the complete problem](../../../../../../author/source/input/problem.md).

## Finite-graph convention

Let \(\mathcal G=(V,E)\) be a finite graph, with couplings \(J_e\ge0\), zero external field, and free boundary. Missing edges have coupling zero. For \(U\subset V\), an arbitrary real field \(h=(h_i)_{i\in U}\), and a parity source set \(A\subset U\), put

\[
Z_U(h;A)=2^{-|U|}\sum_{\sigma\in\{-1,1\}^U}
\left(\prod_{i\in A}\sigma_i\right)
\exp\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right).
\tag{1}
\]

Write \(Z_U(h)=Z_U(h;\varnothing)\), \(Z_U=Z_U(0)\), and \(Z_\varnothing=1\). Thus \(Z_U\) is the sourceless current partition function, without a factor \(2^{|U|}\). In the zero-field law on \(V\), set

\[
G_{xy}=\mathbb E[\sigma_x\sigma_y],\qquad
A_{xy}=\{x\}\mathbin\triangle\{y\}.
\]

In particular, \(A_{xx}=\varnothing\) and \(G_{xx}=1\). Labels are retained even when their parity sources cancel.

For a current \(n\in\mathbb Z_+^{E(U)}\), its source set \(\partial n\) consists of the vertices with odd incident current, and

\[
w_U(n)=\prod_{e\subset U}\frac{J_e^{n_e}}{n_e!}.
\]

Use \(0^0=1\). Whenever \(G_{xy}>0\), let \(\mathbb P_V^{xy,0}\) be the law of independent currents with source sets \(A_{xy}\) and \(\varnothing\), and let \(C_x\) be the component of the labelled vertex \(x\) in their union support. For distinct \(x,y\), the source constraint forces \(y\in C_x\). For \(x=y\), this is the ordinary double-sourceless law.

It is useful to define weighted hitting and avoidance masses without dividing by \(G_{xy}\):

\[
\begin{aligned}
H_{xy}(B)&=\frac1{Z_V^2}
\sum_{\substack{\partial n_1=A_{xy}\\\partial n_2=\varnothing}}
w_V(n_1)w_V(n_2)\mathbf1\{C_x\cap B\ne\varnothing\},\\
K_{xy}(B)&=\frac1{Z_V^2}
\sum_{\substack{\partial n_1=A_{xy}\\\partial n_2=\varnothing}}
w_V(n_1)w_V(n_2)\mathbf1\{C_x\cap B=\varnothing\}.
\end{aligned}
\tag{2}
\]

These definitions always make sense and satisfy

\[
H_{xy}(B)+K_{xy}(B)=G_{xy}.
\tag{3}
\]

If \(G_{xy}>0\), they are \(G_{xy}\) times the corresponding current probabilities. If \(G_{xy}=0\), both masses vanish; no current probability with zero normalizer is used. This includes vertices in different positive-coupling components.

For \(C\subset V\) containing the labelled vertices \(x,y\), define

\[
W_{xy}(C)=
\sum_{\substack{\partial n_1=A_{xy},\ \partial n_2=\varnothing\\
\text{the union support is connected on }C}}
w_C(n_1)w_C(n_2)\ge0.
\tag{4}
\]

The currents in (4) live on the induced graph \(\mathcal G[C]\), and their union must connect every vertex of \(C\). A one-vertex union is connected, so \(W_{xx}(\{x\})=1\). Decomposing the full current sum by the exact component of \(x\) gives

\[
K_{xy}(B)=\frac1{Z_V^2}
\sum_{\substack{C\subset V\setminus B\\x,y\in C}}
W_{xy}(C)Z_{V\setminus C}^2.
\tag{5}
\]

Every edge crossing \(C\) has zero current in both replicas, which explains the induced complement and its squared partition function. Repeated labels still require the labelled vertex to belong to \(C\).

## Signed-field component identity

The finite-graph switching lemma used here is the usual combinatorial identity; see [Duminil-Copin, Frame 5](https://arxiv.org/abs/2208.00864v1), whose source is archived locally, or the full proof in the archived Aizenman–Duminil-Copin–Sidoravicius source. The following signed-field use is justified algebraically, without assigning a probability measure to signed currents.

For arbitrary real \(h\) on a finite induced graph \(I\), and labelled vertices \(x,y\in I\), one has

\[
\boxed{
Z_I(h)^2\operatorname{Cov}_{I,h}(\sigma_x,\sigma_y)
=\sum_{\substack{C\subset I\\x,y\in C}}
W_{xy}(C)Z_{I\setminus C}(h)^2.
}
\tag{6}
\]

On the right, \(h\) is merely restricted to the remaining vertices. In particular, no field from a deleted spin is added.

To prove (6), add one ghost vertex \(g\), with edge coupling \(h_i\) between \(i\) and \(g\). The high-temperature expansion of (1) identifies \(Z_I(h)\), \(Z_I(h;\{x\})\), and \(Z_I(h;A_{xy})\) with ghost-current sums having sources respectively

\[
\varnothing,\qquad \{x,g\},\qquad A_{xy}.
\]

All these series converge absolutely, bounded by the expansion with absolute values of every coupling. At a fixed total current \(n_1+n_2\), switching preserves its edge occupations. The sign from the ghost couplings therefore stays the same. The usual counting proof of switching applies term by term and gives

\[
\begin{aligned}
&Z_I(h;A_{xy})Z_I(h)
-Z_I(h;\{x\})Z_I(h;\{y\})\\
&\quad=
\sum_{\substack{\partial n_1=A_{xy}\\\partial n_2=\varnothing}}
w(n_1)w(n_2)\mathbf1\{x\not\leftrightarrow g\}.
\end{aligned}
\tag{7}
\]

The factor is exactly one. For \(x\ne y\), switching the pair \(\{x,g\}\) converts the second product into the first source assignment restricted to \(x\leftrightarrow g\). The source constraint already connects \(x\) to \(y\). For \(x=y\), the same switch subtracts the \(\{x,g\},\{x,g\}\) sum from the \(\varnothing,\varnothing\) sum. Thus (7) includes the variance identity.

On the event in (7), the component \(C_x\) is contained in \(I\). Its internal couplings are nonnegative, so its total weight is \(W_{xy}(C_x)\). All crossing currents vanish, and the exterior signed-current sum is \(Z_{I\setminus C_x}(h)^2\). Absolute convergence permits grouping by \(C_x\), proving (6). Positivity is recovered after this grouping: every coefficient \(W_{xy}(C)\) and every squared exterior partition function is nonnegative.

## Prediction and its exact remainder

Fix an observed set \(B\subset V\), initially disjoint from \(x,y\), and write \(I=V\setminus B\). For a boundary configuration \(\eta\in\{-1,1\}^B\), put

\[
q_\eta=2^{-|B|}\exp\left(\sum_{e\subset B}J_e\eta_e\right),
\qquad
h_i^\eta=\sum_{b\in B}J_{ib}\eta_b.
\tag{8}
\]

The conditional law in \(I\) has field \(h^\eta\), which generally has both signs, and its actual boundary marginal is

\[
\mu_B(\eta)=\frac{q_\eta Z_I(h^\eta)}{Z_V}.
\tag{9}
\]

For each \(C\subset I\), set

\[
r_C(\eta)=\frac{Z_{I\setminus C}(h^\eta)}{Z_I(h^\eta)}.
\tag{10}
\]

The denominator is strictly positive. Summing over the retained boundary spins gives the exact mean

\[
\mathbb E_{\mu_B}r_C
=\frac1{Z_V}\sum_\eta q_\eta Z_{I\setminus C}(h^\eta)
=\frac{Z_{V\setminus C}}{Z_V}.
\tag{11}
\]

Let \(m_x(B)=\mathbb E[\sigma_x\mid\sigma_B]\) and
\(P_{xy}(B)=\mathbb E[m_x(B)m_y(B)]\). Averaging (6), using (5) and (11), proves

\[
\boxed{
\begin{aligned}
\mathbb E[\operatorname{Cov}(\sigma_x,\sigma_y\mid\sigma_B)]
&=K_{xy}(B)+S_{xy}(B),\\
S_{xy}(B)
&=\sum_{\substack{C\subset I\\x,y\in C}}
W_{xy}(C)\operatorname{Var}_{\mu_B}(r_C)\ge0,\\
P_{xy}(B)&=H_{xy}(B)-S_{xy}(B)\le H_{xy}(B).
\end{aligned}
}
\tag{12}
\]

Equivalently, the inequality follows term by term from weighted Cauchy–Schwarz:

\[
\sum_\eta q_\eta\frac{Z_{I\setminus C}(h^\eta)^2}{Z_I(h^\eta)}
\ge \frac{Z_{V\setminus C}^2}{Z_V}.
\]

The variance formula in (12) retains its entire slack. If an endpoint belongs to \(B\), its conditional covariance with the other endpoint is zero, \(P_{xy}(B)=G_{xy}\), and \(H_{xy}(B)=G_{xy}\). The sum defining \(S_{xy}\) is then empty. Thus (12) extends to every observed set without an endpoint restriction.

For \(G_{xy}>0\), the main bound is

\[
\boxed{
\mathbb E[m_x(B)m_y(B)]
\le G_{xy}\mathbb P_V^{xy,0}(C_x\cap B\ne\varnothing).
}
\tag{13}
\]

The unnormalized version (12) covers zero correlations without taking a ratio. Indeed, different positive-coupling components are independent under the spin law, so their predictors also have zero cross expectation.

## Nonnegative linear target and union

Let \(w_x\ge0\), and put

\[
M=\sum_xw_x\sigma_x,\quad
P_M(B)=\mathbb E[\mathbb E(M\mid\sigma_B)^2],\quad
H_M(B)=\sum_{x,y}w_xw_yH_{xy}(B),\quad
S_M(B)=\sum_{x,y}w_xw_yS_{xy}(B).
\]

Summing (12), including all repeated-label terms, gives

\[
\boxed{P_M(B)=H_M(B)-S_M(B)\le H_M(B),\qquad S_M(B)\ge0.}
\tag{14}
\]

Nonnegativity of the coefficients is used here: entrywise positivity of the remainders alone does not justify the same inequality for arbitrary signed coefficients. A common nonnegative scalar normalization may be absorbed into \(w\).

For any finite collection of observed sets, the ordinary union bound in each fixed source-pair current sum yields

\[
\boxed{
P_M\left(\bigcup_{j=1}^kB_j\right)
\le H_M\left(\bigcup_{j=1}^kB_j\right)
\le\sum_{j=1}^kH_M(B_j).
}
\tag{15}
\]

The sets need not be disjoint. This gives a graph-independent Ising estimate for the union through current masses; it does not replace the right side by \(\sum_jP_M(B_j)\).

There is also a direct nonlinear consequence. Suppose a real spin observable \(F\) has a nonnegative linear envelope \(M=\sum_xw_x\sigma_x\) in the sense that

\[
|F(\tau)-F(\sigma)|\le M(\tau)-M(\sigma)
\quad\text{whenever }\sigma\le\tau.
\]

Conditional ferromagnetic Ising laws are monotone in their fixed boundary spins. A monotone coupling therefore shows that both \(\mathbb E[M\mid\sigma_B]+\mathbb E[F\mid\sigma_B]\) and their difference are increasing functions of \(\sigma_B\). Association of the actual boundary marginal gives

\[
\boxed{
\operatorname{Var}\bigl(\mathbb E[F\mid\sigma_B]\bigr)
\le P_M(B)\le H_M(B).
}
\tag{15a}
\]

For example, if \(F=\varphi(X_1,\ldots,X_r)\), \(X_i=b\sum_xf_{i,x}\sigma_x\), and \(\varphi\) has coordinate Lipschitz constants \(a_i\), take \(w_x=b\sum_i a_i|f_{i,x}|\), with \(b\ge0\). This does not require \(F\) to be increasing or odd.

## Clearing the observed current component

The hitting matrix has an additional positive semidefinite representation. Sample two sourceless currents on \(V\), let \(C(B)\) be the union of all their components meeting \(B\), and put \(R_B=V\setminus C(B)\). Write \(G_{R_B}\) for the free covariance on the induced remaining graph, extended by zero whenever either labelled endpoint is missing. Then

\[
\boxed{
K_{xy}(B)=\mathbb E^{0,0}_V[G_{R_B}(x,y)],
\qquad
H(B)=G_V-\mathbb E^{0,0}_V[G_{R_B}].
}
\tag{15b}
\]

Indeed, fix the complete collection of components meeting \(B\), with their internal current records. Every crossing edge carries zero current. The remaining sourceless factor is \(Z_{R_B}^2\); multiplying by \(G_{R_B}(x,y)\) replaces it by \(Z_{R_B}(0;A_{xy})Z_{R_B}\), provided both labels remain. Summing gives exactly the current mass in which the sourced component avoids \(B\). This argument also covers the diagonal, where the parity source is empty but the labelled vertex must remain. It is the observed-set extension of the single-component factorization in the [visitation identity](../../../../../../../../../critical-3d-ising-conformal-limit/work/current-visitation-identity.md#source-component-factorization).

To see positivity of the difference in (15b), enumerate \(B=\{b_1,\ldots,b_k\}\) and reveal its current components successively. Start with \(D_0=V\). If \(b_j\) was already removed, leave \(D_j=D_{j-1}\) and put \(v_j=0\). Otherwise remove its entire component and put

\[
v_j(x)=\mathbf1_{\{x\in D_{j-1}\}}G_{D_{j-1}}(x,b_j).
\]

Conditional on the previously revealed components, the two currents on the induced remaining graph are fresh independent sourceless currents. The singleton identity (18), equivalently the single-component visitation identity, therefore gives

\[
G_{D_{j-1}}-\mathbb E[G_{D_j}\mid\text{previous component record}]
=v_jv_j^{\mathsf T}.
\]

Taking expectations and telescoping yields

\[
\boxed{
H(B)=\mathbb E\sum_{j=1}^kv_jv_j^{\mathsf T},
\qquad 0\preceq H(B)\preceq G_V.
}
\tag{15c}
\]

The upper matrix bound follows because the remaining covariance in (15b) is positive semidefinite. Also \(H_{bz}(B)=G_{bz}\) for \(b\in B\). These matrix facts are independent of the entrywise remainder proof in (12); they do not prove that \(S(B)=H(B)-P(B)\) is positive semidefinite.

## Hellinger bound

Fix one target \(x\notin B\), and let \(\nu_+\) and \(\nu_-\) be the laws of \(\sigma_B\) conditional on \(\sigma_x=+1\) and \(-1\). Spin-flip symmetry makes \(\sigma_x\) uniform. Their Hellinger affinity is therefore

\[
\mathcal A_x(B)=\sum_\eta\sqrt{\nu_+(\eta)\nu_-(\eta)}
=\mathbb E_{\mu_B}\sqrt{1-m_x(B)^2}.
\tag{16}
\]

For \(C\subset I\) containing \(x\), consider the finite-dimensional vectors

\[
v_\eta(C)=\sqrt{W_{xx}(C)}Z_{I\setminus C}(h^\eta).
\]

The diagonal identity (6), followed by the triangle inequality and the partition sum in (11), gives

\[
\begin{aligned}
\mathcal A_x(B)
&=\frac1{Z_V}\sum_\eta q_\eta\|v_\eta\|_2\\
&\ge\frac1{Z_V}\left\|\sum_\eta q_\eta v_\eta\right\|_2
=\sqrt{K_{xx}(B)}.
\end{aligned}
\]

Another application of Cauchy–Schwarz proves the complete chain

\[
\boxed{
K_{xx}(B)\le\mathcal A_x(B)^2
\le1-P_{xx}(B),
\qquad
P_{xx}(B)\le1-\mathcal A_x(B)^2\le H_{xx}(B).
}
\tag{17}
\]

This is a componentwise completion of a deterministic-cut overlap estimate: all possible root components are combined before the norm is squared. It still bounds the current avoidance probability from above, and therefore does not give the converse needed after (15).

## Exact special case

If \(B=\{b\}\), spin-flip symmetry gives

\[
m_x(B)=G_{xb}\sigma_b,\qquad
P_{xy}(\{b\})=G_{xb}G_{yb}.
\]

Switching gives exactly the same current mass:

\[
\boxed{H_{xy}(\{b\})=P_{xy}(\{b\})=G_{xb}G_{yb}.}
\tag{18}
\]

This includes \(x=y\) and \(b=x\) or \(b=y\). In (12), the remainder vanishes because global spin flip gives \(Z_U(-h)=Z_U(h)\), making every \(r_C\) independent of the two possible boundary values. For a single target, both inequalities in (17) are equalities when \(B\) is a singleton. The empty observed set also has zero hitting mass and zero predictor.

A limited converse is available when every other vertex is observed, \(B=V\setminus\{x\}\). Only \(C=\{x\}\) occurs in (6). If \(h=\sum_{b\in B}J_{xb}\sigma_b\), then \(m_x=\tanh h\), \(r_{\{x\}}=\operatorname{sech}h\), and

\[
K_{xx}(B)=\mathcal A_x(B)^2
=\left(\frac{Z_B}{Z_V}\right)^2.
\]

Since \(\sqrt{1-u}\ge1-u\) for \(0\le u\le1\), (16) gives \(\mathcal A_x(B)\ge1-P_{xx}(B)\). Hence in this special case

\[
P_{xx}(B)\le H_{xx}(B)
\le2P_{xx}(B)-P_{xx}(B)^2.
\tag{19}
\]

Equation (19) has not been proved here for a general observed set, nor for an arbitrary nonnegative linear target.

## Exhaustion and infinite observation

Let \(V_n\uparrow\mathbb Z^3\) be free boxes and \(\mu_n\) their zero-field Ising laws at \(\beta_c\). Their local limit is the prescribed state \(\mu=\mu_{\beta_c}^{\mathrm f}\). The following formulation does not assume convergence of entire current components or of global current connection events.

Fix finite \(B\) and a finitely supported \(M\) with the nonnegative weights stipulated above. Every predictor product is a continuous function of the finite joint law of the observed spins and the target spins. For example,

\[
P_{xy}^{(n)}(B)=
\sum_\eta
\frac{\mathbb E_{\mu_n}[\sigma_x\mathbf1_{\{\sigma_B=\eta\}}]
\mathbb E_{\mu_n}[\sigma_y\mathbf1_{\{\sigma_B=\eta\}}]}
{\mu_n(\sigma_B=\eta)}.
\]

The summand extends continuously as zero when its denominator vanishes, since its absolute value is bounded by that denominator. Consequently \(P_{xy}^{(n)}(B)\to P_{xy}^\mu(B)\), and likewise for \(P_M\) and \(\mathcal A_x\). Equations (12), (14), and (17) imply

\[
\begin{aligned}
P_{xy}^\mu(B)&\le\liminf_n H_{xy}^{(n)}(B),\\
P_M^\mu(B)&\le\liminf_n H_M^{(n)}(B),\\
\mathcal A_x^\mu(B)^2&\ge\limsup_n K_{xx}^{(n)}(B).
\end{aligned}
\tag{20}
\]

The exact finite-volume identity and its nonnegative remainder are retained before the limit. Formula (20) does not identify separate limits for its two current terms.

Now let \(D\subset\mathbb Z^3\) be any deterministic set, possibly infinite, and let \(B_k\uparrow D\) be finite. Conditional expectations converge in \(L^2(\mu)\) by the martingale convergence theorem. Since current hitting mass is increasing in the observed set, (20) yields

\[
\boxed{
P_M^\mu(D)
\le\sup_{\substack{B\subset D\\B\text{ finite}}}
\liminf_n H_M^{(n)}(B)
\le\liminf_n H_M^{(n)}(D\cap V_n).
}
\tag{21}
\]

The same statement holds for \(P_{xy}\) with its corresponding weighted current mass. No monotonicity of cross predictors is needed: their products converge by \(L^2\) convergence of each factor. For the diagonal Hellinger estimate, (16) and bounded convergence along the martingale limit give

\[
\mathcal A_x^\mu(D)^2
\ge\limsup_n K_{xx}^{(n)}(D\cap V_n).
\tag{22}
\]

Here (16) defines the affinity on an infinite observed sigma-field as well, by the two conditional laws and their densities with respect to their average. If \(x\in D\), both sides of (22) vanish and the prediction statement is immediate.

For a finite union \(D=\bigcup_{j=1}^kD_j\), a safe exhaustion version of (15) is

\[
\boxed{
P_M^\mu(D)\le
\sum_{j=1}^k\limsup_n H_M^{(n)}(D_j\cap V_n).
}
\tag{23}
\]

The upper limits matter: a lower limit of a sum cannot in general be replaced by the sum of the lower limits. At a macroscopic scale \(N\), keep \(N\), the target support, and its coefficients fixed while taking this box exhaustion; only then let \(N\) grow.

An actual infinite-current interpretation requires additional input. One sufficient condition is local convergence of the current-pair laws together with almost sure finiteness of the limiting component of \(x\). On a locally finite graph, hitting any fixed deterministic \(D\) then has a finite certificate on almost every configuration: a hit is witnessed by a finite path, and a miss by the finitely many zero crossing edges of the finite root component. The hitting probabilities therefore converge, including for infinite \(D\). Without such an argument, local convergence alone gives only the opposite one-sided bound for an open hitting event. Equations (20)–(23) deliberately avoid asserting that extra input.

## Reflected separator

Let \(\theta\) be reflection through a lattice vertex plane \(P\), and let \(M\) be supported strictly on one side. In a reflection-symmetric finite box, the two sides are conditionally independent given \(\sigma_P\), and reflection identifies their conditional means. Thus

\[
P_M(P)=\mathbb E[M\,\theta M].
\tag{24}
\]

Equation (24) is a finite-box identity. In the prescribed infinite free state, the [domain-transfer note](../../../../../../../../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md#prediction-from-a-closed-half-space) proves the sufficient inequality

\[
P_M^\mu(H_-)\le\mathbb E_\mu[M\,\theta M],
\qquad H_-\text{ the opposite closed half-space},
\tag{25}
\]

by conditioning first on finite observed sets and then passing to a martingale limit. That argument does not assert conditional independence of the two infinite half-spaces given the plane, or equality of the infinite plane and half-space predictors.

For normalized macroscopic tests supported a positive distance from the plane, the reflected covariance vanishes along a hypothetical white tangent. The current theorem alone, applied in symmetric boxes and then exhausted, gives the other comparison

\[
\mathbb E_\mu[M\,\theta M]
\le\liminf_n H_M^{(n)}(P\cap V_n).
\tag{26}
\]

For a target supported strictly on the positive side, a current path hits \(H_-\) exactly when it hits \(P\), including inside a finite box. To combine six half-spaces using (15), one therefore needs the reverse finite-volume comparison, or a direct vanishing estimate for the current masses. By (12), (14), and the finite identity (24), the required estimate controls

\[
S_M(P)=\sum_{x,y}w_xw_y
\sum_{\substack{C\subset V\setminus P\\x,y\in C}}
W_{xy}(C)\operatorname{Var}_{\mu_P}(r_C)
\]

relative to the reflected covariance. The Hellinger estimate alone does not supply that direction.

The separate reflected-current screen proves, by a boundary-bond expansion and Griffiths inequalities, the uniform finite reflected-graph bound

\[
H_M(P)\le2\mathbb E[M\,\theta M].
\tag{27}
\]

Combined with (14), (15), and (15a), that additional result supplies prediction from a whole cube boundary along the white tangent. Its common reflection-symmetric finite-volume passage is handled in that note; separate boxes centered on the six different planes cannot simply be used as if they were one common current measure. The theorem here supplies the general prediction bound, while (27) supplies the geometric comparison. A reverse bound for arbitrary observed sets, an absolute free-boundary flux contraction, exclusion of the white endpoint, and the full non-Gaussian conformal limit remain unproved.

## Verification

The signed-ghost identity, its factor one, diagonal source convention, weighted Cauchy step, and Hellinger argument received independent mathematical audits before drafting. The finite-exhaustion and infinite-observation statements were checked separately, including the direction of the current-event limit and the additional condition needed to identify an infinite-current hitting event. The coordinating agent and an independent reviewer read the complete written note, including the nonlinear envelope, clearing representation, and matrix decomposition, and passed the final argument. Their review corrected an earlier draft's unsupported infinite-plane identity; the final discussion retains the finite-box identity and the sufficient infinite-state inequality.

The companion [exact rational checker](../../../../../../../../../critical-3d-ising-conformal-limit/work/current-hit-prediction-check.py) passed 690 general boundary-and-pair checks on four graphs, including 91 strict remainders and 80 zero-correlation cases. It computes rational spin partitions and independently enumerates the five parity-and-support states of each double-current edge, without truncating current occupations. It also checks the clearing identity and positive semidefinite hitting matrices. Four additional reflected fixtures supply ten sourced-pair checks of the separate reflected-current comparison, including a mixed-field cyclic graph, a zero half-domain correlation with positive full correlation, and a zero full correlation. These computations support normalization and the finite algebra; the displayed proofs establish the general and infinite-volume statements.
