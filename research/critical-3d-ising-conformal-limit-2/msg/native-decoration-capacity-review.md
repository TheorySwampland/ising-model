# Independent review of conditional decoration and native capacity

Date: 2026-10-06. Reviewed [native-decoration-capacity.md](native-decoration-capacity.md) in full, including the subsequently added direct quantile argument (9a)–(9c). This reviewer did not participate in deriving the conditional decoration proof, used no additional reviewer, and independently reconstructed its conditional measures, switching identities, inequalities and limiting application. No numerical experiment or finite enumeration is used as proof.

**Verdict:** the finite propositions, coefficient-one convolution, capacity lower bound and conditional critical quantile corollary pass this review. The critical corollary retains its stated two-sided power-law hypothesis and is for sufficiently large source scale \(N\). The inherited localization theorem is a separate input; this review checks its application here rather than claiming a new proof of its external inputs. No positive native intersection probability, susceptibility-scale mass, or target conformal limit follows from this audit.

## Conditional experiment

For a positive-probability complete record \(r=(a,b,S,\xi)\), every first-current edge crossing from \(S\) to its complement has even parity. The odd graph inside \(S\) is fully specified, while its exterior parity graph is unrestricted and even. Summing that exterior parity graph and then its multiplicities gives precisely the sourceless full-current law on \(D=H\setminus S\), with its own normalizer \(Z_{\rm cur}(D)\).

The boundary multiplicities remain independent counts conditioned to be even. Their zero probabilities are \(\operatorname{sech}K_e\). They are independent of the exterior first current. Conditioning on a record determined solely by the first current and its source marks does not change the independent sourceless second current on \(H\).

The prescribed connected odd graph already joins all vertices of \(S\), so unrecorded even multiplicities internal to \(S\) do not affect whether an exterior component attaches to the mark. This remains true for a singleton record, where the marked vertex supplies the connected set. Repeated endpoints remain marks even when their parity boundary is empty.

## Avoidance decomposition and comparison

For \(T\subseteq D\), let \(K\) be the union of all components touching \(T\) in the exterior mixed support. If the marked augmented component avoids \(T\), then every edge from \(K\) to \(S\), and every edge from \(K\) to \(D\setminus K\), has zero count in both relevant currents.

Consequently both currents restricted to \(K\) are sourceless. Their internal weight is exactly \(W_T(K)\): every union component inside \(K\) must touch \(T\), including isolated queried vertices. The exterior normalizers are \(Z_{\rm cur}(D\setminus K)\) for the first current and \(Z_{\rm cur}(H\setminus K)\) for the second. The independently normalized first-current crossing counts contribute the additional product of \(\operatorname{sech}K_e\) on \(K\)-to-\(S\) edges. This reconstructs (4), including all normalization factors. Conversely, every configuration counted by one of these terms has the indicated \(T\)-component union and avoids \(S\), so the decomposition neither omits nor double-counts configurations.

The full-graph sourceless double-current comparison has two identical exterior normalizer ratios and no separately conditioned crossing factor, giving (5). Both sums include \(K=T\) and \(K=D\), as the final \(\subseteq\) notation makes explicit.

The even-partition insertion ratio increases when its induced vertex domain grows: its incident-edge expansion has nonnegative coefficients, and GKS increases each old even correlation. Applying vertex log-supermodularity to \(D\) and \(H\setminus K\) gives

\[
Z_{\rm ev}(H)Z_{\rm ev}(D\setminus K)
\ge Z_{\rm ev}(D)Z_{\rm ev}(H\setminus K).
\]

This is exactly the direction required in (6). When the current normalizers are expanded, \(r_D(K)\) supplies one \(\operatorname{sech}\) factor for every edge in \(D\) incident to \(K\), including internal edges only once. The boundary product supplies precisely the missing \(K\)-to-\(S\) factors. Together these are all full-graph edges incident to \(K\), proving (7).

Thus the conditional avoidance probability is at least the full-double-current avoidance probability. Taking complements yields the stated upper hitting comparison. This is a comparison for each query set, not a coupling or domination claim for arbitrary increasing events.

## Convolution and quantile

The two switching inputs used in (8) have the required normalizations:

* A sourced-plus-sourceless marked component, after the original source-pair average, visits \(u\) with probability \(F_u^2/V\).
* A sourceless double current connects \(u\) and \(v\) with probability \(G_H(u,v)^2\).

Both include coincident labels through reflexive connectivity. Applying (3) with query \(\{u\}\), taking the union bound over the vertices of the fixed \(S\), and then averaging the complete native record gives (8) with coefficient one. Summing the convolution and using \(w^{\mathsf T}F=V\) proves both inequalities in (9).

For the quantile addition, the observation set \(I\) is deterministic. The conditional comparison gives

\[
\mathbb E[Z\mid r]\le Y(C),\qquad Z=|\mathcal A\cap I|.
\]

On \(Y\le a\), its contribution to \(\mathbb EZ\) is at most \(a\). On \(Y>a\), Cauchy–Schwarz bounds it by \(\sqrt{R\,\mathbb P(Y>a)}\). Thus (9a) is valid for the explicitly stipulated \(0\le a<T\). Taking \(a=T/2\) and using \(Y\le B_I^*|C|\) gives the strict size-threshold event as written. The augmented two-visit upper bound, including its diagonal terms, gives (9b). This argument uses conditional first-moment control and an actual second moment of the augmented occupation; it does not multiply separately averaged native and decoration masses.

For the critical application, \(I=\Lambda_N\) contains the source and remains fixed while the outer box grows. The source norm and the assumed power-law lower bound give \(V_\infty\asymp N^{6-p}\) and \(\|w_N\|_2^2\asymp N^3\), for sufficiently large \(N\). The inherited uniform free-box variance capture supplies a fixed \(L_0\) and

\[
V_H\ge cN^{6-p}\qquad(H\supseteq\Lambda_{L_0N}).
\]

The infinite-state upper envelope bounds every finite free correlation. Summation over the fixed source and observation cubes therefore gives

\[
\sup_uF_{H,u}\le CN^{3-p},\qquad
\sum_{u,v\in I}G_H(u,v)\le CN^{6-p},
\]

\[
B_I^*\le
\begin{cases}
CN^{3-2p},&p<3/2,\\
C\log(2+N),&p=3/2,
\end{cases}
\qquad R\le CN^{6-2p}.
\]

The supremum in \(B_I^*\) can run over the whole outer graph: points far from \(I\) only decrease the power-kernel sum. Cauchy–Schwarz on the source support gives \(T\ge cN^{3-p}\). Hence the probability constant in (9a) is uniform over the outer box and source scale. The large localization factor \(L\) can then be chosen after that probability constant; there is no circular dependence on \(L\).

The inherited comparison controls the complete marked native record, not only a finite collection of occupations. Applying it to the event

\[
C\subseteq\Lambda_{LN},\qquad |C|>c_1m_N
\]

transfers the free-box probability with loss at most \(\eta/2\), proving (9c). The inherited open-cube convention agrees with the closed \(\Lambda_{LN}\) convention here by taking its integer radius to be \(LN+1\). Its uniform error bound remains valid. No source-scale/outer-volume interchange is used. The power-calibrated claim is appropriately restricted to sufficiently large \(N\), avoiding a potentially zero sampled source at a small scale.

## Mixed-domain switching and capacity

For (12), hold the total current fixed and distinguish its links. A switching path must lie in the common edge domain \(D\). Toggling its colors changes the first and second source boundaries from empty to \(u\triangle x\), preserving the total-current weight and leaving every edge outside \(D\) in the second color.

On the switched side, the first current itself has the two sources \(u,x\) and is supported on \(D\), so the required connection inside \(D\) is automatic. This proves (12) and therefore the kernel \(G_D(u,x)G_H(u,x)\) in (11). It would not prove the same assertion for unrestricted paths allowed to leave \(D\); the note correctly retains that restriction. When \(u=x\), reflexive connectivity and the empty boundary give the same identity directly.

The component \(K_u\) depends only on the exterior first current and the full second current. The first-current crossing counts are independent of it. Thus opening any crossing edge from \(K_u\) to \(S\) gives a genuine attachment, and multiplying the independent zero probabilities proves (13).

The selected boundary edges indexed by distinct exterior vertices are distinct, even when their inside endpoints coincide. Their indicators are therefore independent Bernoulli variables, independent of \(K_u\). For fixed nonnegative weights \(h\), chosen from the conditional record and not from the random exterior sample,

\[
\mathbb EY=p_0\sum_xh_x\mathsf K(u,x).
\]

If \(x,y\in K_u\), they are connected inside \(D\); the same mixed-domain identity bounds the joint event by \(\mathsf K(x,y)\). Keeping the Bernoulli diagonal separately gives

\[
\mathbb EY^2
\le p_0\sum_xh_x^2\mathsf K(u,x)
 +p_0^2\sum_{x\ne y}h_xh_y\mathsf K(x,y)
\le p_0h^{\mathsf T}\mathsf Kh.
\]

The last inequality uses \(\mathsf K(u,x)\le1\), \(\mathsf K(x,x)=1\), \(p_0\le1\), and nonnegativity. Applying the second-moment inequality and then optimizing over these deterministic nonnegative weights proves (14). Positive semidefiniteness follows separately from the Schur product theorem but is not needed for this proof.

## Degenerate case and scope

Empty queries and queries meeting \(S\) have the stated trivial probabilities. Empty boundary \(B\) leaves only the zero weight in (14), with the stipulated zero quotient. Nonzero nonnegative \(h\) has positive denominator because the kernel has diagonal one and nonnegative entries. If \(u\in S\), attachment is already certain. If \(T=0\) in the quantile notation, its lower bound is read as zero; for \(T>0\), both relevant denominators are positive.

Zero-coupling edges cause no problem in the factorization, avoidance sum, normalizer comparison, mixed switching, or variable-coupling form of (13). Formula (14) is stated for uniform \(\beta>0\); its zero-coupling extension is the trivial zero lower bound. Disconnected induced domains and source pairs with zero correlation are also harmless: impossible endpoint pairs have zero sampling weight, and every sourceless normalizer is positive.

The remaining quantitative issue is exactly the one retained in the reviewed note: lower control of the deleted-domain kernel near a random native component. The proof does not permit replacing \(G_{H\setminus S}\) by \(G_H\). The localized quantile concerns one component and does not establish intersection of two independently drawn native components.
