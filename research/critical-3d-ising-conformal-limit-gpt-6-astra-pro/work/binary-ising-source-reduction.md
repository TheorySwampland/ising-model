# Binary Ising source information: an exact inverse form and resummed pair control

Research date: 2026-10-03. This continues [full channel bracketing](binary-channel-bracketing.md). All finite-model statements below apply to actual ferromagnetic Ising marginals, including loops and sources outside the observed set. The uniform full inverse-form estimate stated in Section 4 remains a research target, not a proved theorem.

## 1. The complete posterior is a finite even-subset matrix inverse

Take a finite zero-field ferromagnetic Ising graph with finite couplings and independent matched replicas sigma,sigma'. Let D have n observed vertices and let

\[
 X_i=\sigma_i\sigma'_i,\quad M=\sum_xw_x\sigma_x,\quad w_x\ge0,
 \quad V=\mathbb EM^2,\quad H=M^2-V,
\]

\[
 F_i=\mathbb E[M\sigma_i],\quad A=\sum_{i\in D}F_i^4,
 \quad C_{ij}=(\mathbb E\sigma_i\sigma_j)^2,\quad B=\|C\|,
 \quad D_4=3V^2-\mathbb EM^4.
 \tag{1}
\]

All spin correlations refer to the full graph, not an induced graph obtained by discarding unobserved sources. The empty observation case has zero information. For the other cases B >= 1. A zero source is harmless and is excluded only when dividing by V.

Observe U_i = X_i eta_i, with independent signs eta_i of means theta_i in [0,1), and put q_i=theta_i^2. Set theta_S=product_{i in S}theta_i and

\[
 t_S=\mathbb E\prod_{i\in S}\sigma_i,\qquad
 b_S=\theta_S t_S\left(\mathbb E[M^2\prod_{i\in S}\sigma_i]-Vt_S\right).
\]

Let E_n be the family of all even subsets of D, INCLUDING the empty subset. Define

\[
 \mathcal M_{S,T}=\theta_{S\triangle T}t_{S\triangle T}^2
 \qquad(S,T\in E_n).
 \tag{2}
\]

**Theorem 1.** The exact complete even-target information is

\[
 \boxed{\mathcal I_e^{\rm bin}(q)=b^{\mathsf T}\mathcal M^{-1}b.}
 \tag{3}
\]

This is a finite matrix with 2^(n-1) rows when n>=1. Every index is a subset, so no coordinate is repeated. The formula is exact at arbitrary reliabilities below one, not an infinite cumulant series or a truncation in q.

To prove it, use the Walsh features U_S. Replica independence gives `E U_S U_T = M_ST` and `E H U_S = b_S`. Global overlap inversion preserves the input law and the conditional target mean, so the posterior is an even function of U. The even Walsh features span every such function on the finite output space. Each output has positive probability because theta_i<1, and the feature Gram matrix is therefore positive definite. Its normal equations give (3). The empty feature has b_empty=0 but must remain in the raw Gram matrix: deleting it without subtracting means changes the inverse form. Equivalently, use the centered covariance Gram matrix on the nonempty even subsets.

In density form relative to uniform signs,

\[
 P_\theta(u)=\sum_{S\in E_n}\theta_St_S^2u_S>0,\qquad
 N_\theta(u)=\sum_{S\in E_n}b_Su_S,
\]

\[
 \mathbb E[H\mid U=u]=N_\theta(u)/P_\theta(u),\qquad
 \mathcal I_e^{\rm bin}=2^{-n}\sum_uN_\theta(u)^2/P_\theta(u).
 \tag{4}
\]

Equations (3) and (4) are two exact representations of the same nonlinear posterior. The matrix is diagonalized by the Walsh transform on sign configurations modulo global inversion, with eigenvalues P_theta(u). This observation will also delimit a possible operator-norm shortcut below.

## 2. Uniform control after resumming each local response

For any independent binary-input symmetric-output coordinate channels, use their bounded likelihood statistics delta_i and mean squared reliabilities q_i from the bracketing note. Assume q_* = max_i q_i < 1 and omit zero-reliability coordinates. Define

\[
 C_q=\operatorname{diag}(\sqrt q)C\operatorname{diag}(\sqrt q),\quad
 \Lambda(q)=\|C_q\|,\quad \mathcal A(q)=\sum_iq_iF_i^4.
 \tag{5}
\]

Let I_pair be the squared norm of the projection of `E[H|Y]` onto the centered LINEAR span of the features delta_i delta_j with i<j. On Gaussian outputs these features are `tanh(sqrt(s_i)Y_i)tanh(sqrt(s_j)Y_j)`, so they are not the quadratic polynomials controlled in the older note.

**Theorem 2 (resummed pair prediction).**

\[
 \boxed{I_{\rm pair}\le
 \sum_{i<j}\frac{q_iq_j d_{ij}^2}{(1-q_i)(1-q_j)}
 \le\frac{2\Lambda(q)\mathcal A(q)}{(1-q_*)^2},}
 \tag{6}
\]

where `d_ij=Cov(M^2,X_iX_j)`. The first bound can be substantially sharper than the operator bound. No smallness of Lambda, restriction on graph degree, or tree hypothesis is used. The final estimate becomes uninformative at q_*=1; no finite bound at that endpoint is inferred from it.

**Proof.** Normalize local features by phi_i=delta_i/sqrt(q_i). Conditional on the full input X, the noises

\[
 \zeta_i=\phi_i-\sqrt{q_i}X_i
\]

are independent and centered, with conditional variance 1-q_i. For any real pair coefficients a_ij, expand `sum_{i<j}a_ij phi_i phi_j` in these independent noises. The degree-two noise products are mutually orthogonal and orthogonal to the degree-one terms. Total variance therefore gives the full Gram-matrix lower bound

\[
 \operatorname{Var}\left(\sum_{i<j}a_{ij}\phi_i\phi_j\right)
 \ge\sum_{i<j}a_{ij}^2(1-q_i)(1-q_j).
 \tag{7}
\]

Meanwhile the source covariance is `sum_{i<j} a_ij sqrt(q_iq_j) d_ij`. Cauchy-Schwarz and the variational characterization of the optimal joint projection prove the first inequality of (6). No monomials are fitted separately and then added.

Replica independence and finite GKS/four-point upper Wick bounds give

\[
 d_{ij}=G_{ij}\operatorname{Cov}(M^2,\sigma_i\sigma_j),\qquad
 0\le\operatorname{Cov}(M^2,\sigma_i\sigma_j)\le2F_iF_j.
 \tag{8}
\]

The last inequality follows by expanding M^2 with nonnegative weights and bounding the four-spin covariance by its two cross pairings. It includes repeated source labels and sources outside D. Put z_i=sqrt(q_i)F_i^2. Then

\[
 \sum_{i<j}q_iq_jd_{ij}^2
 \le4\sum_{i<j}q_iq_jC_{ij}F_i^2F_j^2
 \le2z^{\mathsf T}C_qz\le2\Lambda(q)\mathcal A(q).
\]

This proves (6). The all-coordinate feature identity in the bracketing note shows that I_pair is exactly the binary-channel pair-feature prediction at the same q, even when the original coordinate outputs have continuous amplitude flags. It does not say that the FULL information is unchanged.

## 3. A required remainder beyond bounded pair features

Write `I_e=Var E[M^2|Y]`, `I_o=Var E[MM'|Y]`, and `R_pair=I_e-I_pair>=0`. Independent coordinate likelihoods preserve the overlap FKG lattice condition: each multiplies the overlap law by a one-coordinate factor, or pins that coordinate at a perfect output. Given the complete overlaps, the plus- and minus-color squared sources `(M+M')^2/4` and `(M-M')^2/4` are conditionally independent. Their conditional means are respectively increasing and decreasing in the plus-color set, by finite GKS. Posterior FKG and the total-covariance identity therefore give

\[
 D_4\ge2(I_o-I_e).
 \tag{9}
\]

This finite argument is spelled out for the overlap law in `gaussian-readout-admissibility.md`, Sections 1--3; the present likelihoods are products of one-coordinate factors, so no inadmissible correlated coarse readout is being substituted.

The covariance of phi is `diag(1-q)+C_q`, and `Cov(MM',phi_i)=sqrt(q_i)F_i^2`. Linear regression proves

\[
 I_o\ge z^{\mathsf T}[\operatorname{diag}(1-q)+C_q]^{-1}z
 \ge\frac{\mathcal A(q)}{1+\Lambda(q)}.
 \tag{10}
\]

Combining (6), (9), and (10), without subtracting two channel-order inequalities, yields

\[
 \boxed{R_{\rm pair}\ge
 \frac{\mathcal A(q)}{1+\Lambda(q)}
 -\frac{2\Lambda(q)\mathcal A(q)}{(1-q_*)^2}-\frac{D_4}{2}.}
 \tag{11}
\]

For homogeneous binary strength q=1/(8B), put r=A/(BV^2). Since B>=1, (11) gives the finite-system estimate

\[
 \boxed{\frac{R_{\rm pair}}{V^2}\ge\frac{31r}{441}-\frac{D_4}{2V^2}.}
 \tag{12}
\]

Indeed the two information terms are bounded by `r/9` and `2r/49`, respectively. In a binary experiment every repeated coordinate reduces via U_i^2=1. The remaining even polynomial features, after removing constants and all pair terms, require at least four distinct coordinates. Thus (12) isolates multi-site response rather than an infinite repetition of one local Taylor series. It is a necessary property of a vanishing-fourth-defect sequence, not a contradiction.

For homogeneous Gaussian observations at s=1/(8B), q=q_-(s) lies in `[s/(1+s),s]`. Writing lambda=qB gives `1/9<=lambda<=1/8` and q<=1/8. The bracket in (11), after factoring lambda r V^2, is at least `8/9-16/49>1/2`. Hence the corresponding nonlinear local-feature remainder obeys

\[
 \boxed{\frac{R_{\rm pair}^{\rm Gauss}(1/(8B))}{V^2}
 \ge\frac r{18}-\frac{D_4}{2V^2}.}
 \tag{13}
\]

No comparison of a fixed number of broad probes is used. On sequences B_N->infinity, the coefficient at s=1/(4B_N) tends to 3/40, as in the earlier raw-quadratic bound, but the locally resummed feature space is different. Gaussian amplitude-dependent nonlinear features are still not all included in I_pair; Theorem 1 of the bracketing note controls the full experiment by a slightly stronger deterministic binary experiment instead.

## 4. A sufficient remaining estimate and its exact Gaussian transfer

The reduced research target is a source-sensitive inverse estimate. For the specified critical graph sequence, prove constants K<infinity and tau>0 such that

\[
 \boxed{b^{\mathsf T}\mathcal M^{-1}b
 \le K\Lambda(q)\mathcal A(q)\qquad\text{whenever }\Lambda(q)\le\tau.}
 \tag{14}
\]

This boxed formula is an UNPROVED proposed bound for that sequence, not a theorem for all ferromagnetic graphs. The previous star-source/attachment result is a class where such bounds are already available; it does not prove (14) on general critical boxes.

If (14) is proved, the complete Gaussian experiment satisfies the exact implication

\[
 \mathcal I_e^{\rm Gauss}(s_i)
 \le K\Lambda(q_+(s_i))\mathcal A(q_+(s_i))
 \quad\text{provided the displayed }\Lambda\le\tau.
 \tag{15}
\]

This follows by the upper channel comparison for the even target alone. In the homogeneous case s=alpha/B_N and B_N->infinity, it gives `I_e/V_N^2 <= K alpha^2 r_N+o(1)` on every fixed alpha<tau, since r_N<=1. The bound r<=1 follows from the joint covariance of MM' and X: `A^2<=V^2 (F^2)^T C F^2<=V^2 B A`.

For the binary channel itself, at q=alpha/B, equations (9)--(10) and (14) give directly

\[
 \frac{D_4}{V^2}\ge2r\left[\frac{\alpha}{1+\alpha}-K\alpha^2\right].
 \tag{16}
\]

Choosing a fixed sufficiently small alpha would force non-Gaussianity whenever r has a positive lower bound. No covariance supremum over deterministic fields, Gaussian tail truncation, or repeated-index cumulant summation is required for this implication. Establishing (14), and the relevant source/scaling assumptions when used, remains the substantive gap. Even a proof of this non-Gaussianity step would not establish the original pure-power normalization, full-law uniqueness, or special conformal covariance.

## 5. A global inverse-norm shortcut fails even for independent spectators

One cannot prove (14) just by giving a volume-uniform upper bound on `||M^{-1}||`. Let the graph be m disjoint identical Ising edges with tanh coupling t in (0,1), set c=t^2, and observe every overlap through the same binary channel of squared reliability q. The two-point overlap norm is B=1+c, independent of m. The exact binary output density is

\[
 P_q(u)=\prod_{j=1}^{m}(1+cq\,u_{2j-1}u_{2j}).
\]

The eigenvalues of the complete even-subset Gram matrix are the values of this density, so

\[
 \lambda_{\min}(\mathcal M)=(1-cq)^m,
 \quad\lambda_{\max}(\mathcal M)=(1+cq)^m,
 \quad\|\mathcal M^{-1}\|=(1-cq)^{-m}.
 \tag{17}
\]

This is exponential in m even when qB is a fixed arbitrarily small positive number. Use a source only on the first edge, M=sigma_1+sigma_2, and put d=2t(1-t^2). All other components are independent of the source. Nevertheless the exact source information is just

\[
 \boxed{b^{\mathsf T}\mathcal M^{-1}b
 =\frac{d^2q^2}{1-c^2q^2},}
 \tag{18}
\]

independent of the number of spectator components. Formula (18) follows either from the two-coordinate posterior or from cancelling the independent spectator likelihoods in N/P. Thus (17) does not disprove (14); it shows that source dependence and disconnected normalization cancellations have to be retained. The example is an auxiliary disconnected graph, not a claim about critical cubic boxes.

## 6. Exact weak-leaf realization of the binary experiment

There is also a local graphical interpretation. Attach a new leaf l_i to each observed vertex i in each replica, with zero source weight and tanh leaf coupling q_i^(1/4). Conditional on the original replica spins, the leaf edge signs are independent in and between the replicas. Their product has mean sqrt(q_i). Hence the observed leaf overlaps have exactly the same joint probability AND source-target masses as `B_{q_i}(X_i)`.

The source has not been projected onto the leaves; it remains the original M on the core. For the new leaf observation set,

\[
 C_{\rm leaf}=\operatorname{diag}(1-q)+C_q,
 \qquad F_{l_i}=q_i^{1/4}F_i,\qquad
 \sum_iF_{l_i}^4=\mathcal A(q).
 \tag{19}
\]

This identity holds for arbitrary finite core graphs with loops and arbitrary source support. It turns the remaining binary estimate into an exact-overlap observation problem on weakly attached leaves; it does not remove the core's long-range source correlations or solve (14).

## 7. Verification and scope

The new checker compares original single-spin and two-replica tables with the full even-subset inverse (3), including the empty feature and source-bearing sites outside D. For locally resummed pair features it checks the full covariance lower matrix (7), the source identities (8), exact joint regression, and equality with matched-mean-reliability binary pair regression. The fourth-defect inequality and nonlinear-remainder bound are checked on complete mixture outputs, not a coordinatewise approximation.

Across eight finite graph models and sixteen strength choices it checks 562 exact even-Gram entries, 58 pair-source identities, fourteen pair Gram PSD/regression cases, 32 full information-defect inequalities and sixteen odd-regression/remainder cases. Three independent-edge spectator cases check (17)--(18); two separately enumerated decorated graphs check complete even and odd target-mass identities for (19). All arithmetic is rational. The universal results rest on the finite algebra and inequalities above; the missing bound (14) is not among the certified statements.

See `checks/check_binary_ising_information.py`, its stored report, and the labeled self-review. No independent-agent, proof-assistant, or literature-wide novelty claim is made. The predecessor and repository-level files remain unchanged.
