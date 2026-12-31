# Independent read-only checkpoint: common-source forest comparison

Reviewer: law_batch12. Review date: 2026-10-06 UTC. The source documents declare research date 2026-10-07; their original bytes are retained without alteration.

## 1. Verdict and scope

**Pass for the stated finite free-forest theorem.** The positive fourth-cumulant decomposition, the independently augmented relay identity, the coefficient 1+max tanh(K_e), the comparable-source corollary, and the fixed-coupling path asymptotics are mathematically correct under the displayed assumptions.

The review covers the complete main proof, equations (1)--(21), all its prose sections, and the complete accompanying self-review. It independently rederives the consequential identities below. The external checker was not saved as a runnable artifact or executed; its reported counts and repeatability remain the author's computational evidence, not a newly certified result of this review.

This theorem is a useful correction to a source-averaging diagnosis: an unbounded fixed-endpoint amplification does not rule out a uniform bound after averaging both pairs with the same nonnegative source and its original G weights. The theorem remains confined to forests. It neither establishes nor refutes such a common-source bound on the critical cubic lattice.

## 2. Exact source and byte record

Repository: TheorySwampland/ising-model.

Pinned concurrent commit: a2348651e1403e2863734533c96b49d9e2af8236.

Parent reported in the root checkpoint: 9de5395011351a5f67d1cea4f147eb008cc90358. The normalized fetch_commit response was read, but it did not expose a parents field; this review does not claim an independent parent-object verification.

Main source path:

research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/common-source-forest-comparison.md

Main source URL:

https://github.com/TheorySwampland/ising-model/blob/a2348651e1403e2863734533c96b49d9e2af8236/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/common-source-forest-comparison.md

Main source exact record:

* Git blob SHA-1: 7f1034b2afd02738a1ad17dc2dfb6188e376d987.
* UTF-8 bytes: 15713; lines: 253; final LF present.
* SHA-256: 52ff2bef799bb8bea23dd5fb750023bcf5d8f6f188c29c93c27f96c1fb7508aa.
* Exact local copy: /workspace/scratch/721cd34a7607/batch12-law-concurrent-common-source-forest.md.

Self-review source path:

research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-common-source-forest-comparison.md

Self-review source URL:

https://github.com/TheorySwampland/ising-model/blob/a2348651e1403e2863734533c96b49d9e2af8236/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-common-source-forest-comparison.md

Self-review exact record:

* Git blob SHA-1: d245e712c88ff5dc9c9ce52bcdb8d62287bc29e5.
* UTF-8 bytes: 5952; lines: 39; final LF present.
* SHA-256: f4a57083d5c9b614611c790c1ed47b06a4f7fa37126987e96d06fe64d67fab63.
* Exact local copy: /workspace/scratch/721cd34a7607/batch12-law-concurrent-common-source-forest-self-review.md.

Each file was fetched first by blob SHA and again independently by its path at the pinned commit. The two returned contents agree exactly. The local byte copies were checked by SHA-256 and by recomputing SHA-1 of the Git blob header followed by the bytes; both expected Git blob hashes match. No peer-unit path was changed.

## 3. Model, contact normalization, and repeated labels

The graph is finite, the boundary condition is free, the original field is zero, and every pair coupling is finite and nonnegative. Delete zero-coupling edges first. Every remaining component must be a tree. The source w is nonnegative and not identically zero.

Thus G(i,i)=1 and V=E M^2 is at least sum_i w_i^2>0. Ordered pair probabilities are w_aw_bG(a,b)/V. Pairs in different positive components have zero weight and are omitted. There is no conditioning on a rare chosen pair and no replacement of this law by independent sampling proportional to w.

For feasible pairs, the physical event is connectivity of their marked source paths in the combined two sourced currents. Independent augmentation instead forms two marked clusters from n_ab+n_0 and n_cd+n'_0, using independent sourceless currents for the two samples, and asks whether those clusters intersect. These are distinct experiments.

The source-averaged physical normalization is

\[
\delta V^2=\frac{3V^2-E M^4}{2}
=\sum_{a,b,c,d}w_aw_bw_cw_d\,G(a,b)G(c,d)q_{ab|cd}.
\tag{F1}
\]

This agrees with the finite current convention in Aizenman--Duminil-Copin, arXiv:1912.07973v4, Sections 3.1--3.2, especially the definitions (3.2), (3.5), (3.8)--(3.9) and physical four-point identity (3.11). Those sections were reopened in this review. Only the finite identities are used; no four-dimensional scaling theorem is imported. The forest proof itself will supply the needed augmentation inequality.

The diagonals in (F1) are substantive:

* If a=b, the parity source set of the first current is empty, but its marked vertex remains a. The physical kernel is
  \[
  D_4(a,a,c,d)/2=G(a,c)G(a,d).
  \]
  If r is the projection of a onto the unique path P_cd, tree products give G(a,c)G(a,d)=G(c,d)G(a,r)^2. This is exactly G(c,d) times the physical corridor probability, including r=a.
* If a mark coincides across the two pairs, for example a=c, physical and augmented contact are both certain. Direct cancellation using sigma_a^2=1 gives D_4(a,b,a,d)/2=G(a,b)G(a,d), as required.
* If both pairs repeat, the first formula gives D_4(a,a,c,c)/2=G(a,c)^2. If all four labels agree, this is 1 and contact is certain. Triple repetitions are already covered by the cross-pair coincidence case.

These observations exhaust repeated-label patterns. In particular, there is no instruction to delete diagonal endpoint tuples when passing from spin sums to current averages.

For an edgeless forest the only feasible endpoint pairs are diagonal. Both experiments give

\[
\Theta=\delta=\frac{\sum_iw_i^4}{(\sum_iw_i^2)^2}.
\]

This checks the tau=0 case and the stated isolated-vertex contribution.

## 4. Binary covariance propagation and edge curvature

### 4.1 Exact conditional propagation

At finite real source tilt h, a tree still has the separator property: conditioning on a path vertex separates the two sides. For a binary spin S with positive variance and any random variable Z,

\[
E[Z\mid S]=EZ+\frac{\operatorname{Cov}(Z,S)}
{\operatorname{Var}S}(S-ES).
\tag{F2}
\]

Indeed every function of the two values of S is affine, and its two coefficients are fixed by mean and covariance. Apply (F2) at successive internal path vertices, using the conditional independence of the sides. This gives

\[
C_h(i,j)=\frac{\prod_{e\in P_{ij}}C_h(e)}
{\prod_{v\in P_{ij}\setminus\{i,j\}}\operatorname{Var}_h\sigma_v}
=\sqrt{v_i(h)v_j(h)}\prod_{e\in P_{ij}}r_e(h).
\tag{F3}
\]

All variances are positive because finite fields and finite couplings give positive mass to both values of every spin. For i=j the correctly specified empty-path convention is C_h(i,i)=v_i(h). The second expression in (F3) gives this value directly. Different forest components remain independent under the additive source tilt.

### 4.2 Side potentials and the two-spin computation

Deleting a tree edge e=uv gives sides A and B. At zero field, a free branch contributes a spin-independent partition factor, so attaching the other side does not change a within-side zero-field correlation. Tree products then give

\[
F_u=a+tb,\quad F_v=b+ta,\quad
G(i,j)=tG_A(i,u)G_B(v,j)
\quad(i\in A,\ j\in B).
\tag{F4}
\]

The conditional side partition satisfies E[M_A|sigma_u=s]=as at h=0. Hence its half log-ratio field H_A has derivative a; likewise H_B'(0)=b. Spin-flip symmetry makes both effective fields odd in h. This proves that the derivatives in the edge calculation are the cut potentials a,b, rather than F_u,F_v.

For x=tanh H_A, y=tanh H_B and t=tanh K_e, direct two-spin summation gives

\[
m_u=\frac{x+ty}{1+txy},\quad
m_v=\frac{y+tx}{1+txy},\quad
C_h(u,v)=\frac{t(1-x^2)(1-y^2)}{(1+txy)^2},
\]

\[
v_u=\frac{(1-x^2)(1-t^2y^2)}{(1+txy)^2},\qquad
v_v=\frac{(1-y^2)(1-t^2x^2)}{(1+txy)^2}.
\]

Division verifies the normalized correlation in source equation (10):

\[
r_e=t\sqrt{\frac{(1-x^2)(1-y^2)}
{(1-t^2x^2)(1-t^2y^2)}}.
\]

Using x=ah+O(h^3), y=bh+O(h^3) gives

\[
r_e(0)=t,\quad r_e'(0)=0,\quad
r_e''(0)=-t(1-t^2)(a^2+b^2).
\tag{F5}
\]

Cubic side responses cannot affect this coefficient. For a bridge joining two arbitrary finite zero-field components, this local two-spin calculation remains valid; multiplication along all paths requires a forest.

### 4.3 The full positive fourth decomposition

Because m_i'(0)=F_i, one has v_i''(0)=-2F_i^2. Every first derivative of the even covariance factors vanishes at zero. Differentiating (F3) therefore gives

\[
-C_h''(i,j)|_0=G(i,j)
\left[F_i^2+F_j^2+
\sum_{e\in P_{ij}}(1-t_e^2)(a_e^2+b_e^2)\right].
\tag{F6}
\]

For i=j this reduces to 2F_i^2, the correct diagonal curvature.

Contracting with w_iw_j, the endpoint terms give exactly 2 sum_i w_iF_i^3. For one edge, the ordered cross-side contraction is

\[
\sum_{i,j:e\in P_{ij}}w_iw_jG(i,j)=2t_ea_eb_e.
\tag{F7}
\]

Also sum_(i,j) w_iw_j C_h''(i,j)|_0=E M^4-3V^2. Dividing by two proves

\[
\boxed{\delta V^2=\sum_iw_iF_i^3+
\sum_e t_e(1-t_e^2)a_eb_e(a_e^2+b_e^2).}
\tag{F8}
\]

Every term is nonnegative for the specified common nonnegative source. A positive source coefficient w_i gives F_i>=w_i>0, so the vertex sum is strictly positive. This verifies source equation (6), including disconnected forests and zero-source branches. It also explains why omitting the endpoint variance derivatives would invalidate the proof.

For a source supported on all leaves of a branching tree, all internal vertices and every connecting edge remain in (F3)--(F8). A zero internal source coefficient does not delete that vertex or set its response F_i to zero. The cut potentials still sum the leaf sources on both sides. Thus the all-leaf source case is included without collapsing the tree to a path or discarding hidden internal vertices.

No CJN theorem is used in this derivation. References to a “disputed” CJN result should not be read as a refutation of its main theorem: this batch's separate source audit concerns a displayed auxiliary restricted-color proposition.

## 5. Exact relay contraction and the comparison constant

On a tree, prescribing pair sources determines the edge parities uniquely: edges on the unique source path are odd and every other edge is even. The conditioned current count factors over edges. For an even edge count,

\[
P(n_e=0)=1/\cosh K_e.
\]

Thus the union of two independent even counts is positive with probability

\[
p_e=1-\operatorname{sech}^2K_e=t_e^2.
\tag{F9}
\]

This uses the full even-count sum; it is not a zero/one truncation.

If the two source paths intersect, both contact events are certain. If they lie in different components, both probabilities vanish. Otherwise let Gamma be their unique corridor. The physical two-current event has probability q=product_(e in Gamma) p_e.

For independent augmentation, expose the first cluster along Gamma. If it crosses the whole corridor, this contributes q. If its first closed edge is e, the opposite independent cluster must cross the suffix through that edge to the preceding vertex. The probability of this disjoint case is

\[
\left(\prod_{f<e}p_f\right)(1-p_e)
\left(\prod_{f\ge e}p_f\right)=q(1-p_e).
\]

Off-corridor branches cannot add a new contact mechanism: any common vertex in a branch requires both clusters to reach its unique projection onto the corridor. Hence

\[
\theta_{ab|cd}-q_{ab|cd}
=q_{ab|cd}\sum_{e\in\Gamma}(1-t_e^2).
\tag{F10}
\]

The two orientations of a fixed corridor edge have both marks of one pair on its A side and both of the other pair on its B side. Project u onto P_ab and v onto P_cd. Splitting at these unique junctions proves

\[
G(a,b)G(c,d)q_{ab|cd}
=t_e^2G_A(a,u)G_A(b,u)G_B(v,c)G_B(v,d).
\tag{F11}
\]

This remains true for singleton marked paths a=b or c=d. Sum the four source coefficients before estimating. Each orientation contributes t_e^2 a_e^2b_e^2, so

\[
\boxed{(\Theta-\delta)V^2
=2\sum_e t_e^2(1-t_e^2)a_e^2b_e^2.}
\tag{F12}
\]

This is the exact factor two and the original common-source denominator in equation (7).

Let tau=max_e t_e. Subtracting (F12) from tau times (F8) gives

\[
[(1+\tau)\delta-\Theta]V^2
=\tau\sum_iw_iF_i^3+
\sum_e t_e(1-t_e^2)a_eb_e
\left[\tau(a_e-b_e)^2+2(\tau-t_e)a_eb_e\right]\ge0.
\tag{F13}
\]

Equations (F12)--(F13), together with the probability bound Theta<=1, prove the complete displayed theorem. Finiteness of every coupling gives tau<1 for a nonempty finite forest; the uniform coefficient two remains valid without a common bound away from one.

The common-source averaging is essential to (F11)--(F12). It cannot be replaced by four selected labels, independent w/sum(w) endpoint draws, or unrelated source profiles.

## 6. Comparable profiles and the path calibration

For two sources w,v, the physical normalization is explicitly

\[
\delta_{w,v}
=\frac{V_wV_v+2(E[M_wM_v])^2-E[M_w^2M_v^2]}
{2V_wV_v}.
\tag{F14}
\]

This is the mixed physical fourth defect. It is not obtained by replacing the numerator with 3V_wV_v-E[M_w^2M_v^2].

With z_i=sqrt(w_iv_i), r_i=v_i/w_i on their common positive support, pair symmetrization gives the stated half-sum of a positive ratio and its reciprocal. If r_i lies in [m,M], its square-root pair ratio lies in [1/R,R], R=M/m. Thus the weight multiplier lies between 1 and (R+R^-1)/2.

The augmented kernel is nonnegative and pair-symmetric, and the physical kernel D_4/2 has the same properties. Consequently the mixed augmented mass is at most this factor times the z,z augmented mass, whereas the mixed physical mass is at least the z,z physical mass. Apply (F13) to z and then divide by the common mixed denominator V_wV_v. This verifies equation (18); no variance ratio has been omitted.

For the uniform n-vertex path at fixed t, put A=1/(1-t) and F=(1+t)/(1-t). The exact geometric sums in equation (19) give

\[
V_n=nF+O_t(1),\quad
\sum_iF_i^3=nF^3+O_t(1),
\]

\[
\sum_{i=1}^{n-1}a_ib_i(a_i^2+b_i^2)=2nA^4+O_t(1),\qquad
\sum_{i=1}^{n-1}a_i^2b_i^2=nA^4+O_t(1).
\]

Every error is bounded because its boundary terms are dominated by finite sums of geometric tails at fixed t. Substitution into (F8) and (F12) gives

\[
\delta_n=\frac{1+4t+t^2}{(1-t^2)n}+O_t(n^{-2}),\qquad
\Theta_n-\delta_n=\frac{2t^2}{(1-t^2)n}+O_t(n^{-2}).
\]

This verifies equations (20)--(21), including the values 47/8, 7 and 56/47 at t=3/5. The excess Theta_n-delta_n is not uniformly o(delta_n) over common-source forests. Taking t to one after the n limit gives 4/3 as a lower bound on a universal optimal constant; it does not determine that constant.

For two different single-site sources at the ends of an m-edge path, (F10) gives Theta/delta=1+m(1-t^2). For four distinct labels arranged as (0,1)|(3,4) on the five-vertex path, the corridor has two edges, so at t=3/5 the ratio is 1+2(1-9/25)=57/25. These are valid counterchecks to a fixed-channel or unrelated-source extension, and are compatible with the common-source theorem.

## 7. Precisely why the cyclic lattice is outside the proof

On a homogeneous four-cycle, the high-temperature even-subgraph sum is 1+t^4. The two possible connecting arcs give

\[
G(0,1)=\frac{t+t^3}{1+t^4},\qquad
G(0,2)=\frac{2t^2}{1+t^4}.
\]

Therefore

\[
G(0,2)-G(0,1)G(1,2)
=\frac{t^2(1-t^2)^2}{(1+t^4)^2}>0
\quad(0<t<1).
\tag{F15}
\]

At t=3/5 this reproduces 225/353 versus 65025/124609, with difference 14400/124609. Thus covariance propagation (F3) already fails at zero field on one elementary lattice cycle.

There are two separate missing steps for a cyclic graph:

* Conditioning on one path vertex does not separate the two sides. Integrating a region that touches several remaining vertices changes their joint interaction, so it cannot be replaced solely by a one-vertex field. The proof of (F8) has no established positive cycle correction.
* A pair-source current no longer has a fixed unique odd path, and the corridor factorization (F9)--(F11) is unavailable. Multiple routes and their parity constraints prevent the displayed independent first-closed-edge sum.

Choosing a spanning tree does not resolve either issue. It removes positive couplings, changes the two-point function and both source-pair normalizers, and changes the current experiments. Conditioning a cyclic current on a selected random spanning tree additionally introduces a source-dependent law. The proof supplies no comparison returning these changed experiments to the original cubic state.

The square calculation refutes only the tree covariance identity on cycles. It is not a counterexample to a possible common-source cyclic inequality Theta<=C delta. The correct retained research target is such a source-preserving bound directly in the full critical cubic law, with an independently proved treatment of cycles.

## 8. Evidence boundary

The original derivation and self-review were read completely, not only their summaries. All mathematical identities above were rederived without executing the checker. The primary current definitions and physical normalization were checked in the named sections of https://arxiv.org/html/1912.07973v4 . Its general augmentation comparison is unnecessary for the forest lower bound, because (F12) proves that bound directly.

The peer documents' checker counts, archived oracle hashes, rerun counts, and publication-maintenance statements were read as source-reported facts. They were not independently reproduced here and are not used as proof of an infinite-volume assertion.

This read-only checkpoint approves the finite forest result and its exact common-source boundary. It does not change the status of fixed pure-power normalization, full-sequence convergence, non-Gaussianity, or conformal covariance for the prescribed critical three-dimensional model.
