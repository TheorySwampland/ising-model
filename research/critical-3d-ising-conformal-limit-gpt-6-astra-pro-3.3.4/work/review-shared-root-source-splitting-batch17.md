# Complete nonauthor review of shared-root source splitting and the original-mass interfaces

2026-10-08 UTC, batch 17. Reviewer: root. Author: native17. **PASS for SR1--SR31 in the precise original laws, graph classes and limit orders stated in the frozen main. No mandatory mathematical revision was found.**

I assigned the original-native-mean direction and requested exact laws, repeat handling and a connected limitation example. The author independently supplied the switching/avoidance comparison, Gaussian lower windows, shared-root second moment and path analysis. I did not contribute their proof or checker before the freeze. I was a disclosed contributor to two earlier CP localization qualifications; this does not make me an independent reviewer of CP's earlier authorship. For the present new SR result, I read the complete final CP main and its separate complete review as adopted sources.

The principal new finite result is an exact change of the full total-component law after a specified visit, followed by a double-vacuum comparison on every deterministic hit set. It yields the stated two-visit sandwich and shared-root first/second mass budgets. The Gaussian positive windows hold at all real scales in the original unpunctured state and in the specified augmented or merged laws. The actual native-intersection lower certificate retains its native densities. The connected path shows why a positive native mass mean alone still cannot force a positive original four-point amplitude.

## 1. Exact reviewed objects, full reads and replay

The four frozen objects were independently hashed and matched to native17-author-freeze.json before execution.

| Object relative to this unit | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [SR main](shared-root-source-splitting-batch17.md) | 29,883 / 420 | db9a07e1f6e3d3ab315bde2100a121cdaacab01d67bc2aca8e9fd01481ab246d | 4ea05ef25c6de8851f465e191bbe4da0d314fa91 |
| [Exact checker](../check/shared_root_source_splitting_batch17.py) | 13,506 / 313 | 7a9af64c76421a76b31f6dd7f329f100b72cf239d05cdf1eb9a11c83965a6562 | 40e0694ea88ac5426f3c67602c853210dc9e4ad6 |
| [Captured result](../check/shared_root_source_splitting_batch17_result.json) | 18,161 / 618 | 5769a16c817e3adf179d51c193d976ce2474002d2a646ddad2b764d1ac6a9c0c | 45fb70c827936175fb28ed9fb7a25bd657244f34 |
| [Author source ledger](../input/native17-shared-root-source-ledger-batch17.json) | 10,298 / 210 | 67e5d6ca32cf1fbacdac7394ed455f8d0d9ec2aa8add2364c2e4ac1a8ccd1b3d | 765d027cf3444507d42c4bb96e0e60bbc48d2bf1 |

All 420 main lines, 313 code lines, 618 output lines and 210 source-ledger lines were actually read. The output was returned untruncated with the replay record. The complete [CP main](complete-parity-native-cost-batch16.md), 288 LF, and [CP review](review-complete-parity-native-cost-batch16.md), 182 LF, were freshly read in full. So were peer 3.3.5's complete DE main, 371 LF, and complete DE review, 284 LF. A combined output truncated a middle portion of the DE review; a separate 125--197 LF read completed its pointwise identity, profile and fixed-scale passage sections. No old mathematical checker was run.

The peer DE files are fixed at main \(49750f735354bbf8060266fbb64bbda159d47dee\): the main is blob 17865c6a8961b1b8f948e45893af0626473bb3e1, SHA256 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070; the review is blob c122309bbd558bd0f0f116463b769df2bbc09e92, SHA256 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3. Their raw bytes and tree bindings are recorded in the batch source index. Their full primary and repository ancestry is not presented as freshly read by this reviewer.

The frozen checker was executed in full exactly once by this reviewer under uv, beginning 2026-10-08 15:05:30 UTC. It exited zero with no stderr in about 0.442 seconds. Its complete stdout, saved separately as root17-sr-independent-replay.json, equals the frozen author result byte for byte. The detailed record is root17-sr-review-checks.json. This is an independent replay of an inspected implementation; the analytic proofs below provide the separate reasoning checks.

## 2. The three current laws keep different normalizers

For the source-plus-vacuum law, multiplying the ordered endpoint probability \(w_xv_yG_{xy}/V_{XY}\) by the two normalized current densities cancels \(G_{xy}=Z_{xy}/Z_0\). The undivided mass is
\[
 \frac{w_xv_y}{V_{XY}Z_0(H)^2}\,w(n_1)w(n_2),
 \qquad \partial n_1=x\triangle y,\quad\partial n_2=\varnothing .
\]
Decomposing the complete marked component leaves two source-free exterior currents and the factor \(Z_0(H\setminus C)^2\). This is SR2, including the isolated marked root when \(x=y\). There is no missing spin-volume factor because the normalized spin partition equals the vacuum current partition.

For \(\mathcal Q_{X,k}\), the same cancellation gives denominator \(F_k^XZ_0(H)^2\), one sourced \(x\triangle k\) current and one vacuum. For \(\mathcal R_{XY}^{\,k}\), the two independent partner selections instead give denominator \(F_k^XF_k^YZ_0(H)^2\) and two original sourced currents \(x\triangle k\) and \(y\triangle k\). It has no additional vacuum. Both are genuine normalized experiments when their displayed responses are positive.

The total positive-union component of the shared root can contain pieces not in either separately rooted odd component. The manuscript correctly retains that total component. None of these denominators is the \(V_f^2\) denominator of CP's independent two-pair law. A comparison between these quantities therefore cannot be read as an unconditioned CP lower bound until the actual law is returned to.

The zero-response convention is sound. All weights and correlations are nonnegative. A zero undivided source response leaves zero mass in the corresponding channels; division and conditional-law notation are used only after positivity is established.

## 3. Switching gives the full visit-conditioned total law

Fix the physical marks \(x,y,k\) before averaging. Ordinary two-current switching toggles the \(y\)-to-\(k\) source transfer on the total multigraph. Its left connectivity restriction is \(x\leftrightarrow k\); the sourced \(x\triangle y\) parity already connects \(x,y\) when they are distinct. On the switched side, the two source pairs \(x\triangle k\) and \(y\triangle k\) put all three physical marks in the same positive component automatically. Hence every function of the entire total counts and the component in question has the same switching identity, with the partition factors in SR5.

This includes every degeneracy. When \(x=y\ne k\), it is the ordinary double-vacuum connection identity with both switched currents sourced at \(x,k\). When \(x=k\) or \(y=k\), one of those boundaries is empty and the other still connects the distinct marks. When all marks coincide, the physical root remains and the assertion is an identity.

Multiplication by \(w_xv_y/(V_{XY}Z_0^2)\) and summation produce the independent endpoint densities of \(\mathcal R_{XY}^{\,k}\), with exact factor \(F_k^XF_k^Y/V_{XY}\). Taking the test function one gives the visit probability; dividing that positive probability gives the conditional total-component law. This proves SR3--SR4. The statement is for total counts and their complete component. It does not preserve the original color allocation under switching.

## 4. The double-vacuum avoidance calculation is an exact density calculation

Under one original double vacuum, expose every complete component that meets a deterministic set \(B\), with all internal counts in both colors and all zero crossings. On the event that the rooted source component avoids \(B\), its root and every partner must lie in the remaining graph \(D\). If a partner lay in an exposed component, its sourced current would connect that component to the root and avoidance would fail.

For a fixed exposed record, its internal factor and zero crossing conditions are thus unchanged. The original exterior partition \(Z_0(D)^2\) is multiplied by \(F_k^{X,D}\) when the first current receives the rooted source mixture, and by \(F_k^{Y,D}\) when the second one does too. The original full-model normalizers divide by \(F_k^{X,H}\) and \(F_k^{Y,H}\). Consequently the three probabilities are \(Ea_B,Eb_B,E(a_Bb_B)\), all under the same original double-vacuum record.

GKS on each actual induced free complement and source restriction gives \(0\le a_B,b_B\le1\). They are zero if the root has been exposed. The elementary product inequalities give the lower maximum and upper sum for hitting probabilities. For the same source \(a_B=b_B\), Jensen gives \(E a_B^2\ge(Ea_B)^2\), yielding the sharper \(2h-h^2\) upper bound. No association property between two current observables is used.

This comparison is for each deterministic hit set; it is not full stochastic domination of random sets. The manuscript correctly does not differentiate its Laplace inequalities into a collection of arbitrary moment inequalities. The optional Laplace comparison is nevertheless valid: independent per-site selection of \(B\) turns avoidance into \(e^{-tm}\), and another Jensen inequality averages the square of the deterministic-set avoidance probability.

The finite \(B\)-record calculation handles empty and full \(B\), root-containing sets, repeated partners and disconnected complements. An infinite prescribed set can be handled later by an increasing sequence of finite sets if needed; it is not necessary for the finite identities or the fixed-scale positive windows.

## 5. Two visits and the diagonal subtraction

Under \(\mathcal Q_{X,k}\), switching gives \(P(i\in C)=F_i^XG_{ik}/F_k^X\). Insert this into the deterministic singleton hit comparison under \(\mathcal R_{XY}^{\,k}\), then multiply by the actual visit probability of \(k\) under \(\mathcal Q_{XY}\). This proves precisely the lower maximum and upper sum in SR11. At \(i=k\), the lower side equals the exact visit probability, and the upper sum is a valid loose bound.

For a common source, the sharper singleton formula yields
\[
 A_{ik}\le \frac{2F_iF_kG_{ik}-F_i^2G_{ik}^2}{V}.
\]
Interchanging the two queried vertices gives the other squared-potential subtraction. Taking the stronger of the two bounds inserts \(\max(F_i^2,F_k^2)\), with the stated minus sign. The lower singleton comparison yields \(A_{ik}\ge F_iF_kG_{ik}/V\). When \(i=k\), both become \(F_i^2/V\). This exact diagonal agreement is a sensitive check of the source normalizer and coefficient.

DE's pointwise second identity is \(A_{ik}+E B_C(i,k)^2=2F_iF_kG_{ik}/V\). Subtracting the new two sides of the sandwich gives the two sides of SR13 in the correct order. The covariance difference is used entrywise and squared; it is never declared positive semidefinite. Summing the lower \(A\) bound against \(q_iq_k\) gives the same-law mass lower bound \(\Phi_2/V\). The inherited DE upper bound is \(2\Phi_2/V\); the new subtraction sharpens it without changing its law.

If a response appearing in an intermediate ratio vanishes, the corresponding undivided visit probability vanishes. GKS also forces the products that could otherwise appear on the lower side to vanish. Thus this is not an implicit division by a zero response or a restriction to strictly positive source coefficients.

## 6. Shared-root first and second moments retain the squared-fourth correction

For \(F=Gw\), write \(a=GD_qF\) and \(b=(GD_q)^2F\). The single-root source-plus-vacuum first mass is \(a_k/F_k\). Summing the singleton comparisons gives
\[
 a_k/F_k\le E_{\mathcal R_{XX}^{\,k}}m\le2a_k/F_k.
\]
This uses hitting probabilities, not an unproved set coupling.

I rederived the second moment directly from the complete DE17 identity. Its left side contains the triple-visit probability and only nonnegative deletion terms. Multiplying by \(V\), dropping those terms, and using SR3 to condition the visit at \(k\) gives the three chain terms plus \(U_X(i,j,k)^2\) divided by \(F_k^2\). The \(q_iq_j\) sums of the three chains are exactly
\[
 2a_k^2/F_k^2+4b_k/F_k.
\]
DE18 gives simultaneously \(U_X\le2F_kG_{ij}\) and \(U_X\le2F_iG_{jk}\); because all quantities are nonnegative, their product bounds \(U_X^2\) by \(4F_kF_iG_{ij}G_{jk}\). Its sum contributes another \(4b_k/F_k\). Thus the coefficient is \(2+8\), not a falsely claimed pure-chain constant six.

If \(GD_qF\le LF\) componentwise, positivity of that kernel gives \(a_k\le LF_k\) and \(b_k\le L^2F_k\). This proves \((2L,10L^2)\) uniformly in every positive-response root. The proof includes \(i=j\) and coincidences with \(k\); DE17's repeated-label coefficient is needed for that assertion.

For the original lattice Gaussian \(q=w_R/\lambda_R\), the already adopted center-maximum and genuine-domain GKS comparison give \(G_HD_qF_H\le F_H\) in every finite induced free graph with its original rates. Hence \((2,10)\) holds on those domains. This is a second moment for the full shared-root two-sourced positive union. A uniform third moment of that new law is not asserted, and the original source-plus-vacuum third moment is not silently transferred by conditioning.

## 7. The all-real Gaussian lower windows are correct and unpunctured

Translation invariance and evenness of the original covariance give
\[
 (G*w_R)(x)
 =w_R(x)\sum_zG(z)w_R(z)\cosh(x\cdot z/R^2)
 \ge w_R(x)\lambda_R.
\]
The equality follows by pairing \(z\) and \(-z\). All sums converge at fixed \(R,x\) by the Gaussian weight and \(0\le G\le1\). Positive definiteness of the covariance, the positive spectral measure and the nonnegative Poisson transform of the lattice Gaussian give the separate upper bound \(F_R(x)\le\lambda_R\). No integrability of \(G\) over the lattice is required.

For \(0<r\le R\), the Poisson formula gives a termwise lower bound
\(\widehat w_r\ge(r/R)^d\widehat w_R\).
Integration against the positive spectral measure gives \(\lambda_r\ge(r/R)^d\lambda_R\); evaluation at zero gives \(W_r\ge(r/R)^dW_R\). These are deterministic inequalities for every positive real radius and contain their dimension dependence explicitly. There is no susceptibility exponent in this step.

The first-mass identity, weighted Cauchy--Schwarz, and \(V_R\ge\lambda_R\sum w_R^2\) give
\[
 E_{\mathcal Q_{X_RX_R}}m
 \ge V_R/(\lambda_RW_R)
 \ge W_{R/\sqrt2}/W_R
 \ge2^{-d/2}.
\]
For the fixed-root law, the same potential bound in the numerator gives \(Em\ge F_{R/\sqrt2}(k)/F_R(k)\). Apply the lower potential estimate at \(R/\sqrt2\), the center maximum in its denominator, and the scale comparison for \(\lambda\). The result is \(2^{-d/2}e^{-|k|^2/R^2}\), uniformly for every lattice root in \(|k|\le AR\). The lower comparison for the shared-root mean then gives the same bound there.

These arguments use the original unpunctured translation-invariant state. They do not give a positive lower bound in an arbitrary deleted domain. The uniform upper budgets are more domain robust, but cannot restore the missing translation invariance for this lower calculation.

I checked the window constants independently. If \(EM\ge a\) and \(EM^2\le2\), then \(P(M\ge a/2)\ge a^2/8\). The bound \(EM^3\le10\) and \(K^3=160/a^2\) remove at most \(a^2/16\) in the upper tail. This is SR24. For the shared-root law, \(EM^2\le10\) gives lower probability \(a_A^2/40\); taking \(K^2=800/a_A^2\) removes at most \(a_A^2/80\), proving SR25. Threshold atoms do not cause a loss in either elementary inequality.

The native odd component is contained in a same-source augmented component. This transfers upper moments only. The manuscript does not use that inclusion in the opposite direction to transfer these new positive lower windows.

## 8. The infinite experiment is identified before the scale is moved

The finite identities are dimension independent. For the actual critical lattice they adopt the declared fixed-source complete-current record existence, finiteness and convergence inputs from CP and DE. I checked the new application against their full main/review pairs, without claiming a fresh audit of every primary no-infinite-current-path theorem.

For a fixed finite tuple, the complete marked total-support component, with both internal color counts and both zero crossings, is a finite determining record. On the shared-root side there is one marked total component; on the source-plus-vacuum side the specified visit selects precisely that component after switching. The available total-record convergence therefore applies. The alternative construction by conditioning the actual source-plus-vacuum component on its positive visit and using the exact switching allocation identifies the same original shared-root law.

Finite deterministic \(B\) is handled by finitely many marked vacuum components, each finite almost surely. Their union and zero crossings determine a complete finite record. A fixed record's induced complement has the actual free limit. Atomwise convergence with total limiting mass one gives countable-record total variation, so the avoidance density calculation passes in its stated order.

After this step fix a real \(R\) and remove endpoint cutoffs. Gaussian source tails are summable. A fixed-root partner tail is bounded by its summable \(w_R\) tail divided by the fixed positive \(F_R(k)\); the two partner tails in the shared-root mixture are treated separately. This statement is used at fixed \(R,k\), not as a uniform coupling of all moving roots.

At fixed \(R\), \(q_R\) is summable and \(m\le\sum q_R\) deterministically. Thus the mass moments and exact window events, including threshold atoms, pass by total variation; the pointwise covariance identities have absolutely summable bounds as well. Only after these actual laws are constructed for each scale and root are the uniform displayed constants used along arbitrary choices of real \(R\) and \(|k|\le AR\). The manuscript does not exchange that outer limit with the scale limit.

## 9. The native-intersection certificate has a native numerator

Under the original CP law the two native sets are independent because their endpoint pairs and sourced currents are independent. For a deterministic nonnegative finite witness \(u\), let \(Z_u\) count their weighted intersection. Then
\[
 EZ_u=\sum_i u_ip_i^2,\qquad EZ_u^2=\sum_{i,j}u_iu_jp_{ij}^2 .
\]
Native intersection lies in CP's already joined branch, whose cost is exactly one. Cauchy--Schwarz on the nonzero event of \(Z_u\) gives the probability lower bound using these exact moments.

To upper bound the denominator, append one independent vacuum to each separately sampled native set without changing its endpoint law or original sourced current. This gives \(p_{ij}\le A_{ij}\le K_{ij}\), where \(K\) is the new upper chain in SR12. All entries are nonnegative and \(u_i u_j\ge0\), so squaring and summing preserves the comparison. This proves SR26 with the original \(V_f^2\) source-pair experiment still in the expectation.

The numerator still uses the actual native \(p_i\). The augmented one-point probability is larger and cannot be substituted to claim a lower bound. No sign of an inverse kernel, semidefiniteness of \(K\), or future-adapted choice of \(u\) is assumed. If the numerator is positive, its denominator is positive from a nonzero diagonal term; otherwise the stated zero certificate is the correct convention.

This is a useful exact lower interface, but it supplies no proof that the ratio stays away from zero in the critical cubic model. The source-plus-vacuum positive mass window does not answer that remaining native spatial question.

## 10. The connected path example and the exact CP value

On a free path with one fixed \(t\in(0,1)\), the sourced odd set is the unique interval between its two physical marks, including a singleton at repeated marks. There are \(N-d\) placements of length \(d+1\), with two ordered endpoint choices for \(d>0\) and one for \(d=0\). Their weights give exactly SR28 and the true finite \(V_N\).

The infinite-chain response is \(\chi=(1+t)/(1-t)\). On every finite induced subgraph, \(F_i\le\chi\), and the constant rate \(1/\chi\) therefore obeys the same positive-profile upper criterion. Appending a vacuum transfers the known \((1,2,10)\) upper moments to the native interval. Direct geometric sums give its limiting first mass
\((1+2t-t^2)/(1+t)^2\).
Subtracting \(1/2\) leaves \((1-t)(1+3t)/(2(1+t)^2)\ge0\). At \(t=1/2\) the value is \(7/9\), as stated.

For two disjoint intervals, every one of the \(g\) gap edges is even in both original currents. Conditional on their parities, different edges are independent and the positive-union probability is \(1-\operatorname{sech}^2J=t^2\). The original physical four-point connection therefore has conditional probability \(t^{2g}\), and is one on native intersection. Its complete source average is exactly the original fourth defect.

I also checked the new CP equality directly from CP's actual stopping rule, rather than from the checker's output field.

* On interval intersection, the odd-union closure has already joined the marks and the cost is one.
* For \(g=1\), the single gap edge is queried padding. For \(g=2\), both gap edges are queried padding. The record is joined exactly when all these edges are positive; all other residual charges vanish. The respective mean costs are \(t^2\) and \(t^4\).
* For \(g\ge3\), the two boundary gap edges are queried. Unless both are positive, no residual path connects the two port sets and every charge is zero. If both are positive, the sole residual channel with a nonzero cross covariance is the middle path of length \(g-2\), between its two exposed ports. Every other minus port is isolated or lies in a disconnected outer tail. Revealing one of those zero-charge components cannot change the middle channel. The target Gram matrix has a singleton nontrivial block for the accessible opposite port, and its squared projection charge is exactly \(t^{2(g-2)}\). That charge is paid once on either the subsequent hit or miss. The mean after the two independent padding flags is \(t^4t^{2(g-2)}=t^{2g}\).

Thus the original CP mean, its conditional-mean certificate and the physical defect agree for this path family, as SR30 states. It is a path-specific equality, not a general converse to the projection upper bound.

For the asymptotics, the limiting length weights are \(1\) at zero and \(2t^d\) for positive \(d\), normalized by \(\chi\). Their mean is \(2t/(1-t^2)\). Two fixed interval lengths have \(N(d+e+1)+O((d+e+1)^2)\) intersecting placements. Exponential length weights make the error summable and \(V_N/N\to\chi\), giving
\[
 N P(I_N)\to1+\frac{4t}{1-t^2}
            =\frac{1+4t-t^2}{1-t^2}.
\]
For each positive gap there are \(N+O(d+e+g+1)\) placements in each of two orientations. The endpoint-length factors sum to \(\chi^2\), and the original even-padding gap has factor \(t^{2g}\). The additional limit is \(2\sum_{g\ge1}t^{2g}=2t^2/(1-t^2)\). This gives the second constant in SR31, with exponential domination also controlling boundary terms.

The family is connected and uses one fixed positive coupling. It retains its original source and finite covariance normalizers throughout. It therefore disproves a graph-uniform inference from the stated positive native mass and upper moments to a positive CP mean. Its dimension, source geometry and susceptibility regime differ from the prescribed critical cubic model; it is not a counterexample to that model or to a future spatial-geometry estimate there.

## 11. Exact finite implementation and the limits of its evidence

For each non-loop edge of the six listed fixtures, the two current counts are summed analytically after removal of the common \(\cosh^2J\) factor. The five categories have weights \(1-t^2,t^2,t,t,t^2\): both even and absent, both even and positive, the two single-odd possibilities, and both odd. These sum all nonnegative integer occupations in their categories. There is no occupation cutoff. The fixture edges are distinct-endpoint edges; no assertion about untested self-loop handling in this code is needed.

The current routine constructs both source boundary masks and the complete positive component partition. It retains isolated physical roots. The mixture routine handles an empty source boundary by summing each repeated physical root separately; a nonempty pair boundary has its two possible ordered source coefficients. The shared-root routine instead multiplies the two separately rooted partner coefficients. These operations match the three laws analytically reviewed above.

Independently, every induced domain's covariance is computed from its finite spin configurations with positive rational weights \(\prod(1+t_e\sigma_i\sigma_j)\). The original double-vacuum normalizer is checked against the square of its spin partition. For each deterministic hit set, the full double-vacuum component partition identifies the exposed union and its actual complement, whose independently computed covariance supplies both source-response ratios. This validates the law comparison beyond singleton visits, including empty, full and root-containing sets.

The exact run includes 6,406 support-category configurations, 658 aggregated admissible records, 818 component switching equalities, 868 avoidance triples, 188 two-visit sandwiches with diagonals, six second-mass lower checks, 18 shared-root first/second bounds and 54 inherited fixed-root moment calibrations. It also handles two zero-visit roots and one zero-response mixture. These are finite calibrations of the analytic theorem, not exhaustive checks of all finite graphs or of arbitrary total-count test functions; the full-count switching assertion is proved analytically.

For each of 21 path cases, one computation sums the original interval endpoint weights and the independent gap padding, while another evolves the exact Markov-spin moments through order four. They agree as rational numbers on \(V_N\) and the fourth defect. The program's field called cp_mean is assigned using the separately proved path identity; it is not a separately executed CP stopping recursion. The independent analytic reconstruction in Section 10 verifies that step. The main itself labels that CP calculation and the limiting constants as analytic, so no author correction is needed.

The saved output prints exact fractions at the smaller sizes and decimal renderings at the larger sizes. Every equality and inequality assertion is performed with Fraction or integer arithmetic before rendering. The display values cannot prove the asymptotic constants, and this review does not use them that way. No additional path size, higher-rank fixture, old current enumeration or critical simulation was run after the complete replay succeeded.

## 12. Source scope, adoption and continuation

DE's first three occupation identities, pointwise fourth minimum, positive-profile criterion and fixed-scale construction were actually reconstructed from the full DE main/review pair. CP's actual complete query, joined-cost inclusion and localized current passage were actually reconstructed from its full pair. The earlier FE/ID/HP existence and projection ancestry enters at those explicit retained depths; it is not counted as a new primary audit.

The author's GN, native-path, augmentation and late pair-current screens remain at the author's disclosed scopes. I have not independently newly audited all those bodies. They serve direction and failure information and are not hidden premises of SR3--SR31. The bounded external CJN search is likewise not treated as a new monotonicity theorem or a claim that no other result exists.

The new shared-root and augmented positive windows are useful nearby original-law facts. The exact native lower certificate states what additional spatial occupation estimate would be needed to return to a nonvanishing original CP mean. The connected path prevents the completed mass budgets from being advertised as that missing estimate. No fixed pure-power field, all-real-mesh uniqueness, all Schwartz mixed moments, scalar OS/clustering, non-Gaussianity or full Möbius covariance follows.

**Final PASS for the four exact objects in Section 1, without changing their author bytes.** This review and its scratch execution/source records are new files only. Publication and Forum events are separate later factual actions, not certified by this mathematical review.
