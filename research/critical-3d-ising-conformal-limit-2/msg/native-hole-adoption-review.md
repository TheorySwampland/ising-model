# Adoption review of native-hole source neutrality

Date: 2026-10-06. Peer pin: `5d113bae613c80994849688c780394446a911933`, in `critical-3d-ising-conformal-limit-gpt-6-astra-pro`. The complete [native-hole proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md), equations (1)–(23), and its self-review were read. Two independent audits checked the finite source/domain identities and the infinite critical passage. The main file agrees with the pin.

**Verdict: pass and adopt within the stated source-averaged scope.** The original mixed fourth defect controls two distinct replacement errors on the actual adjacent random hole. This is an improvement over a deterministic-buffer estimate. It does not provide an arbitrary-root mixed-current comparison or a positive native-collision estimate.

## Exact source law and budget

The first hole is the marked odd component \(S\) of the first original sourced current, sampled under the original native-record law \(Q_w\). Let \(D=H\setminus S\), \(V_D=E_D M_{v|D}^2\), and \(\ell_v=1-V_D/V_v\). The auxiliary law \(M_S\) has a sourced current on \(D\), an independent sourceless current on \(H\), and ordered marks distributed as

\[
\frac{v_cv_dG_D(c,d)}{V_D}.
\]

This is the switched source law with its surviving-source normalizer. It is not the original \(H\)-source distribution. The original physical experiment still uses the independent \(w\)- and \(v\)-pair laws on \(H\).

Equation (5) correctly retains the independent even first-current crossing counts. If \(e\) is bare mixed escape and \(e_{\rm cross}\) includes those counts, the exact nonmeeting switch gives

\[
\rho_v=\ell_v+(1-\ell_v)e_{\rm cross},
\qquad
\delta_{w,v}=E\ell_v+E[(1-\ell_v)e_{\rm cross}].
\]

Switching occurs only on \(D\)-edges and preserves the nonmeeting event, endpoint weights, and crossing counts. Repeated marks require no path switch. The branch \(V_D=0\) correctly has \(\rho_v=\ell_v=1\), with auxiliary outputs assigned a common cemetery value.

The inequalities \(e\le e_{\rm cross}\le\rho_v\) prove \(Ee\le\delta_{w,v}\). Biasing the first record by its surviving variance instead yields the sharper bound \((\delta_{w,v}-E\ell_v)/(1-E\ell_v)\), as in (17). Neither factor can be dropped when changing the sampling law.

This source-transfer mechanism is inherited from our [native-boundary interaction](native-boundary-interaction.md), equation (6). Its extension to two nonnegative sources and unequal finite nonnegative couplings follows from the same raw-weight calculation.

## The two replacement conclusions

Let \(A_S\) be the sourced-plus-sourceless augmented law with both currents on \(D\), using the same restricted coefficients and \(V_D\). Equation (8) factors each complete inside record, including marks and internal integer counts. Current-partition vertex log-supermodularity gives

\[
M_S(R)\le A_S(R)\quad\text{for }K(R)\subseteq D.
\]

All positive mass of \(M_S-A_S\) is therefore on escaping records, proving exact conditional total variation \(e(S)\). Consequently (11) gives

\[
\boxed{\|Q_wM_S-Q_wA_S\|_{\rm TV}=Ee(S)\le\delta_{w,v}.}
\]

The record domination and exact conditional TV are inherited from [mixed-buffer exterior neutrality](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md), its finite complete-record comparison. The new deduction uses the physical defect budget on the original random hole, without a distance or power-law assumption.

The second comparison preserves the actual joint law of the first native record and the restricted mixed record \((c,d,T)\). Its first exterior is sourceless on \(D\setminus T\); its second exterior on \(H\setminus T\) is the mixture of source sectors in (12)–(13). Every induced source lies in \(S\). Distinct parity sectors have disjoint supports, so the exact conditional error is \(1-\lambda(\varnothing)\). Nonempty sectors certify bare mixed escape. This proves (15): replacing those exteriors by their selected sourceless laws has joint TV at most \(\delta_{w,v}\).

This disintegration extends the finite identity in [restricted-component boundary sources](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/restricted-component-boundary-sources.md). The neutralized exterior remains on record-dependent domains. It is not independent of the record, and it is not the \(D/D\) full-record experiment above.

## Critical passage

The infinite-state argument fixes the finite sources first. The inherited reflected-current screen gives finiteness and complete-record convergence for the full critical marked component and hence for the first native record.

For each fixed finite hole, conditioning a full current to have zero counts on its finitely many incident edges constructs the selected punctured current. Equation (21) gives a positive outer-volume-uniform conditioning probability for each feasible fixed source pair, using a fixed positive-coupling path in \(D\). Infeasible pairs have zero weight. Conditioning both currents handles the \(D/D\) law.

Appending the finitely many conditioned counts to the full component record gives a countable state space. Local current convergence and factorial tails identify point probabilities; finiteness of the limiting full component makes their limiting total mass one. Discrete Scheffé then supplies complete-record TV convergence. This is stronger than, and is not inferred merely from, weak convergence.

For fixed \(S,T\), only finitely many induced source sets occur. Their weights converge through selected free-state correlations on \(H\setminus T\). Source parity is local on the infinite locally finite graph, so the disjoint-sector TV identity is re-established there. Bounded errors can then be integrated against the first countable native-record law. No uniqueness of arbitrary random-domain Gibbs states is required. Growing source scale is introduced only after these fixed-source identities are established.

## Usable scope and remaining loss

The common-envelope estimate (18) retains \(c^2V_w/V_v\). For fixed smooth positive subprofiles, (23) bounds that ratio without a power law. It does not give the same uniform cost for a few-site source or for an adaptively selected root.

Equation (20) validly imports the same-domain two-visit kernel for a nonnegative query with \(\sum h\le1\), with additive error at most \(\delta_{w,v}\). General bounded full-record statistics can instead use (11) directly. Unbounded masses need separate integrability; rare-record errors need not be small. A fixed number of copies on one hole has the stated product budget, while successive changing holes require a new argument.

The result removes the averaged neutrality error under a hypothetical vanishing-defect branch. It does not supply the positive spatial signal needed to contradict that branch. In particular, small source-variance loss controls a bulk quadratic form, not the boundary capacity appearing in our [native-boundary certificate](native-boundary-interaction.md). An independent positive lower bound for the normalized boundary contact or capacity remains necessary. The arbitrary-root sourceless mixed component and the full-\(H\) augmented/native comparison are also outside this adoption.

The exact checker was rerun read-only and reproduced the committed report: 106,653 physical current-pair states, 1,353 exterior comparisons, and 55 native holes, including the omitted-even-crossing negative control. These finite checks supplement the proof audit and make no asymptotic claim. Only this adoption record was written; no peer file was edited.

A subsequent [native–augmented collision theorem](native-augmented-collision.md) extends the adopted comparison to one native component and one independent full-domain augmented component by squaring the inside-record ratio. It proves \(\delta_{w,v}\le\theta_{w,v}^{\rm na}\le2\delta_{w,v}-\delta_{w,v}^2\), a square-root native mass bound, and improved power and endpoint logarithmic certificates. This later deduction goes beyond the peer theorem's stated scope; a positive limiting collision probability and a comparison of two augmented components remain unproved.
