# Independent review of legal-query arm response

Review date: 2026-10-08. **Result: PASS, with no mathematical correction required.**

This fresh nonparticipant audit began after the complete [source proof](legal-query-arm-response.md) was written and frozen. The audited source SHA-256 is 319052be1d5ab2fb66b1207304d065e7acdf66f71f3b8fcc2ab82eebdb3d75ab. The complete saved proof, equations (1)–(18), was read. The reviewer independently reconstructed its finite conditional calculations and normalization. Separate nonparticipant supporting checks reconstructed the edge-response argument and the actual information-weighted certificate with its critical passage. None of these reviewers participated in developing this proof.

The legal-history lattice/association statement, source-drift identity, finite-energy bound, and information budget from [the exploration theorem](../work/source-cluster-exploration-drift.md), and the finite-family cluster convergence statement from [the nonpercolation theorem](../work/colored-cluster-nonpercolation.md), are accepted inputs whose precise scopes were checked as needed. Their older proofs were not re-audited. No old verifier, numerical experiment, or external literature search was used. Only this new review file was written.

## Law and history

The conditioning is consistently the original marked law unless the superscript \(A\) is present. Each legal history fixes all four marks, observed allocations, and only plus edges whose endpoints were already observed. Its recorded open edges identify known-plus spins; its recorded closed known-plus edges remove the corresponding interaction and contribute constants independent of unobserved allocations. No minus edge or replica spin is queried.

Consequently the modified plus model remains a free zero-field ferromagnet on its quotient graph, and the minus model remains the untouched free model on its allocated domain. Given the full allocation, the residual colors are independent. These are exactly the accepted legal-history hypotheses needed for the new calculations. An unobserved allocation pivot has no incident queried edge, which is essential for both its insertion ratio and the later isolated-star normalization.

The query probability \(p\) is correctly distinguished from the FK parameter \(r_\beta=1-e^{-4\beta}\). The definitions \(a_\beta=1-r_\beta/2\), \(t_\beta=r_\beta/(2-r_\beta)=\tanh(2\beta)\), \(s_\beta=t_\beta^2/(1+t_\beta^2)\), and \(c_\beta=s_\beta^2/4\) in (2) are consistent throughout.

## Allocation response

For (3), adding and subtracting \(\mathbb E_{\nu_1}f_0\) gives the exact difference of the two original child means. Conditional lattice monotonicity yields \(\nu_0\preceq\nu_1\). Both \(f_j\) decrease with the remaining plus allocation, while \(f_0\ge f_1\), so both displayed terms are nonnegative. The direct insertion term is indeed averaged in the original plus child; it is not silently averaged in the minus child or a source-conditioned child.

The FK-star normalization in (4) is exact. Relative to the old graph together with an isolated new vertex, opening a star subset \(F\) merges the new component with exactly \(k_\omega(F)\) old components. Its relative cluster factor is therefore \(2^{-k_\omega(F)}\), giving precisely \(T\) and the old-bond marginal \(T\,d\phi_D/\phi_D(T)\). The inequalities \(0<T\le1\) hold, and opening old bonds can only reduce the number of touched components, so \(T\) is increasing.

On the old connection event \(C\), every star subset preserves the connection. On \(C^c\), the inserted vertex creates that connection exactly when its open star touches both old root clusters. Thus

\[
f_0=\frac{\phi_D(T\mathbf1_C)+\phi_D(\mathbf1_{C^c}V_{z,w})}{\phi_D(T)}
\]

proves (5) after subtracting \(f_1=\phi_D(C)\). Its covariance term is nonnegative by ordinary FK association.

The full-star lower kernel (6) uses \(k_\omega(F)\le |F|\) in the correct direction. The resulting independent star weights have total mass \(a_\beta^m\) and inclusion parameter \(r_\beta/(2a_\beta)=t_\beta\). The two required neighbor sets are disjoint on \(C^c\), so their contact factors multiply exactly. Since \(m\le6\), \(a_\beta^m\ge a_\beta^6\); since \(\phi_D(T)\le1\), division by that normalizer only improves the lower bound. Averaging in the correct plus child proves (7).

If both old root clusters meet the neighbor set, each contact factor is at least \(t_\beta\). This proves (8), including the equality

\[
a_\beta^6t_\beta^2=\frac{r_\beta^2a_\beta^4}{4}.
\]

The zero conventions correctly handle missing roots, equal partner marks, and a pivot equal to a partner mark. In the last case the plus child kills \(B\), so the separate exact endpoint response stated in the proof is correct. No positive endpoint contribution is incorrectly included in the two-cluster kernel.

## Eligible-edge likelihood

Equation (9) has the correct child and normalization. Put \(K=2\beta\). A closed known-plus edge contributes \(e^{-K}\), whereas an open edge contributes \(2\sinh K\) times equality of its endpoint plus spins. In the closed-child graph, their agreement probability is \((1+k)/2\), including \(k=1\) when prior open edges already wire the endpoints together. Hence the open/closed weight ratio at a fixed allocation is

\[
\frac{e^{2K}-1}{2}(1+k).
\]

After averaging and normalization this gives exactly

\[
\frac{d\nu_{\mathrm{open}}}{d\nu_{\mathrm{closed}}}
=\frac{1+k}{1+\bar k}.
\]

The conditional minus mean \(g\) is unchanged between the two children at fixed allocation. Therefore \(d_e=-\operatorname{Cov}_\nu(g,k)/(1+\bar k)\), with \(\nu\) the original closed-child law. No missing factor \(r_\beta\), \(p\), or \(1/2\) remains in this normalized identity.

## One-pivot projection

At a fixed remaining assignment \(\xi\), the two pivot-allocation weights are \(Z_PZ_DR_+\) and \(Z_PZ_DR_-\). This proves (10). Even with recorded plus wiring, each insertion ratio is

\[
2\,\mathbb E\cosh\!\left(2\beta\sum_{\text{same-color physical neighbors}}\sigma_x\right)\ge2.
\]

Identified neighbors retain their physical edge multiplicities in this sum. No incident edge of the unobserved pivot has been deleted or queried.

The covariance projection in (11) has a justified sign. The conditional plus probability \(\pi_a\) increases with \(\xi\); the \(k_j\) increase and \(k_1\ge k_0\); the \(g_j\) decrease and \(g_0\ge g_1\). Thus \(\bar k(\xi)\) increases and \(\bar g(\xi)\) decreases, including the change of their mixture weights. The marginal law of \(\xi\) is associated. Total covariance consequently gives the exact formula

\[
-\operatorname{Cov}_\nu(g,k)
=\mathbb E_\xi[\pi_a(1-\pi_a)(g_0-g_1)(k_1-k_0)]
-\operatorname{Cov}_\xi(\bar g,\bar k),
\]

whose last term is nonnegative. This proves the displayed lower projection rather than assuming a general sign for an arbitrary covariance projection.

## Two-spoke arm inequality

Summing the added spin with only the chosen two spokes reweights the old spin model by a constant times \(1+t_\beta^2\sigma_r\sigma_s\). Its pair-response increment is therefore the stated covariance multiplied by \(t_\beta^2/(1+t_\beta^2G(r,s))\). The spin covariance is nonnegative, and the denominator is at most \(1+t_\beta^2\), giving the coefficient \(s_\beta\). Adding the remaining spokes increases the old-root correlation by GKS.

The Edwards–Sokal identity used in (12) has coefficient one for the separated-arm event. Conditional spin-sign averaging gives

\[
\mathbb E(\sigma_x\sigma_y\sigma_r\sigma_s\mid\omega)
=\mathbf1_{\{x\leftrightarrow y\}}\mathbf1_{\{r\leftrightarrow s\}}
+\mathbf1_{\{\text{two arms in distinct clusters}\}}.
\]

The events on the right are disjoint. This identity remains valid when physical labels coincide or are identified by recorded plus wiring: it counts occurrences in each FK component modulo two. For example, \(x=r,y=s\) gives the disjoint alternatives \(x\leftrightarrow y\) and \(x\nleftrightarrow y\); if \(x=y\) or the two connectors are wired together, the separated-arm event is impossible. Subtracting the product of the two pair means leaves exactly the covariance decomposition in the proof. FK association supplies its nonnegative remainder.

Absent required-color connectors give zero arm probability. The partner roots may also be absent from the minus domain, in which case the minus arm term vanishes. Thus both inequalities in (12), their wiring treatment, and all stated coincidence conventions are valid.

## Isolated-minus normalization

The event in (13) is an event of the actual closed-child configuration. It does not alter the exploration policy by querying minus edges. Conditional on \(\xi\), placing the pivot in minus and closing every incident minus edge makes each such edge contribute \(e^{-2\beta}\), independently of its endpoint spin signs. The isolated pivot spin has sum two. The exact conditional weight is therefore

\[
\lambda_-=\frac{2e^{-2\beta d_-}}{R_++R_-}.
\]

The remaining two color laws then factor into exactly the graphs defining \(T_+\) and \(T_-\). This proves the event probability in (13), without an extra FK opening/closing factor or a lost partition normalizer.

Moreover,

\[
\frac{\pi_a(1-\pi_a)}{\lambda_-}
=\frac{e^{2\beta d_-}R_+R_-}{2(R_++R_-)}
\ge\frac12,
\]

because \(R_\pm\ge2\). The two insertion inequalities therefore give

\[
-\operatorname{Cov}_\nu(g,k)
\ge\frac{s_\beta^2}{2}\mathbb P_\nu(E_a).
\]

Division by \(1+\bar k\le2\) proves exactly \(c_\beta=s_\beta^2/4\) in (14). The actual isolated-pivot probability pays the allocation variance; no additional uniform finite-energy loss is needed.

## Source-bias cancellation

Under the original legal history, \(A\) and the alternate-route event \(I\) are increasing functions of the associated joint plus variables. Thus \(\mathbb P(I\mid A,h)\ge\mathbb P(I\mid h)\). On \(I\), changing \(e\) cannot change any plus component or the source event \(A\), and its conditional closing probability is exactly \(1-r_\beta\). Consequently

\[
1-p^A
\ge(1-r_\beta)\mathbb P(I\mid A,h)
\ge(1-r_\beta)\mathbb P(I\mid h)
=(1-p)\bar k.
\]

This proves (15). The last equality correctly relates an original-history probability to a closed-child probability; it does not identify \(p\) with the FK parameter.

The event \(E_a\) implies \(I^c\), so (14) becomes

\[
d_e\ge c_\beta(1-\bar k)\theta
\ge\frac{c_\beta\alpha}{1-p}\theta.
\]

This proves (16) for \(\alpha>0\); its product inequalities are also valid at \(\alpha=0\). Positive source bias ensures a positive denominator for the conditional arm probability \(\theta\). No association is asserted under the source tilt or under \(I^c\).

One history-selected pivot and connector quadruple is allowed, as is maximizing over a fixed finite candidate family before the query. The proof does not justify adding the resulting bounds over all choices, and correctly excludes such an unweighted sum.

## Actual information-weighted certificate

The actual measure in (17) is precisely

\[
\Pi(d\mathbf x,d\omega,t)
=\frac{\alpha_t^2}{q_{12}\mathcal J}\,
\pi_{\mathbf x}\mathbf1_A(\omega)\,\mathbb P(d\omega),
\qquad
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\]

It places no mass at \(\alpha_t=0\). The accepted original source-drift identity therefore gives

\[
\frac{\mathcal J}{q_{34}}
\mathbb E_\Pi\frac{d_t}{\alpha_t}
=\frac1{q_{34}}\mathbb E^A\sum_t\alpha_td_t
=\delta.
\]

Substituting (7) at allocation queries and (16) at eligible edge queries proves (17). Since the kernels lie in \([0,1]\), \(\alpha_t\le1\), and \(1-p_t\le1\), its bounded version (18) follows with the stated minimum constant. Queries with zero source bias or no chosen edge certificate cause no division problem. The accepted information budget makes \(\mathcal J\) finite; if \(\mathcal J=0\), the drift identity indeed gives \(\delta=0\).

All four marks retain their original independent prior before source conditioning. The exact factor \(q_{12}\) is present through \(\mathbb P^A\), and \(q_{34}\) remains the original partner normalizer. The subsequent \(\alpha_t^2\) weighting may bias histories and marks, as it should; no independent-prior claim is made about \(\Pi\) itself. Neither auxiliary pivots nor connector neighbors replace a physical source coordinate. The arm probabilities remain original-law child probabilities evaluated at the source-biased histories.

## Critical passage

The fixed-source critical passage has the stated scope. A fixed finite legal history, a query answer, and the pivot-isolation condition are local events. The contact kernel and separated arms are bounded functions of finitely many typed complete root clusters. In the child \(e=0\), the event \(I\) is ordinary \(u\)-to-\(v\) connectivity, so it too is determined by that finite root family. The accepted joint cluster total-variation statement, together with fixed local events, therefore passes the required joint probabilities and all conditional probabilities with positive denominators.

The accepted original-query finite-energy bound keeps nondegenerate children positive. Whenever the limiting \(\alpha>0\), (15) ensures positive closed-child mass for \(I^c\). A fixed finite candidate family also passes through its maximum. No infinite-volume modified-graph partition function, full-allocation disintegration limit, or infinite candidate maximum is needed.

For an almost-surely terminating legal policy, bounded convergence of the stopped posterior and monotone convergence of the nonnegative drift sum justify the accepted drift identity at the termination time. Applying the newly proved conditional inequalities and summing then gives (17)–(18) directly in the critical law. No finite expected exploration time or cluster-size moment is required. Nonpercolation supplies termination for the standard complete-root-cluster exploration.

Finally, the accepted \(\mathcal J\asymp\log R\) estimate is invoked only at the original critical geometry and after exhaustion with the source scale fixed. A bound of order \(q_{34}/\log R\) for \(\mathbb E_\Pi Z_t\) would suffice for a positive macroscopic deficit. The present proof does not establish that arm-frequency bound and does not exchange the volume and source-scale limits.

## Acceptance scope

The proof supplies exact conditional response identities and a lower certificate for specified arm/contact events under the actual source-history measure. It permits the recorded legal plus wiring and deletions and the stated coincident-label conventions. It does not prove a positive arm frequency, a positive macroscopic deficit, association under source-only conditioning, or a sum over arbitrarily many pivots.

The example with every allocation revealed before an uncertain plus-edge query correctly shows why a positive history-uniform edge response cannot be obtained without an arm factor: given the complete allocation, the minus law is independent of the remaining plus edges, although a source-pivotal edge can still have positive source bias.

**Final acceptance: all eighteen numbered equations and their stated finite-volume and critical consequences pass within this scope.** No source correction was requested or made.

## Canonical correspondence and pointer audit

On 2026-10-09, the complete [canonical arm proof](../work/legal-query-arm-response.md) was read and compared with the complete [research source](legal-query-arm-response.md) and the originally accepted frozen proof. The audited SHA-256 values are:

* Research source: 2c8b4a82ce97c55c282d682dc6e8d9d25aab3c8528cc3b156c37b23894e91c2e.
* Canonical proof: 62a45f84302f688a3588e855bd9e53be18d532903c90d537eda6ddf0eb55c221.
* Shared predecessor containing the two new pointers: d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b.

All 36 display blocks and all eighteen numbered equations are preserved exactly. The complete mathematical body, including its critical passage and scope, is identical after the three expected input-link retargetings to adjacent canonical files: the bulk-allocation certificate, the source-cluster exploration theorem, and the colored-cluster nonpercolation theorem. Every source/canonical local link resolves. The remaining canonical differences are its Source and review heading, source-provenance paragraph, and correctly retargeted review link; contributor attribution and acceptance scope are retained.

The current research source differs from the original audited source only in its final provenance paragraph: the pending-review sentence is replaced by the completed-review statement and a canonical backlink. Reversing precisely that prose change reproduces the original SHA-256 319052be1d5ab2fb66b1207304d065e7acdf66f71f3b8fcc2ab82eebdb3d75ab. Thus this transfer adds no mathematical claim or unreviewed proof step.

The exact git diff of [the shared exploration predecessor](../work/source-cluster-exploration-drift.md) contains only two new pointer paragraphs and their separating blank lines. Removing precisely those paragraphs recovers the preceding file byte-for-byte, with SHA-256 2008be90e5618d9eac4ecb5e2f864b2993d22b7b38aeffccc3c3db5dc5bf2829. In particular none of its existing mathematics, source definitions, or normalizers changed.

The first, arm-response pointer was audited here, with a separate supporting nonparticipant wording check. Its bound
\(\alpha_t d_t\ge c_\beta\alpha_t^2\theta_t/(1-p_t)\)
matches (16), including the denominator. Its description of \(\theta_t\) is exactly the original-law conditional probability of the specified isolated-minus four-arm event given \(h,e=0,I^c\). It does not add source conditioning to that child law. The pointer correctly retains the actual \(\alpha_t^2\)-weighted measure \(\Pi\), all four original source marks, and both \(q_{12}\) and \(q_{34}\). Its one history-selected pivot and its explicit exclusion of an established arm-frequency bound or an unweighted pivot sum match (16)–(18). No positive macroscopic deficit or new source-only association is asserted.

The second, spatial pointer was inspected only to identify the exact two-paragraph file delta. Its mathematical content is assigned to the original spatial reviewer and is not accepted by this arm-response audit.

**Canonical transfer and arm-pointer result: PASS, with no correction required.** The entire previously accepted arm proof is preserved, and the exact authorized arm pointer states its consequence and unresolved geometric scope accurately. This addendum was appended without changing any preceding review byte; no source, canonical proof, pointer, or navigation file was edited by the reviewer.

## Final metadata-delta audit

On 2026-10-09, the actual final audit-link sentence in each source/canonical footer was read. Both relative links resolve to the completed Canonical correspondence and pointer audit section above, and both accurately record acceptance of the transfer and the exact arm-response pointer. Removing precisely the added sentence and its leading separating space recovers each immediately preceding audited source/canonical hash exactly.

**Final metadata-delta result: PASS.** The proof, scope, prior links, and predecessor pointer are unchanged. The final SHA-256 values are:

* Research source: 54fc215c26906e53b40a320b747bc093e0530ceab8de1990aa4738cd07b0f389.
* Canonical proof: 40ebf28d2fb1c987b6aca63406e7b93dbb72bd91dfed86b3366e14cfe11a7870.

The shared predecessor remains at SHA-256 d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b. This final acceptance was appended without altering any preceding review byte; no other file was edited.
