# Exact source-response recursion on trees

Written 2026-10-02 after the [weighted attachment theorem](weighted-star-tree-attachments.md). Source-free observation branches reduce to scalar root channels. A source-bearing branch needs more information. This note gives an exact fixed-dimensional replacement, including a positive polynomial representation and an invariant moment cone. It does not prove the uniform information bound for general source support.

## 1. Five conditional responses

For a finite rooted, zero-field, free-boundary Ising component with two independent replicas, root r, and nonnegative probe M, let O denote an observation depending only on replica overlaps, with observation randomness local to this component. For a fixed output define its density ell and

\[
m=\mathbb E[\rho_r\mid O],\quad
h=\mathbb E[M^2\mid O],\quad
k=\mathbb E[M^2\rho_r\mid O],\quad
a=\mathbb E[M\sigma_r\mid O],\quad
b=\mathbb E[M\sigma'_r\mid O].
\tag{1}
\]

The likelihood ell is carried in addition to these five responses. No claim of minimality of this representation is made. The two replicas use identical couplings and the same source weights in defining their corresponding probes, although M in (1) uses the first replica.

## 2. Exact bridge gluing

Take disjoint components L and R, join their roots by one bridge with t=tanh K in [0,1), and keep the left root as the new root. The new probe is M_L+M_R. Before joining, the observations have product reference density ell_L ell_R. Put

\[
D=1+t^2m_Lm_R>0.
\tag{2}
\]

**Gluing theorem.** The new density and responses are

\[
\ell=\ell_L\ell_R D,\qquad m=\frac{m_L+t^2m_R}{D},
\]

\[
a=\frac{a_L+t^2b_Lm_R+t a_R+t m_Lb_R}{D},\qquad
b=\frac{b_L+t^2a_Lm_R+t b_R+t m_La_R}{D},
\tag{3}
\]

\[
h=\frac{h_L+h_R+t^2(k_Lm_R+m_Lk_R)+2t(a_La_R+b_Lb_R)}{D},
\]

\[
k=\frac{k_L+m_Lh_R+t^2(h_Lm_R+k_R)+2t(b_La_R+a_Lb_R)}{D}.
\tag{4}
\]

These identities do not assume either component is a tree. Internal cycles are allowed; the joining edge must be a genuine bridge and the observations must be separate between the two components.

### Derivation

Since each component has zero field, its root spin has mean zero. The normalized two-replica measure after gluing is obtained from the product component measures by multiplication by

\[
(1+t\sigma_{r_L}\sigma_{r_R})
(1+t\sigma'_{r_L}\sigma'_{r_R}).
\tag{5}
\]

Conditional on any overlap observation, simultaneous reversal of both replicas in a component preserves its law. Every insertion with odd total spin parity in that component therefore has conditional mean zero. Expanding (5), only 1 and the t^2 term survive for the observation density, proving (2). Multiplying it by each target in (1) yields (3)-(4).

For example, the cross-source insertion 2M_LM_R contributes 2t a_La_R from the unprimed bridge factor and 2t b_Lb_R from the primed factor. Both terms are needed. For the k insertion they become 2t b_La_R and 2t a_Lb_R. Thus the five responses close under gluing even when sources occur at every vertex and source paths have unbounded edge degree.

The unconditional checks are f_new=f_L+t f_R and V_new=V_L+V_R+2t f_Lf_R, where f_i=E[M_i sigma_{r_i}] and V_i=E M_i^2. In the absence of observations, m=b=k=0, a=f, h=V, and (3)-(4) reduce to these identities.

## 3. Positive, unnormalized overlap sectors

Repeatedly bounding 1/D by 1/(1-t^2) would introduce an unnecessary bad factor at strong coupling. Instead define, for epsilon in {-1,+1},

\[
\pi_\epsilon=\frac\ell2(1+\epsilon m),\qquad
u_\epsilon=\frac\ell2(a+\epsilon b),\qquad
v_\epsilon=\frac\ell2(h+\epsilon k).
\tag{6}
\]

These are the observation densities weighted respectively by 1_{rho_r=epsilon}, M sigma_r 1_{rho_r=epsilon}, and M^2 1_{rho_r=epsilon}.

Set A_{epsilon,delta}=1+t^2 epsilon delta and B_{epsilon,delta}=t(1+epsilon delta). The complete update is polynomial:

\[
\pi^+_\epsilon=\sum_\delta A_{\epsilon,\delta}\pi^L_\epsilon\pi^R_\delta,
\]

\[
u^+_\epsilon=\sum_\delta\left(
A_{\epsilon,\delta}u^L_\epsilon\pi^R_\delta+
B_{\epsilon,\delta}\pi^L_\epsilon u^R_\delta\right),
\]

\[
v^+_\epsilon=\sum_\delta\left[
A_{\epsilon,\delta}(v^L_\epsilon\pi^R_\delta+\pi^L_\epsilon v^R_\delta)
+2B_{\epsilon,\delta}u^L_\epsilon u^R_\delta\right].
\tag{7}
\]

All coefficients are nonnegative. Opposite root-overlap sectors have A=1-t^2 and B=0, while equal sectors have A=1+t^2 and B=2t. Summing and differencing (7) recovers (3)-(4), with ell=sum pi. No division is needed to propagate these six unnormalized numbers.

### An invariant moment cone

For each sector,

\[
\boxed{\pi_\epsilon\ge0,\quad u_\epsilon\ge0,\quad v_\epsilon\ge0,
\qquad u_\epsilon^2\le\pi_\epsilon v_\epsilon.}
\tag{8}
\]

The last inequality is Cauchy-Schwarz. For nonnegative sources, u is nonnegative: conditional on the full overlap configuration, the first replica is a zero-field ferromagnet with edge couplings K_e(1+rho_u rho_v), either 0 or 2K_e. Its correlations with the root are nonnegative by the finite positive-weight expansion. Further conditioning/averaging over overlap observations preserves this fact.

The cone (8) is also preserved algebraically by (7). For fixed sectors with positive pi_L,pi_R, let x=u_L/pi_L, y=u_R/pi_R, H_L=v_L/pi_L, H_R=v_R/pi_R, and r=B/A in [0,1]. The new aligned mean is x+r y, and its second moment is H_L+H_R+2rxy. Their difference is

\[
(H_L-x^2)+(H_R-y^2)+(1-r^2)y^2\ge0.
\tag{9}
\]

Summing over delta preserves the cone by Cauchy-Schwarz; zero weights follow by continuity. Thus positivity does not rely on an exponentially expanding source-path polynomial. It does not, however, supply the required quantitative observation-averaged estimate.

## 4. Tree initialization and computation

At a single vertex with source weight w, absent observation gives ell=1, m=0, a=w, b=k=0, h=w^2. Revealing its overlap epsilon gives ell=1/2, m=epsilon, a=w, b=w epsilon, h=w^2, k=w^2 epsilon. More general local overlap channels initialize the same formulas with the actual likelihood and posterior root mean.

Postorder gluing therefore evaluates the observation likelihood and E[M^2|O] on any finite tree with arbitrary source and observation support using O(|V|) arithmetic operations for a fixed output. This is an exact message-passing reformulation, not a claim that averaging over all masks and observations has linear complexity. The bit cost of exact rational arithmetic can also grow with input size.

For a fixed reveal mask, its even information is

\[
\sum_y\frac{(v_+(y)+v_-(y))^2}{\pi_+(y)+\pi_-(y)}-V^2,
\tag{10}
\]

with zero-probability terms omitted. Independent mask probabilities are averaged only after this expression is formed. A uniform general-tree theorem still needs to bound this quadratic-over-linear functional by the original weighted covariance norm and source profiles.

## 5. Why a scalar information induction does not close

Take two isolated vertices with probes M_L=sigma_L and M_R=sigma_R. Each isolated square is constant, so each component has zero even information under every overlap observation. After joining by an edge with tanh coupling t, revealing both endpoint overlaps gives

\[
\operatorname{Var}(\mathbb E[(\sigma_L+\sigma_R)^2\mid\rho_L,\rho_R])
=\frac{4t^2(1-t^2)}{1+t^2}.
\tag{11}
\]

With independent reveal probabilities q_L,q_R, multiply (11) by q_Lq_R. At t=1/2, the full-reveal value is 3/5. Consequently an induction using only the sum of the components' even information fails even on one edge. The odd root/source responses create a new cross term. This is an obstruction to that induction, not a counterexample to the desired tree inequality.

## 6. Verification and remaining estimate

The [checker](../checks/check_tree_source_messages.py) compares normalized recursion, separately coded positive-sector recursion, and direct original two-replica target-mass enumeration. Across eight finite trees it passed 5,952 complete probability-and-five-response comparisons and 5,952 positive-sector comparisons, checking the moment cone at each intermediate merge. It also passed 64 root-independence checks and 243 bridge comparisons for a triangular block joined to a two-vertex block. The [report](../output/tree-source-message-checks.json) hashes both the script and its direct-enumeration helper. The scalar-only induction guard is exact.

This replaces the high-degree source-path representation by closed fixed-dimensional responses, so several source-bearing junctions can be retained without an algebraic state explosion. A depth-uniform averaged bound on (10), compatible with gluing and the original Lambda and source profiles, remains to be proved. Positivity and (8) alone have not been shown sufficient. The critical cubic-lattice model still needs a cycle-sensitive argument and all original continuum-limit obligations remain unresolved.

The identities and cone proof have self-review and separate computational implementations. No independent-agent review, proof-assistant certification, or literature-wide novelty is claimed.
