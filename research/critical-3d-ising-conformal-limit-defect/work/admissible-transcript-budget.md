# Admissible transcript budget

Research date: 2026-10-08. In sufficiently large free boxes of the three-dimensional critical model, a complete admissible transcript certifying a plus-colored connection across distance \(R\) has exponentially small probability, even after division by the true source-connection probability. Its conditional min-entropy is at least linear in \(R\), up to a logarithmic term. With four independently weighted source profiles, a subexponential weighted number of complete records contributes a vanishing fraction of the actual positive four-point deficit.

This is a bound on actual source-conditioned record masses and their signed cumulant contributions. It does not bound an implicit aggregation of exponentially many histories, a common-normalizer calculation retaining all histories, or every adaptive algorithm. It gives no positive critical-scale fourth-deficit lower bound.

## Finite joint law

Let \(\Lambda\) be a finite induced subgraph of the cubic lattice, with free boundary, zero field, and coupling \(\beta\in(0,\infty)\) on every edge. Use the original two-replica joint-color law \(\mathbb P_\Lambda\). Its allocation variable is \(\eta_v=\mathbf1_{\{\sigma_v=\widetilde\sigma_v\}}\), and its plus and minus FK configurations are \(\omega^+,\omega^-\). Write

\[
A_{xy}=\{\eta_x=\eta_y=1,\ x\leftrightarrow y
\text{ in }\omega^+\},\qquad
q_{xy}=\mathbb P_\Lambda(A_{xy})=\frac{G_\Lambda(x,y)}2.
\tag{1}
\]

Set

\[
\epsilon_\beta=(1+e^{12\beta})^{-1},\qquad
a_\beta=1-\epsilon_\beta,\qquad
p_\beta=1-e^{-4\beta},\qquad
r_\beta=a_\beta p_\beta<1,\qquad
k_\beta=-\log r_\beta>0.
\tag{2}
\]

Every full one-site conditional allocation probability lies in \([\epsilon_\beta,1-\epsilon_\beta]\). Indeed the allocation weight is \(Z_{G[A],2\beta}Z_{G[A^c],2\beta}\). Adding a site to either color contributes \(2\mathbb E\cosh(2\beta\sum_{u\sim v}\sigma_u)\), between \(2\) and \(2e^{12\beta}\). The quotient of the two insertion factors gives the claimed interval. Consequently any prescribed allocation cylinder on \(n\) vertices has probability at most \(a_\beta^n\), by successive conditional averaging.

Given the allocation, plus FK is the free \(q=2\) random-cluster model at Ising coupling \(2\beta\) on the plus induced graph. A present edge's conditional opening probability is either \(p_\beta\) or \(p_\beta/[p_\beta+2(1-p_\beta)]\), and is therefore at most \(p_\beta\). Hence, for any specified set \(O\) of edges,

\[
\mathbb P_\Lambda(\omega_e^+=1\text{ for all }e\in O\mid\eta)
\le p_\beta^{|O|}.
\tag{3}
\]

The probability is zero if an edge of \(O\) has an endpoint outside the plus allocation.

## Complete admissible record

Fix marked source sites \(x\ne y\) with \(q_{xy}>0\). A deterministic finite exploration may query an unrevealed allocation bit, or a plus-FK edge after both endpoint allocations have already been queried. Every next query and every stopping decision depend only on the fixed marks, any other fixed parameters, and the previous answers. Assume it decides \(A_{xy}\), and on success returns its complete query record \(h\).

These are the history restrictions in the primary [Alcalde López–Heeney–Lis, Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1). For a fixed deterministic policy, each realized record event \(\{T_{xy}=h\}\) is exactly a cylinder specifying the listed answers: adaptively chosen query locations impose no extra condition on unqueried variables.

A **successful certificate** here means

\[
\{T_{xy}=h\}\subset A_{xy}
\quad\text{under the original law }\mathbb P_\Lambda.
\tag{4}
\]

It is not enough that an algorithm is run under an already source-conditioned law and merely assumes the connection exists. The cylinder itself must certify it.

Every such record contains a queried open path from \(x\) to \(y\). Otherwise close every unqueried plus edge, keeping all queried answers. This is a positive-probability completion of a consistent record, since all couplings are finite, and it has no plus connection between the sources. That would contradict (4). Since every queried open edge has known plus endpoints, if \(n(h)\) is the number of revealed allocation vertices and \(m(h)\) the number of revealed open plus edges, then

\[
n(h)\ge d_1(x,y)+1,\qquad
m(h)\ge d_1(x,y),\qquad
d_1(x,y)=\|x-y\|_1.
\tag{5}
\]

No path count is used. For this one fixed record, first ignore its closed-edge answers, condition on the full allocation, and apply (3). Then bound its allocation cylinder under the original allocation marginal. This gives

\[
\boxed{
\mathbb P_\Lambda(T_{xy}=h)
\le a_\beta^{n(h)}p_\beta^{m(h)}
\le a_\beta r_\beta^{\,d_1(x,y)}.
}
\tag{6}
\]

In particular, no finite-energy claim after FK-edge conditioning is needed to multiply these factors.

## Exact source normalization and information

For a successful record, (4) gives the exact identity

\[
\mathbb P_\Lambda(T_{xy}=h\mid A_{xy})
=\frac{\mathbb P_\Lambda(T_{xy}=h)}{q_{xy}}
\le\frac{a_\beta r_\beta^{\,d_1(x,y)}}{q_{xy}}.
\tag{7}
\]

Thus any selected family of at most \(N\) complete successful records satisfies

\[
\mathbb P_\Lambda(T_{xy}\text{ belongs to that family}\mid A_{xy})
\le\frac{N a_\beta r_\beta^{\,d_1(x,y)}}{q_{xy}}.
\tag{8}
\]

The Shannon entropy, with natural logarithms, obeys the corresponding min-entropy lower bound

\[
H_\Lambda(T_{xy}\mid A_{xy})
\ge k_\beta d_1(x,y)-\log a_\beta+\log q_{xy}.
\tag{9}
\]

The right side may be replaced by its maximum with zero. There is also an exact information identity. Write \(D_{\rm KL}\) for relative entropy and average over successful records:

\[
\begin{aligned}
\mathbb E_\Lambda\!\left[
D_{\rm KL}\bigl(\mathbb P_\Lambda(\,\cdot\mid T_{xy})
\,\Vert\,\mathbb P_\Lambda\bigr)\mid A_{xy}\right]
&=H_\Lambda(T_{xy}\mid A_{xy})-\log q_{xy},\\
D_{\rm KL}\bigl(\mathbb P_\Lambda(\,\cdot\mid A_{xy})
\,\Vert\,\mathbb P_\Lambda\bigr)
&=-\log q_{xy}.
\end{aligned}
\tag{10}
\]

For a positive-probability record cylinder, its first divergence is simply \(-\log\mathbb P_\Lambda(T_{xy}=h)\), proving (10). The extra information carried by the complete route is retained explicitly; it is not identified with the cost of conditioning only on connection.

## Four independent source profiles

Let \(w_i\ge0\) be nonzero finitely supported weights, with total masses \(W_i=\sum_xw_i(x)\). Define

\[
M_i=\sum_xw_i(x)\sigma_x,\quad
C_{ij}=\mathbb E_\Lambda(M_iM_j),\quad
q_{ij}=\frac{C_{ij}}{2W_iW_j}
=\frac{\mathbb E_\Lambda Q_{ij}^{\pm}}{W_iW_j}.
\tag{11}
\]

Here \(Q_{ij}^{\pm}=\sum_{x,y}w_i(x)w_j(y)A_{xy}^{\pm}\), where \(A_{xy}^+=\mathbf1_{A_{xy}}\), and \(A_{xy}^-\) is the analogous minus-color connection indicator.

Assume \(q_{12}q_{34}>0\), and \(d_1(x,y)\ge R\ge1\) on the first two source supports. Draw all four marked endpoints \(\mathbf x=(x_1,x_2,x_3,x_4)\) independently of the joint configuration with probabilities

\[
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\]

In this augmented law, put \(A=A_{x_1x_2}\) and \(B=\{A_{x_3x_4}^-=1\}\). Their probabilities are \(q_{12}\) and \(q_{34}\). Condition on \(A\), and denote the resulting source law by \(\mathbb P^{12,+}\). Its success normalizer is exactly \(q_{12}\), and its physical marginal is the original joint law tilted by \(Q_{12}^+/\mathbb E_\Lambda Q_{12}^+\). The exploration policy may depend on all four fixed marks, while certifying the first-pair event. For its complete successful transcript \(T_{\mathbf x}\),

\[
\mathbb P^{12,+}(\mathbf x,T_{\mathbf x}=h)
=\frac{\pi_{\mathbf x}\mathbb P_\Lambda(T_{\mathbf x}=h)}{q_{12}}.
\tag{12}
\]

The first marked pair has marginal \(w_1(x_1)w_2(x_2)G_\Lambda(x_1,x_2)/C_{12}\); the other two marks retain their independent original weight probabilities. In particular, the source normalization has not been replaced by an unweighted counting measure.

For any selected family \(\mathcal K\) of complete marked records, let \(\mathcal K_{\mathbf x}\) be its records at tuple \(\mathbf x\). Retain their exact prior mark weights by defining

\[
\mathcal N_\pi(\mathcal K)
=\sum_{\mathbf x}\pi_{\mathbf x}|\mathcal K_{\mathbf x}|,
\qquad b_R=a_\beta r_\beta^R.
\]

Summing (6) gives

\[
\boxed{\mathbb P^{12,+}(\mathcal K)
\le\frac{\mathcal N_\pi(\mathcal K)b_R}{q_{12}}.}
\tag{13}
\]

The weighted enumeration budget is at most the raw number of marked records. If at most \(N\) records are selected for every tuple, it is at most \(N\), because \(\sum_{\mathbf x}\pi_{\mathbf x}=1\). There is no additional factor for the number of source tuples.

To track the original fourth deficit, put

\[
y_{\mathbf x,h}
=\mathbb P_\Lambda(A_{x_3x_4}^-=1\mid T_{\mathbf x}=h)\in[0,1].
\]

Since every successful cylinder implies \(A_{x_1x_2}\), the same \(y_{\mathbf x,h}\) is the partner-event probability conditional on the marks and record under \(\mathbb P^{12,+}\). Independent summation of all four marks gives
\(\mathbb P(A\cap B)=\mathbb E_\Lambda(Q_{12}^+Q_{34}^-)/\prod_i W_i\).
The exact joint-color identity is therefore

\[
\boxed{
\delta_\Lambda
:=
\frac{-\kappa_\Lambda(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=\sum_{\mathbf x,h}
\mathbb P^{12,+}(\mathbf x,h)
\left(1-\frac{y_{\mathbf x,h}}{q_{34}}\right).
}
\tag{14}
\]

The individual terms may have either sign. No conditional negative-association assertion after the source tilt is used.

For the actual signed contribution \(D_\Lambda(\mathcal K)\) obtained by restricting the sum in (14) to the selected records, \(0\le y_{\mathbf x,h}\le1\) implies

\[
\boxed{
|D_\Lambda(\mathcal K)|
\le\frac{\mathbb P^{12,+}(\mathcal K)}{q_{34}}
\le\frac{\mathcal N_\pi(\mathcal K)a_\beta r_\beta^R}{q_{12}q_{34}}.
}
\tag{15}
\]

All four source sums and both original pair normalizers remain in this estimate. It bounds a portion of the exact deficit, rather than a separate tree-isolation lower certificate.

## Random policy

An external random seed is allowed provided it is independent of the joint configuration and the marked source tuple. Condition on that seed first; for almost every seed value the policy is deterministic and the preceding proof applies with exactly the same constants and source normalizers. A selected family may depend on the seed.

Integrating (13) and (15) over the seed proves the same bounds with the averaged budget \(\mathbb E_{\rm seed}\mathcal N_\pi(\mathcal K_{\rm seed})\). In particular, a uniform bound of \(N\) records per marked tuple and seed gives averaged budget at most \(N\). Equation (9) applies to the entropy of the discrete query record conditional on the seed, and then can be averaged over it. No atomic probability or discrete entropy is assigned to a continuously distributed seed itself. The signed sum (14) is likewise integrated over that seed.

## Actual critical-scale bound

Now set \(\beta=\beta_c\). Suppose all four source supports lie in a region of diameter at most \(C_0R\) in the maximum norm, while the first pair remains separated by at least \(\rho R\) in the \(\ell^1\) metric, for a fixed \(\rho>0\). Fixed nonnegative smooth profiles with separated first-pair supports, sampled at mesh proportional to \(R^{-1}\), have this form. The original scale \(R\) and profiles are retained: apply the finite separation estimates with \(\rho R\), so their exponential factor becomes \(e^{-\rho k_{\beta_c}R}\), while the polynomial correlation bounds below still use the original \(R\).

The all-direction critical bound

\[
G_c(x,y)\ge\frac{c}{(1+\|x-y\|_\infty)^2}
\tag{16}
\]

is the three-dimensional case of the Simon–Lieb/MMS lower bound recorded in [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2), which was inspected directly. Therefore, in the prescribed critical free state, both normalized pair means satisfy \(q_{12},q_{34}\ge c_0R^{-2}\), uniformly over the nonnegative weight magnitudes.

To use this in finite volume, first fix \(R\), its finite source supports, and its weights. Free-box correlations increase to their critical values. A sufficiently large box then has \(G_\Lambda(x,y)\ge G_c(x,y)/2\) simultaneously for all pairs drawn from the union of the four source supports. The same bound holds in every larger free box. Thus \(q_{12},q_{34}\ge c_1R^{-2}\) uniformly in that tail of the exhaustion.

Let \(N=\mathcal N_\pi(\mathcal K)\), or its seed average for a randomized policy. Consequently (7)–(9), (13), and (15) yield

\[
\begin{aligned}
\max_h\mathbb P_\Lambda(T_{xy}=h\mid A_{xy})
&\le C R^2 e^{-\rho k_{\beta_c}R},\\
H_\Lambda(T_{xy}\mid A_{xy})
&\ge \rho k_{\beta_c}R-2\log R-C,\\
\mathbb P^{12,+}(\mathcal K)
&\le C N R^2 e^{-\rho k_{\beta_c}R},\\
|D_\Lambda(\mathcal K)|
&\le C N R^4 e^{-\rho k_{\beta_c}R}.
\end{aligned}
\tag{17}
\]

The first two lines are for each fixed first source pair and any other fixed policy parameters, with the policy seed conditioned as above when present. The last two retain the four-profile weighting. In particular, \(N_R=e^{o(R)}\) implies a vanishing selected signed contribution. Capturing a contribution of absolute value at least a fixed \(\theta>0\) requires the weighted budget \(N\) to be at least \(c_\theta R^{-4}e^{\rho k_{\beta_c}R}\). A uniform per-tuple cardinality bound must then be at least as large; this does not require every tuple to retain that many records.

Equations (10) and (16) also show the distinction between the two information quantities: connection-only conditioning has divergence at most \(2\log R+C\), whereas the average divergence after a complete successful record is at least \(\rho k_{\beta_c}R-\log a_{\beta_c}\).

## Fraction of the actual deficit

The accepted [source-star inequality](current-localization.md) gives
\(-U_4(x_1,x_2,x_3,x_4)\ge
2G(x_1,x_2)G(x_1,x_3)G(x_1,x_4)\), including marked coincidences. Put

\[
\mathcal U_\Lambda=-\kappa_\Lambda(M_1,M_2,M_3,M_4),\qquad
\bar c_\Lambda=\frac{\mathcal U_\Lambda}{2\prod_i W_i}.
\]

Separate summation of all four source coordinates, followed by the same finite-box lower bounds just stated, yields \(\bar c_\Lambda\ge c_2R^{-6}>0\). The exact normalization and (15) therefore give

\[
\boxed{
\delta_\Lambda=\frac{\bar c_\Lambda}{4q_{12}q_{34}},
\qquad
\frac{|D_\Lambda(\mathcal K)|}{\delta_\Lambda}
\le\frac{4\mathcal N_\pi(\mathcal K)a_{\beta_c}r_{\beta_c}^{\rho R}}
{\bar c_\Lambda}
\le C N R^6e^{-\rho k_{\beta_c}R}.
}
\tag{18}
\]

For a randomized policy, use its averaged budget as above. Both original pair normalizers cancel exactly before the critical source-star lower bound is used.

Thus subexponential weighted record families capture a vanishing fraction of the actual positive deficit, even if that complete deficit itself tends to zero. Capturing a fixed fraction \(\theta>0\) requires

\[
N\ge c_\theta R^{-6}e^{\rho k_{\beta_c}R}.
\tag{19}
\]

This is a necessary enumeration budget for the specified exact signed contribution, not a lower bound on the complete deficit or on every representation of it.

No infinite-volume transcript enumeration or nonlocal FK convergence is assumed. The bounds hold uniformly in sufficiently large finite boxes at each fixed \(R\), and therefore bound the limsup of any selected finite-volume contributions. The complete deficit itself passes through its finite spin-polynomial expression. The mesh limit is taken only afterward.

## Conditional law and scope

A legal but noncertifying prefix under \(\mathbb P_\Lambda\) still has the extra condition \(A_{xy}\) under the source-conditioned law. The primary admissible-history theorem does not automatically apply to that extra-conditioned residual law. Once the complete record cylinder itself implies \(A_{xy}\), the extra source conditioning is redundant and the admissible-history conditional law is the correct one. Forgetting the record and keeping only success may again destroy association, as shown in [the source-conditioned square calculation](../msg/source-conditioned-color-obstruction.md).

The new restriction concerns exact complete-record masses, with the original source normalizers, and their actual contributions to (14). It neither gives an exponential lower bound on an average completion-likelihood penalty nor prevents a useful method from summing exponentially many histories implicitly. It does not bound common-normalizer ensembles or rule out a quantitative geometric estimate that survives aggregation. The missing critical encounter or contraction estimate remains unresolved.

The [sparse-defect cluster sum](sparse-defect-cluster-sum.md), using the [boundary-normalized cluster law](colored-cluster-domain-control.md), implicitly sums all complete cluster domains with ambient induced defect \(b+c\le(|S|-1)/4096\). [Critical nonpercolation and source-law convergence](colored-cluster-nonpercolation.md) remove outer-boundary and infinite-cluster residuals after fixed-source exhaustion. These whole-cluster bounds retain the original \(\pi_{\mathbf x},q_{12},q_{34}\) and signed-score form \(1-y/q_{34}\) from (14), with \(y\) conditioned on the complete cluster. They do not enumerate complete records or give a positive macroscopic deficit lower bound.

The [source-cluster exploration theorem](source-cluster-exploration-drift.md) aggregates nonnegative legal-query drift in the original source law and constructs \(0\le\mathcal H\le1\) with \(\delta/2\le\mathbb E^{12,+}\mathcal H/q_{34}\le\delta\), retaining \(\pi_{\mathbf x},q_{12},q_{34}\). Its selected positive certificates differ from the signed sector contributions in (14). The construction does not enumerate complete records or assume FKG after the source tilt. The needed lower bound on the average of \(d_t/\alpha_t\) under the stated query law remains unproved.

## Source and review

The [complete source](../msg/admissible-transcript-mass.md), equations (1)–(19), records this proof and its original-source scope. The research lead also read and reconstructed that complete source and its independent review. This canonical transfer preserves all nineteen equations and their full proofs without a new mathematical claim.

The coordinating contributor checked the proposed exact source normalization, suggested marking all four endpoints and retaining their weighted enumeration budget, and supplied the relative-deficit extension (18)–(19) using the accepted source-star lower bound. The coordinator also requested explicit distinctions between a legal prefix and a certified successful cylinder, fixed and independent random policies, and finite-volume transcript bounds versus an infinite-volume enumeration. These are contributor checks.

The completed [nonauthor actual-file review](../msg/admissible-transcript-mass-review.md) independently reconstructed all nineteen equations, including the final \(\rho R\) geometry, exact marked-source normalization, signed contribution and relative-deficit bounds, random-seed convention, and order of limits. The complete result passed without a mathematical correction.

The same independent reviewer subsequently passed the [complete canonical transfer and exact pointer audit](../msg/admissible-transcript-mass-review.md#canonical-transfer), confirming preservation of every proof and the single scope paragraph in [opposite-color-cutset-control.md](opposite-color-cutset-control.md).
