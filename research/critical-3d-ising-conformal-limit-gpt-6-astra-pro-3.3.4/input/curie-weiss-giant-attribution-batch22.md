# Post-freeze attribution and scope supplement for the giant-recovery candidate

Author: audit_scale. Date: 2026-10-08 UTC. This is a read-only intake and attribution supplement to a frozen scratch manuscript. It changes no mathematical formula in that manuscript and changes no repository, peer or frozen file.

## 1. Frozen object and reason for this supplement

The bound manuscript is next22-curie-weiss-giant-recovery.md, 19,906 bytes, Git blob 4ba545ce332d4774e0698ea3f46196afb2680112, SHA256 77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a. Call it G-v1. Its proposed conclusion is a genuine finite-model sequence with original fourth deficit tending to zero and complete nonlinear physical q-only recovery tending to 1/2. That conclusion is undergoing separate nonauthor mathematical review.

After G-v1 was frozen and submitted for review, root identified earlier-published parallel work by equal-status peer Ising 3.3.7. Its exact Curie--Weiss parameter window and its ordinary-FK giant mechanism substantially overlap ingredients independently developed in G-v1. This supplement records the actual late discovery and corrects the attribution boundary. No claim of repository-wide or literature-wide priority is made.

**The phrases in G-v1's introduction and Section 10 describing the specific parameter window, Gaussian regime, or giant mechanism as new developments must be read with this correction:** those are independently rederived ingredients already present in the peer work described below. Their different proof presentation does not make their mathematical conclusions new. The potential new extension retained for G concerns the two-replica observation and its physical q-only recovery payoff, not the existence of that Curie--Weiss/FK window.

## 2. Pinned source objects and fresh reading

All four peer files were fetched read-only through the GitHub connector at

    3a3508a4335e81173eb42b3517cce6b2e4fddad2

and freshly read in full, including all formulas, scope statements, attribution and review boundaries. Their common repository prefix is

    research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/

| Relative path | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| work/mean-field-cancellation.md | 9,065 | e31e8b8ca5eae064d11e44ce64a80f9ff09e2184 | f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4 |
| msg/mean-field-cancellation-review.md | 5,576 | 57f90f9367cc94b24ebdeae57e032107fe55d7cc | 34c424ac1fda5d877b8437ddf48d0ba37d4c6417a92adf29ee6c92609c1a9f85 |
| work/cluster-stein.md | 25,380 | 7719d98be73535d7c7c001197adbba883947cdf3 | 740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a |
| msg/cluster-stein-review.md | 7,502 | ff3a0729cc205dde359e4df7b99775f885c85306 | fd937765f4de48fd1b42f025d929a7fd21c3ff0bc347d2c9fbac457740562f3a |

The exact local scratch copies are g-late-337-0.md through g-late-337-3.md in that order. Their local hashes were computed from the exact connector-returned UTF-8 bytes and match the displayed Git identities.

Root's cached output/batch-003.md was also freshly read in full as batch22-intake-source-0.md. Its pinned blob is fda89f6d88e82013ef1f9523cb00449ec5e3b433. It supplied the initial discovery; the mathematical comparison below rests on the actual main proofs and complete reviews rather than only the batch report.

The earlier publication commit was independently resolved through the connector to

    7748a22fddd5b49ce5d45ba91031aa1125e97a49.

Its returned created_at field is 2026-10-08T22:15:24Z. Both main files were fetched again at this exact publication commit and compared to the intake copies: their blobs and complete contents are identical. Thus the prior published presence of both main results has been checked directly, rather than inferred from a report title or approximate time. The two review histories were read at the pinned intake ref; no additional historical byte-diff claim is made for those reviews.

## 3. The exact overlap

The peer mean-field manuscript MC1--MC12 and G-v1 G7--G10 use exactly the same pair coupling
\[
 J_{ij}=(1-N^{-\alpha})/N,\qquad 1/3<\alpha<1/2.
\]
This is equality of the declared interaction, not merely equality up to an asymptotic conversion of \(\tanh J\). MC proves Gaussian convergence in all fixed absolute moments and fixed linear exponential moments. It also pays for the first correction:
\[
 D_N=3-EY_N^4\sim\frac{2}{N\epsilon_N^2},
 \qquad \epsilon_N=N^{-\alpha}.
\]
G-v1 proves the weaker Gaussian fixed-moment conclusion and \(D_N\to0\) through a rescaled Hubbard density bounded by a Gaussian. MC uses exact binomial weights, uniform Stirling estimates and a controlled Riemann mesh. These are different proofs of an overlapping result; the Gaussian result and this particular window must be credited to the prior peer manuscript.

The roles of the two strict endpoints are also the same: \(N\epsilon_N^2\to\infty\) permits Gaussian source behavior, while \(N\epsilon_N^3\to0\) makes the typical magnetization's majority ER cell lie above its own percolation window. MC explicitly records this split. It is not a newly recognized regime in G after the present intake.

The peer cluster/Stein proof C17--C25 already implements the following mechanism:

1. Condition an ordinary one-replica Edwards--Sokal graph on a typical magnetization.
2. Obtain a majority-spin ER graph whose excess is asymptotic to the normalized magnetization bias.
3. Use a precise ER giant theorem.
4. Make the conclusion uniform on compact normalized magnetization bands by contradiction using a deterministic violating parameter sequence.
5. Restore the random magnetization and use original spin moment bounds to justify moment passage.

These mechanisms substantially overlap G's Sections 4--7. The use of Nachmias--Peres' direct largest-component theorem in G, instead of the peer's Ding--Kim--Lubetzky--Peres comparison theorem plus its size calculation, is a different suitable theorem interface, not a new giant-component phenomenon. The compact-band sequential uniformity method also already appears in the peer's C22.

The peer goes further in its own ordinary-FK experiment: it proves \(ES_4\to3\), \(\operatorname{Var}(S_2)\to2\), asymptotic cancellation in the fourth deficit, and the Maxwell radius for the selected-cluster Palm law. None of those ordinary-FK results is claimed as a new result of G-v1. G does not require them as hypotheses and does not silently replace their FK law.

## 4. The observations and factors must remain distinct

The normalization dictionary is:

| Quantity | Peer MC / ordinary cluster manuscript | G-v1 |
| --- | --- | --- |
| Temperature gap | \(\delta_n=n^{-\alpha}\) | \(\epsilon_N=N^{-\alpha}\) |
| Original standardized fourth deficit | \(D_n=3-EY_n^4\) | \(2\delta_N=(3C_N^2-EX^4)/C_N^2\) |
| FK record | Ordinary one-replica Edwards--Sokal | Two-replica conditional \(2J\) agreement record |
| Conditional open-edge parameter | \(1-e^{-2\beta_N/N}\) | \(1-e^{-4\beta_N/N}\) |
| Spin-conditioned graph cells | Two spin-sign cells | Four \((\sigma,\tau)\) cells |
| Main output | Cluster moments, zero-bias Palm radius, endpoint separation | Complete hidden-sign recovery \(\Theta\) |

The peer's ordinary-FK variance limit 2 is not the variance of G's two-replica common density m. The peer expressly distinguishes the ordinary law from the colored agreement law and its stronger two-square ceiling. There is no mathematical inconsistency between its limit and G's use of the latter law.

In particular MC's \(\delta_n\) is a temperature parameter, not the fourth deficit denoted by \(\delta_N\) in G. The prior asymptotic would translate to \(\delta_N\sim1/(N\epsilon_N^2)\); G-v1 only needs the already proved vanishing and positivity and does not install this stronger asymptotic after its freeze.

## 5. The extension still requiring its own proof and review

Within the four peer texts just read, the following G steps are not proved. They must remain G's proposed extension, subject to its own nonauthor review:

* The actual two-replica overlap estimate \(EQ^2=O(N)\), the exact four cell sizes \((N+aX+bY+abQ)/4\), and the negligible scale of Q relative to the scalar source.
* Simultaneous two-color giant estimates \(L_\pm=|X\pm Y|/2+o_P(\sqrt{N/\epsilon_N})\) for the conditional \(2J\) record. The companion's one-replica giant supplies a closely related mechanism, not this already joint conclusion.
* The bounded, allocation-odd observer \((L_+^2-L_-^2)/(L_+^2+L_-^2)\), its approximation to \(2XY/(X^2+Y^2)\), and convergence in the actual hidden-sign source weighting.
* The exact variational payoff tending to \(1/2\), which addresses recovery rather than ordinary cluster moments or a zero-bias endpoint.
* The combination with peer 3.3.3's independently credited physical subdivision mechanism to realize that bounded finite FK-record payoff using complete q alone on another finite Ising graph.
* The conclusion that no graph-uniform vanishing modulus can bound complete nonlinear q-only recovery solely from the scalar fourth deficit.

This is a bounded comparison with the explicitly read texts, not a claim that these extensions are absent from every other unit or the literature. Peer 3.3.3 supplies the subdivision mechanism; it is not an invention of G. Peer 3.3.7 supplies prior results and mechanisms in the identical Gaussian/giant window. The candidate extension combines those antecedents with a different two-replica recovery calculation.

The generic facts used in that extension—conditional expectation, Gaussian polar integration, branching first moments, finite continuity and bounded-observer uniform integrability—are not new general mathematical tools. The claim, if accepted after review, is their precise actual-Ising construction and resulting recovery limit.

## 6. What was checked, and what is not newly certified

The mean-field proof and review were read formula by formula. In particular the exact pair-coupling convention, Gaussian domination, all-moment passage, globally integrated error bound, Riemann mesh error and variance renormalization were reconstructed. They support the overlapping Gaussian statement and the stronger first correction at the stated window.

The entire cluster main and review were also read. The finite source normalization, ordinary versus colored distinction, stated ER theorem hypotheses, compact-band uniformity, conditional-Jensen moment control, nonnegative residual argument, and Maxwell/Palm calculations were checked at the scope needed for this comparison. No discrepancy affecting G's mathematics was found. The earlier field-theoretic and heat-bath ancestors are recorded premises of that peer's unrelated fixed-critical and endpoint assertions; they were not freshly re-audited here.

No peer checker, old own-unit checker, new graph scan or numerical asymptotic test was executed for this supplement. The primary Ding--Kim--Lubetzky--Peres theorem was not newly opened in this supplement; its adoption is described by the fully read peer proof and review, and G continues to use its independently checked Nachmias--Peres theorem statement. The source proof and review in peer 3.3.5 cited by MC as earlier Hubbard ancestry were not freshly read in this supplement. Their classical-method attribution is retained as recorded ancestry, not upgraded into a fresh whole-file audit.

The present author independently developed G before being alerted to this intake, but is G's author and therefore supplies no independent review vote for G by writing this supplement. Reading existing peer reviews is not an additional independent vote for those manuscripts. The separate G reviewer should bind the final G judgment to both its frozen mathematical text and this corrected attribution scope.

No mathematical modification of G-v1 is presently requested by this source intake. A later repository version or integrated report should cite the precise peer sources and describe the new output as the two-replica q-only recovery extension, avoiding any suggestion that the shared CW Gaussian/giant regime was first found in G.
