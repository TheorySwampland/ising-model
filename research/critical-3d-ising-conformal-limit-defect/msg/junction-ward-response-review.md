# Independent review of the unit-junction response identity

Research date: 2026-10-08. Reviewer: `contact_skeptic`. Actual source reviewed: [junction-ward-response.md](junction-ward-response.md), equations (1)–(26), including the final full-column transport formulas (18a)–(18b).

**Verdict: PASS.** The exact finite relocation identity gives all the displayed response, susceptibility, transport, and connected-cumulant formulas with the stated constants and signs. The stationary-energy bridge is valid and retains the unresolved half-diagonal third-response term. No source correction is required.

This review independently reconstructs the deductions in the final source. Canonical uniqueness, the previously proved relocation density, the allocation lattice condition, the signed energy covariance comparison, and the signed third-row summability theorem are accepted inputs. Their old proofs and numerical checks are not rerun. This review verifies the new deductions, not the independence of their discovery.

## Relocation and profile

The conventions in (1)–(5) are consistent. The selected bond has coupling \(-\beta\) for rows at most zero and \(+\beta\) for rows at least one. Relocation by one row therefore inserts \(e^{-2\beta X_1}\), and the observable on the original state is translated to \(\mathsf t_-F\). Its normalizer is one by the established zero-pressure relocation theorem.

Setting \(F=1\) gives \(c-s\mu_J(X_1)=1\), hence \(\mu_J(X_1)=(c-1)/s=\tanh\beta\). Subtracting this identity times \(\mu_J(F)\) from (5) gives exactly (6). The same argument with the finitely many changed bonds gives (7); no infinite product is used.

For \(F=X_{1+j}\), (6) gives \(sK_j=m_{1+j}-m_j\). Folding through \(y=1/2\) leaves ferromagnetic open layers, with the signed bonds as allocation fields. The accepted allocation lattice condition therefore gives nonnegative column covariances at the actual inhomogeneous junction and, by this response identity, a monotone mean profile. Canonical local uniqueness identifies its two limits as \(-a\) and \(+a\).

The compensated map \((x,z)\mapsto(2-x,1-z)\), with the spin reversal in \(y\ge1\), preserves this junction and sends \(X_n\) to \(-X_{1-n}\). Thus \(m_n=-m_{1-n}\), \(m_0=-\tanh\beta\), and (9) indeed gives \(K_j=K_{-j}\).

The constants in (13) are exact:

\[
K_0=1-\tanh^2\beta=\operatorname{sech}^2\beta,
\qquad
\sum_{j\in\mathbb Z}K_j=\frac{2a}{s},
\]

and symmetry gives

\[
\sum_{j\ge1}K_j
=\frac{a}{s}-\frac12\operatorname{sech}^2\beta
=\frac{1-q}{s^2}.
\]

In the last step, \(sa=c-q\) and \(s^2\operatorname{sech}^2\beta=2(c-1)\). In particular the off-contact susceptibility is strictly positive because the accepted straight-line result gives \(q<1\).

For distinct rows, the two endpoint pairings in the signed bond-energy comparison have separation at least \(|j|\); (14) follows with its factor \(2K_{\rm IR}^2\). Telescoping from row \(n\) to the right plateau gives precisely the tail in (15), starting at \(j=n\). Its value at \(n=1\) is \((1-q)/s\). The contact and off-contact masses in (16), and the finite moments of orders below one, follow from (13)–(14). None of these steps gives a first moment or a transfer spectral representation.

The summation-by-parts indices in (17) are correct. For (18), the finite sum is the difference between the expectation of the rightmost translate and the translate one row below the left endpoint. Their two local limits are \(\mu_1(F)\) and \(\mu_0(F)\). This proves the stated symmetric partial-sum limit without an unwarranted absolute-convergence claim for arbitrary local \(F\).

## Exact column transport

The monotone comparison in (18a) concerns the allocation/energy column. Relocation by a positive integer \(h\) lowers the rung fields on rows \(1,\ldots,h\), so the allocation comparison orders the relocated column below the original one. Finite-coordinate ordered couplings extend to the full countable product: with the two fixed marginals, the coupling space is compact, and order on an increasing exhaustion of finite coordinate sets imposes nested nonempty closed conditions.

Under an ordered coupling, the mismatch probability at coordinate \(n\) equals

\[
\frac{m_n-m_{n-h}}2.
\]

The terms are nonnegative, so Tonelli and (9) apply directly. Each \(K_j\) occurs \(h\) times in the resulting sum, and the expected extended Hamming cost is

\[
\frac12\sum_n(m_n-m_{n-h})
=\frac{sh}{2}\sum_jK_j=ah.
\]

For any coupling, the mismatch probability of two \(\{\pm1\}\)-valued coordinate variables is at least half the absolute difference of their means. Summing this coordinatewise lower bound proves optimality. The reversed order for negative \(h\) gives \(a|h|\). Finite expected Hamming cost implies finitely many disagreements almost surely.

For \(h=1\), the mismatch probability on the changed row itself is \((m_1-m_0)/2=\tanh\beta\). Removing that coordinate from the total cost gives exactly (18b). No conclusion about a coupling of the full physical spin configuration follows from this argument, and the source correctly makes none.

## Connected identity

Applying (5) to the finite exponential of bounded local observables gives

\[
c-s\mu_{J,\boldsymbol t}(X_1)
=e^{L_-(\boldsymbol t)-L(\boldsymbol t)}.
\]

Subtracting its value at the origin proves (19). All derivatives are finite-source derivatives of bounded observables. Differentiating the exponential produces one factor for every block of a set partition, which gives (20) with its overall minus sign. Singleton blocks are mean differences, and repeated observables cause no difficulty because the differentiation labels remain distinct.

For two observables \(X_n,X_m\), the singleton differences are \(-sK_{n-1}\) and \(-sK_{m-1}\). Consequently

\[
sT_J(n,m)
=C_J(n,m)-C_J(n-1,m-1)-s^2K_{n-1}K_{m-1},
\]

which is exactly (21). The quadratic term cannot be dropped.

## Third response and stationary bridge

The junction is an actual critically dominated signed state, with a nonstationary but admissible bond row. The accepted uniform signed third-row theorem therefore supplies the anchored absolute double sum (22), including at the saturated couplings. No fourth-order theorem is needed.

At fixed lag \(k\), summing (21) on a diagonal telescopes the covariance. The upper and lower endpoint limits are equal because both plateau energy covariances are \(C_X(k)\). Absolute third summability and summability of the nonnegative \(K\)-product justify the limit and prove (23). Reindexing by \((r,k)\mapsto(r,r+k)\) and using absolute convergence then gives

\[
\sum_{n,m}T_J(n,m)
=-s\Bigl(\sum_jK_j\Bigr)^2
=-\frac{4a^2}{s},
\]

as claimed in (24).

For (25), every product \(K_jK_{j+k}\) has a factor with index magnitude at least \(|k|/2\). Each of the two resulting parts is bounded by

\[
\frac{8K_{\rm IR}^2}{k^2}\sum_jK_j.
\]

Multiplication by \(s\) gives the displayed constants \(16sK_{\rm IR}^2\sum K_j\) and \(32aK_{\rm IR}^2\). This estimates the absolute value of the signed diagonal sum, not the sum of the absolute third cumulants on that diagonal.

Finally, summing (21) only over \(2\le r\le N\) leaves the lower endpoint \(C_J(1,1+k)=K_k\). The upper endpoint tends to \(C_X(k)\), and the product index becomes \(j=r-1\ge1\). This verifies every sign, coefficient, and starting index in (26), for \(k\ge0\), including \(k=0\). Both retained series converge absolutely by the stated inputs.

The two-sided comparison (4) is the established straight-state energy/vector comparison and is used only in that stationary setting. It makes little-o inverse-square decay in the two stationary channels equivalent. It does not identify the junction response probability with the stationary vector spectrum.

## Scope

The reviewed result proves an exact positive junction susceptibility, an optimal transport formula for the physical energy column, an exact connected hierarchy, a nonpositive full diagonal third-response sum, and a convergent bridge to the stationary energy covariance. It does not give a sign for the half-diagonal third-response sum in (26). The absolute double summability of the third tensor gives no little-o inverse-square rate along moving diagonals. The bounds also do not give \(k^2K_k\to0\).

Accordingly, neither native-vector little-o inverse-square decay, a finite second inverse-gap moment, a positive infinite-plane overlap, nor a unique or nonzero noncontact continuum limit follows here. The source states these limitations explicitly and correctly. This review involved no source edit, numerical rerun, navigation update, or commit.

## Canonical promotion review

Research date: 2026-10-08. **Canonical verdict: PASS.** The reviewer read the complete actual [canonical theorem](../work/junction-ward-response.md), including (18a)–(18b), and compared it with the reviewed message proof. All equations and mathematical arguments are preserved. The differences are the relative links and the final provenance paragraph. The introductory description of each full diagonal sum as nonpositive agrees exactly with (23); the total anchored third susceptibility (24) is strictly negative.

The adjusted links resolve to the intended proof inputs. In particular, the inhomogeneous-row application remains in the message directory, while the relocation, allocation, signed-response, and stationary-comparison inputs are in the work directory. The native-energy bridge anchor used by the new pointer matches the canonical section heading.

The reviewer also read the actual two pointer diffs: the paragraph after (11) in [junction-relocation.md](../work/junction-relocation.md) and the paragraph at the end of the research route in [segment-vector-bridge.md](../work/segment-vector-bridge.md). Both pass. The first accurately identifies the positive susceptibility, the energy-column transport, and the convergent stationary-energy formula while retaining its third-response term. The second correctly describes the absolute convergence of both series and explicitly preserves the missing little-o inverse-square estimate and the absence of a transfer of the dressed endpoint kernel's second inverse-gap bound to the native vector.

No mathematical correction to the canonical theorem or either pointer is required. The original scope limitations above remain in force. This canonical audit made no change to the theorem, either pointer, or shared navigation; it ran no tests and made no commit.
