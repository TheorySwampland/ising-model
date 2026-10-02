# FK contact from clusters of vanishing mass

The [grid allocation theorem](gibbs-fk-allocation.md) identifies the variance missing from shrinking-cell FK extraction as the extra prediction supplied by bonds after grid spins are observed. Its vanishing, and the more general shape criterion here, remain unproved.

Written 2026-10-02. A positive covariance contact can only come from FK clusters whose normalized mass tends to zero. This statement is unconditional and follows from the absence of a four-fold collision in the limiting fourth moment. It does not say that all such clusters give white noise: their mass can remain spread over separated regions. This note characterizes when a selection of whole FK clusters captures exactly the contact covariance, proves that such a selection automatically gives an independent white-noise component, and expresses the missing input through the mass distribution inside individual clusters. The resulting criterion is implied by the earlier diameter criterion but permits arbitrarily distant extensions carrying negligible mass.

The later [Gibbs cell theorem](gibbs-contact-splitting.md) proves the law decomposition into independent white noise and a positive regular field without a cluster-shape hypothesis. The whole-cluster selection and equivalent shape criterion studied below remain distinct geometric statements; they are not established by the Gibbs construction.

## Setting and weighted measure

Use the exact critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with the free Edwards–Sokal coupling and independent fair signs \(\varepsilon_C\) for its finite FK clusters. Critical magnetization continuity excludes infinite clusters; the convention and source are recorded in [FK boundary prediction](fk-boundary-prediction.md). Let

\[
X_j(f)=b_j\sum_x f(x/N_j)\sigma_x,
\qquad b_j=(N_j^3\chi_{N_j})^{-1/2},
\]

converge along a field sequence, with all Schwartz moments, to a tangent \(X\) with covariance \(C=c\delta_0+C_0(z)\,dz\). Use the full moment measures \(S_{n,j}\to S_n\) and the [contact identity](contact-moment-decomposition.md). In particular, \(S_4\) has no mass on total coincidence, and its restriction to \(\{x_1=x_2,\ x_3=x_4\}\) is the product of two contacts of strength \(c\).

Fix one strictly positive real Schwartz function \(w\), and set

\[
\begin{aligned}
\mu_{j,C}&=b_j\sum_{x\in C}\delta_{x/N_j},
&\nu_{j,C}&=w\,\mu_{j,C},\\
a_{j,C}&=\nu_{j,C}(\mathbb R^3),
&Q_j&=\sum_C a_{j,C}^2,\\
\mathsf Q_j^w&=\sum_C\nu_{j,C}^{\otimes2},
&D_w(dx,dy)&=c\,w(x)^2\,dx\delta_x(dy).
\end{aligned}
\tag{1}
\]

Every compact continuous test \(f\) satisfies \(|f|\le A_f w\) for a finite constant \(A_f\). Thus one weight controls all compact probes; it is not necessary to choose incompatible cluster classifications on different compact sets.

The positive finite measures \(w^{\otimes n}S_{n,j}\), for even \(n\), converge weakly as finite measures to \(w^{\otimes n}S_n\). Indeed, vague convergence holds on compact sets, and their total masses converge by the assumed Schwartz-moment convergence. Positivity and convergence of total masses supply tightness. Conditional Jensen also gives

\[
\mathbb E Q_j^m
\le\mathbb E|X_j(w)|^{2m}
\le B_{w,m}<\infty
\qquad(m\ge1).
\tag{2}
\]

Write \(F_r=\{(x,y):|x-y|_\infty\le r\}\) and \(H_r=\{(x_1,\ldots,x_4):\max_{p,q}|x_p-x_q|_\infty\le r\}\). For a cluster, let

\[
d_{j,C}(r)=\nu_{j,C}^{\otimes2}(F_r),
\qquad
q_{j,C}(r)=1-\frac{d_{j,C}(r)}{a_{j,C}^2}.
\tag{3}
\]

The denominator is positive because \(w>0\). The number \(q_{j,C}(r)\) is the fraction of its weighted pair mass at distance greater than \(r\). It lies in \([0,1]\), without imposing any restriction on the cluster's diameter.

## A cluster of positive limiting mass has no contact

For every fixed \(\epsilon>0\),

\[
\boxed{
\lim_{r\downarrow0}\limsup_j
\mathbb E\sum_{C:\,a_{j,C}>\epsilon}d_{j,C}(r)=0.
}
\tag{4}
\]

Here is a quantitative bound proving (4). Cover \(\mathbb R^3\) with closed cubes \(B_k\) of side \(2r\), placed on the grid \(r\mathbb Z^3\). Every pair at \(\ell^\infty\) distance at most \(r\) lies in at least one common cube, and every point belongs to at most \(L=27\) cubes. Set

\[
b_{C,k}=\nu_{j,C}(B_k),
\qquad T_C=\sum_k b_{C,k}^4,
\qquad T=\sum_C T_C.
\]

All sums below are nonnegative, so countable sums are justified by monotone convergence. Hölder's inequality gives

\[
\sum_k b_{C,k}^2
\le\left(\sum_k b_{C,k}\right)^{2/3}
\left(\sum_k b_{C,k}^4\right)^{1/3}
\le (L a_{j,C})^{2/3}T_C^{1/3}.
\tag{5}
\]

Another application of Hölder, and \(\sum_{a_C>\epsilon}a_C\le\epsilon^{-1}Q_j\), imply

\[
\begin{aligned}
\sum_{a_{j,C}>\epsilon}d_{j,C}(r)
&\le\sum_{a_{j,C}>\epsilon}\sum_k b_{C,k}^2\\
&\le L^{2/3}\epsilon^{-2/3}Q_j^{2/3}T^{1/3}.
\end{aligned}
\tag{6}
\]

The event that four labelled sites lie in a common FK cluster implies that their conditional spin product equals one. Consequently the expectation of the same-cluster fourth measure is bounded by the full fourth-moment measure, including repeated site labels. A tuple lying in one \(B_k\) has diameter at most \(2r\), and each tuple belongs to at most \(L\) such cubes. Therefore

\[
\mathbb ET
\le L\,(w^{\otimes4}S_{4,j})(H_{2r}).
\tag{7}
\]

Taking expectations in (6), using Hölder once more and (7), proves

\[
\mathbb E\sum_{a_{j,C}>\epsilon}d_{j,C}(r)
\le L\epsilon^{-2/3}(\mathbb E Q_j)^{2/3}
\bigl[(w^{\otimes4}S_{4,j})(H_{2r})\bigr]^{1/3}.
\tag{8}
\]

For fixed \(r\), use the closed-set Portmanteau bound for the finite weighted fourth-moment measures. Then let \(r\downarrow0\). The limiting measure gives \(H_0\) zero mass, so continuity from above makes the final factor vanish. Equation (2) controls the remaining factor, proving (4).

This estimate also works with a compact nonnegative probe \(h\) in the near-pair mass while retaining the threshold \(a_{j,C}=\mu_{j,C}(w)>\epsilon\). If \(A=\sup h/w\), its right side is

\[
L A^{2/3}\epsilon^{-2/3}(\mathbb E Q_j)^{2/3}
\bigl[(h^{\otimes4}S_{4,j})(H_{2r})\bigr]^{1/3}.
\tag{9}
\]

To obtain (9), replace \(b_{C,k}\) by \(\mu_{j,C}(h\mathbf1_{B_k})\), so that \(\sum_k b_{C,k}\le L A a_{j,C}\); the rest of the proof is unchanged.

Since the whole weighted covariance has diagonal part \(D_w\), (4) says that every fixed positive weighted-mass threshold removes zero contact. In particular,

\[
\lim_{r\downarrow0}\liminf_j
\mathbb E\sum_{C:\,a_{j,C}\le\epsilon}d_{j,C}(r)
=c\|w\|_2^2
\quad\text{for every fixed }\epsilon>0.
\tag{10}
\]

This is contact capture in an iterated limit. It does not assert that the entire covariance of the small-mass clusters is local.

## Selection by covariance

Let \(\mathcal A_j(\omega)\) be any measurable selection of whole FK clusters, determined by the geometry. Define its signed field \(A_j\), complementary field \(B_j\), and weighted conditional covariance by

\[
A_j(f)=\sum_{C\in\mathcal A_j}\varepsilon_C\mu_{j,C}(f),
\qquad B_j=X_j-A_j,
\qquad
\mathsf Q_j^{\mathcal A,w}
=\sum_{C\in\mathcal A_j}\nu_{j,C}^{\otimes2}.
\tag{11}
\]

Suppose their annealed covariance satisfies

\[
\boxed{
\mathbb E\mathsf Q_j^{\mathcal A,w}\longrightarrow D_w
\quad\text{weakly as finite measures}.
}
\tag{12}
\]

Then \(A_j\) converges to white noise \(W_c\), stably with respect to the whole FK geometry and every complementary cluster sign. Consequently \(X=W_c+Y\) in law, with \(W_c\) independent of \(Y\). The residual covariance is \(C_0\), and its moments are exactly the regular hierarchy \(s_n\,dx\). No further conditional concentration or Lindeberg hypothesis is needed.

To prove concentration, let \(V_j=\mathsf Q_j^{\mathcal A,w}(\mathbb R^6)\), and split it into its near and far contributions at a fixed radius \(r>0\). By (12), the far contribution has expectation tending to zero. It is bounded by \(Q_j\); the uniform third moment in (2) therefore makes it tend to zero in \(L^2\). For example, for any nonnegative \(Z_j\le Q_j\),

\[
\mathbb E Z_j^2
\le K\mathbb E Z_j+\frac{\mathbb E Q_j^3}{K}
\quad(K>0).
\tag{13}
\]

FK sign parity bounds the square of the near contribution by the full weighted fourth moment on \(F_r^{12}\cap F_r^{34}\). Taking the upper limit in \(j\), then decreasing \(r\) to zero, the double-contact identity gives

\[
\limsup_j\mathbb E V_j^2\le c^2\|w\|_2^4.
\]

Its mean tends to \(c\|w\|_2^2\) by (12), hence \(V_j\) converges to that constant in \(L^2\). The same proof with any nonnegative compact smooth \(h\) in place of \(w\), using \(h/w\) as a compact continuous multiplier in (12), gives conditional covariance concentration for \(h\). A positive compact envelope and polarization give

\[
\sum_{C\in\mathcal A_j}\mu_{j,C}(f)\mu_{j,C}(g)
\longrightarrow c\int fg
\quad\text{in }L^2
\tag{14}
\]

for all compact smooth \(f,g\).

The selected fourth cluster mass also vanishes. Let

\[
R_j^{\mathcal A}(h)=\sum_{C\in\mathcal A_j}\mu_{j,C}(h)^4,
\qquad h\ge0.
\]

Split each same-cluster four-tuple into \(H_r\) and its complement. The near part is bounded in expectation by \((h^{\otimes4}S_{4,j})(H_r)\). Outside \(H_r\), at least one of the six pairs is at distance greater than \(r\). For each such pair, summing over clusters is bounded by the full conditional variance of \(X_j(h)\) times the selected far-pair covariance with weight \(h\). Thus

\[
\mathbb E R_j^{\mathcal A}(h)
\le (h^{\otimes4}S_{4,j})(H_r)
+6\|\mathsf Q_j(h\otimes h)\|_2
\|\mathsf Q_j^{\mathcal A}(h^{\otimes2}\mathbf1_{F_r^c})\|_2.
\tag{15}
\]

Here \(\mathsf Q_j=\sum_C\mu_{j,C}^{\otimes2}\) and \(\mathsf Q_j^{\mathcal A}\) is its selected part. For fixed \(r\), the last norm tends to zero by (12) and (13), while the first is uniformly bounded by conditional Jensen. After taking the upper limit in \(j\), let \(r\downarrow0\). The absence of total-coincidence mass proves \(\mathbb E R_j^{\mathcal A}(h)\to0\).

Conditional on the whole geometry and all complementary signs, the selected characteristic function is a product of cosines. Equations (14)–(15) give its logarithmic expansion with vanishing fourth-order remainder and the deterministic Gaussian quadratic term. The expansion therefore converges in probability, and in \(L^1\) by boundedness, to \(\exp(-c\int f^2/2)\). Uniform testing against any bounded observable of that conditioning sigma-field proves the asserted stable independence.

The two signed components inherit the original Schwartz-moment bounds by conditional Jensen, so the distributional tightness, residual-field extraction, and finite-order moment identification from [the earlier splitting proof](fk-contact-splitting.md#residual-field-and-moment) apply without change. In particular (12) proves ordinary stochastic positivity of the regular hierarchy, as well as the independent decomposition.

## A criterion for the mass distribution inside a cluster

Consider the following condition for the fixed positive Schwartz weight:

\[
\boxed{
\text{For every }r>0,\qquad
\lim_{s\downarrow0}\limsup_j
\mathbb E\sum_C q_{j,C}(r)d_{j,C}(s)=0.
}
\tag{16}
\]

It measures contact pair mass carried by clusters whose weighted mass has a nonvanishing fraction of distant pairs. This condition is equivalent to the existence of a sequence of whole-cluster selections satisfying (12). In particular it is a sufficient condition for independent white-noise splitting.

For sufficiency, fix \(\epsilon,r,\eta>0\), with \(\eta<1\), and select clusters satisfying

\[
a_{j,C}\le\epsilon,
\qquad q_{j,C}(r)\le\eta.
\tag{17}
\]

The near-pair mass discarded by the first condition has zero contact by (4). The near-pair mass discarded by the second satisfies

\[
\sum_{C:\,q_{j,C}(r)>\eta}d_{j,C}(s)
\le\eta^{-1}\sum_Cq_{j,C}(r)d_{j,C}(s),
\]

and hence also has zero contact by (16). Let \(v_j(\epsilon,r,\eta)\) denote the expectation of the total selected weighted covariance. Keep \(\epsilon,r,\eta\) fixed, bound it below by the full near-pair mass at radius \(s\) minus the two discarded near-pair masses, take the lower limit in \(j\), and only then let \(s\downarrow0\). This gives

\[
\liminf_j v_j(\epsilon,r,\eta)\ge c\|w\|_2^2.
\tag{18}
\]

On the other hand, \(d_{j,C}(r)\ge(1-\eta)a_{j,C}^2\) for selected clusters, so

\[
\limsup_j v_j(\epsilon,r,\eta)
\le\frac{(w^{\otimes2}S_2)(F_r)}{1-\eta}.
\tag{19}
\]

The boundary of \(F_r\) has zero \(w^{\otimes2}S_2\) mass for \(r>0\). Choose \(\epsilon_m,r_m,\eta_m\downarrow0\). For each fixed \(m\), (18)–(19) give an index \(J_m\) after which the selected total mean lies between \(c\|w\|_2^2-1/m\) and \((w^{\otimes2}S_2)(F_{r_m})/(1-\eta_m)+1/m\). Increase these indices so that they are strictly increasing, and use the \(m\)-th parameter triple for \(J_m\le j<J_{m+1}\). This explicit deterministic diagonal makes the selected total mean tend to \(c\|w\|_2^2\).

Its weighted covariance beyond \(r_m\) is at most \(\eta_m Q_j\), so every weak limit of its expected measure is supported on the diagonal. The expected selected measures are dominated by the convergent full weighted covariance measures. In particular their mass outside any compact set is bounded by the corresponding full weighted tail, proving global tightness; any diagonal-supported limit is at most \(D_w\). Equality of total masses forces the limit to be exactly \(D_w\), proving (12). The selection also has the deterministic compact-probe bound \(|\mu_{j,C}(f)|\le A_f\epsilon_m\), although the preceding theorem already supplies its Lindeberg estimate.

For necessity, suppose some selection satisfies (12). Split the sum in (16) into selected and complementary clusters. Since \(d_{j,C}(s)\le a_{j,C}^2\), the selected contribution is at most the selected covariance outside \(F_r\), whose expectation tends to zero for fixed \(r>0\). Since \(q_{j,C}(r)\le1\), the complementary contribution is at most its covariance on \(F_s\). For fixed \(s>0\), its expected limit is

\[
(w^{\otimes2}S_2)(F_s)-c\|w\|_2^2
=\int_{|x-y|_\infty\le s}w(x)w(y)C_0(x-y)\,dx\,dy.
\tag{20}
\]

This tends to zero as \(s\downarrow0\). One may use \(\int w(x)w(x+z)\,dx\le\|w\|_2^2\) and local integrability of \(C_0\). This proves (16).

Condition (16) is not claimed necessary for an abstract independent decomposition of the limiting law. Its equivalence concerns the stronger requirement of extracting the white noise through selections of whole lattice FK clusters with annealed covariance (12).

The existence of such a selection, and hence condition (16), does not depend on which strictly positive Schwartz weight is chosen. If (12) holds for \(w\), multiply by \((v/w)\otimes(v/w)\) on compact sets to obtain vague convergence of the same selection's \(v\)-weighted covariance to \(D_v\). Its mean measure is dominated by the full \(v\)-weighted covariance measure, whose narrow convergence gives uniform tails. Thus the convergence extends to weak convergence of finite measures for \(v\), proving (12) for the same selection and the new weight.

## Comparison with diameter capture

The earlier [diameter criterion](fk-contact-splitting.md#meaning-of-covariance-capture) implies (16). Indeed, \(q_{j,C}(r)=0\) whenever \(\operatorname{diam}_\infty C\le rN_j\). For \(0<s<r\),

\[
\sum_Cq_{j,C}(r)d_{j,C}(s)
\le\sum_{C:\,\operatorname{diam}_\infty C>sN_j}d_{j,C}(s).
\tag{21}
\]

Translation invariance and the lattice Cauchy–Schwarz inequality bound the expectation on the right by

\[
\left(N_j^{-3}\sum_x w(x/N_j)^2\right)
\left[
\frac{\chi_{\lfloor sN_j\rfloor}}{\chi_{N_j}}
-\kappa_j(s)
\right],
\tag{22}
\]

where \(\kappa_j\) is the diameter-truncated root susceptibility in that note. To verify (22), expand each pair sum, translate the first vertex to the origin, and bound \(N_j^{-3}\sum_xw(x/N_j)w((x+z)/N_j)\) by \(N_j^{-3}\sum_xw(x/N_j)^2\). The remaining marked connectivity sum is exactly the earlier deficit formula. Its iterated limit vanishes under diameter capture, while the first factor tends to \(\|w\|_2^2\). Thus (16) follows.

The new condition uses mass concentration, not geometric confinement. If \(q_{j,C}(r)\le\eta\), averaging over the first point of a weighted pair shows that some radius-\(r\) cube centered at a point of the cluster contains at least \((1-\eta)a_{j,C}\) of its weighted mass. The remaining mass may extend arbitrarily far. A sufficient concrete alternative is therefore to capture all contact using clusters with almost all of their weighted mass in one shrinking region. Conversely, clusters whose mass remains spread over separated regions may be left unselected, including clusters that contribute a regular Gaussian covariance.

## Remaining gap and review

The new unconditional information is (4): clusters retaining positive normalized weighted mass cannot carry contact. The remaining geometric estimate (16) concerns how the contact carried by vanishing-mass clusters is distributed within each such cluster. Neither the deterministic diagonal of the conditional covariance nor the contact-moment identity proves (16). They do not establish that subtracting the contact from a conditional covariance leaves a positive semidefinite form.

When \(c=0\), the empty selection satisfies (12). When \(C_0=0\), selecting every cluster satisfies (12), consistently with the already proved pure-contact Gaussian law. Whole-cluster extraction for mixed contact and regular covariance remains unproved. The separate [Gibbs construction](gibbs-contact-splitting.md) now gives an unconditional independent law decomposition for those mixed tangents without identifying an FK selection. Neither result excludes contact or solves the full scaling-limit problem.

An independent reviewer and the coordinating reviewer read the complete written proof and passed weighted finite-measure convergence, the quantitative large-mass bound, covariance concentration, the six-pair Lindeberg estimate, conditional independence, Schwartz extension, both directions of the shape-criterion equivalence, the deterministic diagonal choice, and the diameter implication. The statement remains a characterization of whole-cluster contact extraction, with the model-specific shape estimate unproved.
