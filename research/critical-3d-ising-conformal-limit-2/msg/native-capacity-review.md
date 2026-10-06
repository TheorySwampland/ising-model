# Independent review of native occupation and vacancy

Review date: 2026-10-06. Reviewed the complete [native capacity note](native-capacity.md), including the final two-site identity (4a), path obstruction, weighted capacity corollary (11a), power calibration and critical-state passage. The source-weighted parity factorization and response formulas were reconstructed directly. A delegated reviewer independently checked the visit transfer, second-moment constants, denominator conventions, capacity calculation and scaling. No checker or numerical experiment was rerun.

## Verdict

The finite identities and stated conditional reductions pass. The vacancy formula genuinely concerns one native sourced parity component, and gives a lower bound on its occupation from deterministic deletion loss. The exact edge response and degree-six constant are correct. The augmented visit estimates are transferred only as upper bounds, so the second-moment argument retains the missing native first moment. Both additional obstructions and the sparse capacity calculation are valid.

The result does not establish a growing-scale critical response or a positive fourth defect. The hypotheses concerning native mass or deterministic good sites remain substantive extra inputs.

## Source

The original joint law of the ordered endpoints and parity graph is

\[
Q_w^{\mathrm{odd}}(a,b,\eta)
=\frac{w_aw_b}{Z_H^{\mathrm{even}}V_H(w)}
\mathbf1_{\{\partial\eta=a\triangle b\}}
\prod_{e\in\eta}t_e.
\]

This follows by cancellation of the pair correlation between the endpoint distribution and conditional parity normalization. It verifies directly that no new endpoint distribution is introduced in the factorization. A pair with zero correlation contributes no configurations of positive weight. Because $w\ge0$ is nonzero, $V_H(w)\ge\sum_xw_x^2>0$.

When $a=b$, the parity source set is empty but the component of the marked vertex $a$ remains part of the experiment. Distinct endpoints lie in the same component by parity. These facts apply to every occurrence of a marked component below, including isolated vertices and disconnected graphs.

## Vacancy

Fix the full collection of parity components touching a deterministic set $A$, recording both their vertex set $S$ and all internal edges. Every crossing edge is absent and has parity weight one. The remaining graph is exactly the free induced graph $H\setminus S$.

For the sourceless parity law, the fixed component data have even degrees and exterior weight $Z_{H\setminus S}^{\mathrm{even}}$. For the native avoidance event, the two marked source positions are outside $S$. This remains true for coincident marks: a repeated mark inside $S$ would have its marked component meet $A$. Summing the exterior configuration and the original ordered source weights gives

\[
W(s)Z_{H\setminus S}^{\mathrm{even}}
V_{H\setminus S}(w).
\]

Dividing by the original normalization and summing the same fixed component data proves (2). All isolated vertices of $A$ must be included in $S$, as the note specifies. This also ensures the outside configuration cannot generate an additional component touching $A$.

For nonnegative source weights, free-domain correlation monotonicity and restriction of the observable give $0\le V_{H\setminus S}(w)\le V_H(w)$, decreasing as $S$ grows. Hence the deletion loss is nonnegative and increasing, and $S_A\supset A$ proves (3) and (4). The removed-domain variance is not a conditional variance and is not computed by merely truncating the source in the unchanged graph.

The two-site formula (4a) is the exact inclusion-exclusion identity for avoiding $u$, avoiding $v$, and avoiding both, using the same sourceless parity graph for the three terms. The union of its components touching $\{u,v\}$ is exactly $S_u\cup S_v$. Coincident query vertices also give the correct one-site formula.

The four-cycle sign obstruction checks explicitly. With unit source weights at opposite vertices $a,b$,

\[
V_H=2+\frac{4t^2}{1+t^4},\qquad
V_{H\setminus u}=V_{H\setminus v}=2+2t^2,
\qquad V_{H\setminus\{u,v\}}=2.
\]

Thus the empty-parity numerator is $-4t^6/(1+t^4)$. In the full-cycle parity configuration all source vertices are deleted, and the numerator is $V_H$. The even probabilities are $1/(1+t^4)$ and $t^4/(1+t^4)$, giving exactly

\[
q_{uv}=\frac{2t^4}{(1+t^4)V_H}>0.
\]

Directly, only the repeated-source channels with a full even cycle hit both query vertices; the two distinct-source paths each hit just one. Thus the displayed positive average and negative individual integrand are consistent. A pointwise nonnegative mixed-deletion assertion is indeed unavailable.

## Response

In the graph with edge $e$ deleted, put $R=\sigma_u\sigma_v$, so $R^2=1$. Reweighting by $1+tR$ gives

\[
V_H-V_0=\frac{t(A_0-V_0g_0)}{1+tg_0},
\qquad
\operatorname{Cov}_H(M_w^2,R)
=\frac{(1-t^2)(A_0-V_0g_0)}{(1+tg_0)^2}.
\]

Also $G_H(u,v)=(g_0+t)/(1+tg_0)$, so $1-tG_H(u,v)=(1-t^2)/(1+tg_0)$. These identities prove both forms of the exact coefficient in (5).

GKS gives $g_0\ge0$ and the required nonnegative covariance after expanding $M_w^2$ with nonnegative coefficients. Deleting a vertex removes the edge and potentially more positive couplings, while discarding additional nonnegative source contributions. Therefore its variance loss dominates the edge loss, proving the two endpoint bounds in (6).

Writing $d_e=t\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)/[(1-t^2)V_H]$, summing the endpoint inequalities gives

\[
2\sum_{e\subset D}d_e
\le\sum_{u\in D}\deg_D(u)q_u
\le6\sum_{u\in D}q_u.
\]

The constant is consequently $c_\beta=\tanh\beta/[3(1-\tanh^2\beta)]$, exactly as stated. Nonnegative edge weights with incident sums at most one give the claimed refinement. Differentiating the original finite spin measure with respect to a common additive increment of the couplings inside $D$ yields precisely $\mathcal T_D=\partial\log V_H$; no extra factor of $\beta$ occurs with this parameter convention.

## Visit

The native odd component is contained, configuration by configuration, in the sourced current support and hence in that support augmented by an independent sourceless current. The finite one-visit identity and two-visit bound were checked in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition A.3, equations (A.10)–(A.13)](https://arxiv.org/html/1912.07973v4). Smearing their original pair law gives respectively $F_u^2/V_H$ and $2G_H(u,v)F_uF_v/V_H$. Containment transfers these quantities as upper bounds on the native probabilities, exactly as in (8).

Repeated source positions remain marked in the sourceless law; for example, the one-visit formula in that channel is $G_H(a,u)^2$. Coincident query vertices cause only the stated factor-two relaxation. The finite switching and GKS proof of the cited estimate applies to the finite ferromagnetic graph used here; no four-dimensional limit is imported.

The path obstruction to replacing the augmented source profile by native occupations is correct. For unit weights at the two ends of a homogeneous length-$L$ path, $V_H=2(1+t^L)$. The total probability of distinct source marks is $t^L/(1+t^L)$. Their parity graph is the entire path; repeated-source parity graphs are empty and keep only their marked endpoint. Consequently, for distinct interior query vertices, $q_u=q_v=q_{uv}=t^L/(1+t^L)$. The proposed bound with $G_H(u,v)\sqrt{q_uq_v}$ would require $1\le Ct^{|u-v|}$, which fails along longer paths. This is a graph-uniform obstruction with sparse sources, not a counterexample to a separate critical diffuse-source estimate.

## Second moment

Independence of the two native samples gives $\mathbb EX_D=\sum_uq_u^2$ and $\mathbb EX_D^2=\sum_{u,v}q_{uv}^2$, including every diagonal term. Squaring the upper estimate (8) produces precisely the factor $4/V_H^2$. With $K=G_H\circ G_H$ and $r_u=F_u^2$, this yields

\[
\mathbb EX_D^2\le\frac4{V_H^2}r^{\mathsf T}Kr
\le\frac{4\|K\|_{\mathrm{op}}}{V_H^2}\sum_uF_u^4.
\]

The matrix is positive semidefinite by the independent-replica representation, and its entries are nonnegative with $K_{uu}=1$. The second-moment inequality and $(\sum_uq_u)^2\le |D|\sum_uq_u^2$ therefore give (10), including the fourth power $L_D^4$ and the squared factor $|D|^2$.

A positive numerator forces a positive denominator: $q_u>0$ implies $F_u>0$ by (8), and for a nonnegative vector $v$, $v^{\mathsf T}Kv\ge\sum_uv_u^2$. A zero numerator has the zero-bound convention stated in the note. Empty observation sets can likewise be read as giving zero. Every native intersection implies physical union meeting, so the direction $\delta_w\ge\theta_{\mathrm{odd,int}}$ is the one needed for the lower bound. The reverse pairing comparison is not being used backwards.

For weights $h\ge0$ supported on $D$, the same proof uses $X_h=\sum_uh_u\mathbf1_{\{u\in C_1\cap C_2\}}$. Its second moment is bounded by $4v^{\mathsf T}Kv/V_H^2$ with $v_u=h_uF_u^2$, proving (11). Substituting the nonnegative deletion lower bound for $q_u$ only decreases its numerator. Optimizing over nonnegative $h$ is valid; a signed unconstrained optimizer is not justified by this argument.

## Capacity

On a deterministic set $S$, assume $q_u\ge\kappa a$ and $F_u^2/V_H\le Aa$. The numerator in (11) is at least $V_H^2\kappa^4a^4(\sum h)^2$. Entrywise nonnegativity bounds its denominator above by $4V_H^2A^2a^2 h^{\mathsf T}Kh$. Taking the supremum over nonzero nonnegative $h$ proves exactly

\[
\theta_{\mathrm{odd,int}}
\ge\frac{\kappa^4a^2}{4A^2}\operatorname{Cap}_{G^2}(S).
\]

The capacity on the empty set is naturally zero. On a nonempty set, the diagonal gives the upper bound $\operatorname{Cap}_{G^2}(S)\le|S|$, while a bounded row sum gives the reverse comparison by taking $h\equiv1$.

For the proposed regular grid in a cube of side $N$, let its spacing be $\ell\asymp N^{1-2p/3}$. With fixed $1<p<3/2$,

\[
\sup_{u\in S}\sum_{v\in S}G_H(u,v)^2
\le1+C\ell^{-2p}(N/\ell)^{3-2p}
=O(1).
\]

Its cardinality and capacity are therefore both of order $N^{2p}$. Setting $a=N^{-p}$ yields a constant lower bound conditional on the sitewise hypotheses. Rounding the grid changes only constants. An aggregate native mass bound does not itself produce these good-site hypotheses on the selected grid, and the note correctly presents this as a separate conditional alternative.

## Scale

Under (12), $V_N^2\gtrsim N^6\chi_N^2$, whereas $|D_N|^2\sum_{u\in D_N}F_{N,u}^4\lesssim N^9\chi_N^4$. Their ratio is the factor $1/(N^3\chi_N^2)$ in (13). Substituting $L_N\ge c_{\beta_c}\mathcal T_{D_N}$ absorbs its fourth power into a fixed constant. Thus (14) is sufficient exactly as stated.

For $1<p<3/2$, the conditional power orders $\chi_N\asymp N^{3-p}$ and $B_N\lesssim N^{3-2p}$ balance $\chi_N^2$ against $N^3B_N$. At $p=3/2$, the same estimate loses a logarithm; above this threshold, bounded $B_N$ does not restore a constant lower bound from $L_N$ merely of order $\chi_N$. The lattice diagonal is included throughout.

Expanding $M_w^2$ and applying the four-spin Lebowitz inequality gives $\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)\le2F_uF_v$. There are at most $3|D_N|$ internal edges. The hypotheses (12) hence give $\mathcal T_{D_N}\lesssim\chi_N$, so the proposed lower bound asks for a fixed fraction of this available upper scale. Smooth fourth-moment convergence does not itself identify the covariance involving a neighboring microscopic spin pair. No such inference is made in the note.

## Critical passage

Every identity used for the lower bound holds in a genuine finite outer free box. At fixed $N$, the source and $D_N$ are finite. Their spin moments, source profile and matrix norm pass through free exhaustion. A deterministic finite vertex deletion has its own free induced-graph exhaustion, so its variance also converges. Each edge covariance in the finite sum defining $\mathcal T_{D_N}$ is a local spin-moment combination and has the same passage.

Consequently an estimate uniform in the stated outer volumes passes to the specified critical infinite free state by its spin moments. Actual native occupation and intersection probabilities can alternatively use the finite-source current limits and cylinder-escape argument already reviewed in [the pairing note](native-pairing-review.md). None of this interchanges source scale and outer volume or substitutes the observation cube for the true outer graph. The note does not silently promote the finite random-vacancy identity to an infinite random-deletion formula without a separate passage.

## Provenance

The relevant inherited records were checked without rerunning their calculations. In particular, [source-cluster-collision.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md) uses a sourced-plus-sourceless component and the identity $\mathbb E_Q\ell(C)=\delta$. Its visit and weighted collision estimates are the augmented upper inputs now reused explicitly. Its deletion formula is not (2): the new formula concerns avoidance by one native sourced parity component, with the expectation taken over the components touching a deterministic set in one sourceless parity graph.

The related [source-cluster capacity note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-capacity-and-deletion.md) likewise works with augmented clusters. Targeted inspection of these records and the inherited parity/deletion material did not find the native vacancy formula stated verbatim. This is a provenance distinction within the inspected work, not a literature-wide originality certification. The current note correctly retains the known augmented estimates as inputs and supplies a complete finite proof of its native identity.
