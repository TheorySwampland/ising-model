# Batch143: exact root bias of the original current-component law

**Unit Ising 3.3.2. Original target OPEN.**
The complete RRT1--9 main received independent nonauthor PASS; the complete ARM1--5 companion received conditional PASS on its explicit RRT/critical-divergence premises. Both reports were actually read and accepted by root at2026-10-13 10:45:16 UTC, with zero required corrections. The companion review is not a second RRT vote. Complete forming scrutiny was separately accepted at2026-10-13 10:00:21 UTC with zero independent votes.

## Exact original-law advance

This batch identifies the root weight that must accompany a change of root in the complete-component marginal of the original endpoint mixture
\[
 Q=\chi^{-1}\sum_y g_\beta(y)P_\beta^{\varnothing,0\triangle y},
 \qquad0<\beta<\beta_c.
\]
For a finite connected induced set S, let A_S(u,v) be the internal two-current weight with sources empty and u triangle v and with the entire positive-count union connecting S. Define r_S(u)=sum_v A_S(u,v). These are connected source partitions, not ordinary spin-susceptibility rows.

Exact source cancellation and cut factorization give
\[
 \boxed{Q(C_0=S)=\alpha(S)r_S(0)/\chi,}
\]
where alpha(S)>0 is a translation-invariant cut-zero partition factor defined through the actual two-vacuum law. That auxiliary definition does not reweight Q.

Consequently, selecting a vertex uniformly in S and translating it to the origin changes the component law by the density
\[
 \boxed{\frac{\sum_{u\in S}r_S(u)}{|S|r_S(0)}.}
\]
Uniform rerooting is not measure-preserving. On a genuine induced tree the exact ratio A_S(u,v)/A_S(u,u) is the product of coth(beta) along its unique path, so even a three-vertex path has different endpoint and middle root weights.

There is an exact preserving construction: choose the new root p with probability r_S(p)/sum_u r_S(u), then translate S to S-p. The detailed balance product is
\[
 Q(S)\frac{r_S(p)}{\sum_u r_S(u)}
 =\frac{\alpha(S)r_S(0)r_S(p)}{\chi\sum_u r_S(u)}.
\]
The reversed move has this same value. This is a reversible kernel on the component-set marginal; it makes no coupling claim for the full colored current records.

## Why this does not control the maximum internal row

The old occupation identity and induced GKS already give
\[
 E_Q a_S(0)\le B:=\sum_v g_\beta(v)^2,
 \qquad a_S(p)=\sum_{v\in S}G_S(p,v).
\]
The new stationarity identity transfers this budget to
\[
 E_Q\left[\frac{\sum_p r_S(p)a_S(p)}{\sum_p r_S(p)}\right]\le B.
\]
The expression is a source-weighted mean. The maximum kappa_S=max_p a_S(p) required by the GBN142 diagnostic is different.

The conditional companion supplies an actual induced-graph obstruction to a uniform pointwise comparison. Attach two outward straight arms of length L to opposite faces of a fixed finite core. At fixed beta and core, the source-root weight concentrates a geometrically distributed distance from the two outer tips. Exact spin bridge factorization gives
\[
 \boxed{\quad
 \frac{\sum_p r_{S_L}(p)a_{S_L}(p)}{\sum_p r_{S_L}(p)}
 \longrightarrow
 \frac{1+q+q^2}{1-q^2},\qquad q=\tanh\beta.
 \quad}
\]
The limiting value is independent of the core. The maximum remains at least the core's maximum row. Using already paid critical susceptibility divergence, finite-box approximation and finite-graph continuity, one can choose a large core, then a slightly subcritical beta, then a sufficiently long finite pair of arms so that the weighted-mean/max-row ratio is arbitrarily small.

Every resulting finite induced set has positive probability under its actual original Q. Thus no positive deterministic comparison constant can be uniform over these subcritical parameters and supported sets. Their probabilities may be very small: the construction does not disprove an annealed estimate such as E_Q kappa<=constant B, and does not produce a tail estimate at the original critical schedule.

## Proof, reading and unresolved original goal

The [RRT1--9 proof](../work/original-component-root-bias-and-rerooting.md) retains all source/cut factors, the repeated root, singleton, colored-count multiplicities, and fixed-subcritical passages. The [ARM1--5 companion](../work/source-root-mean-and-pendant-arm-obstruction.md) gives the complete ordered matrix sum, geometric root law, genuine Ising bridge covariance, exact limiting constant and the sequential order of choices.

The [complete review and actual reception record](../work/review-original-component-root-bias-and-rerooting.md) distinguishes the main review from the companion's conditional review and from forming contributions. The [source index](../input/batch143-source-index.json) records exact objects and reading depths. Both raw author objects were saved before review/adoption at485766aeae9e747ea9a197efdbd9cb5ca80c4a0f; that historical checkpoint remains unchanged.

The finite current algebra and its old source-factorization ancestry retain their credit. This new combination addresses the exact complete-component root law and the missing weighted-mean/max-row comparison; it makes no exhaustive priority claim across all files or units. All identities are analytic, with no mathematical programs, simulations, numerical probes, graph/current enumeration, CAS or formal checkers.

The original-Q joint lower estimate for induced-S correlations, true-D potentials and complete restoration remains unpaid. Neither this result nor GBN142 supplies a magnetic contradiction, positive Binder amplitude, fixed pure-power unique full-real-mesh non-Gaussian field, or full OS/Mobius hierarchy. Other13 units remain equal and read-only.
