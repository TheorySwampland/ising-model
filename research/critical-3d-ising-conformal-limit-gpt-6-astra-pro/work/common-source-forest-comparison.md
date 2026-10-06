# A common positive source removes the forest augmentation logarithm

Ising 3.3.1. Research date: 2026-10-07. Read-only remote baseline: `963ae7ef54f2d3bf9b47753747e2bd0b19d5be41`. Original obligation investigated: O3. The prescribed critical cubic-lattice CFT proposition is not completed.

The preceding [forest relay calculation](augmentation-relay-log-modulus.md) proves a sharp logarithmic envelope for fixed endpoint channels and arbitrary two-source averages. Its sharpness examples do not have the same source in both pairs. This distinction is substantive: for one common nonnegative source, a linear comparison holds on every finite forest. A positive decomposition of the actual fourth cumulant pays for the entire source-averaged relay term. No source-fan insertion is needed. Neither the cumulant decomposition nor the resulting linear comparison is established here for a graph containing cycles.

[Source record](../input/sources/common-source-forest-comparison.json) | [Exact checker](../checks/check_common_source_forest.py) | [Self-review](review-common-source-forest-comparison.md)

## 1. Experiment and theorem

Let H be a finite free, zero-field Ising pair ferromagnet. Remove edges of zero coupling and assume that its positive-coupling graph is a forest. Every coupling K_e is finite. Set t_e=tanh K_e and tau=max_e t_e, with tau=0 when there is no positive edge. Fix a nonzero source w>=0, and put

\[
 M=\sum_iw_i\sigma_i,\qquad V=E M^2,\qquad F_i=E[M\sigma_i],
 \qquad \delta=\frac{3V^2-E M^4}{2V^2}.
 \tag{1}
\]

Draw two ordered endpoint pairs independently with probabilities w_aw_b G(a,b)/V. Draw the corresponding independent sourced currents. Their physical contact probability is delta. For the independent-augmentation experiment, add to EACH sourced current its own independent sourceless current; let Theta be the probability that the two marked union components intersect. These are four independent currents after the endpoint draws. A repeated pair keeps its marked vertex even when its parity boundary is empty. Zero-weight or infeasible endpoint pairs are omitted, not divided by zero.

**Theorem 1.** Under exactly these finite hypotheses,

\[
 \boxed{\delta\le\Theta\le\min\{1,(1+\tau)\delta\}\le\min\{1,2\delta\}.}
 \tag{2}
\]

The bound is independent of graph size, degree, depth, source support and source shape. Couplings may change with graph size: the coefficient two still works. The coefficient is not asserted optimal. In particular, for an arbitrary sequence of these common-source forest experiments,

\[
 \delta_N\longrightarrow0\quad\Longleftrightarrow\quad\Theta_N\longrightarrow0.
 \tag{3}
\]

This does not construct a scaling limit. It does not assert that a free spanning forest of a cubic box has the cubic-box law.

## 2. Directed source potential

For an edge e=uv, deleting e splits its tree into sides A_e containing u and B_e containing v. Other components of the forest are irrelevant to this edge. Define

\[
 a_e=\sum_{i\in A_e}w_iG_{A_e}(i,u),\qquad
 b_e=\sum_{j\in B_e}w_jG_{B_e}(v,j).
 \tag{4}
\]

At zero field, integrating a free tree branch gives a spin-independent factor. Consequently correlations within either side are unchanged when the other side is attached, and

\[
 F_u=a_e+t_eb_e,\qquad F_v=b_e+t_ea_e,
 \qquad G_H(i,j)=t_eG_{A_e}(i,u)G_{B_e}(v,j)
 \quad(i\in A_e,j\in B_e).
 \tag{5}
\]

All a_e,b_e,F_i are nonnegative. They may vanish. No inverse with a vanishing source potential is used.

Two exact identities prove the theorem:

\[
 \boxed{\delta V^2=\sum_i w_iF_i^3+
 \sum_e t_e(1-t_e^2)a_eb_e(a_e^2+b_e^2),}
 \tag{6}
\]
\[
 \boxed{(\Theta-\delta)V^2=
 2\sum_e t_e^2(1-t_e^2)a_e^2b_e^2.}
 \tag{7}
\]

Equation (6) is a fourth-cumulant identity, not a bond derivative bound. Equation (7) is a contact identity with the original endpoint average, not a statement at a fixed endpoint channel.

## 3. Derive the cumulant identity through a magnetic field

Temporarily tilt the finite spin law by exp(hM), for real h, and write m_i(h)=E_h sigma_i, v_i(h)=1-m_i(h)^2 and C_h(i,j)=Cov_h(sigma_i,sigma_j). Finite spin sums are analytic near zero. Spin-flip symmetry gives m_i(0)=0, m_i'(0)=F_i and C_h'(i,j)|_0=0. Differentiating the source variance twice gives

\[
 \sum_{i,j}w_iw_j C_h''(i,j)|_0=E M^4-3V^2.
 \tag{8}
\]

### 3.1 Binary Markov factorization on a tree

For a path i=x_0,...,x_m=j, the spins on the path are a binary Markov chain after all off-path branches are integrated. A binary conditional mean is affine. Conditioning successively at internal path vertices therefore gives

\[
 C_h(i,j)=\frac{\prod_{k=1}^m C_h(x_{k-1},x_k)}
 {\prod_{k=1}^{m-1}v_{x_k}(h)}
 =\sqrt{v_i(h)v_j(h)}\prod_{e\in P_{ij}}r_e(h),
 \quad r_e(h)=\frac{C_h(u,v)}{\sqrt{v_u(h)v_v(h)}}.
 \tag{9}
\]

For i=j the empty-path expression is v_i(h). Spins in different positive components have zero covariance at every h. Every variance in (9) is positive at finite fields and finite couplings. This is an exact tree identity, not an assumed factorization of a general Gibbs field.

### 3.2 Normalized edge curvature

The edge marginal is a two-spin Ising law with coupling K_e and effective fields H_A(h),H_B(h) from the two sides. Its fields vanish at zero and have derivatives H_A'(0)=a_e, H_B'(0)=b_e. To verify the derivatives, differentiate the conditional partition on A_e with sigma_u fixed; its conditional source mean at zero is a_e sigma_u. The half log ratio of its two conditional partitions consequently has derivative a_e. The B_e argument is identical.

Set x=tanh H_A(h), y=tanh H_B(h), t=t_e. Summing the two-spin law gives

\[
 r_e(h)=t\sqrt{\frac{(1-x^2)(1-y^2)}
 {(1-t^2x^2)(1-t^2y^2)}}.
 \tag{10}
\]

In particular, x=a_eh+O(h^3), y=b_eh+O(h^3), and

\[
 r_e(0)=t_e,\quad r_e'(0)=0,\quad
 r_e''(0)=-t_e(1-t_e^2)(a_e^2+b_e^2).
 \tag{11}
\]

The possible cubic responses of the side graphs do not enter this second derivative. Formula (11) alone holds for a bridge joining two arbitrary zero-field ferromagnets, but (9) over all edges needs the forest hypothesis.

### 3.3 Contract before estimating

Equations (9)--(11), together with v_i''(0)=-2F_i^2, yield for i,j in one tree

\[
 -C_h''(i,j)|_0=G(i,j)\left[F_i^2+F_j^2+
 \sum_{e\in P_{ij}}(1-t_e^2)(a_e^2+b_e^2)\right].
 \tag{12}
\]

This includes diagonal labels. Contract with w_iw_j. The first two terms give 2 sum_i w_i F_i^3. For a fixed edge, (5) gives the EXACT ordered-pair contraction

\[
 \sum_{i,j:e\in P_{ij}}w_iw_jG(i,j)=2t_ea_eb_e.
 \tag{13}
\]

Use (8) and divide by two. This proves (6), including forests with isolated vertices, source-free branches, and all endpoint repetitions. This proof invokes neither GHS nor any disputed cumulant coupling-monotonicity theorem: all derivatives have been evaluated in a finite tree marginal.

## 4. Contract the exact relay term

Here is the portion of the preceding forest result needed for (7), rederived before using it. A current with pair sources on a tree has odd edges exactly on its unique source path. All off-path counts are independent even counts. Each even count vanishes with probability sech K_e; the union of two independent even counts thus opens e with probability p_e=t_e^2. This sums all integer current multiplicities.

For fixed feasible pairs ab and cd, overlapping source paths give physical and independently augmented contact probabilities both equal to one. Paths in different components give both zero. Otherwise let Gamma be the unique corridor between the disjoint source paths. The physical probability is q=product_(e in Gamma) p_e. For independently augmented paths, crossing the whole corridor with the first cluster contributes q; if its first closed corridor edge is e, the independent opposite cluster must reach the preceding vertex, contributing q(1-p_e). These disjoint cases exhaust contact, even in the presence of off-corridor branches. Therefore

\[
 \theta_{ab|cd}-q_{ab|cd}
 =q_{ab|cd}\sum_{e\in\Gamma}(1-t_e^2).
 \tag{14}
\]

After summing (14) with the original G-weighted endpoint law, an edge e contributes only if a,b are on one side of e and c,d on the other. For a,b in A_e and c,d in B_e, the unique path geometry gives

\[
 G_H(a,b)G_H(c,d)q_{ab|cd}
 =t_e^2G_{A_e}(a,u)G_{A_e}(b,u)
          G_{B_e}(v,c)G_{B_e}(v,d).
 \tag{15}
\]

For example G_A(a,b) times the squared product on the path from u to P_ab equals G_A(a,u)G_A(b,u); this follows by splitting at the unique junction, and includes a=b. Sum all four source coefficients. Each orientation gives t_e^2 a_e^2 b_e^2. There are two orientations, so (14) proves (7).

Keeping just selected distinct endpoints, replacing the G-weighted law by independent w/sum(w) choices, or allowing unrelated sources in the two pairs would not give this same fourth-power contraction.

## 5. The positive remainder and a nearby-source consequence

Subtract (7) from tau times (6):

\[
 \boxed{[(1+\tau)\delta-\Theta]V^2
 =\tau\sum_iw_iF_i^3+
 \sum_e t_e(1-t_e^2)a_eb_e
 \left[\tau(a_e-b_e)^2+2(\tau-t_e)a_eb_e\right]\ge0.}
 \tag{16}
\]

This proves the upper bound in (2); (7) proves its lower bound. In particular,

\[
 (2\delta-\Theta)V^2=\sum_iw_iF_i^3+
 \sum_e t_e(1-t_e^2)a_eb_e
 [(a_e-b_e)^2+2(1-t_e)a_eb_e].
 \tag{17}
\]

When no positive edge is present, Theta=delta=sum_i w_i^4/(sum_i w_i^2)^2 and (2) holds with tau=0. Nonzero w gives a positive first term in (6), so no logarithm or limiting division at delta=0 is required in the finite proof.

**Proposition 2 (two comparable profiles).** Suppose w,v have the same positive support and 0<m<=v_i/w_i<=M there. Put R=M/m. On the same forest,

\[
 \boxed{\Theta_{w,v}\le
 \min\{1,(1+\tau)\tfrac12(R+R^{-1})\delta_{w,v}\}.}
 \tag{18}
\]

The claim uses each source's OWN variance and mixed physical fourth defect. It does not cover disjoint sources.

Proof: put z_i=sqrt(w_iv_i). Write the unnormalized contact kernel as A_(ab,cd)=G(a,b)G(c,d)theta_(ab|cd), assigning zero to infeasible pairs; it is nonnegative and symmetric under exchanging the pairs. The corresponding physical kernel is D_4(a,b,c,d)/2, also nonnegative and pair-symmetric. After pair symmetrization, the weight w_aw_bv_cv_d is

\[
 z_az_bz_cz_d\,\frac12\left[
 \sqrt{\frac{r_cr_d}{r_ar_b}}+
 \sqrt{\frac{r_ar_b}{r_cr_d}}\right],\qquad r_i=v_i/w_i.
\]

The bracketed half-sum lies in [1,(R+R^-1)/2]. Thus the unnormalized mixed augmented mass is at most (R+R^-1)/2 times the z,z mass; the unnormalized mixed physical mass is at least its z,z counterpart. Apply (2) to z, then divide both mixed masses by the SAME V_wV_v. This proves (18). This weight-transfer observation applies on any graph where a common-source linear bound has independently been proved; it does not prove such a bound there.

## 6. Nonzero amplification at small common-source defect

There is no general o(delta) bound even for common sources. Take the free n-vertex path, one fixed t=tanh K in (0,1), and w_i=1 for every vertex. Its exact formulas are

\[
 V_n=n+2\sum_{j=1}^{n-1}(n-j)t^j,
 \quad F_i=\frac{1+t-t^i-t^{n-i+1}}{1-t}\quad(1\le i\le n),
\]
\[
 a_i=\frac{1-t^i}{1-t},\quad b_i=\frac{1-t^{n-i}}{1-t}
 \quad(1\le i<n).
 \tag{19}
\]

For fixed t, all sums of the boundary corrections are bounded independently of n. Substitute (19) in (6)--(7), not in a conjectured extrapolation of finite simulation. One obtains

\[
 \boxed{\delta_n=
 \frac{1+4t+t^2}{(1-t^2)n}+O_t(n^{-2}),\quad
 \Theta_n=\frac{1+4t+3t^2}{(1-t^2)n}+O_t(n^{-2}),}
 \tag{20}
\]
\[
 \boxed{\frac{\Theta_n}{\delta_n}\longrightarrow
 1+\frac{2t^2}{1+4t+t^2}>1.}
 \tag{21}
\]

At t=3/5 the leading coefficients are 47/8 and 7, and the ratio tends to 56/47. Letting t tend to one AFTER the n limit gives 4/3, a lower restriction on any proposed universal optimal constant. This does not prove the optimal constant or a uniform two-parameter error. Branching forests are not asserted to be extremized by a path.

In contrast, two different single-site sources at the opposite ends of an m-edge path have Theta/delta=1+m(1-t^2), which is unbounded. Four fixed distinct labels give the same phenomenon with their separating corridor. Thus the new linear theorem cannot be extended by dropping its common/comparable-source hypothesis. It is consistent with the older sharp logarithmic theorem.

## 7. Where cycles obstruct the argument

The theorem gives the needed source-preserving vanishing comparison on all free forests, and does so without auxiliary vertices or small-strength errors. It closes a source-averaging gap in that graph class; it does not close O3 for the cubic lattice.

In a cyclic graph, neither the unique source path used in (14) nor the multiplicative covariance propagation (9) is available in this form. Already at zero field on a homogeneous four-cycle, G(0,2) differs from G(0,1)G(1,2). Effective two-site fields can account for eliminated branches, but an eliminated region connecting several surviving sites also changes their interactions; it cannot be treated as a field on one tree vertex. The exact nonnegative remainder (16) has not been proved to acquire a harmless sign-controlled correction on a graph with cycles.

In particular, a current's random spanning tree cannot be substituted for H: that changes the graph law and introduces a source-dependent conditioning. The preceding square-to-edge counterexample also rejects preserving contact merely by matching a port two-point function. The four-terminal source-fan graphs from the last batch generally have cycles even when their core is a tree; their repeated-root or fixed-terminal channels are not covered by (2).

A useful remaining target is the COMMON-SOURCE estimate Theta_N<=C delta_N, or any uniform vanishing modulus, directly in the full critical cubic law. The present positive decomposition suggests looking for a cycle-resolved analogue of (6)--(7), rather than proving a false constant comparison for every fixed endpoint channel. No such extension or counterexample is obtained here. No critical power law, non-Gaussian field limit, fixed pure-power normalization, full-sequence convergence or complete conformal covariance is established.

## 8. Evidence and maintenance

The checker pins the prior standalone spin/current oracle without changing it. Independent spin sums give V,F and fourth cumulants. Exact zero/positive-even/odd current classes, with every integer multiplicity summed, independently give physical contact and each source-weighted augmented cluster law. Directed potentials are computed from the actual cut sides. The code checks (6), (7), (12), (16), finite-field Markov covariance propagation and the profile comparison separately. It includes isolated vertices, zero couplings, hidden zero-source vertices, unequal couplings, repeated endpoint labels and rational nonuniform weights.

A fixed distinct-endpoint path rejects dropping the common-source restriction; a square rejects cyclic covariance factorization. Closed long-path formulas are checked on finite instances, while (20)--(21) are analytic limits, not claims of large-state enumeration. Any nonviolations on exploratory cyclic examples are not counted as evidence for a cyclic theorem.

Evidence is a written derivation, mathematical self-review and independent finite computations, not independent-agent or proof-assistant certification. Only Ising 3.3.1 is writable; all peer units have equal reference status and remain read-only. Ordinary Git transport failed local DNS. A complete checkout and the full repository consistency run were not obtained, and generated central views were not regenerated. No validation rule or inherited checker was weakened. Actual publication, concurrent-parent checks and read-back hashes are recorded separately.
