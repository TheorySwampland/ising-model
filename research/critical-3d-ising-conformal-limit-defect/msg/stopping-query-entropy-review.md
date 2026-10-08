# Stopping-query response review

Review date: 2026-10-08. Independent actual-file audit by bulk_bridge/fold_moment_audit. **Verdict: passed; no unresolved correction.**

The reviewer read the full [query source](stopping-query-entropy.md), all 26 numbered equations and its final proof elaborations; the full [two-port calibration](stopping-two-port-calibration.md), all 27 numbered equations; and the complete [canonical integration](../work/stopping-query-response.md), all 19 numbered equations. Every new transition, response, entropy, information, calibration, and limiting formula was reconstructed. The accepted clock-positivity, charge-stopping, and fixed-window critical-record interfaces were inspected without rerunning their earlier proofs.

The final audited files are:

| File | SHA-256 |
| --- | --- |
| work/stopping-query-response.md | 960fc864945df2ffa513217eb426f4065d66b8a5c5fbc232c3e1d005779a7b79 |
| msg/stopping-query-entropy.md | 41a4ccab8af511fc40bdc9c654bc1fbcc5d099db1c540c2e391a4c1519b6d665 |
| msg/stopping-two-port-calibration.md | 00bcd1f945a8603cf6f06e42c365c7b8f60879183341b7737a3ec7319401547a |

The full canonical audit was completed at SHA-256 0f1c38fa51b7e3a67e4f43364cc72667f23474e48e43593bec7391b15098ce08. The final version above changes only the closing paragraph to link this review and record the verified three-file pass and applied positive-normalizer clarification. That paragraph and the final hash were inspected; no theorem or other proof text changed, and no proof was rerun. Both source hashes remain unchanged.

One framing correction was requested and applied: the canonical finite-graph setup now explicitly assumes a positive original charged normalizer, matching the full source. Positive present-edge tangents alone would not ensure that denominator on an arbitrary finite graph. The final paragraphs also define \(m_*\) and the complete-record score and Fisher information explicitly. Those saved changes, the critical character-positivity elaboration, and the added vacuum-response decomposition were inspected. No numbered formula required correction.

## Charged state and cavity response

At an arbitrary prefix, the exposed divergence leaves residual charge \(q=p+\operatorname{div}\eta\). Deleting an oriented edge with residue \(k\) leaves divergence \(-q-kd_e\), so the update is correctly \(q'=q+kd_e\). Every completion reproduces the same prefix because the deterministic query only reads previously queried values. Its residual law is unrestricted charged flow, becoming vacuum only when \(q=0\).

Summing the four possible edge residues proves the exact transition. Dividing by the vacuum one-edge ratio \((1+tg)^2\) gives the normalized character expression. The original endpoint law is proportional to the unchanged product of source weights times \(c_p\), with deficit \(D=2\sum w c_p\). No alternate endpoint measure or sourced-to-vacuum transition density is introduced.

The adopted finite-group positivity lemma applies to arbitrary cosine characters, not only four original positive charges. It gives both residual response positivity and the cavity inequalities
\[
B-2gA=2\operatorname{Cov}(\cos(q\cdot\theta),\cos(d_e\cdot\theta))\ge0,
\]
\[
C-g^2A=\operatorname{Cov}(\cos(q\cdot\theta),\cos(2d_e\cdot\theta))\ge0.
\]
Here \(c_{d_e}=g\), \(c_{2d_e}=g^2\), and \(2d_e=-2d_e\) modulo four. The identities remain valid when one or more cavity charges are infeasible and their characters vanish.

Differentiating \((A+tB+t^2C)/(1+tg)^2\) gives exactly
\[
t\partial_t\log c_q
=\frac{t[(1-tg)(B-2gA)+2t(C-g^2A)]}
{(1+tg)(A+tB+t^2C)}.
\]
The denominator is positive in a feasible state; \(t>0\) and \(1-tg>0\) give the stated exact zero-response criterion. A bridge has only one feasible residue, so its cavity polynomial is the corresponding monomial and its response is \(h(k)\). This also verifies the neutral-bridge case.

The single-bond response is a state response. The immediate query mean additionally subtracts
\[
\sum_{f\in W\cap E(H')}[a_f(H,u)-a_f(H',u)],
\]
whose summands are nonnegative by ordinary GKS. The added unnumbered identity correctly separates this vacuum change on retained window edges from the nonnegative queried-edge response. It explains why the whole-window immediate reward can have either sign.

## Martingale and joining prefix

Conditional decomposition of the remaining window degree gives
\[
m_q(H,u)=\mathbb E[\chi_eh(k)+m_{q'}(H',u)].
\]
Differentiating the transition normalizer gives its negative centered score, with precisely the sign in the manuscript. Subtracting the vacuum means then produces the response recursion with immediate term \(\chi_eh(k)-C_e\).

For each fixed parameter,
\[
\mathcal Z_j=T_j+m_{q_j}(H_j,u)-M(G,u)
\]
is the conditional mean of full window degree minus its vacuum mean in finite volume. Its initial random value is \(\delta_{p_{\boldsymbol x}}\); its terminal value is \(S_N\). The exposed and residual degrees use disjoint edges, so every \(\mathcal Z_j\), and also every \(S_j\), lies in the same interval \([-M(G,u),2m-M(G,u)]\). This proves boundedness without controlling the number of queries.

Optional stopping consequently preserves
\[
\delta(u)=\mathbb E[S_\sigma+\delta_{q_\sigma}(H_\sigma,u)]
\]
for every almost surely finite adapted prefix \(\sigma\le N\). The residual term is nonnegative, and the mixed response is nonnegative, so the positive-part certificate is justified. An arbitrary future-dependent selection is not substituted for a stopping prefix.

Every exposed active component contains an original mark. Once all four distinct marks are joined, there can be no other active component. A vertex where a zero edge was queried was either already active or an original mark; it therefore belongs to the joining set by that time. This verifies the incidence and one-step-neighborhood assertions for the complete prefix, including queried zeros.

The residual charge at joining has total charge zero but need not vanish. Applying the deterministic separator theorem to the fixed prefix deletion is legitimate despite its adaptive origin; its bounded optimized cost makes the record average finite. The resulting certificate retains the original source mixture and does not confer the vacuum fiber or the completed core's thermal-contact estimate on the joining prefix.

## Entropy and finite information budget

Taking transition log ratios gives
\[
\kappa_\tau
=\tau\mathbb E_{P_0}\chi_eh
-\int_0^\tau C_e(H,u)\,du
-L_q(H;\tau)+\mathbb E_{P_0}L_{q'}(H';\tau).
\]
All transition expectations are under \(P_0\). Both the vacuum costs and the residual-character terms telescope along a fixed record.

The initial endpoint contribution is essential:
\[
\mathcal K_{\rm end}
=\mathbb E_{\xi_0}L_{p_{\boldsymbol x}}(G;\tau)-L(\tau).
\]
Including it yields exactly the record chain rule and the finite-time prefix identity. At a general prefix, the term \(L_{q_\sigma}(H_\sigma;\tau)\) remains; at complete stopping it is zero. The same deterministic query and prefix-selection rule must be used at both parameters, as the manuscripts require.

The conditional residual-flow entropy satisfies \(B_q^H=\kappa_\tau+\mathbb E B_{q'}^{H'}\). Subtracting the corresponding vacuum scalar gives the stated stepwise identity for \(A_q^H=B_0^H-B_q^H\). These signed differences are not incorrectly declared nonnegative.

The conditional Fisher information is the variance of \(\chi_eh(k)+m_{q'}(H',u)\). Conditional variance of the full remaining degree gives the stated recursion for \(v_q\). The initial endpoint score is \(-[\delta_p-\delta]\); combining it with the negative martingale increments gives full record score \(-[S_N-\delta]\). Orthogonality therefore yields
\[
I_{\rm record}
=\operatorname{Var}_{\xi_u}\delta_p
+\mathbb E_{\zeta_u}\sum_{j<N}I_j
=\operatorname{Var}_{\zeta_u}S_N\le m^2.
\]
The final constant follows from an interval of length \(2m\), rather than an absolute-value bound alone. The small-time transition KL expansion has coefficient \(I/2\).

The full record likelihood bound gives the KL budget \(2m\tau\). Both nonnegative information sums can consequently have finite expectations while the expected query length remains uncontrolled. This budget does not identify transition information with original charge transport.

## Actual critical passage

The passage fixes the original source scale, a finite cooling window, and finite parameters. Complete-record total-variation convergence is an accepted input. Prefixes are functions of those complete records; positive limiting atoms eventually contain their entire query neighborhood in the free box.

The final positivity elaboration resolves the important denominator issue directly. A positive-mass prefix has a positive-mass finite full-record extension because the complete-record space is countable. Its remaining exposed edges give a finite admissible completion of the residual charge. The residual character on that finite completion graph is strictly positive. Clock coupling monotonicity then bounds every sufficiently large deleted outer graph below by this same finite-graph character, with the same cooling parameter. Thus positivity survives the critical limit; it is not inferred merely from positivity at each finite volume.

Finite edge deletion and fixed-window cooling are bounded positive local spin tilts. Normalized clock characters, cavity correlations, and their fixed-window derivatives therefore converge at each fixed prefix. The completion lower bound permits taking logarithms and derivatives. This defines the limiting transition kernel without a global residual charged-flow construction.

The bounded finite-volume conditional identities give the martingale directly on the critical record space. Its optional-stopping identities follow by bounded convergence. Residual means, variances, and entropy expressions retain their finite bounds as local-normalizer scalar limits; they are not labeled as global residual-flow moments or entropies.

For the unbounded number of possible queries, truncate to the first \(n\) queries and pad a completed record by deterministic stop symbols. These sigma-fields generate the complete record because \(N<\infty\) almost surely. Prefix likelihood ratios inherit the bounds \([e^{-2m\tau},e^{2m\tau}]\), so their relative entropies converge by bounded likelihood martingale convergence. The bounded query martingale converges in \(L^2\), giving convergence of score variances. Monotone convergence then handles the nonnegative conditional KL and Fisher sums. No differentiation is exchanged with an uncontrolled query count.

## Two-port calibration

The rectangle is an induced cubic cycle for every \(L\ge2\); its top and bottom middle vertices are not adjacent, and every prescribed source site is a leaf. Both arcs and the four outward source spokes have the stated lengths and orientations. The source-first prefix is forced and leaves residual labels \(2,2\) at the hubs.

Writing the long-arc residue as \(k\), conservation forces short-arc residue \(2-k\). The four weights \(Y^2,XY,X^2,XY\) sum to \((X+Y)^2\); the vacuum normalizer is \((1+XY)^2\). The deficit also follows independently from leaf-spin conditioning as \(2t^4G(u,v)^2\). The long degree is binomial with parameters \(2,p\), and the short degree is its reflection.

Deleting either candidate edge destroys the sole vacuum cycle, giving the common cost \(C_n=2nt^n/(1+t^n)\). The long reward is negative precisely under the displayed inequality \(1<nt^4+(n-1)t^n\). The sufficient conditions \(nt^4>1\) and \(nt^n<1/2\) exist along sufficiently large even \(n\), also making the short reward positive and full response greater than three.

The cooling law \(b(a)=be^{-(n-4)a}\) gives the stated KL and Fisher formulas directly. The two outcome laws are related by a fixed residue permutation at both parameters, so their information is identical. After the first cycle query the remaining graph is a forest with a unique charged completion, hence every subsequent conditional transition has zero information. The source-bearing tree calibration has response four, zero vacuum cost, and deterministic transitions. These checks preserve the distinction between transport and information.

For the specified long-first and bottom-middle-first rule, each odd residue row makes exactly the three displayed cycle queries before joining. The charges in the table follow the convention \(q'=q+kd_e\). Joining occurs at query seven with eight active vertices; the remaining \(n-3\)-edge long path carries a forced nonzero dipole and must be queried before stopping at \(n+4\). The cardinalities and diameters are correct.

The average table also accounts for queried zero edges. In the \(k=0\) and \(k=2\) rows joining equals charge stopping; the possible extra zero queries in the latter do not change its degree entry. Every row has queried the first long edge, so every joining remainder already has zero vacuum mean. Averaging gives
\[
J_n=4-2p+2(n-3)p^2-C_n>2,
\qquad
\mathbb E\delta_{\rm residual}=2(n-3)p(1-p)>0.
\]
Their sum is exactly the full response. Joining and complete stopping have the same true deletion cost on every row. The strict geometric prefix reduction therefore does not silently assert a reduction of exact cost or typicality.

The neutral-plaquette query calculation is also consistent: its first mean degree is \(2s/(1+s)\), while deleting that edge loses the entire vacuum degree \(8s/(1+s)\). The negative immediate mean \(-6s/(1+s)\) is exactly compensated by the forced three-edge residual response. Querying outside the window, or changing the experiment to a single-edge window, has the respective signs stated in the source.

## Scope and review provenance

The canonical integration agrees with both complete sources, including the endpoint-mixture terms, fixed-window budgets, critical character lower bound, and strict-prefix calibration. The actual critical result is a bounded response martingale and an optional source-joining certificate with a nonnegative charged remainder. It does not bound source-scale joining geometry or averaged cost, infer a vacuum remainder, establish tightness, or prove a positive continuum fourth deficit.

The independent readers query_cavity_audit, query_critical_audit, and query_calibration_audit separately checked the arbitrary-charge and cavity interface, the martingale/information/critical passage, and every calibration equation. Narrow independent probability and joining-table checks also passed. Their reports agree with the coordinating reviewer's complete reconstruction. None of these reviewers authored the new optional-prefix or cavity claims; the investigator contributions recorded in the source are distinct from this audit.

Only this review was written. No script or numerical scan was run, no accepted old proof was rerun, and no navigation change or commit was made.
