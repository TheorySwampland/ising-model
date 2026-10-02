# Weighted star information and source-free tree attachments

Written 2026-10-02, continuing commit `26c355912312cec7ac7eeb1a1e49ba7afab226e2`. This is an auxiliary finite-model result, not a construction of the critical three-dimensional field. The [original star proof](star-overlap-information.md) was reread directly, including the hidden-sign lemma and the arbitrary-prior channel comparison.

## 1. Weighted statement

Use a finite zero-field ferromagnetic Ising model with free boundary, two independent replicas, and nonnegative source weights. Write

\[
M=\sum_xw_x\sigma_x,\qquad \rho_x=\sigma_x\sigma'_x,
\qquad G(x,y)=\mathbb E\sigma_x\sigma_y,\qquad F_x=\mathbb E[M\sigma_x].
\]

For a finite observation set D and probabilities q_d in [0,1], let S retain the vertices independently with their respective probabilities and include the mask in the observation. Put

\[
C_D=(G(d,e)^2)_{d,e\in D},\qquad
\Lambda_D(q)=\left\|\operatorname{diag}(\sqrt q)C_D\operatorname{diag}(\sqrt q)\right\|_{2\to2},
\qquad \mathcal R_D(q)=\frac14\sum_{d\in D}q_dF_d^4.
\tag{1}
\]

The overlap covariance C_D is positive semidefinite and has nonnegative entries. An empty D or identically zero q gives zero information and zero RHS.

**Weighted star theorem.** If the graph is a star, then

\[
\boxed{\mathbb E_S\operatorname{Var}(\mathbb E[M^2\mid\rho_S])
\le32\Lambda_D(q)\mathcal R_D(q).}
\tag{2}
\]

The same bound holds for independent binary memoryless symmetric (BMS) observations at d whose uniform-input explained fractions are at most q_d. There is no smallness condition on Lambda. For homogeneous q_d=s this improves the earlier row-sum bound to

\[
\boxed{\mathcal J_D(s)\le32s^2\|C_D\|_{2\to2}R_D(0),}
\qquad R_D(0)\text{ here retains the predecessor's response notation }\frac14\sum_{d\in D}F_d^4.
\tag{3}
\]

Here $\mathcal R_D(s\mathbf1)=sR_D(0)$, where $R_D(0)$ is the historical zero-density response. Since ||C_D|| <= max_d sum_e G(d,e)^2, (3) implies the previous homogeneous result.

## 2. Proof on a star

Let 0 be the hub and i the leaves. Set t_i=tanh K_i, b_i=t_i^2, v_i=1-b_i^2, and d_i=t_i/(1+b_i). Unobserved vertices are assigned probability zero. The independent edge overlaps Z_i have means b_i; the independent fair hub overlap R gives rho_i=R Z_i. The exact centered conditional square is

\[
\mathbb E[M^2\mid R,Z]-\mathbb EM^2
=\sum_i a_i(Z_i-b_i)+\sum_{i<j}a_{ij}(Z_i-b_i)(Z_j-b_j),
\]

\[
a_i=2w_id_i\left(w_0+\sum_{j\ne i}w_jt_j\right),
\qquad a_{ij}=2w_iw_jd_id_j.
\tag{4}
\]

This is the conditional expectation of the original square, not the square of a conditional expectation. Integrating any unobserved edge removes every centered monomial involving it.

For a retained leaf set, the hidden-sign lemma bounds the linear projection by 8 sum_i a_i^2 v_i sum_{j!=i} b_j^2. The quadratic projection is bounded by revealing R and applying independent-edge orthogonality. Account separately for genuine hub retention with probability q_0. Averaging all independent mask factors gives

\[
\mathcal J(q)\le
\sum_i q_i a_i^2v_i\left[q_0+16(1-q_0)\sum_{j\ne i}q_jb_j^2\right]
+(2-q_0)\sum_{i<j}q_iq_j a_{ij}^2v_iv_j.
\tag{5}
\]

In particular, the hub-retained linear term has factor q_0 q_i. No hidden hub is supplied for free.

The weighted overlap covariance on the full star, allowing zero q's, has the exact decomposition

\[
C_q=zz^{\mathsf T}+\operatorname{diag}(0,q_1v_1,\ldots,q_mv_m),
\qquad z=(\sqrt{q_0},\sqrt{q_1}b_1,\ldots,\sqrt{q_m}b_m).
\]

Consequently

\[
\Lambda(q)\ge\|z\|^2=q_0+\sum_iq_ib_i^2.
\tag{6}
\]

This controls the entire bracket in (5) by 16 Lambda. The original pointwise estimate a_i^2 v_i <= F_i^4/4 then bounds the linear contribution by 4 Lambda sum_i q_i F_i^4.

For the quadratic contribution, a_{ij}^2 v_i v_j <= 4 w_i^2 w_j^2 b_i b_j. Let H have off-diagonal entries sqrt(q_i q_j)b_i b_j and zero diagonal. It is symmetric and entrywise nonnegative, but need not be positive semidefinite. Entrywise comparison with the weighted covariance, Perron monotonicity, and symmetry imply ||H|| <= Lambda. With x_i=sqrt(q_i)w_i^2,

\[
\sum_{i<j}q_iq_j a_{ij}^2v_iv_j
\le2x^{\mathsf T}Hx\le2\Lambda\sum_iq_iw_i^4
\le2\Lambda\sum_iq_iF_i^4.
\tag{7}
\]

Since 2-q_0 <= 2, (5)-(7) give 8 Lambda sum_i q_i F_i^4 <= 32 Lambda \mathcal R_D(q), proving (2). The zero-coupling, empty, singleton, and hub-only cases are included. The BMS version follows by the previously proved arbitrary-prior channel-to-erasure comparison, followed by monotonicity in the reveal probabilities.

## 3. A general core-transfer principle

Let H be any fixed finite ferromagnetic core graph. At every core vertex v attach an arbitrary finite tree T_v, meeting the core only at v; different attached trees are disjoint outside the core. All source weights must be supported on H. Observations can lie anywhere in the complete graph.

Assume that the core satisfies, for every nonnegative source and every BMS observation family,

\[
\operatorname{Var}(\mathbb E[M^2\mid Y_H])\le K\Lambda_H(q)\mathcal R_H(q).
\tag{8}
\]

**Transfer proposition.** The graph with the attached trees satisfies exactly the same inequality with constant K, using the *original full observation set*, full correlations, and full source profiles in (1). The constant is independent of the number, depth, size, and couplings of the attached trees.

### Effective observation channels

For D_v=D intersect T_v, the entire output Y_{D_v} is a BMS channel for rho_v. Conditional on both replica core configurations, the output law depends only on rho_v, and outputs from distinct trees are conditionally independent. Since M is core-supported, channel noise is independent of the target given the full core overlap vector. Thus the arbitrary-target channel comparison is applicable.

On a tree, the overlap field is a binary broadcast process with edge reliability (tanh K_e)^2. A preceding binary symmetric edge of reliability theta multiplies a BMS channel's uniform-input explained fraction by theta^2. Combining conditionally independent BMS channels for a fair binary input gives a fraction at most the sum of the input fractions: replace each by an erasure and use 1-product(1-r_i) <= sum r_i. Recursion from the leaves proves that the effective fraction r_v obeys

\[
0\le r_v\le\min\{1,A_v\},\qquad
A_v=\sum_{d\in D_v}q_dG(d,v)^4.
\tag{9}
\]

The factor is G^4, not G^2: the overlap edge has already squared the original Ising reliability. A direct observation at v is included with G(v,v)=1.

### Covariance compression

Let W=diag(sqrt(q)) on D and put

\[
L_{dv}=\mathbf1_{d\in D_v}\sqrt{q_d}G(d,v)^2.
\]

The conditional mean identity and total covariance give

\[
\mathbb E[W\rho_D\mid\rho_H]=L\rho_H,
\qquad LC_HL^{\mathsf T}\preceq WC_DW.
\tag{10}
\]

Because the columns of L have disjoint supports, L^T L=diag(A). Omit zero columns and set U=L diag(A)^(-1/2), so U^T U=I. It follows that

\[
\operatorname{diag}(\sqrt A)C_H\operatorname{diag}(\sqrt A)
=U^{\mathsf T}LC_HL^{\mathsf T}U
\preceq U^{\mathsf T}WC_DWU,
\]

\[
\left\|\operatorname{diag}(\sqrt A)C_H\operatorname{diag}(\sqrt A)\right\|
\le\Lambda_D(q).
\tag{11}
\]

Since r_v <= A_v and all correlations are nonnegative, entrywise comparison and Perron monotonicity now yield Lambda_H(r) <= Lambda_D(q). This last step is an entrywise spectral comparison; it does not claim a Loewner inequality from coordinatewise r <= A.

For d in T_v, core-supported sources give the exact profile factorization

\[
F_d=G(d,v)F_v.
\]

Consequently

\[
\mathcal R_H(r)=\frac14\sum_vr_vF_v^4
\le\frac14\sum_vA_vF_v^4
=\frac14\sum_{d\in D}q_dF_d^4=\mathcal R_D(q).
\tag{12}
\]

Apply (8) to the effective channels and then (11)-(12). This proves the transfer proposition without a smallness or depth assumption.

## 4. The resulting tree class and its limit

Combining Sections 2-3 proves (2) with K=32 on any finite tree whose source support lies in a star subgraph, while observations may occupy arbitrary attached branching subtrees. For example, all hub and neighboring spins may carry sources, and several of these neighboring vertices can have further, arbitrarily deep branching trees of observed spins. Both source and observation sets can lie outside every geodesic.

The result is stronger than merely attaching unobserved components to a star: the external branches can be fully observed and can contain further junctions. It does not cover source support distributed across several such junctions. A source-free internal vertex on a path joining two distinct core vertices cannot be treated as a one-vertex attachment.

For Gaussian observations Y_d=sqrt(lambda_d) rho_d+N_d, take q_d=min{lambda_d,1}, or the smaller exact uniform-input explained fraction. Independent Gaussian noise is required. The same weighted spectral inequality follows.

### Guard against an invalid source projection

On the three-vertex path 0-1-2 with both tanh couplings 1/2, set M=sigma_1+sigma_2 and observe rho_1,rho_2. The explained variance is exactly 3/5. Projecting the source onto core {0} gives E[M|sigma_0]=(3/4)sigma_0, whose square is constant and would incorrectly predict zero information. The omitted observed branch contains sources; its output is not independent of the target given the core overlap. Section 3 therefore cannot be iterated by moving arbitrary sources into a smaller core.

## 5. Verification and provenance

The [exact checker](../checks/check_weighted_tree_information.py) compares original two-replica probability/target-mass tables against independently coded edge-overlap path products. It passed 16 such identities, 160 weighted information inequalities, 490 root-channel inequalities, and 16 rational PSD compression checks. For the spectral inequalities, the executable uses an exact Rayleigh *lower* bound on Lambda in the RHS; passing this stronger finite test certifies the stated bound for those cases without rounded eigenvalues. The observed-source projection guard also passed. The [report](../output/weighted-tree-information-checks.json) includes the script hash.

The all-size result follows from the written proof, not from finite enumeration. This batch has self-review and independent implementations, not independent-agent review or a proof-assistant certificate. No literature-wide novelty claim is made. Information subadditivity has established context in Abbe-Boix Adsera, arXiv:1902.02431v1, and Polyanskiy-Wu, arXiv:1806.04195v2; the particular weighted transfer argument is given explicitly here rather than attributed to those papers.

The actual critical Z^3 model, fixed pure-power normalization, full-law uniqueness, non-Gaussianity, and special conformal covariance remain unresolved.
